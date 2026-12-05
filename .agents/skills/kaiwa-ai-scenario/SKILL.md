---
name: kaiwa-ai-scenario
description: Soạn tình huống Kaiwa AI cho một chặng chủ đề V10 (một entry cuối mỗi nhóm tình huống và một entry cuối chặng) theo hợp đồng Harumii Kaiwa AI Scenario Exchange 1.0.0, xuất JSON cho Harumii. Dùng khi được giao soạn, sửa hoặc chạy hàng loạt tình huống Kaiwa AI.
---

# Soạn tình huống Kaiwa AI cho chặng chủ đề

## Phạm vi và nguồn chuẩn

Mỗi chặng chủ đề có một entry Kaiwa AI sau mỗi nhóm tình huống (sự kiện V10) và một entry cuối chặng. Entry không giao nhiệm vụ: nó đặt người học và AI vào một context để nói chuyện khoảng 10 phút.

Hợp đồng là nguồn chuẩn: `kaiwa_skill/contracts/harumii-kaiwa-ai/v1/CONTRACT.md`. Đọc mục 1–3, 5, 7, 10 trước khi viết. Ví dụ đã duyệt: `kaiwa_skill/contracts/harumii-kaiwa-ai/v1/example/` (chặng T-061), xem nhanh bằng `kaiwa_skill/planning/kaiwa_ai/pilot/T-061/PREVIEW.html`.

Skill này chỉ soạn **phần động** (hồ sơ nhân vật, tình huống, kiến thức, màn hình user). Hai prompt chế độ Thực chiến và Luyện tập do admin Harumii quản lý, không viết ở đây.

## Đầu vào, đầu ra

Đầu vào (chỉ đọc, không sửa): bài giảng chủ đề đã `approved` (`topic_lecture/topics/<mã>/`), V10 (`v10/KAIWA_CHANG_V10.jsonl`), hội thoại V11, từ vựng V12.

Đầu ra trong `kaiwa_skill/planning/kaiwa_ai/stages/<mã>/`:

| File | Ai viết | Ghi chú |
|---|---|---|
| `draft.json` | **Người viết** | Bản soạn duy nhất được sửa tay. |
| `scenarios.json` | Script (`check`) | JSON đúng hợp đồng, không sửa tay. |
| `_phu/brief.md` | Script (`build`) | Nguồn đã gom: nhóm tình huống, hội thoại, câu của người học, từ vựng. |
| `_phu/meta.json` | Script | Trạng thái `draft → checked → reviewed` (hoặc `needs_fix`, `blocked`). |
| `PREVIEW.html` | Script (`preview`) | Xem màn hình user và prompt cuối. |

## Lệnh

Từ gốc repo (Windows dùng `py -X utf8`):

```bash
S=.agents/skills/kaiwa-ai-scenario/scripts/ai_scenario.py
python3 -X utf8 $S queue --next 6      # chặng đang dở trước, rồi chặng chờ
python3 -X utf8 $S build <mã>          # dựng draft.json + brief.md
python3 -X utf8 $S check <mã>          # ghép scenarios.json, kiểm hợp đồng + cảnh báo biên tập
python3 -X utf8 $S preview <mã>        # PREVIEW.html
python3 -X utf8 $S review <mã>         # bản rà dạng text (skill kaiwa-ai-scenario-review)
python3 -X utf8 $S mark <mã> reviewed|needs_fix|blocked --note "..."
python3 -X utf8 $S status
python3 -X utf8 $S export              # gom chặng reviewed vào kaiwa_skill/harumii_export/kaiwa-ai/v1/
python3 -X utf8 $S site                # cập nhật trang GitHub Pages (docs/index.html)
```

**Trang GitHub Pages luôn hiện kết quả mới** (khi chạy trong repo; gói làm việc ở máy khác không có trang nên `mark` bỏ qua bước này). `mark` tự chạy `tools/build_review_site.py --kaiwa-ai` sau mỗi lần đổi trạng thái: mọi chặng `checked` hoặc `reviewed` còn đạt hợp đồng được nhúng vào `docs/index.html`. Entry nhóm hiện ở cuối từng nhóm trong "Thực hành tình huống"; entry cuối chặng hiện ở mục "Kaiwa AI cuối chặng". Chặng `checked` có nhãn "Chưa duyệt". Khi commit, stage cả `docs/index.html`. Chỉ dùng `--no-site` khi cố ý gom nhiều lần đổi trạng thái rồi chạy `site` một lần.

## Quy trình một chặng

1. `build <mã>`. Đọc `_phu/brief.md`, rồi đọc toàn bài giảng của chặng.
2. Với mỗi entry nhóm, đọc lại các hội thoại mẫu của nhóm trong brief. Hình dung một cuộc gặp **có lý do và thời lượng** để hai người nói được 10 phút quanh các chuyện của nhóm.
3. Điền `draft.json` theo thứ tự: `situation` → `persona` → `view` → `view.suggestions` → `view.vocabulary_ja` → rà `key_sentences_ja`.
4. Entry `stage` viết sau cùng: một người, một nơi bao được nhiều nhóm của chặng, có chỗ cho người học kể chuyện thật.
5. `check <mã>` đến khi 0 lỗi. Đọc từng cảnh báo; sửa hoặc giữ có lý do.
6. `preview <mã>`, tự rà một lượt theo checklist của skill `kaiwa-ai-scenario-review`.
7. Dừng ở trạng thái `checked`. Việc mark `reviewed` là của người rà.

## Quy tắc viết

**Cảnh và dữ kiện**
- Cảnh đủ rộng cho 10 phút, không hẹp đến mức nói vài câu là hết, không rộng đến mức không biết nói gì. Ví dụ "buổi hỏi chuyện nghề 40 phút trong giờ nghỉ trưa" thay vì "hỏi một câu về giờ làm".
- `facts_vi` 3–5 điều **cần thiết**: những gì người học có thể hỏi mà AI phải trả lời khớp bài và hội thoại mẫu. Dữ kiện là giả định để luyện, không nêu như thông tin thật về thủ tục, giá, luật. Chi tiết trang trí để AI tự ứng biến.
- Nhận xét có sẵn về người học (ví dụ của người hướng dẫn) viết như điều nhân vật chuẩn bị, kèm "để người học tự kể trước; nếu họ kể khác thì điều chỉnh theo lời họ".
- `threads_vi` 5–7 hướng viết rộng như chủ đề ("Chuyện chọn nghề."), không viết thành câu hỏi cụ thể. Có cả chuyện tự nhiên quanh quan hệ đó.
- `learner_role_vi` chỉ nêu vai cần cho cảnh. Không tuổi, năm học, tên, giới tính. Những gì người học mang đến cảnh (món đồ nào, chuyện gì) để người học tự nói: ghi "do người học tự kể, đừng đoán trước".
- **Cảnh dịch vụ, giao dịch** (quầy, tiệm, khách sạn): dễ thành chuỗi hỏi đáp một chiều. Mở rộng bằng lúc vắng khách hoặc có thời gian, chuyện quanh món đồ và dịp dùng, thói quen của người học, nghề và khu phố của nhân vật.
- **Hội thoại mẫu có nhánh rẽ, không tuyến tính hoặc lệch nhau** (giờ, trạng thái khác nhau giữa các cảnh): chọn một thời điểm cho cảnh, gom thành một dòng thời gian giả định; nhánh khác viết thành dữ kiện có điều kiện ("nếu người học hỏi…", "nếu đã…"). Mâu thuẫn đáng kể trong nguồn thì ghi vào BATCH_LOG mục "Cần chủ dự án quyết".
- Hội thoại mẫu có sẵn "vấn đề" của người học (vết còn thấy, đơn sai…) thì viết thành ví dụ có điều kiện bên AI, không đặt sẵn vấn đề lên màn hình user.

**Nhân vật**
- Tên cố định: `harumi` (nữ) hoặc `akio` (nam). Hồ sơ viết riêng cho từng entry; không chép hồ sơ entry khác, không giả định người học đã gặp nhân vật trước.
- `character` ưu tiên giới tính đối phương trong hội thoại mẫu (brief ghi sẵn). Được đổi khi vai không phụ thuộc giới tính, để chặng không toàn một nhân vật.
- `profile_vi` 1–2 câu, mở bằng "Trong cảnh này bạn là…": là ai (tuổi, nghề, quan hệ với người học) và tính cách, cách nói. Không dặn hành vi ("bạn sẽ khen…", "hơi lo…").
- `stories_vi` 0–2 chuyện riêng làm chất liệu. Tổng hồ sơ ≤ 450 ký tự.
- Không đặt tên khác cho nhân vật (kể cả tên Nhật như 伊藤さん trong câu mẫu): trong cuộc gọi nhân vật luôn là Harumi hoặc Akio.
- `register`: `casual` cho bạn bè, người nhà; `polite` mặc định; `business` cho nhân viên dịch vụ, đối tác, cấp trên khi cảnh cần trang trọng.
- Xưng hô tiếng Việt trên màn hình (anh, chị, cô, bác) theo tuổi và quan hệ trong hồ sơ, thống nhất trong cả entry.

**Màn hình user (`view`) là thiệp mời**
- `title_vi` gợi khoảnh khắc: "Bữa trưa với anh khóa trên làm kế hoạch sản phẩm".
- `profile_points_vi` 2–4 gạch đầu dòng ngắn về người sẽ gặp; khớp `profile_vi`; không lộ chuyện dùng làm teaser.
- `you_can_vi` 3–5 lời mời mở bằng động từ (Hỏi, Kể, Nói, Nhờ, Xin, Trả lời…). Có ít nhất một mục mời kể về mình. Không giả định người học có vấn đề hay quan điểm.
- `teaser_vi`: một điều thú vị chỉ lộ ra khi hỏi tới, phải có trong `stories_vi` hoặc `facts_vi`.

**Gợi ý cách nói (`view.suggestions`, 3–5 mục)**
- `example_ja`: chép nguyên một câu **của vai người học** trong bài giảng (danh sách trong brief, có ghi người nghe). Câu ⚠ chưa xác định vai thì tự kiểm. Chọn câu có người nghe giống đối phương của entry (nói với bạn thì thể thường, với nhân viên thì lịch sự).
- Ưu tiên câu không có tên riêng (brief đánh ⚠ tên riêng). Bản dịch `example.vi` hiện trên màn hình: tránh câu xưng "anh" khi nhân vật là Harumi, "chị, cô" khi là Akio, nếu có câu khác (script cảnh báo).
- `template_ja`: cắt từ chính `example_ja`, thay phần riêng (kể cả tên người) bằng `…` để người học điền chuyện thật. Phần còn lại giữ nguyên chữ, đúng thứ tự (script kiểm). Được bỏ trọn một vế câu ở đầu hoặc cuối. Câu đáp cố định thì được không có `…`.
- `when_vi`: phần viết sau "khi muốn", trung tính, không mở bằng "khi". Ví dụ "hỏi nên chuẩn bị gì trước một việc".
- Mỗi gợi ý một chức năng khác nhau, đều dùng được trong cảnh.

**Từ và câu then chốt**
- `vocabulary_ja` 8–15 từ trung tính về sự vật, việc làm trong cảnh, lấy trong danh sách V12 của brief. Không chọn từ mang đánh giá như 弱み, 苦手.
- `key_sentences_ja` 3–10 câu của vai người học, phải chứa mọi `example_ja`. Build đã điền sẵn theo nhóm (bỏ sẵn câu có tên riêng); bỏ thêm câu không hợp người nghe hoặc thời điểm của cảnh. Cần ít nhất hai câu ≤ 40 ký tự để chế độ Luyện tập có câu nhắc lại được; nhóm chỉ có câu dài thì giữ và ghi chú cho người rà.
- Nhóm có dưới 3 câu của người học (brief đánh ⚠): bổ sung bằng câu của người học ở nhóm khác trong cùng chặng nếu hợp cảnh; nếu cả chặng ít câu (ví dụ người học đóng vai nhân viên, câu nào cũng có tên khách), được dùng câu có tên, và khuôn gợi ý phải thay tên bằng `…`. Ghi lý do trong tin báo "xong" để người rà biết.
- Mẫu ngữ pháp và toàn bộ từ vựng của chặng do script tự đưa vào phần kiến thức.

**Tiếng Việt và tiếng Nhật**
- Tiếng Việt tự nhiên, không dịch sát: "anh khóa trên" chứ không "người đi trước". Không dùng tên nhân vật mẫu của hội thoại (Linh, Minh…).
- Không bịa tiếng Nhật: mọi câu tiếng Nhật đến từ bài giảng hoặc khuôn cắt ra từ đó. Từ Nhật trong ngoặc để làm rõ bối cảnh (先輩, OB訪問) được phép.

## Giới hạn

Độ dài và số mục theo hợp đồng mục 9 (`check` kiểm): tên ≤ 60; `profile_points_vi` 2–4 dòng ≤ 60; `you_can_vi` 3–5; `suggestions` 3–5; từ 8–15; `profile_vi` ≤ 300 và cùng `stories_vi` ≤ 450; `facts_vi` 3–5; `threads_vi` 5–7 (≤ 120 mỗi mục); `prompt_vi` ≤ 7.000.

## Chạy hàng loạt

- Root điều phối, giao mỗi sub-agent một chặng một lần, hai sub không giữ cùng mã.
- Sub chỉ ghi trong `kaiwa_skill/planning/kaiwa_ai/stages/<mã>/`, không dùng Git, không sửa hợp đồng, bài giảng, V11, V12 hay script.
- Root rà bằng skill `kaiwa-ai-scenario-review`, mark `reviewed` hoặc trả về kèm điểm cần sửa (tối đa 2 lần, quá thì `blocked --note`).
- Ghi `kaiwa_skill/planning/kaiwa_ai/BATCH_LOG.md`, mỗi mã một dòng (trạng thái, số entry, số lần sửa, ghi chú). Commit khoảng mỗi 10 chặng reviewed, stage đúng đường dẫn (kể cả `docs/index.html`), không `git add .`.
- Thấy lỗi ở bài giảng, V11 hay hợp đồng thì ghi vào mục "Cần chủ dự án quyết" của `BATCH_LOG.md`, không tự sửa nguồn.
