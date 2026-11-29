# Ghi chú biên tập – N4_ので〜_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 〜ので〜 – Vì… nên…
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol (high)

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: 〜ので〜 – Vì… nên…
- Các dòng cấu trúc trong bài gốc: V／Aい thể thường ＋ ので. Aな／N ＋ なので. Vます ＋ ので.
- Gán thẻ cấu trúc cho từng cách dùng: Tách V và Aい thành hai thẻ để luyện cách nối riêng, giữ chung Aな／N và thẻ lịch sự. Chọn câu cho cả hai nhánh của thẻ Aな／N.
- Cách nói thường gặp: Bài gốc không tách mục này.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Nêu lý do cho một sự việc hoặc đề nghị | 9 | 6 | 0 | 6 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 4 | Bài gốc câu 2 |
| 2 | 3.1 | 2 | Bài gốc câu 3 |
| 3 | 3.1 | 2 | Bài gốc câu 4 |
| 4 | 3.1 | 3 | Bài gốc câu 6 |
| 5 | 3.1 | 3 | Bài gốc câu 8 |
| 6 | 3.1 | 1 | Bài gốc câu 9 |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | Câu Việt số 6 có “rất thích” và “rất thường đến”. | Vì cô ấy thích cà phê ở đây nên hay ghé. | Bản Nhật có 好き và よく, không có thêm từ tăng mức độ cho sở thích. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 歯医者の予約がありますので、２時ごろ会社へ行きます。 | Lý do lịch sự khi thông báo với công ty. |
| Chọn | 頭がとても痛いので、会社を休みました。 | Tính từ い và kết quả trong quá khứ. |
| Chọn | 目が悪いので、眼鏡をかけています。 | Tính từ い nêu một tình trạng lâu dài. |
| Chọn | 彼女はここのコーヒーが好きなので、よく来ます。 | Phủ tính từ な với 好き. |
| Chọn | 今、工事中なので、この道は車が通れません。 | Phủ danh từ 工事中 và hệ quả ở dạng khả năng phủ định. |
| Chọn | あした試験があるので、今夜は早く寝てください。 | Phủ động từ thể thường và vế sau là lời dặn. |
| Lược | Câu 1, 5, 7 | Các dạng V lịch sự, Aい và N đều đã có câu gốc điển hình. Giữ sáu câu khác để phủ cả hai kiểu vế sau. |

## 4. Quyết định đã tự đưa ra

- Giữ một cách dùng nêu lý do; giải thích lời đề nghị như một khả năng của vế sau.
- Giữ sắc thái mềm hơn から như một xu hướng. Dùng câu cuối báo trễ để minh họa lịch sự với đồng nghiệp.
- Dùng tên và nghề của Sosuke. Lịch họp trùng giờ câu lạc bộ tạo lý do cần nhắn báo.
- Đổi tên nhân vật chính khi hậu kiểm để tránh trùng với bài khác trong cùng lượt Minna.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát 6 câu gốc, câu mẫu, câu bẫy và câu kết. Kiểm riêng な sau danh từ và tính từ な, mức lịch sự của ますので và câu kết báo tới trễ. Đối chiếu vế sau có lời dặn ở ví dụ cuối.
- validate.py: ĐẠT – 0 lỗi, 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
