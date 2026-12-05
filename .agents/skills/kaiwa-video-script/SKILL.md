---
name: kaiwa-video-script
description: Soạn và kiểm kịch bản video NotebookLM cho một chặng kaiwa V10 (chủ đề S-/T-/H- hoặc chuyên đề sj-…), chuyển thể từ bài giảng text đã duyệt theo kiểu bunpou_skill. Mỗi chặng ra một file KichBan (tải lên NotebookLM cùng guide_kaiwa.md) và một đoạn TuyChinh (dán vào ô tùy chỉnh Video Overview).
---

# Kịch bản video Kaiwa cho NotebookLM

Mỗi chặng có **một video**. Video được NotebookLM dựng từ hai nguồn: `guide_kaiwa.md` (quy tắc dựng hình và giọng, dùng chung, tải lên mỗi notebook) và `KichBan_<mã>.md` (nội dung). Đoạn `TuyChinh_<mã>.txt` dán vào ô tùy chỉnh khi tạo Video Overview.

Kịch bản là **bản chuyển thể** của bài giảng text đã duyệt, không phải bài mới. Mọi câu Nhật và bản dịch lấy nguyên văn từ bài giảng; lời giảng chỉ viết gọn lại những gì bài giảng đã nói. Vì vậy tiếng Nhật không cần duyệt lại, người rà chỉ rà phần dàn dựng.

Bài mẫu đã được chủ dự án xem và đưa vào NotebookLM thử:

- Chủ đề: `kaiwa_skill/planning/video_script/bai/T-002/KichBan_T-002.md`
- Chuyên đề: `kaiwa_skill/planning/video_script/bai/sj-so-01/KichBan_sj-so-01.md`

Đọc bài mẫu cùng loại trước khi viết bài đầu tiên của một phiên.

## Phạm vi

- Đầu vào chỉ đọc: bài giảng chủ đề `kaiwa_skill/planning/topic_lecture/topics/<mã>/bai-giang.md` (trạng thái `approved` trong `status.json`) hoặc bài giảng chuyên đề `kaiwa_skill/planning/specialty_lecture/pilot/<mã>/bai-giang.md` (`status: reviewed` trong `sources.json`). Không sửa bài giảng; thấy lỗi trong bài giảng thì ghi vào log để chủ dự án quyết.
- Sản phẩm mỗi chặng, ở `kaiwa_skill/planning/video_script/bai/<mã>/`:
  - `KichBan_<mã>.md`: người viết soạn. File duy nhất của chặng tải lên NotebookLM.
  - `TuyChinh_<mã>.txt`: script sinh khi `check` đạt. Không viết tay.
  - `_phu/meta.json`: script quản lý (loại, cấp, bài giảng và sha256, trạng thái, số liệu). `_phu/TuyChinh_them.txt` (tùy chọn): một câu dặn thêm về giọng đọc, script chèn vào tùy chỉnh.
- Guide dùng chung: `kaiwa_skill/planning/video_script/guide_kaiwa.md`. Chỉ sửa khi chủ dự án yêu cầu sau khi test video; mọi kịch bản phải khớp các nhãn và lộ trình trong guide.
- Không chạy hàng loạt khi chưa được giao.

## Lệnh

Từ gốc repo, `py -X utf8 .agents/skills/kaiwa-video-script/scripts/video.py <lệnh>` (Linux: `python3 -X utf8`).

- `build <mã>`: dựng khung `KichBan_<mã>.md` từ bài giảng. Khung đã có đủ tiêu đề, tên mẫu hay cách nói, cấu trúc, danh sách tổng quan, danh sách lưu ý, danh sách tình huống theo nhóm, **mọi câu Nhật và bản dịch** của bài giảng, cùng các chỗ `{{…}}` ghi rõ cần điền gì. Từ chối nếu bài giảng chưa duyệt hoặc kịch bản đã có (`--force` để dựng lại từ đầu).
- `check <mã>`: đối chiếu kịch bản với bài giảng. Không còn lỗi thì sinh `TuyChinh_<mã>.txt` và đặt trạng thái `checked`.
- `mark <mã> reviewed|needs_fix|blocked --note "…"`: người rà ghi kết quả.
- `queue [--next n] [--level Sơ|Trung|Thượng] [--kind chu_de|chuyen_de]`: chặng có bài giảng đã duyệt mà chưa có kịch bản, theo thứ tự V10.
- `status`: đếm theo loại và trạng thái.
- `site`: dựng lại dữ liệu cho trang làm việc `kaiwa_skill/planning/video_script/HuongDan.html` (tương đương trang của bunpou_skill: danh sách theo tab, 4 bước làm video, nút copy). `check` và `mark` tự cập nhật dữ liệu của chặng vừa đổi, nên thường không cần chạy; chạy khi sửa tay kịch bản, `series.json` hay guide. Dữ liệu sinh ở `bai/_index.js` và `bai/<mã>/_phu/data.js`, không sửa tay. Hướng dẫn cho người làm video: `kaiwa_skill/planning/video_script/HUONG_DAN_SU_DUNG.md`.

## Cấu trúc kịch bản

Nhãn và lộ trình phải đúng như guide. Chỉ dùng các nhãn: Lời kể, Tiêu đề, Trên màn hình, Lời giảng, Mẫu, Nghĩa, Cấu trúc, Hội thoại, A, A dịch, B, B dịch, Nhật, Việt, Tô màu, Tô màu Việt, Giảng, Tình huống, Câu nên nói trôi. Mỗi dòng nội dung bắt đầu bằng một nhãn in đậm; gạch đầu dòng chỉ dùng ngay sau `**Trên màn hình:**`. Khối câu cách nhau một dòng trống.

### Chủ đề

1. `## 1. Mở màn` – **Lời kể** 50–100 chữ, viết lại từ đoạn mở đầu của bài giảng, giọng "mình", kết bằng câu hỏi dẫn vào chủ đề.
2. `## 2. Tổng quan chủ đề` – **Tiêu đề** (tên chủ đề), **Trên màn hình** 3–6 ý ngắn (các phần của chủ đề), **Lời giảng** 80–180 chữ tóm phần Tổng quan của bài giảng.
3. `## 3. Mẫu câu cần nắm` – **Lời giảng** 1–2 câu dẫn; mỗi mẫu của bài giảng một mục `### 3.k <tên mẫu>: <nghĩa>`, đủ mọi mẫu, đúng thứ tự, gồm:
   - **Mẫu**, **Nghĩa** (≤ 8 từ), **Trên màn hình** 2–4 ý ≤ 12 từ, **Cấu trúc** một dòng công thức (bỏ nếu mục bài giảng không có);
   - **Lời giảng** 2–5 câu viết gọn Ý nghĩa và Dùng khi nào của bài giảng;
   - các câu ví dụ của mục đó trong bài giảng. Hai câu liền nhau là một lượt hỏi và một lượt đáp giữa hai người thì gộp thành **Hội thoại** A/B; còn lại để câu đơn **Nhật**/**Việt**.
4. `## 4. Lưu ý thực tế` – chỉ khi bài giảng có. **Trên màn hình** mỗi lưu ý một ý ≤ 8 từ; **Lời giảng** gom mọi lưu ý, giữ nguyên "thường", "có thể", "tùy nơi"; không thêm dữ kiện, số liệu.
5. `## N. Các tình huống có thể gặp` – **Lời giảng** nói có bao nhiêu tình huống, chia mấy nhóm. Mỗi nhóm H3 của bài giảng một mục `### N.k <tên nhóm>`:
   - **Trên màn hình**: đủ mọi tình huống của nhóm, tên ngắn, đúng thứ tự (script kiểm tổng số);
   - **Lời kể** 2–4 câu kể gọn cả nhóm;
   - **2 câu then chốt** (tối đa 3), mỗi câu có **Tình huống** 1–2 câu tả cảnh, tự đứng được (không viết "nối tiếp tình huống 9"), rồi **Nhật**/**Việt**. Ưu tiên câu chưa dùng ở mục Mẫu câu và là lượt của người học; nhóm không còn câu mới thì dùng lại câu đã có ở mục Mẫu câu, chọn câu không nằm trong Câu nên nói trôi. Câu của người kia được chọn khi đó là điều người học cần nghe ra.
   - Một tình huống có lượt hỏi và lượt đáp giữa hai người, muốn giữ cả hai, thì viết thành **Hội thoại** (tên cảnh tả tình huống, không có dòng **Tình huống**).
6. `## N+1. Tổng kết` – **Trên màn hình** 4–6 ý ≤ 10 từ, **Lời giảng** 3–5 câu, **Câu nên nói trôi** 3–5 câu từ danh sách cuối bài giảng.

### Chuyên đề

1. `## 1. Mở màn` – như chủ đề.
2. `## 2. Tổng quan` – **Tiêu đề**, **Trên màn hình** mỗi cách nói một dòng `<cụm Nhật>: <việc nó làm>`, **Lời giảng** 60–120 chữ.
3. Mỗi cách nói một mục `## 3.k <cụm Nhật>: <nghĩa ngắn>`, đúng thứ tự bài giảng: **Mẫu**, **Nghĩa**, **Trên màn hình** 3–4 ý ≤ 12 từ (từ Dùng khi nào và Sắc thái), **Cấu trúc** nếu bài giảng có, **Lời giảng** 3–6 câu viết gọn Ý nghĩa, Dùng khi nào, Sắc thái; rồi **mọi đoạn ví dụ** của mục đó: đoạn nhiều lượt là **Hội thoại** (tên cảnh lấy từ dòng dẫn của bài giảng), câu lẻ là **Nhật**/**Việt**.
4. `## 4. Phân biệt các cách nói dễ nhầm` – chỉ khi bài giảng có. **Trên màn hình** 3–5 dòng `tình huống bị kẹt → cách nói`, **Lời giảng** theo phần Phân biệt của bài giảng.
5. `## N. Tổng kết` – **Trên màn hình** 3–5 ý, **Lời giảng** 2–4 câu, **Câu nên nói trôi** từ danh sách cuối bài giảng.

## Dòng Mẫu, Nghĩa, Cấu trúc

Khung `build` đã chép sẵn từ bài giảng. Chỗ nào quá dài hay có tiếng Việt lẫn vào, `build` bọc trong `{{…}}` kèm nguyên văn để rút gọn:

- **Mẫu** chỉ có tiếng Nhật, chữ hiện thật to: một mẫu (`〜までに`), hoặc nhiều mẫu nối bằng ／ (`〜ませんか ／ 〜ましょうか`). Không "và", không ngoặc toàn góc （ ）.
- **Nghĩa** ≤ 8 từ. Mục có hai chữ (なごむ／癒される) thì một nghĩa chung; phần khác nhau đưa vào Trên màn hình, mỗi chữ một ý.
- **Cấu trúc** là một dòng công thức (`Động từ thể て ＋ もいいですか`). Phần giải thích cách nối của bài giảng chuyển vào Lời giảng, không bỏ mất.
- Chữ hiện trên màn hình (tiêu đề, Mẫu, Nghĩa, Cấu trúc, Trên màn hình) không dùng ngoặc toàn góc （ ） (guide cấm); phần tùy chọn trong công thức dùng ngoặc thường ( ). Script báo lỗi ngoặc toàn góc.

## Câu, hội thoại và tô màu

- **Câu Nhật và bản dịch chép nguyên văn từ bài giảng**, kể cả dấu câu. Không thêm câu, không cắt vế, không sửa bản dịch. Bỏ nhãn vai của bài giảng chuyên đề (`→ A:`) khi chép bản dịch. Script đối chiếu từng câu.
- **Hội thoại**: dòng `**Hội thoại:** <tên cảnh ngắn>`, rồi các lượt `**A:**`/`**A dịch:**`, `**B:**`/`**B dịch:**` xen kẽ, đúng thứ tự và đúng người nói. Chỉ hai vai A và B.
- **Tô màu**: phần mẫu hay cách nói đang giảng, chép **đúng y** một đoạn của câu Nhật trong khối; **Tô màu Việt** là cụm tương ứng, chép đúng y từ câu Việt. Hai dòng đi cùng nhau, cùng số đoạn; nhiều đoạn cách nhau bằng `; ` (dấu chấm phẩy ASCII và một dấu cách) theo thứ tự xuất hiện. Tô đúng chữ như câu hiển thị (câu viết 和む thì tô 和む). Câu tình huống và câu nên nói trôi thường không tô.
- **Giảng** (tùy chọn): 1–3 câu sau câu đơn, 1–2 câu sau đoạn hội thoại, nói cách ghép hay sắc thái mà Lời giảng chưa nói. Không mở đầu bằng việc chép lại câu Nhật (guide đã bắt đọc trọn câu khi câu hiện lên).
- Câu nên nói trôi phải đã xuất hiện ở phần trên.

## Lời giảng và lời kể

- **Chỉ nói điều bài giảng đã nói.** Viết gọn, đổi câu cho dễ nghe, nhưng không thêm dữ kiện, quy tắc, lời khuyên, số liệu hay câu Nhật mới. Giữ nguyên mức chắc chắn và điều kiện.
- **Tình huống**: giữ bốn điểm như bài giảng – ai nói gì, thì của sự việc, điều kiện và phạm vi, mức chắc chắn. Lời kể gọn không được biến "chủ nhà nói sẽ chuẩn bị" thành "đã chuẩn bị".
- Lời đọc là văn nói: câu ngắn, mỗi câu một ý, giọng "mình" gọi "bạn" (người dẫn tự đổi sang "các bạn" khi cần). Giới hạn số câu đếm theo dấu chấm; mục bài giảng nhiều ý thì được thêm một hai câu, đừng dồn thành câu ghép dài. Không mở đầu kiểu "Trong video này…", không cổ vũ, không lặp tên mục.
- Chữ người xem thấy và nghe không có: "chặng", mã chặng, "nguồn", "sách", "tài liệu", "kịch bản", "guide", tiếng Anh. Bài chủ đề gọi là "chủ đề", bài chuyên đề gọi là "buổi này".
- **Trên màn hình** là chữ hiện ra, không phải câu đọc: cụm ngắn, không dấu chấm cuối, không lặp nguyên câu Lời giảng.
- Độ dài (script đếm cả nhãn và câu dịch): chủ đề thường 2.000–4.000 chữ, chuyên đề 1.000–2.300 chữ. Muốn ngắn thì rút lời, không bỏ câu Nhật.

## Quy trình một chặng

1. `video.py build <mã>`. Đọc bài giảng và bài mẫu cùng loại.
2. Điền mọi chỗ `{{…}}` trong kịch bản: lời kể, các ý trên màn hình, lời giảng, tô màu, giảng. Ở mỗi nhóm tình huống, giữ 2 câu then chốt và xóa các khối còn lại. Gộp câu thành hội thoại khi đúng là một lượt hỏi đáp. Xóa dòng tùy chọn không dùng.
3. `video.py check <mã>`. Sửa hết LỖI; đọc từng CẢNH BÁO. Check đạt thì có `TuyChinh_<mã>.txt`.
4. Tự rà: đọc to phần lời như người dẫn – có câu nào bài giảng không nói? Có câu nào nghe như văn viết, quá dài? Mỗi ý trên màn hình có ngắn không? Tô màu có đúng phần đang giảng không? Tình huống có giữ đủ bốn điểm không?
5. Bàn giao. Người rà (khác người viết) đọc lại theo các câu hỏi ở bước 4 rồi `mark reviewed` hoặc `mark needs_fix --note`.

Script chỉ kiểm định dạng và truy vết. Không coi `check` là nghiệm thu dàn dựng hay giọng.

## Chạy hàng loạt

Khi chủ dự án giao: một root điều phối, các sub viết. Root lấy hàng đợi bằng `queue`, giao mỗi sub một chặng một lần (hai sub không giữ cùng mã), rà bài sub nộp theo bước 4 rồi `mark`. Trả lại sub tối đa 2 lần; quá thì `mark blocked --note` và làm mã khác. Commit sau mỗi khoảng 10 chặng `reviewed`, stage đúng đường dẫn trong `kaiwa_skill/planning/video_script/bai/`, không `git add .`, không push; gặp `index.lock` thì đợi rồi thử lại. Ghi `kaiwa_skill/planning/video_script/BATCH_LOG.md` mỗi mã một dòng và mục "Cần chủ dự án quyết". Bị ngắt thì đọc log và `status` để làm tiếp, không dựng lại kịch bản đã có.
