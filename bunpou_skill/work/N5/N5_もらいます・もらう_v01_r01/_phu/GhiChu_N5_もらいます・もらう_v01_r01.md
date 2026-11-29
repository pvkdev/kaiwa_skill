# Ghi chú biên tập – N5_もらいます・もらう_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 〜もらいます／もらう – Nói mình hay ai đó nhận một vật
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Giữ N nhận は N cho に／から N vật を もらいます／もらいました, dạng thường もらう／もらった và が khi nhấn người nhận. Chương 3.2 dùng いただく với cùng quan hệ.
- Gán thẻ 1 cho に, 2 cho から, 3 cho が, 4 cho いただく. Ở thẻ 4 có cả câu nhận trong quá khứ và lời nhận ngay lúc được mời.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Kể theo người nhận và chỉ món tới từ ai | 8 | 6 | 0 | 6 |
| 3.2 Nói nhận một cách nhún mình bằng いただく | 2 | 2 | 2 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Gốc 1, nhận trong sự việc sắp tới |
| 2 | 3.1 | 1 | Gốc 3, người nhận là em gái |
| 3 | 3.1 | 2 | Gốc 5, から nêu người giao việc |
| 4 | 3.1 | 2 | Gốc 6, vật chuyển thành chủ đề |
| 5 | 3.1 | 3 | Nâng cao 1.1, hỏi đúng người nhận |
| 6 | 3.1 | 3 | Nâng cao 1.2, đáp nhấn 私 |
| 7 | 3.2 | 4 | Nâng cao 2.3, いただく với に |
| 8 | 3.2 | 4 | Nâng cao 2.4, いただく với から |
| 9 | 3.2 | 4 | MỚI – bù nguồn gửi là một tổ chức |
| 10 | 3.2 | 4 | MỚI – bù lời nhận đúng lúc được mời |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 私は西村さんにプレゼントをもらいます。 | Gốc 1, nhận trong sự việc sắp tới |
| Chọn | 妹は南さんに花をもらいました。 | Gốc 3, người nhận là em gái |
| Chọn | 弟は田村さんから仕事をもらいました。 | Gốc 5, から nêu người giao việc |
| Chọn | この財布は彼女からもらいました。 | Gốc 6, vật chuyển thành chủ đề |
| Chọn | 誰が本をもらいますか？ | Nâng cao 1.1, hỏi đúng người nhận |
| Chọn | 私がもらいます。 | Nâng cao 1.2, đáp nhấn 私 |
| Chọn | 私は先生に本をいただきました。 | Nâng cao 2.3, いただく với に |
| Chọn | 社長からケーキをいただきました。 | Nâng cao 2.4, いただく với から |
| MỚI | 学校から手紙をいただきました。 | MỚI – bù nguồn gửi là một tổ chức |
| MỚI | では、一ついただきます。 | MỚI – bù lời nhận đúng lúc được mời |
| Lược | チー君は鈴木さんに本をもらいます。／山田さんはアンさんにケーキをもらいました。 | Đã phủ hai thời và người cho đi với に ở câu quà và hoa. Giữ lượt hỏi và đáp nhấn người nhận. |

## 4. Quyết định đã tự đưa ra

- Chọn tên Triều sau khi đối chiếu phần mở của các video trong kho.

- Dùng Triều thay Đức đã có trong lô. Chọn món quà sinh nhật để có lý do kể theo hướng nhận.
- Giữ もらう và もらった trong lời giảng và câu mẫu. Người đọc thấy rõ các cặp dạng thường và lịch sự như nguồn.
- Giữ cả に và から trong câu về người cho. Khi giải thích いただく không diễn giải thành đổi chiều hành động.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát 10 ví dụ, hai câu mẫu, một bẫy và câu kết. Kiểm vai người trao, người nhận, cách dùng が và いただく.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
