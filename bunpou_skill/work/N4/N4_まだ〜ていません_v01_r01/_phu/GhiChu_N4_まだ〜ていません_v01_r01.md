# Ghi chú biên tập – N4_まだ〜ていません_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: まだ〜ていません – Vẫn chưa xảy ra hoặc chưa xong
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol high

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: việc vẫn chưa xảy ra hoặc chưa xong tới hiện tại.
- Cấu trúc: まだ ＋ Vて ＋ いません／いない. Một cách dùng, một thẻ; giữ dạng thân mật trong một ví dụ.
- Câu hỏi có もう là tiền đề cho các câu đáp. Đối chiếu まだ khẳng định ở bẫy để người học nghe được vai trò của đuôi.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Chưa xảy ra/chưa xong | 9 | 6 | 0 | 6 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc Câu 1 |
| 2 | 3.1 | 1 | Bài gốc Câu 2 |
| 3 | 3.1 | 1 | Bài gốc Câu 4, có lời hỏi ở câu 3 |
| 4 | 3.1 | 1 | Bài gốc Câu 8, có lời hỏi ở câu 7 |
| 5 | 3.1 | 1 | Bài gốc Câu 12, có lời hỏi ở câu 11 |
| 6 | 3.1 | 1 | Bài gốc Câu 14 |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | Hành lý vẫn chưa đến. | Kiện hàng vẫn chưa tới. | 荷物 trong cảnh giao hàng là kiện hàng; giữ đúng việc chưa được giao tới. |
| 2 | Chưa, tôi vẫn chưa gửi. Ngày mai tôi sẽ gửi. | Chưa, em vẫn chưa nộp. Ngày mai em sẽ nộp. | 提出 đặt trọng tâm vào việc nộp chính thức, phù hợp tình huống báo cáo. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 荷物がまだ届いていません。 | Sự việc chưa xảy ra, còn chờ giao đồ |
| Chọn | そのこと、まだ決まっていません。 | Chưa có kết quả quyết định |
| Chọn | いいえ、まだ終わっていません。 | Chưa hoàn thành vào lúc hỏi |
| Chọn | いいえ、まだ寝ていません。 | Hành động chưa xảy ra |
| Chọn | いいえ、まだ提出していません。明日、提出します。 | Nêu mốc dự định sau khi báo chưa nộp |
| Chọn | そのこと、まだ彼女に聞いていない。 | Dạng thường ていない |
| Lược | Câu 3, 5, 7, 9, 11 | Lời hỏi không mang mẫu. Giữ bối cảnh hỏi trong những câu đáp được chọn. |
| Lược | いいえ、まだ来ていません。 | Đã có việc chưa tới ở kiện hàng và câu mẫu xe buýt. |
| Lược | いいえ、まだ見ていません。 | Đã có câu đáp lịch sự ở các cảnh khác. |
| Lược | まだ昼ごはんを食べていない。 | Dạng thân mật đã có ở câu 14, tránh lặp với ví dụ ăn trưa trong bài phân biệt もう／まだ. |

## 4. Quyết định đã tự đưa ra

- Đổi Takeshi vì đã dùng ở bài たら. Kiểm tên Bạch chưa có trong work, lấy mẻ bánh đang nướng làm mốc chưa hoàn tất.
- Phân biệt chưa xảy ra và chưa xong bằng hai tình huống. Không tách một dạng câu thành hai chương vì cùng nghĩa chờ kết quả.

## 5. Kết quả kiểm tra

- Tự thẩm định: đã rà sáu ví dụ, câu mẫu, câu bẫy và câu kết; kiểm mốc hiện tại, thể phủ định và nhịp câu hỏi–đáp.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
