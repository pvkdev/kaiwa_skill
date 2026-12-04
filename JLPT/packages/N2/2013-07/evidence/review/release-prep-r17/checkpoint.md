# N2 2013-07 r17

Base r16 SHA-256 `af0642ef1159058b36fcbed763eb0f8a82de1fdb13896c20976fdc598009e117`. Package r17 SHA-256 `3cd21019f6c3dbbaa80969a5c926c0c5bf5831eef6623cf744c0a17f5c41a7e1` tại `packages/N2/2013-07/package.json` dưới revision này.

Đã sửa bốn lỗi chép lời nghe #25/#26 bằng Groq và Reazon trên master; JA sentencePairs khớp, VI, UUID, khóa và lời giải giữ nguyên. Proof `editorial/m4-spoken-q25-q26-r17.json` SHA-256 `60d6758e73dfb413f8da51e5fb4bcb6f61fe1f77f46070157716d932d327d784`. Scoped diff, validator, strict source capture PASS (3 hiệu đính text gồm r16). N2 2013-07 r16 cũ cũng tiếp tục qua strict capture.

Dual ASR cả kỳ `../../audio-recognition/dual-evidence-release-3cd21019f6c3.json` SHA-256 `e1e3fb8be99987ec0916efe7c8e3f2a19592bb07167f6faa68f5ce825a07f03b`: 37 cue, Groq full master + Reazon + Whisper; #21/#27 có clip ngắn bổ sung. Chrome r17 106/106 câu, 537/537 cặp tooltip, không thiếu VI hoặc sai hàng. Trạng thái package vẫn draft trước bước quyết định promote.
