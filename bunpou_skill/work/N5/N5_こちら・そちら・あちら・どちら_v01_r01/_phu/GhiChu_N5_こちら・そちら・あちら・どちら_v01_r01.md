# Ghi chú biên tập – N5_こちら・そちら・あちら・どちら_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: こちら／そちら／あちら／どちら – Chỉ hướng, hỏi nơi hoặc giới thiệu
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Giữ bộ chỉ hướng, đối chiếu どこ và どちら, hỏi tổ chức hoặc nước, hỏi xuất xứ hàng hóa với どこの N, và giới thiệu bằng こちら. Thành năm chương.
- Các ví dụ thêm về これ／それ／あれ và vị trí trực tiếp được dùng để đối chiếu chỗ có ích. Ví dụ どこ được chọn làm dạng cùng mục đích hỏi nơi chốn như どちら.
- Thẻ 1 nhóm phương hướng; thẻ 2–3 cho lời hỏi vị trí; thẻ 4–5 cho tổ chức/quốc gia; thẻ 6–7 cho tên xuất xứ; thẻ 8 giới thiệu.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Chỉ một phía hoặc chỗ một cách lịch sự | 1 | 1 | 3 | 4 |
| 3.2 Hỏi ở đâu và hỏi phía nào | 3 | 3 | 1 | 4 |
| 3.3 Hỏi trường, công ty hoặc nước của một người | 3 | 3 | 1 | 4 |
| 3.4 Hỏi và nói xuất xứ của đồ vật | 3 | 3 | 1 | 4 |
| 3.5 Giới thiệu người hoặc tổ chức bằng こちら | 3 | 3 | 1 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Mục どこ と どちら, câu 4 |
| 2 | 3.1 | 1 | MỚI – chỉ phía gần người nói |
| 3 | 3.1 | 1 | MỚI – chỉ phía gần người nghe |
| 4 | 3.1 | 1 | MỚI – chỉ nơi gần bằng です |
| 5 | 3.2 | 2 | Mục どこ と どちら, câu 1 |
| 6 | 3.2 | 3 | Mục どこ と どちら, câu 3 |
| 7 | 3.2 | 2 | Ví dụ thêm 16, hỏi nơi ngoài đường |
| 8 | 3.2 | 3 | MỚI – bù lời hỏi lịch sự về hướng trong nhà |
| 9 | 3.3 | 4 | Mục どこ と どちら, câu 5 |
| 10 | 3.3 | 4 | Mục どこ と どちら, câu 6 |
| 11 | 3.3 | 5 | Mục 5, hỏi nước xuất thân |
| 12 | 3.3 | 4 | MỚI – bù hỏi tên trường với どちら |
| 13 | 3.4 | 6 | Mục 4, câu 1 |
| 14 | 3.4 | 7 | Mục 4, câu 2 |
| 15 | 3.4 | 7 | Ví dụ thêm 6, xác nhận nước của xe |
| 16 | 3.4 | 7 | MỚI – bù câu xác định hãng thay cho tên nước |
| 17 | 3.5 | 8 | Mục 6, câu 1 |
| 18 | 3.5 | 8 | Mục 6, câu 2 |
| 19 | 3.5 | 8 | Mục 6, câu 3 |
| 20 | 3.5 | 8 | MỚI – bù ví dụ giới thiệu bằng vai trò thay tên cụ thể |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | 「エレベーターは　どちらですか」。 | エレベーターはどちらですか。 | Bỏ ngoặc đánh dấu lượt nói và sửa dấu câu ở dòng đọc. |
| 2 | Máy tính của nước vào vậy? | Máy tính của nước nào vậy? | Sửa lỗi chính tả ở bản dịch. |
| 3 | Khi N1 là nước, sản phẩm được sản xuất tại nước đó | Trong ngữ cảnh hỏi xuất xứ, N1 có thể nêu nước hoặc hãng gắn với sản phẩm | Cụm の tự nó nói quan hệ. Không suy ra địa điểm sản xuất nếu chỉ đang nói hãng. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | あちらです。 | Mục どこ と どちら, câu 4 |
| MỚI | こちらへどうぞ。 | MỚI – chỉ phía gần người nói |
| MỚI | そちらに置いてください。 | MỚI – chỉ phía gần người nghe |
| MỚI | こちらです。 | MỚI – chỉ nơi gần bằng です |
| Chọn | トイレはどこですか。 | Mục どこ と どちら, câu 1 |
| Chọn | エレベーターはどちらですか。 | Mục どこ と どちら, câu 3 |
| Chọn | 郵便局はどこですか。 | Ví dụ thêm 16, hỏi nơi ngoài đường |
| MỚI | 会議室はどちらですか。 | MỚI – bù lời hỏi lịch sự về hướng trong nhà |
| Chọn | 学校はどこですか。 | Mục どこ と どちら, câu 5 |
| Chọn | 会社はどちらですか。 | Mục どこ と どちら, câu 6 |
| Chọn | お国はどちらですか。 | Mục 5, hỏi nước xuất thân |
| MỚI | 学校はどちらですか。 | MỚI – bù hỏi tên trường với どちら |
| Chọn | これはどこのコンピューターですか。 | Mục 4, câu 1 |
| Chọn | 日本のコンピューターです。 | Mục 4, câu 2 |
| Chọn | あれは日本の車ですか。 | Ví dụ thêm 6, xác nhận nước của xe |
| MỚI | これはトヨタの車です。 | MỚI – bù câu xác định hãng thay cho tên nước |
| Chọn | こちらは鈴木さんです。 | Mục 6, câu 1 |
| Chọn | こちらはホーチミン市の人民委員会委員長です。 | Mục 6, câu 2 |
| Chọn | こちらはベトナムの声放送局です。 | Mục 6, câu 3 |
| MỚI | こちらは新しい先生です。 | MỚI – bù ví dụ giới thiệu bằng vai trò thay tên cụ thể |
| Lược | トイレはあそこです。／電話は２階です。／あそこです。 | Giữ để đối chiếu bộ chỉ nơi ở phần giải thích; câu mục tiêu chương 3.1 chọn bộ ちら. Câu hỏi どこ đã có ví dụ riêng. |
| Lược | これは誰のかばんですか。／それは田中さんのかばんです。／はい。あれは日本の車です。／これ、誕生日のプレゼントです。／ありがとう。／これは誰の傘ですか。／それは私の傘です。／あれは何ですか。／あれは電話の会社です。／このかばんはいくらですか。／48000円です。／Bさんのかばんはどれですか。／あれです。あの白いかばんです。 | Các cặp về sở hữu, quà, giá và lựa đồ với bộ これ hoặc どれ nằm ngoài chức năng chính. Giữ câu hỏi về xe để minh họa xuất xứ. Câu đáp trùng nội dung. |

## 4. Quyết định đã tự đưa ra

- Chọn tên Shibata sau khi đối chiếu phần mở của các video trong kho.

- Giữ Shibata hỏi thang máy trong dịp phỏng vấn, không ép nơi được gợi ý là quán mì.
- Giữ cả どこ trong lời hỏi và どちら để người học nghe khác sắc thái. どこ có thể lịch sự khi đi cùng ですか, nên không nói どこ mặc định bất lịch sự.
- Phần giải thích không dùng hình minh họa. Giữ nội dung văn bản của năm mục có chức năng dạy trong bài.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát 20 ví dụ theo năm chương, thứ tự trong từng nhóm, câu chỉ hướng và câu kết. Soát cặp tên tổ chức và vị trí, cùng câu Nhật về xuất xứ.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
