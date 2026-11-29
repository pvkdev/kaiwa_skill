# Ghi chú biên tập – N5_Mệnhđềbổnghĩadanhtừ_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: Mệnh đề bổ nghĩa danh từ – Đặt phần mô tả trước danh từ
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol

## 1. Phân tích bài gốc

- Nghĩa ngắn: chỉ đúng người, vật hoặc nơi bằng mô tả.
- Dòng gốc: V thể thường＋N; Aい＋N／Aな＋な＋N／N1＋の＋N2; [N＋が＋V thể thường]＋N. Giữ các thẻ 1–5. Dùng thêm thẻ 6 cho toàn cụm nhận trợ từ, thẻ 7 cho Vている＋人, thẻ 8 cho Vる＋時間／約束／用事 theo các phần thân.
- Giữ năm phần của nguồn, gồm ba thao tác xây cụm và hai ứng dụng cần luyện riêng. Các thẻ nhắc lại thể thường trước danh từ, nêu rõ chủ ngữ trong và trợ từ ngoài.
- Không có phần Cách nói thường gặp riêng. Câu 田中さんはどの人ですか là câu dẫn không có phần mô tả trước 人.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Phần mô tả đứng trước danh từ | 4 | 4 | 2 | 6 |
| 3.2 Chủ thể bên trong cụm | 3 | 3 | 1 | 4 |
| 3.3 Vai trò của cả cụm | 6 | 6 | 0 | 6 |
| 3.4 Nhận diện người | 3 câu có mẫu | 3 | 1 | 4 |
| 3.5 Thời gian, cuộc hẹn, việc cần làm | 3 | 3 | 1 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Bài gốc mục 1 câu 1 |
| 2 | 3.1 | 1 | Bài gốc mục 1 câu 2 |
| 3 | 3.1 | 1 | Bài gốc mục 1 câu 3 |
| 4 | 3.1 | 3 | Bài gốc mục 1 câu 4 |
| 5 | 3.1 | 2 | MỚI – phủ tính từ い chưa có câu riêng |
| 6 | 3.1 | 4 | MỚI – phủ danh từ nối bằng の |
| 7 | 3.2 | 5 | Bài gốc mục 2 câu 1 |
| 8 | 3.2 | 5 | Bài gốc mục 2 câu 2 |
| 9 | 3.2 | 5 | Bài gốc mục 2 câu 3 |
| 10 | 3.2 | 5 | MỚI – đủ bốn câu, người viết thư |
| 11 | 3.3 | 6 | Bài gốc mục 3 câu 1, chủ đề |
| 12 | 3.3 | 6 | Bài gốc mục 3 câu 2, tân ngữ |
| 13 | 3.3 | 6 | Bài gốc mục 3 câu 3, địa điểm tồn tại |
| 14 | 3.3 | 6 | Bài gốc mục 3 câu 4, hai cụm |
| 15 | 3.3 | 6 | Bài gốc mục 3 câu 5, đích di chuyển |
| 16 | 3.3 | 6 | Bài gốc mục 3 câu 6, đối tượng của 好き |
| 17 | 3.4 | 7 | Bài gốc mục 4 câu 1 |
| 18 | 3.4 | 7 | Bài gốc mục 4 câu 2 |
| 19 | 3.4 | 7 | Bài gốc mục 4 câu 3 |
| 20 | 3.4 | 7 | MỚI – bổ sung nhận diện bằng mũ |
| 21 | 3.5 | 8 | Bài gốc mục 5 câu 1 |
| 22 | 3.5 | 8 | Bài gốc mục 5 câu 2 |
| 23 | 3.5 | 8 | Bài gốc mục 5 câu 3 |
| 24 | 3.5 | 8 | MỚI – 時間 với ありました ở quá khứ khẳng định |

## 2. Lỗi đã tự sửa trong bài gốc

Không phát hiện lỗi ngữ pháp. Bỏ mức độ “rất” khỏi bản dịch おもしろかったです ở mục 1 câu 3 để giữ đúng câu Nhật. Dịch 古い là “cũ” theo lời mô tả hiện tại.

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật hoặc vị trí | Lý do |
| --- | --- | --- |
| Chọn | Mục 1 câu 1–4 | Mô tả việc đã mua, người đang có mặt, phim và nơi yên tĩnh. |
| MỚI | 赤いかばんを買いました。 | Tính từ い đứng trực tiếp trước danh từ. |
| MỚI | これは日本語の本です。 | Danh từ bổ nghĩa nối với の. |
| Chọn | Mục 2 câu 1–3 | Chủ thể bên trong là mẹ, bố hoặc bạn. |
| MỚI | これは弟が書いた手紙です。 | Thêm hành động viết và danh từ thư. |
| Chọn | Mục 3 câu 1–6 | Các vai trò của cụm danh từ. Ba câu về nhà Miller cố ý giữ cụm giống nhau để thấy vai đổi theo trợ từ. |
| Chọn | Mục 4 câu 1–3 | Áo, hoạt động đọc, kính và câu hỏi người nào. |
| MỚI | 帽子をかぶっている人は私の友達です。 | Thêm kết hợp đội mũ. |
| Lược | Mục 4 câu 4 | Câu hỏi dẫn không có Vている＋人; tình huống vẫn dùng câu hỏi xác định. |
| Chọn | Mục 5 câu 1–3 | Ba danh từ đích, có hiện tại và phủ định quá khứ. |
| MỚI | 日曜日は買い物に行く時間がありました。 | Kết câu quá khứ khẳng định, giữ dạng từ điển trong cụm. |

## 4. Quyết định đã tự đưa ra

- Chọn Reo, tên chưa thấy sau khi rà work, old và kho tên. Cậu chỉ chiếc cặp mẹ làm giữa hai chiếc cặp cùng màu.
- Tô riêng phần mô tả chữ Nhật và phần tiếng Việt tương ứng. Chương về vai trò vẫn giải thích cả cụm và chỉ ra trợ từ nào ở ngoài.
- Dùng mẹo tìm danh từ chính rồi dò từ bên trái. Bẫy đối chiếu 母のかばん với 母が作ったかばん để phân biệt quan hệ sở hữu và người làm.

## 5. Kết quả kiểm tra

- Tự thẩm định: rà 24 ví dụ, 5 câu mẫu, 1 câu bẫy và 1 câu kết.
- validate.py: ĐẠT – 0 lỗi, 1 cảnh báo
- Cảnh báo được giữ lại và lý do: TuyChinh dài 4.160 ký tự. Giữ đủ năm phần, 24 ví dụ và tám cấu trúc để người học thấy rõ từng vai trò và cách vận dụng.
