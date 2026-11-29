# Ghi chú biên tập – N5_か〜か_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: か〜か – Đặt các phương án để chọn
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Nguồn nêu [A]か[B] và [A]か[B]か làm cụm lựa chọn. Chương 3.1 giữ cách liệt kê phương án danh từ, có ví dụ 12 với ba nơi; chương 3.2 giữ cụm lựa chọn còn được xét như một vấn đề.
- Thẻ 1 cho nhóm danh từ chung một vai trò. Thẻ 2 là hai danh từ cùng được đánh dấu. Thẻ 3 là hai mệnh đề. Thẻ 4 giữ câu hỏi chọn bằng どちら／どっち.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Nối phương án rồi dùng cả nhóm trong câu | 7 | 6 | 0 | 6 |
| 3.2 Đánh dấu cả hai phương án để nói điều đang phân vân | 5 | 5 | 0 | 5 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Gốc 1, cùng vai trò phương tiện |
| 2 | 3.1 | 1 | Gốc 2, cùng vai trò thời điểm |
| 3 | 3.1 | 1 | Gốc 3, nêu lựa chọn rồi hỏi |
| 4 | 3.1 | 1 | Gốc 4, nối hai đối tượng học |
| 5 | 3.1 | 1 | Gốc 5, lời yêu cầu với phương tiện tùy chọn |
| 6 | 3.1 | 1 | Gốc 12, mở rộng lên ba ứng viên |
| 7 | 3.2 | 4 | Gốc 7, thêm dấu ngắt để tách lời hỏi |
| 8 | 3.2 | 2 | Gốc 8, cụm vấn đề đi với で |
| 9 | 3.2 | 2 | Gốc 9, cả cụm trở thành chủ đề trước は |
| 10 | 3.2 | 3 | Gốc 10, sửa cách viết động từ bổ trợ みる |
| 11 | 3.2 | 3, 4 | Gốc 11, か đánh dấu cả hành động |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | ネクタイはこれかそれかどちらがいいですか。 | ネクタイはこれかそれか、どちらがいいですか。 | Dấu ngắt tách lượt liệt kê khỏi câu hỏi. |
| 2 | そこへ行って見て見ないと | そこへ行って見てみないと | Viết động từ bổ trợ みる bằng kana để làm rõ nghĩa ‘xem thử’. |
| 3 | Anh thích uống cà phê hay trà? | Anh chọn cà phê hay trà? | どちらがいいですか ở ngữ cảnh mời hỏi lựa chọn lúc đó, không nhất thiết hỏi sở thích nói chung. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | バイクかバスで行くつもりです。 | Gốc 1, cùng vai trò phương tiện |
| Chọn | 今度の旅行は9月か10月にします。 | Gốc 2, cùng vai trò thời điểm |
| Chọn | コーヒーかお茶、どちらがいいですか。 | Gốc 3, nêu lựa chọn rồi hỏi |
| Chọn | イタリア語かスペイン語を習いたいです。 | Gốc 4, nối hai đối tượng học |
| Chọn | メールかファクスで送ってください。 | Gốc 5, lời yêu cầu với phương tiện tùy chọn |
| Chọn | 夏休みは、日本か香港か韓国に行きたいです。 | Gốc 12, mở rộng lên ba ứng viên |
| Chọn | ネクタイはこれかそれか、どちらがいいですか。 | Gốc 7, thêm dấu ngắt để tách lời hỏi |
| Chọn | 進学か就職かで悩んでいます。 | Gốc 8, cụm vấn đề đi với で |
| Chọn | 体が健康か不健康かは顔色で判断できることもある。 | Gốc 9, cả cụm trở thành chủ đề trước は |
| Chọn | その部屋は広いか広くないか、そこへ行って見てみないと分かりません。 | Gốc 10, sửa cách viết động từ bổ trợ みる |
| Chọn | 二次会はカラオケに行くか、もう少し飲むか、どっちがいいでしょうか。 | Gốc 11, か đánh dấu cả hành động |
| Lược | 月曜日か水曜日なら都合がいいのですが。 | Đã có hai tháng như ví dụ thời gian và giới hạn sáu ví dụ chương. Dạng なら vẫn cùng cách nối hai danh từ bằng か. |

## 4. Quyết định đã tự đưa ra

- Chọn tên Mizutani sau khi đối chiếu phần mở của các video trong kho.

- Câu ba nơi minh họa mở rộng cùng chức năng liệt kê, đặt sau các câu gốc khác của chương đầu.
- Với か xuất hiện nhiều lần, giữ nhãn Tô màu là か và lời giải thích chỉ rõ vị trí từng cái, phù hợp validator.
- Dùng bẫy も để phân biệt cộng cả hai với việc chưa chọn phương án. Mở và kết cùng phương tiện đi câu cá của Mizutani.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát 11 câu gốc theo thứ tự trong từng chương. Kiểm trợ từ chung, cụm hai phương án, cách đọc câu chọn có どちら và dấu ngắt.
- validate.py: ĐẠT – 0 cảnh báo.
- Cảnh báo được giữ lại và lý do: Không có.
