---
name: kaiwa-topic-lecture
description: Soạn, sửa, chạy pilot và kiểm bài giảng text cho một chủ đề kaiwa (mã S-/T-/H- của lộ trình V10). Bài đi từ tổng quan tới chi tiết - tổng quan, mẫu ngữ pháp, lưu ý thực tế, mô tả từng tình huống, tổng kết - bằng giọng một người Việt sống lâu năm ở Nhật; câu Nhật ở H5, bản dịch ở H6 có dấu →.
---

# Bài giảng chủ đề Kaiwa

Quyết định của chủ dự án ngày 29 tháng 11 năm 2026: mỗi chủ đề topic có **một bài giảng dạng text**, không làm video. Người học mở chủ đề ra là biết chủ đề này bao quát những gì, cần nắm mẫu câu nào, ngoài đời có gì cần để ý, và sẽ gặp những tình huống nào. Bài đi từ tổng quan tới chi tiết.

Bài mẫu đã được chủ dự án duyệt về bố cục và giọng văn: `T-002/bai-giang.md` trong `kaiwa_skill/planning/topic_lecture/topics/` (trước đợt 0 nằm ở `pilot/`). Đọc bài này trước khi viết bài đầu tiên của một phiên làm việc. Bố cục và giọng văn theo bài mẫu; còn độ chính xác của mô tả và nguồn thì theo các quy tắc dưới đây, vì bản pilot cũng từng có lỗi ở hai phần đó.

Trong mọi chữ người học đọc, gọi là **chủ đề**, không gọi là "chặng". Mã S-/T-/H-, mã tình huống, tên sách, "V11", "nguồn" chỉ nằm trong metadata.

## Phạm vi

- Chỉ chủ đề có `stage_kind: topic` trong V10. Chuyên đề Speak Japanese không thuộc skill này.
- Đầu vào chỉ đọc. Không sửa V10–V13, `bunpou_skill`, sách trong `kaiwa_skill/knowledge`.
- Sản phẩm mỗi chủ đề: `bai-giang.md` (bài cho người học), `sources.json` (metadata biên tập) và `status.json` (trạng thái), đặt tại `kaiwa_skill/planning/topic_lecture/topics/<mã>/`. Thư mục `pilot/` chỉ còn bản lịch sử; script vẫn đọc được bài nằm ở đó.
- Chỉ chạy hàng loạt khi chủ dự án giao đợt cụ thể. Không tự mở rộng số chủ đề ngoài đợt được giao.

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

   Ba lỗi người rà hay bắt ở phần này:
   - **Cấu trúc thiếu cách nối.** Ghi đủ các loại từ mẫu nhận và cách chia: động từ, tính từ đuôi い, tính từ đuôi な, danh từ (ví dụ 〜わけではありません: danh từ và tính từ đuôi な nối bằng な, không giữ だ). Khi bunpou_skill có bài của mẫu, đối chiếu mục cấu trúc ở `bunpou_skill/source/`.
   - **Tuyệt đối hóa.** Một mẫu là một cách nói hay gặp trong chủ đề, không phải cách duy nhất. Tránh "luôn dùng", "duy nhất", "cứ … là". Nếu chính bài có cách nói khác cho cùng việc (mời bằng 〜ませんか, よかったらどうぞ…), đừng viết như thể chỉ có một cách.
   - **Đoán ý từ hình thức.** Không dạy người học suy ý chỉ từ đuôi câu hay một chữ. Ví dụ まで chỉ điểm đến; tàu xe "chỉ chạy tới đó" là nhờ cả câu và ngữ cảnh. Câu bỏ lửng có thể là từ chối, cũng có thể chỉ là nêu giới hạn.
5. **`## Lưu ý thực tế`**: **chỉ khi có**. Đó là điều ngoài đời làm thay đổi cách nói hoặc cách hành xử trong chủ đề: tập quán, thủ tục, cách nhà vận hành hay cơ quan làm việc, an toàn. Viết mỗi lưu ý một đoạn, mở đầu bằng cụm in đậm ngắn. Giữ mức "thường", "nhiều người", "tùy nơi"; không biến thành phép tắc cứng, không dặn người học "cứ làm thế này" bất kể ngữ cảnh. Chủ đề không có gì thật sự cần lưu ý thì **bỏ hẳn mục này**, không viết cho có.

   Lưu ý thực tế **không kể lại diễn biến tình huống** và không lấy mẹo giao tiếp đã có trong hội thoại làm lưu ý ("Trong cuộc trao đổi này, Nam gửi ảnh…" là sai chỗ). Ví dụ đúng cho chủ đề khiếu nại là tập quán ngoài đời quanh việc xin lỗi khách, không phải lời khuyên rút từ chính cảnh mẫu.

   Nguồn cho lưu ý:
   - Mỗi dữ kiện thủ tục, pháp lý, y tế, giao thông, giá cả phải có nguồn, và **chính trang nguồn phải xác nhận đúng câu đã viết**. Mở trang, ghi vào `supports_vi` trang nói gì. Nguồn kế thừa từ `RESEARCH.md` của V11 vẫn phải mở lại và đối chiếu; trang nói về trường hợp gần giống (đi nhầm qua cổng khác vé bị máy từ chối) thì không dùng được.
   - `basis` là `official` khi nguồn là cơ quan nhà nước, chính quyền địa phương, nhà vận hành dịch vụ, cơ quan y tế công; `organization` khi là hiệp hội, tổ chức phi lợi nhuận. Dữ kiện y tế và pháp lý cần ít nhất một nguồn `official`; nguồn `organization` chỉ bổ trợ.
   - `general` dành cho tập quán phổ biến không cần nguồn riêng. Viết ở mức "thường", "nhiều nơi", không kèm số liệu hay quy định.
   - Không tìm được nguồn xác nhận thì bỏ dữ kiện đó, hoặc viết lại thành lời khuyên hỏi người phụ trách.
6. **`## Các tình huống có thể gặp`**: một câu dẫn nói có bao nhiêu tình huống, xếp theo trình tự nào. Rồi mỗi sự kiện V10 một mục H3 (đặt lại tên cho tự nhiên). Liệt kê **đủ mọi tình huống V10, đúng thứ tự V10, đánh số liên tục từ 1**. Mỗi tình huống:
   - Một đoạn mở đầu bằng `**<số>. <tên tình huống>.**`, theo sau là hai ba câu: bạn đang ở cảnh nào, cần nói gì, người kia có thể phản ứng ra sao. Tình huống có `continues_from` thì viết "Nối tiếp tình huống <số>."
   - Một câu Nhật chính của tình huống (thường là lượt của người học) theo định dạng câu ví dụ, lấy từ hội thoại **của chính tình huống đó**. Có thể thêm câu thứ hai khi lời đáp của người kia là điều người học cần nghe ra.

   Mô tả tình huống là chỗ người rà bắt lỗi nhiều nhất. Chỉ kể điều có trong hội thoại V11 của đúng tình huống, và giữ nguyên bốn thứ:
   - **Ai nói gì.** Không gán lời đề nghị của người này cho người kia.
   - **Thì của sự việc.** Định làm, đang hỏi, sẽ làm khác với đã làm xong. "Chủ nhà nói sẽ chuẩn bị trà" khác "trà đã chuẩn bị". Không thêm trạng thái trước đó mà hội thoại không nói, như "bạn đã nhận lời".
   - **Điều kiện và phạm vi.** "Toàn bộ yêu cầu từ tháng sau", "khi đã xác nhận có ảnh hưởng", "nếu đau như hôm nay" phải giữ đủ, không rút gọn thành nói chung.
   - **Mức chắc chắn.** "Có lẽ tháng sau rảnh" không thành "tháng sau rảnh".
7. **`## Tổng kết`**: một đoạn ngắn nối lại mạch của chủ đề; một danh sách 4–6 ý cốt lõi, mỗi ý gắn một việc nói với mẫu hay cách nói tương ứng; rồi một câu dẫn kiểu "Mấy câu nên nói được thật trôi:" và 3–5 câu Nhật chọn từ bài (đã xuất hiện ở trên) theo định dạng câu ví dụ. Không kết bằng lời cổ vũ.

   Tổng kết **không dạy điều mới**. Mẫu hay cụm tiếng Nhật nhắc trong danh sách phải đã được giảng bằng lời ở phần trên (mục ngữ pháp, lưu ý thực tế hoặc mô tả tình huống), không chỉ nằm trong một câu ví dụ. Điều kiện của mỗi ý giữ đúng như phần trên đã viết.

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
- Bản dịch giữ nguyên bản Việt của V11/V13. Chỉ sửa khi bản dịch sai, không khớp phần đã trích, hoặc **làm mờ đúng điểm đang giảng** (ví dụ mục 〜ですね mà bản dịch không có ý "đúng không ạ"); ghi lý do ở `vi_note`. Câu đã sửa bản dịch thì dùng cùng bản dịch ở mọi chỗ câu đó xuất hiện trong bài.
- Chỉ viết câu Nhật mới khi thật cần: câu sai minh họa, hoặc một biến thể đổi một ô trong khung câu. Câu mới được đánh dấu `origin: new` và phải qua người duyệt tiếng Nhật.
- Câu ở Tổng kết lấy lại từ câu đã có trong bài.

## Điều chỉnh theo cấp

- **Sơ:** mẫu cơ bản, giải thích kỹ hơn, nói rõ trợ từ và chỉ dẫn người kia hay dùng (〜てください). Có thể có một mục về nói thân mật nếu chủ đề có cảnh nói với bạn bè.
- **Trung:** chọn cách nói theo quan hệ, khiêm nhường và tôn kính ngữ hay gặp, câu bỏ lửng, cách từ chối và nhận lời một phần.
- **Thượng:** cách nói lịch sự trong công việc, mẫu N3–N1 gánh việc phản biện, xác nhận cách hiểu, nêu điều kiện, giữ quan hệ. Giải thích sắc thái nhiều hơn cấu trúc.

Không bắt các bài cùng số mẫu, số lưu ý hay cùng độ dài. Độ dài theo điều đáng nói.

## Metadata `sources.json`

Script `trace` tạo và cập nhật file này. Người viết bổ sung các trường biên tập.

- `code`, `stage_uid`, `title`, `level`, `skill`, `status` (`draft`, `draft_self_reviewed`, `needs_fix`, `reviewed`; lệnh `mark` tự cập nhật).
- `inputs`: đường dẫn và sha256 của V11, V13 đã dùng.
- `examples`: mỗi dòng H5 trong bài một mục `{ja, vi, section, origin, ref, vi_note}`. `origin` là `v11`, `v13`, `book`, `web` hoặc `new`. Với `v11`, `ref` gồm `situation_uid` và `turn` (đếm từ 1); với `v13` là `item_id`. Script tự điền các mục tìm thấy trong V11/V13; mục còn lại để `new` cho người viết xử lý.
- `grammar`: mỗi mục H3 của phần ngữ pháp `{heading, jlpt_hint, bunpou_ref}`; `bunpou_ref` là tên file nguồn bunpou khi đã đối chiếu, để trống nếu chưa.
- `practical_notes`: mỗi lưu ý trong bài một mục `{point, basis, sources}`, đúng số lưu ý trong bài. `basis` là `general`, `official` hoặc `organization` như mục Lưu ý thực tế ở trên. Mỗi nguồn web `{url, title, checked_on, supports_vi}`, trong đó `supports_vi` ghi trang xác nhận đúng điều gì của câu trong bài.
- `notes`: ghi chú biên tập, như câu mở đầu là giọng nhân vật, các quyết định đã tự đưa ra.

## Quy trình một chủ đề

1. `lecture.py claim <mã> --owner <tên worker>` để nhận chủ đề. Lệnh từ chối nếu chủ đề đang có người khác làm.
2. `lecture.py brief <mã>` rồi đọc hết đầu vào. Nếu chủ đề đang `needs_fix`, đọc thêm `review.json` cùng thư mục.
3. Viết hoặc sửa `bai-giang.md` theo cấu trúc, định dạng và giọng văn ở trên. Khi sửa theo review, xử lý mọi phát hiện `lech`; phát hiện `nen_xem` thì sửa hoặc ghi lý do giữ ở `notes`.
4. `lecture.py trace <mã>` để tạo hoặc cập nhật `sources.json`. Xử lý các câu `new`: thay bằng câu có sẵn nếu được, nếu giữ thì ghi lý do.
5. Điền `grammar`, `practical_notes`, `notes`, `vi_note`.
6. `lecture.py check <mã>`. Sửa hết LỖI. Đọc từng CẢNH BÁO, sửa hoặc ghi lý do giữ ở `notes`.
7. Tự rà theo danh sách dưới đây.
8. `lecture.py mark <mã> drafted --owner <tên worker>`. Lệnh chỉ nhận khi check không còn lỗi.
9. Bài được rà nội dung bằng [kaiwa-topic-lecture-review](../kaiwa-topic-lecture-review/SKILL.md) ở phiên khác. Người rà mark `approved` hoặc `needs_fix`.

Script chỉ kiểm định dạng, truy vết và trạng thái. Không coi kết quả `check` là nghiệm thu tiếng Nhật hay chất lượng giảng.

## Chạy hàng loạt

Việc điều phối cả hàng đợi (giao worker, rà, sửa, commit, cổng chất lượng, tiếp lượt) theo [kaiwa-topic-lecture-batch](../kaiwa-topic-lecture-batch/SKILL.md). Phần dưới là các lệnh và quy tắc mà worker viết cần biết.

Trạng thái mỗi chủ đề nằm trong `status.json` cùng thư mục bài:

`(chưa làm)` → `drafting` → `drafted` → `in_review` → `approved`, hoặc `needs_fix` → `drafting` lại. Root có thể đặt `blocked` khi chủ đề cần chủ dự án quyết.

- `lecture.py status [--level <cấp>]`: bảng đếm theo cấp và danh sách chủ đề đang dở hoặc cần sửa, kèm người giữ và giờ cập nhật.
- `lecture.py queue --level <cấp> --next <n>`: n chủ đề kế tiếp theo thứ tự lộ trình, gồm chủ đề cần sửa và chủ đề chưa làm.
- `lecture.py claim`, `mark`: như quy trình ở trên. Người rà dùng `claim <mã> --owner <tên> --review`; lệnh từ chối nếu người rà chính là người viết.
- `lecture.py preview --level <cấp>`: dựng `kaiwa_skill/planning/topic_lecture/PREVIEW_<cấp>.html` cho mọi bài đã có ở cấp đó.
- Lệnh dành cho root: `plan` (việc kế tiếp theo thứ tự sửa → rà → viết mới), `metrics` (tỷ lệ lệch gần nhất, mã thoát 3 khi vượt ngưỡng), `adopt` (đưa bài có sẵn chưa có `status.json` vào luồng), `mark <mã> blocked --owner root --note`.

Quy tắc:

- Mỗi chủ đề một người giữ tại một thời điểm. Worker chỉ ghi trong thư mục chủ đề mình đang giữ, không dùng Git.
- Root điều phối giao chủ đề, đọc lại bài, dựng preview và commit theo đợt. Stage đường dẫn cụ thể, không `git add .`, không push.
- Tiếp một chủ đề đang dở: xem `status.json` (người giữ, giờ cập nhật, `next_action`). Chỉ dùng `claim --takeover --note '<lý do>'` khi chắc tác nhân cũ đã dừng. Không xóa `status.json`, không reset bản nháp; đọc bài hiện có rồi làm tiếp.
- Bài nhập từ pilot hay từ phiên trước đều phải đi qua `claim` và `mark` để có lịch sử.
- Đợt viết sửa các chủ đề `needs_fix` trước, rồi mới nhận chủ đề mới.

## Tự rà trước khi bàn giao

- Đọc riêng phần tổng quan: người chưa học có biết chủ đề gồm những gì và học xong làm được gì không?
- Mỗi mẫu ngữ pháp: giải thích có đúng không, có thật sự xuất hiện hoặc cần trong tình huống không, câu ví dụ có minh họa đúng mẫu đó không?
- Mỗi mẫu ngữ pháp: cấu trúc đã ghi đủ cách nối chưa; có câu nào viết như thể đây là cách nói duy nhất không?
- Mỗi lưu ý thực tế: có thật không, có làm đổi cách nói hay hành xử không, có đang kể lại tình huống không? Đã mở từng trang nguồn và thấy trang xác nhận đúng câu mình viết chưa? Không có thì bỏ.
- Mỗi tình huống: đặt mô tả cạnh hội thoại của đúng tình huống trong `brief`, kiểm bốn điểm: ai nói gì, thì của sự việc, điều kiện và phạm vi, mức chắc chắn. Câu Nhật chọn có đúng là câu then chốt không; số thứ tự có khớp V10 không.
- Tổng kết: mẫu nào nhắc ở đây mà phần trên chưa giảng bằng lời? Có ý nào bị nới điều kiện so với phần trên không?
- Đọc riêng tiếng Việt: còn câu nào nghe như văn máy, còn từ "chặng", mã, tên sách không?
- Đọc riêng các cặp H5/H6: bản dịch có khớp đúng phần đã trích, đúng người nói và mức lịch sự không?
