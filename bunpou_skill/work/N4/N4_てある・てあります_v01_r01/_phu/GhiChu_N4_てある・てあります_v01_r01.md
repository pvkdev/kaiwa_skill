# Ghi chú biên tập – N4_てある・てあります_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 〜てある／てあります – Đã làm sẵn và còn kết quả
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol high

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: trạng thái hay việc sẵn sàng do làm có chủ ý.
- Các dòng đầu: Nが ＋ V tha động từてあります; Nは ＋ nơiに ＋ V tha động từてあります. Mục ③ có Nを Vてある.
- Thẻ 1–2 mô tả trạng thái, thẻ 3 báo chuẩn bị. Hai khả năng は ở hai chương khác nhau theo loại cụm: vật ở nơi nào và việc đã biết chuẩn bị xong chưa.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Trạng thái | 11 | 6 | 0 | 6 |
| 3.2 Chuẩn bị | 4 | 4 | 0 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc Câu 1 |
| 2 | 3.1 | 1 | Bài gốc Câu 2 |
| 3 | 3.1 | 2 | Bài gốc Câu 3 |
| 4 | 3.1 | 1 | Bài gốc Câu 4 |
| 5 | 3.1 | 1 | Bài gốc Câu 5 |
| 6 | 3.1 | 1 | Bài gốc Câu 9 |
| 7 | 3.2 | 3 | Bài gốc Câu 10, bỏ nhãn vai |
| 8 | 3.2 | 3 | Bài gốc Câu 12, bỏ nhãn vai |
| 9 | 3.2 | 3 | Bài gốc Câu 13, bỏ nhãn vai |
| 10 | 3.2 | 3 | Bài gốc Câu 14 |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | Cửa đã được mở | Cửa sổ đã được mở sẵn. | 窓 là cửa sổ. |
| 2 | Điện đã được tắt. | Lúc đó đèn đã được tắt rồi. | Cảnh nói tới đèn phòng, và ありました chỉ thời quá khứ của trạng thái. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 窓が開けてあります。 | Trạng thái cửa sổ do người mở |
| Chọn | 電気が消してありました。 | Kết quả ở thời điểm quá khứ |
| Chọn | 問題は15ページに書いてあります。 | Chủ đề đã biết với は và vị trí に |
| Chọn | 机の上に辞書が置いてあります。 | Nêu có vật đã được đặt ở một nơi |
| Chọn | ケーキが切ってありますよ。食べましょう。 | Kết quả cắt còn thấy và sẵn để ăn |
| Chọn | 駅の壁に、いろいろなポスターが貼ってある。 | Dạng thường てある với đồ dán lên tường |
| Chọn | お迎えに来ました。門の前にわたしの車を止めてありますから、すぐに出発できます。 | Đã đậu xe để đi được ngay |
| Chọn | 旅行は来週ですよね。準備はもうしてありますか。 | Chuẩn bị đã biết đưa lên làm chủ đề |
| Chọn | ええ、３時の新幹線と駅前のホテルを予約してありますから、大丈夫です。 | Đặt tàu và khách sạn sẵn trước chuyến đi |
| Chọn | わたしはもう夏休みの計画表を作ってあります。 | Người nói nêu chính việc mình chuẩn bị |
| Lược | Câu 6 | Lượt dẫn giới thiệu ảnh, không có mẫu. |
| Lược | Câu 7–8, 15–17 | Các trạng thái đặt hoặc viết đã có đại diện rõ ràng; câu 7 có hai diễn đạt tương tự. |
| Lược | Câu 11 | Lượt cảm ơn, không có mẫu. |
| Lược | ドア が開けてあります。 | Gần trùng câu 窓が開けてあります; đối chiếu dạng ở bẫy. |
| Lược | ドア を開けました。 | Dùng làm câu bẫy, nằm ngoài mẫu. |

## 4. Quyết định đã tự đưa ra

- Dùng tên Tetsu và cảnh bàn giao đồ dùng. Câu kết có Nは với vị trí cụ thể để lời chỉ dẫn dễ hình dung.
- Bỏ nhãn vai và ngoặc dùng bao lời thoại trong câu 10, 12, 13. Giữ nguyên lời thoại và dấu câu sau chuẩn hóa khoảng trắng.
- Bẫy giữ đối chiếu ました ở bài gốc. てあります nêu trạng thái tương ứng, động từ chính vẫn là tha động từ.
- Hậu kiểm đổi tên nhân vật chính từ Kenji sang Tetsu vì tên cũ xuất hiện trong mở màn bài khác của lô Minna.

## 5. Kết quả kiểm tra

- Tự thẩm định: đã rà 10 ví dụ, hai câu mẫu, câu bẫy và câu kết; kiểm trợ từ, tha động từ, thời điểm và trạng thái còn lại.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
