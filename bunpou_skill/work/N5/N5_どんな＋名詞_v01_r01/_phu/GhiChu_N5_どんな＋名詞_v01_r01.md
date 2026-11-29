# Ghi chú biên tập – N5_どんな＋名詞_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: どんな＋名詞 – Hỏi đặc điểm hoặc loại cụ thể
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Nguồn có hai dạng N1はどんなN2ですか và どんなNが好きですか／嫌いですか. Giữ hai chương theo đích hỏi đặc điểm và hỏi loại trong nhóm.
- Ba câu hỏi đặc điểm gốc có ba lời đáp; hai câu hỏi sở thích có hai lời đáp. Mỗi lời đáp giữ trong Cách ghép của ví dụ tương ứng. Thêm một ví dụ đặc điểm và hai ví dụ hỏi loại.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Hỏi đặc điểm của một người, vật hoặc nơi đã biết | 3 | 3 | 1 | 4 |
| 3.2 Hỏi người kia thích hoặc không thích loại nào | 2 | 2 | 2 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Gốc 1, hỏi đặc điểm thành phố |
| 2 | 3.1 | 1 | Gốc 3, hỏi tính cách giáo viên |
| 3 | 3.1 | 1 | Gốc 5, loại vị trí |
| 4 | 3.1 | 1 | MỚI – bù hỏi đặc điểm một người không nêu nghề |
| 5 | 3.2 | 2 | Gốc 7, hỏi loại môn |
| 6 | 3.2 | 2 | Gốc 9, hỏi loại món không thích |
| 7 | 3.2 | 2 | MỚI – bù hỏi sở thích ở nhóm sách |
| 8 | 3.2 | 2 | MỚI – bù hỏi loại nhạc |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 奈良はどんな町ですか。 | Gốc 1, hỏi đặc điểm thành phố |
| Chọn | ワット先生はどんな先生ですか。 | Gốc 3, hỏi tính cách giáo viên |
| Chọn | 京都はどんな所ですか。 | Gốc 5, loại vị trí |
| MỚI | 田中さんはどんな人ですか。 | MỚI – bù hỏi đặc điểm một người không nêu nghề |
| Chọn | どんなスポーツが好きですか。 | Gốc 7, hỏi loại môn |
| Chọn | どんな料理が嫌いですか。 | Gốc 9, hỏi loại món không thích |
| MỚI | どんな本が好きですか。 | MỚI – bù hỏi sở thích ở nhóm sách |
| MỚI | どんな音楽が好きですか。 | MỚI – bù hỏi loại nhạc |
| Lược | …古い町です。／…おもしろい先生です。／…きれいな所です。／…サッカーが好きです。／…魚の料理が嫌いです。 | Lượt đáp không chứa mẫu hỏi. Dùng nguyên nội dung Nhật trong lời giải thích câu hỏi tương ứng. |

## 4. Quyết định đã tự đưa ra

- Chọn Emi thay tên gợi ý đã dùng ở bài trước. Cảnh câu lạc bộ chưa chọn môn nên có lý do hỏi loại.
- Giữ どんな đứng trước danh từ trong tất cả câu. Giải thích người nghe phải nêu thông tin, không chỉ xác nhận.
- Dùng どの trong bẫy khi đã có danh sách cụ thể trước mắt. Ghi phân biệt để không lẫn với どんな của bài.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát tám ví dụ, hai câu mẫu và câu kết. Kiểm quan hệ từ hỏi với danh từ, cấu trúc có が và nội dung của năm lời đáp gốc.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
