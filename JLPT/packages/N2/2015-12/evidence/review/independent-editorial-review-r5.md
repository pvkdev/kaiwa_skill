# Review độc lập N2 2015-12 r5 · 2026-11-28

## Phạm vi và chứng cứ

- Chỉ đọc `release-prep-r5/stage/packages/N2/2015-12/package.json`, SHA-256 `43d18da28283abfbdb6a34d04b14938027f58812108a177aa14b60e6dc258c6f`, bản HTML/script và các supplement cùng author root. Không sửa package N2.
- Chạy độc lập `validate_package.py --root release-prep-r5/stage`: PASS draft; `verify_capture.py`: PASS (107 source explanations, 75 written, 416 choices, 31 source scripts, 32 listening; 0 question images).
- 107 câu (75 viết, 32 nghe), 107/107 `correctChoiceId` trỏ tới một lựa chọn trong câu. 12 passage, 43 node JA–VI/JAVI có 527 sentence pairs. Kiểm lại mã câu, khóa, giải thích hiển thị và quy tắc câu hỏi trong các đoạn đọc, 5 nhóm ngữ pháp và phần nghe bằng nội dung package. Không coi kiểm văn bản là nghe master hay xem app thật.

## Điểm cần sửa hoặc quyết định biên tập

1. **P2 · VI/JAVI lựa chọn ngữ pháp còn trống trên toàn bộ 22 câu.** Cả 88 `choices[].textVi` của `bunpou` 問題7–9 vắng mặt, dù prompt VI và giải thích VI có sẵn. Ví dụ UUID `c75e410c-5c0f-5648-820e-95fa839adfa6` (`おきに/ぶりに/うちに/たびに`), `7522b3ae-0916-566f-a7cf-b321bbe65021` (bốn mảnh xếp câu) và `c95ce999-9344-54e8-990f-51c11d9eafae` (bốn đáp án trong đoạn 50–54). Khi app hiện VI cho lựa chọn, cần kiểm fallback JA có chủ ý hay điền dịch theo ngữ cảnh. Các `textVi` trống ở `mojigoi` 問題1–5 là 108 mục đọc/kanji đơn lẻ; ở nghe 問題3–5 là 64 nhãn số `1`–`4`, nên không gộp các trường này với 88 mảnh ngữ pháp cần biên tập.
2. **P2 · Lời giải nghe #q-9 suy diễn mạnh hơn script.** UUID `db195e3d-0a43-5884-8b61-886e07962efc`, khóa b. Script Nhật chỉ nói `この町での役目は果たしたと考えています`; không nói trực tiếp `ごみが減って` hay `掃除の必要がなくなった`. Đáp án b là diễn giải hợp lý trong bốn lựa chọn, nhưng lời giải hiện khẳng định “rác đã giảm và không cần dọn nữa” như dữ kiện được nói ra. Nên sửa câu giải thích thành suy ra từ “đã hoàn thành vai trò tại thị trấn này”, giữ nguyên khóa và lời giải HTML raw.
3. **P3 · Một cặp JAVI đọc rời thành mảnh câu.** Media UUID `d34461a9-8a23-50ce-88a3-6a10ac8c1c76`, hàng r5 số 7: JA tách `そういう選手がそろってますよ。` / `このチームは。`, VI hiển thị `Có đầy đủ những cầu thủ như vậy đấy.` / `Ở đội này.`. Nghĩa toàn đoạn đúng, nhưng hàng thứ hai là mảnh phụ sau dấu chấm khi học viên chạm theo câu. Rà lại cách ghép/diễn đạt tại UI JAVI, không đổi JA nguồn tùy tiện.
4. **P3 · Dấu câu Nhật lọt vào 13 hàng VI.** Ví dụ media UUID `a3a5ced6-14fe-5549-99e8-51799915898a` các hàng `Nam: Vâng。`, `Nam: Vâng, ngay。`; UUID `1c18b51e-23f2-5d14-aef4-3c2912db8e80` và `1aa91312-c072-5511-be40-d126d5f1ac4e` cũng có `。` ở VI. Đây là lỗi hiển thị nhỏ trong JAVI; có thể thay bằng dấu chấm Việt khi biên tập, giữ JA và mốc.

## Vùng đã đối chiếu không thấy lệch khóa

- Bảng bảo tàng ở đọc 問題14, media UUID `5144d563-ca91-53dc-8947-41bc43afbd5e`: bảng JA/VI giữ cùng hai cột, các mốc A 11:45–12:45 không chờ và D 10:15–10:45 + 2 giờ chờ đều cho phép mang sản phẩm về trước 13:00. Vì vậy UUID `26394749-984f-53c2-888a-95a776e0b2ec` khóa d (A và D) phù hợp. Với yêu cầu “ngày mai, không phải đồ dùng ăn uống”, B không cần đặt trước và là mặt dây chuyền; UUID `c753c312-ba70-57ed-b4f1-76181ad5af65` khóa b phù hợp.
- Shared cue nghe #q-31/#q-32: cùng block media UUID `e1a50f5c-272d-5fa3-ad93-18ac3463a42e`, shared segment 2,626,210–2,787,920 ms; cue hỏi riêng 2,762,030–2,768,030 ms cho UUID `aa2d4391-9d4a-5bb9-bd0a-4b0d620326b6` (khóa d) và 2,781,710–2,787,690 ms cho UUID `43a133e2-07d9-52db-9a2f-8a12ee8e1d61` (khóa b). Hai cue nằm trong shared segment, không chồng nhau; script/giải thích ủng hộ hai khóa. Biên âm thực tế của từng cue vẫn chờ nghe master như review issue hiện có.
- Năm câu xếp câu ngữ pháp 問題8: vị trí ★ và khóa khớp thứ tự câu hoàn chỉnh trong lời giải; không thấy key đảo. Các placeholder `[50]`–`[54]` ở 問題9 có passage VI để đọc ngữ cảnh dù `prompt.textVi` rỗng theo cấu trúc placeholder.

## Giới hạn

Chưa nghe audio, chưa chạy UI Harumi hoặc nhập thử; không tự gỡ `CHECK_MASTER_ALIGNMENT`, `SHARED_QUESTION_CUE_AUDITION` hay duyệt release. Các điểm trên là review văn bản và cấu trúc của đúng package SHA r5.
