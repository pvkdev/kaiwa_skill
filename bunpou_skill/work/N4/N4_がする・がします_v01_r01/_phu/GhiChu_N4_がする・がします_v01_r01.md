# Ghi chú biên tập – N4_がする・がします_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 〜がする／がします – Có tiếng, mùi hay cảm giác
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol (high)

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: 〜がする／がします – Có tiếng, mùi hay cảm giác
- Các dòng cấu trúc trong bài gốc: N ＋ がする／がします. Bài gốc có dạng tiếp diễn がしている.
- Gán thẻ cấu trúc cho từng cách dùng: Một cách dùng cảm nhận. Giữ sáu câu bao gồm thính giác, hương, vị, hai loại ấn tượng và cảm giác cơ thể.
- Cách nói thường gặp: Bài gốc không tách mục này.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Diễn tả âm thanh, mùi, vị hoặc cảm giác | 15 | 6 | 0 | 6 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc câu 1 |
| 2 | 3.1 | 1 | Bài gốc câu 5 |
| 3 | 3.1 | 1 | Bài gốc câu 10 |
| 4 | 3.1 | 1 | Bài gốc câu 11 |
| 5 | 3.1 | 1 | Bài gốc câu 13 |
| 6 | 3.1 | 1 | Bài gốc câu 14 |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 隣の家でピアノの音がしている。 | Cảm nhận tiếng và dạng đang tiếp diễn. |
| Chọn | この花はいい香りがしますね。 | Mùi thơm và kết câu với ね. |
| Chọn | このお菓子、紅茶の味がしますね。 | Cảm nhận qua vị giác và cụm N の 味. |
| Chọn | 星を見ていると、なんだか夢のような感じがします。 | Cảm giác chung khi quan sát cảnh vật. |
| Chọn | 明日は、晴れそうな気がする。 | Giữ 気がする cho linh cảm chưa xác nhận. |
| Chọn | 食事をすると吐き気がする。 | Phủ cảm giác cơ thể bằng câu miêu tả. |
| Lược | Câu 2–4, 6–9, 12, 15 | Đã chọn các ví dụ phủ đủ các nhóm danh từ; vài câu lặp mùi, tiếng hoặc cảm giác tương tự. |

## 4. Quyết định đã tự đưa ra

- Đổi tên Đức đã dùng thành Toru sau khi tra phần mở. Giữ nghề giáo viên, dùng rèm che để câu cuối thực sự tả điều nghe thấy.
- Giữ 味, 感じ, 気 và 吐き気 nhằm thể hiện độ rộng của danh từ. Câu về cơ thể chỉ minh họa mô tả cảm giác.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát 6 câu gốc, câu mẫu, câu bẫy và câu kết. Kiểm âm thanh đang tiếp diễn, hương và vị, cảm giác giống giấc mơ, linh cảm và triệu chứng được mô tả. Mở/kết thống nhất là nhận ra qua tiếng mưa.
- validate.py: ĐẠT – 0 lỗi, 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
