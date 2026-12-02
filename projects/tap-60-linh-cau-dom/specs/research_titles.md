# Tiêu đề — linh cẩu đốm

Skill `title-formulas` (TubeLab, chế độ miễn phí). Ratio = lượt xem ÷ trung vị video dài của chính kênh đó.
✅ = công thức đã thắng (ratio ≥ 1.5) ở chủ đề này. Không có index công thức thịnh hành toàn YouTube (cần TubeLab trả phí).

**Tiêu đề hiện tại:** Nghịch Lý Gây Tò Mò?! | Linh Cẩu Đốm | Tập 60 (45 ký tự)
- Video thắng: dài TB 60 ký tự; 5/8 để tên con vật trong 40 ký tự đầu.

| Ratio | Lượt xem | Kênh | Tiêu đề | Khuôn |
|---:|---:|---|---|---|
| 179.7 ✅ | 176,967 | Thế Giới Hoang Dã | [Khỉ Đầu Chó Đối Đầu Linh Cẩu – Trận Tử Chiến Giữa Hai Kẻ Thống Trị Sav](https://youtu.be/m507N8Zu9Hg) | Khỉ Đầu Chó Đối Đầu [CON VẬT] – Trận Tử Chiến Giữa Hai Kẻ Th |
| 39.0 ✅ | 40,900 | hoangtuhuzin | [Film 3 Cạnh tranh cùng loài của linh cẩu](https://youtu.be/eyiaQlkft3I) | Film [SỐ]Cạnh tranh cùng loài của [CON VẬT] |
| 33.7 ✅ | 60,739 | TINPHAT PAPER CO.,LTD | [Nữ hoàng Linh cẩu ( SubViet)](https://youtu.be/Fu9glK5AB9U) | Nữ hoàng [CON VẬT] ( SubViet) |
| 8.0 ✅ | 136,298 | WildCiencias | [SPOTTED HYENA VS STRIPED HYENA - Who Would Win?](https://youtu.be/SXxgNK1RjyI) | SPOTTED HYENA VS STRIPED HYENA - Who Would Win? |
| 3.8 ✅ | 73,756 | LOÀI HOANG DÃ | [Kinh điển LINH CẨU ĐỐM ĐỰC “kéo cả họ” chỉ để muốn “thịt” 1 con LỢN BƯ](https://youtu.be/xfju9TwJgoI) | Kinh điển [CON VẬT] ĐỰC “kéo cả họ” chỉ để muốn “thịt” [SỐ]c |
| 2.7 ✅ | 22,072 | Động Vật Facts | [CÁCH SỐNG SÓT nếu gặp phải LINH CẨU ĐỐM - Động Vật Facts #84](https://youtu.be/eIuNYlCbPGM) | CÁCH SỐNG SÓT nếu gặp phải [CON VẬT] - Động Vật Facts #[SỐ] |
| 2.4 ✅ | 2,885,669 | Real Science | [The Insane Biology of: The Spotted Hyena](https://youtu.be/S-b5Ue7V-DM) | The Insane Biology of: The Spotted Hyena |
| 1.5 ✅ | 29,469 | LOÀI HOANG DÃ | [Cận cảnh cuộc săn linh dương của CHÓ HOANG & Điều gì làm chúng giám tấ](https://youtu.be/sE9UAhrIZzM) | Cận cảnh cuộc săn linh dương của CHÓ HOANG & Điều gì làm chú |
| 1.3 | 25,058 | LOÀI HOANG DÃ | [Màn đối đầu “nghẹt thở” giữa LINH CẨU ĐỐM trước nhóm SƯ TỬ CÁI và trướ](https://youtu.be/rfSxZg-A5Ig) | Màn đối đầu “nghẹt thở” giữa [CON VẬT] trước nhóm SƯ TỬ CÁI  |
| 0.9 | 118,999 | POW – Thế Giới Động Vật | [Hoang Dã Châu Phi – Linh Cẩu: Kẻ Cắp Khét Tiếng Hay Cao Thủ Sinh Tồn? ](https://youtu.be/n_RnGGYbkVA) | Hoang Dã Châu Phi – [CON VẬT]: Kẻ Cắp Khét Tiếng Hay Cao Thủ |
| 0.9 | 100,631 | VFacts | [#1113 Sự Thật Đen Tối Về Linh Cẩu!](https://youtu.be/wMFjtw4K2yA) | #[SỐ]Sự Thật Đen Tối Về [CON VẬT]! |
| 0.8 | 127,212 | Vua Sư Tử - Thế giới động vật | [Sư Tử và Linh Cẩu | Cuộc Đụng Độ Của Những Kẻ Săn Mồi Ở Savannah #theg](https://youtu.be/k2Vv28-oM54) | Sư Tử và [CON VẬT] | Cuộc Đụng Độ Của Những Kẻ Săn Mồi Ở Sav |

## Việc của agent (trước `pipeline.py seo`)
1. Chọn 2-3 khuôn ✅ hợp với nghịch lý chính của tập; viết lại bằng **giọng kênh** (phần trước `| Tập N` ≤ 60 ký tự, có ?! hoặc số).
2. Ưu tiên đưa tên con vật vào 40 ký tự đầu nếu đa số video thắng làm vậy (loài ít người tìm: bán bằng nghịch lý).
3. Giữ luật kênh: **luôn có đuôi `| Tập N`** (TASTE-72, `format_long_title` tự gắn), không hứa điều video không có. Ghi tiêu đề chọn vào `seo.title`.
4. Ghi 2 phương án còn lại vào `seo.title_alternatives` để thử A/B trong Studio (Test & Compare).