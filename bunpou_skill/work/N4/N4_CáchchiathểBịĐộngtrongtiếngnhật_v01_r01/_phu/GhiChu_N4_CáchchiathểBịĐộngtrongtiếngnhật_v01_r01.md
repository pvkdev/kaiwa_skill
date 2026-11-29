# Ghi chú biên tập – N4_CáchchiathểBịĐộngtrongtiếngnhật_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 受身形 – Cách chia thể bị động
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol (high)

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: 受身形 – Cách chia thể bị động
- Các dòng cấu trúc trong bài gốc: Nhóm I đổi âm hàng い trước ます sang hàng あ và thêm れます, riêng い đổi thành わ. Nhóm II bỏ ます và thêm られます. Nhóm III します → されます／来ます → 来られます.
- Gán thẻ cấu trúc cho từng cách dùng: Một cách dùng. Tách nhánh い → わ thành thẻ 2 để người học thấy rõ ngoại lệ nhóm I. Hai động từ nhóm III nằm chung một thẻ, đều có ví dụ.
- Cách nói thường gặp: Bài gốc không tách mục này.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Tạo động từ bị động | 2 | 2 | 3 | 5 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 3 | Bài gốc câu 1 |
| 2 | 3.1 | 1 | Bài gốc câu 2 |
| 3 | 3.1 | 2 | MỚI – Phủ trường hợp 使います có い → わ mà hai câu bài gốc chưa minh họa. |
| 4 | 3.1 | 4 | MỚI – Phủ biến thể します của nhóm III bằng động từ ghép. |
| 5 | 3.1 | 4 | MỚI – Phủ 来ます và cho thấy tiếng Việt có thể diễn đạt bằng ‘làm mình’. |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 私は先生にほめられました。 | Phủ nhóm II với hành động mang sắc thái tích cực. |
| Chọn | この本は多くの人に読まれています。 | Phủ nhóm I thường và luyện chia thể て sau khi tạo dạng bị động. |
| MỚI | この部屋では、英語も使われています。 | Phủ trường hợp 使います có い → わ mà hai câu bài gốc chưa minh họa. |
| MỚI | この部屋はもう予約されています。 | Phủ biến thể します của nhóm III bằng động từ ghép. |
| MỚI | 夜中に友だちに来られて、眠れませんでした。 | Phủ 来ます và cho thấy tiếng Việt có thể diễn đạt bằng ‘làm mình’. |

## 4. Quyết định đã tự đưa ra

- Giữ nguyên hai câu ví dụ của bài gốc. Thêm ba câu để phủ い → わ và từng biến thể của nhóm III.
- Dùng tên và nghề của Doãn. Chọn một lời khen cho mục mở/kết để cho thấy bị động không đồng nghĩa với sắc thái tiêu cực.
- Đổi tên nhân vật chính khi hậu kiểm để tránh trùng với bài khác trong cùng lượt Minna.
- Cách chia được trình bày từ dạng ます như bài gốc. Nhắc việc chia tiếp sau khi tạo dạng bị động ở phần tổng kết.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã đối chiếu 2 câu bài gốc, 3 câu thêm, câu mẫu, câu bẫy và câu kết. Thu phần tô Nhật về dấu bị động, tách khỏi âm biến đổi ở gốc và phần chia thời. Trong cảnh của Doãn, nói rõ vai người đồng nghiệp hướng dẫn để khớp 先輩.
- validate.py: ĐẠT – 0 lỗi, 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
