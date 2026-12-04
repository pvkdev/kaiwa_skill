# Rà độc lập phần chữ N3 2025-12 r10

- Gói: `9ba738b95f1c89429dea9de0f3b21a6d16851d6ced4dccc456d50cb0bc28c24c` (`release-prep-r10/packages/N3/2025-12/package.json`).
- Bản scan: `3f9118f93b4ac56f0dadde82e614e629fb5f343255d6e0b0e34ea0f8db1a4194` (`source-review/JLPT-N3-2025-12-Offical.pdf`), đã xem trực tiếp PDF trang 2–26.
- Phạm vi: 73/73 câu phần viết, 9 đoạn văn chung, thông báo picnic, email ryokan, bảng chỗ ngồi thư viện; đối chiếu JA, bốn lựa chọn, khóa theo ngữ cảnh và bản Việt. Chi tiết **theo từng UUID** ở `independent-written-r10.json`.
- Kết quả: thứ tự, văn bản đề và các lựa chọn khớp scan, ngoại trừ dấu chấm cuối #9; 73/73 khóa hợp lý theo câu và ngữ cảnh. Validator và generic `verify_capture` của r10 đều PASS; 101 lời giải nguồn được giữ nguyên. Bản scan không in bảng đáp án, nên đây là kiểm khóa bằng giải bài độc lập, không phải kiểm bảng đáp án chính thức.

## Điểm cần hiển thị / hiệu đính

1. `1d79b9d4-ac33-50e5-9dea-75960444414c` (#72): lời giải nguồn nói “chỉ vào thứ Tư” thiếu phạm vi. Bảng scan trang 26 cho thấy ghế A không giới hạn; ngày thường mở đến 20:00. Trong **bốn phương án** thì chỉ thứ Tư/ghế A đúng. `vocabNotes` r10 đã đính chính; coordinator xác nhận note hiện cùng lời giải trong Chrome (`question-browser-9ba738b95f1c.json`, 101/101 câu, 0 lỗi).
2. `2de3b7ec-efe6-5d82-a73b-a39e36175ee9` (#56): lời giải nguồn có chữ lai “ど công ty cũng”; ý đúng là “công ty nào cũng”. Không sai khóa hoặc bài dịch.
3. `b21433bb-df00-5812-b7cd-e307235fba28` (#73): lời giải nguồn viết `Cléa` thay vì `Claire`; không sai khóa hoặc bài dịch.
4. `eff1319f-0cbb-52a9-8a34-969661dce53e` (#9): thiếu dấu `。` cuối câu so với scan, không đổi nghĩa.

## Ranh giới chốt

Phần chữ, bảng và khóa đạt kiểm độc lập với ghi chú #72 ở trên; ghi chú đã hiện trong UI theo báo cáo Chrome của coordinator. Lượt này không nghe audio, không xác nhận cue/timeline và không tuyên bố cả đề sẵn sàng xuất. Coordinator cần ghép kết quả audio riêng.
