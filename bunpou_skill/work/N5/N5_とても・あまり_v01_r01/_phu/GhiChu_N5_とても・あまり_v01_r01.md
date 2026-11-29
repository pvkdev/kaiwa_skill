# Ghi chú biên tập – N5_とても・あまり_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: とても／あまり – Rất và không… lắm
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Nguồn có とても＋A khẳng định và あまり＋A phủ định, kể cả cấu trúc có danh từ. Giữ hai chương 3.1–3.2.
- Thẻ 1–2 cho tăng mức trong vị ngữ và cụm bổ nghĩa. Thẻ 3–5 cho Aい phủ định, Aな phủ định và cả danh từ bị phủ định ở cuối. Giữ đủ sáu ví dụ gốc.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Nói mức độ cao bằng とても | 2 | 2 | 2 | 4 |
| 3.2 Nói không đến mức ấy bằng あまり và phủ định | 4 | 4 | 0 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Gốc 1, mức độ trước 寒い |
| 2 | 3.1 | 2 | Gốc 4, nhấn trong cụm danh từ |
| 3 | 3.1 | 1 | MỚI – bù câu ở vị ngữ với Aな |
| 4 | 3.1 | 2 | MỚI – bù Aい bổ nghĩa danh từ |
| 5 | 3.2 | 3 | Gốc 2, Aい phủ định |
| 6 | 3.2 | 4 | Gốc 3, Aな phủ định |
| 7 | 3.2 | 3 | Gốc 5, hạ mức nhận xét về món ăn |
| 8 | 3.2 | 5 | Gốc 6, phủ định vị ngữ có danh từ |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | あまり đặt trước cả cụm tính từ＋danh từ | Trong あまり有名な大学じゃありません, あまり ăn với phủ định ở cuối câu | Tránh làm người học tưởng có thể dùng あまり有名な大学 độc lập để tạo nghĩa phủ định. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | ペキンはとても寒いです。 | Gốc 1, mức độ trước 寒い |
| Chọn | これはとても有名な映画です。 | Gốc 4, nhấn trong cụm danh từ |
| MỚI | この部屋はとても静かです。 | MỚI – bù câu ở vị ngữ với Aな |
| MỚI | とてもおいしいパンを食べました。 | MỚI – bù Aい bổ nghĩa danh từ |
| Chọn | シャンハイはあまり寒くないです。 | Gốc 2, Aい phủ định |
| Chọn | この町はあまりにぎやかじゃありません。 | Gốc 3, Aな phủ định |
| Chọn | 食堂のごはんはあまりおいしくないです。 | Gốc 5, hạ mức nhận xét về món ăn |
| Chọn | さくら大学はあまり有名な大学じゃありません。 | Gốc 6, phủ định vị ngữ có danh từ |

## 4. Quyết định đã tự đưa ra

- Chọn Nao thay Kenji vì tên đó đã dùng trong lô. Cảnh khu phố giúp đặt đúng gốc にぎやか và lời đáp nhã.
- Giữ cả sáu tiếng Nhật gốc theo chức năng và chọn hai câu mới cho とても để đủ bốn. Bỏ khoảng trắng thừa trong dòng Nhật.
- Tách thẻ có đại học để nhắc phạm vi phủ định. Chọn bẫy phân biệt một ít và không đến mức cao.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát tám ví dụ, hai câu mẫu và câu kết. Kiểm くない, じゃありません và vị trí な khi cả cụm có danh từ.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
