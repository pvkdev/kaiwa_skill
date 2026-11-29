# Ghi chú biên tập – N5_位置の表し方_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 位置の表し方 – Nói vị trí dựa vào một hoặc hai mốc
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Nguồn có một mốc với 上・下・中・外・前・後ろ・隣・近く và hai mốc với 間. Giữ hai chương. Phân に tồn tại với で hành động qua câu gốc 3 ở bẫy.
- Thẻ 1–2 cho vị trí đứng đầu hay theo sau chủ đề. Thẻ 3–4 cho hai mốc khi giới thiệu vật và nêu vị trí của vật đã biết. Giữ đủ bảy dòng gốc, gồm câu đối chiếu ở bẫy.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Dùng một mốc và một từ chỉ vị trí | 5 | 5 | 1 | 6 |
| 3.2 Dùng hai mốc để nói ở giữa | 1 | 1 | 3 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Gốc 1, có đồ trên một mốc |
| 2 | 3.1 | 2 | Gốc 4, vị trí con vật đã biết |
| 3 | 3.1 | 2 | Gốc 5, 机の中 là phía trong |
| 4 | 3.1 | 2 | Gốc 6, 隣 nói ngay cạnh |
| 5 | 3.1 | 2 | Gốc 7, bên ngoài một mốc |
| 6 | 3.1 | 1 | MỚI – bù ví dụ hoàn chỉnh với 前 |
| 7 | 3.2 | 4 | Gốc 2, dùng hai cửa hàng làm mốc |
| 8 | 3.2 | 3 | MỚI – bù giới thiệu vật trong khoảng giữa |
| 9 | 3.2 | 3 | MỚI – bù dùng います với người giữa hai mốc |
| 10 | 3.2 | 4 | MỚI – bù lấy đồ đang tìm làm chủ đề |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 机の上に写真があります。 | Gốc 1, có đồ trên một mốc |
| Chọn | 猫は椅子の下にいます。 | Gốc 4, vị trí con vật đã biết |
| Chọn | かばんは机の中にあります。 | Gốc 5, 机の中 là phía trong |
| Chọn | 病院は駅の隣にあります。 | Gốc 6, 隣 nói ngay cạnh |
| Chọn | 子どもは家の外にいます。 | Gốc 7, bên ngoài một mốc |
| MỚI | 家の前に車があります。 | MỚI – bù ví dụ hoàn chỉnh với 前 |
| Chọn | 本屋は花屋とスーパーの間にあります。 | Gốc 2, dùng hai cửa hàng làm mốc |
| MỚI | 机と椅子の間にかばんがあります。 | MỚI – bù giới thiệu vật trong khoảng giữa |
| MỚI | 母と父の間に子どもがいます。 | MỚI – bù dùng います với người giữa hai mốc |
| MỚI | 傘はドアと窓の間にあります。 | MỚI – bù lấy đồ đang tìm làm chủ đề |
| Lược | 駅の近くで友達に会いました。 | Giữ nguyên làm câu bẫy để phân biệt nơi hành động dùng で và tồn tại dùng に. |

## 4. Quyết định đã tự đưa ra

- Chọn Mao thay Sakura đã có ở bài は. Cảnh phố có hai cửa hàng làm mốc dẫn vào 間.
- Dùng một câu mẫu 後ろ và câu mới 前 vì nguồn liệt kê hai từ nhưng chưa có câu. 隣 và 近く đối chiếu bằng tình huống sát cạnh và gần.
- Giữ dấu hiệu の và に trên từng dạng. Bẫy dùng chính câu gần ga của nguồn.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát 10 ví dụ, hai câu mẫu, bẫy và câu kết. Kiểm hướng vị trí, hai mốc của 間 và đúng trợ từ vị trí.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
