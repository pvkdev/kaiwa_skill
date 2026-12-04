# N3 2015-07 r8 — rà độc lập bản dịch lựa chọn

- Gói r7 SHA-256 `6bd6311cb60b04a3b2ba4f0045e712d3148b62905753f98d71a349e4e056d7d1`; r8 SHA-256 `98693474b22bd5a35b26889d41b9102effcf018df59ecfcf51b84b2dba7945c2`.
- Đã đối chiếu cả 16 câu và 64 lựa chọn 語彙 問題3–4 với câu hỏi, khóa và lời giải của chính gói. Các nghĩa nhìn chung khớp ngữ cảnh; 7 gloss được biên tập khác ứng viên nguồn, đều chấp nhận được trừ sắc thái nêu dưới đây.
- Delta r7→r8 chỉ gồm `revision` 7→8, 64 trường `choices[*].textVi`, 64 annotation AI/Codex pending, và reset trạng thái duyệt `approved`→`draft`/người duyệt/ngày duyệt để xin duyệt revision mới. UUID, JA, khóa, câu hỏi, giải thích HTML, source, tài sản, sentence pairs và issues bất biến.
- Validator package và `verify_capture.py` đều PASS trong đúng root r8; verifier so 74 câu viết, 296 lựa chọn JA và 8 hiệu đính văn bản đã có proof.

## Điểm nên biên tập trước khi phát hành

- `c3fc32bf-3ade-5629-8e43-af40e3fdd4b6`, lựa chọn `b` `どんどん`: r8 ghi “liên tục, ngày càng nhiều”. Trong câu `熱は【次第に】下がってきた`, `どんどん` thiên về tiến triển nhanh/liên tiếp. Đề nghị “nhanh chóng, liên tục” hoặc “ngày càng nhanh”; tránh “ngày càng nhiều” khi đứng với `下がる`. Đây là gloss phương án nhiễu, không ảnh hưởng khóa.

## Giới hạn

Rà nội dung bản viết và delta dữ liệu; không tự sửa gói r8, không kiểm UI. Bản 2015-07 là đề chỉ viết theo xác nhận của người dùng, nên không yêu cầu phần nghe.
