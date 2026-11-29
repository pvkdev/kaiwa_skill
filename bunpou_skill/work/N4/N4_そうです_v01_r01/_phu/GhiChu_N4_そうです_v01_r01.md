# Ghi chú biên tập – N4_そうです_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 〜そうです – Nghe nói, theo thông tin
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol (high)

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: 〜そうです – Nghe nói, theo thông tin
- Các dòng cấu trúc trong bài gốc: V thể thường ＋ そうです. Aい thể thường ＋ そうです. Aな／N ＋ だ／じゃない／だった／じゃなかった ＋ そうです.
- Gán thẻ cấu trúc cho từng cách dùng: Một cách dùng thuật lại, ba thẻ. Chọn V phủ định, quá khứ và tương lai; Aい; Aな và N ở khẳng định hiện tại. Các dạng còn lại nằm trong giải thích thẻ.
- Cách nói thường gặp: Bài gốc không tách mục này.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Thuật lại thông tin đã nghe hoặc đọc | 15 | 6 | 0 | 6 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 2 | Bài gốc câu 1 |
| 2 | 3.1 | 3 | Bài gốc câu 2 |
| 3 | 3.1 | 1 | Bài gốc câu 3 |
| 4 | 3.1 | 1 | Bài gốc câu 4 |
| 5 | 3.1 | 3 | Bài gốc câu 5 |
| 6 | 3.1 | 1 | Bài gốc câu 15 |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | あのレストランはおいしいそうです。 | Tính từ い nguyên dạng, đối chiếu với おいしそう. |
| Chọn | 彼はげんきだそうです。 | Tính từ な ở khẳng định hiện tại. |
| Chọn | 雨が降らないそうです。 | Thuật lại một dự báo phủ định. |
| Chọn | 彼女はアメリカにいったそうです。 | Thuật lại sự việc đã xảy ra. |
| Chọn | あのきれいな人は山田さんの奥さんだそうです。 | Vị ngữ danh từ giữ だ. |
| Chọn | 天気予報によると、あしたは雪が降るそうです。 | Nêu rõ nơi có thông tin bằng によると. |
| Lược | Câu 6–14 | Các nhóm từ và thời đã có ví dụ. Giữ câu 15 để minh họa thêm によると. |

## 4. Quyết định đã tự đưa ra

- Đổi tên Somchai đã dùng thành Sayaka sau khi tra phần mở. Giữ bối cảnh làm tranh và chọn tin chuyển phòng từ thông báo.
- Giữ sáu câu gốc để phủ cách nối, không thêm ví dụ. Giải thích sự khác nhau với vẻ ngoài bằng một câu riêng trong bẫy.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát 6 câu gốc, câu mẫu, câu bẫy và câu kết. Kiểm thể thường, phủ định, quá khứ và だ của Aな／N. Đối chiếu mẩu thông báo về tầng hai và khác biệt giữa 落ちそう với 落ちるそう.
- validate.py: ĐẠT – 0 lỗi, 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
