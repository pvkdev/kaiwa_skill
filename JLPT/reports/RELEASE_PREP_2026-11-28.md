# Rà dữ liệu JLPT trước khi phát hành

Đợt rà ngày 28–29/11/2026 gồm 112 kỳ. N1 có 32 kỳ, N2 có 31, N3 có 30, N4 có 12 và N5 có 7. Kho có 222 HTML và 111 master nghe. Các gói thử nằm trong thư mục riêng theo level, kỳ, revision và SHA. Chọn thư mục chứa `catalog.json` để thử import.

- [Chỉ mục chọn đúng bản từng kỳ](../work/evidence/batch/release-prep-index.json)
- [Thư mục bundle riêng từng kỳ](../work/evidence/batch/preview-latest/)
- [Chỉ mục thư mục nhập một lượt cả 112 kỳ trên dev](../work/evidence/batch/preview-all-current.json) · [Kết quả kiểm cả catalog trong cùng một lần import](../work/evidence/batch/harumi-batch-import-result.json)
- [Việc cần chủ kho chuẩn bị](VIEC_CHU_KHO_SAU_BATCH.md)

## Bundle đã nhập thử đủ 112 kỳ

Có thể chọn trực tiếp [thư mục kiểm thử đồng bộ 112 kỳ](../work/evidence/batch/preview-all/5216b1cdf2f41948/) ở trang nhập đề admin trên local. Frontend đọc 603 tệp, chấm cả 11.123 câu trong ba trường hợp đúng, sai, bỏ trống. Backend nhập và đọc lại toàn bộ catalog cùng SHA trên PostgreSQL 18. Thư mục giữ cả các gói đang biên tập với trạng thái tương ứng. [Biên bản PostgreSQL](../work/evidence/batch/postgres-roundtrip-5216b1cdf2f4.json).

## Kết quả và giới hạn

Có **11.123 câu**, tất cả có khóa và nội dung lời giải. Phần nghe có 3.371 câu với script tiếng Nhật và 536 mondai. Chủ kho xác nhận N3 tháng 7/2015 gồm riêng 74 câu phần viết, còn N1 tháng 7/2026 gồm riêng 30 câu nghe. Hai kỳ được xét duyệt theo đúng phạm vi ấy. Có **112 gói đã duyệt, 11.123 câu**. Bộ nhập backend Harumi đã nhập lại cùng catalog và đọc lại nội dung trên PostgreSQL 18. [Thư mục nhập chính thức](../publish-ready/) · [Biên bản backend](../work/evidence/batch/postgres-roundtrip-55b75ddc3710.json) · [Biên bản frontend](../work/evidence/batch/frontend-roundtrip-55b75ddc3710.json). Toàn bộ 112 kỳ đã được duyệt và đối chiếu trên đúng catalog này. Các cột PASS cho cấu trúc, nhập file hay chấm thử chỉ áp dụng cho phép kiểm và SHA được ghi.

N1 đã có bản Việt của các đoạn đọc ở cả 32 kỳ. Cả 32 kỳ đều qua kiểm tra tự động về tách câu và độ phủ bản dịch. Đọc đối chiếu Nhật–Việt đã phát hiện và sửa thêm 11 cặp dồn nghĩa sang câu kế bên trong bốn đề 07/2022, 07/2023, 12/2023 và 07/2024. N2 đã kiểm câu ★ của 31 kỳ, cả 155 câu có bản Việt hoàn chỉnh. N3 đã đối chiếu đủ 150 câu ★ và phục hồi bản Việt cho 35 câu. Trạng thái duyệt của từng đề còn phụ thuộc vào khóa, lời giải, hình, bản dịch và audio của đề đó. [N1](../work/evidence/batch/N1/release-prep-latest.json) · [N2](../work/evidence/batch/N2/star-prompt-audit.json) · [N3](../work/evidence/batch/N3/latest-30-audit-2026-11-29.json).

- [Tổng trường đã có/cần có, tách theo level](../work/evidence/batch/editorial-totals.json)
- [Từng việc biên tập còn mở, theo đề, trường, UUID và locator HTML](../work/evidence/batch/editorial-open-by-question.jsonl)
- [Các mâu thuẫn nội dung và nguồn cần đối chứng](../work/evidence/batch/editorial-content-issues.json)
- [Đối chiếu chữ và bố cục ngoài HTML gốc ở N2](../work/evidence/batch/N2/latest-exception-proof.json)

Chủ kho chấp nhận duyệt từng cue bằng hai lượt nhận dạng độc lập cùng khớp script và thời điểm trên master. Cue có bất đồng chưa giải quyết được giữ để nghe tay. [Quy tắc duyệt audio](../.agents/skills/jlpt-exam-review/SKILL.md#duyệt-audio).

## Những sửa đổi ảnh hưởng kết quả học

N2 tháng 7/2018, phần nghe câu 25 có hai phiên bản. HTML VNJPClub dùng câu khen cả thiết bị và dịch vụ, đánh đáp án 1. Master phát trên Harumi nói 設備はともかく、サービスは満点だね, nên đáp án của bản thu là 2. Đã kiểm với hai nhận dạng, bản đáp án đối chiếu và giao diện chấm. Gói giữ lời giải VNJPClub, có ghi chú ngay tại câu và đã dịch lại các lựa chọn nói theo master. [Quyết định theo từng câu](../work/evidence/batch/N2/2018-07/release-decision-r14.json) · [Khóa đối chiếu của bản thu](https://learnwithsubs.uk/en/jlpt/n2/2018-07/listening).

N2 tháng 7 và 12/2010, câu nghe 31–32 nay dùng chung một đoạn thoại và từng câu có mốc seek riêng. Đã phục hồi phần kết trong audio để bản dịch của cả hai câu đầy đủ. Ở đề tháng 12, bản đối chiếu xác nhận câu đọc 71–73 thuộc vấn đề 13 và câu 74–75 thuộc phần thông tin hội thảo. [Bản đề đối chiếu](https://www.guojiya.cn/exam/jlpt_n2_2010_12_trynihongo?layout=pdf).

N2 tháng 7/2017 bổ sung một câu nghe mất khỏi HTML, sắp lại năm câu theo bản thu và bản in. N2 tháng 12/2019 đã có mốc câu/nhóm để tua trên master. N2 tháng 7/2023 đã phục hồi câu nghe 27 bị cắt khỏi bản MP3 cũ, đồng thời dịch các mốc phía sau theo đúng khoảng chèn. Bản gốc local vẫn dùng để đối chiếu. N2 tháng 7/2010 câu nghe 31 có lời giải VNJP nói về người nữ trong khi bản thu hỏi người nam. Khóa B khớp bản thu. Bản biên tập giữ nguyên lời giải VNJP và thêm hiệu đính vào trường ghi chú mà frontend hiện ngay dưới lời giải.

Đã đối chiếu scan để khôi phục ba khóa chấm từng chặn import. Ảnh N4 tháng 7/2014 câu 6, ảnh ruy băng N4 tháng 12/2018 và ảnh sandal N4 tháng 12/2021 có đối chứng riêng. Sửa phần đọc ảnh của HTML SingleFile giúp lấy được cả ảnh đặt trực tiếp bên trong thân câu.

## Audio và kiểm thử Harumi

ffmpeg đã giải mã hết 111 luồng audio. Các cửa sổ cần nhận dạng được cắt từ master, chạy Groq Whisper Large V3 Turbo tiếng Nhật và lưu cả words/segments theo mili giây tuyệt đối. Trong câu có hai câu hỏi con, giữ đoạn hội thoại chung và gắn điểm phát của mỗi câu hỏi con bên cạnh. Phần âm thanh N2 tháng 7/2023 đã đối chiếu cả phía trước và sau điểm chèn.

[Kiểm giải mã master](../work/evidence/batch/audio-decode-audit.json) · [Mốc từ và đoạn của 56 nhóm dùng chung](../work/evidence/batch/shared-question-windows.json) · [16 nhóm N2 cần mở rộng qua biên HTML cũ](../work/evidence/batch/shared-extended-candidates.json).

Trình kiểm dùng trực tiếp hàm đọc bundle và chấm điểm của frontend Harumi trên lựa chọn toàn đúng, toàn sai và bỏ trống. Một phép kiểm riêng gọi hàm căn câu mà Harumi dùng khi hiển thị JAVI. Kết quả này cho biết câu có tìm được đúng vị trí trong phần Nhật, còn độ chính xác của bản dịch và trải nghiệm trên trình duyệt được rà riêng.

Chrome đã mở component Harumi trên 112/112 gói của lần kiểm. Mỗi kỳ đã thử JA, VI, chạm mở một tooltip JAVI và, ở 111 kỳ có audio, tua tới một câu thật trên master. Phép thử chạy local với bundle và component thật. Bài thử component chạy độc lập với phiên đăng nhập admin. [Biên bản Chrome từng kỳ](../work/evidence/batch/harumi-browser-qa.json).

Đã chạy trực tiếp bộ nhập backend Harumi với PostgreSQL 18 trong cơ sở dữ liệu thử riêng. Catalog có SHA bắt đầu bằng `14d40dd3a67f` nhập đủ **112 kỳ, 11.123 câu**. Bài thử kiểm nhập lại cùng gói, đọc lại đề, mondai, thứ tự câu và thông tin audio. Kết quả này gắn với catalog đó; các revision biên tập sau có biên bản riêng. [Kết quả PostgreSQL](../work/evidence/batch/postgres-roundtrip-14d40dd3a67f.json).

[Biên bản nhập và chấm từng SHA](../work/evidence/batch/harumi-import-score-qa.json) · [Kiểm hàng JAVI trên frontend](../work/evidence/batch/harumi-sentence-qa.json).

Đối với N3 tháng 7/2015, kiểm thêm toàn bộ 74 câu ở màn hình làm bài và summary, kể cả nội dung ghi chú hiệu đính. Kiểm từng hàng ghép Nhật–Việt, gồm phần lịch chiếu phim dạng bảng. Đã sửa tooltip bản dịch tiêu đề bảng trong Harumi để hiển thị tên cột, đồng thời giữ cấu trúc bảng ở chế độ đọc toàn bài.

## Các lượt kiểm bổ sung ngày 29/11

- Đã phục hồi lời chỉ dẫn thực tế của 76 mondai nghe N4/N5 bằng cách đối chiếu với đúng master. Riêng N4 12/2011 câu nghe 15 còn lời hỏi lại sau mốc kết thúc cũ; điểm kết thúc mới là 24:57.610 ở cả câu và mondai. [Bản sửa N4](../work/evidence/batch/N4/2011-12/release-prep-r9/checkpoint.md).
- N1 12/2025 r17 có đủ bản dịch của 13 bài, giữ đúng cấu trúc ba bảng của bài tra cứu thông tin. Chrome đã đối chiếu 408/408 hàng. N5 12/2011 r11 đã đối chiếu 233/233 hàng. [Biên bản N1](../work/evidence/batch/N1/2025-12/all-tooltips-daeabf6b6f6b.json) · [Biên bản N5](../work/evidence/batch/N5/2011-12/all-tooltips-18dc47783bcb.json).
- N1 07/2025 r14 đã dịch 114 hàng còn trống thành 248 cặp Nhật–Việt ở 13 nội dung, gồm thông báo mở lớp và bài điền bốn đáp án. [Bản sửa N1](../work/evidence/batch/N1/2025-07/release-prep-r14/checkpoint.md).

## Kiểm tra bản bàn giao 112 đề

Thư mục nhập dùng Spotify CDN có 492 tệp, gồm catalog, 112 gói đề và 379 ảnh. Cả 111 audio dùng URL enclosure đã lưu trong JSON. Có 3.352 câu Từ vựng, 2.381 câu Ngữ pháp, 2.019 câu Đọc hiểu và 3.371 câu Nghe hiểu. Cả 112 revision đều khớp biên nhận SHA, khóa đáp án và checklist. Đã đối chiếu đường dẫn RSS và SHA của cả 111 MP3 với bản đã tải từ Spotify.

Đã chạy bộ test frontend bằng `node node_modules/vitest/vitest.mjs run jlpt --maxWorkers=2` trong thư mục frontend Harumi. Cả 22 file và 84 test đều đạt. Lượt kiểm TypeScript toàn frontend vẫn báo lỗi ở các fixture test khác. Trên PostgreSQL 18 tách biệt, đã nhập rồi nhập lại và chạy hành động Publish của Harumi cho cả 112 đề. Mỗi biên nhận đều khớp revision và SHA của gói. Log .NET còn cảnh báo NuGet của ImageSharp 2.1.13. [Bằng chứng frontend](../work/evidence/batch/frontend-roundtrip-55b75ddc3710.json) · [Bằng chứng PostgreSQL](../work/evidence/batch/postgres-roundtrip-55b75ddc3710.json).

## Handoff cho lần đồng bộ

Dùng `authorRoot`, `package`, `sha256` trong chỉ mục hiện hành. Đối chiếu revision mới hơn nếu một worker vừa tạo thêm gói. Cả 111 enclosure Spotify đã được tải và so SHA-256 với master. N2 tháng 7/2023 khớp bản **38:00**. [Biên bản tất cả master](../work/evidence/batch/spotify-master-verification.json). Rà nghĩa, mốc nghe và preview admin trên đúng dữ liệu. Sau khi validator release đạt, lập biên nhận đúng hash rồi mới xuất thư mục `publish-ready/<level>/`.

Dữ liệu và bằng chứng dưới `work/evidence/`, `work/stt/` cùng các bundle preview được Git bỏ qua. Các đường dẫn trên phục vụ máy đang biên soạn. API key Groq là tệp local được Git bỏ qua.
