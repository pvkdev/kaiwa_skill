# Review độc lập N5 2013-07 · revision 3

- Reviewer: team-N5 middle, 28/11/2026. Chỉ đọc package, raw, r2-source và phụ lục biên tập; không sửa package.
- Package đã rà: `r3/packages/N5/2013-07/package.json`, packageId `39dfafc9-7073-5eac-b9e9-560bc71b4262`, revision 3, SHA-256 bytes `acb7265b2785ebc15e34035784aa2b9a30bbb6bb237a177668353abdd6cb99b2`. Base r2-source SHA-256 `8584342e77fc366a3ad683158b161328bc21777f97bb70e319b14c7e037a0f44`. Review này chỉ áp dụng đúng bytes r3, không kế thừa cho r4.

## Bảng q-67

- Mở raw viết `N5/1307/Thi thử JLPT N5 bằng đề thi các năm ｜ VNJPCLUB (28_11_2026 17：55：22).html` SHA-256 `a4d13b440c7bc4ad757f44a2b713cb5657a3361fbb8d7d9e4983d72194e6a775`, block `#q-67` và `vnjp-dokkai-thongtindich`. Một bảng nguồn có ba cột (`旅行`, `行き方`, `日・料金`), bốn tuyến ①–④. `passage.jaMd` q-67 bằng đúng `passage_markdown` từ DOM; 7 cặp JA–VI gồm hai dòng đầu, tiêu đề bảng và bốn hàng tuyến. Số ngày, phương tiện, tên địa điểm, giá 15.000/23.000/28.000/18.000 yên và thứ trong bản Việt khớp hàng Nhật.
- Q-67 hỏi Phon nghỉ hai ngày và muốn đi biển. ③ đi biển nhưng 21–24/8 (bốn ngày); ④ đi biển 21–22/8 (hai ngày). DOM đánh `.choice-correct` tại lựa chọn 4, `.result-line` ghi đáp án đúng 4; package khóa `d`, lời giải nguồn nói cùng kết luận. Không thấy xung đột ở câu này.

## Script và lựa chọn nghe đã đổi ở r3

- Phụ lục `r3/editorial/script-and-choices.vi.json` SHA-256 `b11aef625ed06245204ebad8e11329f5ce4887794b94d4fcfbac36e1a26f18da` ghim đúng base revision/SHA và HTML nghe SHA-256 `66eef2ade5c36322f975b1a3af1efdea01e68aac6c01e561f46862be43a28cb8`.
- Đối chiếu toàn bộ 46 hàng nguồn được tách tại 18 câu: `original` trùng từng hàng r2-source; 46 mảng `split` xuất hiện nguyên thứ tự ở r3; nối JA các hàng con khôi phục đúng chữ Nhật cũ. Đọc lại 9 hàng chỉnh tay và 37 hàng tách theo dấu câu: nghĩa Việt đi đúng từng câu, không bỏ thông tin số/ngày/giờ, phủ định, đích đến hay vai nói. Toàn 24 script giữ JA gốc, `scriptViMd` bằng các cặp VI theo thứ tự; không có `vi:null`, nhãn Nam/Nữ mở đầu lượt đều in đậm. `annotations.fields` thêm 18 pointer script, trỏ phụ lục đúng SHA nguồn và trạng thái `pending`.
- Rà 24 lựa chọn được dịch ở 6 câu nghe: `#q-1` bốn địa điểm (khách sạn/công viên/trường/ga); `#q-7` xe buýt số 1–4; `#q-8` anh/chị/bố/mẹ; `#q-9` thứ hai–năm; `#q-10` lối vào/bếp/nhà vệ sinh/vườn; `#q-11` tầng 1/2/8/10. Chữ Nhật và thứ tự lựa chọn giữ nguyên r2-source; nghĩa Việt phù hợp ngữ cảnh script; khóa vẫn lần lượt `d/b/c/a/d/c`. Có 24 pointer `/choices/*/textVi` mới, provenance trỏ phụ lục và HTML nghe đúng SHA.
- Sau khi bỏ riêng revision, phụ lục nguồn/field, cặp dịch/script Việt và 24 `textVi` mới, cây cấu trúc r3 bằng r2-source: UUID mondai, block, câu, media, chữ Nhật, khóa, ảnh, lời giải, cue và master không đổi.

## Lệnh và giới hạn

- Chạy lại `tools/verify_capture.py` trên r3 với `--root r3`: PASS, 91 lời giải nguồn, 67 câu viết, 24 câu nghe, 353 choice texts, 11 ảnh, 24 script. Validator draft PASS trên cùng root. SHA đúng cho 4/4 source và 12/12 asset. `alignment-review-r3.json` ghim package SHA r3, 28 hàng, `needs` rỗng.
- Kết luận trong phạm vi được giao: **PASS review độc lập q-67, 46 hàng script tách và 24 lựa chọn dịch ở revision 3**. Chưa nghe đầu/cuối từng cue hoặc mở 11 ảnh trực quan; chưa xem JA/VI/JAVI trong Harumi. Feed RSS chưa có enclosure đúng master. Các mục này cùng `EDITORIAL_REVIEW` còn mở nên package vẫn `draft`, không cấp release. Root sẽ rà riêng phần Việt passage ở revision tiếp theo; review này không xác nhận diff đó.
