# Ghi chú biên tập – N5_どうやって_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: どうやって – Làm bằng cách nào
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol

## 1. Phân tích bài gốc

- Nghĩa ngắn: hỏi phương pháp hoặc đường đi.
- Dòng cấu trúc gốc: どうやって ＋ Vますか. Chú ý câu 2 minh họa thêm Vましたか. Gộp vào thẻ 1 vì cùng chức năng và chỉ khác thời điểm.
- Chương 3.1 dạy một cách hỏi; dùng trong việc làm, sử dụng đồ hoặc di chuyển. Hướng dẫn câu đáp có thể nêu phương tiện với で, hoặc phụ thuộc vào số bước.
- Không có chương Cách nói thường gặp riêng. Ba câu đáp không chứa mẫu, nên giải thích cách đáp trong Cách ghép.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Hỏi cách làm hoặc đường đi | 4 câu có mẫu | 4 | 0 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc mục Cách dùng câu 1 |
| 2 | 3.1 | 1 | Bài gốc mục Cách dùng câu 3 |
| 3 | 3.1 | 1 | Bài gốc mục Cách dùng câu 5 |
| 4 | 3.1 | 1 | Bài gốc mục Chú ý câu 2, dạng quá khứ |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi. Giới hạn diễn giải của lời đối chiếu どう vào đúng bối cảnh hỏi chuyến đi.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 大学までどうやって行きますか。 | Hỏi đường hoặc phương tiện, đích đánh dấu bằng まで. |
| Chọn | この料理はどうやって作りますか。 | Hỏi thao tác, có thể đáp theo bước. |
| Chọn | 駅からホテルまでどうやって行きますか。 | Có đủ điểm đầu và cuối. |
| Chọn | そこへどうやって行きましたか。 | Hỏi cách đã thực hiện một chuyến đi. |
| Lược | 京都駅から16番のバスに乗って、大学前で降ります。 | Câu đáp không có mẫu; giữ loại thông tin lên và xuống xe trong giải thích. |
| Lược | まず野菜を切って、それから鍋に入れます。 | Lượt đáp, giảng các dấu hiệu trước tiên và sau đó trong Cách ghép. |
| Lược | 歩いて行きます。10分ぐらいです。 | Lượt đáp, nêu khả năng đi bộ trong Cách ghép. |
| Dùng ở bẫy | 旅行はどうでしたか。 | Hỏi cảm nhận chung, đúng câu đối chiếu trong nguồn. |

## 4. Quyết định đã tự đưa ra

- Gợi ý Yamada đã dùng ở bài so sánh nhất. Chọn Maki sau khi rà work, old và kho tên. Cô hỏi cách dùng tủ cất đồ vì gặp loại dùng thẻ lần đầu.
- Giữ một chương vì câu chỉ hỏi phương pháp; việc cụ thể quyết định câu trả lời là phương tiện, lộ trình hay các bước.
- Không trình bày lộ trình xe buýt giả định của câu nguồn như chỉ dẫn đi lại hiện hành.

## 5. Kết quả kiểm tra

- Tự thẩm định: rà 4 ví dụ, 1 câu mẫu, 1 câu bẫy và 1 câu kết.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: không có.
