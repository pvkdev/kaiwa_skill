# Ghi chú biên tập – N5_Trợtừは_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: Trợ từ は – Nêu chủ đề hoặc đối chiếu
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Mẫu, nghĩa ngắn: は chọn phần đang nói tới hoặc đặt hai phía để đối chiếu.
- Cấu trúc bài gốc: N1 は N2 です. Ví dụ mục ① còn có N は Aい です. Mục ②–③ và Lưu ý minh họa [cụm] は, đối tượng đổi を hoặc が thành は, và cụm đã có に／で／から／へ thêm は sau trợ từ.
- Gán: chương 3.1 dùng thẻ 1 khi nhận diện, thẻ 2 khi nêu đặc điểm. Chương 3.2 dùng thẻ 3 cho các thành phần đối chiếu và thẻ 4 cho cụm địa điểm đã có trợ từ. Mục ② giải thích chức năng chủ đề chung và cầu nối sang ③, không tạo chức năng thứ ba.
- Cách nói thường gặp: bài gốc không tách cụm riêng.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Nêu chủ đề | 8 | 4 | 0 | 4 |
| 3.2 Đặt hai phía cạnh nhau | 5 | 4 | 0 | 4 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Ví dụ 1, tự giới thiệu tên |
| 2 | 3.1 | 1 | Ví dụ 3, nêu tuổi |
| 3 | 3.1 | 2 | Ví dụ 6, nhận xét món ăn |
| 4 | 3.1 | 2 | Ví dụ 7, nêu chủ đề thời gian |
| 5 | 3.2 | 4 | Lưu ý 1, giữ で |
| 6 | 3.2 | 3 | Lưu ý 2, đưa tân ngữ ra đối chiếu |
| 7 | 3.2 | 3 | Ví dụ 10, đối chiếu hai người |
| 8 | 3.2 | 3 | Ví dụ 11, đối chiếu hai mặt của một địa điểm |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | は đứng sau chủ ngữ | は đứng sau chủ đề, có thể là tân ngữ được đưa lên | Sửa lời ghi chú mâu thuẫn với cách dùng ② và ví dụ 本は読みました |
| 2 | あの レストラン は料理はいいけど、サービス はよくない | あのレストランは料理はいいけど、サービスはよくない。 | Bổ sung dấu chấm Nhật ở cuối câu. Bỏ khoảng trắng trong các câu chọn là chuẩn hóa trình bày |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | 私はミンです。 | Tên làm thông tin mới |
| Chọn | ランさんは２３歳です。 | Tuổi làm thông tin mới |
| Chọn | この料理はおいしいです。 | Tính từ chỉ đặc điểm |
| Chọn | 今日は暑いです。 | Chủ đề là ngày, không phải người |
| Chọn | 東京では働いていますが、大阪では働いていません。 | Phủ は sau で |
| Chọn | この本は読みましたが、あの本はまだ読んでいません。 | Phủ tân ngữ đổi を sang は |
| Chọn | 姉は歌手で、妹は女優だ。 | Cả hai vế đều khẳng định |
| Chọn | あのレストランは料理はいいけど、サービスはよくない。 | Một は chỉ đề tài lớn, hai は đặt hai mặt cạnh nhau |
| Lược | 私はベトナム人です。／彼はエンジニアです。 | Cùng cách giới thiệu bằng danh từ đã có ở ví dụ 1–2 |
| Lược | ここは綺麗です。／この部屋は狭いです。 | Ưu tiên tính từ い và chủ đề chỉ ngày ở ví dụ 3–4 |
| Lược | ビールは飲みますが、お酒は飲みません。 | お酒 có thể được hiểu gồm cả bia nếu thiếu bối cảnh. Ví dụ về hai cuốn sách phủ cùng cách chuyển を thành は rõ hơn |

## 4. Quyết định đã tự đưa ra

- Chọn tên Chihiro sau khi đối chiếu phần mở của các video trong kho.

- Chihiro giới thiệu nghề trong buổi gặp người mới. Không dùng thử bối cảnh quán mì vì sự xuất hiện của người nghe mới đã đủ tạo tình huống giới thiệu.
- Với câu Việt tự nhiên không cần chữ “thì”, tô cụm đang được giới thiệu, tránh dạy “は = là”. Khi câu Việt có “thì” vì có đối chiếu, tô cụm ngay quanh “thì”.
- Nhắc には／からは／へは trong lời giải thích như ứng dụng của cùng quy tắc giữ trợ từ gốc. Dùng では làm minh họa chính và nêu rõ で chỉ nơi làm việc.
- Chọn bẫy は và が qua việc tìm người làm rơi ô vì cho thấy chỗ người nói cần đặt trọng tâm.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã đối chiếu 8 ví dụ, 2 câu mẫu, 1 câu bẫy và 1 câu kết. Lời dẫn và câu kết cùng tình huống giới thiệu nghề của Chihiro.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
