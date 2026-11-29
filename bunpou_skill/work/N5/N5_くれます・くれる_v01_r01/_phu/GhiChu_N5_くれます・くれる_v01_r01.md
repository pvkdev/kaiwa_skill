# Ghi chú biên tập – N5_くれます・くれる_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 〜くれます／くれる – Ai đó cho mình hoặc người phía mình
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Chương một giữ hướng trao từ người cho về người nói hoặc phía mình; chương hai nêu が và lược vai; chương ba giữ dạng kính ngữ của phần nâng cao.
- Bài này dạy cách trao vật với をくれる. Mẫu Vてくれる chỉ được nhắc để phân biệt phạm vi.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Kể ai tặng gì cho phía mình | 4 | 4 | 0 | 4 |
| 3.2 Trả lời ai cho và lược vai đã biết | 10 | 5 | 0 | 5 |
| 3.3 Nói kính trọng về người tặng | 2 | 2 | 2 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Ví dụ 1 |
| 2 | 3.1 | 1 | Ví dụ 2 |
| 3 | 3.1 | 2 | Ví dụ 3 |
| 4 | 3.1 | 2 | Ví dụ 4 |
| 5 | 3.2 | 3 | Ví dụ 5 |
| 6 | 3.2 | 4 | Ví dụ 7 |
| 7 | 3.2 | 5 | Ví dụ 10 |
| 8 | 3.2 | 6 | Ví dụ 13 |
| 9 | 3.2 | 6 | Ví dụ 14 |
| 10 | 3.3 | 7 | Nâng cao, ví dụ 1 |
| 11 | 3.3 | 7 | Nâng cao, ví dụ 2 |
| 12 | 3.3 | 7 | MỚI – minh họa dạng chưa qua |
| 13 | 3.3 | 7 | MỚI – lược người nhận đã rõ |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | 〔Người nhận〕は〔Người cho〕に〔Vật〕をくれました | 〔Người cho〕は〔Người nhận〕に〔Vật〕をくれました | くれる giữ người cho làm chủ ngữ ở cả hiện tại lẫn quá khứ; thứ tự đảo là cách nhìn của もらう. |
| 2 | 吉田さんは私の父に本をくれます。 → đã tặng | 吉田さんは私の父に本をくれます。 → sẽ tặng | Giữ nguyên tiếng Nhật và đặt ngữ cảnh sắp nhận quà để khớp với くれます. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 浅見さんは私にプレゼントをくれます。 | Ví dụ 1 |
| Chọn | 吉田さんは私の父に本をくれます。 | Ví dụ 2 |
| Chọn | 渡辺さんは妹に花をくれました。 | Ví dụ 3 |
| Chọn | 田村さんは私の家族に犬をくれた。 | Ví dụ 4 |
| Chọn | 伊藤さんが私に手帳をくれました。 | Ví dụ 5 |
| Chọn | グェットさんがお菓子をくれました。 | Ví dụ 7 |
| Chọn | 電子辞書をくれました。 | Ví dụ 10 |
| Chọn | だれがくれましたか？ | Ví dụ 13 |
| Chọn | 田中さんがくれました。 | Ví dụ 14 |
| Chọn | 先生が私に日本語の本をくださいました。 | Nâng cao, ví dụ 1 |
| Chọn | 社長が妹にケーキをくださいました。 | Nâng cao, ví dụ 2 |
| MỚI | 先生が私に写真をくださいます。 | MỚI – minh họa dạng chưa qua |
| MỚI | 先生がペンをくださいました。 | MỚI – lược người nhận đã rõ |
| Lược | だれがくれますか？／田中さんがくれます。 | Đã dùng cặp hỏi đáp quá khứ để phủ cùng cách lược và trọng tâm が. |
| Lược | 本をくれます。 | Dạng lược hai vai đã được thể hiện rõ bằng ví dụ từ điển điện tử. |

## 4. Quyết định đã tự đưa ra

- Mẫu くださる được giữ vì có trong phần nâng cao, riêng hai ví dụ mới cho dạng phi quá khứ và lược người nhận.
- Danh tính nhân vật giữ theo tiếng Nhật khi lời dịch Việt không nhất quán với cách ghi Katakana, như クォア trong một ví dụ không tuyển.

## 5. Kết quả kiểm tra

- Tự thẩm định: Kiểm đủ chiều trao, vai của は／が và に, ba mức lược, kính ngữ.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
