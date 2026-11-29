# Minna N5–N4 · Dữ liệu chuẩn bị nhập Harumii

`bindings.json` lưu một quyết định cho mỗi cặp (số bài, ID mục ngữ pháp VNJPClub). `pool_id` là UUID bài giảng đã có. Khi một mục nguồn cần nhiều bài để dạy đủ, `supporting_pool_ids` liệt kê những UUID còn lại. `new_entry` trỏ bài giảng mới bằng khóa biên tập ổn định, cấp, tên và file Markdown. Mỗi bài giảng trong một bài Minna có một node học và một entry giáo trình. `evidence` ghi nội dung đối chiếu.

Các Markdown biên tập nằm ở [authored/grammar-upload/minna-mapped](../grammar-upload/minna-mapped/). Mỗi UUID có một file ở cấp gốc N5 hoặc N4. `editorial-review.json` ghi kết quả đối chiếu từng bài đã được map. ZIP bài giảng dùng hợp đồng của [Biên soạn với AI](../../materials/grammar/HUONG-DAN-AI.md).

Ở revision 1, 283 mục được gắn vào 145 UUID. ZIP Markdown của đợt đó có 96 bài đã chỉnh so với bản biên tập trước và 49 bài giữ sau đối chiếu. Revision 2 bổ sung 29 bài giảng cho 35 mục còn lại, gồm 20 bài N5 và 9 bài N4. Bài 08 gộp phần giới thiệu hai loại tính từ với cách lập câu. Bài 08 và 09 dùng chung bài `どんな`. Bài 22 gộp năm mục mệnh đề bổ nghĩa thành một bài gồm năm phần. Các file mới nằm trong [authored/grammar-upload/minna-missing](../grammar-upload/minna-missing/) và dùng `id: new`. Harumii cấp UUID thực khi admin bấm **Áp dụng** trong **Biên soạn với AI**.

## Gói giáo trình và lộ trình

Hai ZIP giáo trình lưu unit, entry ngữ pháp, nhóm bài tập thuộc unit và tài nguyên hiện có. ZIP lộ trình lưu thứ tự node và khóa tham chiếu đến unit, entry hoặc exercise. Nội dung bài 39 giữ đúng thứ tự node và bài tập của bản pilot. Trong các bài khác, nhóm luyện nhiều mẫu đặt sau node cuối cùng cần học. Bài tập dùng ID hiện có, giữ payload theo editor gốc.

Tên định dạng `minna-mapped-draft/v1` là định dạng bàn giao nội bộ cho bước làm importer. ZIP có `manifest.json` chứa phiên bản, revision, phạm vi và SHA-256 của từng thành phần. Bản hợp đồng `harumii-minna/v1` hiện có dành cho scope luyện ngữ pháp của một bài. Các gói này vẫn cần bộ đọc toàn khóa và cơ chế resolve khóa ngay trên môi trường Harumii đích.

- Trong ZIP giáo trình, `units/NN.json` là đơn vị theo bài. `grammar_entries[].pool_entry_id` là UUID của bài đã có. Với bài mới, importer tương lai cần đối chiếu khóa `new_entry.key` với bài đã áp dụng bằng cặp `new_entry.level` và `new_entry.name`, rồi lưu UUID thực. Đường dẫn `grammar_entries[].file` tính từ gốc ZIP Markdown tương ứng. `exercises[].items` giữ câu luyện và payload editor. `exercises[].files` trỏ vào tệp nội dung cùng ZIP giáo trình. Bảng từ cũng nằm trong ZIP giáo trình tương ứng.
- Trong ZIP lộ trình, `Minna-N5/lessons/NN.json` hoặc `Minna-N4/lessons/NN.json` dùng khóa biên tập `unit_id`, `entry_id`, `exercise_id`. Dữ liệu phía app cần resolve chúng sang GUID của môi trường đích.
- Node và bài tập đang chờ áp dụng bài giảng mới dùng trạng thái `pending_library_import`. Nội dung kỹ năng chưa có tệp nguồn dùng `pending_source`. Video hội thoại dự kiến mang `planned`. Danh sách tập trung nằm trong `coverage.json` bên cạnh các ZIP.

Các gói draft giữ đủ 50 unit và 1.744 câu luyện ngữ pháp. Nguồn chuẩn hóa hiện có shadowing, nghe và hội thoại ở bài 01 và 39, đọc và Mondai ở bài 39. Các node kỹ năng ngoài phần này giữ trạng thái chờ nguồn.

Chạy từ `kaiwa_skill/minna-n5-n4`. Dựng thư mục nguồn bằng `collect_curricula.py` của skill `minna-harumii-batch` nếu cần. Truyền thư mục bài 39 trên nhánh Harumii làm đối chiếu và dùng thư mục đầu ra mới.

```powershell
py -X utf8 scripts/minna_batch.py <thu-muc-pilot-bai-39> --revision 2 --output exports/minna-batch/r0002
py -X utf8 scripts/grammar_upload.py authored/grammar-upload/minna-missing exports/minna-batch/r0002/minna-new-grammar.zip
```
