# Việc chủ kho JLPT cần làm

Cập nhật ngày 29/11/2026 cho kho local. Bản bàn giao gồm 110 đề đủ hai phần và hai đề có phạm vi riêng theo xác nhận của chủ kho. Danh sách dưới đây thay cho báo cáo pilot ban đầu.

**Có thể nhập trong admin Harumi.** Mở Thư viện đề JLPT → Nhập thư mục đề, tại `/admin/jlpt-exams/import` bấm **Chọn thư mục**, rồi chọn chính [thư mục publish-ready](../publish-ready/) chứa `catalog.json`. Catalog hiện gồm 112 kỳ đã duyệt với 11.123 câu. [Danh sách release và bằng chứng](RELEASE_PREP_2026-11-28.md).

Frontend dev trên máy này đã trỏ cache media tới ổ D. Gói nhập hiện tại chỉ upload 379 ảnh. Audio phát trực tiếp từ CDN qua enclosure của từng tập Spotify. [Cách chuẩn bị cache media](../MIGRATION.md#cache-media-trên-máy-dev).

## Audio Spotify đã hoàn tất

111/111 tập có SHA-256 của toàn bộ enclosure trùng với master local, bao gồm **N2 tháng 7/2023 dài 38:00** có câu nghe 27. N3 tháng 7/2015 chỉ có phần viết theo bộ nguồn. Chủ kho đã hoàn tất phần audio cho 112 kỳ trong chỉ mục. [Đối chiếu từng tập](../work/evidence/batch/spotify-master-verification.json) · [Sổ audio](../JLPT_AUDIO.xlsx).

## Hai kỳ có phạm vi riêng

Chủ kho xác nhận ngày 29/11/2026: **N1 tháng 7/2026** gồm 30 câu Nghe hiểu; **N3 tháng 7/2015** gồm 74 câu thuộc phần viết. Cả hai đã có nguồn cho toàn bộ phạm vi đã chọn. [N1 07/2026](../N1/2607/KIEM_TRA.md) · [N3 07/2015](../N3/1507/KIEM_TRA.md).

## Các yêu cầu bổ sung nguồn đã giải quyết

Đã đối chiếu hai mục từng nhờ chủ kho tìm bản giấy. N2 tháng 12/2020 giữ nguyên dòng 80サイズ theo bản đề và khóa câu 71–72. N2 tháng 7/2022 giữ câu 48 theo VNJPClub, khớp bản chép độc lập. Hiện cả hai mục đều không cần chủ kho gửi thêm nguồn. [Bảng phí N2 12/2020](../work/evidence/batch/N2/2020-12/source-check/editorial-source-disposition.json) · [Câu 48 N2 07/2022](../work/evidence/batch/N2/2022-07/source-check/editorial-source-disposition.json).

N3 tháng 7/2025, Ngữ pháp 問17 (câu viết 52) đã tìm được trang 8 của bản dựng độc lập. Ảnh ghi rõ phương án 2 là **作り方は**, trùng các bản chép đối chiếu. Chủ kho đã đủ nguồn cho câu này. [Ảnh đối chiếu](../work/evidence/batch/N3/2025-07/source-check/tiengnhatcoban-202507-p8-q17.png).

## Những mục đã tìm được tư liệu

N4 tháng 12/2025 câu nghe 7 đã có đủ bốn hình gốc. Ô 3 là bỏ đá vào nước, ô 4 là đập trứng vào bát. Đã thay ảnh trong gói; đáp án 4 khớp với câu nghe. [Bản trình chiếu, phút 8:35](https://www.youtube.com/watch?v=nK4BkTTzAyw&t=515s) · [Ảnh đối chiếu](../work/evidence/batch/N4/2025-12/source-check/q7-frame.png).

N1 tháng 12/2018 câu 46 đã chốt theo HTML và scan trang 10. Cả hai khớp nguyên văn, đoạn đọc đủ căn cứ chọn đáp án 3. [Ảnh trang đã đối chiếu](../work/evidence/batch/N1/2018-12/source-check/jpnihon-q46.jpg).

N2 tháng 12/2019, poster câu 71–72: hai bản trích xuất từ bản in thống nhất thời gian thu dọn tác phẩm là **ngày 4/11, 17:15–19:00**, khớp nội dung trong gói. Chủ kho có thể bỏ yêu cầu chụp dòng cuối. N2 tháng 12/2022, bản in trang 14 cũng xác nhận dấu chấm giữa hai câu ở đoạn dùng chung câu 65–66. [Đối chiếu lịch thu dọn](../work/evidence/batch/N2/2019-12/source-check/independent-extract-b7f67b1a6068.json) · [Đối chiếu dấu câu](../work/evidence/batch/N2/2022-12/source-check/p14-punctuation-proof.json).

N3 tháng 12/2018 câu nghe số 8 đã có script in trang 7 ghi rõ **赤い旅館**. N2 tháng 12/2021 có trang 15 để dịch câu cuối về dịch vụ giao hàng. N2 tháng 12/2022 có trang 1 xác nhận câu số 6 dùng phủ định **よくがない**. Đội dữ liệu đã có bằng chứng cho các câu này. [Script N3 12/2018](../work/evidence/batch/N3/2018-12/source-check/Dap-anScript-N3-12-2018.pdf) · [Đề N2 12/2021](../work/evidence/batch/N2/2021-12/source-check/De-N2-T12-2021.pdf) · [Đề N2 12/2022](../work/evidence/batch/N2/2022-12/source-check/N2-T12-2022-Ban-hoan-thien.pdf).


Đã khôi phục khóa chấm cho N4 tháng 7/2014 câu nghe 6, N3 tháng 12/2018 câu viết 51 và N3 tháng 12/2025 câu viết 28. Các trang đối chứng N4 tháng 12/2012, 7/2013, 12/2018, 12/2021 và 7/2024 đã nằm trong kho. Bản scan N2 tháng 12/2014 và 7/2016 xác nhận cả hai câu viết số 29. N3 tháng 12/2024 đã đối chiếu từ vựng câu 9 và 13, chỉ dẫn Ngữ pháp cùng poster. Hai câu nghe N2 số 31 ở tháng 7 và 12/2010 đã có STT từ master. Riêng N3 tháng 12/2025, scan trang 8 và 13–14 đã xác định được chữ và số câu ở các vị trí từng yêu cầu chủ kho bổ sung.

[Tiến độ biên tập và điều kiện phát hành](RELEASE_PREP_2026-11-28.md) · [Danh sách gói thử theo kỳ và SHA](../work/evidence/batch/release-prep-index.json) · [Lỗi nội dung và vị trí nguồn](../work/evidence/batch/editorial-content-issues.json).

## Đối chiếu cảnh báo còn lưu trong gói đã duyệt

Ở lượt quét `packages/*/*/package.json` ngày 29/11/2026, có 41 warning thuộc 19 mã. Phần lớn là ghi chú về lỗi in, hiệu đính hoặc khác biệt nguồn đã có đối chứng; không phải yêu cầu chủ kho gửi thêm giấy, ảnh hay audio. Giữ nguyên các package và chữ ký release.

- **N2 12/2019 · `SUPPLEMENT_POSTER_REVIEW`:** yêu cầu chụp thêm dòng cuối poster đã được giải quyết. Hai bản trích xuất từ bản in cùng ghi thu dọn tác phẩm **4/11, 17:15–19:00**, đúng nội dung canonical; cờ tồn lưu là lịch sử review. [Đối chứng 1](../work/evidence/batch/N2/2019-12/source-check/independent-extract-b7f67b1a6068.json) · [Đối chứng 2](../work/evidence/batch/N2/2019-12/source-check/independent-extract-2001c2e6ec0b.json).
- **N3 12/2018 · `APP_TRANSLATION_PREVIEW_PENDING`:** đã kiểm luồng Harumi dev thật trên canonical r15 SHA `09c73b7745f1…`: chọn thư mục, preview, import vào PostgreSQL test cách ly, mở đề, nộp phần viết rồi phần nghe, chuyển tới câu Đọc 59 và mở dịch prompt, JA, VI, JAVI. Có 5 vị trí chạm song ngữ; tooltip đầu hiện câu Việt đúng. Probe toàn gói trước đó đạt 102/102 câu và 432/432 hàng tooltip. Cờ còn trong package chỉ là lịch sử; không cần chủ kho thao tác thêm. [Biên bản runtime và SHA ảnh](../work/evidence/batch/ui-runtime-fixture-n3-2018-2024/runtime-verification.json) · [Ảnh JAVI 2018](../work/evidence/batch/ui-runtime-fixture-n3-2018-2024/browser-review-2018-12-javi.png) · [Probe toàn câu](../work/evidence/batch/N3/2018-12/question-browser-574da4faad16.json).
- **N3 12/2024 · `HARUMI_SUMMARY_RUNTIME_PENDING`:** cùng luồng Harumi dev thật đạt trên canonical r12 SHA `bd009d1c696e…`; câu Đọc 58 mở dịch prompt, JA, VI, JAVI, có 11 vị trí chạm song ngữ và tooltip Việt đúng. Probe toàn gói trước đó đạt 101/101 câu và 422/422 hàng tooltip. Cờ còn trong package chỉ là lịch sử; không cần chủ kho thao tác thêm. [Biên bản runtime và SHA ảnh](../work/evidence/batch/ui-runtime-fixture-n3-2018-2024/runtime-verification.json) · [Ảnh JAVI 2024](../work/evidence/batch/ui-runtime-fixture-n3-2018-2024/browser-review-2024-12-javi.png) · [Probe toàn câu](../work/evidence/batch/N3/2024-12/question-browser-6b19739b39be.json).
