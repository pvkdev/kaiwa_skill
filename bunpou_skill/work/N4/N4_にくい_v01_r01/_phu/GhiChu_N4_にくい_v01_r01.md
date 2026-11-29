# Ghi chú biên tập – N4_にくい_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 〜にくい – Khó làm hoặc khó xảy ra
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol (high)

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: 〜にくい – Khó làm hoặc khó xảy ra
- Các dòng cấu trúc trong bài gốc: V dạng ます bỏ ます ＋ にくい. Bài gốc nêu việc khó xảy ra và việc khó thực hiện.
- Gán thẻ cấu trúc cho từng cách dùng: Hai chương có chung thẻ 1. Sáu câu cho khó làm, hai câu gốc cùng hai câu thêm cho kết quả khó xảy ra.
- Cách nói thường gặp: Bài gốc không tách mục này.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Khó thực hiện một hành động | 11 | 6 | 0 | 6 |
| 3.2 Một kết quả khó xảy ra | 2 | 2 | 2 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc câu 4 |
| 2 | 3.1 | 1 | Bài gốc câu 5 |
| 3 | 3.1 | 1 | Bài gốc câu 6 |
| 4 | 3.1 | 1 | Bài gốc câu 8 |
| 5 | 3.1 | 1 | Bài gốc câu 11 |
| 6 | 3.1 | 1 | Bài gốc câu 13 |
| 7 | 3.2 | 1 | Bài gốc câu 2 |
| 8 | 3.2 | 1 | Bài gốc câu 10 |
| 9 | 3.2 | 1 | MỚI – Bổ sung biến đổi bẩn, khác với vỡ. |
| 10 | 3.2 | 1 | MỚI – Bổ sung kết quả đọng hơi nước để đủ bốn câu. |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | この箸は、ちょっと使いにくい。 | Dùng dụng cụ gặp trở ngại, có ちょっと. |
| Chọn | あしが痛いから、歩きにくい。 | Khó thực hiện do tình trạng của người làm. |
| Chọn | このペンは前のペンよりも書きにくいなぁ。 | Dùng mẫu trong câu so sánh. |
| Chọn | あの教室のドアは古くて開けにくい。 | Trở ngại từ đồ vật và vế chỉ lý do. |
| Chọn | この質問には答えにくいです。 | Cản trở giao tiếp vì chưa có dữ kiện. |
| Chọn | この本は分かりにくいけれど、面白いです。 | Dùng để đánh giá mức khó tiếp nhận. |
| Chọn | このコップはわれにくいです。 | Nêu tính khó vỡ ở vị ngữ. |
| Chọn | 丈夫で割れにくいカップはありませんか？ | Cùng nghĩa khó vỡ, chuyển sang định ngữ và lời hỏi hàng. |
| MỚI | この服は汚れにくいです。 | Bổ sung biến đổi bẩn, khác với vỡ. |
| MỚI | この窓はくもりにくいです。 | Bổ sung kết quả đọng hơi nước để đủ bốn câu. |
| Lược | Câu 1, 3, 7, 9, 12 | Ưu tiên ví dụ đa dạng hơn và có ngữ cảnh đơn giản. Câu 3 có bản dịch món ăn thiếu chính xác, câu 7 có lỗi lặp từ và câu 1 gần với câu 12. |

## 4. Quyết định đã tự đưa ra

- Đổi tên Kobayashi đã dùng sang Nanae sau khi tra phần mở, giữ nghề văn phòng.
- Giữ hai câu về cốc ở dạng vị ngữ và định ngữ khác nhau. Thêm hai câu cho các biến đổi khác để đủ phạm vi nhóm xu hướng.
- Tách khó làm khỏi khó xảy ra vì thay đổi trọng tâm. Bẫy chốt riêng sắc thái so với thể khả năng phủ định.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát 8 câu gốc, 2 câu thêm, hai câu mẫu, câu bẫy và câu kết. Kiểm khác biệt giữa khó thao tác, khó xảy ra và không làm được, cũng như cụm 割れにくい trước danh từ. Giữ mục mở/kết cùng trở ngại chữ mờ.
- validate.py: ĐẠT – 0 lỗi, 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
