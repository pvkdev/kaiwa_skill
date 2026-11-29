# Ghi chú biên tập – N5_でしょう_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 〜でしょう – Đúng không hoặc phải không
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol

## 1. Phân tích bài gốc

- Nghĩa ngắn: hỏi xác nhận một điều mình cho là đúng.
- Ba dòng gốc: V dạng thường ＋ でしょう; Aい ＋ でしょう; Aな／N ＋ でしょう. Chương 3.1 dùng ba thẻ theo đúng loại từ.
- Bài gốc tập trung câu hỏi có mời xác nhận. Suy đoán trong câu trần thuật chỉ đưa vào bẫy. Không có phần Cách nói thường gặp riêng.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Hỏi xác nhận | 14 | 6 | 0 | 6 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 3 | Bài gốc câu 1, danh từ |
| 2 | 3.1 | 1 | Bài gốc câu 2, ある |
| 3 | 3.1 | 1 | Bài gốc câu 3, V quá khứ |
| 4 | 3.1 | 3 | Bài gốc câu 4, tính từ な |
| 5 | 3.1 | 1 | Bài gốc câu 7, kế hoạch |
| 6 | 3.1 | 2 | Bài gốc câu 9, tính từ い |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | “Vừa rồi cậu đã nói gì phải không?” | “Vừa rồi chính cậu nói thế, phải không?” | Câu Nhật hỏi xác nhận người nói, không chứa từ hỏi 何. |
| 2 | Chỉ ghi “tính từ な bỏ な” | Dùng thân Aな hoặc N đi thẳng với でしょう ở khẳng định hiện tại | Cả hai dạng nối trực tiếp. Không thêm だ trong cấu tạo này. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật hoặc vị trí | Lý do |
| --- | --- | --- |
| Chọn | Câu 1–4, 7, 9 | Giữ danh từ, động từ thường với ba kiểu tình huống, Aな và Aい. |
| Lược | Câu 5–6, 8, 10–14 | Dạng tính từ, động từ đã qua hoặc kế hoạch, và danh từ đã có đại diện. |

## 4. Quyết định đã tự đưa ra

- Gợi ý Haruka đã xuất hiện ở bài khác trong đợt. Chọn Tomoe sau khi rà work, old và kho tên. Cô dùng dấu hiệu ở một cửa để hỏi xác nhận lối vào.
- Nhắc sắc thái hỏi xác nhận có thể mạnh nếu người nói kỳ vọng đồng ý. Giữ dấu ？ trong câu Nhật gốc và chỉ bỏ khoảng trắng trình bày.
- Bẫy dùng でしょう ở câu suy đoán với ngữ điệu đi xuống, trong cảnh tập đọc một dự báo giả định.

## 5. Kết quả kiểm tra

- Tự thẩm định: rà 6 ví dụ, 1 câu mẫu, 1 câu bẫy và 1 câu kết.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: không có.
