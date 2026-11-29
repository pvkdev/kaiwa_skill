---
name: kaiwa-topic-lecture-review
description: Rà lướt bài giảng chủ đề kaiwa (sản phẩm của kaiwa-topic-lecture) để phát hiện chỗ lệch - lệch chủ đề, mẫu ngữ pháp và ví dụ không khớp, lưu ý thực tế lạc đề, mô tả tình huống trái hội thoại, tổng kết không khớp bài. Ghi review.json, không sửa bài.
---

# Rà bài giảng chủ đề

Skill này rà **lướt** một bài giảng chủ đề đã viết theo [kaiwa-topic-lecture](../kaiwa-topic-lecture/SKILL.md). Mục đích duy nhất là tìm chỗ nội dung **lệch**: lệch khỏi chủ đề, hoặc các phần trong bài không khớp nhau và không khớp dữ liệu gốc. Người rà không viết lại bài, không chấm kỹ văn phong, không thay người duyệt tiếng Nhật.

## Ai rà

Người rà không phải người đã viết bài. Chạy ở một phiên khác, hoặc là một worker mới khởi tạo không mang ngữ cảnh của người viết (như khi chạy hàng loạt bằng [kaiwa-topic-lecture-batch](../kaiwa-topic-lecture-batch/SKILL.md)). Ghi `"independence"` tương ứng: `"khác phiên với người viết"` hoặc `"khác tác nhân với người viết"`. Nếu buộc phải rà bằng chính tác nhân đã viết, vẫn làm nhưng ghi `"cùng tác nhân với người viết"`; kết quả đó không dùng để mark được.

Không sửa nội dung `bai-giang.md` hay `sources.json` (trường `status` do lệnh `mark` tự cập nhật). Phát hiện ghi vào `review.json` cùng thư mục bài; người viết sửa ở lượt sau. Tên người rà (`--owner`) phải khác mọi tên người viết đã dùng cho chủ đề đó.

## Quy trình

Từ gốc repo, với mã chủ đề như `T-002`:

1. `py -X utf8 .agents/skills/kaiwa-topic-lecture/scripts/lecture.py claim <mã> --owner <tên người rà> --review`. Lệnh chỉ nhận chủ đề đang `drafted` và từ chối nếu người rà là người viết.
2. `lecture.py check <mã>`. Nếu còn LỖI định dạng thì không rà; báo root để trả bài về người viết.
3. `py -X utf8 .agents/skills/kaiwa-topic-lecture-review/scripts/review.py scan <mã>`. Lệnh in mục tiêu, trọng tâm và phạm vi của chủ đề, đặt tên từng tình huống trong bài cạnh tên trong V10, rồi in các **gợi ý**: cảnh báo nội dung của `check` (tổng kết, tuyệt đối hóa, bản dịch lệch nhau, nguồn), đường dẫn từng nguồn của lưu ý thực tế cần mở. Gợi ý loại "câu không thuộc hội thoại của tình huống" là kiểm chắc; các gợi ý khác có thể báo nhầm.
4. Đọc bài một lượt theo năm câu hỏi bên dưới. Khi cần đối chiếu hội thoại gốc, dùng `lecture.py brief <mã>` (có số thứ tự lượt lời).
5. Ghi `review.json` theo mẫu ở cuối file.
6. `review.py validate <mã>` để kiểm file review.
7. `lecture.py mark <mã> approved --owner <tên người rà>` nếu verdict là `dat`, hoặc `mark <mã> needs_fix` nếu là `can_sua`. Lệnh đối chiếu với `review.json`.
8. Root chạy `review.py summary` để dựng `kaiwa_skill/planning/topic_lecture/REVIEW_SUMMARY.md`.

"Lướt" nghĩa là đọc mỗi mục một lượt và chỉ mở dữ liệu gốc khi thấy nghi. Hai chỗ luôn phải đối chiếu thật: mô tả tình huống so với hội thoại, và trang nguồn của lưu ý thực tế. Không dò lại từng câu dịch, không viết lại đoạn văn.

## Năm câu hỏi

**1. Bài có bám chủ đề không?** So mở đầu và tổng quan với `objective`, `knowledge_focus`, các sự kiện và `coverage_note` của V10. Lệch khi: tổng quan hứa những việc chủ đề không có, bỏ sót hẳn một sự kiện, hoặc kéo sang nội dung mà `coverage_note` giao cho chủ đề khác.

**2. Mẫu ngữ pháp có đúng chỗ không?** Với từng mẫu: mẫu có thật sự xuất hiện hoặc cần trong các tình huống của chủ đề không; câu ví dụ có chứa và minh họa đúng mẫu đang giảng không; giải thích có sai rõ ràng không; mẫu có quá xa cấp của chủ đề không. Mẫu đổi hình thức (てしまう → てしまいました, ずに → ず) vẫn tính là có. Xem thêm ba lỗi hay gặp: cấu trúc thiếu cách nối (danh từ, tính từ đuôi な…), viết như thể mẫu là cách nói duy nhất, dạy suy ý chỉ từ một chữ hay đuôi câu. Bản dịch làm mờ đúng điểm đang giảng là `nen_xem`.

**3. Lưu ý thực tế có lạc đề không?** Lưu ý có liên quan và làm đổi cách nói hay cách làm trong chủ đề không; có bị viết thành phép tắc cứng không; có đang kể lại diễn biến tình huống thay vì nói điều ngoài đời không. Với mỗi lưu ý có nguồn: mở trang và kiểm **trang có xác nhận đúng câu trong bài không**, đối chiếu cả `supports_vi`. Kiểm `basis`: dữ kiện y tế, pháp lý cần nguồn `official` (cơ quan nhà nước, chính quyền, nhà vận hành, y tế công); tổ chức phi lợi nhuận là `organization`. Bài không có mục này thì xem chủ đề có điều gì thật sự cần lưu ý mà bị bỏ sót không.

**4. Mô tả tình huống có đúng không?** Mỗi tình huống: tên có khớp V10 không; có ghi "Nối tiếp tình huống …" khi V10 có `continues_from` không; câu Nhật chọn có phải câu then chốt của đúng tình huống đó không. Đặt mô tả cạnh hội thoại V11 và kiểm bốn điểm: **ai nói gì**; **thì của sự việc** (định làm, sẽ làm, đã làm); **điều kiện và phạm vi** (toàn bộ, từ tháng sau, khi đã xác nhận…); **mức chắc chắn** (có lẽ, dự định). Thêm sự việc hay trạng thái không có trong hội thoại cũng là lệch.

**5. Tổng kết và tính nhất quán.** Tổng kết chỉ gom những gì bài đã giảng bằng lời, không thêm mẫu hay ý mới, không nới điều kiện so với phần trên. Tên người, giờ giấc, địa điểm, quan hệ, cách xưng hô thống nhất trong cả bài; cùng một câu Nhật thì cùng bản dịch.

## Mức độ

- **`lech`**: phải sửa trước khi duyệt. Nội dung sai, mô tả trái với hội thoại, mẫu không xuất hiện hoặc ví dụ không minh họa mẫu, lưu ý sai hoặc thiếu nguồn bắt buộc, lấn sang chủ đề khác, tổng kết có ý không có trong bài.
- **`nen_xem`**: không sai, nhưng dễ gây hiểu nhầm. Ví dụ minh họa chưa rõ, bản dịch làm mờ đúng điểm đang giảng, mô tả hơi lệch sắc thái.
- **`ghi_chu`**: quan sát cho người duyệt, không cần sửa.

Không tính là phát hiện: sở thích văn phong, độ dài, việc người viết chọn một mẫu khác mà vẫn hợp lý. Dấu hiệu văn AI do `lecture.py check` cảnh báo, không lặp lại ở đây trừ khi nó làm sai nội dung.

`verdict` là `can_sua` khi có ít nhất một phát hiện `lech`, ngược lại là `dat`.

## Mẫu `review.json`

```json
{
  "code": "T-002",
  "skill": "kaiwa-topic-lecture-review",
  "reviewed_on": "2026-11-29",
  "reviewer": "tên công cụ / model",
  "independence": "khác phiên với người viết",
  "bai_giang_sha256": "sha256 của bai-giang.md lúc rà",
  "verdict": "dat",
  "checked": {
    "q1": "Đã so tổng quan với mục tiêu, 5 sự kiện, coverage_note.",
    "q2": "...",
    "q3": "...",
    "q4": "...",
    "q5": "..."
  },
  "findings": [
    {
      "id": "R01",
      "question": 2,
      "severity": "nen_xem",
      "line": 63,
      "excerpt": "đoạn ngắn chép đúng từ dòng đó",
      "issue_vi": "Lệch ở đâu.",
      "suggest_vi": "Gợi ý sửa."
    }
  ]
}
```

`checked` ghi ngắn mình đã kiểm gì cho từng câu hỏi, kể cả khi không có phát hiện. `review.py validate` lấy sha256 từ bài hiện tại để báo khi bài đã đổi sau lần rà.

## Sau khi rà

Người viết claim lại chủ đề `needs_fix`, sửa theo phát hiện, chạy `trace`, `check`, rồi `mark drafted`. Ở lượt rà kế tiếp, người rà mở lại các phát hiện cũ trước, rồi rà lướt phần còn lại; ghi `review.json` mới với sha256 của bản đã sửa. Lệnh `mark approved` tự cập nhật `status` trong `sources.json` thành `reviewed`.
