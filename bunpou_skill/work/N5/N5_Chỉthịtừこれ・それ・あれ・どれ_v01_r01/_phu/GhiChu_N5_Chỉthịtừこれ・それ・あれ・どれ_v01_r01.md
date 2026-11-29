# Ghi chú biên tập – N5_Chỉthịtừこれ・それ・あれ・どれ_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: Chỉ thị từ これ／それ／あれ／どれ – Cái này, cái đó, cái kia, cái nào
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Giữ これ／それ／あれ là các biến thể theo vị trí của cùng chức năng chỉ vật. Chương 3.1 có 2 thẻ theo vị trí đại từ trong câu, phủ cả ba dạng ở mỗi thẻ.
- Chương 3.2 giữ N は どれですか và dạng hỏi chủ thể どれが… ở ví dụ 10. Không gộp câu hỏi ‘cái gì’ hoặc ‘của ai’ thành nghĩa của どれ.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Chỉ đúng món theo chỗ mình và người nghe đứng | 8 | 6 | 0 | 6 |
| 3.2 Hỏi chọn cái nào trong các món đang thấy | 2 | 2 | 2 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Gốc 1, cuốn sách trong tay người nói |
| 2 | 3.1 | 1 | Gốc 2, đồ đang ở chỗ người nghe |
| 3 | 3.1 | 1 | Gốc 3, tòa nhà xa cả hai |
| 4 | 3.1 | 2 | Gốc 4, xác định món cầm trên tay |
| 5 | 3.1 | 2 | Gốc 5, xác định cuốn gần người nghe |
| 6 | 3.1 | 2 | Gốc 6, xác định nơi xa cả hai |
| 7 | 3.2 | 3 | Gốc 7, tiêu chí trước は |
| 8 | 3.2 | 4 | Gốc 10, hỏi bằng どれが |
| 9 | 3.2 | 3 | MỚI – bù tình huống chọn theo giá |
| 10 | 3.2 | 4 | MỚI – bù dạng hỏi sở thích trong nhóm |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | これ／それ／あれ có thể dùng để chỉ người | Khi giới thiệu người, dùng こちら hoặc cụm chỉ người như その方 | Ví dụ và lưu ý gốc đều hướng tới cách gọi người lịch sự. Tránh dạy これ／それ／あれ để chỉ người trong cảnh thông thường. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | これは英語の本です。 | Gốc 1, cuốn sách trong tay người nói |
| Chọn | それは私のかばんです。 | Gốc 2, đồ đang ở chỗ người nghe |
| Chọn | あれは図書館です。 | Gốc 3, tòa nhà xa cả hai |
| Chọn | 日本語の辞書はこれです。 | Gốc 4, xác định món cầm trên tay |
| Chọn | ベトナム語の本はそれです。 | Gốc 5, xác định cuốn gần người nghe |
| Chọn | トイレはあれです。 | Gốc 6, xác định nơi xa cả hai |
| Chọn | ミンさんのかさはどれですか？ | Gốc 7, tiêu chí trước は |
| Chọn | どれがあなたのペンですか。 | Gốc 10, hỏi bằng どれが |
| MỚI | 安いかばんはどれですか。 | MỚI – bù tình huống chọn theo giá |
| MỚI | どれが好きですか。 | MỚI – bù dạng hỏi sở thích trong nhóm |
| Lược | これはなんですか。／あれはだれのかばんですか。 | Đều chỉ được vật rồi hỏi tiếp tên hoặc chủ sở hữu. Cùng thẻ vị trí với ví dụ 1 và 3. Nhắc khác どれ ở phần khi nào dùng. |

## 4. Quyết định đã tự đưa ra

- Dùng Narumi ở quầy vì Hùng đã là nhân vật chính ở một bài mới trong cùng lượt. Giữ cảnh chiếc bình gần khách đúng vùng それ.
- Giữ あなた trong câu gốc 10 nhưng không lặp trong lời khuyên giao tiếp. Khi biết tên người nghe, cách gọi bằng tên thường dễ dùng hơn.
- Giữ これ／それ／あれ trong cùng một chương vì cùng làm đại từ thay cho vật đã xác định. Tách どれ ra vì còn cần người nghe chọn.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát 10 ví dụ, hai câu mẫu, một bẫy và câu kết. Kiểm lại vị trí người nói và người nghe ở sáu câu chỉ vật để cùng khớp bản dịch.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
