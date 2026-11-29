# Ghi chú biên tập – N4_ThểCấmĐoán,CấmChỉtrongTiếngNhật_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: Thể Cấm Đoán, Cấm Chỉ trong Tiếng Nhật – Cấm hoặc nhắc đừng làm
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol high

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: cấm hoặc hô đừng làm.
- Cấu trúc nguồn: V từ điển ＋ な, một thẻ chung cả ba nhóm.
- Các tình huống biển cấm, hô gấp, lời nhắc trực tiếp và cổ vũ đều dùng chung dạng. Câu mẫu và câu kết tự viết thêm làm rõ nhóm III và nhóm II.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Lệnh cấm | 14 | 6 | 0 | 6 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc Câu 1 |
| 2 | 3.1 | 1 | Bài gốc Câu 3 |
| 3 | 3.1 | 1 | Bài gốc Câu 5 |
| 4 | 3.1 | 1 | Bài gốc Câu 8 |
| 5 | 3.1 | 1 | Bài gốc Câu 11 |
| 6 | 3.1 | 1 | Bài gốc Câu 14 |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | cầu thang máy | thang máy | Cách gọi thông dụng phù hợp với エレベーター. |
| 2 | Không được vứt rác. | Nếu dùng câu đã lược, có thể dịch Cấm vứt rác. | Giữ chức năng như chữ ngắn trên biển tùy tình huống. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 遅れるな。 | Nhắc thẳng về giờ đến |
| Chọn | エレベーターを使うな。 | Lời cấm dùng một phương tiện |
| Chọn | 入るな。 | Biển cấm vào |
| Chọn | 忘れるな。 | Nhắc không được quên điều quan trọng |
| Chọn | 走るな。 | Hô đừng chạy ở chỗ cần dừng |
| Chọn | あきらめるな。 | Cổ vũ dưới dạng đừng bỏ cuộc |
| Lược | Câu 2, 6–7, 9–10, 12–13 | Đã phủ cùng công thức với các cảnh rõ vai và hậu quả; câu 2 còn có よ ghi trong ngoặc tùy chọn. |
| Lược | 負けるな。 | Cổ vũ đã có あきらめるな, cách dịch “đừng bỏ cuộc” tự nhiên trong cảnh đã chọn. |

## 4. Quyết định đã tự đưa ra

- Giữ tên Ngà. Mở và kết ở cảnh ngăn mở cửa, để sức mạnh của lời nói có lý do.
- Giữ một cách dùng với nhiều ngữ cảnh; không cần ví dụ mới vì công thức và lớp ngữ cảnh đều có câu gốc.
- Bẫy đối chiếu な với なさい và nhắc ないでください khi cần lịch sự.
- Hậu kiểm đổi tên nhân vật chính từ Thảo sang Ngà vì tên cũ đã xuất hiện trong mở màn các bài trước.

## 5. Kết quả kiểm tra

- Tự thẩm định: đã rà sáu ví dụ, câu mẫu, câu bẫy và câu kết; kiểm động từ giữ thể từ điển, sắc thái của cấm và vị trí な.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
