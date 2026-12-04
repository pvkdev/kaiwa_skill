# Review độc lập N3 2015-07 r5 → r6 · 2026-11-28

Chỉ đọc package staged và scan. R5 SHA-256 `559e287e56a57ccda52b01de9d0024179eb360a1adad19bff72facc30ff84896`; r6 SHA-256 `5acb6926afe7faa36fd28957f657aeb566faac6c7b7a4da751898bcf13426f94`. `review.status=draft`; tôi không sửa r6.

## Kết quả đối chiếu

- Validator trên `release-prep-r6` PASS. Generic `verify_capture.py` trên cùng root PASS: 74 lời giải nguồn, 74 câu viết, 296 lựa chọn và 8 bản ghi ngoại lệ scan trong `editorial/scan-correction-records.json`. SHA của HTML, hồ sơ kỳ chỉ viết, PDF scan và hai supplement đều khớp `sources[]`.
- R5→r6 giữ nguyên 74 UUID câu, toàn bộ `correctChoiceId`, prompt JA, lời giải HTML và 9 owner sentencePairs. Không có `vi:null`; JA/VI toàn đoạn bằng chính các hàng JAVI ghép theo thứ tự.
- q60 UUID `2f565f70-35bd-5f0d-9b58-c6b53dd25524`, media `76ac5922-d4f3-5167-bfbe-de3694982a18`: đã sửa row 5 `花村`/Hanamura, row 6 `経営学`/quản trị kinh doanh, lựa chọn a `内容`/nội dung. Khớp trang PDF 8; khóa c và lý do chọn c vẫn đúng.
- q61 UUID `328c5614-082d-59fa-a035-cf146b8094c4`, media `a8e36cd6-6f69-5ca6-8380-6f58022531a6`: đã sửa row 1 `交差点`/ngã tư, khớp PDF 8; khóa a phù hợp việc người viết hiểu rằng đèn xanh được kéo dài, mình không đi nhanh hơn.
- q68 UUID `cadd96a5-ad27-5026-9830-373676f5121b`, media `44541a15-f8a1-57d3-a14d-64106ab6df66`: passage row 5 và lựa chọn c/d đã sửa `雲の上`, khớp PDF 10–11; VI vẫn nói “trên mây”, khóa d dựa sức gió trên cao không mạnh.
- q49/q53 và hai ghi chú đính chính lời giải nguồn q52/q65 giữ từ r5, không bị hồi quy. Hai `SOURCE_EXPLANATION_CONFLICT` vẫn ghi minh bạch vì raw explanation của HTML có thứ tự mảnh sai ở q52 và diễn giải `10本以上` quá mạnh ở q65; `grammarNotes`/`vocabNotes` riêng cho người học đã sửa đúng.

## Kết luận

Các lỗi JA/VI theo scan trong biên bản r5 **đã đóng ở dữ liệu r6**; không phát hiện lệch khóa hay lỗi mới trong delta đã rà. Từ góc độ nội dung, r6 đủ để tiếp tục nghiệm thu bản chỉ viết nếu giao diện sau nộp bài hiển thị hai ghi chú q52/q65 rõ ràng cùng lời giải nguồn, và người rà toàn đề chấp nhận cách giữ raw explanation. Review độc lập này không thay cho vòng UI/tooltip toàn 74 câu; chưa ghi `approved` hoặc release receipt.
