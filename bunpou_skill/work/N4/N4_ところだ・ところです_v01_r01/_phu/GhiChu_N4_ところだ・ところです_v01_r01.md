# Ghi chú biên tập – N4_ところだ・ところです_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 〜ところだ／ところです – Sắp, đang, vừa làm
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol (high)

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: 〜ところだ／ところです – Sắp, đang, vừa làm
- Các dòng cấu trúc trong bài gốc: V thể từ điển, Vている, Vた ＋ ところだ／ところです. Phần nâng cao có V thể từ điển ＋ ところだった, thường gặp với もう少しで.
- Gán thẻ cấu trúc cho từng cách dùng: Bốn thẻ và bốn chương. Giữ một ví dụ ところだった chỉ mốc trong quá khứ ở chương sắp làm để đối chiếu với suýt xảy ra.
- Cách nói thường gặp: Bài gốc không tách mục này.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Vるところ – sắp bắt đầu | 13 | 4 | 0 | 4 |
| 3.2 Vているところ – đúng lúc đang làm | 12 | 4 | 0 | 4 |
| 3.3 Vたところ – ở ngay sau khi vừa xong | 12 | 4 | 0 | 4 |
| 3.4 Vるところだった – suýt xảy ra | 5 | 4 | 0 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc Cấu trúc 1, câu 2 |
| 2 | 3.1 | 1 | Bài gốc Cấu trúc 1, câu 7 |
| 3 | 3.1 | 1 | Bài gốc Cấu trúc 1, câu 10 |
| 4 | 3.1 | 1 | Bài gốc Cấu trúc 1, câu 16 |
| 5 | 3.2 | 2 | Bài gốc Cấu trúc 2, câu 2 |
| 6 | 3.2 | 2 | Bài gốc Cấu trúc 2, câu 8 |
| 7 | 3.2 | 2 | Bài gốc Cấu trúc 2, câu 12 |
| 8 | 3.2 | 2 | Bài gốc Cấu trúc 2, câu 15 |
| 9 | 3.3 | 3 | Bài gốc Cấu trúc 3, câu 1 |
| 10 | 3.3 | 3 | Bài gốc Cấu trúc 3, câu 3 |
| 11 | 3.3 | 3 | Bài gốc Cấu trúc 3, câu 10 |
| 12 | 3.3 | 3 | Bài gốc Cấu trúc 3, câu 12 |
| 13 | 3.4 | 4 | Bài gốc NÂNG CAO, câu 1 |
| 14 | 3.4 | 4 | Bài gốc NÂNG CAO, câu 2 |
| 15 | 3.4 | 4 | Bài gốc NÂNG CAO, câu 3 |
| 16 | 3.4 | 4 | Bài gốc NÂNG CAO, câu 4 |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | Tôi đến Hội trường là lúc 6h. Vừa đúng lúc hội nghị sắp bắt đầu. | Mình đến hội trường lúc sáu giờ. Đúng lúc cuộc họp sắp bắt đầu. | Giữ 会議 là cuộc họp và làm rõ mốc đã qua. |
| 2 | Tôi vừa mới kết thúc công việc xong tức thì. | Mình vừa mới xong việc. | Bản gốc lặp dấu hiệu vừa xong. |
| 3 | Suýt chút nữa thì bị muộn. | Mình suýt đến muộn. | 遅刻する chỉ việc đến trễ, không mang nghĩa bị động. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | いいえ、これから食べるところです。 | Lượt đáp về việc chưa bắt đầu. |
| Chọn | これからパンを焼くところです。 | Phân biệt đã chuẩn bị và chính việc nướng chưa bắt đầu. |
| Chọn | ちょうど電車に乗るところです。 | Chỉ mốc gần ngay trước khi lên tàu. |
| Chọn | 会場に着いたのは６時だった。ちょうど会議が始まるところだった。 | Cho thấy Vるところだった cũng nói mốc quá khứ. |
| Chọn | いいえ、今調べているところです。 | Cập nhật tiến độ đang kiểm tra. |
| Chọn | 彼女はお茶を飲みながら雑誌を読んでいるところです。 | Hoạt động chính đang làm và một việc làm đồng thời. |
| Chọn | 先生はリンさんと話をしているところだ。 | Dạng thường và chủ ngữ ngôi thứ ba. |
| Chọn | 今ご飯を作っているところです。 | Dạng て của động từ 作る và mốc giữa việc. |
| Chọn | たった今バスが出たところです。 | Mốc rời bến vừa diễn ra. |
| Chọn | たった今空港に着いたところだ。 | Dạng thường và mốc vừa tới nơi. |
| Chọn | たった今仕事が終わったところです。 | Hoàn thành công việc và cập nhật ngay sau đó. |
| Chọn | ちょうど彼と話したところだ。 | Dùng ちょうど và thể thường. |
| Chọn | もう少しで遅刻するところだった。 | Sự việc bất lợi đã không xảy ra. |
| Chọn | あと少しで合格するところだったのに…。 | Gần đạt điều mong muốn và thấy tiếc. |
| Chọn | ゲームで、もうすこしでボスを倒せるところだったのに、死んでしまった。 | Dùng dạng khả năng trước ところ và kết quả bị chặn. |
| Chọn | 別の人にメッセージを送ってしまうところだったけど、送る前に気づいた。よかった。 | Có tình tiết ngăn kết quả xảy ra, không cần もう少しで. |
| Lược | Cấu trúc 1, các câu 1, 3–6, 8–9, 11–15 | Câu hỏi nguồn chuyển vào bối cảnh. Giữ 4 câu với mốc chuẩn bị hiện tại và đã qua. Câu 8 có điểm nhìn 来る kém tự nhiên trong bản dịch một mình. |
| Lược | Cấu trúc 2, các câu 1, 3–7, 9–11, 13–14, 16 | Lược lượt hỏi riêng, ví dụ có giải thích gián tiếp và câu trùng ý đang làm. |
| Lược | Cấu trúc 3, các câu 2, 4–9, 11 | Giữ 4 câu Vた với mốc vừa hoàn tất rõ ràng. |
| Lược | NÂNG CAO câu 5 | Giữ bốn tình huống ít nặng nề hơn để minh họa gần xảy ra việc bất lợi và gần đạt việc mong muốn. |

## 4. Quyết định đã tự đưa ra

- Đổi tên Takeshi đã dùng ở bài khác thành Daigo sau khi tra. Giữ nghề huấn luyện viên và đặt cảnh vừa xếp thảm xong.
- Tách bốn chương theo điểm thời gian và việc suýt xảy ra. Chọn câu 16 để cho thấy ところだった có thể nói mốc quá khứ mà không cần nghĩa suýt.
- Giữ hội thoại tự nhiên bằng tình huống dẫn, chỉ đọc dòng ví dụ có mẫu chính.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát 16 câu gốc, 4 câu mẫu, câu bẫy và câu kết. Kiểm ba mốc sắp, đang, vừa xong, cùng khác biệt giữa ところだった chỉ mốc đã qua và ところだった chỉ suýt. Kiểm thể khả năng 倒せる ở ví dụ trong trò chơi và giọng kể của từng cuộc thoại.
- validate.py: ĐẠT – 0 lỗi, 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
