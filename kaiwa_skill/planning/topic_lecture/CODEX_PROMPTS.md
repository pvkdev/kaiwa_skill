# Prompt Codex cho bài giảng chủ đề

Prompt 1 (pilot viết) và Prompt 2 (rà độc lập) đã chạy xong ngày 29/11/2026, kết quả ở các commit `0fe09424` và `eef08836`.

Từ đây chỉ cần **một prompt** cho cả hàng đợi. Root tự giao worker viết, worker rà, worker sửa, tự commit theo vòng và tự dừng theo skill `kaiwa-topic-lecture-batch`. Bị ngắt (hết quota, đóng app, đầy ngữ cảnh) thì dán lại đúng prompt đó: root đọc `status.json` và `BATCH_LOG.md` rồi chạy tiếp.

## Chạy hết

```text
Dùng $kaiwa-topic-lecture-batch. Chạy hết bài giảng chủ đề. Worker dùng gpt-6-sol, reasoning high.
```

## Biến thể

```text
Dùng $kaiwa-topic-lecture-batch. Chạy cấp Sơ. Worker dùng gpt-6-sol, reasoning high.
```

```text
Dùng $kaiwa-topic-lecture-batch. Chạy tới khi có thêm 30 chủ đề approved rồi dừng báo cáo. Worker dùng gpt-6-sol, reasoning high.
```

```text
Dùng $kaiwa-topic-lecture-batch. Chạy hết, cổng chất lượng dùng --max-avg 2 --max-repeat 3. Worker dùng gpt-6-sol, reasoning high.
```

## Khi root dừng vì cổng chất lượng

Root sẽ báo loại lỗi lặp lại và đề xuất chỉnh skill. Đọc báo cáo, quyết định chỉnh skill (hoặc nới ngưỡng), rồi dán lại prompt chạy.
