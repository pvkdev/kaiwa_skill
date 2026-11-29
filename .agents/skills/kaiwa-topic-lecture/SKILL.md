---
name: kaiwa-topic-lecture
description: Soạn, sửa, chạy pilot và kiểm bài giảng text cho một chủ đề kaiwa (mã S-/T-/H- của lộ trình V10). Bài đi từ tổng quan tới chi tiết - tổng quan, mẫu ngữ pháp, lưu ý thực tế, mô tả từng tình huống, tổng kết - bằng giọng một người Việt sống lâu năm ở Nhật; câu Nhật ở H5, bản dịch ở H6 có dấu →.
---

# Bài giảng chủ đề Kaiwa

Quyết định của chủ dự án ngày 29 tháng 11 năm 2026: mỗi chủ đề topic có **một bài giảng dạng text**, không làm video. Người học mở chủ đề ra là biết chủ đề này bao quát những gì, cần nắm mẫu câu nào, ngoài đời có gì cần để ý, và sẽ gặp những tình huống nào. Bài đi từ tổng quan tới chi tiết.

Bài mẫu đã được chủ dự án duyệt về bố cục và giọng văn: `kaiwa_skill/planning/topic_lecture/pilot/T-002/bai-giang.md`. Đọc bài này trước khi viết bài đầu tiên của một phiên làm việc.

Trong mọi chữ người học đọc, gọi là **chủ đề**, không gọi là "chặng". Mã S-/T-/H-, mã tình huống, tên sách, "V11", "nguồn" chỉ nằm trong metadata.

## Phạm vi

- Chỉ chủ đề có `stage_kind: topic` trong V10. Chuyên đề Speak Japanese không thuộc skill này.
- Đầu vào chỉ đọc. Không sửa V10–V13, `bunpou_skill`, sách trong `kaiwa_skill/knowledge`.
- Sản phẩm mỗi chủ đề: `bai-giang.md` (bài cho người học) và `sources.json` (metadata biên tập), đặt tại `kaiwa_skill/planning/topic_lecture/pilot/<mã>/` khi chạy pilot. Thư mục sản xuất hàng loạt chỉ mở khi chủ dự án cho lệnh.
- Pilot trước, chờ chủ dự án duyệt. Không tự chạy hàng loạt khi chỉ được giao pilot hoặc một chủ đề.

## Đọc đầu vào

Từ gốc repo chạy `py -X utf8 .agents/skills/kaiwa-topic-lecture/scripts/lecture.py brief <mã>`, ví dụ `T-002`. Lệnh in hàng V10 (tên, cấp, mục tiêu, knowledge_focus, sự kiện, tình huống theo thứ tự cùng nhánh và `continues_from`, coverage_note), toàn bộ hội thoại V11 kèm vai, và câu shadowing V13.

- Hội thoại V11 lấy ở `kaiwa_skill/planning/v11/stages/<mã>/dialogues.json`, nếu không có thì ở `v11/pilot/<mã>/`. Xem `status.json` để biết cảnh đã rà chưa. Đọc `RESEARCH.md` cùng thư mục: nguồn web đã kiểm ở đó là căn cứ cho phần lưu ý thực tế.
- V12 từ vựng giúp biết phạm vi từ của chủ đề. Không chép danh sách từ vào bài.
- Khi cần kiểm cách giải thích một mẫu ngữ pháp hay một lưu ý, lần qua `kaiwa_skill/planning/catalog27/manifest.json` về đúng đoạn Markdown trong `kaiwa_skill/knowledge`. Tên mẫu có thể đối chiếu với `bunpou_skill/source/` và `kaiwa_skill/reference/grammar/` (chỉ đọc).

## Cấu trúc bài

Giữ đúng thứ tự dưới đây. Tên các mục H2 viết y nguyên vì script kiểm theo tên.

1. **`# <tên chủ đề>`**: đúng tên trong V10.
2. **Mở đầu**: một hoặc hai đoạn ngắn, không có tiêu đề. Kể vì sao chủ đề này đáng học, bằng một cảnh hay một nhận xét của người đã sống ở Nhật. Không chào hỏi, không giới thiệu "bài này sẽ…" dài dòng.
3. **`## Tổng quan chủ đề`**: chủ đề đi qua những phần nào (dựa trên các sự kiện V10, viết lại cho tự nhiên, có thể là danh sách ngắn); thường nói chuyện với ai, ở mức lịch sự nào; học xong làm được gì; chủ đề dừng ở đâu, phần nào thuộc chủ đề khác (theo `coverage_note`, không nêu mã).
4. **`## Mẫu ngữ pháp cần nắm`**: một câu dẫn ngắn, rồi mỗi mẫu một mục H3. Chọn khoảng 5–10 mẫu thật sự gánh các việc nói trong tình huống, hợp cấp của chủ đề. Mỗi mục gồm:
   - `**Cấu trúc:**` cách ghép (Danh từ ＋ なら, Động từ thể て ＋ もいいですか…).
   - `**Ý nghĩa:**` một hai câu, nói bằng lời thường.
   - `**Dùng khi nào:**` dùng trong những tình huống nào của chủ đề; chỗ hay nhầm hoặc phân biệt với mẫu gần giống nếu có.
   - Một đến ba câu ví dụ lấy từ chính các tình huống, viết theo định dạng câu ví dụ bên dưới.

   Được gộp một nhóm ngắn như "Kính ngữ hay gặp trong chủ đề" hay "Câu bỏ lửng" khi chúng quan trọng cho việc nói. Chỉ giảng sơ qua, đủ để dùng được; không viết thành bài ngữ pháp đầy đủ.
5. **`## Lưu ý thực tế`**: **chỉ khi có**. Đó là điều ngoài đời làm thay đổi cách nói hoặc cách hành xử trong chủ đề: tập quán, thủ tục, cách nhà vận hành hay cơ quan làm việc, an toàn. Viết mỗi lưu ý một đoạn, mở đầu bằng cụm in đậm ngắn. Giữ mức "thường", "nhiều người", "tùy nơi"; không biến thành phép tắc cứng. Dữ kiện thủ tục, pháp lý, y tế, giao thông, giá cả phải có nguồn chính thức với phạm vi áp dụng, ghi ở `sources.json`; ưu tiên nguồn đã kiểm trong `RESEARCH.md` của V11. Chủ đề không có gì thật sự cần lưu ý thì **bỏ hẳn mục này**, không viết cho có.
6. **`## Các tình huống có thể gặp`**: một câu dẫn nói có bao nhiêu tình huống, xếp theo trình tự nào. Rồi mỗi sự kiện V10 một mục H3 (đặt lại tên cho tự nhiên). Liệt kê **đủ mọi tình huống V10, đúng thứ tự V10, đánh số liên tục từ 1**. Mỗi tình huống:
   - Một đoạn mở đầu bằng `**<số>. <tên tình huống>.**`, theo sau là hai ba câu: bạn đang ở cảnh nào, cần nói gì, người kia có thể phản ứng ra sao. Tình huống có `continues_from` thì viết "Nối tiếp tình huống <số>."
   - Một câu Nhật chính của tình huống (thường là lượt của người học) theo định dạng câu ví dụ. Có thể thêm câu thứ hai khi lời đáp của người kia là điều người học cần nghe ra.
7. **`## Tổng kết`**: một đoạn ngắn nối lại mạch của chủ đề; một danh sách 4–6 ý cốt lõi, mỗi ý gắn một việc nói với mẫu hay cách nói tương ứng; rồi một câu dẫn kiểu "Mấy câu nên nói được thật trôi:" và 3–5 câu Nhật chọn từ bài (đã xuất hiện ở trên) theo định dạng câu ví dụ. Không kết bằng lời cổ vũ.

Không có mục luyện tập, câu đố hay đáp án trong bài. Việc luyện nằm ở các khối shadowing, tình huống và live challenge của app.

## Định dạng câu ví dụ

Áp dụng cho mọi câu tiếng Nhật trọn câu trong bài: câu mẫu ngữ pháp, câu tình huống, câu ở tổng kết, câu sai minh họa.

```markdown
##### 土曜日に伺うなら、何時ごろがご都合いいですか。

###### → Nếu tôi đến thứ Bảy, khoảng mấy giờ thì tiện cho anh?
```

- Câu Nhật luôn ở **H5** (`##### `). Một dòng H5 là một lượt lời của một người.
- Bản dịch tiếng Việt luôn ở **H6** (`###### `), mở đầu bằng `→ `, đặt ngay sau câu Nhật, cách một dòng trống.
- **Không dùng blockquote** (`>`) ở bất cứ đâu trong bài.
- Không đặt tên người nói trong H5 hay H6. Cần nói ai nói thì nói ở câu dẫn phía trước.
- Câu sai minh họa vẫn theo cặp H5/H6, phần giải thích ghi trong ngoặc ở cuối H6, ví dụ `###### → Anh xin dùng đi ạ. (sai: bắt người kia tự hạ mình)`.
- Từ, cụm, tên mẫu ngắn nằm trong lời giải thích thì viết thẳng trong câu văn, không tách ra H5.
- Không có furigana, romaji hay ngoặc cách đọc.
- Không chèn chú thích HTML (`<!-- -->`) vào bài. Ghi chú biên tập đặt ở `sources.json`.

## Giọng văn

Đọc [references/voice.md](references/voice.md) trước khi viết. Tóm tắt: người kể là một người Việt đã sống và đi làm ở Nhật nhiều năm, xưng "mình", gọi người đọc là "bạn", viết như đang kể cho một người quen sắp sang Nhật. Câu dài ngắn xen kẽ, chi tiết cụ thể, lời bình ngắn của người có trải nghiệm. Tránh các dấu hiệu văn AI liệt kê trong reference; script cảnh báo một phần trong số đó.

## Chọn câu Nhật và bản dịch

- Ưu tiên câu **nguyên văn** từ hội thoại V11 (đã rà độc lập), rồi tới câu shadowing V13. Được trích một phần của một lượt lời khi phần đó đứng được một mình.
- Bản dịch giữ nguyên bản Việt của V11/V13. Chỉ sửa khi bản dịch sai hoặc không khớp phần đã trích; ghi lý do ở `vi_note`.
- Chỉ viết câu Nhật mới khi thật cần: câu sai minh họa, hoặc một biến thể đổi một ô trong khung câu. Câu mới được đánh dấu `origin: new` và phải qua người duyệt tiếng Nhật.
- Câu ở Tổng kết lấy lại từ câu đã có trong bài.

## Điều chỉnh theo cấp

- **Sơ:** mẫu cơ bản, giải thích kỹ hơn, nói rõ trợ từ và chỉ dẫn người kia hay dùng (〜てください). Có thể có một mục về nói thân mật nếu chủ đề có cảnh nói với bạn bè.
- **Trung:** chọn cách nói theo quan hệ, khiêm nhường và tôn kính ngữ hay gặp, câu bỏ lửng, cách từ chối và nhận lời một phần.
- **Thượng:** cách nói lịch sự trong công việc, mẫu N3–N1 gánh việc phản biện, xác nhận cách hiểu, nêu điều kiện, giữ quan hệ. Giải thích sắc thái nhiều hơn cấu trúc.

Không bắt các bài cùng số mẫu, số lưu ý hay cùng độ dài. Độ dài theo điều đáng nói.

## Metadata `sources.json`

Script `trace` tạo và cập nhật file này. Người viết bổ sung các trường biên tập.

- `code`, `stage_uid`, `title`, `level`, `skill`, `status` (`draft_self_reviewed`, `reviewed`…).
- `inputs`: đường dẫn và sha256 của V11, V13 đã dùng.
- `examples`: mỗi dòng H5 trong bài một mục `{ja, vi, section, origin, ref, vi_note}`. `origin` là `v11`, `v13`, `book`, `web` hoặc `new`. Với `v11`, `ref` gồm `situation_uid` và `turn` (đếm từ 1); với `v13` là `item_id`. Script tự điền các mục tìm thấy trong V11/V13; mục còn lại để `new` cho người viết xử lý.
- `grammar`: mỗi mục H3 của phần ngữ pháp `{heading, jlpt_hint, bunpou_ref}`; `bunpou_ref` là tên file nguồn bunpou khi đã đối chiếu, để trống nếu chưa.
- `practical_notes`: mỗi lưu ý `{point, basis, sources}`; `basis` là `general` (tập quán phổ biến, không cần nguồn riêng) hoặc `official`; nguồn web dạng `{url, title, checked_on}`.
- `notes`: ghi chú biên tập, như câu mở đầu là giọng nhân vật, các quyết định đã tự đưa ra.

## Quy trình một chủ đề

1. `lecture.py brief <mã>` rồi đọc hết đầu vào.
2. Viết `bai-giang.md` theo cấu trúc, định dạng và giọng văn ở trên.
3. `lecture.py trace <mã>` để tạo hoặc cập nhật `sources.json`. Xử lý các câu `new`: thay bằng câu có sẵn nếu được, nếu giữ thì ghi lý do.
4. Điền `grammar`, `practical_notes`, `notes`, `vi_note`.
5. `lecture.py check <mã>`. Sửa hết LỖI. Đọc từng CẢNH BÁO, sửa hoặc ghi lý do giữ ở `notes`.
6. Tự rà theo danh sách dưới đây.
7. `lecture.py preview <mã> [<mã>…]` để dựng `kaiwa_skill/planning/topic_lecture/pilot/PREVIEW.html`.
8. Bàn giao để rà nội dung bằng [kaiwa-topic-lecture-review](../kaiwa-topic-lecture-review/SKILL.md), chạy ở phiên khác. Sửa theo `review.json`, rồi trace và check lại. Chỉ đổi `status` sang `reviewed` khi review mới nhất là `dat`.

Script chỉ kiểm định dạng và truy vết. Không coi kết quả `check` là nghiệm thu tiếng Nhật hay chất lượng giảng.

## Tự rà trước khi bàn giao

- Đọc riêng phần tổng quan: người chưa học có biết chủ đề gồm những gì và học xong làm được gì không?
- Mỗi mẫu ngữ pháp: giải thích có đúng không, có thật sự xuất hiện hoặc cần trong tình huống không, câu ví dụ có minh họa đúng mẫu đó không?
- Mỗi lưu ý thực tế: có thật không, có làm đổi cách nói hay hành xử không, có nguồn khi là thủ tục hay quy định không? Không có thì bỏ.
- Mỗi tình huống: mô tả có khớp tiêu đề, nhánh và hội thoại V11 không; câu Nhật chọn có đúng là câu then chốt không; số thứ tự có khớp V10 không.
- Đọc riêng tiếng Việt: còn câu nào nghe như văn máy, còn từ "chặng", mã, tên sách không?
- Đọc riêng các cặp H5/H6: bản dịch có khớp đúng phần đã trích, đúng người nói và mức lịch sự không?
