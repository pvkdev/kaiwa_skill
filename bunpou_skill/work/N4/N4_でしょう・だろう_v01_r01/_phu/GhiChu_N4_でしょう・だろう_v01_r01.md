# Ghi chú biên tập – N4_でしょう・だろう_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 〜でしょう／だろう – Có lẽ, hỏi nhẹ, xác nhận
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol high

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: suy đoán, hỏi nhẹ hoặc gợi xác nhận.
- Nguồn có V・Aい thể thường ＋ でしょう／だろう, Aな・N bỏ だ ＋ mẫu, và でしょうか. Tách V, Aい, Aな, N để phủ hai dạng tính từ chưa có câu gốc.
- Hợp nhất xác nhận lên giọng và nhắc điều đã rõ trong một chức năng vì đều gợi người nghe xác nhận. Giữ cả hai sắc thái và đủ bốn câu gốc.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Suy đoán | 8 | 4 | 2 | 6 |
| 3.2 Hỏi nhẹ | 2 | 2 | 2 | 4 |
| 3.3 Xác nhận/nhắc | 4 | 4 | 0 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc Câu 1 |
| 2 | 3.1 | 4 | Bài gốc Câu 3 |
| 3 | 3.1 | 1 | Bài gốc Câu 5, lời hỏi ở câu 4 |
| 4 | 3.1 | 1 | Bài gốc Nâng cao câu 7 |
| 5 | 3.1 | 2 | MỚI – Phủ tính từ い nêu suy đoán |
| 6 | 3.1 | 3 | MỚI – Phủ tính từ な nêu suy đoán |
| 7 | 3.2 | 5 | Bài gốc Nâng cao câu 1 |
| 8 | 3.2 | 5 | Bài gốc Nâng cao câu 3 |
| 9 | 3.2 | 5 | MỚI – Hỏi nhẹ về điều chưa biết |
| 10 | 3.2 | 5 | MỚI – Phủ どうでしょうか để xin ý kiến |
| 11 | 3.3 | 6 | Bài gốc Nâng cao câu 8 |
| 12 | 3.3 | 6 | Bài gốc Nâng cao câu 9 |
| 13 | 3.3 | 6 | Bài gốc Nâng cao câu 10 |
| 14 | 3.3 | 6 | Bài gốc Nâng cao câu 11 |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | Chắc có lẽ sẽ không đến. | Có lẽ anh ấy sẽ không đến. | Bỏ lặp hai phó từ suy đoán; làm rõ người đã nêu ở câu hỏi. |
| 2 | Đội Brazil đã thắng không? | Nếu dùng câu dẫn: Đội Brazil đã thắng chưa? | Câu tiếng Việt gốc thiếu kiểu hỏi tự nhiên. |
| 3 | だろう được sử dụng trong hội thoại thân mật hoặc suồng sã | だろう là dạng thường, có thể nghe thẳng hơn tùy tình huống. | Ngữ vực không chỉ giới hạn ở hội thoại thân mật. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 秋田は雪が降るでしょう。 | Dự báo với động từ thường |
| Chọn | 明日は雨でしょう。 | Suy đoán với danh từ |
| Chọn | たぶん来ないでしょう。 | Phủ định với たぶん |
| Chọn | ベトナムチームは勝っただろう。 | だろう sau động từ quá khứ |
| MỚI | 来週は忙しいでしょう。 | Phủ tính từ い nêu suy đoán |
| MỚI | 日曜日の朝、この道は静かでしょう。 | Phủ tính từ な nêu suy đoán |
| Chọn | これはいくらでしょうか。 | Hỏi giá một món lịch sự |
| Chọn | 合計でいくらでしょうか。 | Hỏi tổng tiền lịch sự |
| MỚI | 明日は何時に来るでしょうか。 | Hỏi nhẹ về điều chưa biết |
| MỚI | 土曜日の午後はどうでしょうか。 | Phủ どうでしょうか để xin ý kiến |
| Chọn | 明日は月曜日でしょう？ | Xác nhận một dữ kiện mình tin đúng |
| Chọn | これは高橋さんのでしょう？ | Xác nhận chủ đồ vật |
| Chọn | ほら、あそこにポストがあるでしょう。 | Gợi cho người nghe tự nhìn thấy |
| Chọn | こまったなあ。わたしがさっき言ったでしょう。 | Nhắc người nghe nhớ điều đã nói |
| Lược | 午後は晴れるでしょう。 | Độ phủ V đã có nhiều câu dự báo và suy đoán. |
| Lược | わかりません。でも、たぶん勝ったでしょう。 | Quá khứ đã chọn câu dạng だろう. |
| Lược | 明日は雨が降るだろう。 | Dự báo thời tiết đã có ở nguồn khác; dạng だろう giữ câu thắng trận. |
| Lược | 木村さんは来ないだろう。 | Phủ định đã có với でしょう, còn だろう đã minh họa quá khứ. |
| Lược | Câu 4, 6 và nâng cao 2, 4 | Lượt hỏi/đáp không chứa mẫu chính; đưa tình huống vào ví dụ liên hệ. |

## 4. Quyết định đã tự đưa ra

- Giữ tên Dịu và dùng sân ga, đưa bối cảnh có căn cứ mà vẫn chưa xác định vào mở màn.
- Bổ sung ví dụ Aい và Aな riêng; thêm hai câu hỏi để phủ hỏi điều chưa rõ và xin nhận xét. Không đặt です trước でしょうか.
- Bỏ nhãn vai ở lời hỏi của nguồn, chuẩn hóa khoảng trắng chen trong câu.
- Hậu kiểm đổi tên nhân vật chính từ Vy sang Dịu vì tên cũ xuất hiện trong mở màn bài khác của lô Minna.

## 5. Kết quả kiểm tra

- Tự thẩm định: đã rà 14 ví dụ, ba câu mẫu, câu bẫy và câu kết; phân biệt suy đoán, câu hỏi mềm và xác nhận theo loại từ, dấu hiệu và ngữ điệu.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
