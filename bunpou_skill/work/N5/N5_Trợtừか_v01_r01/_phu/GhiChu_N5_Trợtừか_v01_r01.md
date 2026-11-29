# Ghi chú biên tập – N5_Trợtừか_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: Trợ từ か – Hỏi, chọn hoặc chỉ điều chưa rõ
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Bài gốc có は〜ですか, は何ですか, từ hỏi＋か, N1＋か＋N2, nghi vấn kiểu trách nhẹ, suy đoán chưa chắc và lời tự nhủ.
- Chương 3.1 gồm hỏi mới, xác nhận và sắc thái trách trong câu hỏi. Các thẻ 1–2 phân có từ hỏi và không có từ hỏi. Chương 3.2 nối lựa chọn, 3.3 chỉ điều bất định, 3.4 đánh dấu nguyên do nghi vấn, 3.5 dùng trong lời tự nhủ.
- Cụm そうですか được bài gốc giải thích riêng ở lượt đáp. Giữ thành chương cụm cố định sau các cách dùng. Không lấy lời đáp không chứa か làm ví dụ độc lập.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Hỏi hoặc xác nhận với người nghe | 13 | 5 | 0 | 5 |
| 3.2 Đưa ra một trong hai lựa chọn | 3 | 3 | 1 | 4 |
| 3.3 Nói tới thứ hoặc nơi chưa xác định | 3 | 3 | 1 | 4 |
| 3.4 Nêu lý do mình còn đoán | 2 | 2 | 2 | 4 |
| 3.5 Tự nhủ khi nhận ra điều gì | 1 | 1 | 3 | 4 |
| 3.6 そうですか | 1 | 1 | 0 | 1 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Ví dụ chính 1, xác nhận nơi ở |
| 2 | 3.1 | 1 | Ví dụ chính 9, xin phép |
| 3 | 3.1 | 2 | Ví dụ chính 11, hỏi thông tin bằng 何 |
| 4 | 3.1 | 1 | Mục Tiếp nhận 2, hỏi lại điều vừa nghe |
| 5 | 3.1 | 1 | Nâng cao 2, sắc thái nhắc nhở qua だめ |
| 6 | 3.2 | 3 | Nâng cao 1, ví dụ 1 |
| 7 | 3.2 | 3 | Nâng cao 1, ví dụ 2 |
| 8 | 3.2 | 3 | Nâng cao 1, ví dụ 3 |
| 9 | 3.2 | 3 | MỚI – bù ví dụ về phương tiện đi lại |
| 10 | 3.3 | 4 | Mục Từ để hỏi 1 |
| 11 | 3.3 | 5 | Mục Từ để hỏi 2 |
| 12 | 3.3 | 6 | Mục Từ để hỏi 3 |
| 13 | 3.3 | 4 | MỚI – bù ví dụ với hành động uống khi chưa chọn đồ |
| 14 | 3.4 | 7 | Nâng cao 3, ví dụ 1 |
| 15 | 3.4 | 8 | Nâng cao 3, ví dụ 2 |
| 16 | 3.4 | 7 | MỚI – bù nguyên nhân diễn đạt bằng から |
| 17 | 3.4 | 8 | MỚI – bù ví dụ chưa rõ nguyên nhân với từ quen |
| 18 | 3.5 | 9 | Nâng cao 4, độc thoại sau khi thấy cửa hàng đóng |
| 19 | 3.5 | 9 | MỚI – bù ví dụ nhận ra ngày trong tuần |
| 20 | 3.5 | 9 | MỚI – bù ví dụ phản ứng với hành động đã xảy ra |
| 21 | 3.5 | 9 | MỚI – bù ví dụ nhận ra đồ vật |
| 22 | 3.6 | – | Mục Tiếp nhận 6, câu hồi đáp |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | Nơi ở của anh là ở HCM phải không? | Anh sống ở thành phố Hồ Chí Minh phải không? | Sửa thừa chữ ‘ở’, giữ chức năng hỏi của お住まい. |
| 2 | Mất công đến đây là cửa hàng bách hoá lại nghỉ à? | Mất công đến đây mà cửa hàng bách hóa lại nghỉ à? | Đúng quan hệ nhượng bộ của のに. |
| 3 | Chị người nước Việt Nam phải không? | Chị là người Việt Nam phải không? | Sửa diễn đạt của lời hỏi quốc tịch. |
| 4 | 宿題を わすれてきてはだめじゃないですか。 | 宿題をわすれてきてはだめじゃないですか。 | Chỉ bỏ khoảng trắng thừa. Câu là cách nhắc nhở, không dạy か tự nó mang nghĩa khó chịu. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | お住まいはホーチミンですか。 | Ví dụ chính 1, xác nhận nơi ở |
| Chọn | ここでタバコを吸ってもいいですか。 | Ví dụ chính 9, xin phép |
| Chọn | 専門は何ですか？ | Ví dụ chính 11, hỏi thông tin bằng 何 |
| Chọn | あしたは休みですか。 | Mục Tiếp nhận 2, hỏi lại điều vừa nghe |
| Chọn | 宿題をわすれてきてはだめじゃないですか。 | Nâng cao 2, sắc thái nhắc nhở qua だめ |
| Chọn | ご飯かフォーを食べます。 | Nâng cao 1, ví dụ 1 |
| Chọn | コーヒーかお茶を飲みます。 | Nâng cao 1, ví dụ 2 |
| Chọn | ファックスかメールで送ります。 | Nâng cao 1, ví dụ 3 |
| MỚI | バスか電車で行きます。 | MỚI – bù ví dụ về phương tiện đi lại |
| Chọn | 何か食べたいです。 | Mục Từ để hỏi 1 |
| Chọn | どこかでお茶を飲みませんか。 | Mục Từ để hỏi 2 |
| Chọn | どこかに財布がありますか。 | Mục Từ để hỏi 3 |
| MỚI | 何か飲みたいです。 | MỚI – bù ví dụ với hành động uống khi chưa chọn đồ |
| Chọn | 年のためか、よく病気にかかります。 | Nâng cao 3, ví dụ 1 |
| Chọn | なぜか、涙があふれてきて、仕方がありませんでした。 | Nâng cao 3, ví dụ 2 |
| MỚI | 走ったからか、暑いです。 | MỚI – bù nguyên nhân diễn đạt bằng から |
| MỚI | なぜか、今朝は早く起きました。 | MỚI – bù ví dụ chưa rõ nguyên nhân với từ quen |
| Chọn | せっかく出かけてきたのに、デパートは休みか。 | Nâng cao 4, độc thoại sau khi thấy cửa hàng đóng |
| MỚI | 今日は土曜日か。 | MỚI – bù ví dụ nhận ra ngày trong tuần |
| MỚI | もう来たか。 | MỚI – bù ví dụ phản ứng với hành động đã xảy ra |
| MỚI | お茶か。 | MỚI – bù ví dụ nhận ra đồ vật |
| Chọn | ああ、そうですか。 | Mục Tiếp nhận 6, câu hồi đáp |
| Lược | お国はベトナムですか。／あなたは先生ですか。／学校はハノイ大学ですか。／これは田中さんの本ですか。 | Cùng khuôn N1 は…ですか với hỏi nơi ở. |
| Lược | 紅茶を飲みに行きましょうか。／今日は暑くありませんか。／駅の前ですか。 | Cùng hỏi với か cuối; phần mở rộng chủ yếu là dạng vị ngữ và tỉnh lược chủ đề. |
| Lược | はい、そうです。／いいえ、学生です。／いいえ、ダナン大学です。／すみません。ここは禁煙です。／マーケティングです。／あしたは休みです。／いいえ、違います。 | Lượt hỏi hoặc lượt đáp liên quan đã được chọn, các câu này không có か cần tô. |

## 4. Quyết định đã tự đưa ra

- Chọn tên Shinya sau khi đối chiếu phần mở của các video trong kho.

- Giữ các phần Nâng cao vì nguồn đã tách rõ. Lời giảng đi từ chức năng rồi mới chỉ cấu trúc, tránh coi các chức năng phụ là điều người mới phải dùng ngay.
- Ở どこかで…飲みませんか chỉ tô どこか vì chương đang giải thích nơi chưa chốt. Nêu rõ か cuối thực hiện một chức năng khác.
- Shinya dùng câu xin phép ở tiệm giặt. Giữ ví dụ trách trong chương câu hỏi, vì hành động nhắc nhở do だめ và ngữ điệu. Không đọc phiên âm trong nguồn.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã đối chiếu 22 ví dụ và câu mẫu theo từng chức năng. Đổi lời tự nhủ về trời mưa thành một phản ứng rõ hơn với hành động vừa xảy ra. Soát cách phân biệt どこか và か cuối câu, cũng như ký hiệu đuôi hỏi.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
