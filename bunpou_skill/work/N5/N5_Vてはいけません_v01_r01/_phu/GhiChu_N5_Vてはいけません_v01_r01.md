# Ghi chú biên tập – N5_Vてはいけません_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: Vてはいけません – Không được phép làm gì
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – gpt-6-sol

## 1. Phân tích bài gốc

- Nghĩa ngắn: nêu hành động bị cấm.
- Dòng cấu trúc gốc: Vて ＋ はいけません; Vて ＋ はいけない. Cùng chức năng, khác mức lịch sự. Chương 3.1 đặt hai thẻ tương ứng với hai dòng.
- Phần thể て gồm cả trường hợp kết thúc bằng で. Hình thức dẫn lại như らしい đứng sau dạng thường.
- Không có phần Cách nói thường gặp riêng.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Nêu hành động không được phép | 8 | 6 | 0 | 6 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 2 | Bài gốc câu 1 |
| 2 | 3.1 | 2 | Bài gốc câu 2, らしい sau dạng thường |
| 3 | 3.1 | 2 | Bài gốc câu 4 |
| 4 | 3.1 | 1 | Bài gốc câu 5, sửa lỗi ở chữ và trợ từ |
| 5 | 3.1 | 1 | Bài gốc câu 7 |
| 6 | 3.1 | 1 | Bài gốc câu 8 |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | てはいけない dùng nhiều bởi nam, てはいけません dùng nhiều bởi nữ | Dạng thường và dạng lịch sự, chọn theo ngữ cảnh giao tiếp | Không có quy tắc chia đuôi theo giới tính. |
| 2 | 個々でタバコを吸っていけません。 | ここでタバコを吸ってはいけません。 | ここ chỉ nơi này, cần は sau thể て để tạo đúng mẫu cấm. |
| 3 | Căn phòng này cấm lửa. | Phòng này cấm hút thuốc. | 禁煙 chỉ cấm hút thuốc. |
| 4 | ポールペン | ボールペン | Sai dấu trong tên bút bi, câu bị lược. |
| 5 | hơn 3 viên | từ 3 viên trở lên | 以上 tính cả số mốc. Câu về thuốc được lược khỏi bài. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | この教室に入ってはいけない。 | Cấm đi vào, dạng thường. |
| Chọn | この場所に駐車してはいけないらしい。 | Cho thấy dạng thường đi trước らしい khi kể điều nghe được. |
| Lược | ポールペンを使ってはいけない。 | Kiểu cấm dùng vật đã có ở câu về từ điển; câu nguồn có lỗi chính tả. |
| Chọn | この機械に触ってはいけない。 | Cấm chạm, giữ trợ từ に của động từ. |
| Chọn | この部屋は禁煙です。ここでタバコを吸ってはいけません。 | Hướng dẫn lịch sự kèm quy định rõ. |
| Lược | この薬は、一日３錠以上飲んではいけないそうです。 | Dạng điều nghe kể đã có ở câu đỗ xe, bớt một tình huống dễ bị hiểu thành chỉ dẫn liều. |
| Chọn | テストの時、辞書を使ってはいけません。 | Cấm theo thời điểm cụ thể. |
| Chọn | 子どもは夜遅くまで起きてはいけません。 | Nêu rõ nhóm chịu quy định. |

## 4. Quyết định đã tự đưa ra

- Công cụ gợi ý Hùng đã xuất hiện trong đợt sản xuất. Chọn Tatsuo sau khi rà work, old và kho tên. Dựng cảnh nhắc quy định ở lối trưng bày chật.
- Trình bày dạng ngắn khi nói trực tiếp hoặc dẫn lại, dạng lịch sự phù hợp khi thông báo quy định. Giữ một chương vì chức năng giống nhau.
- Dùng てもいいです trong bẫy vì người học có thể bỏ sót sự khác nhau giữa もいい và はいけません sau thể て.

## 5. Kết quả kiểm tra

- Tự thẩm định: rà 6 ví dụ, 1 câu mẫu, 1 câu bẫy và 1 câu kết.
- validate.py: ĐẠT – 0 cảnh báo
- Cảnh báo được giữ lại và lý do: không có.
