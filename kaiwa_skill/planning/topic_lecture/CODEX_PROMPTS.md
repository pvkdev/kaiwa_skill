# Prompt Codex cho bài giảng chủ đề

Chạy theo thứ tự. Prompt 2 mở ở một phiên Codex mới, sau khi prompt 1 đã xong. Prompt chạy hàng loạt chỉ soạn sau khi chủ dự án duyệt kết quả hai prompt này.

## Prompt 1 · Pilot viết bài trên Codex

```text
Dùng $kaiwa-topic-lecture. Bạn là root điều phối trong repo này. Đọc AGENTS.md, .agents/skills/kaiwa-topic-lecture/SKILL.md, .agents/skills/kaiwa-topic-lecture/references/voice.md và bài mẫu kaiwa_skill/planning/topic_lecture/pilot/T-002/bai-giang.md trước khi giao việc.

Lượt này là pilot trên Codex, không chạy hàng loạt.

1. Tạo 3 worker gpt-6-sol, reasoning high, mỗi worker một chủ đề:
   - Worker Sơ: S-049 · Nói về sức khỏe & đi bệnh viện
   - Worker Trung: T-033 · Đến shiyakusho khi chuyển đến hoặc đổi thông tin
   - Worker Thượng: H-034 · Nhận khiếu nại & xin lỗi chính thức
   Mỗi worker làm đúng các bước 1–6 trong mục "Quy trình một chủ đề" của skill: brief → viết bai-giang.md → trace → điền grammar, practical_notes, notes trong sources.json → check đến khi hết LỖI → tự rà theo mục "Tự rà trước khi bàn giao". Ghi vào kaiwa_skill/planning/topic_lecture/pilot/<mã>/.
   Worker không dùng Git, chỉ ghi trong thư mục chủ đề của mình, không sửa V10–V13, bunpou_skill hay kaiwa_skill/knowledge.
   Lưu ý thực tế về thủ tục hành chính và y tế phải có nguồn chính thức kèm phạm vi áp dụng, ưu tiên nguồn đã kiểm trong RESEARCH.md của V11. Không có nguồn thì không viết dữ kiện đó. Không viết câu Nhật mới trừ khi skill cho phép, và câu mới phải có origin_note.

2. Trong lúc chờ worker, root sửa T-002 theo kaiwa_skill/planning/topic_lecture/pilot/T-002/review.json: xử lý R01 (lech) và R02 (nen_xem), giữ nguyên các phần khác. Chạy lại lecture.py trace T-002 và check T-002.

3. Khi worker bàn giao, root đọc từng bài theo mục "Tự rà trước khi bàn giao", chạy lại check cho từng mã, rồi dựng preview:
   py -X utf8 .agents/skills/kaiwa-topic-lecture/scripts/lecture.py preview T-002 S-011 H-020 S-049 T-033 H-034
   Nếu thiếu gói markdown-it-py thì cài bằng py -m pip install markdown-it-py.

4. Git, chỉ root làm. Commit riêng từng nhóm, stage đường dẫn cụ thể, kiểm staged diff, không git add ., không push:
   - Commit 1: .agents/skills/kaiwa-topic-lecture/, .agents/skills/kaiwa-topic-lecture-review/, các dòng mới cuối AGENTS.md và CLAUDE.md, kaiwa_skill/planning/topic_lecture/CODEX_PROMPTS.md.
   - Commit 2: các thư mục T-002, S-011, H-020 cùng PREVIEW.html và REVIEW_SUMMARY.md trong kaiwa_skill/planning/topic_lecture/pilot/.
   - Commit 3: các thư mục S-049, T-033, H-034 và PREVIEW.html đã dựng lại.
   Không stage kaiwa_skill/planning/video_pilot/ và kaiwa_skill/planning/intro_pilot/ (bản nháp cũ).

5. Báo cáo ngắn rồi dừng: với mỗi chủ đề ghi số mẫu ngữ pháp, số lưu ý thực tế, số câu Nhật mới (origin new), các cảnh báo còn lại của check, và đường dẫn PREVIEW.html. Không chạy skill review trong phiên này.
```

## Prompt 2 · Rà độc lập (phiên Codex mới)

```text
Dùng $kaiwa-topic-lecture-review. Phiên này chỉ rà nội dung, không viết hay sửa bài. Đọc AGENTS.md và .agents/skills/kaiwa-topic-lecture-review/SKILL.md trước.

Rà 6 chủ đề trong kaiwa_skill/planning/topic_lecture/pilot: T-002, S-011, H-020, S-049, T-033, H-034. Dùng tối đa 3 worker gpt-6-sol, reasoning high, mỗi worker hai chủ đề.

Với từng chủ đề, làm đúng quy trình của skill:
lecture.py check → review.py scan → đọc bài theo năm câu hỏi (đối chiếu lecture.py brief khi cần) → ghi review.json → review.py validate.
Trong review.json ghi "independence": "khác phiên với người viết" và ghi đúng tên model ở "reviewer".
T-002, S-011, H-020 đang có review.json cũ do người viết tự rà. Ghi đè bằng lượt rà mới của phiên này; chỉ giữ một phát hiện cũ nếu tự kiểm lại thấy vẫn đúng.

Không sửa bai-giang.md hay sources.json.

Sau khi worker xong, root chạy:
py -X utf8 .agents/skills/kaiwa-topic-lecture-review/scripts/review.py summary T-002 S-011 H-020 S-049 T-033 H-034
Root đọc lại mọi phát hiện mức lech để chắc chúng đúng, rồi commit riêng các review.json và REVIEW_SUMMARY.md (stage đường dẫn cụ thể, kiểm staged diff, không push). Báo bảng tổng hợp và danh sách phát hiện mức lech, rồi dừng.
```
