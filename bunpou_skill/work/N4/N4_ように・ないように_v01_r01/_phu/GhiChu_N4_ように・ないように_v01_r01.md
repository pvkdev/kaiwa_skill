# Ghi chú biên tập – N4_ように・ないように_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 〜ように／ないように – Để đạt, dặn, mong hoặc có vẻ
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol high

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: mục tiêu, yêu cầu, lời thuật, mong ước hoặc nhận định.
- Nguồn có bốn mục lớn và tiểu mục thuật lời trong mục 2. Tách phần tường thuật thành chương riêng vì nói về lời đã dặn, với bốn câu nguồn đủ khác dạng.
- Thẻ 1 cho mục tiêu; 2–4 cho lời dặn trực tiếp; 5 cho lời dặn thuật lại; 6–8 cho điều mong; 9 cho nhận định.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Mục tiêu | 13 | 6 | 0 | 6 |
| 3.2 Lời dặn | 12 | 6 | 0 | 6 |
| 3.3 Thuật lời dặn | 4 | 4 | 0 | 4 |
| 3.4 Mong, chúc | 18 | 6 | 0 | 6 |
| 3.5 Nhận định | 3 | 3 | 1 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc Mục 1 câu 1 |
| 2 | 3.1 | 1 | Bài gốc Mục 1 câu 2 |
| 3 | 3.1 | 1 | Bài gốc Mục 1 câu 7 |
| 4 | 3.1 | 1 | Bài gốc Mục 1 câu 8 |
| 5 | 3.1 | 1 | Bài gốc Mục 1 câu 10, sửa dấu cuối |
| 6 | 3.1 | 1 | Bài gốc Mục 1 câu 13 |
| 7 | 3.2 | 3 | Bài gốc Mục 2 câu 1, chỉ lấy lời dặn |
| 8 | 3.2 | 3 | Bài gốc Mục 2 câu 2 |
| 9 | 3.2 | 2 | Bài gốc Mục 2 câu 4 |
| 10 | 3.2 | 2 | Bài gốc Mục 2 câu 5 |
| 11 | 3.2 | 4 | Bài gốc Mục 2 câu 6 |
| 12 | 3.2 | 2 | Bài gốc Mục 2 câu 10 |
| 13 | 3.3 | 5 | Bài gốc Mục 2, lời thuật câu 1 |
| 14 | 3.3 | 5 | Bài gốc Mục 2, lời thuật câu 2 |
| 15 | 3.3 | 5 | Bài gốc Mục 2, lời thuật câu 3 |
| 16 | 3.3 | 5 | Bài gốc Mục 2, lời thuật câu 4 |
| 17 | 3.4 | 6 | Bài gốc Mục 3 câu 1 |
| 18 | 3.4 | 6 | Bài gốc Mục 3 câu 6 |
| 19 | 3.4 | 7 | Bài gốc Mục 3 câu 7 |
| 20 | 3.4 | 8 | Bài gốc Mục 3 câu 8 |
| 21 | 3.4 | 6 | Bài gốc Mục 3 câu 14 |
| 22 | 3.4 | 6 | Bài gốc Mục 3 câu 16 |
| 23 | 3.5 | 9 | Bài gốc Mục 4 câu 1 |
| 24 | 3.5 | 9 | Bài gốc Mục 4 câu 2 |
| 25 | 3.5 | 9 | Bài gốc Mục 4 câu 3 |
| 26 | 3.5 | 9 | MỚI – Nhận định trạng thái từ dấu hiệu nhìn thấy, dùng V thể thường |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | 赤ん坊を起こさないようにそっと布団を出た、 | 赤ん坊を起こさないようにそっと布団を出た。 | Cuối câu phải là dấu kết, không phải dấu phẩy. |
| 2 | Yamada đã nhờ John xem hộ bài tiếng Anh. | đang nhờ xem giúp phần tiếng Anh | 頼んでいる trong cảnh trước mắt diễn ra ở hiện tại. |
| 3 | 見思える | 見える | Sửa chữ chen thừa trong công thức, đối chiếu câu ví dụ dùng 見える. |
| 4 | trẻ em cúng có thể đọc được | trẻ em cũng đọc được | Sửa lỗi chính tả trong câu dịch. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | みんなによく見えるように、字を大きく書きました。 | Kết quả có thể nhìn rõ |
| Chọn | 忘れないように、メモします。 | Mục tiêu tránh quên |
| Chọn | 始発電車に間に合うように早く家を出た。 | Mục tiêu kịp chuyến đầu tiên |
| Chọn | 子どもにも読めるように名前に振り仮名をつけた。 | Dạng khả năng và khác người thực hiện |
| Chọn | 赤ん坊を起こさないようにそっと布団を出た。 | Tránh đánh thức em bé |
| Chọn | 風が入らないように窓を閉めておきましょう。 | Hành động ngăn gió lùa |
| Chọn | 明日はもっと早く来るように。 | Kết ở ように với lời yêu cầu khẳng định |
| Chọn | ここで、たばこを吸わないように。 | Lời cấm mềm hơn qua chỉ dẫn |
| Chọn | 健康のために、野菜を食べるようにしましょう。 | Rủ cùng cố thực hiện lời khuyên |
| Chọn | 忘れ物をしないようにしてください。 | Lời dặn có してください |
| Chọn | 時間内に終了するようお願いします。 | Lời đề nghị trang trọng thiếu に |
| Chọn | 私語は慎むようにしなさい。 | Lời người hướng dẫn dùng しなさい |
| Chọn | 田中さんに、私の部屋に来るように言ってください。 | Nhờ báo lại một yêu cầu |
| Chọn | 妻に、家ではたばこを吸わないように言われています。 | 言われる thuật lại lời dặn mình phải tránh |
| Chọn | 山田さんがジョンさんに英語を見てくれるように頼んでいる。 | 頼む nêu lời nhờ xem giúp |
| Chọn | お母さんにショートパンツをはいて学校へ行かないように注意された。 | 注意された nêu mình đã được nhắc |
| Chọn | 合格しますように。 | Lời cầu mong đứng cuối câu |
| Chọn | 皆さんお元気でありますように。 | Lời chúc cả nhóm trước khi chia tay |
| Chọn | 息子が大学に合格できるように神に祈った。 | Lời cầu gắn động từ 祈る |
| Chọn | 現状がさらに改善されるよう期待している。 | Kỳ vọng với よう期待, không に |
| Chọn | おふたりが幸せでありますように。 | Chúc hai người hạnh phúc |
| Chọn | あしたは雨が降りませんように。 | Lời mong phủ định kết ở ように |
| Chọn | 彼は大学を卒業してから、少し変わったように感じる。 | 感じる cho cảm nhận cá nhân |
| Chọn | この服を着ると、太っているように見える。 | 見える dựa vào vẻ ngoài |
| Chọn | こちらの色のほうがいいように思いますが…。 | 思う làm lời góp ý dè dặt |
| MỚI | 彼は少し疲れているように見えます。 | Bổ sung nhận định trạng thái với Vている ＋ ように見える. |
| Lược | Mục 1 câu 3–6, 9, 11–12 | Các mục tiêu đã có động từ trạng thái, khả năng, phủ định và việc chủ động ở sau; không cần thêm các cảnh uống thuốc. |
| Lược | Mục 2 câu 3, 9, 11–14 | Lời dặn dạng tỉnh lược, phủ định, cảnh trang trọng và しましょう đã có đại diện. |
| Lược | Mục 2 câu 7–8 | Hai câu này có chức năng mục tiêu trước hành động, như nhóm 3.1, nên không lấy thêm. |
| Lược | Mục 3 câu 2–5, 9–13, 15, 17–18 | Các lời chúc, cầu mong và ước đã có cả dạng đủ, lược, khẳng định và phủ định; ưu tiên cảnh gần gũi. |

## 4. Quyết định đã tự đưa ra

- Đổi Haruka vì đã dùng ở bài thể khả năng. Dò tên Lư và dùng cảnh đóng cửa phòng tập thoại để minh họa mục tiêu tránh kết quả.
- Lược đáp わかりました sau câu dặn đầu vì tách hai vai; lược phần chú thích trong ngoặc sau câu 1–2 của tiểu mục thuật lời. Giữ nguyên câu Nhật còn lại, bỏ khoảng trắng chen.
- Bổ sung một câu nhận định vì bài gốc chỉ có ba câu. Hậu kiểm thay câu ví von Nのように bằng mệnh đề 少し疲れている để ví dụ 26 đúng thẻ 9. Các từ như 私語, 改善, 振り仮名 được giải thích ngắn ở chỗ xuất hiện.
- Câu 7–8 trong nhóm lời dặn nguồn đứng với hành động khác, phân loại là mục tiêu. Khi dùng ように để thuật yêu cầu, phần sau dùng động từ nói hoặc nhờ.

## 5. Kết quả kiểm tra

- Tự thẩm định: đã rà 26 ví dụ, năm câu mẫu, câu bẫy và câu kết; sau hậu kiểm đã đối chiếu lại câu Nhật, bản dịch, tô màu và bảng phủ của ví dụ 26 với thẻ 9.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
