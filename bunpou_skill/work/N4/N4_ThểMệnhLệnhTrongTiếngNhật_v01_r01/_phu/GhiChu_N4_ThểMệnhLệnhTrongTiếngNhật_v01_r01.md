# Ghi chú biên tập – N4_ThểMệnhLệnhTrongTiếngNhật_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: Thể Mệnh Lệnh Trong Tiếng Nhật – Ra lệnh trực tiếp hoặc nhắc bằng なさい
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol high

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: lệnh trực tiếp hoặc người trên nhắc bằng なさい.
- Các cấu trúc: nhóm I đổi âm cuối sang hàng え, nhóm II bỏ る ＋ ろ, nhóm III する → しろ／せよ, 来る → 来い. Nâng cao có V bỏ ます ＋ なさい.
- Tách thẻ 3–5 theo ba đầu ra bất quy tắc. Dạng せよ và 来い thiếu câu trọn nên mỗi dạng có một ví dụ bù.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Mệnh lệnh trực tiếp | 8 | 4 | 2 | 6 |
| 3.2 なさい | 3 | 3 | 1 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 3 | Bài gốc Câu 2 |
| 2 | 3.1 | 2 | Bài gốc Câu 3 |
| 3 | 3.1 | 1 | Bài gốc Câu 5 |
| 4 | 3.1 | 1 | Bài gốc Câu 7 |
| 5 | 3.1 | 4 | MỚI – Phủ dạng せよ trong văn phong quy định |
| 6 | 3.1 | 5 | MỚI – Phủ dạng mệnh lệnh bất quy tắc 来い |
| 7 | 3.2 | 6 | Bài gốc Nâng cao câu 1 |
| 8 | 3.2 | 6 | Bài gốc Nâng cao câu 2 |
| 9 | 3.2 | 6 | Bài gốc Nâng cao câu 5 |
| 10 | 3.2 | 6 | MỚI – Bổ sung lời người lớn nhắc dậy |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi cần sửa.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | もっと勉強しろ。 | Dạng bất quy tắc しろ |
| Chọn | 逃げろ。 | Nhóm II, lời hô khẩn |
| Chọn | 頑張れ。 | Nhóm I trong cổ vũ |
| Chọn | 止まれ。 | Nhóm I trong chữ trên biển |
| MỚI | すぐに連絡せよ。 | Phủ dạng せよ trong văn phong quy định |
| MỚI | こっちへ来い。 | Phủ dạng mệnh lệnh bất quy tắc 来い |
| Chọn | 野菜を食べなさい。 | Phụ huynh nhắc con trong bữa ăn |
| Chọn | よく聞きなさい。 | Giáo viên nhắc chú ý nghe |
| Chọn | 書きなさい。 | Người hướng dẫn nhắc viết |
| MỚI | 早く起きなさい。 | Bổ sung lời người lớn nhắc dậy |
| Lược | 早く寝ろ。／スイッチ を きれ。／走れ。 | Dạng nhóm I, II đã đủ; câu kết tự viết phát triển tình huống cổ vũ. |
| Lược | 書け。 | Dạng nhóm I đã có cổ vũ và biển báo. Giữ đối chiếu đuôi này ở Bẫy. |
| Lược | 書いてください。／書いて。 | Không phải dạng đích trong hai chương. 書いてください minh họa yêu cầu lịch sự trong Bẫy. |

## 4. Quyết định đã tự đưa ra

- Đổi Đức vì đã dùng ở bài て／で. Dò tên Quảng và giữ cảnh cổ vũ cho lời kết mạnh mà không biến thành lời nhờ.
- Giữ khoảng khác nhau về vai giữa mệnh lệnh trực tiếp, なさい và てください. Câu せよ đặt ở bối cảnh dòng hướng dẫn.
- Các mục từ đơn trong bảng chia không tính là ví dụ trọn câu.

## 5. Kết quả kiểm tra

- Tự thẩm định: đã rà 10 ví dụ, hai câu mẫu, câu bẫy và câu kết; đối chiếu nhóm động từ và quan hệ người nói–người nghe.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
