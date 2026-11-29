# Ghi chú biên tập – N5_だれ・どなたですか_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: だれ／どなたですか – Hỏi một người là ai
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Nguồn có hai dòng N は だれですか và N は どなたですか. Hai dạng hỏi cùng một thông tin, khác mức lịch sự, giữ chung một chương và có hai thẻ.
- Cặp ví dụ gốc gồm hai lượt hỏi và hai lượt đáp. Dùng hai lượt hỏi làm ví dụ, giữ lời đáp tương ứng trong giải thích. Thêm hai câu khác tình huống để đủ bốn ví dụ.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Hỏi tên hoặc vai trò của một người chưa rõ | 2 | 2 | 2 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 2 | Gốc 1, lượt hỏi lịch sự |
| 2 | 3.1 | 1 | Gốc 3, lượt hỏi với cách gọi người thông dụng |
| 3 | 3.1 | 1 | MỚI – bù ví dụ hỏi với cụm danh từ chỉ người trong ảnh |
| 4 | 3.1 | 2 | MỚI – bù ví dụ lịch sự với あちらの方 |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | あの方はどなたですか。 | Gốc 1, lượt hỏi lịch sự |
| Chọn | あの人はだれですか。 | Gốc 3, lượt hỏi với cách gọi người thông dụng |
| MỚI | 写真の人はだれですか。 | MỚI – bù ví dụ hỏi với cụm danh từ chỉ người trong ảnh |
| MỚI | あちらの方はどなたですか。 | MỚI – bù ví dụ lịch sự với あちらの方 |
| Lược | …ミラーさんです。／…鈴木さんです。 | Đưa thông tin tên vào Cách ghép của ví dụ tương ứng. Không dùng làm ví dụ độc lập vì không chứa từ hỏi. |

## 4. Quyết định đã tự đưa ra

- Chọn tên Chisato sau khi đối chiếu phần mở của các video trong kho.

- Giữ hai lượt hỏi theo đúng thứ tự nguồn. Bỏ khoảng trắng sau は khi đưa câu lên màn hình.
- Dùng cảnh chùm chìa khóa để Chisato có lý do hỏi người đang kiểm tra cửa trước ca đêm. Không mô tả ngoại hình hay thêm người ngoài cảnh.
- Câu bẫy là câu xác nhận có tên sẵn để cho thấy khi nào câu đáp có hoặc không mới hợp.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát cả hai lượt hỏi gốc, hai câu thêm, hai lời đáp tham chiếu, một câu mẫu, câu bẫy và câu kết. Hai dạng chỉ khác mức độ lịch sự.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
