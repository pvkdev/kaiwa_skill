# Video Kaiwa – kịch bản NotebookLM

Bộ kịch bản video cho 365 chủ đề và chuyên đề của lộ trình Kaiwa (293 chủ đề S-/T-/H-, 72 chuyên đề Speak Japanese sj-…), chuyển thể từ bài giảng text đã duyệt. Cách làm video: [HUONG_DAN_SU_DUNG.md](HUONG_DAN_SU_DUNG.md).

| Mục | Vai trò |
| --- | --- |
| `HuongDan.html` | Trang làm việc. Mở bằng trình duyệt, F5 sau mỗi lần có kịch bản mới |
| `guide_kaiwa.md` | Quy tắc dựng video, tải lên NotebookLM 1 lần |
| `series.json` | Ngôn ngữ, định dạng, phong cách hình cho cả series |
| `bai/<mã>/KichBan_<mã>.md` | Kịch bản của chủ đề, tải lên NotebookLM mỗi video |
| `bai/<mã>/TuyChinh_<mã>.txt` | Đoạn dán vào ô tùy chỉnh video |
| `bai/<mã>/_phu/` | `meta.json` (trạng thái, lịch sử), `data.js` (dữ liệu cho trang) |
| `bai/_index.js` | Danh sách mọi chủ đề cho trang (sinh tự động) |
| `BATCH_LOG.md` | Nhật ký các đợt chạy, các điểm chờ chủ dự án quyết |
| `CODEX_PROMPT.md` | Prompt chạy hàng loạt |

Công cụ và quy tắc soạn: `.agents/skills/kaiwa-video-script/` (`SKILL.md`, `scripts/video.py`, `scripts/build_site.py`).
Lệnh: `video.py build | check | mark | queue | status | site`. `check` và `mark` tự cập nhật dữ liệu trang; `site` dựng lại toàn bộ.

File trong `bai/*/_phu/data.js` và `bai/_index.js` do `video.py` sinh, không sửa tay.
