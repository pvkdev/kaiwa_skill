# Ghi chú biên tập – N5_Vたことがあります_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: V たことがあります – Đã từng hoặc chưa từng
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol

## 1. Phân tích bài gốc

- Nghĩa ngắn: có hoặc chưa có một trải nghiệm.
- Hai dòng gốc: Vた ＋ ことがあります; Vた ＋ ことがありません. Thẻ 1 ở chương 3.1 cho có trải nghiệm và câu hỏi có か. Thẻ 2 ở chương 3.2 cho chưa có. Dạng thường dùng ある hoặc ない.
- Giữ thể た của hành động ở cả hai chương. Không có phần Cách nói thường gặp riêng.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Có hoặc hỏi về trải nghiệm | 8 | 6 | 0 | 6 |
| 3.2 Chưa từng có trải nghiệm | 6 | 4 | 0 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc câu 1 |
| 2 | 3.1 | 1 | Bài gốc câu 2 |
| 3 | 3.1 | 1 | Bài gốc câu 3 |
| 4 | 3.1 | 1 | Bài gốc câu 5, dạng ngắn |
| 5 | 3.1 | 1 | Bài gốc câu 11, câu hỏi |
| 6 | 3.1 | 1 | Bài gốc câu 12, đáp và nêu số lần |
| 7 | 3.2 | 2 | Bài gốc câu 7 |
| 8 | 3.2 | 2 | Bài gốc câu 8 |
| 9 | 3.2 | 2 | Bài gốc câu 9, dạng ngắn |
| 10 | 3.2 | 2 | Bài gốc câu 14, 一度も |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | “chưa từng uống rượu sake” | “chưa từng uống rượu” | お酒 là đồ uống có cồn, không riêng một loại rượu Nhật. |
| 2 | 以前、彼女に会ったことがない。 | Nếu nói kinh nghiệm tới nay, dùng 彼女に会ったことがない。 | Cụm 以前 ở đầu câu cần ngữ cảnh làm mốc; câu nguồn bị lược để tập trung cách dùng cơ bản. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật hoặc vị trí | Lý do |
| --- | --- | --- |
| Chọn | Câu 1–3, 5 | Trải nghiệm đi, chơi thể thao, ăn và học; có dạng ngắn. |
| Chọn | Câu 11–12 | Câu hỏi và lời đáp có đếm số lần. |
| Chọn | Câu 7–9, 14 | Chưa từng đến, uống, ăn, và chưa một lần. |
| Lược | Câu 4, 6, 10, 13 | Gần trùng hoạt động đã chọn hoặc thiếu bối cảnh để dùng 以前 tự nhiên; dạng câu hỏi đã có đại diện. |

## 4. Quyết định đã tự đưa ra

- Gợi ý Takeshi đã dùng trước. Chọn Yoshiki sau khi rà work, old và kho tên. Cậu kể từng hát trên sân khấu trong lúc làm quen với nhóm hát.
- Dịch 刺身 là món cá sống, 納豆 là đậu tương lên men. Giữ tên địa danh và chữ Nhật gốc sau khi bỏ khoảng trắng trình bày.
- Câu hỏi và đáp về Việt Nam đứng liền để nghe rõ chức năng. Bẫy là một sự việc có mốc hôm qua, đối chiếu với lời nói có hay chưa có trải nghiệm.

## 5. Kết quả kiểm tra

- Tự thẩm định: rà 10 ví dụ, 2 câu mẫu, 1 câu bẫy và 1 câu kết.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: không có.
