# Ghi chú biên tập – N4_予定です_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 〜予定です – Dự kiến, theo kế hoạch
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol high

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: lịch hoặc kế hoạch dự kiến.
- Hai cấu trúc nguyên gốc: V thể từ điển ＋ 予定です; N ＋ の ＋ 予定です. Thẻ 2 cũng bao gồm cụm thời gian như 11時までの.
- Một cách dùng. Các biến thể câu hỏi và quá khứ minh họa trong cùng chương.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Kế hoạch | 15 | 6 | 0 | 6 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc Câu 1 |
| 2 | 3.1 | 2 | Bài gốc Câu 3 |
| 3 | 3.1 | 2 | Bài gốc Câu 4 |
| 4 | 3.1 | 1 | Bài gốc Câu 5 |
| 5 | 3.1 | 1 | Bài gốc Câu 9 |
| 6 | 3.1 | 1 | Bài gốc Câu 11 |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | Anh ý | Anh ấy | Sửa chính tả câu dịch đã lược. |
| 2 | Năm nay bạn định dạy gì ở lớp này. | Năm nay bạn dự kiến dạy gì ở lớp này? | Câu 7 đã lược là câu hỏi. |
| 3 | Hôm nay dự định toàn bộ có bao nhiêu người đến. | Hôm nay dự kiến có tất cả bao nhiêu người đến ạ? | Giữ nghĩa 全部で và thêm dấu hỏi như câu Nhật. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 7月の終わりにドイツへ出張する予定です。 | Lịch công tác đã dự kiến |
| Chọn | 会議は11時までの予定です。 | Cụm chỉ mốc kết thúc ghép の |
| Chọn | 次の授業は文学の予定です。 | Tên môn học ghép の |
| Chọn | 卒業式は10時から始まる予定です。 | Sự kiện là chủ đề, hành động đứng thể từ điển |
| Chọn | 今日は全部で何人来る予定ですか？ | Hỏi số người theo lịch |
| Chọn | わたしは先生を訪ねる予定だった。 | Kể về kế hoạch từng có |
| Lược | Câu 2 và 6 | Gần trùng lịch đi du học; đã có một chuyến đi ở câu 1. |
| Lược | Câu 7–8 | Lời hỏi đã có câu 9, động từ dự định đã có nhiều cảnh. |
| Lược | Câu 10 và 13 | Cụm thời gian nối の đã có câu 3; giữ thêm danh từ tên môn ở câu 4. |
| Lược | Câu 12, 14–15 | Mốc thời gian và dự định cá nhân đã được minh họa. |

## 4. Quyết định đã tự đưa ra

- Đổi Yuki vì đã dùng ở bài それ・その・そう. Dò tên Tịnh và dùng lịch tập làm tình huống mới.
- Bỏ khoảng trắng chen giữa từ. Giữ giờ và mốc như bài gốc trong câu Nhật. Bẫy đối chiếu ý định cá nhân với lịch, dùng mức thường gặp.

## 5. Kết quả kiểm tra

- Tự thẩm định: đã rà sáu ví dụ, câu mẫu, câu bẫy và câu kết; đối chiếu trợ từ の, giờ, dạng câu hỏi và thời quá khứ.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
