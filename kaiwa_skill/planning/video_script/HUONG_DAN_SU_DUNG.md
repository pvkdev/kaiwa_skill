# Hướng dẫn làm video Kaiwa bằng NotebookLM

Mỗi chủ đề (S-, T-, H-) và mỗi chuyên đề Speak Japanese (sj-…) có **một video**. NotebookLM dựng video từ hai nguồn:

| File | Dùng để | Tải lên NotebookLM? |
| --- | --- | --- |
| `guide_kaiwa.md` (dùng chung) | Quy tắc giọng và cách trình bày màn hình | **1 lần duy nhất** cho cả notebook |
| `bai/<mã>/KichBan_<mã>.md` | Nội dung một chủ đề | Mỗi video một file, làm xong thì xóa |
| `bai/<mã>/TuyChinh_<mã>.txt` | Đoạn dán vào ô tùy chỉnh khi tạo video | Không tải lên, **dán** vào ô tùy chỉnh |
| `HuongDan.html` | Trang làm việc: danh sách, 4 bước, nút copy | Không (mở bằng trình duyệt) |
| `series.json` | Thiết lập chung cả series (ngôn ngữ, định dạng, phong cách hình) | Không |
| `bai/<mã>/_phu/` | meta, nhật ký, dữ liệu cho trang | Không |

## 0. Thiết lập 1 lần

1. Mở `series.json`, điền phong cách hình bạn chọn cho cả series (ví dụ `"Whiteboard"`, `"Anime"`):

   ```json
   {
     "ngon_ngu": "Tiếng Việt",
     "dinh_dang": "Explainer",
     "phong_cach_hinh_anh": "Anime"
   }
   ```

   Sửa xong chạy `py -X utf8 .agents/skills/kaiwa-video-script/scripts/video.py site` rồi F5 trang.
2. Mở **`HuongDan.html`** bằng trình duyệt (bấm đúp file, không cần mạng hay server) và để sẵn một tab. Phần **Thiết lập NotebookLM – chỉ làm 1 lần** ở đầu trang:
   - Tạo một notebook dùng chung, ví dụ `Kaiwa – Video chủ đề`.
   - Tải lên `guide_kaiwa.md` (nút "Copy đường dẫn guide_kaiwa.md", dán vào ô tên file của hộp chọn file). Giữ nguồn này cố định.

   Bấm tiêu đề phần thiết lập để thu gọn; trang nhớ lựa chọn.

## 1. Làm video một chủ đề (4 bước)

Chọn chủ đề trong danh sách bên trái (có tab Tất cả, Sơ, Trung, Thượng, Chuyên đề; ô tìm kiếm; sắp xếp theo thứ tự lộ trình, mới nhất hoặc theo tên). Làm lần lượt:

1. **Thêm Kịch bản vào notebook.** Nút "Copy đường dẫn thư mục", rồi NotebookLM: Add sources → Upload → dán vào ô tên file, Enter, chọn `KichBan_<mã>.md`. Hoặc nút "Copy nội dung Kịch bản" rồi Add sources → Copied text.
2. **Chỉ tick 2 nguồn:** `guide_kaiwa.md` và kịch bản của chủ đề này.
3. **Tạo video:** Studio → Video Overview → biểu tượng bút chì → chọn ngôn ngữ, định dạng, phong cách hình như bảng trên trang → nút "Copy text tùy chỉnh" và dán vào ô mô tả trọng tâm → Generate.
4. **Tải video và dọn nguồn.** Đặt tên file bằng nút "Copy tên file video" (`<mã>.mp4`), rồi xóa nguồn kịch bản vừa dùng khỏi notebook, giữ lại guide.

Tick "Xong" sau mỗi bước. Đủ 4 bước thì chủ đề có nhãn "✓ Đã làm" (lưu trên trình duyệt này). Bên phải có các tab: **Kịch bản** (xem trước, câu Nhật tô màu), **Text tùy chỉnh**, **Guide chung**, **Bài giảng** (bài giảng text mà kịch bản chuyển thể từ đó), **Nhật ký** (trạng thái và lịch sử).

Phím `/` nhảy vào ô tìm kiếm, Enter mở kết quả đầu tiên. Tick "Ẩn bài đã làm video" để chỉ còn chủ đề chưa làm.

Chủ đề chưa duyệt (đang dở, đã kiểm chờ duyệt, cần sửa, bị chặn) có nhãn riêng trong danh sách và dòng cảnh báo ở đầu trang chi tiết. Chỉ đưa vào NotebookLM các chủ đề đã duyệt.

## 2. Soạn kịch bản mới (khi có bài giảng mới)

Chạy từ gốc repo (Linux/macOS: `python3 -X utf8`; Windows: `py -X utf8`), viết tắt `V` là `.agents/skills/kaiwa-video-script/scripts/video.py`:

```bash
V=.agents/skills/kaiwa-video-script/scripts/video.py
python3 -X utf8 $V queue --next 10      # hàng đợi
python3 -X utf8 $V build S-082          # dựng khung kịch bản từ bài giảng đã duyệt
# người viết điền các chỗ {{…}} trong bai/S-082/KichBan_S-082.md
python3 -X utf8 $V check S-082          # kiểm; đạt thì sinh TuyChinh_S-082.txt
python3 -X utf8 $V mark S-082 reviewed --note "…"   # người rà (khác người viết) ghi kết quả
python3 -X utf8 $V status
```

`check` và `mark` tự cập nhật dữ liệu cho trang. Bấm **F5** trang `HuongDan.html`: chủ đề vừa làm xong được chọn sẵn.

**Sửa tay file Kịch bản** (hoặc đổi `series.json`, `guide_kaiwa.md`) mà không chạy `check` → chạy `video.py site` rồi F5, nếu không trang vẫn hiện nội dung cũ.

Quy tắc viết đầy đủ nằm ở `.agents/skills/kaiwa-video-script/SKILL.md`. Chạy hàng loạt: `CODEX_PROMPT.md` và mục "Chạy hàng loạt" của SKILL. Nhật ký đợt chạy và các điểm chờ chủ dự án quyết: `BATCH_LOG.md`.

## 3. Mở AI theo từng công cụ

Dùng skill `kaiwa-video-script` (đã có trong `.agents/skills/`). Mở thư mục repo `kaiwa_skill` rồi:

- **Claude Code:** `claude` → "Dùng kaiwa-video-script, soạn kịch bản chủ đề S-082".
- **Codex:** `codex` → dán tin nhắn tương tự; Codex tự đọc `AGENTS.md`.
- Công cụ khác: gửi kèm "Đọc AGENTS.md và .agents/skills/kaiwa-video-script/SKILL.md rồi làm theo cho chủ đề S-082".

## 4. Các yêu cầu hay dùng với AI

| Muốn | Nói với AI |
| --- | --- |
| Video quá dài | `Rút lời giảng của kịch bản T-142, giữ nguyên câu Nhật` |
| Trang báo nhãn "Cần sửa" | `Sửa kịch bản <mã> theo ghi chú trong nhật ký, rồi check` |
| Lời đọc nghe như văn viết | `Viết lại Lời kể và Lời giảng của <mã> thành văn nói ngắn, không thêm ý` |
| Bài giảng có lỗi | Ghi vào `BATCH_LOG.md` mục "Cần chủ dự án quyết"; kịch bản không sửa bài giảng |

## 5. Khi video NotebookLM chưa đạt

| Vấn đề | Nguyên nhân thường gặp | Cách xử lý |
| --- | --- | --- |
| Bỏ bớt câu | Kịch bản dài | Tạo lại 1–2 lần; vẫn bỏ thì nhờ AI rút lời giảng |
| Giọng khô | NotebookLM tạo ngẫu nhiên mỗi lần | Tạo lại |
| Đọc câu Nhật lơ lớ | Giọng tiếng Việt đọc câu Nhật | Lồng tiếng câu Nhật bằng giọng Nhật ở hậu kỳ |
| Nhắc "theo tài liệu…", "kịch bản" | Thiếu text tùy chỉnh | Kiểm tra đã dán "Copy text tùy chỉnh" |
| Hiện chữ nhãn như "Nhật:", "Lời giảng:" | NotebookLM bỏ qua quy tắc hiển thị | Kiểm tra đã dán text tùy chỉnh, tải lại `guide_kaiwa.md` bản mới, tạo lại |
| Video trộn nội dung chủ đề khác | Notebook còn tick kịch bản cũ | Chỉ tick guide + kịch bản chủ đề này; xóa kịch bản cũ sau khi làm xong |

Khi sửa `guide_kaiwa.md` (sau khi test video): xóa nguồn guide cũ trong notebook rồi tải lại bản mới. Mọi kịch bản phải khớp các nhãn và lộ trình trong guide.

## 6. Mang sang máy khác

Trang tự tính đường dẫn lúc mở, nên copy cả thư mục `kaiwa_skill/planning/video_script/` (giữ nguyên `HuongDan.html`, `guide_kaiwa.md`, `series.json`, thư mục `bai/`) sang máy khác vẫn chạy: mở `HuongDan.html` là thấy. Tiến độ "Đã làm" lưu trên trình duyệt nên không đi theo thư mục. Muốn dựng lại dữ liệu trang trên máy mới cần cả repo (script `video.py site` đọc bài giảng và lộ trình V10) và Python 3.8+.
