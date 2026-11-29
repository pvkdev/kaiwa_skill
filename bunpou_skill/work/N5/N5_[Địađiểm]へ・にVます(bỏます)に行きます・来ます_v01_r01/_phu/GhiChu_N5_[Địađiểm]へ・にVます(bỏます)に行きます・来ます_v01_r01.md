# Ghi chú biên tập – N5_[Địađiểm]へ・にVます(bỏます)に行きます・来ます_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: Địa điểm へ／に V bỏ ます に行きます／来ます – Đi hoặc đến để làm gì
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol

## 1. Phân tích bài gốc

- Nghĩa ngắn: đi hoặc đến để làm một việc.
- Cấu trúc gốc: Địa điểm へ／に ＋ V bỏ ます ＋ に行きます／来ます; Địa điểm へ／に ＋ N chỉ hoạt động ＋ に行きます／来ます.
- Cùng một chức năng. Chương 3.1 có thẻ 1 chuyển thân động từ và thẻ 2 dùng danh từ hoạt động. Giữ cả へ và に chỉ đích trên hai thẻ.
- Không có phần Cách nói thường gặp riêng.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Mục đích đi hoặc đến | 6 | 5 | 0 | 5 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 2 | Bài gốc câu 1 |
| 2 | 3.1 | 1 | Bài gốc câu 2, đích đã rõ |
| 3 | 3.1 | 1 | Bài gốc câu 3, 来ました |
| 4 | 3.1 | 1 | Bài gốc câu 5, thân động từ không có tân ngữ |
| 5 | 3.1 | 1 | Bài gốc câu 6, cả đích và tân ngữ |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | スーパーへ買い物に行きます。 | Danh từ hoạt động và đích hiển thị đầy đủ. |
| Chọn | 昼ごはんを食べに行きます。 | Bỏ đích, giữ を và thân 食べ. |
| Chọn | 先生、資料をもらいに来ました。 | Lời nói ngay sau khi đến, dùng 来ました. |
| Lược | 日本へ日本語の勉強に来ました。 | Dạng danh từ và dạng 来ました đều đã có đại diện. |
| Chọn | サイゴンへ遊びに行きます。 | Thân động từ mục đích không cần tân ngữ. |
| Chọn | ハノイへお祭りを見に行きます。 | Tách đích, tân ngữ và mục đích trong một câu. |

## 4. Quyết định đã tự đưa ra

- Chọn tên Fujino sau khi đối chiếu phần mở của các video trong kho.

- Fujino ra siêu thị mua rau khi mới phát hiện ngăn rau trống. Câu kết dùng に cho cả đích và mục đích.
- Dịch 資料 là “bản in” trong cảnh cô giáo phát bản in cho lớp. Giữ nguyên câu Nhật.
- Câu mẫu và câu kết có に hai lần. Giải thích lần nêu sau thân động từ là dấu hiệu mục đích; chữ に sau địa điểm chỉ điểm đến.
- Bẫy dùng を chỉ đường đi trong mẫu học sơ cấp, kèm giải thích ngắn để không suy rộng rằng を đánh dấu đích đến trong bài này.

## 5. Kết quả kiểm tra

- Tự thẩm định: rà 5 ví dụ, 1 câu mẫu, 1 câu bẫy và 1 câu kết.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: không có.
