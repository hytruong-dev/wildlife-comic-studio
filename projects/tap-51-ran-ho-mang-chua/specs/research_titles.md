# Tiêu đề — rắn hổ mang chúa

Skill `title-formulas` (TubeLab, chế độ miễn phí). Ratio = lượt xem ÷ trung vị video dài của chính kênh đó.
✅ = công thức đã thắng (ratio ≥ 1.5) ở chủ đề này. Không có index công thức thịnh hành toàn YouTube (cần TubeLab trả phí).

**Tiêu đề hiện tại:** Nghịch Lý Gây Tò Mò?! | Rắn Hổ Mang Chúa | Tập 51 (49 ký tự)
- Video thắng: dài TB 66 ký tự; 4/9 để tên con vật trong 40 ký tự đầu.

| Ratio | Lượt xem | Kênh | Tiêu đề | Khuôn |
|---:|---:|---|---|---|
| 561.0 ✅ | 3,085,411 | Papa Cat Life | [Rắn Hổ Mang Cắn Khỉ và Mèo Cát Đến Chết, Lửng Mật Lại Sống Sót Vì Sao?](https://youtu.be/4-h-E6M0eWU) | [CON VẬT] Mang Cắn Khỉ và Mèo Cát Đến Chết, Lửng Mật Lại Sốn |
| 357.2 ✅ | 8,750,661 | Sứ Giả Rừng Xanh | [THẢ RẮN HỔ CHÚA 21KG VÀO RỪNG - RELEASE THE KING COBRA 21KG 4 METERS V](https://youtu.be/kI4NQd6s74M) | THẢ [CON VẬT] CHÚA [SỐ] VÀO RỪNG - RELEASE THE KING COBRA [S |
| 321.0 ✅ | 1,396,534 | King Of Dangerous Animals | [Cuộc gọi khẩn cấp : phát hiện rắn hổ mang chúa bò vào chuồng gà cắn gà](https://youtu.be/Z9_mXLgtZDE) | Cuộc gọi khẩn cấp : phát hiện [CON VẬT] bò vào chuồng gà cắn |
| 317.3 ✅ | 1,872,136 | Sách đỏ Việt Nam | [Sự thật về 12 loài rắn có tên trong Sách đỏ VIệt Nam || Rắn hổ chúa ||](https://youtu.be/B8Xma2eTg7k) | Sự thật về [SỐ]loài rắn có tên trong Sách đỏ VIệt Nam || [CO |
| 109.8 ✅ | 2,690,057 | Sứ Giả Rừng Xanh | [Rắn Hổ Chúa (Hổ Mây) & Rắn Hổ Mang Thường | King Cobra and Monocled Co](https://youtu.be/NdUBmOhJrqE) | [CON VẬT] Chúa (Hổ Mây) & [CON VẬT] Mang Thường | King Cobra |
| 75.6 ✅ | 1,964,428 | Coyote Peterson | [KING COBRA - World's Deadliest Venom Milking!](https://youtu.be/Wny44DHKs9I) | KING COBRA - World's Deadliest Venom Milking! |
| 16.2 ✅ | 1,193,454 | Amazing Documentaries | [The Deadly King Cobra!](https://youtu.be/ydLMCrGJNeQ) | The Deadly King Cobra! |
| 10.8 ✅ | 2,404,747 | ĐỘNG TIIN | [While working in the fields, the man was 'TERRIFIED' to see a giant ki](https://youtu.be/_kdr4acqolY) | While working in the fields, the man was 'TERRIFIED' to see  |
| 1.6 ✅ | 1,119,581 | James Toland | [Your Life as a King Cobra](https://youtu.be/b6nKzcmUGQA) | Your Life as a King Cobra |
| ? | 5,827,736 | BBC Earth Kids | [Awesome King Cobra | Deadly 60 | BBC Earth Kids](https://youtu.be/v09NYghlEbM) | Awesome King Cobra | Deadly [SỐ]| BBC Earth Kids |
| ? | 3,210,460 | BBC Earth | [Awesome King Cobra | Deadly 60 | Series 2 | BBC Earth](https://youtu.be/SCNJiXnYBVI) | Awesome King Cobra | Deadly [SỐ]| Series [SỐ]| BBC Earth |
| ? | 1,110,587 | Little Fox - Kids Stories and Songs | [King Cobra vs. Rattlesnake: Amazing Facts About Two Cool Snakes! | Lit](https://youtu.be/Gbjj0yuOG88) | King Cobra vs. Rattlesnake: Amazing Facts About Two Cool Sna |

## Việc của agent (trước `pipeline.py seo`)
1. Chọn 2-3 khuôn ✅ hợp với nghịch lý chính của tập; viết lại bằng **giọng kênh** (phần trước `| Tập N` ≤ 60 ký tự, có ?! hoặc số).
2. Ưu tiên đưa tên con vật vào 40 ký tự đầu nếu đa số video thắng làm vậy (loài ít người tìm: bán bằng nghịch lý).
3. Giữ luật kênh: **luôn có đuôi `| Tập N`** (TASTE-72, `format_long_title` tự gắn), không hứa điều video không có. Ghi tiêu đề chọn vào `seo.title`.
4. Ghi 2 phương án còn lại vào `seo.title_alternatives` để thử A/B trong Studio (Test & Compare).