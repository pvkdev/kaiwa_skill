# Ghi chú biên tập – N5_Phânbiệtにvàで_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: Phân biệt に và で – Phân biệt chỗ diễn ra hành động, chỗ hiện diện và đích đến
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Tách ba vai địa điểm cơ bản, sau đó giữ bốn ví dụ có thể dùng cả hai và các vai ngoài địa điểm của phần nâng cao.
- Thêm một ví dụ hoạt động ở địa điểm; dùng cùng địa danh khi mở bài để đối chiếu trực tiếp.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Dùng で cho chỗ hoạt động diễn ra | 3 | 3 | 1 | 4 |
| 3.2 Dùng に cho chỗ hiện diện và điểm đến | 5 | 5 | 0 | 5 |
| 3.3 Nghe sắc thái khi hai cách đều gặp | 4 | 4 | 0 | 4 |
| 3.4 Nhận ra các vai ngoài địa điểm | 7 | 5 | 0 | 5 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Ví dụ 1 |
| 2 | 3.1 | 1 | Ví dụ 2 |
| 3 | 3.1 | 1 | Ví dụ 3 |
| 4 | 3.1 | 1 | MỚI – thêm hoạt động ở địa điểm |
| 5 | 3.2 | 2 | Ví dụ 4 |
| 6 | 3.2 | 2 | Ví dụ 5 |
| 7 | 3.2 | 2 | Ví dụ 6 |
| 8 | 3.2 | 3 | Ví dụ 7 |
| 9 | 3.2 | 3 | Ví dụ 8 |
| 10 | 3.3 | 4 | Cả hai trợ từ, ví dụ 1 |
| 11 | 3.3 | 4 | Cả hai trợ từ, ví dụ 2 |
| 12 | 3.3 | 5 | Cả hai trợ từ, ví dụ 3 |
| 13 | 3.3 | 5 | Cả hai trợ từ, ví dụ 4 |
| 14 | 3.4 | 6 | Nâng cao, ví dụ 1 |
| 15 | 3.4 | 6 | Nâng cao, ví dụ 2 |
| 16 | 3.4 | 7 | Nâng cao, ví dụ 3 |
| 17 | 3.4 | 8 | Nâng cao, ví dụ 5 |
| 18 | 3.4 | 9 | Ví dụ 9 |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 図書館で勉強します。 | Ví dụ 1 |
| Chọn | 食堂で昼ご飯を食べました。 | Ví dụ 2 |
| Chọn | うちでテレビを見ましょう。 | Ví dụ 3 |
| MỚI | 公園で休みました。 | MỚI – thêm hoạt động ở địa điểm |
| Chọn | 彼は日本にいます。 | Ví dụ 4 |
| Chọn | 先生は図書館にいると思います。 | Ví dụ 5 |
| Chọn | 机の上にノートがあります。 | Ví dụ 6 |
| Chọn | 来年、日本に行きます。 | Ví dụ 7 |
| Chọn | 6時に家に帰ります。 | Ví dụ 8 |
| Chọn | 田舎で暮らしています。 | Cả hai trợ từ, ví dụ 1 |
| Chọn | 田舎に暮らしています。 | Cả hai trợ từ, ví dụ 2 |
| Chọn | 彼は都会で生まれた。 | Cả hai trợ từ, ví dụ 3 |
| Chọn | 彼は都会に生まれた。 | Cả hai trợ từ, ví dụ 4 |
| Chọn | 自転車で学校へ行きます。 | Nâng cao, ví dụ 1 |
| Chọn | 電話で連絡します。 | Nâng cao, ví dụ 2 |
| Chọn | 病気で会社を休みました。 | Nâng cao, ví dụ 3 |
| Chọn | 毎朝、6時に起きます。 | Nâng cao, ví dụ 5 |
| Chọn | 母に手紙を書きます。 | Ví dụ 9 |
| Lược | 喧嘩で怪我をしました。 | Vai nguyên nhân đã có câu bệnh, đủ phân biệt với phương tiện. |
| Lược | 3時に始まります。 | Vai thời điểm đã có ví dụ giờ thức dậy và câu giờ về nhà. |

## 4. Quyết định đã tự đưa ra

- Giữ bốn câu về 暮らす và 生まれる theo nguyên văn. Các động từ khác trong phần này chỉ được nhắc ở bài gốc, không có ngữ cảnh để khai triển trong video ngắn.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đối chiếu cùng địa danh với 勉強する, いる và 行く, rồi kiểm hai cặp sắc thái và vai ngoài địa điểm.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
