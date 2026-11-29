# Ghi chú biên tập – N4_てきます_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 〜てきます – Làm rồi đi về phía đây
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol (high)

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: 〜てきます – Làm rồi đi về phía đây
- Các dòng cấu trúc trong bài gốc: V thể て ＋ 来ます. Một số ví dụ viết きます hoặc きました bằng kana.
- Gán thẻ cấu trúc cho từng cách dùng: Một chương theo ý hướng về điểm mốc, giữ đủ sáu ví dụ. Giải thích hai nhóm tình huống đi làm rồi quay lại và di chuyển về phía đang quan sát.
- Cách nói thường gặp: Bài gốc không tách mục này.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Hành động gắn với hướng về điểm mốc | 6 | 6 | 0 | 6 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc câu 1 |
| 2 | 3.1 | 1 | Bài gốc câu 2 |
| 3 | 3.1 | 1 | Bài gốc câu 3 |
| 4 | 3.1 | 1 | Bài gốc câu 4 |
| 5 | 3.1 | 1 | Bài gốc câu 5 |
| 6 | 3.1 | 1 | Bài gốc câu 6 |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | Thầy giáo đã từ phòng họp đi ra và đến đây. | Thầy đã từ phòng họp đi ra. | 出てきました trong tình huống ở hành lang đánh dấu đi ra và xuất hiện, không cần thầy tới sát người kể. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | おみやげを持ってきます。 | Cùng lúc mang vật và đi về phía điểm mốc. |
| Chọn | ちょっと新聞を買って来ます。 | Đi mua rồi trở lại chỗ bạn chờ. |
| Chọn | ちょっとお金を崩して来ますから、ここで待っていてください。 | Có lời nhờ đợi làm rõ chỗ quay lại. |
| Chọn | 学校にかばんを忘れたので、ちょっと取って来ます。 | Quay lại sau khi đi lấy đồ bỏ quên. |
| Chọn | 母はいつも出かけると一杯ポケットティッシュをもらってきます。 | Hành động nhận đồ rồi về, kể thói quen của người khác. |
| Chọn | 先生が会議室から出てきました。 | Mở rộng sang di chuyển từ trong ra phía người quan sát. |

## 4. Quyết định đã tự đưa ra

- Chọn tên Arisa sau khi tra phần mở màn các bài đã có và giữ nghề giáo viên.
- Không tách thành nghĩa thời gian của てくる vì bài gốc chỉ dạy di chuyển. Giữ nguyên cách viết 来ます／きます theo từng câu.
- Đặt ví dụ bẫy 持っていきます cạnh lời nhắc về điểm mốc để so hướng đi.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã đối chiếu cả 6 câu gốc, câu mẫu, câu bẫy, câu kết. Kiểm hướng của 来る và きます, cách dịch お金を崩す, sắc thái của 出てきました và việc 持ってくる không nhất thiết là quay về cùng nơi vừa rời đi.
- validate.py: ĐẠT – 0 lỗi, 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
