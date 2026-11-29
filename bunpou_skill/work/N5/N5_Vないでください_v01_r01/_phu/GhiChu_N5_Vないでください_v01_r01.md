# Ghi chú biên tập – N5_Vないでください_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: V ないでください – Xin đừng làm một việc
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol

## 1. Phân tích bài gốc

- Nghĩa ngắn: yêu cầu hoặc trấn an người nghe đừng làm.
- Dòng cấu trúc gốc: Vない ＋ でください. Thẻ 1 ở 3.1; chương 3.2 nhắc lại cách chia. Từ mở lời và lý do nằm trong câu, không làm thẻ riêng.
- 3.1 gom lời nhắc hành vi và lời xin vì lợi ích người nói. 3.2 giữ kiểu quan tâm người nghe, gồm cả câu đầu của nguồn. Không có chương Cách nói thường gặp riêng.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Yêu cầu đừng làm | 10 | 6 | 0 | 6 |
| 3.2 Trấn an hoặc quan tâm | 5 | 4 | 0 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc câu 5 |
| 2 | 3.1 | 1 | Bài gốc câu 6 |
| 3 | 3.1 | 1 | Bài gốc câu 7 |
| 4 | 3.1 | 1 | Bài gốc câu 8 |
| 5 | 3.1 | 1 | Bài gốc câu 9 |
| 6 | 3.1 | 1 | Bài gốc Nâng cao 1 câu 1 |
| 7 | 3.2 | 1 | Bài gốc câu 1 |
| 8 | 3.2 | 1 | Bài gốc Nâng cao 2 câu 4 |
| 9 | 3.2 | 1 | Bài gốc Nâng cao 2 câu 5 |
| 10 | 3.2 | 1 | Bài gốc Nâng cao 2 câu 6, chuẩn hóa kính ngữ |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | máy laptop, công tắt | máy tính, công tắc | パソコン là máy tính cá nhân, không chỉ máy xách tay. Sửa chính tả công tắc. |
| 2 | どうぞご遠慮しないでください。 | どうぞ遠慮しないでください。 | Giữ lối lịch sự bằng ください. Với lời nói về hành động người nghe, có thể dùng どうぞ遠慮しないでください tự nhiên hoặc chọn kính ngữ đầy đủ. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | この道に駐車しないでください。 | Nhắc đừng đỗ ở một chỗ. |
| Chọn | すみませんが、荷物はこちらに置かないでください。あそこに置いてください。 | Có lời mở và hành động thay thế. |
| Chọn | ゴミは木曜日と土曜日以外に出さないでください。 | Phạm vi ngoại trừ hai ngày. |
| Chọn | ここでサッカーをしないでください。危ないですから。 | Từ chối hành vi rồi cho biết lý do. |
| Chọn | パソコンを使っています。スイッチを切らないでください。 | Lời nhờ ngay trong lúc dùng máy. |
| Chọn | どうか怒らないでください。 | Lời xin cá nhân có どうか. |
| Chọn | 私は元気ですから、心配しないでください。 | Trấn an bằng lý do trước. |
| Chọn | これからも大変ですから、あまり無理をしないでください。 | Nhắc đừng quá sức, có あまり. |
| Chọn | そんなこと、気にしないでください。 | Nhắc đừng bận tâm về một việc nhỏ. |
| Chọn | どうぞ遠慮しないでください。 | Lời mời giảm ngại ngần. |
| Lược | Câu 2–4 và Nâng cao 1 câu 2 | Dạng nhắc hành vi đã có sáu cảnh khác nhau; ưu tiên việc đời thường. |
| Lược | わたしは大丈夫です。心配しないでください。 | Gần trùng lời trấn an bằng 心配しないでください đã chọn. |

## 4. Quyết định đã tự đưa ra

- Gợi ý Kenji đã dùng ở bài trước. Chọn Kohei sau khi rà work, old và kho tên. Cậu cần nói đừng xóa phần bảng còn đang dùng.
- Giữ cách diễn đạt yêu cầu và quan tâm thành hai chương. Tô phần ないでください và giải thích cách đổi sang ない ở từng câu.
- Dùng câu cấm với てはいけません làm bẫy, đặt cạnh cách nói hướng hành động của người nghe.

## 5. Kết quả kiểm tra

- Tự thẩm định: rà 10 ví dụ, 2 câu mẫu, 1 câu bẫy và 1 câu kết.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: không có.
