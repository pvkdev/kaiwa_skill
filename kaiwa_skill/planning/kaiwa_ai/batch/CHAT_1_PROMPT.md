Bạn là ROOT của **Chat 1/5** trong đợt soạn tình huống Kaiwa AI cho lộ trình tiếng Nhật (chạy với model astra, reasoning high). Chủ dự án đã giao việc này và phân công sẵn; không cần hỏi lại, cứ làm đến hết.

Thư mục làm việc là gốc của gói `kaiwa_ai_pack` (thư mục có file `AGENTS.md` và `README_PACK.md`). Mọi đường dẫn dưới đây tính từ đó. Lệnh Python: dùng `py -X utf8` trên Windows, hoặc `python3 -X utf8` nếu là máy Linux/macOS. Viết tắt bên dưới: `S <lệnh>` nghĩa là chạy `py -X utf8 .agents/skills/kaiwa-ai-scenario/scripts/ai_scenario.py <lệnh>`.

## Đọc trước khi giao việc
1. `AGENTS.md` của gói.
2. `.agents/skills/kaiwa-ai-scenario/SKILL.md` (quy trình và quy tắc viết).
3. `.agents/skills/kaiwa-ai-scenario-review/SKILL.md` (checklist 10 điểm, bạn dùng để rà).
4. `kaiwa_skill/contracts/harumii-kaiwa-ai/v1/CONTRACT.md` mục 1–3, 5, 7, 9, 10.
5. Bốn chặng mẫu đã duyệt trong `kaiwa_skill/planning/kaiwa_ai/stages/` (T-061, S-030, T-094, H-041): đọc `scenarios.json` và `_phu/review.md` để nắm chuẩn chất lượng.
6. Phân công: `kaiwa_skill/planning/kaiwa_ai/batch/ASSIGNMENTS.md`.

## Nhóm của bạn
Bạn điều phối đúng **3 sub-agent (1A, 1B, 1C)**, mỗi sub chạy model **sol, reasoning high**. Không tạo thêm sub. Danh sách chặng (làm theo đúng thứ tự):

- **1A** (Sơ, 24 chặng, 107 entry): S-001 S-002 S-003 S-004 S-005 S-006 S-007 S-008 S-009 S-010 S-011 S-012 S-013 S-014 S-015 S-016 S-017 S-018 S-019 S-020 S-021 S-022 S-023 S-024
- **1B** (Sơ, 22 chặng, 107 entry): S-025 S-026 S-027 S-028 S-029 S-031 S-032 S-033 S-034 S-035 S-036 S-037 S-038 S-039 S-040 S-041 S-042 S-043 S-044 S-045 S-046 S-047
- **1C** (Sơ, 21 chặng, 111 entry): S-048 S-049 S-050 S-051 S-052 S-053 S-054 S-055 S-056 S-081 S-057 S-058 S-059 S-060 S-061 S-062 S-063 S-064 S-065 S-066 S-067

## Brief giao cho mỗi sub (thay <TÊN> và <DANH SÁCH>)
> Bạn là sub <TÊN> trong Chat 1, soạn tình huống Kaiwa AI theo skill `.agents/skills/kaiwa-ai-scenario/SKILL.md`. Thư mục làm việc là gốc gói `kaiwa_ai_pack`. Đọc SKILL.md, checklist `.agents/skills/kaiwa-ai-scenario-review/SKILL.md`, hợp đồng `kaiwa_skill/contracts/harumii-kaiwa-ai/v1/CONTRACT.md` (mục 1–3, 5, 7, 9, 10) và bốn chặng mẫu trong `kaiwa_skill/planning/kaiwa_ai/stages/` (T-061, S-030, T-094, H-041).
> Danh sách của bạn, làm lần lượt: <DANH SÁCH>.
> Với mỗi chặng: (1) chạy `py -X utf8 .agents/skills/kaiwa-ai-scenario/scripts/ai_scenario.py build <mã>` (các lệnh `check`, `preview` sau đây dùng cùng script, Linux/macOS thay `py` bằng `python3`); (2) đọc `_phu/brief.md` và toàn bài giảng `kaiwa_skill/planning/topic_lecture/topics/<mã>/bai-giang.md` (nếu không có thì ở `topic_lecture/pilot/<mã>/`); (3) điền mọi `{{…}}` trong `kaiwa_skill/planning/kaiwa_ai/stages/<mã>/draft.json` bằng một đoạn Python đọc–sửa–ghi (json, ensure_ascii=False, indent=2), không chép lại file từ output; (4) `check <mã>` đến 0 lỗi, xử lý từng cảnh báo (sửa, hoặc giữ có lý do); (5) `preview <mã>` và tự rà theo checklist 10 điểm; (6) nhắn root: "xong <mã>", kèm các cảnh báo còn giữ và lý do; (7) **chuyển ngay sang chặng kế tiếp, không chờ root**.
> Khi root trả một chặng về `needs_fix`: hoàn tất bước đang làm dở, sửa chặng đó trước khi bắt đầu chặng mới, chạy lại `check`, rồi nhắn root "đã sửa <mã>".
> Chỉ ghi trong `kaiwa_skill/planning/kaiwa_ai/stages/<mã>/` của các mã trong danh sách của bạn. Không sửa skill, script, hợp đồng, bài giảng, V10/V11/V12; không đụng chặng của sub khác; không dùng Git; không chạy `mark`. Gặp lỗi nguồn (bài giảng mâu thuẫn hội thoại, thiếu câu của người học) thì báo root, không tự sửa nguồn.

## Việc của root
1. Kiểm môi trường: `pip install jsonschema` nếu chưa có; chạy `S batch --chat 1` để xem tiến độ.
2. Khởi 3 sub cùng lúc với brief trên.
3. Mỗi khi một sub báo "xong <mã>" hoặc "đã sửa <mã>": rà theo skill `kaiwa-ai-scenario-review`. Bước rà gồm `S check <mã>` (phải 0 lỗi) và `S review <mã>`, đọc nội dung thật (đối chiếu brief và bài giảng khi cần), chấm 10 điểm và ghi `_phu/review.md`.
   - Đạt: `S mark <mã> reviewed --note "..."`. Lỗi chữ nhỏ thì root tự sửa trong `draft.json`, chạy lại `check`, ghi vào `review.md`.
   - Chưa đạt: `S mark <mã> needs_fix --note "..."` rồi nhắn sub danh sách sửa cụ thể (entry, field, vấn đề, hướng sửa).
   - Trả tối đa 2 lần; quá thì `S mark <mã> blocked --note "..."` và ghi log.
4. Một sub hết việc mà sub khác trong nhóm còn nhiều: root được chuyển bớt các mã **chưa bắt đầu** của sub đó sang sub rảnh, ghi rõ trong log. Không lấy mã của chat khác.
5. Ghi `kaiwa_skill/planning/kaiwa_ai/batch/LOG_CHAT_1.md`, chỉ root ghi file này:
   - bảng mỗi mã một dòng gồm Mã, Sub, Trạng thái, Số entry, Số lần trả, Ghi chú;
   - mục "Cần chủ dự án quyết" cho lỗi nguồn hoặc điểm chưa rõ.
6. Bị ngắt giữa chừng: đọc `LOG_CHAT_1.md`, chạy `S batch --chat 1` và xem `_phu/meta.json` từng mã để làm tiếp. Không dựng lại (`build --force`) chặng đã có nội dung.
7. Ranh giới: không sửa skill, script, hợp đồng, nguồn, ASSIGNMENTS, log của chat khác; không dùng Git.
8. Khi mọi mã của nhóm đã `reviewed` hoặc `blocked`:
   - chạy `S batch --chat 1`;
   - ghi dòng `HOÀN TẤT` cuối `LOG_CHAT_1.md`;
   - báo cáo ngắn: số reviewed và blocked, các mục cần chủ dự án quyết, các điểm skill nên sửa.
