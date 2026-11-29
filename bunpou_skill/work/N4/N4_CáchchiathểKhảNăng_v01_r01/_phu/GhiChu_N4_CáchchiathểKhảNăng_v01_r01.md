# Ghi chú biên tập – N4_CáchchiathểKhảNăng_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: Cách chia thể Khả Năng – Có thể làm được
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol high

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: đổi dạng động từ để nói có thể thực hiện.
- Các dòng cấu trúc: nhóm I đổi âm hàng い sang hàng え trước ます; nhóm II bỏ ます ＋ られます; します → できます／来ます → 来られます.
- Tách dòng nhóm III thành hai thẻ vì hai động từ đổi khác nhau và chưa có câu gốc đầy đủ với 来られます.
- Phần 見える／聞こえる là đối chiếu, đưa vào bẫy. Giữ một câu 見られます của phần này trong chương khả năng vì đúng mẫu chính.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Thể khả năng | 9 | 5 | 1 | 6 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 2 | Bài gốc Phần 見える／聞こえる câu 3 |
| 2 | 3.1 | 1 | Bài gốc Ví dụ sử dụng câu 1 |
| 3 | 3.1 | 1 | Bài gốc Ví dụ sử dụng câu 3 |
| 4 | 3.1 | 2 | Bài gốc Ví dụ sử dụng câu 7 |
| 5 | 3.1 | 3 | Bài gốc Ví dụ sử dụng câu 8 |
| 6 | 3.1 | 4 | MỚI – Phủ dạng 来る bất quy tắc |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | Anh Kimura có thể bơi được khoảng bao lâu? | Nếu dịch câu lược, dùng Anh Kimura có thể bơi được đến mức nào? hoặc xác định rõ hỏi thời gian/khoảng cách qua ngữ cảnh. | どのぐらい trong câu gốc không mặc định hỏi thời gian. |
| 2 | Tôi có thể đọc báo nhật. | Mình đọc được báo Nhật. | Sửa viết hoa tên nước trong bản dịch. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | この席なら映画がよく見られます。 | Điều kiện cho phép xem rõ |
| Chọn | 中国語の歌が歌える？ | Nhóm I, âm い đổi thành え |
| Chọn | 日本の新聞が読めます。 | Nhóm I, âm み đổi thành め |
| Chọn | アンさんは納豆が食べられますが、私は食べられません。納豆が大嫌いですから。 | Nhóm II ở khẳng định và phủ định |
| Chọn | 私は車の運転ができませんから、電車で来ました。 | Nhóm III, する thành できる |
| MỚI | 明日の午後なら来られます。 | Phủ dạng 来る bất quy tắc |
| Lược | 窓から富士山が見えます。 | Dùng làm câu bẫy, không tính ví dụ thể khả năng. |
| Lược | 隣の部屋から音楽が聞こえます。 | Động từ tri giác tự nhiên, có giải thích 聞こえる ở bẫy. |
| Lược | 木村さんはどのぐらい泳げますか。 | Dạng nhóm I đã có hai âm cuối khác nhau. |
| Lược | 昨日は試験がとても心配で、あまり寝られませんでした。 | Phủ định nhóm II đã có, ưu tiên câu có cả khẳng định và phủ định. |
| Lược | 英語と日本語は話せるが、韓国語は話せない。 | Đã sử dụng 話せます ở câu kết và đủ ví dụ nhóm I. |
| Lược | あなたのアパートでは、ペットが飼えますか。 | Có điều kiện bên ngoài; chọn câu ghế ngồi để đồng thời phủ nhóm II. |

## 4. Quyết định đã tự đưa ra

- Giữ tên Akemi và tình huống ở quán mì; không cần thêm nghề hay ngoại hình. Câu kết nêu khả năng giúp giao tiếp trong lúc cần.
- Thêm đúng một ví dụ mới cho dạng bất quy tắc 来られます. Các câu biến đổi từ đơn trong bài gốc không tính là ví dụ trọn câu.
- Giữ lưu ý nhóm II có từ mang âm hàng い trước ます, minh họa 見ます. Bỏ câu vè của nguồn vì không cần để giải thích cách chia.
- Hậu kiểm đổi tên nhân vật chính từ Suzuki sang Akemi vì tên cũ xuất hiện trong mở màn bài khác của lô Minna.

## 5. Kết quả kiểm tra

- Tự thẩm định: đã rà sáu ví dụ, câu mẫu, câu bẫy và câu kết; đối chiếu nhóm động từ, nghĩa khả năng và hai cặp động từ tri giác.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
