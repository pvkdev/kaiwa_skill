# Ghi chú biên tập – N4_Câuhỏilựachọncó–không「〜かどうか」_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 〜かどうか – Có… hay không
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol (high)

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: 〜かどうか – Có… hay không
- Các dòng cấu trúc trong bài gốc: V／Aい thể thường ＋ かどうか、〜. Aな／N ở hiện tại khẳng định bỏ だ ＋ かどうか、〜.
- Gán thẻ cấu trúc cho từng cách dùng: Bốn nhánh chia thành ba thẻ. Thẻ 3 có cả tính từ な và danh từ. Chọn V hiện tại, V quá khứ, tính từ い và cặp Aな／N, giữ thêm câu về quyết định.
- Cách nói thường gặp: Bài gốc không tách mục này.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Lồng câu hỏi có–không vào câu lớn | 19 | 6 | 0 | 6 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc câu 3 |
| 2 | 3.1 | 2 | Bài gốc câu 6 |
| 3 | 3.1 | 3 | Bài gốc câu 9 |
| 4 | 3.1 | 3 | Bài gốc câu 12 |
| 5 | 3.1 | 1 | Bài gốc câu 15 |
| 6 | 3.1 | 1 | Bài gốc bổ sung câu 5 |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 山田さんがパーティーに来るかどうかわかりません。 | Lồng một câu hỏi về việc có đến hay không. |
| Chọn | このケーキはおいしいかどうか食べてみてください。 | Gắn trực tiếp với tính từ い và vế nhờ thử. |
| Chọn | 何年も彼に会っていないので、彼は元気かどうかわかりません。 | Tính từ な và lý do mở đầu với ので. |
| Chọn | その話は本当かどうか教えてください。 | Danh từ 本当 và lời nhờ ở cuối. |
| Chọn | リンさんは先生と話したかどうか知っていますか。 | Phủ động từ quá khứ trong cụm lồng và câu lớn cũng là câu hỏi. |
| Chọn | 転職するかどうか、まだ決まっていない。 | Minh họa vế sau là quyết định chưa chốt và lời thân mật. |
| Lược | Câu 1, 2, 4, 5, 7, 8, 10, 11, 13, 14 | Các vế tách riêng để phân tích; giữ câu đã ghép đúng mục tiêu. |
| Lược | Câu bổ sung 1–4 và 6–14 | Đã đủ sáu câu. Các ví dụ còn lại trùng dạng hoặc có từ vựng khó hơn cho cùng cấu trúc. |

## 4. Quyết định đã tự đưa ra

- Chọn tên mẫu hiển thị 〜かどうか từ tiêu đề mô tả của bài gốc.
- Dùng tên Viễn và sở thích câu cá. Việc thời tiết chưa rõ tạo hai khả năng thực sự và dẫn vào mẫu.
- Đổi tên nhân vật chính khi hậu kiểm để tránh trùng với bài khác trong cùng lượt Minna.
- Giữ thứ tự các câu ghép gốc, rồi đến một ví dụ bổ sung để chốt với 決まっていない.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát 6 câu gốc, câu mẫu, câu bẫy và câu kết. Kiểm cách nối sau 本当 và 元気, thời của 話した, và sự khác nhau giữa câu có–không với 何分…か. Tình huống mở và kết đều nói cùng chuyến đi câu chưa chốt.
- validate.py: ĐẠT – 0 lỗi, 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
