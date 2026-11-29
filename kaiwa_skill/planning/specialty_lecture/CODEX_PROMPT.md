# Prompt chạy hàng loạt bài giảng chuyên đề

Dùng $kaiwa-chuyen-de-lecture. Viết bài giảng cho toàn bộ 72 chuyên đề `speak_japanese` trong V10. Bạn là root điều phối, dùng 3 sub-agent (gpt-6.2-sol, reasoning high) để viết. Chủ dự án đã giao đợt này, không cần hỏi lại.

Phạm vi:
- Hàng đợi: các chuyên đề theo thứ tự V10 chưa có `kaiwa_skill/planning/specialty_lecture/pilot/<mã>/bai-giang.md`. Bốn bài đã xong (sj-so-01, sj-so-03, sj-trung-02, sj-thuong-02) là bài mẫu đã rà, không viết lại.
- Chỉ ghi trong `kaiwa_skill/planning/specialty_lecture/`. Không đụng `topic_lecture/` hay batch chủ đề đang chạy, không sửa V10–V13, sách, skill, script.

Root:
1. Giao mỗi sub một chuyên đề một lần; sub xong thì giao chuyên đề kế. Hai sub không bao giờ giữ cùng một mã.
2. Brief cho sub: mã chuyên đề; đọc SKILL.md, references/voice.md của kaiwa-topic-lecture, bài mẫu sj-so-01 và một bài pilot cùng cấp (Sơ: sj-so-03, Trung: sj-trung-02, Thượng: sj-thuong-02); làm đúng "Quy trình một chuyên đề"; chỉ ghi trong thư mục của mã đó; không dùng Git; báo lại kết quả check, số chữ, điều cần chủ dự án quyết.
3. Khi sub bàn giao, root tự chạy `check` rồi đọc bài, kiểm nhanh:
   - check 0 lỗi; cảnh báo còn lại có lý do trong notes;
   - dưới 1.700 chữ;
   - lời giảng không nói về "ví dụ dưới đây", sách, nguồn; không có nhận định tự suy từ ví dụ;
   - không dạy phần `reading_note_vi` đã loại;
   - mục kính ngữ nói rõ ai được nâng; mục thành ngữ nói rõ nghe hiểu hay tự dùng.
   Đạt thì đặt `status` trong sources.json là `reviewed`. Chưa đạt thì trả lại đúng sub đó kèm điểm cần sửa, tối đa 2 lần; quá 2 lần thì để `draft_self_reviewed`, ghi vào log và làm tiếp mã khác.
4. Sau mỗi khoảng 6 bài `reviewed`, commit: stage đúng các đường dẫn đã đổi trong `kaiwa_skill/planning/specialty_lecture/`, không `git add .`, không push. Nếu gặp `index.lock` thì đợi rồi thử lại, không xóa lock.
5. Ghi `kaiwa_skill/planning/specialty_lecture/BATCH_LOG.md`: mỗi mã một dòng (trạng thái, số chữ, số lần sửa), cùng mục "Cần chủ dự án quyết" (ghi chú tuyển bài đòi điều khối nguồn không có, câu Nhật cần người rành xem...).
6. Bị ngắt thì đọc BATCH_LOG.md và sources.json để làm tiếp; không viết lại bài đã có.
7. Hết hàng đợi thì chạy `chuyen_de.py preview` cho từng cấp hoặc tất cả, commit lần cuối, báo cáo ngắn: số bài reviewed/chưa đạt, các mục cần chủ dự án quyết.
