# Ghi chú biên tập – N5_Phânbiệtこ、そ、あ、ど_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: Phân biệt こ、そ、あ、ど – Chọn từ chỉ đồ, nơi hoặc hướng
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Giữ đủ bốn dòng riêng: これ／それ／あれ／どれ; この／その／あの／どの ＋ N; ここ／そこ／あそこ／どこ; こちら／そちら／あちら／どちら.
- Chương 3.4 có thẻ どちら với hai lựa chọn. Chương 3.5 tách quy chiếu trong chuyện đang nói: この kéo điều mới nêu vào gần câu, その theo điều vừa nêu, あの gợi điều đã quen hoặc cùng nhớ.
- Nguồn không có câu riêng cho nhóm ここ và こちら. Các ví dụ mới ở đó minh họa đúng bốn gốc trong mỗi bộ, cộng một câu cho hai lựa chọn.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Dùng từ đứng riêng để chỉ vật | 2 | 2 | 2 | 4 |
| 3.2 Đặt từ chỉ ngay trước danh từ | 3 | 3 | 1 | 4 |
| 3.3 Dùng từ chỉ nơi chốn | 0 | 0 | 4 | 4 |
| 3.4 Chỉ hướng hoặc hỏi lịch sự bằng bộ こちら | 0 | 0 | 5 | 5 |
| 3.5 Chỉ điều đã nhắc hoặc điều cùng nhớ trong cuộc nói chuyện | 3 | 3 | 1 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Gốc 1, vật ở chỗ người nói |
| 2 | 3.1 | 2 | Gốc 3, chọn trong ba chiếc |
| 3 | 3.1 | 1 | MỚI – vật ở phía người nghe |
| 4 | 3.1 | 1 | MỚI – vật xa cả hai |
| 5 | 3.2 | 3 | Gốc 2, この đứng trước 本 |
| 6 | 3.2 | 4 | Gốc 4, hỏi có danh từ |
| 7 | 3.2 | 3 | Gốc 5, この trước 中 |
| 8 | 3.2 | 3 | MỚI – bù trường hợp danh từ ở xa |
| 9 | 3.3 | 5 | MỚI – minh họa nơi tại phía người nói |
| 10 | 3.3 | 5 | MỚI – minh họa nơi ở phía người nghe |
| 11 | 3.3 | 5 | MỚI – minh họa nơi xa |
| 12 | 3.3 | 6 | MỚI – minh họa hỏi vị trí thật |
| 13 | 3.4 | 7 | MỚI – lời mời đi về phía người nói |
| 14 | 3.4 | 7 | MỚI – lời chỉ nơi ở phía người nghe |
| 15 | 3.4 | 7 | MỚI – nơi xa hai bên trong lời chỉ lịch sự |
| 16 | 3.4 | 8 | MỚI – hỏi vị trí lịch sự |
| 17 | 3.4 | 9 | MỚI – bù hỏi về hai lựa chọn |
| 18 | 3.5 | 10 | Gốc 6, chỉ người vừa nói tới |
| 19 | 3.5 | 11 | Gốc 7, そのこと nối ý cần xác nhận |
| 20 | 3.5 | 12 | Gốc 8, あの gợi nơi từng quen |
| 21 | 3.5 | 12 | MỚI – bù ví dụ hai người cùng nhớ một nơi |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | これは私の本です。 | Gốc 1, vật ở chỗ người nói |
| Chọn | かばんは三つあります。どれがあなたのですか。 | Gốc 3, chọn trong ba chiếc |
| MỚI | それを貸してください。 | MỚI – vật ở phía người nghe |
| MỚI | あれは学校です。 | MỚI – vật xa cả hai |
| Chọn | この本は私のです。 | Gốc 2, この đứng trước 本 |
| Chọn | どのかばんがあなたのですか。 | Gốc 4, hỏi có danh từ |
| Chọn | この中に何がありますか。 | Gốc 5, この trước 中 |
| MỚI | あの店は休みです。 | MỚI – bù trường hợp danh từ ở xa |
| MỚI | ここで休みます。 | MỚI – minh họa nơi tại phía người nói |
| MỚI | そこにかばんを置いてください。 | MỚI – minh họa nơi ở phía người nghe |
| MỚI | あそこに図書館があります。 | MỚI – minh họa nơi xa |
| MỚI | トイレはどこですか。 | MỚI – minh họa hỏi vị trí thật |
| MỚI | こちらへどうぞ。 | MỚI – lời mời đi về phía người nói |
| MỚI | そちらです。 | MỚI – lời chỉ nơi ở phía người nghe |
| MỚI | 会議室はあちらです。 | MỚI – nơi xa hai bên trong lời chỉ lịch sự |
| MỚI | 出口はどちらですか。 | MỚI – hỏi vị trí lịch sự |
| MỚI | コーヒーとお茶では、どちらが好きですか。 | MỚI – bù hỏi về hai lựa chọn |
| Chọn | 新しい市長が決まった。この人は高校時代の友達です。 | Gốc 6, chỉ người vừa nói tới |
| Chọn | 実験は安全だろうか。そのことを確かめてから始めたい。 | Gốc 7, そのこと nối ý cần xác nhận |
| Chọn | 子供のころ、よく近くの公園で遊んだ。あの公園がまだ残っているだろうか。 | Gốc 8, あの gợi nơi từng quen |
| MỚI | あの店に行きましょう。 | MỚI – bù ví dụ hai người cùng nhớ một nơi |

## 4. Quyết định đã tự đưa ra

- Chọn tên Hanwen sau khi đối chiếu phần mở của các video trong kho.

- Dùng toàn bộ tám ví dụ văn bản gốc. Minh họa trên trang chỉ hỗ trợ nhóm từ, không đưa hình vào kịch bản.
- Chọn ngữ cảnh hỏi quầy để câu kết dùng どちら tự nhiên. Nội dung chỉ hai lựa chọn nêu ‘thường dùng’ để giữ sắc thái thay vì tuyệt đối hóa.
- Ở phần quy chiếu lời kể, giải thích từ khó vừa đủ và giữ nguyên câu gốc dài. Ảnh và không gian chỉ dùng cụ thể khi cần làm rõ các từ.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát đủ năm chương, các bộ こ・そ・あ・ど, hai cách hỏi lựa chọn và ba ví dụ chỉ điều đã nói. Đã kiểm câu mới theo cảnh và đối chiếu từng dòng tô màu.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
