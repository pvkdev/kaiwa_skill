# Ghi chú biên tập – N5_何の読み分け（なん・なに）_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 何の読み分け（なん／なに） – Đọc 何 theo phần đứng sau
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Nguồn có 何ですか／何の N, 何歳／何時／何分／何日, 何を V và chú thích 何で. Chia thành bốn chương có mục đích khác nhau; giữ đủ sáu ví dụ gốc.
- Gán thẻ 1–2 cho hỏi là gì và thuộc loại gì. Thẻ 3 cho đơn vị đếm. Thẻ 4 cho đối tượng động từ. Thẻ 5–6 cho công cụ/phương tiện và nguyên nhân với 何で.
- Các cách đọc là nội dung kỹ năng nghe của bài, chỉ diễn tả trong lời giảng. Dòng Nhật trên màn hình giữ nguyên chữ 何, không chèn cách đọc hoặc romaji.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Đọc なん trong 何ですか và 何の danh từ | 2 | 2 | 2 | 4 |
| 3.2 Đọc なん trước những đơn vị đếm trong bài | 2 | 2 | 2 | 4 |
| 3.3 Đọc なに trước を để hỏi đối tượng | 2 | 2 | 2 | 4 |
| 3.4 Phân biệt hỏi phương tiện và hỏi lý do bằng 何で | 0 | 0 | 4 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 2 | Gốc 1, hỏi loại hoặc chủ đề sách |
| 2 | 3.1 | 1 | Gốc 3, hỏi tên hoặc loại vật |
| 3 | 3.1 | 2 | MỚI – dùng 何の với một danh từ khác |
| 4 | 3.1 | 1 | MỚI – dùng 何ですか hỏi thông tin về nghề |
| 5 | 3.2 | 3 | Gốc 4, giờ hiện tại |
| 6 | 3.2 | 3 | Gốc 5, hỏi tuổi |
| 7 | 3.2 | 3 | MỚI – bù câu hoàn chỉnh cho 何分 |
| 8 | 3.2 | 3 | MỚI – bù câu hoàn chỉnh cho 何日 |
| 9 | 3.3 | 4 | Gốc 2, hỏi thứ đọc |
| 10 | 3.3 | 4 | Gốc 6, hỏi thứ mua |
| 11 | 3.3 | 4 | MỚI – hỏi món uống |
| 12 | 3.3 | 4 | MỚI – minh họa 何を＋V quá khứ |
| 13 | 3.4 | 5 | MỚI – nguồn nêu nghĩa phương tiện nhưng thiếu câu |
| 14 | 3.4 | 5 | MỚI – hỏi công cụ dùng để viết |
| 15 | 3.4 | 6 | MỚI – hỏi lý do vắng mặt |
| 16 | 3.4 | 6 | MỚI – hỏi lý do của việc đang xảy ra |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | これは何の本ですか。 | Gốc 1, hỏi loại hoặc chủ đề sách |
| Chọn | これは何ですか。 | Gốc 3, hỏi tên hoặc loại vật |
| MỚI | これは何のにおいですか。 | MỚI – dùng 何の với một danh từ khác |
| MỚI | 田中さんの仕事は何ですか。 | MỚI – dùng 何ですか hỏi thông tin về nghề |
| Chọn | 今、何時ですか。 | Gốc 4, giờ hiện tại |
| Chọn | 何歳ですか。 | Gốc 5, hỏi tuổi |
| MỚI | 何分かかりますか。 | MỚI – bù câu hoàn chỉnh cho 何分 |
| MỚI | 今日は何日ですか。 | MỚI – bù câu hoàn chỉnh cho 何日 |
| Chọn | 何を読みますか。 | Gốc 2, hỏi thứ đọc |
| Chọn | 何を買いますか。 | Gốc 6, hỏi thứ mua |
| MỚI | 何を飲みますか。 | MỚI – hỏi món uống |
| MỚI | 何をしましたか。 | MỚI – minh họa 何を＋V quá khứ |
| MỚI | 学校へは何で行きますか。 | MỚI – nguồn nêu nghĩa phương tiện nhưng thiếu câu |
| MỚI | それは何で書きましたか。 | MỚI – hỏi công cụ dùng để viết |
| MỚI | 何で来なかったんですか。 | MỚI – hỏi lý do vắng mặt |
| MỚI | 何で泣いているんですか。 | MỚI – hỏi lý do của việc đang xảy ra |

## 4. Quyết định đã tự đưa ra

- Giữ đủ sáu câu gốc. Bỏ khoảng trắng trong dòng Nhật như quy tắc hiển thị. Sắp câu theo chức năng, giữ thứ tự bên trong nhóm.
- Mở bằng quyển sách để Fumi cần dùng なんの, đối chiếu với なにを. Không thêm cách ghi âm riêng vào dòng Nhật.
- Dùng hai bối cảnh cho 何で để người học dựa vào câu đáp dự kiến. Không khẳng định chỉ một cách đọc luôn độc quyền một nghĩa.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát 16 ví dụ, bốn câu mẫu, một bẫy và câu kết. Kiểm âm của bốn đơn vị đếm, 何の, 何を và nét khác nhau khi dùng 何で.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
