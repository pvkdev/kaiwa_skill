# Ghi chú biên tập – N4_何か〜こと・どこか〜ところ_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: 何か〜こと・どこか〜ところ – Điều gì đó hoặc chỗ nào đó
- Cấp độ: N4
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol high

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: tìm một điều, vật, người hay nơi chưa rõ nhưng có mô tả.
- Các dòng cấu trúc: 何か ＋ bổ nghĩa ＋ こと／もの; どこか ＋ bổ nghĩa ＋ ところ; だれか ＋ bổ nghĩa ＋ 人.
- Một cách dùng với ba thẻ. Hai câu 何か cùng thẻ nhưng phủ cả こと với tính từ な và もの với tính từ い.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Tìm theo đặc điểm | 4 | 4 | 0 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc Câu 1 |
| 2 | 3.1 | 1 | Bài gốc Câu 2 |
| 3 | 3.1 | 2 | Bài gốc Câu 3 |
| 4 | 3.1 | 3 | Bài gốc Câu 4 |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi cần sửa.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 何か心配なことがあるんですか。 | 何か cho một nỗi lo chưa rõ |
| Chọn | 何か冷たいものが飲みたいです。 | Tính từ い trước もの chỉ thứ muốn uống |
| Chọn | どこかいいところはありませんか。 | どこか đi với danh từ chỉ nơi |
| Chọn | だれか日本語が分かる人はいませんか。 | Mệnh đề xác định loại người đang tìm |

## 4. Quyết định đã tự đưa ra

- Giữ tên Lài và cảnh sảnh đông để câu kết dùng どこか cùng một tính từ な.
- Dùng đủ bốn câu nguồn, không thêm [MỚI]. Bẫy đối chiếu 何を với 何か để phân biệt hỏi danh tính sự vật và nêu một loại chưa xác định.
- Hậu kiểm đổi tên nhân vật chính từ Mai sang Lài vì tên cũ đã xuất hiện trong mở màn các bài trước.

## 5. Kết quả kiểm tra

- Tự thẩm định: đã rà bốn ví dụ, câu mẫu, câu bẫy và câu kết; kiểm thứ tự và các phần bổ nghĩa bằng Aい, Aな và mệnh đề.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: Không có.
