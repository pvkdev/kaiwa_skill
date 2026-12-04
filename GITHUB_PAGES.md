# Xem lộ trình trên GitHub Pages

Trang xuất bản là `docs/index.html`, gồm giao diện và toàn bộ dữ liệu cần đọc. Có thể mở trực tiếp file hoặc xem qua GitHub Pages.

1. Push nhánh `main` lên `origin`.
2. Mở repo `pvkdev/kaiwa_skill`, chọn **Settings → Pages**.
3. Trong **Build and deployment**, chọn **Source → Deploy from a branch**.
4. Chọn **Branch → main**, thư mục **/docs**, rồi **Save**.
5. Chờ tác vụ Pages trong **Actions** hoàn tất. Mở `https://pvkdev.github.io/kaiwa_skill/`.

Hướng dẫn xuất bản theo [GitHub Docs](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

Bản hiện tại đã được commit ở máy. Để đưa lên GitHub, chạy từ thư mục repo:

```powershell
git push -u origin main
```

Để cập nhật bài giảng chủ đề và chuyên đề đã duyệt trên bản lộ trình đang có trong `docs/index.html`, chạy:

```powershell
py -X utf8 tools/build_review_site.py --lectures
```

Lệnh giữ dữ liệu từ vựng, shadowing và hội thoại của bản lộ trình đang dùng.

Để cập nhật tình huống Kaiwa AI (entry cuối mỗi nhóm tình huống và cuối chặng) đã `checked` hoặc `reviewed` trong `kaiwa_skill/planning/kaiwa_ai/stages/`, chạy:

```powershell
py -X utf8 tools/build_review_site.py --kaiwa-ai
```

Skill `kaiwa-ai-scenario` tự chạy lệnh này sau mỗi lần `mark`. Có thể gộp hai việc: `--lectures --kaiwa-ai`. Sau khi dựng lại toàn bộ lộ trình từ đầu (`build_review_site.py` không tham số), chạy thêm `--lectures --kaiwa-ai` để đưa bài giảng và Kaiwa AI trở lại trang. Dữ liệu bài giảng được nhúng vào HTML nên có thể xem toàn bộ ngay khi mở file.

Sau khi thay đổi lộ trình và xuất lại JSON, chạy bộ dựng trang trước khi commit và push:

```powershell
py -X utf8 tools/build_review_site.py
git add docs/index.html docs/.nojekyll
git commit -m "Update Kaiwa review site"
git push
```

Bộ dựng đọc `CURRENT_ROADMAP.json` và xác minh các bản Markdown theo manifest. GitHub chỉ phục vụ thư mục docs đã dựng sẵn. Trang ghi nhớ theme, bộ lọc và chặng gần nhất trên trình duyệt đang dùng.
