# Ghi chú biên tập – N4_のに・が・てもを使い分ける_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: のに・が・てもを使い分ける – Chọn từ nối đúng ý
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol (high)

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: のに・が・てもを使い分ける – Chọn từ nối đúng ý
- Các dòng cấu trúc trong bài gốc: Sự thật ＋ のに. Mệnh đề ＋ が. Vて ＋ も／Aい bỏ い ＋ くても／N／Aな ＋ でも.
- Gán thẻ cấu trúc cho từng cách dùng: Thẻ 1 cho đủ các dạng của のに trong ví dụ. Thẻ 2 cho mệnh đề nối với が. Thẻ 3–6 cho Vて, Aい, danh từ và tính từ な với ても／でも.
- Cách nói thường gặp: Bài gốc không tách mục này.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 のに – sự thật đưa tới kết quả trái mong đợi | 2 | 2 | 2 | 4 |
| 3.2 が – nêu hai thông tin đối lập | 1 | 1 | 3 | 4 |
| 3.3 ても／でも – kết quả giữ nguyên dù điều kiện nào | 2 | 2 | 2 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc câu 1 |
| 2 | 3.1 | 1 | Bài gốc câu 4 |
| 3 | 3.1 | 1 | MỚI – Bổ sung tính từ い và kết quả trái kỳ vọng. |
| 4 | 3.1 | 1 | MỚI – Bổ sung Aな và kỳ vọng ở hiện tại. |
| 5 | 3.2 | 2 | Bài gốc câu 2 |
| 6 | 3.2 | 2 | MỚI – Thêm tương phản giữa kích thước và lượng khách. |
| 7 | 3.2 | 2 | MỚI – Thêm vế đầu phủ định và lời nhận xét về bản thân. |
| 8 | 3.2 | 2 | MỚI – Đối lập giữa hai chủ đề và hai ưu điểm. |
| 9 | 3.3 | 3 | Bài gốc câu 3 |
| 10 | 3.3 | 4 | Bài gốc câu 5 |
| 11 | 3.3 | 5 | MỚI – Nguồn chưa có danh từ ＋ でも; thêm tình huống thói quen. |
| 12 | 3.3 | 6 | MỚI – Nguồn chưa có tính từ な ＋ でも; thêm điều kiện khi chọn quán. |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 約束したのに、彼女は来ませんでした。 | Nêu kỳ vọng do đã hẹn, giữ cặp đối chiếu với が. |
| Chọn | 日曜日なのに、父は仕事に行きました。 | Vế đầu là sự thật hiện tại, danh từ dùng なのに. |
| MỚI | 安いのに、だれも買いません。 | Bổ sung tính từ い và kết quả trái kỳ vọng. |
| MỚI | 部屋は静かなのに、眠れません。 | Bổ sung Aな và kỳ vọng ở hiện tại. |
| Chọn | 約束しましたが、彼女は来ませんでした。 | Cùng sự kiện với のに, đổi cách nhìn và sắc thái. |
| MỚI | この店は小さいですが、人がたくさん来ます。 | Thêm tương phản giữa kích thước và lượng khách. |
| MỚI | 日本語はまだ上手じゃありませんが、毎日話しています。 | Thêm vế đầu phủ định và lời nhận xét về bản thân. |
| MỚI | 電車は速いですが、バスは安いです。 | Đối lập giữa hai chủ đề và hai ưu điểm. |
| Chọn | 明日雨が降っても、サッカーをします。 | Dạng động từ và giả định tương lai. |
| Chọn | 寒くても、窓を開けます。 | Dạng tính từ い và điều kiện đã biết. |
| MỚI | 休みの日でも、朝六時に起きます。 | Nguồn chưa có danh từ ＋ でも; thêm tình huống thói quen. |
| MỚI | 店が有名でも、混んでいたら入りません。 | Nguồn chưa có tính từ な ＋ でも; thêm điều kiện khi chọn quán. |

## 4. Quyết định đã tự đưa ra

- Giữ cặp hẹn không đến làm đối chiếu trực tiếp のに và が, rồi đặt nguyên ví dụ thời tiết ở chương ても.
- Bài gốc có 5 câu, chia 2／1／2. Thêm 2／3／2 câu để mỗi mẫu có đúng bốn ví dụ và đủ bốn nhánh của ても／でも.
- Đổi tên Quân đã dùng ở bài khác thành Ryohei sau khi tra phần mở. Chọn việc trả sách để kế hoạch bất biến có lý do.
- Trong chương が, chỉ giải thích chức năng đối lập trong phạm vi bài gốc.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã đối chiếu 5 câu gốc, 7 câu thêm, 3 câu mẫu, câu bẫy và câu kết. Kiểm cặp hẹn cùng sự việc, が nối vế với が đánh dấu chủ ngữ, và bốn dạng ても／でも. Câu về mở cửa sổ dùng điều kiện đã có, câu bóng đá dùng điều kiện chưa rõ.
- validate.py: ĐẠT – 0 lỗi, 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
