---
name: minna-harumii-batch
description: Chạy trọn bộ Minna N5–N4 từ 50 bài hiện có. Map node với bài giảng trong pool Harumii, biên tập Markdown theo VNJPClub, đóng gói hai giáo trình và lộ trình, rồi bổ sung luồng nhập, đọc/nghe và TTS shadowing bên Harumii.
---

# Minna N5–N4 cho Harumii

Khi được giao chạy toàn bộ, làm liên tục bài 01–50. Bài 39 cung cấp ví dụ về mapping và thứ tự. Tái sử dụng nội dung đã có và tiếp tục qua các bài khác khi một mục thiếu binding. Ghi rõ mục còn thiếu và quay lại xử lý trước khi chốt gói full. Người dùng chịu trách nhiệm cập nhật server, áp dụng bài giảng, upload các gói và bấm tạo audio.

## 1. Gom hai giáo trình

Gốc nội dung là [kaiwa_skill/minna-n5-n4](../../../kaiwa_skill/minna-n5-n4/). Các đường dẫn ngắn dưới đây tính từ đó. Từ gốc repo chạy:

```powershell
py -X utf8 .agents/skills/minna-harumii-batch/scripts/collect_curricula.py
```

[Script gom nguồn](scripts/collect_curricula.py) dựng `exports/giao-trinh/Minna-N5` (01–25) và `Minna-N4` (26–50) từ ZIP preview, kiểm hash và giữ đường dẫn tương đối đến tài nguyên. Mỗi bên có `lessons/NN.json` (bài và bài tập), `normalized/lesson-NN/grammar.json` (bài giảng VNJPClub), bảng từ và phần bổ sung hiện có. Node đầu học toàn bộ từ vựng. Loại `vocabulary_video` trong cả hai lộ trình. Giữ các loại video khác theo nội dung và trạng thái thực. Đây là thư mục đầu vào có thể dựng lại. Lưu mapping và bài giảng đang biên tập ở ngoài `exports/`.

## 2. Map rồi mới sửa bài giảng

1. Từ repo Harumii dùng `git worktree list` để tìm nhánh `codex/minna-n5-n4-roadmap`. Đọc `design/minna-n5-n4/bai-39/mapping.json` và các bài giảng đã chọn làm điểm tiếp nối. Lưu mapping các bài dưới `design/minna-n5-n4/bai-NN/mapping.json` theo cùng quy ước. Khóa nguồn là cặp số bài và `grammar_ref`.
2. Với từng mục trong `lessons/NN.json`, đọc mục cùng ID trong `normalized/lesson-NN/grammar.json` gồm công thức, nghĩa, cách dùng và ví dụ. Tra cả `materials/grammar/N5` và `N4`, đọc bài ứng viên rồi so nghĩa, cách nối và chức năng. Một node Grammar trỏ đúng **một UUID pool**. Có thể gộp các mục nguồn cùng một bài giảng trong cùng bài Minna, giữ đủ `source_points` và ID bài tập. Ví dụ bài 39 gộp Vて・Vなくて・Aくて／Aで, còn Nで chỉ biến cố dùng UUID riêng ở pool N5. Khi một hình thức có nhiều nghĩa, chỉ bind nghĩa có căn cứ. Ghi ID mục nguồn và lý do với trường hợp chưa tìm thấy.
3. Mỗi dòng mapping giữ ID node ổn định, thứ tự, UUID, cấp thật trong pool, file bài giảng, các mục VNJPClub, căn cứ chọn và liên kết tới nhóm luyện. Gom **một bản để sửa cho mỗi UUID được map** vào `authored/grammar-upload/minna-mapped/N5|N4/`. Ưu tiên bản đang sửa của người dùng. Đối chiếu bản biên tập R2 tại `exports/grammar-upload/minna-n5-n4-grammar-r2.zip` và bản xuất gốc. Một UUID có nhiều bài Minna cùng dùng thì tổng hợp tất cả ngữ cảnh vào cùng bản. Đường dẫn trong mapping phải ghi rõ gốc repo. Với cách làm liên repo, lưu đường dẫn tương đối kèm tên repo.
4. Đọc [quy tắc soạn của chủ trang](../../../kaiwa_skill/minna-n5-n4/HUONG_DAN_SOAN_BAI_GIANG_NGU_PHAP_NHAT.md) và [hợp đồng Markdown của Harumii](../../../kaiwa_skill/minna-n5-n4/materials/grammar/HUONG-DAN-AI.md). Dùng bài Harumii làm nền, VNJPClub làm tài liệu tham khảo cho đúng nghĩa cần dạy. Bổ sung cách nối, điều kiện sử dụng, giới hạn, ví dụ Nhật–Việt và lỗi dễ nhầm ở chỗ thực sự thiếu. Giữ các nghĩa đúng đang phục vụ bài khác, giữ ví dụ đúng, sửa đồng thời câu Nhật và bản dịch nếu câu sai. Các bài mẫu trong hướng dẫn minh họa cách giảng, không quy định độ khó hoặc số câu cho N5/N4. Ghi nguồn và lý do sửa bên ngoài bài dành cho học viên.
5. Giữ chính xác UUID, cấp và tên file đã xuất. Hợp đồng import quyết định front matter, H1, dòng nghĩa, khối cấu trúc, số thứ tự trong từng mục ví dụ và cặp H5 Nhật/H6 Việt. Dùng [quy trình sửa pool](../harumii-grammar-edit/SKILL.md) trong phạm vi UUID đã map. Đợt này chỉ cập nhật bài đã tồn tại. Tập UUID của thư mục biên tập phải bằng tập UUID đã map. Tạo ZIP từ thư mục này bằng `scripts/grammar_upload.py <thu-muc> <zip-moi>`, đối chiếu UUID và số lượng trong ZIP trước bàn giao. ZIP R2 toàn pool chỉ là nguồn để chọn bản sửa.

## 3. Dựng giáo trình và lộ trình

Đọc [hợp đồng Minna](../../../kaiwa_skill/minna-n5-n4/contracts/harumii-minna/v1/CONTRACT.md), [quy ước dữ liệu nguồn](../../../kaiwa_skill/minna-n5-n4/references/DATA_CONTRACT.md) và [định dạng bài tập](../../../kaiwa_skill/minna-n5-n4/references/TEMPLATES.md). Hợp đồng `1.0.0-rc.1` mới bao phủ `grammar_practice`. Dùng nó cho scope đã có. Đối với gói full, phiên bản hóa schema/projection cho các scope bổ sung cùng importer Harumii, ghi rõ trường bắt buộc, thứ tự và cách resolve ID. Quyết định mới về bỏ video từ vựng, dùng một bài pool mỗi node và bài tập thuộc giáo trình được áp dụng vào phiên bản này.

- Hai giáo trình sở hữu unit theo số bài. Entry ngữ pháp trỏ UUID trong pool. Unit sở hữu bài luyện ngữ pháp, shadowing, nghe, đọc và các bài tập tương ứng. Bảo toàn dữ liệu gốc có sẵn gồm đề, lựa chọn, đáp án, lời giải, bản dịch, vai, transcript, asset và mốc clip khi có.
- Lộ trình xếp node từ vựng, từng bài giảng và nhóm luyện tương ứng, sau đó các phần kỹ năng, hội thoại và Mondai có trong bài. Bài luyện phối hợp nhiều mẫu nằm sau mẫu cuối cần dùng. ID câu biên tập, ID nhóm bài tập và GUID thực thể Harumii là ba cấp riêng. Tạo manifest binding để importer resolve course/unit/entry/exercise theo môi trường. Node Grammar dùng unit và curriculum entry. Node luyện dùng danh sách ID bài tập đã tạo trong unit theo thứ tự. Learner đọc cùng bài pool và cùng exercise đã sửa trong giáo trình.
- Xuất gói giáo trình và gói lộ trình riêng theo hợp đồng, kèm manifest, revision, hash, thứ tự node và binding cần resolve. Thử đọc gói qua đường import local thực tế. So khớp đủ 50 unit, các UUID, liên kết bài tập, thứ tự và media đang có. Chạy lại cùng revision/hash phải tái dùng binding và giữ tiến độ. Khi thiếu media, biểu diễn trạng thái thật theo hợp đồng.

## 4. Chỉnh Harumii trên nhánh riêng

Làm phần app sau khi có dữ liệu và projection, trong worktree của Harumii. Mang fixture từ gói thật qua parser, màn hình soạn và màn hình học. Triển khai các phần thiếu theo thứ tự phụ thuộc:

1. Cho admin nhập hai giáo trình theo bài, gắn entry vào UUID pool đã áp dụng và nhập exercise của unit. Import lộ trình sau đó resolve những binding trên. Khi chạy lại hoặc đổi thứ tự, cập nhật theo stable ID và revision. Kiểm tra không nhân đôi entry/exercise/task và không ghi đè sửa thủ công ngoài phạm vi gói.
2. Trong chỗ soạn giáo trình, dùng chung phần biên tập, hiển thị câu hỏi và phát nghe của **Kho tài liệu JLPT mới** ở `/admin/jlpt-exams`. Bắt đầu từ `ImportedExamEditor`, `ExamQuestionPaper`, `ExamListeningPlayer` và `ExamPracticeView`. Tách phần dùng chung cần thiết, giữ quyền và lưu trữ theo unit giáo trình. Kiểm tra đọc sau khi lưu và phát audio qua giao diện học viên.
3. Thêm dạng bài shadowing trong giáo trình. Giữ ID câu, thứ tự, nhóm, câu Nhật, bản Việt, vai và giới tính giọng. Sau khi nhập và lưu, admin bấm **Tạo audio hàng loạt**. Cho phép xử lý các bài shadowing đã nhập theo giáo trình và theo dõi kết quả từng câu.
4. Dùng `GrammarSentenceAudioTemplates` và luồng Termite → R2 trong `LearningTtsService`. Ba slug nam là `sentence-audio-male`, `sentence-audio-male-2`, `sentence-audio-male-3`. Ba slug nữ tương ứng là `sentence-audio-female`, `sentence-audio-female-2`, `sentence-audio-female-3`. Chọn theo giới tính, giữ cùng slug cho một vai, lưu slug đã chọn để retry. Đọc cấu hình template thực nếu cần xác định tên giọng. Gửi câu Nhật, ghi audio từng câu lên R2 và chỉ cập nhật object key khi thành công và câu vẫn đúng phiên bản.
5. Chạy nền cho câu thiếu audio hoặc đã đổi văn bản/giọng. Chống tạo trùng khi bấm lại, cho retry câu lỗi, giữ audio cũ trong lúc tạo lại. Kiểm tra luồng bấm nút bằng adapter Termite/R2 local hoặc giả lập khi chưa có lệnh chạy dịch vụ thật.

Bàn giao đường dẫn ZIP ngữ pháp, hai giáo trình, gói lộ trình, mapping, nhánh app và thứ tự thao tác trên server. Người dùng cập nhật server, áp dụng ZIP vào pool, nhập giáo trình để có entry và exercise, nhập lộ trình rồi bấm tạo audio. Các bước biên tập, build và thử local chạy xuyên suốt, không có mốc chờ duyệt từng bài.
