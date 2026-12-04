# Rà độc lập N5 2025-12 r3

- Người rà: team-N5 (đang làm kỳ 2025-07); chỉ đọc package, raw và asset; không sửa package.
- Package: `r3/packages/N5/2025-12/package.json`; packageId `fdb93bbd-3116-5d6b-9914-334365b49731`, revision 3, SHA-256 bytes `5e4e3d5db6387e7406ac7c7737099fcf90d7ebdc9cf372a5427535f07956b736`. Kết luận chỉ áp dụng đúng SHA này.
- Nguồn gốc: HTML viết `b88bb628c0352034a2664a13f3799a7f7d51f90ff6ef607c6fb756495c0cd749`, HTML nghe `abcfa8a27f5a3aebfc409ce2f04df4c17d0ba4fee7ab677e6fbb5180f7444e5b`, master `52230b735c01805adf32166aa4e39adbb6f62d09176e2d29744921983ade9e09`. 5 source records và 15 asset trong `r3/` tồn tại, SHA bytes khớp khai báo.

## Đã kiểm độc lập

1. Chạy `verify_capture.py` với `--root work/evidence/batch/N5/2025-12/r3`: PASS 67 lời giải nguồn, 43 câu viết, 257 lựa chọn, 14 ảnh câu nghe, 24 script Nhật và 24 câu nghe. `validate_package.py` trên cùng root PASS draft. So r2-source với r3: giữ thứ tự và UUID của 14 mondai, 35 block, 67 câu, 5 media; packageId, phần viết, khóa, chữ Nhật lựa chọn, script Nhật, assets, master, các cue và answers không đổi.
2. Đối chiếu cả 47 hàng script nhiều câu trong `listening-edits.vi.json` với JA và bản Việt r2-source: mọi hàng có cùng số đơn vị JA/VI, đúng thứ tự và nghĩa theo câu; r3 giữ nguyên toàn bộ chữ Nhật khi tách. 24 script có 193 cặp JA–VI, không còn hàng nhiều câu hoặc `vi:null`. Các lượt nói có prefix tương ứng Nhật/Việt; kiểm 52 prefix có nhãn, không có trường hợp chỉ một bên mang nhãn. Markdown in đậm đúng prefix Việt, không in đậm lời thoại. Những chỗ diễn đạt đã chỉnh (như q6 row 2, q9 row 3, q10 row 3–6, q13 row 3) có căn cứ từ nguyên văn Nhật.
3. Đối chiếu 16 lựa chọn được thêm bản Việt ở `#q-1`, `#q-2`, `#q-11`, `#q-13`: thứ Hai/thứ Ba và giờ; cửa số 1–4; tuổi 10/15/20/25; ngày 28–31/5 đều đúng chữ Nhật theo thứ tự. Khóa vẫn lần lượt d/d/a/c; nội dung script hỗ trợ bốn khóa này.
4. Đọc `#q-43`/media UUID `d7cba57b-0916-55f8-bfce-7b5256ea3350`: bảng 4 cột × 4 hàng có JA/VI theo từng hàng, giá/đợt giảm giá và ghi chú tất thứ Tư/thứ Bảy. Câu hỏi UUID `18e1d4d8-0550-5022-b7fe-34497bbaa244`, lựa chọn c (ngày 5 hoặc 12) khớp đồng thời hai điều kiện áo sơ mi và tất. Bảng, đoạn JA và bản Việt trong package không bị rơi như r1.
5. `alignment-r3.json` neo đúng package SHA trên, 28 hàng (4 mondai, 24 câu), cả 24 câu có script và `needs` tự động rỗng. Đây chỉ là kiểm cấu trúc và mốc nguồn.

## Chưa xác nhận / quyết định

- Chưa nghe master thực tế hoặc đầu/cuối từng cue: công cụ audio mẫu trả `you do not support audio input`. Không đánh dấu cue hay master đã nghe xác nhận.
- Chưa mở preview JA/VI/JAVI trong Harumi; chưa kiểm hiển thị bảng, ảnh hoặc thời điểm hiện lời giải bằng trình duyệt. Asset ảnh đã kiểm hash và ánh xạ nguồn, chưa xem trực quan từng ảnh.
- Chưa rà nghĩa độc lập toàn bộ 67 lời giải và mọi dòng dịch viết/đọc; phần trên chỉ nêu phạm vi câu đã đọc. Annotation của tác giả còn `reviewStatus=pending`.
- Ba issue hiện còn trong package: `CHECK_MASTER_ALIGNMENT`, `EDITORIAL_REVIEW`, `COVERAGE_rssUrl`. RSS inventory ghi chưa thấy enclosure N5 2025-12. Gói đạt kiểm tĩnh cho preview dev ở trạng thái **draft**, chưa đủ điều kiện release hoặc biên nhận approved.
