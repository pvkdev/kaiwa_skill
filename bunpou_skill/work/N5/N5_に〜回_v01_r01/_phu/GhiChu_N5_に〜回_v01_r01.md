# Ghi chú biên tập – N5_に〜回_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: に〜回 – Nói số lần trong một khoảng
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Nguồn có khoảng＋に＋số回, hai cụm bổ nghĩa 〜回のN và phần lưu ý 毎〜 không thêm に. Chia ba chương.
- Thẻ 1–2 cho tần suất khẳng định/hỏi; thẻ 3 cho cụm trước N; thẻ 4 cho 毎. Sáu câu gốc ở chương 3.1, hai cụm gốc và hai câu bổ sung ở 3.2, ba câu gốc và một câu bổ sung ở 3.3.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Nêu hoặc hỏi tần suất trong một khoảng | 12 | 6 | 0 | 6 |
| 3.2 Đặt cụm tần suất trước danh từ bằng の | 2 | 2 | 2 | 4 |
| 3.3 Nói mỗi kỳ bằng 毎 mà không thêm に | 4 | 3 | 1 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Gốc 1, bỏ phần khoảng bị lặp |
| 2 | 3.1 | 1 | Gốc 2, sửa bản dịch số ngày |
| 3 | 3.1 | 1 | Gốc 8, cận dưới với 少なくとも |
| 4 | 3.1 | 2 | Gốc 9, hỏi số lần trong một ngày |
| 5 | 3.1 | 1 | Gốc 10, giới hạn với しか |
| 6 | 3.1 | 1 | Gốc 11, tần suất sự kiện |
| 7 | 3.2 | 3 | Gốc 13, cụm danh từ trong ghi chú |
| 8 | 3.2 | 3 | Gốc 14, cụm tả loại báo cáo |
| 9 | 3.2 | 3 | MỚI – bù cụm danh từ có đuôi です |
| 10 | 3.2 | 3 | MỚI – bù bổ nghĩa cả loại lớp |
| 11 | 3.3 | 4 | Lưu ý 2, mỗi tuần |
| 12 | 3.3 | 4 | Lưu ý 3, mỗi tháng |
| 13 | 3.3 | 4 | Lưu ý 4, bỏ ま thừa |
| 14 | 3.3 | 4 | MỚI – bù thói quen mỗi ngày an toàn và dễ hiểu |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | 私は一カ月一カ月に２回映画を見ます。 | 私は一カ月に２回映画を見ます。 | Xóa lặp 一カ月, giữ hai lần xem một tháng. |
| 2 | 一週間に４回日本語を勉強します。 → học 4 ngày 1 tuần | Mình học tiếng Nhật bốn lần mỗi tuần. | 回 đếm lần, không khẳng định mỗi lần nằm ở ngày khác. |
| 3 | このイベントはま毎年1回行われます。 | このイベントは毎年1回行われます。 | Xóa chữ ま thừa. |
| 4 | 少なくとも週に2回以上は | Chỉ cần 少なくとも週に2回 hoặc 週に2回以上 khi biên tập | Hai cách cùng nêu cận dưới. Không chọn câu vì đã có một ví dụ với 少なくとも. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 私は一カ月に２回映画を見ます。 | Gốc 1, bỏ phần khoảng bị lặp |
| Chọn | 一週間に４回日本語を勉強します。 | Gốc 2, sửa bản dịch số ngày |
| Chọn | 私は少なくとも一週間に一回図書館に行きます。 | Gốc 8, cận dưới với 少なくとも |
| Chọn | 洗顔は1日に何回するのがベストですか。 | Gốc 9, hỏi số lần trong một ngày |
| Chọn | 彼氏とは1ヶ月に1回しか会えない。 | Gốc 10, giới hạn với しか |
| Chọn | このイベントは一年に1回行われます。 | Gốc 11, tần suất sự kiện |
| Chọn | 3ヶ月に1回の会議。 | Gốc 13, cụm danh từ trong ghi chú |
| Chọn | 半年に1回の報告書。 | Gốc 14, cụm tả loại báo cáo |
| MỚI | 一年に一回の旅行です。 | MỚI – bù cụm danh từ có đuôi です |
| MỚI | 一週間に一回の日本語のクラスです。 | MỚI – bù bổ nghĩa cả loại lớp |
| Chọn | 毎週2回学校のグラウンドで練習しています。 | Lưu ý 2, mỗi tuần |
| Chọn | この講座は毎月1回開かれます。 | Lưu ý 3, mỗi tháng |
| Chọn | このイベントは毎年1回行われます。 | Lưu ý 4, bỏ ま thừa |
| MỚI | 毎日二回犬と散歩します。 | MỚI – bù thói quen mỗi ngày an toàn và dễ hiểu |
| Lược | 1日に3回薬を飲んでください。／この花は一日に3回咲きます。／この花は毎日3回咲きます。 | Các dạng 一日／毎日 đã được phủ bằng câu hỏi ngữ pháp hoặc hoạt động đời thường. Không dùng câu liều thuốc hay nhận định về hoa để làm bài luyện. |
| Lược | 1週間に２回ピアノのレッスンに行きます／私は一カ月に１回映画を見ます。／一週間に３回日本語を勉強しています。／他の参加チームは少なくとも週に2回以上は練習していると思う。 | Cùng dạng tuần/tháng và tần suất tối thiểu. Chọn sáu tình huống đủ rộng, giữ câu 3 lần tuần theo ý kết. |

## 4. Quyết định đã tự đưa ra

- Chọn tên Rikuto sau khi đối chiếu phần mở của các video trong kho.

- Dùng Rikuto để giữ tên nhân vật riêng cho video. Giữ cảnh ba dấu lịch tuần dẫn đúng tần suất.
- Giữ cách ghi số khác nhau trong câu Nhật gốc. Sửa lặp và chữ thừa đã ghi. Hai cụm danh từ gốc đặt vào cảnh nhãn lịch, không ép thành câu kể khác.
- Chọn bẫy 第三回 để phân biệt số lần lặp trong một khoảng với số thứ tự phiên.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát 14 ví dụ, ba câu mẫu, bẫy và câu kết. Kiểm số lần/khung, thứ tự trợ từ và cách nối danh từ.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
