# Minna N5–N4 · Dữ liệu chuẩn bị nhập Harumii

`bindings.json` lưu một quyết định cho mỗi cặp (số bài, ID mục ngữ pháp VNJPClub). `pool_id` là UUID bài giảng đã có. Khi một mục nguồn cần nhiều bài để dạy đủ, `supporting_pool_ids` liệt kê những UUID còn lại. Mỗi UUID trong một bài Minna có một node học và một entry giáo trình. `evidence` ghi nội dung đối chiếu hoặc lý do thiếu.

Các Markdown biên tập nằm ở [authored/grammar-upload/minna-mapped](../grammar-upload/minna-mapped/). Mỗi UUID có một file ở cấp gốc N5 hoặc N4. `editorial-review.json` ghi kết quả đối chiếu từng bài đã được map. ZIP bài giảng dùng hợp đồng của [Biên soạn với AI](../../materials/grammar/HUONG-DAN-AI.md).

Bản này đã rà 318 mục ngữ pháp của 50 bài. Có 283 mục được gắn vào 145 UUID, tạo thành 205 node ngữ pháp trên lộ trình. ZIP Markdown có 145 bài, gồm 96 bài đã chỉnh so với bản biên tập trước và 49 bài đã đủ nội dung sau khi đối chiếu. Đã kiểm toàn bộ ZIP bằng bộ kiểm hợp đồng và hàm đọc Markdown của Harumii với bản xuất pool local.

## Gói giáo trình và lộ trình

Hai ZIP giáo trình lưu unit, entry ngữ pháp, nhóm bài tập thuộc unit và tài nguyên hiện có. ZIP lộ trình lưu thứ tự node và khóa tham chiếu đến unit, entry hoặc exercise. Nội dung bài 39 giữ đúng thứ tự node và bài tập của bản pilot. Trong các bài khác, nhóm luyện nhiều mẫu đặt sau node cuối cùng cần học. Bài tập dùng ID hiện có, giữ payload theo editor gốc.

Tên định dạng `minna-mapped-draft/v1` là định dạng bàn giao nội bộ cho bước làm importer. ZIP có `manifest.json` chứa phiên bản, revision, phạm vi và SHA-256 của từng thành phần. Bản hợp đồng `harumii-minna/v1` hiện có dành cho scope luyện ngữ pháp của một bài. Các gói này vẫn cần bộ đọc toàn khóa và cơ chế resolve khóa ngay trên môi trường Harumii đích.

- Trong ZIP giáo trình, `units/NN.json` là đơn vị theo bài. `grammar_entries[].pool_entry_id` là UUID dùng để resolve pool. Đường dẫn `grammar_entries[].file` tính từ gốc ZIP Markdown riêng. `exercises[].items` giữ câu luyện và payload editor. `exercises[].files` trỏ vào tệp nội dung cùng ZIP giáo trình. Bảng từ cũng nằm trong ZIP giáo trình tương ứng.
- Trong ZIP lộ trình, `Minna-N5/lessons/NN.json` hoặc `Minna-N4/lessons/NN.json` dùng khóa biên tập `unit_id`, `entry_id`, `exercise_id`. Dữ liệu phía app cần resolve chúng sang GUID của môi trường đích.
- Mục chưa có bài giảng tương đương trong pool dùng `pending_grammar`, và bài tập cần mẫu đó mang `pending_pool_binding`. Nội dung kỹ năng chưa có tệp nguồn dùng `pending_source`. Video hội thoại dự kiến mang `planned`. Danh sách tập trung nằm trong `coverage.json` bên cạnh các ZIP.

Các gói draft giữ đủ 50 unit, 1.744 câu luyện ngữ pháp và 35 mục đang chờ bài tương ứng trong pool. Nguồn chuẩn hóa hiện có shadowing, nghe và hội thoại ở bài 01 và 39, đọc và Mondai ở bài 39. Các node kỹ năng ngoài phần này giữ trạng thái chờ nguồn.

Chạy từ `kaiwa_skill/minna-n5-n4`. Dựng thư mục nguồn bằng `collect_curricula.py` của skill `minna-harumii-batch` nếu cần. Truyền thư mục bài 39 trên nhánh Harumii làm đối chiếu và dùng thư mục đầu ra mới.

```powershell
py -X utf8 scripts/minna_batch.py <thu-muc-pilot-bai-39> --output exports/minna-batch/r0001
py -X utf8 scripts/grammar_upload.py authored/grammar-upload/minna-mapped exports/minna-batch/r0001/minna-mapped-grammar.zip
```
