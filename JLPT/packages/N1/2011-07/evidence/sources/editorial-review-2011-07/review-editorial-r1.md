# Review độc lập đề xuất biên tập N1 2011-07 trên r1

- Proposal: `work/evidence/batch/N1/2011-07/editorial-proposal-r1.json`, SHA-256 `94a672bc8550aa3048b6f50bdebebe92b71f6a18c3ef2a01bcf57a78bcc329e1`. Đã đọc bản đề xuất, package r1 và HTML gốc qua locator/source hash; **không sửa** ba loại file này.
- Base: `staging/packages/N1/2011-07/package.json`, revision `1`, packageId `4ec97edb-f3de-5a2a-a752-246c7e46a728`, SHA-256 `3cc5eda8cd316b2eb72b4438fc53028643801b5a08b9dea45ef03e4f762605b8`. Source viết `aeba8a004ccaf4242bbf68fd3abeec9eef01f310ce0e438f7691b20b7b01dc30`, nghe `25c0de404aa603450bbd9353f9dbc95456cef42693903b7eaf6fb56adbba4cac`. SHA của bytes thực tế khớp cả ba giá trị trong proposal. `verify_capture.py --root <job>/staging` PASS: 70 viết, 36 nghe, 106 lời giải nguồn, 411 choice text, 35 script nguồn.
- 72/72 edit có `targetId` tồn tại, JSON Pointer hợp lệ và duy nhất, `ja` khớp giá trị Nhật đúng vị trí trong package, trường đích đang `null`, sourceLocator khớp `annotations.nodes`. 72/72 `origin=ai`, `reviewStatus=pending`. 43 UUID đích: 7 câu viết, 36 câu nghe; 9 câu có dịch lựa chọn. Không phát hiện hash/pointer sai.

## Quyết định nội dung

Tự đọc từng câu Nhật và lời giải nguồn của `#q-20–#q-25`, câu hỏi/bảng `#q-70`, script chung và khóa `#q-35–#q-36`, sau đó đối chiếu từng bản Việt. Các phương án dùng từ sai trong `#q-20–#q-25` đang dịch ý định tự nhiên của câu; giữ nguyên chữ Nhật sai và lời giải nguồn trong app để người học thấy vì sao sai. Có **34/36 dịch lựa chọn đạt nghĩa trong ngữ cảnh**, **2/36 cần sửa chính xác hơn**. Khóa đúng theo nguồn lần lượt: `#q-20 a`, `#q-21 c`, `#q-22 d`, `#q-23 a`, `#q-24 b`, `#q-25 c`, `#q-70 c`, nghe `#q-35 a`, `#q-36 d`.

| Phần, locator, UUID | Phạm vi | Quyết định / việc sửa |
| --- | --- | --- |
| `written #q-20` · `5b4ce9d8-73ff-5d4f-bed4-6d3657fa4337` | 4 lựa chọn | Chấp nhận 4/4: phối hợp với địa phương là cách dùng đúng; b/c/d thể hiện ý định của câu dùng từ sai, lời giải nguồn lần lượt chỉ ra 共有・連動・携帯. |
| `written #q-21` · `990d7a84-bc29-5aef-85d5-c0d105061917` | 4 lựa chọn | Chấp nhận 4/4: phương án c là 不服を唱える; a/b/d chuyển ý định phản cảm, uất ức và khiếu nại đúng ngữ cảnh, nguồn giải thích từ thay thế. |
| `written #q-22` · `735ee040-6a4d-5a0b-999b-cac15fce09b2` | 4 lựa chọn | Chấp nhận 4/4: d nói ước mơ thành hiện thực; a/b/c giữ đúng ý định công sức được đền đáp, dự báo đúng, sự kiện diễn ra suôn sẻ trong các câu dùng sai かなう. |
| `written #q-23` · `321695fa-4d58-5384-9d5f-118726e26eaf` | 4 lựa chọn | Chấp nhận a/c/d. **Sửa `/choices/1/textVi` (b)**: bản đề xuất “làm người ta tỉnh giấc” nêu hậu quả không có trong câu Nhật. Đề nghị “Tầng trên vang lên một tiếng động rất lớn.”; lời giải nguồn riêng đã chỉ ra bẫy 目覚ましい/目が覚める. |
| `written #q-24` · `0790f10e-501d-54a4-8aed-a7be5690ed5c` | 4 lựa chọn | Chấp nhận 4/4: b là dây giày không tuột; a/c/d diễn đạt ý định ốc lỏng, cúc bung, đá tan của câu dùng sai ほどける, không đảo thời gian/hành động. |
| `written #q-25` · `d12aacd4-6f24-5c85-99bc-bb295ec8be50` | 4 lựa chọn | Chấp nhận a/c/d. **Sửa `/choices/1/textVi` (b)**: “được thực tập” gợi một chương trình thực tập riêng; câu chỉ nói trong đợt đào tạo sẽ cho nhân viên đến quầy làm việc thực tế. Đề nghị “Trong đợt đào tạo nhân viên mới, chúng tôi cũng sẽ cho họ đến làm việc thực tế tại quầy bán hàng.” |
| `written #q-70` · `f054c6ee-2dcb-58ae-b482-13fb225e9450` | 4 lựa chọn | Chấp nhận 4/4 “1–4 việc”. Câu hỏi đếm số công việc phù hợp cho sinh viên làm 1–2 ngày trong tháng 7; đáp án 3 việc khớp bảng và lời giải nguồn. |
| `listening #q-35` · `c4f15308-9249-5dde-b6af-4f23a7fc9222` | 4 lựa chọn | Chấp nhận 4/4: điện thoại số 1–4 theo nhãn nguồn; người nữ chọn số 1, loại đeo tay, vì tránh bỏ quên. |
| `listening #q-36` · `9bd4da6b-21e5-533f-9be8-de3860cf9a8b` | 4 lựa chọn | Chấp nhận 4/4: nhãn 1–4 giữ cùng thứ tự; người nam chọn số 4 vì màn hình lớn. Script nằm trong media shared của cặp `#q-35–#q-36`. |

## Hướng dẫn nghe lặp và yêu cầu khi ghép

- 36/36 edit `/prompt/textVi` trỏ các câu `choukai #q-1–#q-36`; 36/36 JA là `音声を聞いて、最もよいものを一つ選んでください。`, 36/36 VI là `Hãy nghe audio và chọn một đáp án phù hợp nhất.`. Bản Việt đúng ý, cùng một chuỗi ở tất cả câu; “audio” hơi dư nhưng không làm sai nghĩa. **Chấp nhận nội dung 36/36**. Câu số/đáp án cụ thể nằm trong script, không gán nhầm vào câu dẫn lặp.
- **Chưa đủ patch để ghép:** skill editorial yêu cầu đồng bộ `question.translationVi` với `question.prompt.textVi`. Proposal chỉ có 36 pointer `/prompt/textVi`; khi tác giả ghép, thêm `/translationVi` cùng giá trị cho đúng 36 UUID và ghi provenance, hoặc cập nhật proposal trước merge. Không để bản summary VI vẫn null.
- Đề xuất hiện là phiếu edit, chưa phải `annotations.fields` hợp lệ cho package. Khi tạo revision mới, thêm field provenance cho từng pointer với runId/model/skillVersion/inputSha256, sourceId/locator và reviewStatus `pending`; không chuyển trạng thái approved chỉ từ lượt rà này. Giữ source explanation 106/106 và tăng revision, sau đó chạy lại verify/validator/coverage đúng SHA.
- Scope review này là 72 edit của proposal. Chưa rà toàn bộ 106 lời giải/bản dịch, 40 cue nghe, bảng JAVI hay preview app; chưa kết luận release. Hai sửa nội dung trên cần tác giả cập nhật rồi reviewer rà lại đúng bytes mới.

### UUID của 36 hướng dẫn nghe đã kiểm

| Locator | UUID | Kết luận |
| --- | --- | --- |
| `listening #q-1` | `034c22e4-69bc-5d86-9c4a-c7f583c78e52` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-2` | `d36cacf2-d61c-5197-a181-32a147032591` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-3` | `10324dcb-317a-5b99-8921-8feacf1e33ec` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-4` | `120503d9-a158-593c-987d-36da9c7f7f42` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-5` | `fa386e52-36df-5780-9040-3f16cce1474c` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-6` | `9e1a8396-5ed8-5c7b-8bb1-ce5f7099da5c` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-7` | `7eb1cac1-eeb4-572b-93f0-1ccdafecc810` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-8` | `cb8040f8-ad86-5729-99db-3e8bbdd643cd` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-9` | `8b52bcd8-148d-55a0-85bf-a1b1fa9c7f66` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-10` | `35d32bf0-367c-5822-9bf4-d8da9cbfa7b4` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-11` | `9fa49610-7b4d-590a-82b2-a3e53e6fbfba` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-12` | `c3a8ca7e-4c2c-5f52-b992-67f0d60a1e53` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-13` | `017488f0-1341-5ac7-92e6-2981b493b3ab` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-14` | `0898004a-84db-5f0a-8aa9-a89a1ee48e5c` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-15` | `cfd78f27-1f8d-5052-9277-f35615b0f0cf` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-16` | `335a141b-70e6-5932-8c4c-15d30086b01f` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-17` | `b30ee8c3-2655-5e10-8639-fa419047ac7b` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-18` | `d433ccad-3e87-5861-b375-09f9a555b319` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-19` | `0ef11d39-bb70-5810-8292-2adfd6e58909` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-20` | `5e65508e-779a-5bf1-93ea-c1a51a10ca74` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-21` | `e1dec9f5-350e-504a-8a73-7de3062eef10` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-22` | `ba6baefc-69b0-5918-9f1b-46aa37e91738` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-23` | `bc3d8d90-c50c-581a-8f5d-d569aac4ccbb` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-24` | `fd045d7b-8cd1-5097-8591-efd1e4086c64` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-25` | `d1072dce-1df5-5c7d-b6f7-582961d8e375` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-26` | `4d709cc0-bd5a-5c3d-937a-8f2617f418e1` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-27` | `785c3245-5b88-5308-a6b1-107490ca4fd6` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-28` | `08c91a9a-48f4-5027-b18b-f4f4648bde4a` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-29` | `0bd3dd00-5b4b-5647-bb82-1dd1f4f698c5` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-30` | `3dd7392d-9c61-5327-afe7-5ddadc2ac15a` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-31` | `756d35af-0d26-5b2e-9b97-33adad85e9a6` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-32` | `438bd758-8790-5117-97ff-35e448f76eb2` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-33` | `4ccb37c6-19f4-59bb-9d09-a7461046644b` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-34` | `18ed76c1-1ad6-5ebd-b09e-5fac7eb807d3` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-35` | `c4f15308-9249-5dde-b6af-4f23a7fc9222` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
| `listening #q-36` | `9bd4da6b-21e5-533f-9be8-de3860cf9a8b` | Đúng cùng mẫu; đồng bộ `/translationVi` khi ghép. |
