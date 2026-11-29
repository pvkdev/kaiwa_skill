# Ghi chú biên tập – N4_Câuhỏicótừđểhỏi「〜か」_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: Từ để hỏi ＋ 〜か – Lồng câu hỏi vào câu lớn
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol (high)

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: Từ để hỏi ＋ 〜か – Lồng câu hỏi vào câu lớn
- Các dòng cấu trúc trong bài gốc: Từ để hỏi ＋ V／Aい thể thường ＋ か、〜. Từ để hỏi ＋ Aな／N bỏ だ ＋ か、〜.
- Gán thẻ cấu trúc cho từng cách dùng: Ba thẻ tương ứng V, Aい và nhóm Aな／N. Chọn năm câu ghép trọn vẹn. Ví dụ いつか thuộc thẻ vị ngữ danh từ/từ hỏi nối trực tiếp; 何番線 và 好き minh họa hai nhánh rõ.
- Cách nói thường gặp: Bài gốc không tách mục này.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Đưa điều muốn hỏi vào trong câu | 5 | 5 | 0 | 5 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc câu 3 |
| 2 | 3.1 | 2 | Bài gốc câu 6 |
| 3 | 3.1 | 3 | Bài gốc câu 9 |
| 4 | 3.1 | 3 | Bài gốc câu 12 |
| 5 | 3.1 | 3 | Bài gốc câu 15 |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | Đến ga Tokyo thì đi đường tàu số mấy. | Đi đến ga Tokyo thì lên tàu ở sân ga số mấy. | 何番線 hỏi sân ga/đường ray đánh số tại nhà ga, không hỏi tên tuyến tàu. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 電車が何時に大阪に着くか知っていますか。 | Có cả か của cụm lồng và か cuối của câu lớn. |
| Chọn | プレゼントは何がいいか彼に聞きましょう。 | Phủ tính từ い và câu lớn là lời rủ. |
| Chọn | 彼に初めて会ったのはいつか忘れてしまいました。 | いつ làm vị ngữ trong cụm, không có です hay だ. |
| Chọn | 東京駅までは何番線か教えてください。 | Phủ danh từ 何番線 và lời nhờ ở câu lớn. |
| Chọn | どうしてうるさい音楽が好きか彼に聞きました。 | Tính từ な và cụm hỏi nguyên nhân. |
| Lược | Câu 1, 2, 4, 5, 7, 8, 10, 11, 13, 14 | Các mệnh đề đứng riêng trong từng cụm minh họa ghép câu. Giữ năm câu hoàn chỉnh đã lồng câu hỏi. |

## 4. Quyết định đã tự đưa ra

- Chọn mẫu hiển thị Từ để hỏi ＋ 〜か để người học nhìn thấy cách nối, giữ nghĩa tiêu đề mô tả của bài gốc.
- Dùng tên và nghề y tá của Okada, dùng lời nhờ đồng nghiệp cho biết giờ đón phù hợp với tác vụ ở sảnh.
- Đổi tên nhân vật chính khi hậu kiểm để tránh trùng với bài khác trong cùng lượt Minna.
- Tách hai chức năng của か ở câu hỏi về giờ tàu; dùng かどうか làm bẫy đối chiếu.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát 5 câu gốc hoàn chỉnh, câu mẫu, câu bẫy và câu kết. Kiểm riêng vị trí か ở cụm lồng và cuối câu hỏi, いつ trước か, danh từ 何番線 và tính từ 好き. Chỉnh lời dẫn cho khớp đúng người có sổ trực.
- validate.py: ĐẠT – 0 lỗi, 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
