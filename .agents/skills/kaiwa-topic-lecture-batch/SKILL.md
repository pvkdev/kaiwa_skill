---
name: kaiwa-topic-lecture-batch
description: Root điều phối chạy hàng loạt bài giảng chủ đề kaiwa cho tới hết hàng đợi - tự giao worker viết, worker rà độc lập, worker sửa, tự commit theo vòng, tự dừng khi chất lượng tụt hoặc hết phạm vi, và tiếp được khi bị ngắt. Dùng khi chủ dự án bảo chạy hết, chạy một cấp, hoặc chạy tới một số lượng chủ đề.
---

# Chạy hàng loạt bài giảng chủ đề

Skill này cho root điều phối **tự chạy liên tục** toàn bộ hàng đợi bài giảng chủ đề, không cần chủ dự án giao từng đợt. Mỗi chủ đề đi qua vòng: viết → rà độc lập → sửa nếu cần → đạt.

- Cách viết bài: [kaiwa-topic-lecture](../kaiwa-topic-lecture/SKILL.md).
- Cách rà: [kaiwa-topic-lecture-review](../kaiwa-topic-lecture-review/SKILL.md).
- Skill này chỉ nói cách điều phối. Root không tự viết hay tự rà bài.

## Phạm vi lượt chạy

Đọc phạm vi trong lời giao của chủ dự án:

- "chạy hết": cả 293 chủ đề topic.
- "chạy cấp Sơ" (hoặc Trung, Thượng): chỉ cấp đó; truyền `--level` cho `plan`, `status`, `queue`.
- "chạy tới khi được N chủ đề approved", "chạy N vòng": dừng khi đạt số đó.
- Không nói gì thêm: hiểu là chạy hết.

Lượt chạy kết thúc khi: hết phạm vi (mọi chủ đề trong phạm vi `approved` hoặc `blocked`); cổng chất lượng báo dừng; chủ dự án bảo dừng; hoặc gặp giới hạn thật (quota, ngữ cảnh của root, lỗi môi trường). Theo `AGENTS.md`, root giữ lượt điều phối hoạt động cho tới khi gặp một trong các điều kiện đó; không gửi câu trả lời cuối chỉ để báo đã khởi chạy.

## Vai và giới hạn

- **Root (phiên này):** đọc trạng thái, giao việc, đọc kiểm bài, commit, ghi nhật ký. Chỉ root dùng Git.
- **Worker:** tối đa 3 worker hoạt động cùng lúc (runtime chỉ có bốn tác nhân tính cả root). Model và reasoning theo lựa chọn của chủ dự án cho lượt chạy; nếu không nói, theo `AGENTS.md` (gpt-6-sol, reasoning high). Không tự đổi model.
- **Mỗi worker một vai và một nhóm nhỏ:** hoặc viết, hoặc rà; tối đa 3 chủ đề, cùng cấp. Xong nhóm thì worker kết thúc, root tạo worker mới cho nhóm sau. Làm vậy để ngữ cảnh của worker luôn gọn, giọng văn không trôi dần qua nhiều bài.
- **Tên worker** (dùng làm `--owner`): viết là `codex-viet-<cấp>-<số>`, rà là `codex-ra-<số>`, số tăng dần trong phiên, không dùng lại tên của phiên trước. Lệnh `claim --review` từ chối nếu người rà trùng người viết.
- **Độc lập:** worker rà là tác nhân mới, không thấy ngữ cảnh của người viết. Trong `review.json` ghi `"independence": "khác tác nhân với người viết"`.

## Khởi động (mỗi lần chạy, kể cả khi tiếp lượt cũ)

1. Đọc `AGENTS.md`, ba skill bài giảng chủ đề, `references/voice.md`, bài mẫu `T-002/bai-giang.md` và 20 dòng cuối của `kaiwa_skill/planning/topic_lecture/BATCH_LOG.md` (nếu có).
2. Kiểm cây làm việc. Có thay đổi chưa commit trong `kaiwa_skill/planning/topic_lecture/` thì xem `BATCH_LOG.md` và `status.json` để hiểu đó là việc dở của phiên trước; commit riêng phần đã ở trạng thái ổn (`drafted`, `approved`, `needs_fix`) trước khi chạy. Thay đổi ngoài thư mục này thì không đụng tới.
3. Lần chạy đầu: nếu các thư mục T-002, S-011, H-020, S-049, T-033, H-034 còn trong `topic_lecture/pilot/`, chuyển sang `topic_lecture/topics/` bằng `git mv`, giữ `pilot/PREVIEW.html` và `pilot/REVIEW_SUMMARY.md` làm lịch sử. Commit riêng.
4. `lecture.py plan`. Nếu có mục "chạy adopt trước" thì chạy đúng lệnh đó (bài có sẵn vào luồng ở trạng thái `needs_fix`, sẽ được sửa theo `review.json` và quy tắc hiện hành), rồi commit.
5. Mục "đang giữ quá hạn" trong `plan`: ở một phiên mới, tác nhân của phiên trước đã dừng. Root giao chủ đề đó cho worker mới, worker dùng `claim --takeover --note "phiên trước đã kết thúc"` và làm tiếp trên bản hiện có. Trong cùng phiên, chỉ tiếp quản khi worker cũ đã thực sự kết thúc.
6. `lecture.py metrics`. Mã thoát 3 thì không giao việc mới; làm báo cáo dừng (xem cuối file).

Lệnh viết tắt: `lecture.py` là `py -X utf8 .agents/skills/kaiwa-topic-lecture/scripts/lecture.py`, `review.py` là `py -X utf8 .agents/skills/kaiwa-topic-lecture-review/scripts/review.py`, chạy từ gốc repo.

## Vòng điều phối

Lặp lại cho tới khi gặp điều kiện kết thúc:

1. **Lấy việc.** `lecture.py plan --writes 2` (thêm `--level` nếu phạm vi là một cấp). Thứ tự ưu tiên khi lấp chỗ trống: sửa → rà → viết mới. Viết mới lấy đều giữa các cấp trong phạm vi.
2. **Giao việc.** Khi còn chỗ (dưới 3 worker đang chạy), gom việc cùng vai và cùng cấp thành nhóm tối đa 3 chủ đề, tạo một worker cho nhóm, dùng mẫu giao việc ở dưới. Không giao một chủ đề cho hai worker. Không giao rà cho worker nào có tên trùng người viết của chủ đề đó.
3. **Trong lúc chờ.** Root đọc kiểm các bài vừa chuyển sang `drafted`: ít nhất phần tổng quan, lưu ý thực tế và năm mô tả tình huống bất kỳ. Root không sửa bài. Thấy vấn đề thì ghi vào `BATCH_LOG.md` để đối chiếu với kết quả rà, không giao lại việc viết khi chưa có review.
4. **Khi worker xong.** Chạy `lecture.py status` để chắc trạng thái các chủ đề trong nhóm đã đổi đúng. Chủ đề còn `drafting` hoặc `in_review` dưới tên worker vừa kết thúc nghĩa là worker dừng giữa chừng: ghi lại, rồi giao cho worker mới ở vòng sau bằng `claim --takeover`.
5. **Cổng chất lượng.** Sau mỗi lần có thêm ít nhất 3 kết quả rà ở một cấp, chạy `lecture.py metrics`. Mặc định: 6 lượt rà gần nhất mỗi cấp, dừng khi trung bình quá 2,5 phát hiện lệch mỗi bài, hoặc cùng một loại lỗi lặp ở 4 bài trở lên. Chủ dự án có thể đổi ngưỡng trong lời giao (`--last`, `--max-avg`, `--max-repeat`). Khi vượt ngưỡng: ngừng giao việc mới, chờ các worker đang chạy xong, commit, rồi làm báo cáo dừng. Không tự sửa skill để vượt cổng.
6. **Chủ đề sửa mãi chưa đạt.** `plan` đưa vào mục "cần root xem" khi một chủ đề đã `needs_fix` quá 2 lần. Root đọc các `review.json` và lịch sử. Nếu vấn đề nằm ở dữ liệu đầu vào (hội thoại V11 có lỗi, V10 mâu thuẫn), hoặc người viết và người rà bất đồng mà skill không phân xử được, thì `lecture.py mark <mã> blocked --owner root --note "<lý do cụ thể>"`. Không để một chủ đề lặp vô hạn.
7. **Commit theo vòng.** Khi các worker của một vòng đã xong, hoặc sau khoảng 6 chủ đề đổi trạng thái: dựng lại `lecture.py preview --level <cấp>` cho các cấp có thay đổi và `review.py summary`, rồi commit. Chỉ stage các thư mục `topics/<mã>` có thay đổi, các file `PREVIEW_<cấp>.html`, `REVIEW_SUMMARY.md` và `BATCH_LOG.md`. Kiểm staged diff, không `git add .`, không push. Tin nhắn commit kiểu `Topic lectures: vòng 7 (4 drafted, 3 approved, 1 needs_fix)`.
8. **Nhật ký.** Sau mỗi commit, thêm một dòng vào `kaiwa_skill/planning/topic_lecture/BATCH_LOG.md`: thời gian, số vòng, việc đã giao, kết quả, dòng kết luận của `metrics`, mã commit, ghi chú (chủ đề bị takeover, blocked, điều root thấy khi đọc kiểm).

## Mẫu giao việc cho worker

Worker viết (thay tên và danh sách mã):

```text
Bạn là codex-viet-trung-3. Dùng $kaiwa-topic-lecture. Đọc AGENTS.md, .agents/skills/kaiwa-topic-lecture/SKILL.md, references/voice.md và bài mẫu kaiwa_skill/planning/topic_lecture/topics/T-002/bai-giang.md.
Làm lần lượt các chủ đề: T-041, T-042, T-043. Với mỗi chủ đề, làm đúng "Quy trình một chủ đề" của skill, dùng --owner codex-viet-trung-3 cho claim và mark. Chủ đề đang needs_fix thì đọc review.json và sửa mọi phát hiện lech trước.
Chỉ ghi trong thư mục của chủ đề mình đang giữ. Không dùng Git, không sửa V10–V13, bunpou_skill, kaiwa_skill/knowledge, review.json.
Xong thì báo lại cho root, mỗi chủ đề một dòng: trạng thái cuối, số câu Nhật mới, cảnh báo check còn giữ và lý do, khó khăn (thiếu nguồn, hội thoại V11 có vấn đề).
```

Worker rà:

```text
Bạn là codex-ra-5. Dùng $kaiwa-topic-lecture-review. Đọc AGENTS.md và .agents/skills/kaiwa-topic-lecture-review/SKILL.md.
Rà lần lượt các chủ đề: T-041, T-042, T-043, đúng "Quy trình" của skill, dùng --owner codex-ra-5 cho claim --review và mark. Trong review.json ghi "independence": "khác tác nhân với người viết" và tên model thật ở "reviewer".
Không sửa nội dung bai-giang.md hay sources.json. Không dùng Git.
Xong thì báo lại cho root, mỗi chủ đề một dòng: verdict, số phát hiện lech, nen_xem, ghi_chu, và một câu tóm các phát hiện lech.
```

## Giữ ngữ cảnh của root

Root chạy lâu nên dễ đầy ngữ cảnh. Dựa vào `status`, `plan`, `metrics` và báo cáo ngắn của worker thay vì đọc lại toàn bộ bài. Khi ngữ cảnh gần đầy, hoặc quota sắp hết: chờ worker đang chạy xong, commit, ghi vào `BATCH_LOG.md` một mục "Bàn giao" (đang ở vòng mấy, việc dở, điều cần để ý), rồi dừng và báo chủ dự án chạy lại đúng câu lệnh cũ. Lần chạy sau tự tiếp từ `status.json` và `BATCH_LOG.md`.

## Báo cáo khi dừng

Viết ngắn, gồm:

- Lý do dừng: hết phạm vi, cổng chất lượng, chủ dự án bảo dừng, hay giới hạn nào.
- Bảng `lecture.py status`.
- Số chủ đề chuyển sang `approved` trong lượt này, số vòng, mã các commit.
- Kết quả `lecture.py metrics`. Nếu dừng vì cổng chất lượng: loại lỗi lặp lại, ví dụ cụ thể từ `review.json`, và đề xuất chỉnh skill để chủ dự án quyết (không tự sửa skill).
- Danh sách `blocked` kèm lý do.
- Đường dẫn `PREVIEW_<cấp>.html` và `REVIEW_SUMMARY.md`.
