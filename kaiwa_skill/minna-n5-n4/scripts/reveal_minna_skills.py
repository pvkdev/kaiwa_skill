"""Save answers and transcripts via VNJPClub's public reveal controls."""
import argparse
import json
from pathlib import Path
from urllib.parse import parse_qs

from playwright.sync_api import Error as BrowserError, sync_playwright

from crawl_minna import AccessStopped, ROOT, visit, write_json
from normalize_minna_skills import EXERCISES, soup


CONTROLS = {
    "listening": ".ml-script summary",
    "short_reading": "[data-mx-reveal]",
    "long_reading": "[data-mtp-reveal], [data-mtp-sample]",
}


def item_ids(path, family):
    selector, attr, prefix = EXERCISES[family]
    snap = json.loads(path.read_bytes())
    controls = (
        item for section in snap["sections"] for item in soup(section["html"]).select(selector)
        if item.select_one(CONTROLS[family])
    )
    ordered = sorted(controls, key=lambda item: f"{prefix}-item--ex" in item.get("class", [])
                     or "is-example" in item.get("class", []) or item.get("data-part") == "example")
    return list(dict.fromkeys(item[attr] for item in ordered))


def is_reveal_response(response):
    request = response.request
    if not request.url.startswith("https://www.vnjpclub.com/") or request.method != "POST":
        return False
    form = parse_qs(request.post_data or "")
    return form.get("action") == ["vnjp_answer_check"] and form.get("op") == ["reveal"]


def request_ui_reveal(page, family, key):
    _, attr, _ = EXERCISES[family]
    selector = f"[{attr}={json.dumps(key)}]"
    button = page.locator(selector).first.locator(CONTROLS[family]).first
    if not button.is_visible():
        for target in ("#mtp-panel-questions", "#ml-panel-practice"):
            tab = page.locator(f'[aria-controls="{target[1:]}"]').first
            if tab.is_visible():
                tab.click()
        if not button.is_visible():
            raise ValueError(f"Public answer control not visible for {key}")
    with page.expect_response(is_reveal_response, timeout=15000) as event:
        button.click()
    response = event.value
    if response.status in (401, 403, 429):
        raise AccessStopped(f"Public reveal at {page.url} returned HTTP {response.status}",
                            response.status, response.headers.get("retry-after"))
    if not response.ok:
        raise ValueError(f"Public reveal at {page.url} returned HTTP {response.status}")
    body = response.json()
    if not isinstance(body.get("items"), dict):
        raise ValueError("Public reveal did not return an answer map")
    form = parse_qs(response.request.post_data or "")
    source = next(iter(form.get("source", [])), None)
    return source, body["items"]


def save_items(dest, url, items, keys, returned):
    for key, item in returned.items():
        if (key in keys and isinstance(item, dict) and not item.get("error")
                and not (isinstance(item.get("extra"), dict) and item["extra"].get("error"))
                and any(item.get(k) not in (None, "") for k in ("answer", "reveal_html", "explanation_html"))):
            items[key] = item
    write_json(dest, {"source_url": url, "items": items})


def capture_reveal(page, number, family, entry, interval_ms=3800, probe_only=False,
                   observed_sources=None, ui_only=False):
    path = ROOT / entry["snapshot"]
    dest = path.with_suffix(".reveal.json")
    ids = item_ids(path, family)
    items = json.loads(dest.read_bytes()).get("items", {}) if dest.exists() else {}
    pending = [key for key in ids if key not in items]
    if not pending:
        return len(ids), len(items)
    visit(page, entry["url"], interval_ms)
    page.wait_for_function("typeof window.VnjpAnswer?.reveal === 'function'", timeout=10000)
    selector, attr, _ = EXERCISES[family]
    live = page.locator(selector)
    live.first.wait_for(state="attached", timeout=12000)
    live_ids = set(live.evaluate_all(
        "(items, cfg) => items.filter(el => el.querySelector(cfg.control))"
        ".map(el => el.getAttribute(cfg.attr))",
        {"control": CONTROLS[family], "attr": attr},
    ))
    pending = [key for key in pending if key in live_ids]
    if not pending:
        return len(ids), len(items)
    source = None if ui_only or probe_only or observed_sources is None else observed_sources.get(family)
    if not source:
        first = pending.pop(0)
        source, returned = request_ui_reveal(page, family, first)
        save_items(dest, entry["url"], items, [first], returned)
        if first not in items:
            raise ValueError(f"Public control did not return a script or answer for {first}")
        if source and observed_sources is not None:
            observed_sources[family] = source
    if probe_only:
        return len(ids), len(items)
    if ui_only or not source:
        for key in pending:
            page.wait_for_timeout(interval_ms)
            _, returned = request_ui_reveal(page, family, key)
            save_items(dest, entry["url"], items, [key], returned)
        return len(ids), len(items)
    for start in range(0, len(pending), 16):
        page.wait_for_timeout(interval_ms)
        batch = pending[start:start + 16]
        response = page.evaluate("""async ({source, number, ids}) => {
            try {
                return await window.VnjpAnswer.reveal(source, number, ids);
            } catch (error) {
                return {error: error.code || 'unavailable', message: error.message || ''};
            }
        }""", {"source": source, "number": number, "ids": batch})
        status = {"rate": 429, "forbidden": 403}.get(response.get("error"))
        if status:
            raise AccessStopped(f"Public reveal at {entry['url']} returned HTTP {status}", status)
        if response.get("error") or not isinstance(response.get("items"), dict):
            raise ValueError(response.get("message") or "Public reveal unavailable")
        save_items(dest, entry["url"], items, batch, response["items"])
    return len(ids), len(items)


def main(args):
    ledger = json.loads(args.worker_ledger.read_bytes())
    selected = args.family or ["listening"]
    with sync_playwright() as engine:
        browser = engine.chromium.launch(executable_path=args.executable)
        page = browser.new_page()
        consecutive_denials = 0
        observed_sources = {}
        for number, row in ledger.items():
            if not args.start <= int(number) <= args.end or int(number) in args.skip:
                continue
            for family in selected:
                entry = row.get(family, {})
                if entry.get("state") != "captured" or not (ROOT / entry["snapshot"]).is_file():
                    continue
                try:
                    total, count = capture_reveal(page, int(number), family, entry, args.interval_ms,
                                                  args.probe_only, observed_sources, args.ui_only)
                    entry["reveal"] = {"expected": total, "received": count}
                    consecutive_denials = 0
                except (ValueError, BrowserError, AccessStopped) as exc:
                    snapshot = ROOT / entry["snapshot"]
                    sidecar = snapshot.with_suffix(".reveal.json")
                    saved = json.loads(sidecar.read_bytes()).get("items", {}) if sidecar.exists() else {}
                    keys = set(item_ids(snapshot, family))
                    entry["reveal"] = {"reason": str(exc).splitlines()[0],
                                       "expected": len(keys), "received": len(keys.intersection(saved))}
                    if isinstance(exc, AccessStopped):
                        consecutive_denials += 1
                        entry["reveal"].update(http_status=exc.status, retry_after=exc.retry_after)
                        write_json(args.worker_ledger, ledger)
                        if not args.record_access_gaps or exc.status != 403 or consecutive_denials >= 2:
                            raise
                write_json(args.worker_ledger, ledger)
                print(number, family, entry["reveal"], flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--worker-ledger", type=Path, required=True)
    parser.add_argument("--executable", type=Path, required=True)
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--end", type=int, default=50)
    parser.add_argument("--family", action="append", choices=CONTROLS)
    parser.add_argument("--interval-ms", type=int, default=3800)
    parser.add_argument("--probe-only", action="store_true")
    parser.add_argument("--ui-only", action="store_true",
                        help="Open each public answer control individually")
    parser.add_argument("--skip", type=int, action="append", default=[])
    parser.add_argument("--record-access-gaps", action="store_true",
                        help="Skip one isolated forbidden reveal; stop on rate limits")
    try:
        main(parser.parse_args())
    except AccessStopped as exc:
        raise SystemExit(str(exc)) from None
