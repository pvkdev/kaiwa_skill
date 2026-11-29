# Ghi chú biên tập – N5_ことができます_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 〜ことができます – Có thể thực hiện một việc
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol

## 1. Phân tích bài gốc

- Nghĩa ngắn: làm được nhờ khả năng hoặc điều kiện.
- Hai dòng cấu trúc gốc: N chỉ kỹ năng/hoạt động ＋ ができます; V thể từ điển ＋ ことができます. Giữ thẻ 1 và thẻ 2 ở chương 3.1, phần điều kiện dùng lại thẻ 2.
- Dùng できません để phủ định và できますか để hỏi. Giữ các trợ từ của mệnh đề bên trong こと. Nghĩa “đã xong” của できる đưa vào bẫy như nguồn.
- Không có phần Cách nói thường gặp riêng.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Năng lực | 3 | 3 | 1 | 4 |
| 3.2 Điều kiện thực hiện | 3 | 3 | 1 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc câu 1 |
| 2 | 3.1 | 2 | Bài gốc câu 2 |
| 3 | 3.1 | 1 | Bài gốc câu 5, phủ định |
| 4 | 3.1 | 2 | MỚI – đủ bốn câu, giữ に bên trong cụm hành động |
| 5 | 3.2 | 2 | Bài gốc câu 3 |
| 6 | 3.2 | 2 | Bài gốc câu 4 |
| 7 | 3.2 | 2 | Bài gốc câu 6, câu hỏi |
| 8 | 3.2 | 2 | MỚI – đủ bốn câu, điều kiện theo lịch dịch vụ |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | ミラーさんは日本語ができます。 | Kỹ năng được nêu bằng danh từ. |
| Chọn | ミラーさんは漢字を読むことができます。 | Hành động ở thể từ điển; giữ を. |
| Chọn | 私はピアノができません。 | Phủ định kỹ năng với danh từ. |
| MỚI | 妹は自転車に乗ることができます。 | Làm được một động tác; giữ に của 乗る. |
| Chọn | カードで払うことができます。 | Có lựa chọn thanh toán. |
| Chọn | この部屋で写真を撮ることができます。 | Điều kiện theo khu vực cụ thể. |
| Chọn | ここで泳ぐことができますか。 | Hỏi chỗ này có điều kiện để bơi. |
| MỚI | この図書館では、土曜日も本を借りることができます。 | Khả năng thực hiện theo lịch. |

## 4. Quyết định đã tự đưa ra

- Gợi ý Đức đã dùng ở bài quá khứ tính từ い. Chọn Hibiki sau khi rà work, old và kho tên. Người phụ trách chỉ quầy mượn ô trong tòa nhà.
- Liên kết hai cách dùng bằng ví dụ cùng động từ. Năng lực bơi của một người và điều kiện bơi ở địa điểm là hai điều người nói có thể hỏi.
- Bẫy giữ câu nguồn 晩ごはんができました, vì đây là tình trạng chuẩn bị đã xong.

## 5. Kết quả kiểm tra

- Tự thẩm định: rà 8 ví dụ, 2 câu mẫu, 1 câu bẫy và 1 câu kết.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: không có.
