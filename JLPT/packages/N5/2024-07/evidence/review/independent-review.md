# Rà độc lập N5 2024-07 r3

- Reviewer: team-N5 làm kỳ 2025-07, chỉ đọc package và nguồn. Kết luận ghim đúng `r3/packages/N5/2024-07/package.json`, packageId `2f5ef1a9-2c43-551f-b344-f6b48d01614e`, revision 3, SHA-256 bytes `68b699a4157977918c1ad284669c749a63dfd901e4e8c98f3b8cd0474302d791`. Không sửa package.
- Snapshot raw: HTML viết `303514d963d56787ecb55b3382422c496e82c3f4c6483f42a2a99ae7dd641f05`, HTML nghe `a119e8af41f0a1cc18b0904ce774c6b83cc71b7ae358f975637521d667c7fb2e`, MP3 tổng `0e481b515be1040f48f6dec019875a47cbc2017e1e9ccd804eeb334c64e22214`.

## Kết quả đã kiểm

1. Cả 3 source records và 13 asset của r3 tồn tại, SHA bytes khớp package. `verify_capture.py --root r3` PASS: 67 lời giải nguồn, 43 câu viết, 257 lựa chọn, 12 ảnh câu, 24 script Nhật và 24 câu nghe. `validate_package.py --root r3` PASS draft.
2. So r2-source → r3 giữ nguyên danh tính/thứ tự 14 mondai, 35 block, 67 câu và 5 media; `packageId`, `exam`, `structure`, `masterAudio`, 13 assets, `annotations.nodes/answers/audioSegments/grammarRefs`, mọi khóa và chữ Nhật lựa chọn đều giữ nguyên. Không thấy câu/nhóm/cue bị thay hoặc mất khi biên tập.
3. Đối chiếu 55 hàng script nhiều câu từ r2 với bản r3 theo từng `#q-N` và hàng: chữ Nhật của 24 script giữ đầy đủ và cùng thứ tự; từng đơn vị Việt đi theo nghĩa câu Nhật, kể cả giờ/tiền/số lượng, câu phủ định, lời hỏi nhắc và 5 câu tình huống q14–18. Script đi từ 130 lên 196 cặp JA–VI, không có `vi:null` và không còn hàng JA nhiều câu. Kiểm 53 prefix lượt nói `男/女` đối ứng `**Nam**/**Nữ**`; không thấy prefix thiếu một bên hoặc in đậm cả lời thoại. Hai hàng cần chia lại nghĩa đặc biệt (`#q-5` row 3; `#q-14` row 1) khớp nguyên văn Nhật.
4. Passage ngữ pháp UUID `67cfdb8a-a8f8-53b7-a1a4-2997747db7b8`: bản JA vẫn giữ ô `(14)`–`(17)`. Dịch VI đã điền theo bốn khóa nguồn c/b/d/a: `の` → rạp mới gần ga; `行きたいです` → muốn đến lần nữa; `それから` → sau đó; `かんたんでした` → món canh đơn giản. Đây là bản nghĩa sau nộp bài; không thay chữ Nhật đề.
5. Passage đọc q41–42 UUID `07a5c9b3-14ad-58e3-af74-9eac19b8cc02`: câu trích dẫn về hoa trên núi được tách thành hai cặp, không mất chữ Nhật, nghĩa Việt và quy chiếu người nói vẫn liên tục.
6. Q43: nguồn HTML trong block có bốn bảng, mỗi bảng 4 hàng × 2 cột; r3 giữ đủ bốn bảng trong media UUID `766eca69-d034-5288-a885-c27d2d6a0f30`, 24 cặp JA–VI gồm tiêu đề, bảng, cửa hàng và số điện thoại. Đối chiếu từng cửa hàng/ngày/hàng/giá: trứng ở cửa hàng ② ngày 14, táo ở cửa hàng ④ ngày 13; khóa a và lời giải của câu UUID `9d4b0830-0666-5cbb-94d8-9a8e2739f226` đúng cả hai điều kiện.
7. `alignment-r3.json` neo đúng SHA r3, 28 hàng (4 mondai, 24 câu), 24 script hiện diện, `needs` tự động rỗng. Bundle preview dev trong checkpoint có cùng SHA package r3.

## Giới hạn và quyết định

- Chưa nghe master hoặc xác nhận biên đầu/cuối từng cue; công cụ audio mẫu trong phiên làm việc trả `you do not support audio input`. Không ghi cue/master là đã nghe.
- Chưa mở preview Harumi JA/VI/JAVI; chưa xem trực quan 12 ảnh câu. Asset ảnh đã đối chiếu hash/locator, chưa xác nhận ngữ nghĩa từng ảnh.
- Chưa tự giải độc lập toàn bộ 67 câu và 67 lời giải; `verify_capture` xác nhận lời giải đã chép từ nguồn, còn reviewStatus của trường biên tập vẫn pending. Phạm vi ý nghĩa đã đọc là 55 hàng tách, bốn ô passage, câu quote và toàn bộ bảng/câu q43.
- Ba issue còn trong package: `CHECK_MASTER_ALIGNMENT`, `EDITORIAL_REVIEW`, `COVERAGE_rssUrl`. Đạt kiểm tĩnh cho **preview dev draft** ở đúng SHA trên; chưa đủ điều kiện release hoặc approved.
