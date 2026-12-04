# Rà độc lập delta N5 2011-12 r8→r10

Ngày 29/11/2026. Reviewer: Codex `n3_editor`. Chỉ đọc package; không sửa N5. So sánh r8 SHA-256 `cb7d23d7db19f141b2efeff68bb7cf923a3d394571723c793ed2cd87c26214e6`, r9 `aebd7ec097fd15d2cb5d294372dceee97fb2aeed15286a3dde8087f1f56e4ce7`, r10 `d8816444afe897b2a7300b7813cf217de0dcd37ef592153d98b2cee216ad789e`. Master MP3 tại `N5/1112/JLPT-N5-2011-12.mp3` được băm lại, SHA-256 `7793aac3e178e8c3b10d1accd1b222aa5a0ee351a567be03f6d8f33373878b11`, khớp `masterAudio` và các timeline trong gói.

## Delta đã đóng

- 89 UUID câu, toàn bộ khóa và JA của câu hỏi/lựa chọn giữ nguyên. r8→r9 chỉ sửa câu nghe 18 `bb0abb3c-1ef1-5a86-bf65-fc5fad9e383b`, phương án sai 1 từ `Tôi mượn bút chì giúp bạn nhé?` thành `Hay là mình mượn bút chì nhé?`, đúng với `鉛筆、借りましょうか` và bỏ ý `giúp bạn` không có trong JA. `annotations.sentencePairs` cập nhật đúng dòng này; phương án đúng 2 và khóa `b` giữ nguyên. Vấn đề tôi nêu ở `independent-r8.md` đã đóng.
- r9→r10 sửa instruction của 問題2/3/4 theo lời nói trong master. Bốn timeline Groq `timeline-51500-72200.json`, `timeline-635000-672000.json`, `timeline-1164800-1198000.json`, `timeline-1436600-1465000.json` đều dẫn về cùng master SHA; từ nhận dạng của 問題2–4 khớp văn bản instruction mới. Đặc biệt 問題3 là nhìn tranh và chọn 1–3, 問題4 không có tranh; r8 đã đảo dạng bài ở hai lời dẫn này, r10 sửa đúng. Các `spoken-intro-review-1..4` có đường dẫn và SHA khớp file thực tế.
- Bốn đầu cue mondai mới lần lượt 57020, 635420, 1164920, 1436780 ms, sớm hơn từ đầu `問題1/2/3/4` trong word timeline khoảng 120–160 ms, đủ chừa biên trước tiếng. Cuối cue giữ nguyên; câu nghe 18 kết thúc 1423000 ms, sau từ `ください` kết thúc 1422620 ms và trước `問題4` bắt đầu 1436920 ms. Không có cue đổi đầu/cuối câu hỏi khác. Đây là kiểm transcript/mốc tĩnh, **tôi chưa tự nghe trực tiếp** bốn cửa sổ âm thanh.
- Validator draft và `verify_capture.py --root` trên r10 đều PASS: 89 giải nguồn, 65 câu viết, 345 lựa chọn JA, 15 ảnh, 24 script/câu nghe; verifier ghi chín text correction và hai image correction.

## Còn một sai biệt nhỏ ở lời dẫn 問題1

UUID mondai `43c274cd-e849-5f2f-bc08-1e9e95364a58`: r10 vẫn giữ instruction từ HTML: `まず質問を聞いてください` và `最もよいものを一つえらんでください`. Groq cửa sổ 51.5–72.2 s ghi `始めに質問を聞いてください`; bản nhận dạng toàn master `audio-recognition/master-base-q5.json` còn ghi `一番いいものを一つ選んでください` tại 74.46–86.38 s. Nghĩa và cách làm bài không đổi, nhưng nếu trường instruction được trình bày như lời nói chính xác thì nên sửa theo master thành `はじめに...一番いいもの...`, với proof chỉ scoped cho mondai 1. Cửa sổ Groq hiện lưu chỉ kéo đến 72.2 s nên nửa sau đang dựa trên ASR toàn master cấp base; để chốt nguyên văn `一番いいもの`, nên nghe/nhận dạng độc lập thêm đoạn 72–87 s. Điều này không ảnh hưởng khóa hay bài nghe.

**Kết luận:** Delta q18 và lời dẫn 問題2–4 đúng với chứng cứ hiện có; biên cue hợp lý theo word timeline. Chưa thể gọi là đã nghe độc lập mọi cue. Tôi khuyến nghị hiệu đính câu chữ 問題1 trước khi coi cả bốn instruction là bản chép lời chính xác.
