# Ghi chú biên tập – N4_ほうがいいです_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 〜ほうがいいです – Nên làm hoặc không nên làm
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol high

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: khuyên làm hoặc khuyên tránh.
- Các dòng cấu trúc nguyên gốc: V thể từ điển, Vた và Vない ＋ ほうがいいです. Một cách dùng đưa lời khuyên; tách ba thẻ theo dạng động từ.
- Nhấn sắc thái Vた thường dùng để khuyên rõ trong một tình huống. Câu có より cho thấy V thể từ điển trong so sánh.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Lời khuyên | 21 | 6 | 0 | 6 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 3 | Bài gốc Câu 4 |
| 2 | 3.1 | 2 | Bài gốc Câu 5 |
| 3 | 3.1 | 3 | Bài gốc Câu 6 |
| 4 | 3.1 | 1 | Bài gốc Câu 8 |
| 5 | 3.1 | 2 | Bài gốc Câu 12 |
| 6 | 3.1 | 3 | Bài gốc Câu 18 |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | そんなにあまたが痛いんだったら | Nếu dùng câu đã lược: そんなにあたまが痛いんだったら | あたま là đầu; câu gốc đảo âm. |
| 2 | máy tính xách tay | máy tính | パソコン không nhất thiết chỉ máy xách tay. |
| 3 | khuyên mạnh mẽ thì dùng thể た | Vた thường dùng cho lời khuyên cụ thể | Độ mạnh còn tùy tình huống và cách nói, tránh coi đây là phân biệt tuyệt đối. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | そとにでかけないほうがいいです。大雨なんですよ。 | Khuyên tránh ra ngoài trong mưa lớn |
| Chọn | もうじかんがないんです。タクシーでいったほうがいいです。 | Khuyên một lựa chọn cụ thể ngay lúc nói |
| Chọn | このパソコンをかわないほうがいいです。たかすぎるんです。 | Khuyên không mua và nói lý do |
| Chọn | 僕が話すより、君が直接話す方がいいと思う。 | Dạng từ điển trong so sánh hai phương án |
| Chọn | 危ないから、気をつけたほうがいい。 | Khuyên cẩn thận với tình huống cụ thể |
| Chọn | しゃべりながら、ご飯を食べない方がいいですよ。 | Khuyên tránh hai việc đồng thời |
| Lược | Câu 1–3 | Các dạng Vた và Vない đã phủ, ưu tiên tình huống khuyên về lựa chọn trước mắt. |
| Lược | Câu 7 | Dạng từ điển được minh họa rõ trong so sánh bằng より ở câu 8. |
| Lược | Câu 9–11, 13–17, 19–21 | Các dạng trên đã có câu đại diện và ví dụ được chọn gồm lời khuyên dùng nhiều trong đời thường. |

## 4. Quyết định đã tự đưa ra

- Đổi tên Trang vì đã dùng ở bài Nができます. Chọn Duyệt và cảnh cất giấy trước khi ra mưa.
- Giữ chữ 方 hoặc ほう theo từng câu gốc. Bẫy dùng lời gợi ý たらいいです để liên hệ bài đã học.

## 5. Kết quả kiểm tra

- Tự thẩm định: đã rà sáu ví dụ, câu mẫu, câu bẫy và câu kết; đối chiếu hành động được khuyên/tránh, thể た và phạm vi của dấu phủ định.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
