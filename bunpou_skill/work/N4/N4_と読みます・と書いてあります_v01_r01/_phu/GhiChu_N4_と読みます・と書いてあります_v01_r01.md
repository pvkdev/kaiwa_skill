# Ghi chú biên tập – N4_と読みます・と書いてあります_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: と読みます／と書いてあります – Đọc là hoặc có ghi là
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol high

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: hỏi hoặc nêu cách đọc và nội dung viết.
- Các dòng cấu trúc: âm đọc ＋ と読みます; nơiに nội dung ＋ と書いてあります; 何と読みますか／何と書いてありますか.
- Thẻ 1–2 cho cách đọc và hỏi đọc; thẻ 3–4 cho nội dung viết và hỏi chữ viết.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Cách đọc | 4, hai câu hỏi gần trùng | 3 | 1 | 4 |
| 3.2 Chữ viết | 6 câu có mẫu, hai câu cấm vào gần trùng | 4 | 0 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 2 | Bài gốc Cấu trúc 1 câu 1 |
| 2 | 3.1 | 1 | Bài gốc Cấu trúc 1 câu 2 |
| 3 | 3.1 | 1 | Bài gốc Cấu trúc 1 câu 4 |
| 4 | 3.1 | 1 | MỚI – Bổ sung trường hợp ghép cách đọc với chữ trên giấy |
| 5 | 3.2 | 3 | Bài gốc Cấu trúc 2 câu 1 |
| 6 | 3.2 | 3 | Bài gốc Cấu trúc 2 câu 2 |
| 7 | 3.2 | 3 | Bài gốc Cấu trúc 2 câu 5 |
| 8 | 3.2 | 4 | Bài gốc Cấu trúc 2 câu 6 |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | 親展 → Bí mật (Thư mật) | Chỉ người nhận mở | Đây là chỉ dẫn người nhận đích thân mở thư, không khẳng định nội dung bí mật. |
| 2 | Đọc là Chuushakinshi | Cụm mang nghĩa “cấm đỗ xe” được đọc như thế này. | Âm đọc giữ trong lời thoại Nhật, phần Việt diễn đạt chức năng và nghĩa để không dùng romaji. |
| 3 | Mẫu dùng để giải thích ý nghĩa của thứ viết trên biển | Mẫu nhắc nội dung được ghi. Mẫu という意味です giải thích ý nghĩa. | Câu có と書いてあります trích phần đã viết, không tự giải thích nội dung. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | この漢字何と読みますか。 | Hỏi cách đọc một chữ đang chỉ |
| Chọn | 「普通」は「ふつう」と読みます。 | Nêu âm đọc của từ viết bằng chữ Hán |
| Chọn | 「ちゅうしゃきんし」と読みます。 | Lược chủ đề vì biển đã được chỉ |
| MỚI | 「学校」は「がっこう」と読みます。 | Bổ sung trường hợp ghép cách đọc với chữ trên giấy |
| Chọn | ここに「立入禁止」と書いてあります。 | Nêu chữ có trên biển |
| Chọn | 手紙に「親展」と書いてある。 | Trích chữ trên bì thư, dạng thường |
| Chọn | 手紙に「至急」と書いてある。 | Trích chữ báo cần xử lý gấp |
| Chọn | あそこに何と書いてあるんですか？ | Hỏi chữ ghi ở xa bằng biến thể んですか |
| Lược | この漢字は何と読むんですか？ | Gần câu hỏi 1 về cách đọc chữ; giữ dạng chuẩn ở ví dụ. |
| Lược | 「 この ビタミン剤、いつどれくらい飲めばいいのかな」。 | Lời dẫn không mang mẫu. |
| Lược | －「毎食後に２錠ずつと書いてあるわ。」 | Cách dẫn chữ đã có các cảnh biển và thư; chọn câu ngắn dễ minh họa. |
| Lược | 「立ち入り禁止」と書いてあります。 | Cùng thông điệp với 立入禁止 ở câu 1, giữ cách viết của nguồn đã chọn. |

## 4. Quyết định đã tự đưa ra

- Đổi tên Đức vì đã dùng ở bài て／で. Dùng Nhẫn và tờ giấy báo nghỉ để làm rõ nhắc nội dung.
- Không đặt dòng cách đọc hoặc furigana riêng. Phần kana có trong câu Nhật là nội dung được nói đến, giữ theo nguồn.
- Bổ sung đúng một câu cách đọc để bù cặp câu hỏi gần trùng. Mục Bẫy liên hệ nghĩa của biển với bài kế tiếp.

## 5. Kết quả kiểm tra

- Tự thẩm định: đã rà tám ví dụ, hai câu mẫu, câu bẫy và câu kết; kiểm chữ, phiên âm trong lời thoại Nhật, dấu trích và nghĩa Việt.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
