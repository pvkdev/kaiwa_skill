# Ghi chú biên tập – N4_Phânbiệt「もう」và「まだ」_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: Phân biệt「もう」 và「まだ」 – Đã rồi, vẫn còn, vẫn chưa
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol high

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: もう báo đã qua mốc; まだ báo còn tiếp diễn hoặc chưa xảy ra tùy đuôi.
- Các dòng cấu trúc trong bài gốc: もう ＋ Vた／Vました, まだ ＋ Vています, まだ ＋ Vていません.
- Gán thẻ cấu trúc theo thứ tự ba dòng.
- Cách nói thường gặp: まだです, câu đáp ngắn được nêu đích danh ở bài gốc.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Đã xong | 6, gồm câu 1 cũng minh họa 3.3 | 5 | 0 | 5 |
| 3.2 Vẫn tiếp tục | 1 | 1 | 3 | 4 |
| 3.3 Vẫn chưa | 1 | 1 | 3 | 4 |
| 3.4 まだです | 1 | 1 | 0 | 1 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc câu 2 |
| 2 | 3.1 | 1 | Bài gốc câu 3 |
| 3 | 3.1 | 1 | Bài gốc câu 5 |
| 4 | 3.1 | 1 | Bài gốc câu 6 |
| 5 | 3.1 | 1 | Bài gốc câu 8 |
| 6 | 3.2 | 2 | Bài gốc câu 7, khẩu ngữ てる |
| 7 | 3.2 | 2 | MỚI – còn tiếp diễn, thời tiết |
| 8 | 3.2 | 2 | MỚI – còn tiếp diễn, trạng thái ngủ |
| 9 | 3.2 | 2 | MỚI – còn giữ thói quen |
| 10 | 3.3 | 3 | Bài gốc câu 1, thẻ 3 ở vế sau |
| 11 | 3.3 | 3 | MỚI – bữa ăn chưa thực hiện |
| 12 | 3.3 | 3 | MỚI – chuyến tàu chưa tới |
| 13 | 3.3 | 3 | MỚI – việc viết chưa thực hiện |
| 14 | 3.4 | – | Bài gốc câu 4 |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | từ kanji này | chữ Hán này | 漢字 chỉ chữ Hán đang được học, không nhất thiết là một từ. Giữ nguyên câu Nhật. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 冬休みの予定は、もう決めましたか。 | Câu hỏi tiến độ lịch sự |
| Chọn | はい、もう決めました。 | Xác nhận đã quyết định |
| Chọn | 昨日この漢字を勉強しましたが、読み方をもう忘れてしまいました。 | Xảy ra sớm hơn dự kiến |
| Chọn | お父さんはもう帰ったみたいです。 | Quá khứ bên trong lời suy đoán |
| Chọn | ううん、もうやめた。 | Tình trạng đã thay đổi |
| Chọn | 日本語、まだ勉強してる？ | Câu hỏi thân mật về hoạt động còn tiếp tục |
| MỚI | まだ雨が降っています。 | Mưa còn kéo dài |
| MỚI | 赤ちゃんはまだ寝ています。 | Ngủ còn kéo dài |
| MỚI | まだピアノを練習しています。 | Thói quen còn duy trì |
| Chọn | 石田さんはもう来ましたが、田中さんはまだ来ていません。 | Đối chiếu đã đến và chưa đến |
| MỚI | まだ昼ごはんを食べていません。 | Việc cá nhân chưa làm |
| MỚI | 電車はまだ駅に着いていません。 | Việc chưa đạt mốc |
| MỚI | まだ名前を書いていません。 | Nhóm còn việc chưa làm |
| Chọn | いいえ、まだです。 | Câu đáp rút gọn |

## 4. Quyết định đã tự đưa ra

- Đặt câu có cả もう và まだ vào phần phủ định, giảng rõ cả hai vế. Dùng câu hỏi nghỉ đông và câu đáp もう ở phần thứ nhất.
- Dùng まだです ở chương cụm nói thường gặp theo ghi chú trong bài gốc. Câu hỏi trong các ví dụ là lời thoại tiếng Nhật thực tế, không dùng để kiểm tra người học.
- Dùng tên Miharu với tình huống tiệm giặt. Chọn câu kết ở dạng thân mật vì cô đang nói với bạn.
- Bẫy đối chiếu もう với phủ định để tránh đánh đồng hai cách diễn đạt đều dùng vị ngữ phủ định.
- Hậu kiểm đổi tên nhân vật chính từ Sakura sang Miharu vì tên cũ xuất hiện trong mở màn bài khác của lô Minna.

## 5. Kết quả kiểm tra

- Tự thẩm định: đã rà 14 ví dụ, ba câu mẫu, câu bẫy và câu kết. Đối chiếu mốc ở mỗi cảnh và cụm tô màu Nhật–Việt.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
