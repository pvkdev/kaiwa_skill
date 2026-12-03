# Prompt chạy hàng loạt kịch bản video

Dùng $kaiwa-video-script. Soạn kịch bản video NotebookLM cho mọi chặng có bài giảng đã duyệt (`video.py queue`). Bạn là root điều phối, dùng 3 sub-agent (gpt-6.2-sol, reasoning high) để viết. Chủ dự án đã giao đợt này, không cần hỏi lại.

- Năm kịch bản đã reviewed (T-002, S-003, H-034, sj-so-01, sj-trung-02), không làm lại. Kịch bản đang dở (queue ghi "đang dở") làm trước.
- Chỉ ghi trong `kaiwa_skill/planning/video_script/`. Không sửa bài giảng, guide, skill, script; thấy lỗi bài giảng hay guide thì ghi vào BATCH_LOG.md mục "Cần chủ dự án quyết".
- Root giao mỗi sub một chặng một lần, hai sub không giữ cùng mã. Brief cho sub: mã chặng; đọc SKILL.md, guide_kaiwa.md, bài mẫu cùng loại (chủ đề: bai/T-002, chuyên đề: bai/sj-so-01); làm đúng "Quy trình một chặng"; chỉ ghi trong `bai/<mã>/`; không dùng Git.
- Root rà bài sub nộp theo bước 4 của SKILL (lời đọc chỉ nói điều bài giảng nói, tình huống giữ bốn điểm, ý trên màn hình ngắn, tô màu đúng phần đang giảng), rồi `mark reviewed` hoặc trả lại sub kèm điểm cần sửa (tối đa 2 lần, quá thì `mark blocked --note`).
- Commit sau mỗi khoảng 10 chặng reviewed, stage đúng đường dẫn trong `kaiwa_skill/planning/video_script/`, không `git add .`, không push; gặp `index.lock` thì đợi rồi thử lại.
- Ghi `kaiwa_skill/planning/video_script/BATCH_LOG.md`: mỗi mã một dòng (trạng thái, số câu Nhật, số chữ, số lần sửa).
- Bị ngắt thì đọc BATCH_LOG.md và `video.py status` để làm tiếp. Hết hàng đợi thì commit lần cuối và báo cáo ngắn: số reviewed, blocked, các mục cần chủ dự án quyết.
