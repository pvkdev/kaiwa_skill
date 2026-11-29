# Ghi chú biên tập – N5_いつ・いつですか_v01_r01

> Nhật ký sản xuất do AI tự ghi. Người dùng **không cần đọc**. **KHÔNG tải lên NotebookLM.**

- Mẫu: いつ／いつですか – Hỏi khi nào hoặc mở thời điểm
- Cấp độ: N5
- Phiên bản quy tắc: 7.2.0
- Ngày tạo: 2026-11-29
- Công cụ AI / model: Codex – GPT-6

## 1. Phân tích bài gốc

- Nguồn có いつ ở câu hỏi trực tiếp, いつですか／いつでしたか và các kết hợp から・まで・までに・頃. Giữ thêm tự hỏi và gián tiếp. Chương 3.4 giảng thời điểm bất kỳ hoặc so qua các năm, cùng いつでも và いつ Vても.
- Các cụm いつか, いつも, いつからともなく và いつの間にか xuất hiện thành nhóm từ vựng ở cuối nguồn. Đặt sau các cách dùng, mỗi cụm giữ 1–3 ví dụ.
- Các lượt thoại không có いつ là ngữ cảnh của ví dụ kế. Bỏ dấu ngoặc vai thoại bao ngoài khi tách câu, giữ nguyên lời Nhật bên trong.

| Cách dùng | Ví dụ bài gốc | Đã chọn | Ví dụ [MỚI] | Tổng |
| --- | --- | --- | --- | --- |
| 3.1 Hỏi thời điểm trực tiếp | 7 | 5 | 1 | 6 |
| 3.2 Hỏi lúc bắt đầu, điểm kết thúc hoặc hạn | 7 | 5 | 0 | 5 |
| 3.3 Giữ thời điểm chưa biết trong lời tự hỏi hoặc câu gián tiếp | 4 | 4 | 0 | 4 |
| 3.4 Nêu thời điểm bất kỳ hoặc kết quả thường gặp mỗi lần | 5 | 5 | 0 | 5 |
| 3.5 いつか | 2 | 2 | 0 | 2 |
| 3.6 いつも | 2 | 2 | 0 | 2 |
| 3.7 いつからともなく | 1 | 1 | 0 | 1 |
| 3.8 いつの間にか | 4 | 3 | 0 | 3 |

### Bảng phủ ví dụ

| Ví dụ | Phần | Cấu trúc | Nguồn |
| --- | --- | --- | --- |
| 1 | 3.1 | 1 | Gốc 2, hỏi hành động đã qua |
| 2 | 3.1 | 2 | Gốc 3, hỏi thời điểm một dịp |
| 3 | 3.1 | 1 | Gốc 4, hỏi việc tương lai |
| 4 | 3.1 | 4 | Gốc 14, hỏi chọn thời điểm thuận tiện |
| 5 | 3.1 | 4 | Gốc 16, bỏ khoảng trắng ở lời thoại |
| 6 | 3.1 | 3 | MỚI – cấu trúc nguồn có いつでしたか nhưng thiếu câu hoàn chỉnh |
| 7 | 3.2 | 5 | Gốc 8, mốc đầu của kỳ nghỉ |
| 8 | 3.2 | 6 | Gốc 9, hỏi mốc biết tin |
| 9 | 3.2 | 6 | Gốc 10, hỏi xấp xỉ lịch sự |
| 10 | 3.2 | 7 | Gốc 11, đích của quãng mượn |
| 11 | 3.2 | 8 | Gốc 24, hỏi hạn chót, bổ sung dấu kết |
| 12 | 3.3 | 9 | Gốc 1, tự hỏi |
| 13 | 3.3 | 10 | Gốc 6, câu hỏi nằm trong câu kể |
| 14 | 3.3 | 9 | Gốc 12, tự hỏi với sắc thái sốt ruột |
| 15 | 3.3 | 9 | Gốc 22, tự hỏi và nhận xét, thêm dấu kết |
| 16 | 3.4 | 11 | Gốc 25, mỗi lần nhìn, thêm dấu kết |
| 17 | 3.4 | 11 | Gốc 29, giữ một câu trong hai cách nói gần trùng ở 28–29 |
| 18 | 3.4 | 12 | Gốc 30, nhận xét theo mọi thời điểm |
| 19 | 3.4 | 12 | Gốc 31, mở giờ cho người được mời |
| 20 | 3.4 | 13 | Gốc 32, so thời điểm giữa các năm |
| 21 | 3.5 | – | Gốc 33, ước muốn chưa chốt ngày |
| 22 | 3.5 | – | Gốc 34, dự định chưa có mốc |
| 23 | 3.6 | – | Gốc 35, thói quen |
| 24 | 3.6 | – | Gốc 36, dạng có の |
| 25 | 3.7 | – | Gốc 37, không rõ mốc đầu |
| 26 | 3.8 | – | Gốc 38, nhận ra một thay đổi |
| 27 | 3.8 | – | Gốc 39, nhận ra quan hệ đã đổi |
| 28 | 3.8 | – | Gốc 40, không nhận ra thời gian trôi |

## 2. Lỗi đã tự sửa trong bài gốc

| # | Trước | Sau | Lý do |
| --- | --- | --- | --- |
| 1 | いつの間にか来ていたのね。 → Cậu đến từ lúc nào thế. | Ủa, cậu đến lúc nào mà mình không hay nhỉ. | いつの間にか ở đây cho biết người nói không hay lúc việc đến diễn ra. のね là lời chợt nhận ra. |
| 2 | ご主人のお帰りはいつ頃になりますか。 → Chồng chị khoảng khi nào thì sẽ về? | Chồng chị sẽ về khoảng khi nào ạ? | Giữ sắc thái nhã nhặn của お帰り và nghĩa xấp xỉ của 頃. |
| 3 | お立ちになる là bay sang Mỹ | Khởi hành đi Mỹ nếu dùng ví dụ này | お立ちになる không tự mang nghĩa đi bằng máy bay. Chọn câu trực tiếp dễ hơn nên không đọc ví dụ. |

## 3. Ví dụ được chọn, bị lược, [MỚI]

| Loại | Câu Nhật | Lý do |
| --- | --- | --- |
| Chọn | あなたはいつ日本へ来ましたか。 | Gốc 2, hỏi hành động đã qua |
| Chọn | あなたの誕生日はいつですか。 | Gốc 3, hỏi thời điểm một dịp |
| Chọn | いつ国へ帰りますか。 | Gốc 4, hỏi việc tương lai |
| Chọn | そうだね、いつがいい？ | Gốc 14, hỏi chọn thời điểm thuận tiện |
| Chọn | ほんと？いつの話？ | Gốc 16, bỏ khoảng trắng ở lời thoại |
| MỚI | 試験はいつでしたか。 | MỚI – cấu trúc nguồn có いつでしたか nhưng thiếu câu hoàn chỉnh |
| Chọn | 夏休みはいつから始まるのですか。 | Gốc 8, mốc đầu của kỳ nghỉ |
| Chọn | あなたはそのことをいつ頃知ったのですか。 | Gốc 9, hỏi mốc biết tin |
| Chọn | ご主人のお帰りはいつ頃になりますか。 | Gốc 10, hỏi xấp xỉ lịch sự |
| Chọn | この本はいつまで借りられますか。 | Gốc 11, đích của quãng mượn |
| Chọn | はい、いつまでにやればいいでしょうか。 | Gốc 24, hỏi hạn chót, bổ sung dấu kết |
| Chọn | 彼はいつ来るのだろう。 | Gốc 1, tự hỏi |
| Chọn | いつ退院できるかまだ見当がつかない。 | Gốc 6, câu hỏi nằm trong câu kể |
| Chọn | 彼は一体いつまで寝ている気だろう。 | Gốc 12, tự hỏi với sắc thái sốt ruột |
| Chọn | まったく、いつまで粘るつもりかしらね。 | Gốc 22, tự hỏi và nhận xét, thêm dấu kết |
| Chọn | あの人はいつ見ても元気ですね。 | Gốc 25, mỗi lần nhìn, thêm dấu kết |
| Chọn | あの店はいつ行ってもすいている。 | Gốc 29, giữ một câu trong hai cách nói gần trùng ở 28–29 |
| Chọn | 彼はいつでもにこにこしている。 | Gốc 30, nhận xét theo mọi thời điểm |
| Chọn | いつでもいいですから一度うちへ遊びに来てください。 | Gốc 31, mở giờ cho người được mời |
| Chọn | いつの年よりも初雪が降るのが早かった。 | Gốc 32, so thời điểm giữa các năm |
| Chọn | いつか留学したいわ。 | Gốc 33, ước muốn chưa chốt ngày |
| Chọn | いつか日本へ旅行に行きたいです。 | Gốc 34, dự định chưa có mốc |
| Chọn | 彼はいつも６時半に起きてジョギングする。 | Gốc 35, thói quen |
| Chọn | 彼が遅刻するのはいつものことだ。 | Gốc 36, dạng có の |
| Chọn | 私たちはいつからともなく親しく付き合うようになっていた。 | Gốc 37, không rõ mốc đầu |
| Chọn | 火はいつの間にか消えていた。 | Gốc 38, nhận ra một thay đổi |
| Chọn | そうして私たちはいつの間にか友達になっていた。 | Gốc 39, nhận ra quan hệ đã đổi |
| Chọn | 夏休みもいつの間にか過ぎてしまった。 | Gốc 40, không nhận ra thời gian trôi |
| Lược | いつ結婚したんですか。／アメリカへはいつお立ちになりますか？ | Cùng khung hỏi trực tiếp với V, khó hơn về từ. |
| Lược | ほんとに？いつから？／いつからこのアパートに住んでるの？ | Cùng hỏi mốc đầu. Chọn ví dụ kỳ nghỉ có cả động từ bắt đầu. |
| Lược | うん、いつ行ってもすいてるもんな | Gần trùng ví dụ 29. Chọn câu hoàn chỉnh về quán. |
| Lược | あれ、いつの間にか来ていたのね | Cùng nhóm nhận ra muộn. Lược vì đã giữ ba ví dụ và ghi lỗi bản dịch. |
| Lược | 今度みんなで集まらない？／この間、君の家に行ったけど留守だったね／またタクシー料金が上がるみたいだね／この秋で、もう２年になるかな／あのセールスマン、帰りそうにないわね／木村君、この書類、ワープロで整理しておいて／本当。生まれついての営業マンっていう感じだな／あの店、あんまりはやってないみたいだね | Các lượt làm bối cảnh, không có いつ. Dùng phần cần thiết vào cảnh tương ứng. |

## 4. Quyết định đã tự đưa ra

- Chọn Sena thay Kenji vì Kenji đã xuất hiện ở một bài mới trong lượt này. Cảnh cửa phòng khóa dẫn tới câu hỏi lịch mới.
- Tách いつまでに khỏi いつまで để thấy hạn và điểm cuối của quãng. Thêm câu いつでしたか vì nguồn chỉ có khung.
- Tách いつか, いつも, いつからともなく và いつの間にか theo nhóm ở cuối bài gốc. Thêm dấu kết cho các câu thoại còn thiếu sau khi bỏ ngoặc bao ngoài.

## 5. Kết quả kiểm tra

- Tự thẩm định: Đã soát 28 ví dụ, bốn câu mẫu, câu bẫy và câu kết. Kiểm các giới hạn thời gian, bốn cụm cố định và cách hỏi lại mốc đã qua.
- validate.py: ĐẠT – 1 cảnh báo.
- Cảnh báo được giữ lại và lý do: Phần TuyChinh tự sinh dài 4.151 ký tự. Giữ bản sinh theo công cụ để còn đủ chỉ dẫn cho bốn chương và bốn cụm.
