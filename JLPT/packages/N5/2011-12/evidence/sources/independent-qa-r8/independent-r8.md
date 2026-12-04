# Rà độc lập N5 2011-12 r8

Ngày 29/11/2026. Reviewer: Codex `n3_editor`, độc lập với người biên tập r8. Gói được rà: `release-prep-r8/packages/N5/2011-12/package.json`, SHA-256 `cb7d23d7db19f141b2efeff68bb7cf923a3d394571723c793ed2cd87c26214e6`; bản đối chiếu r7 SHA `b62879213f6f0217219ddc11c63f6da8ea4583737255826e5aacd17a1b0584a1`. Không sửa package.

## Phạm vi và kết quả

- Diff cấu trúc r7→r8: giữ 89 câu, UUID, prompt JA, lựa chọn JA, khóa, imageUrl; không thấy câu hay field người học bị bỏ. Nội dung câu đổi tại 15 UUID: lời giải viết câu 15 và scriptVi của câu nghe 9, 10, 14–24. Cặp JA–VI trong `annotations.sentencePairs` đổi đúng các dòng tương ứng; số cặp không đổi. `annotations.fields` cập nhật provenance cho đúng những field này.
- Câu viết 15 `05fb49e2-d873-5e85-8303-7bc61934178c`: lời giải r8 khớp nguyên văn `.complete-answer` của HTML `written` tại `#q-15`; ảnh in ngay trong HTML ghi phương án 4 là `半分`, phù hợp khóa `d` và prompt `はんぶん`. Ảnh được xuất tạm để đọc tại `q15-original-review.png`; nội dung ảnh gốc và bốn lựa chọn chữ r8 khớp nhau.
- Câu nghe 10 `53a31794-9366-599a-9824-b6f560a366e4`: bản mới diễn đạt `兄弟は一人ですか` theo nghĩa có một anh/chị/em, rồi `弟もいますよ` là còn em trai. Bản cũ hiểu thành chỉ có một chị, gây sai mạch hội thoại; r8 đã sửa đúng. Câu nghe 18 `bb0abb3c-1ef1-5a86-bf65-fc5fad9e383b`: dịch phương án 2 `鉛筆、使いますか` thành lời đề nghị dùng bút chì của mình, phù hợp tình huống và khóa `b`. Các câu 14–24 thêm đúng thứ tự 1/2/3 ở mỗi phương án nói; cặp JA–VI và bản script hiển thị thống nhất. Câu 9 chỉ chuẩn hóa dấu lửng.
- 28 audio segment vẫn đủ 24 câu và bốn mondai. Bốn mondai r8 bắt đầu sớm hơn để gồm phần hướng dẫn/ví dụ; q18 kết thúc tại 1423000 ms, trước mondai 4 bắt đầu 1436760 ms. Năm đoạn đổi có source timeline riêng, sourceId, SHA và locator. Tôi kiểm mốc/provenance và transcript, **không nghe trực tiếp** master trong lượt review này; kết quả nghe của tác giả được ghi ở checkpoint r8.
- `verify_capture.py` và validator đã PASS theo checkpoint r8. Lượt này kiểm độc lập diff nội dung và nguồn cụ thể trên SHA nêu trên, không chạy lại thử UI/âm thanh.

## Ảnh và script cần hiểu đúng

Ảnh câu nghe 18 trong HTML `listening` tại `#q-18 img` có SHA-256 `a11a1515685704d38fa07696fd009d3b4555802a9ce00ce67b624c0349c7c773`, đúng bằng asset r8. Ảnh vẽ người đưa một vật viết đen đầu to giống bút dạ/bút mực; script JA ghi rõ `鉛筆` (bút chì). Đây là ảnh minh họa từ chính HTML nguồn, không phải bằng chứng chữ hay tiếng của phương án. Khóa `b` dựa trên câu hỏi và phương án phát trong script/âm thanh; ảnh không đủ để đổi `鉛筆` hay khóa. Có thể ghi chú cho người học rằng hình chỉ minh họa tình huống cho mượn đồ viết nếu UI đặt ảnh sát script.

## Vấn đề nhỏ còn thấy

Ở cùng câu nghe 18, phương án sai 1 `鉛筆、借りましょうか` được dịch `Tôi mượn bút chì giúp bạn nhé?`. Từ `giúp bạn` không có trong JA và có thể khiến người học hiểu sai vai người mượn. Đề nghị khi có revision tiếp theo đổi thành `Mình mượn bút chì nhé?` hoặc cách tương đương, vẫn là phương án sai và không đụng khóa. Mức độ thấp, không cản trở hiểu đáp án đúng.

**Kết luận:** Trong phần r8 thay đổi, không thấy lỗi khóa, thiếu field hay sai nghĩa trọng yếu; đủ cơ sở nội dung cho quyết định duyệt của điều phối, với giới hạn chưa tự nghe lại master và chưa tự kiểm UI. Ghi riêng điểm dịch phương án sai câu 18 và ảnh minh họa khác danh từ script để tránh suy diễn từ ảnh.
