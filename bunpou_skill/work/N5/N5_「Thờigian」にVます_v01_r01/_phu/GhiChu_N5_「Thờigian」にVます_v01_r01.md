# Ghi chú biên tập – N5_「Thờigian」にVます_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 「Thời gian」にVます – Nói việc xảy ra vào một mốc
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Dòng gốc (N1 は) + thời gian + に + Vます. Giữ mốc giờ và hỏi 何時に ở thẻ 1–2, dịp như 夏休み và 誕生日 ở thẻ 3.
- Chương không に giữ いつ, 昨日・今日・明日 và thứ trong tuần dùng như khung thời gian, thẻ 4–6. Thứ trong tuần có thể dùng に khi nêu mốc đã chọn.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Đặt に sau mốc giờ hoặc một dịp | 8 | 6 | 0 | 6 |
| 3.2 Để từ chỉ thời gian đứng riêng khi không cần に | 5 | 5 | 0 | 5 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Gốc 1, giờ cố định trong thói quen |
| 2 | 3.1 | 1 | Gốc 2, giờ có thêm buổi tối |
| 3 | 3.1 | 2 | Gốc 3, hỏi đúng mốc giờ |
| 4 | 3.1 | 1 | Gốc 5, mốc trong kế hoạch |
| 5 | 3.1 | 3 | Nâng cao 3.1, dịp nghỉ |
| 6 | 3.1 | 3 | Nâng cao 3.2, mốc sinh nhật |
| 7 | 3.2 | 4 | Nâng cao 1.1, hỏi chung |
| 8 | 3.2 | 5 | Nâng cao 1.2, đáp dùng ngày mai |
| 9 | 3.2 | 4 | Nâng cao 1.3, hỏi mốc sự kiện đã qua |
| 10 | 3.2 | 5 | Nâng cao 1.4, đáp ở quá khứ |
| 11 | 3.2 | 6 | Nâng cao 2.1, thứ đặt làm khung |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | 11字に料理を作ります。 | 11時に料理を作ります。 | 時 chỉ giờ. 字 là chữ. Câu không chọn vì trùng thẻ mốc giờ với các ví dụ đã có. |
| 2 | 昨日、ありました。 → Tôi đã thi hôm qua. | Kỳ thi diễn ra hôm qua. | ありました tiếp 試験が ở câu hỏi trước, không nói trực tiếp người nói đã làm bài. |
| 3 | 昨日、今日、明日 và いつ không đi với に | Trong cách kể hoặc hỏi lúc việc xảy ra, các từ này thường không cần に | Giới hạn lời khuyên theo kiểu câu trong bài, tránh hiểu là không bao giờ có 明日に trong dạng câu khác. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | わたしは毎朝6時に起きます。 | Gốc 1, giờ cố định trong thói quen |
| Chọn | 夜11時に寝ます。 | Gốc 2, giờ có thêm buổi tối |
| Chọn | きのう、何時に起きましたか。 | Gốc 3, hỏi đúng mốc giờ |
| Chọn | 10時に空港へ行きます。 | Gốc 5, mốc trong kế hoạch |
| Chọn | 彼は夏休みにアメリカへ行きました。 | Nâng cao 3.1, dịp nghỉ |
| Chọn | 木村さんの誕生日にパーティーをしましょう。 | Nâng cao 3.2, mốc sinh nhật |
| Chọn | いつサッカーをしますか。 | Nâng cao 1.1, hỏi chung |
| Chọn | 明日します。 | Nâng cao 1.2, đáp dùng ngày mai |
| Chọn | いつ試験がありましたか。 | Nâng cao 1.3, hỏi mốc sự kiện đã qua |
| Chọn | 昨日、ありました。 | Nâng cao 1.4, đáp ở quá khứ |
| Chọn | 日曜日、何をしましたか。 | Nâng cao 2.1, thứ đặt làm khung |
| Lược | 8時に起きました。 | Đã nhắc ở phần giải thích câu hỏi 何時に để giữ mạch đáp. Cùng thẻ giờ cụ thể với ví dụ 1 và 2. |
| Lược | 11字に料理を作ります。 | Cùng thẻ giờ, từ chỉ giờ bị gõ sai là 字. Ghi sửa ở mục 2. |
| Lược | 家で本を読みました。 | Lượt đáp không ghi lại mốc chủ nhật. Giữ nội dung ở lời giải thích câu hỏi. |

## 4. Quyết định đã tự đưa ra

- Chọn tên Lucia sau khi đối chiếu phần mở của các video trong kho.

- Dùng Lucia chuẩn bị giờ đi sân bay. Câu kết quay lại đúng giờ mười trong lời mở.
- Xếp kỳ nghỉ và sinh nhật chung nhóm dùng に vì chúng cho biết mốc hoặc dịp, không phải một việc mới của trợ từ.
- Chọn bẫy mốc so với thời lượng để tránh nhầm 3時に và 3時間.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát 11 ví dụ, hai câu mẫu, câu bẫy và câu kết. Xem rõ lúc nào 何時 có に, lúc nào いつ đứng riêng, và thời gian đã qua của ví dụ kỳ thi.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
