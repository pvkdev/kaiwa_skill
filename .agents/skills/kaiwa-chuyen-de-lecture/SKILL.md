---
name: kaiwa-chuyen-de-lecture
description: Soạn, sửa và kiểm bài giảng text cho một chuyên đề Speak Japanese của lộ trình kaiwa V10 (mã sj-so-NN, sj-trung-NN, sj-thuong-NN). Một bài gộp mọi cách nói của chuyên đề - tổng quan, từng cách nói (cấu trúc, ý nghĩa, dùng khi nào, sắc thái, 1–2 đoạn ví dụ nguyên văn từ sách), phân biệt, tổng kết - bằng giọng một người Việt sống lâu năm ở Nhật; câu Nhật ở H5, bản dịch ở H6 có dấu →.
---

# Bài giảng chuyên đề Kaiwa

Quyết định của chủ dự án ngày 29 tháng 11 năm 2026: mỗi chuyên đề Speak Japanese có **một bài giảng dạng text**, gộp mọi cách nói của chuyên đề. Chuyên đề giống một giờ học phụ đạo chen giữa lộ trình: người học có thể mở ra ở bất cứ lúc nào và dùng được ở bất cứ chủ đề nào. Bài đi từ tổng quan tới từng cách nói, rồi phân biệt và tổng kết.

Bài mẫu đã được chủ dự án duyệt về bố cục và giọng văn: `kaiwa_skill/planning/specialty_lecture/pilot/sj-so-01/bai-giang.md`. Đọc bài này trước khi viết bài đầu tiên của một phiên làm việc.

Trong mọi chữ người học đọc, gọi là **chuyên đề** hoặc "buổi này", không gọi là "chặng". Mã sj-/S-/T-/H-, mã mục, mã sách (B07, B24…), tên phiên bản chỉ nằm trong metadata.

## Khác với bài giảng chủ đề

Định dạng câu ví dụ và giọng văn dùng chung với [kaiwa-topic-lecture](../kaiwa-topic-lecture/SKILL.md). Phần còn lại khác:

- **Không nhắc chỗ sắp dùng.** Không viết "chủ đề sắp tới", "bài tiếp theo", không liệt kê các tình huống áp dụng của V10. Nói chung chung là dùng được ở cửa hàng, chỗ làm, với người quen… là đủ.
- **Một bài cho cả chuyên đề**, không tách thành bài nhỏ cho từng cách nói.
- **Không đưa hết ví dụ.** Mỗi cách nói chỉ một hoặc hai đoạn ví dụ tiêu biểu từ sách.
- **Không có Luyện thêm**, câu đố hay nội dung `practice.json` trong bài. Việc luyện nằm ở khối shadowing ngay sau bài giảng trong app.
- Câu ví dụ hội thoại **ghi vai ở đầu H6** (`###### → A: …`) vì đoạn ví dụ là một hội thoại ngắn. Riêng các câu ở Tổng kết không ghi vai.
- Câu Nhật lấy **nguyên văn từ đoạn sách** của đúng cách nói đó, không lấy từ V11/V13.

## Phạm vi

- Chỉ chặng có `stage_kind: speak_japanese` trong V10.
- Đầu vào chỉ đọc: V10, `kaiwa_skill/planning/v10/stages/<mã>/` (`source_raw.md`, `lesson.md`, `practice.json`, `manifest.json`), sách trong `kaiwa_skill/knowledge`, `bunpou_skill`. Không sửa các file này.
- Sản phẩm mỗi chuyên đề: `bai-giang.md` (bài cho người học) và `sources.json` (metadata biên tập), đặt tại `kaiwa_skill/planning/specialty_lecture/pilot/<mã>/`. Thư mục khác chỉ dùng khi chủ dự án giao đợt mới.
- Không tự chạy hàng loạt. Chỉ làm những chuyên đề được giao.

## Đọc đầu vào

Từ gốc repo chạy `py -X utf8 .agents/skills/kaiwa-chuyen-de-lecture/scripts/chuyen_de.py brief <mã>` (trên máy Linux dùng `python3 -X utf8`). Lệnh in tên, cấp, mục tiêu, và từng cách nói theo thứ tự V10: loại mục (`mini`, `patterns`, `idioms`, `keigo`, `emotion`), tóm tắt, **ghi chú tuyển bài** `reading_note_vi`, vị trí trong sách và khối nguồn tương ứng.

- **`source_raw.md`** là đoạn sách nguyên văn, mỗi cách nói một khối. Khối bắt đầu bằng dòng `## <tiêu đề>` rồi dòng `<tên sách> · Dòng X–Y`. Bên trong khối có thể có tiêu đề `##` của sách (như `## Bài 2. …`); đó vẫn thuộc khối đang đọc. Đọc hết mỗi khối: phần giải thích của sách, các hội thoại, cả phần dịch Việt.
- **`reading_note_vi`** ghi lý do tuyển đoạn sách và giới hạn phải tôn trọng, ví dụ "chỉ dạy nghĩa vị trí ở đây", "để dành sắc thái trên điện thoại", "bỏ ví dụ bày tỏ bức xúc", "ở Thượng chọn lại để ghi nhận kết quả cụ thể". Bài giảng **không dạy phần đã bị loại** và không dùng ví dụ đã bị loại.
- `lesson.md` là bản Việt hóa cũ của chặng. Đọc để hiểu ý sách, không chép cấu trúc hay câu chữ.
- `practice.json` là dữ liệu cho khối luyện. Không đưa vào bài.
- Mục tiêu và lý do đặt chặng trong V10 chỉ giúp hiểu chuyên đề nhắm vào điều gì. Không đưa vào bài.

## Cấu trúc bài

Giữ đúng thứ tự dưới đây. Tên các mục H2 cố định viết y nguyên vì script kiểm theo tên.

1. **`# <tên chuyên đề>`**: đúng `title_vi` trong V10.
2. **Mở đầu**: một đoạn ngắn, không có tiêu đề. Một cảnh hay một nhận xét của người đã sống ở Nhật cho thấy vì sao cần mấy cách nói này. Cảnh chung chung, không gắn vào một chủ đề cụ thể của lộ trình.
3. **`## Tổng quan`**: câu dẫn kiểu "Buổi này có bốn cách nói…", một danh sách mỗi cách nói một dòng (cụm tiếng Nhật, dấu hai chấm, việc nó làm); rồi một đoạn ngắn: học xong làm được gì, dùng được ở những chỗ nào.
4. **Mỗi cách nói một mục H2**, tên là `## <cụm tiếng Nhật>: <nghĩa hay việc ngắn gọn>`. Cụm tiếng Nhật lấy từ phần đầu `title_vi` của V10 (trước dấu `—`) để script đối chiếu. Mỗi mục gồm, theo thứ tự:
   - `**Cấu trúc:**` một đến ba câu: cách ghép, có đủ loại từ mẫu nhận và cách nối. Bắt buộc với mục `patterns` và `keigo`; mục `mini`, `idioms`, `emotion` chỉ ghi khi cách ghép có điều đáng nói.
   - `**Ý nghĩa:**` một hai câu bằng lời thường.
   - `**Dùng khi nào:**` hai đến bốn câu: hoàn cảnh dùng, mẹo dùng cho đúng, chỗ hay nhầm.
   - `**Sắc thái:**` một đến ba câu: mức lịch sự, thân mật, cách nói tương ứng với bạn bè nếu sách có, giọng điệu làm đổi nghĩa.
   - `### Ví dụ`: một hoặc hai đoạn hội thoại từ đoạn sách của đúng cách nói này. Mỗi đoạn có một dòng dẫn ngắn phía trước; mỗi dòng dẫn mở một đoạn mới. Dòng dẫn tả cảnh và quan hệ ("Xin nhắc số điện thoại:", "Nói thẳng với người được khen:"), không giải thích cách nói. Không viết thêm H3 nào khác trong mục.

   Đếm câu cho các giới hạn trên theo dấu chấm; hai vế nối bằng chấm phẩy vẫn là một câu nhưng đừng lạm dụng.

   Mục nào giảng quá ba trường trên là đang viết thành bài ngữ pháp. Ví dụ không được chọn thì bỏ, nhiều nhất nhắc một hai cụm ngắn của chúng trong lời giảng khi cụm đó cho thấy một cách dùng khác hẳn.

   Mặc định giữ thứ tự V10. Chỉ đổi khi thứ tự V10 làm mạch khó theo thật sự (ví dụ một cách nói dùng cụm mà cách nói đứng sau mới giảng, hay mở lời đứng sau xin nhắc lại). Khi đổi: sửa `item_order` trong `sources.json` cho khớp bài và ghi lý do vào `notes`; script chỉ cảnh báo khi hai thứ tự này lệch nhau.
5. **`## Phân biệt các cách nói dễ nhầm`**: **chỉ khi có** cặp cách nói người học dễ dùng lẫn. Viết bằng văn xuôi, mỗi cặp một đoạn, nói khi nào dùng cách nào và dùng nhầm thì chuyện gì xảy ra. Không thêm câu ví dụ H5 mới ở đây. Các cách nói không liên quan nhau thì bỏ mục này.
6. **`## Tổng kết`**: một đoạn ngắn nối các cách nói lại; danh sách 3–5 ý, mỗi ý gắn một việc với cách nói tương ứng; câu dẫn "Mấy câu nên nói được thật trôi:" và 3–5 câu Nhật đã xuất hiện ở các mục Ví dụ, H6 không ghi vai. Không dạy điều mới, không kết bằng lời cổ vũ.

Độ dài nhắm 1.000–1.500 chữ Việt; bài mẫu bốn cách nói khoảng 1.050 chữ. Chuyên đề năm cách nói dài hơn một chút là bình thường. Quá 1.700 chữ là phải cắt: thường do giảng lại ví dụ, kể các ví dụ không chọn, hoặc Phân biệt quá dài.

## Viết từng cách nói

- **Bám đoạn sách.** Ý nghĩa, cách dùng, sắc thái lấy từ phần giải thích của chính đoạn sách, viết lại bằng lời mình. Không thêm điều sách không nói, trừ khi là kiến thức ngữ pháp cơ bản chắc chắn (ví dụ 伺います là khiêm nhường ngữ của "hỏi"). Nếu thêm điều sách không nói, ghi vào `notes`.
- **Tôn trọng `reading_note_vi`.** Ghi chú nói chỉ dạy một nghĩa thì chỉ giảng nghĩa đó. Ghi chú loại một ví dụ thì không dùng ví dụ đó, kể cả khi nó hay.
- **Kính ngữ** (`keigo`): nói rõ hành động của ai và ai được nâng lên. Tôn kính ngữ nâng hành động của người kia; khiêm nhường ngữ hạ hành động của mình hay người phía mình. Không viết lẫn hai loại.
- **Thành ngữ** (`idioms`): nếu sách hay `reading_note_vi` nói cụm này chủ yếu để nghe hiểu, hoặc là lời người trên đánh giá người dưới, bài phải nói rõ là người học nên nghe ra hơn là tự dùng, và dùng với ai thì được. Sách không nói dùng với ai thì viết một câu khuyên mức chung ("Với người trên, bạn nghe hiểu cụm này trước rồi hẵng dùng") và ghi vào `notes`; không suy đối tượng từ các ví dụ. Câu khuyên giống nhau không cần lặp ở mọi mục: nói một lần ở mục đầu, hoặc gom ở Phân biệt.
- **Cảm xúc** (`emotion`): giọng điệu thường đổi nghĩa. Ghi trong Sắc thái nói thế nào thì nghe tự nhiên, thế nào thì thành gắt hay mỉa.
- **Mẫu câu ngắn** (`mini`): thường là câu đáp, câu đệm. Nói nó trả lời cho câu gì hoặc chen vào chỗ nào, theo phần giải thích của sách; sách không nói thì tả theo cảnh của ví dụ đã chọn ("đáp lại một lời đề nghị giúp"). Lời đáp có trong ví dụ hay trong phần giải thích của sách được nêu như một cách đáp ("người kia có thể đáp いえ、どういたしまして"); đừng biến nó thành "người ta thường đáp" hay "chỉ đáp".
- **Không tuyệt đối hóa.** Tránh "luôn", "duy nhất", "lúc nào cũng", "không bao giờ". Một cách nói là cách hay dùng, không phải cách duy nhất.
- **Không suy ý chỉ từ hình thức.** Câu bỏ lửng có thể là nhờ, là từ chối, hay chỉ là nêu hoàn cảnh; nói rõ ngữ cảnh làm nên nghĩa.
- **Giảng về cách nói, không giảng về dữ liệu.** Lời giảng nói cách nói này nghĩa là gì, dùng thế nào. Không viết "đoạn dưới đây cho thấy…", "trong cả hai ví dụ…", "các câu mẫu đều…", "buổi này mình không có ví dụ nói với người trên", và không nhắc tới sách, nguồn, Unit, MEMO. Giới hạn của dữ liệu là chuyện biên tập: ghi vào `notes`, không đưa cho người học.
- **Không suy luật từ ví dụ.** Hai ví dụ cùng là bạn bè nói với nhau không có nghĩa cách nói chỉ dùng giữa bạn bè; câu mở bằng じゃ trong ví dụ không phải quy tắc. Điều sách không nói về đối tượng dùng, mức độ mạnh nhẹ, hay hệ quả khi dùng nhầm thì đừng tự nêu thành nhận định. Được một câu khuyên an toàn mức chung ("với người trên, nghe hiểu trước rồi hẵng dùng") khi người học thật sự cần, và ghi vào `notes` là ý của người viết.
- **Không tự đặt câu Nhật.** Câu, cụm Nhật trong lời giảng phải có trong khối nguồn (câu ví dụ, câu biến thể, cụm sách nêu), hoặc là khung mẫu có ô trống viết bằng tiếng Việt (Danh từ ＋ は ＋ どちらですか, A と B、どちらが ＋ よろしいですか, お＋động từ bỏ ます＋ください) hay đuôi ngắn (〜てください, 〜んですが). Không viết "câu lịch sự tương ứng là …" bằng một câu sách không có. Script cảnh báo cụm Nhật dài trong lời giảng mà không thấy trong nguồn.
- **Kính ngữ không phải động từ** (どちら, お言葉…): nói đây là cách nói lịch sự hướng tới ai (người nghe, người được nhắc tới), không cần bàn hành động của ai.
- **Ghi chú tuyển bài đòi điều khối nguồn không có** (ví dụ đòi góc "vai quản lý" mà khối chỉ có cảnh bạn bè): không bịa ví dụ hay câu mới. Viết trong phạm vi khối nguồn, ghi chỗ thiếu vào `notes` để chủ dự án quyết.
- **Khối nguồn lẫn phần ngoài mục.** Cuối khối đôi khi dính cột văn hóa, khung "Useful expressions" hay đoạn của mục kế bên. Phần nào không nói về cách nói đang giảng thì bỏ qua, ghi vào `notes`.

## Định dạng câu ví dụ

```markdown
##### すみません、もう一度いいですか。

###### → B: Xin lỗi, anh/chị nhắc lại một lần nữa được không?
```

- Câu Nhật ở **H5** (`##### `), mỗi dòng một lượt lời. Bản dịch ở **H6** (`###### `), mở đầu bằng `→ `, ngay sau câu Nhật, cách một dòng trống.
- Trong mục Ví dụ, H6 ghi vai trước bản dịch: `→ A: …`, `→ B: …`, hoặc vai sách dùng (`→ 店員: …` thì viết lại là `→ Nhân viên: …`). H5 không ghi vai.
- Câu đơn lẻ không thuộc hội thoại (một người nói, không có lượt đáp) thì H6 không cần vai. Đoạn có từ hai lượt trở lên thì mọi H6 trong đoạn đều ghi vai. Script coi các cặp H5/H6 liền nhau, không có dòng chữ chen giữa, là một đoạn.
- Một lượt lời có hai câu thì giữ trong một dòng H5, không tách.
- Không blockquote (`>`), không furigana, romaji, ngoặc cách đọc, không chú thích HTML.
- Cụm ngắn trong lời giải thích viết thẳng trong câu văn, không tách ra H5.

## Chọn câu và bản dịch

- **Chỉ dùng câu nguyên văn** trong khối nguồn của đúng cách nói. Được bỏ một lượt lời ở đầu hay cuối đoạn nếu đoạn vẫn đứng được, không được bỏ lượt ở giữa làm hội thoại đứt. Không ghép lượt của hai đoạn khác nhau thành một đoạn.
- Giữ nguyên chữ sách dùng (kanji, kana, dấu câu, số). Nếu sách in lỗi rõ ràng, không dùng câu đó.
- Bản dịch lấy bản Việt trong `source_raw.md`. Chỉ sửa khi bản dịch sai, quá lủng củng, hay làm mờ đúng điểm đang giảng; ghi lý do ở `vi_note`. Cùng một câu Nhật dùng cùng một bản dịch ở mọi chỗ trong bài.
- Chọn đoạn ví dụ cho thấy đúng ý đang giảng. Khi cách nói có hai cách dùng (ví dụ "muốn có câu trả lời" và "muốn người kia giúp"), chọn mỗi cách dùng một đoạn.
- Câu ở Tổng kết lấy lại từ các mục Ví dụ. Được lấy riêng một câu trong một lượt dài (由美さんには頭が下がるよ。 từ một lượt hai câu) khi câu đó đứng được một mình; bản dịch là đúng phần dịch của câu ấy.

## Điều chỉnh theo cấp

- **Sơ:** giải thích kỹ, nói rõ trợ từ và cách nối, gợi ý cách nói thân mật nếu sách có.
- **Trung:** chọn cách nói theo quan hệ, giọng điệu, cách nói vòng; giải thích vì sao cách này nghe mềm hơn.
- **Thượng:** sắc thái, vai và quan hệ (người trên nói với người dưới, trong công việc), điều người nghe đọc ra từ cách nói. Giải thích sắc thái nhiều hơn cấu trúc.

## Giọng văn

Dùng [../kaiwa-topic-lecture/references/voice.md](../kaiwa-topic-lecture/references/voice.md). Người kể là người Việt đã sống và đi làm ở Nhật nhiều năm, xưng "mình", gọi người đọc là "bạn". Câu dài ngắn xen kẽ, chi tiết cụ thể, không khẩu hiệu in đậm, không lối "Không phải X. Mà là Y.", không bộ ba tính từ, không cổ vũ. Bài mẫu sj-so-01 là mức giọng cần đạt.

## Metadata `sources.json`

Lệnh `trace` tạo và cập nhật. Người viết bổ sung các trường biên tập.

- `key`, `stage_uid`, `title`, `level`, `skill`, `status` (`draft`, `draft_self_reviewed`, `reviewed`).
- `inputs`: đường dẫn và sha256 của `source_raw.md` và `bai-giang.md`.
- `item_order`: thứ tự cách nói trong bài, theo khóa mục V10. Đổi tay khi bài đổi thứ tự.
- `examples`: mỗi câu H5 một mục `{ja, vi, section, origin, item_key, vi_note}`. `origin` là `book` khi thấy nguyên văn trong khối nguồn, `new` khi không thấy. Bài giảng chuyên đề không nên có câu `new`.
- `notes`: lý do đổi thứ tự, điều thêm ngoài sách, ví dụ đã bỏ theo `reading_note_vi`, các quyết định tự đưa ra.

## Quy trình một chuyên đề

1. `chuyen_de.py brief <mã>`. Đọc hết các khối trong `source_raw.md` và `lesson.md`. Đọc lại bài mẫu sj-so-01.
2. Với từng cách nói: ghi ra (trong đầu hay nháp ngoài repo) ý sách, giới hạn từ `reading_note_vi`, một hai đoạn ví dụ định dùng.
3. Viết `bai-giang.md` theo cấu trúc, định dạng và giọng văn ở trên.
4. `chuyen_de.py trace <mã>` để tạo `sources.json`. Điền `vi_note`, `notes`, sửa `item_order` nếu đổi thứ tự.
5. `chuyen_de.py check <mã>`. Sửa hết LỖI. Đọc từng CẢNH BÁO, sửa hoặc ghi lý do giữ vào `notes`. Sửa bài thì chạy lại `trace` rồi `check`.
6. Tự rà theo danh sách dưới đây, rồi đặt `status` là `draft_self_reviewed`.
7. `chuyen_de.py preview <mã> [<mã>…]` dựng `PREVIEW.html` khi cần đọc như người học.

Script chỉ kiểm định dạng và truy vết nguyên văn. Không coi kết quả `check` là nghiệm thu tiếng Nhật hay chất lượng giảng.

## Tự rà trước khi bàn giao

- Phần Tổng quan: người chưa học có biết buổi này gồm những cách nói nào, mỗi cách để làm gì không?
- Mỗi cách nói: đặt phần giảng cạnh khối nguồn. Ý nghĩa, cách dùng, sắc thái có đúng sách không? Có điều nào sách không nói mà mình thêm vào không? Có dạy phần `reading_note_vi` đã loại không?
- Mục kính ngữ: đã nói rõ hành động của ai, ai được nâng chưa?
- Mục thành ngữ: đã nói rõ nên nghe hiểu hay tự dùng, dùng với ai chưa?
- Mỗi đoạn ví dụ: có minh họa đúng ý vừa giảng không, có đứt mạch vì bỏ lượt ở giữa không, vai A/B có đúng người nói không?
- Phân biệt: các cặp có thật sự dễ nhầm không, có câu nào tuyệt đối hóa không?
- Tổng kết: cụm nào nhắc ở đây mà phần trên chưa giảng bằng lời? Câu Nhật nào chưa xuất hiện ở trên?
- Đọc riêng ba trường Ý nghĩa, Dùng khi nào, Sắc thái của mỗi mục: còn câu nào nói về "ví dụ", "đoạn dưới đây", sách hay nguồn không? Còn nhận định nào là mình suy ra từ ví dụ chứ sách không nói không?
- Đọc riêng tiếng Việt: còn câu nào nghe như văn máy, câu dịch dày như dịch máy, còn từ "chặng", mã, tên sách, chỗ nhắc chủ đề sắp tới không?
- Độ dài: quá 1.700 chữ thì cắt trước khi bàn giao.
