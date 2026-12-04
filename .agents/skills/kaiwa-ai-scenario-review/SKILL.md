---
name: kaiwa-ai-scenario-review
description: Rà và nghiệm thu tình huống Kaiwa AI của một chặng chủ đề do skill kaiwa-ai-scenario soạn, theo checklist 10 điểm, rồi mark reviewed hoặc trả lại kèm điểm cần sửa. Dùng khi root điều phối rà bài sub nộp hoặc khi được giao kiểm chất lượng tình huống Kaiwa AI.
---

# Rà tình huống Kaiwa AI

Dùng cho chặng ở trạng thái `checked`. Người rà đọc nội dung thật, không chỉ nhìn kết quả script: script kiểm cấu trúc, không kiểm độ hay, độ tự nhiên hay độ khớp nguồn.

## Các bước

1. `check <mã>` phải 0 lỗi. Đọc mọi cảnh báo.
2. `review <mã>` in bản rà: mỗi entry có nguồn hội thoại mẫu của nhóm, màn hình user và phần động gửi AI. Đọc cùng `_phu/brief.md` và bài giảng của chặng khi cần đối chiếu.
3. `preview <mã>` nếu cần nhìn màn hình và prompt cuối ở hai chế độ.
4. Chấm 10 điểm dưới đây cho từng entry. Ghi kết quả ngắn vào `kaiwa_skill/planning/kaiwa_ai/stages/<mã>/_phu/review.md` (mỗi entry một dòng; điểm không đạt ghi rõ field và lý do).
5. Quyết định:
   - **reviewed**: mọi điểm đạt. Lỗi nhỏ về chữ (một từ dịch sát, một khuôn cắt chưa khéo) được sửa thẳng trong `draft.json`, chạy lại `check`, ghi vào `review.md`.
   - **needs_fix**: cần viết lại nội dung (cảnh hẹp, hồ sơ dặn hành vi, gợi ý trùng chức năng…). `--note` liệt kê từng chỗ: entry, field, vấn đề, hướng sửa.
   - **blocked**: nguồn có vấn đề người viết không tự xử lý được (bài giảng mâu thuẫn hội thoại, thiếu câu của người học). Ghi vào mục "Cần chủ dự án quyết" của log đang dùng (`BATCH_LOG.md` khi chạy trong repo, `batch/LOG_CHAT_<n>.md` khi chạy theo phân công).

```bash
S=.agents/skills/kaiwa-ai-scenario/scripts/ai_scenario.py
python3 -X utf8 $S review <mã>
python3 -X utf8 $S mark <mã> reviewed --note "Q1–Q10 đạt; sửa nhỏ: ..."
python3 -X utf8 $S mark <mã> needs_fix --note "grp-E02 threads_vi hẹp ...; stage teaser không có dữ kiện tương ứng"
```

Khi chạy trong repo, sau khi `mark` trang GitHub Pages (`docs/index.html`) tự cập nhật; mở chặng trên trang để xem thẻ Kaiwa AI đúng vị trí trước khi commit.

## Checklist 10 điểm

1. **Khớp nguồn.** Cảnh, vai, dữ kiện không mâu thuẫn hội thoại mẫu và bài giảng của nhóm. Entry `stage` bao ít nhất hai nhóm với một đối phương.
2. **Đủ rộng cho 10 phút.** Cuộc gặp có lý do và thời lượng; 5–7 hướng chuyện viết rộng, có chuyện tự nhiên quanh quan hệ; không hết chuyện sau vài câu, không rộng đến lan man.
3. **Không giao việc, không áp đặt.** Không có "bạn cần/phải"; không giả định người học có vấn đề hay quan điểm; không gán tuổi, năm học, tên, giới tính cho người học.
4. **Nhân vật.** Hồ sơ gọn, sống, khớp `profile_points_vi` và `traits_vi`; `stories_vi` là chất liệu; không dặn hành vi. `character` hợp vai; chặng không toàn một nhân vật khi đổi được.
5. **Thiệp mời hấp dẫn.** Tên gợi khoảnh khắc; `you_can_vi` cụ thể, mở bằng động từ, có mục kể về mình; `teaser_vi` đáng hỏi và có dữ kiện hoặc chuyện riêng tương ứng bên AI.
6. **Gợi ý cách nói.** 3–5 chức năng khác nhau, dùng được trong cảnh; chỗ `…` là chỗ người học điền được chuyện thật, đọc lên vẫn thành câu; `when_vi` trung tính.
7. **Tiếng Nhật.** Không có câu tiếng Nhật ngoài nguồn; câu then chốt là lời của vai người học; có ít nhất 3 câu đủ ngắn để luyện nhắc lại.
8. **Từ.** 8–15 từ trung tính, liên quan cảnh, không mang đánh giá.
9. **Tiếng Việt.** Tự nhiên, không dịch sát; không tên nhân vật mẫu; xưng hô hợp quan hệ.
10. **Thử nhẩm.** Đọc prompt cuối ở hai chế độ trong preview. Tưởng tượng người học mở lời bằng mục `you_can_vi` đầu tiên: AI có đủ dữ kiện để đáp và có đường khơi tiếp không? Ở chế độ Luyện tập, câu then chốt có đủ cho bước làm quen câu không?
