# Ghi chú biên tập – N4_しか〜ない_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: しか〜ない – Chỉ có, chỉ còn, chỉ làm
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol high

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: chỉ giữ một phần và phủ định các phần khác.
- Bài gốc ghi N (trợ từ) しか〜ない và だけしか〜ない. Ví dụ có cả danh từ chỉ loại, lượng tiền, người hay mốc thời gian.
- Tách thẻ 1 danh từ/lượng; thẻ 2 các trợ từ に／から／まで; thẻ 3 だけしか được nêu ở ghi chú. Không thêm cách dùng ngoài phạm vi nguồn.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Phạm vi giới hạn | 13 | 6 | 0 | 6 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc Câu 1 |
| 2 | 3.1 | 1 | Bài gốc Câu 6 |
| 3 | 3.1 | 2 | Bài gốc Câu 10 |
| 4 | 3.1 | 2 | Bài gốc Câu 11 |
| 5 | 3.1 | 2 | Bài gốc Câu 12 |
| 6 | 3.1 | 3 | Bài gốc Câu 13 |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | N là danh từ chỉ số lượng | N có thể là danh từ không chỉ số lượng, cũng có ví dụ lượng và mốc. | Các ví dụ 野菜しか, あなたにしか và ７時までしか chứng minh bài gốc đang dạy phạm vi rộng hơn dòng mô tả. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 今、１０００ドンしか持っていません。 | Số lượng tiền còn lại |
| Chọn | 彼は野菜しか食べないそうです。 | Giới hạn đối tượng ăn, không chỉ số lượng |
| Chọn | こんなことはあなたにしか話せません。 | Giữ に chỉ người được nói chuyện |
| Chọn | この映画は１６歳からしか見ることはできない。 | Giữ から chỉ mốc bắt đầu |
| Chọn | そのレストランは７時までしかやっていません。 | Giữ まで chỉ mốc cuối |
| Chọn | 今月はもうこれだけしかないです。 | Kết hợp だけ để nhấn phần còn lại |
| Lược | このクラスには、男が４人しかいません。 | Dạng lượng đã có, ưu tiên thêm trợ từ. |
| Lược | 私は韓国人の友達が少ないです。二人しかいません。 | Dạng lượng đã có. |
| Lược | 夕べ、２時間しか寝られませんでした。 | V khả năng phủ định đã có ở câu chỉ người nghe. |
| Lược | 冷蔵庫にはビールが一本しかないです。 | Dạng lượng đã có và ないです có ở câu だけしか. |
| Lược | 私はビールが好きですが、タイガーしか飲みません。 | Cùng dạng danh từ chỉ loại với câu rau. |
| Lược | 朝はコーヒーしか飲まなかった。 | Cùng dạng danh từ chỉ loại với câu rau. |
| Lược | ３０分しか待てませんよ。 | Cùng dạng lượng với câu tiền; khả năng phủ định có ở câu 10. |

## 4. Quyết định đã tự đưa ra

- Giữ tên Vĩnh; đổi bối cảnh sang khay thức ăn gần ga vì chỉ cần một chi tiết cho thấy phần còn lại.
- Chọn một ví dụ cho từng trợ từ に, から và まで, và giữ câu duy nhất có だけしか.
- Chỉ tô しか hoặc だけしか trong câu; phủ định có thể đứng xa, được giảng ở Cách ghép.
- Hậu kiểm đổi tên nhân vật chính từ Hùng sang Vĩnh vì tên cũ xuất hiện trong mở màn bài khác của lô Minna.

## 5. Kết quả kiểm tra

- Tự thẩm định: đã rà sáu ví dụ, câu mẫu, câu bẫy và câu kết; đối chiếu danh từ, trợ từ, phủ định và dịch nghĩa giới hạn.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
