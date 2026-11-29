# Ghi chú biên tập – N5_けど_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 〜けど – Đối chiếu hai ý hoặc mở lời
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol

## 1. Phân tích bài gốc

- Nghĩa ngắn: nối điều khác nhau hoặc dẫn vào lượt hỏi.
- Dòng gốc: thể ngắn／thể ます ＋ けど, Aい ＋ けど, Aな ＋ けど. Chương 3.1 dùng thẻ 1–3, sửa phần nối だ／です cho vị ngữ danh từ và tính từ な. Thẻ 4 cho けど đầu câu, có trong hai ví dụ cuối nguồn.
- Chương 3.2 nhắc lại phép chia rồi nêu cách nối mở lời, んですけど và trường hợp vế sau hiểu ngầm. Hai lời rủ đầu phần này gần trùng; lấy một lời rủ, một lời mở bỏ lửng và thêm hai bối cảnh.
- Không có phần Cách nói thường gặp riêng.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Nối hai ý đối chiếu | 11 | 6 | 0 | 6 |
| 3.2 Đưa tình huống để mở lời | 3 | 2 | 2 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 2 | Bài gốc câu 1, たい chia như tính từ い |
| 2 | 3.1 | 3 | Bài gốc câu 2 |
| 3 | 3.1 | 2 | Bài gốc câu 3 |
| 4 | 3.1 | 3 | Bài gốc câu 6, danh từ lịch sự |
| 5 | 3.1 | 1 | Bài gốc câu 7 |
| 6 | 3.1 | 4 | Bài gốc câu 16, đứng đầu câu sau |
| 7 | 3.2 | 1 | Bài gốc câu 9, lời rủ |
| 8 | 3.2 | 1 | Bài gốc câu 13, mở lời bỏ lửng |
| 9 | 3.2 | 1 | MỚI – lời mở rồi nhờ chỉ đường |
| 10 | 3.2 | 3 | MỚI – danh từ だけど rồi câu hỏi kế hoạch |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | Tính từ な ＋ けど | Dạng khẳng định hiện tại của N／Aな dùng だ／です rồi ghép けど | Các câu 変だけど và 日曜日ですけど cho thấy phần nối. |
| 2 | “Bây giờ tôi phải đi ra ngoài” ở câu 10 | “Bây giờ mình sắp ra ngoài” | 出かけるんだけど đưa kế hoạch làm nền, không nêu nghĩa bắt buộc. Câu bị lược vì gần trùng câu 9. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật hoặc vị trí | Lý do |
| --- | --- | --- |
| Chọn | Câu 1–3, 6–7, 16 | Có たい, Aな, Aい phủ định, N lịch sự, V và vị trí đầu câu. |
| Chọn | Câu 9, 13 | Có lời rủ rõ vế sau và lời mở bỏ lửng. |
| MỚI | すみません、駅へ行きたいんですけど、道を教えてください。 | Lời mở rồi nhờ rõ, ở dạng lịch sự. |
| MỚI | 明日は休みだけど、何かする？ | Dùng N＋だ làm nền cho một câu hỏi. |
| Lược | Câu 4–5, 8, 12, 15 | Đã có đại diện về loại từ hoặc vị trí; ưu tiên cảnh quen thuộc. |
| Lược | Câu 10–11, 14 | Câu 10 gần trùng lời rủ. Câu 11 và 14 không có mẫu đích. |

## 4. Quyết định đã tự đưa ra

- Gợi ý Đức đã dùng trước. Chọn Nobuo sau khi rà work, old và kho tên. Anh mở lời hỏi mượn ghế trong hội trường.
- Giữ ba lớp biểu hiện của けど: nối, đứng đầu lượt nối lại, và mở lời có thể bỏ lửng. Câu mới phủ lời hỏi và lời nhờ khác nhau.
- Khi けど làm mào đầu, bản Việt có thể dùng giọng mềm hoặc dấu lửng. Dùng から làm bẫy để nhìn ra quan hệ lý do.

## 5. Kết quả kiểm tra

- Tự thẩm định: rà 10 ví dụ, 2 câu mẫu, 1 câu bẫy và 1 câu kết.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: không có.
