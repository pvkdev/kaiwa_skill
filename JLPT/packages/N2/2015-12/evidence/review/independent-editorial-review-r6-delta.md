# Review độc lập N2 2015-12 r5 → r6 · 2026-11-28

Chỉ đọc hai package staged. SHA-256 r5 `43d18da28283abfbdb6a34d04b14938027f58812108a177aa14b60e6dc258c6f`; r6 `239c7a65ad77a311ffe2d1408bf1e46145725a65227e8f3818863d82593e528d`. Diff cấu trúc có 21 leaf: 13 hàng `sentencePairs.vi`, 5 `scriptViMd`, một `vocabNotes` và revision; không đổi UUID, JA, khóa, mốc âm thanh hay lời giải HTML. Checkpoint r6 ghi validator draft, generic `verify_capture.py` và exact-byte scoped verifier đều PASS; tôi chưa nghe master hoặc chạy UI.

## Trạng thái bốn phát hiện r5

1. **13 dấu `。` trong VI: đã đóng.** Cả 13 hàng nêu trong `independent-review-response.json` đã đổi sang dấu chấm Việt. Các `scriptViMd` tương ứng cũng sửa, gồm UUID `a3a5ced6-14fe-5549-99e8-51799915898a`, `4756b332-cbc2-5b80-9312-be12b7bb508a`, `1c18b51e-23f2-5d14-aef4-3c2912db8e80`, `1aa91312-c072-5511-be40-d126d5f1ac4e`.
2. **Nghe #q-9, UUID `db195e3d-0a43-5884-8b61-886e07962efc`: đã xử lý cho người học.** `vocabNotes` mới nói rõ script chỉ có `この町での役目は果たしたと考えています` và diễn giải “rác giảm/không cần dọn nữa” là suy luận chọn đáp án b. Raw/source explanation và khóa b vẫn nguyên. Không coi ghi chú là chứng cứ đã nghe master.
3. **JAVI `このチームは。`, media UUID `d34461a9-8a23-50ce-88a3-6a10ac8c1c76`: cải thiện nhưng chưa đóng hoàn toàn về câu ghép.** Hàng 10 VI nay là “Đội bóng này có đủ những cầu thủ như thế.” thay “Ở đội này.”; khi chạm riêng hàng 10, nghĩa đã đủ. Tuy nhiên hàng 9 VI vẫn “Có đầy đủ những cầu thủ như vậy đấy.” nên hai hàng liên tiếp lặp ý, còn JA là một câu đảo chủ ngữ tách thành hai hàng `そういう選手がそろってますよ。` / `このチームは。`. Có thể chấp nhận tooltip lặp để tự đứng vững; nên xem trên JAVI thật trước khi gỡ hẳn finding trình bày này.
4. **88 `choices[].textVi` ngữ pháp: giữ theo quyết định biên tập, không được điền ở r6.** `independent-review-response.json` ghi chính sách theo 問題7 (48 lựa chọn ngữ pháp), 問題8 (20 mảnh xếp câu), 問題9 (20 biến thể trong passage). Tôi đồng ý rằng dịch rời các hình thái/mảnh câu có thể làm sai bài. Ghi rõ fallback JA có chủ ý khi đánh giá UI; nếu giao diện đặt kỳ vọng tất cả lựa chọn có VI thì vẫn là điểm cần xác nhận trên app, không tính là đã sửa dữ liệu.

Review issues còn `CHECK_MASTER_ALIGNMENT`, `SHARED_QUESTION_CUE_AUDITION` và `EDITORIAL_REVIEW`. R6 chưa đủ chứng cứ để gọi là đã nghe từng cue hay đã duyệt phát hành.
