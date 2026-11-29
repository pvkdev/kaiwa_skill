# Ghi chú biên tập – N5_形容詞＋名詞_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 形容詞＋名詞 – Đặt tính từ ngay trước danh từ
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Giữ hai dạng Aい＋N và gốc Aな＋な＋N. Chương 3.1 có 2 câu gốc 1 và 4. Chương 3.2 có câu gốc 2 và 3. Mỗi chương thêm hai ví dụ để đủ bốn, cho thấy cả cụm đi được với です hoặc trợ từ.
- Giữ きれい ở nhóm な. Tách vị trí trước N với vị ngữ trong bẫy.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Giữ い khi tính từ đứng trước danh từ | 2 | 2 | 2 | 4 |
| 3.2 Thêm な khi tính từ nhóm な đứng trước danh từ | 2 | 2 | 2 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Gốc 1, tính từ giữ い trước 山 |
| 2 | 3.1 | 1 | Gốc 4, cả cụm làm vật mua |
| 3 | 3.1 | 1 | MỚI – tính chất mới trước vật được dùng |
| 4 | 3.1 | 1 | MỚI – bổ nghĩa vật có mặt ở một nơi |
| 5 | 3.2 | 2 | Gốc 2, 静か trước 町 |
| 6 | 3.2 | 2 | Gốc 3, きれい cần な |
| 7 | 3.2 | 2 | MỚI – cả cụm làm nơi với で |
| 8 | 3.2 | 2 | MỚI – cả cụm làm đối tượng với を |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | Aな（bỏ な）＋な＋N | Gốc Aな ＋ な ＋ N | Nêu đúng な là phần nối chứ không yêu cầu bỏ rồi thêm cùng chữ ở mọi cách ghi từ. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 富士山は高い山です。 | Gốc 1, tính từ giữ い trước 山 |
| Chọn | きのう青い傘を買いました。 | Gốc 4, cả cụm làm vật mua |
| MỚI | 新しいペンを使います。 | MỚI – tính chất mới trước vật được dùng |
| MỚI | あそこに高い建物があります。 | MỚI – bổ nghĩa vật có mặt ở một nơi |
| Chọn | 奈良は静かな町です。 | Gốc 2, 静か trước 町 |
| Chọn | 桜はきれいな花です。 | Gốc 3, きれい cần な |
| MỚI | 静かな場所で勉強します。 | MỚI – cả cụm làm nơi với で |
| MỚI | 便利な店を紹介します。 | MỚI – cả cụm làm đối tượng với を |

## 4. Quyết định đã tự đưa ra

- Chọn Kenta thay Đức đã xuất hiện ở bài khác. Cảnh chiếc ô xanh cho thấy vì sao cần giữ cả màu lẫn danh từ.
- Giữ đủ bốn ví dụ nguồn và cách đọc câu không có khoảng trống tùy tiện. Thêm ngữ liệu với が, で và を để làm rõ chức năng của cả cụm.
- Đặt tên nhóm Aな theo mối nối, giải thích きれい không đoán được chỉ nhờ mặt chữ.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát tám ví dụ, hai câu mẫu, bẫy và câu kết. Kiểm sự hiện diện của い hoặc な và vị trí trợ từ sau cả cụm.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
