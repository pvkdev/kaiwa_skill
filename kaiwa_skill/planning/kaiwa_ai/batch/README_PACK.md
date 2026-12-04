# Cách chạy gói Kaiwa AI trên máy khác

1. Giải nén gói vào một thư mục, ví dụ `D:\\kaiwa_ai_pack`. Mở thư mục đó làm workspace cho Codex.
2. Cài Python 3 và chạy một lần: `pip install jsonschema`.
3. Kiểm nhanh: `py -X utf8 .agents/skills/kaiwa-ai-scenario/scripts/ai_scenario.py batch`. Lệnh phải in ra 15 sub, tổng 289 chặng chưa làm.
4. Mở 5 chat (model astra, reasoning high), mỗi chat dán nguyên nội dung một file:
   - Chat 1: `kaiwa_skill/planning/kaiwa_ai/batch/CHAT_1_PROMPT.md`
   - Chat 2: `CHAT_2_PROMPT.md`
   - Chat 3: `CHAT_3_PROMPT.md`
   - Chat 4: `CHAT_4_PROMPT.md`
   - Chat 5: `CHAT_5_PROMPT.md`

   Mỗi chat tự khởi 3 sub (model sol, reasoning high).
5. Theo dõi: `py -X utf8 .agents/skills/kaiwa-ai-scenario/scripts/ai_scenario.py batch`, hoặc mở các file `LOG_CHAT_<n>.md`. Có thể mở `kaiwa_skill/planning/kaiwa_ai/stages/<mã>/PREVIEW.html` để xem từng chặng.
6. Một chat bị ngắt (hết quota, lỗi): mở chat mới, dán lại đúng prompt của chat đó. Root sẽ đọc log và làm tiếp.
7. Khi cả 5 log có dòng `HOÀN TẤT`, zip toàn bộ thư mục `kaiwa_skill/planning/kaiwa_ai/` (hoặc cả gói) gửi lại để đưa vào repo.
