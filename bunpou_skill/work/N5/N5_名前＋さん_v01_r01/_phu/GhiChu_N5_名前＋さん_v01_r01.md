# Ghi chú biên tập – N5_名前＋さん_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 名前＋さん – Gọi người khác lịch sự bằng tên
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Nguồn có một cấu trúc họ／tên ＋ さん. Dùng để gọi trực tiếp hoặc nhắc người khác. Hai tình huống cùng cơ chế, giữ chung chương.
- Nguồn có hai câu mang mẫu và một lượt đáp không có mẫu. Giữ câu mang mẫu theo thứ tự. Thêm hai ví dụ mới để đủ bốn, một dạng gọi, một dạng nhắc tên người gửi.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Gọi hoặc nhắc đến một người bằng tên kèm さん | 2 | 2 | 2 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Gốc 1, nhắc về người thứ ba |
| 2 | 3.1 | 1 | Gốc 2, bỏ nhãn người nói ở đầu dòng, giữ nguyên lời hỏi |
| 3 | 3.1 | 1 | MỚI – gọi trực tiếp trước thông tin ngắn |
| 4 | 3.1 | 1 | MỚI – nhắc tên người gửi trong cụm có から |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | あの方はミラーさんです。 | Gốc 1, nhắc về người thứ ba |
| Chọn | ミラーさんは学生ですか。 | Gốc 2, bỏ nhãn người nói ở đầu dòng, giữ nguyên lời hỏi |
| MỚI | 佐藤さん、財布です。 | MỚI – gọi trực tiếp trước thông tin ngắn |
| MỚI | 田中さんからの手紙です。 | MỚI – nhắc tên người gửi trong cụm có から |
| Lược | いいえ、会社員です。 | Lượt đáp không chứa さん. Giữ thông tin người đáp làm nhân viên công ty trong phần cách ghép. |

## 4. Quyết định đã tự đưa ra

- Chọn tên Shion sau khi đối chiếu phần mở của các video trong kho.

- Tách nhãn 鈴木 và ミラー ra khỏi câu được đọc, vì chúng là vai nói trong bài gốc. Nhắc Suzuki ở tình huống.
- Giữ ちゃん trong phần sắc thái cho đúng mức độ thân mật. Chọn tự giới thiệu làm bẫy để minh họa rõ không dùng さん cho tên mình.
- Giữ Shion ở vai người đón khách. Tên Tanaka xuất hiện trong câu kết ở lời gọi trực tiếp.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã kiểm hai câu gốc, hai câu mới, câu mẫu và câu kết. Soát cách dịch anh/chị theo từng người, và vị trí さん trước các trợ từ.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
