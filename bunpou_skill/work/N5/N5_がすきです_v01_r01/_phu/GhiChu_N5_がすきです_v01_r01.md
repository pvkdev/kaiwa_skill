# Ghi chú biên tập – N5_がすきです_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 〜がすきです – Nói thích một người, vật hoặc hoạt động
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Nguồn có Nが好き, Nが好きではありません và Vる＋の／こと＋が好き. Nâng cao thêm 嫌い và あまり好きじゃない. Tách ba chương theo đối tượng và sắc thái.
- Thẻ 1–4 cho N khẳng định, phủ định hội thoại, phủ định đầy đủ và câu hỏi. Thẻ 5–6 cho hoạt động với こと／の. Thẻ 7–8 cho 嫌い và cách nói giảm bằng あまり.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Nói và hỏi mình thích một người hay một món | 9 | 5 | 1 | 6 |
| 3.2 Nói thích thực hiện một hoạt động | 6 | 6 | 0 | 6 |
| 3.3 Nói không thích với mức độ phù hợp | 7 | 6 | 0 | 6 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Gốc 1, nói thích một món |
| 2 | 3.1 | 1 | Gốc 3, thích một người và mức cao |
| 3 | 3.1 | 4 | Gốc 5, hỏi về sở thích đã nêu |
| 4 | 3.1 | 4 | Gốc 7, câu hỏi mở về thứ thích |
| 5 | 3.1 | 2 | Gốc 9, phủ định hội thoại |
| 6 | 3.1 | 3 | MỚI – khung nguồn có ではありません, bù câu hoàn chỉnh |
| 7 | 3.2 | 5 | Gốc 10, danh từ hóa với こと |
| 8 | 3.2 | 6 | Gốc 11, đối chiếu cùng ý với の |
| 9 | 3.2 | 6 | Gốc 12, を bên trong mệnh đề |
| 10 | 3.2 | 5 | Gốc 13, こと với hoạt động hát |
| 11 | 3.2 | 6 | Gốc 14, phủ định sở thích hoạt động |
| 12 | 3.2 | 5 | Gốc 15, hỏi sở thích hoạt động |
| 13 | 3.3 | 7 | Nâng cao 1, người bị ghét |
| 14 | 3.3 | 7 | Nâng cao 2, vật không ưa |
| 15 | 3.3 | 7 | Nâng cao 3, sự việc không ưa |
| 16 | 3.3 | 7 | Nâng cao 4, phủ định của 嫌い |
| 17 | 3.3 | 8 | Nâng cao 5, nói nhẹ về người |
| 18 | 3.3 | 8 | Nâng cao 6, nói nhẹ về món |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | Ai đó＋のこと là người đó và những gì thuộc người đó | Trong 彼のことが好き／嫌い, thường đang nói tình cảm với bản thân người ấy | Tránh suy ra mình thích hay ghét mọi thứ thuộc người đó. |
| 2 | Người Nhật rất ít khi nói ghét | 嫌い có thể nghe trực tiếp. Chọn あまり好きじゃない khi cần nói nhẹ hơn | Dạy sắc thái trong tình huống, không khái quát thói quen của mọi người. |
| 3 | Có, tôi rất thích. Tôi rất thường nấu. | Có, mình rất thích. Mình thường nấu. | Giữ nghĩa よく là thường, bỏ chữ rất đặt không tự nhiên. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | わたしはビールが好きです。 | Gốc 1, nói thích một món |
| Chọn | わたしは彼女が大好きです。 | Gốc 3, thích một người và mức cao |
| Chọn | あなたはスポーツが好きですか。 | Gốc 5, hỏi về sở thích đã nêu |
| Chọn | 何が好きですか。 | Gốc 7, câu hỏi mở về thứ thích |
| Chọn | 彼女はタバコが好きじゃありません。 | Gốc 9, phủ định hội thoại |
| MỚI | 魚が好きではありません。 | MỚI – khung nguồn có ではありません, bù câu hoàn chỉnh |
| Chọn | 僕は映画を観ることが好きです。 | Gốc 10, danh từ hóa với こと |
| Chọn | 僕は映画を観るのが好きです。 | Gốc 11, đối chiếu cùng ý với の |
| Chọn | わたしは山を歩くのが好きです。 | Gốc 12, を bên trong mệnh đề |
| Chọn | 花子は歌を歌うことが好きです。 | Gốc 13, こと với hoạt động hát |
| Chọn | 彼はサッカーをやるのが好きじゃありません。 | Gốc 14, phủ định sở thích hoạt động |
| Chọn | あなたは料理をすることが好きですか。 | Gốc 15, hỏi sở thích hoạt động |
| Chọn | わたしは彼が嫌いです。 | Nâng cao 1, người bị ghét |
| Chọn | 木村さんはタバコが嫌いです。 | Nâng cao 2, vật không ưa |
| Chọn | 彼女はうそが嫌いです。 | Nâng cao 3, sự việc không ưa |
| Chọn | 僕は彼のことが嫌いじゃありません。 | Nâng cao 4, phủ định của 嫌い |
| Chọn | わたしは彼のことがあまり好きじゃありません。 | Nâng cao 5, nói nhẹ về người |
| Chọn | 私はこの料理があまり好きじゃないです。 | Nâng cao 6, nói nhẹ về món |
| Lược | 木村さんはお酒が好きです。／春子さんは花が好きです。 | Đã có hai khẳng định danh từ, cần giữ đủ hai kiểu hỏi và hai phủ định. |
| Lược | はい、好きです。／スイカが好きです。／はい、大好きです。よくします。 | Các lượt đáp được ghép vào giải thích câu hỏi tương ứng. |
| Lược | 僕はその国の文化があまり好きじゃない。 | Cùng cấu trúc nói nhẹ đã có ở người và món. Giữ tối đa sáu ví dụ chương. |

## 4. Quyết định đã tự đưa ra

- Đổi Haruka thành Yua vì Haruka đã là nhân vật chính ở bài さん. Cảnh lớp nấu cần danh từ hóa cả việc nấu.
- Giữ こと và の theo nguồn bằng hai câu cùng sở thích, đặt một cảnh giới thiệu và một cảnh nói chuyện để làm sáng lựa chọn.
- Chọn bẫy 上手 vì nguồn dặn giữ riêng kỹ năng và sở thích dù cả hai dùng が.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát 18 ví dụ, ba câu mẫu và câu kết. Kiểm đuôi phủ định, đối tượng con người và hoạt động, và hai vai của trợ từ trong mệnh đề.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
