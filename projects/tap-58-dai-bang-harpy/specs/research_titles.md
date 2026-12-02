# Tiêu đề — đại bàng harpy

Skill `title-formulas` (TubeLab, chế độ miễn phí). Ratio = lượt xem ÷ trung vị video dài của chính kênh đó.
✅ = công thức đã thắng (ratio ≥ 1.5) ở chủ đề này. Không có index công thức thịnh hành toàn YouTube (cần TubeLab trả phí).

**Tiêu đề hiện tại:** Nghịch Lý Gây Tò Mò?! | Đại Bàng Harpy | Tập 58 (47 ký tự)
- Video thắng: dài TB 59 ký tự; 5/11 để tên con vật trong 40 ký tự đầu.

| Ratio | Lượt xem | Kênh | Tiêu đề | Khuôn |
|---:|---:|---|---|---|
| 862.5 ✅ | 4,355,453 | Jimi Channel | [Đại Bàng Harpy Săn Mồi](https://youtu.be/yGa6CKujjko) | [CON VẬT] Săn Mồi |
| 337.1 ✅ | 337,127 | Lười Khám Phá | [TOP 10 Loài Chim Đại Bàng LỚN NHẤT và MẠNH MẼ NHẤT Thế Giới - Xứng Dan](https://youtu.be/he6dejSTjrE) | TOP [SỐ]Loài Chim [CON VẬT] LỚN NHẤT và MẠNH MẼ NHẤT Thế Giớ |
| 112.8 ✅ | 439,932 | Real Wild | [The Amazing Harpy Eagle | Animal River Challenge | Real Wild](https://youtu.be/C8VEOx5kM0M) | The Amazing Harpy Eagle | Animal River Challenge | Real Wild |
| 68.1 ✅ | 4,596,541 | Khám Phá Lạ Kỳ | [⚠️ 7 khoảnh khắc săn mồi của Đại Bàng vô tình được camera ghi lại](https://youtu.be/x9n1z4pU_Qs) | ⚠️ [SỐ]khoảnh khắc săn mồi của [CON VẬT] vô tình được camera |
| 22.9 ✅ | 185,884 | Hóng Khám Phá | [ĐẠI BÀNG ĐẦU TRẮNG VS ĐẠI BÀNG HARPY | Con Nào Sẽ Thắng - Và Đáng Sợ N](https://youtu.be/t3MOe6KIG9E) | [CON VẬT] ĐẦU TRẮNG VS [CON VẬT] | Con Nào Sẽ Thắng - Và Đán |
| 17.7 ✅ | 2,074,001 | Inside The WILD | [Harpy Eagle vs Sloth: The Eagle Expected Prey… But the Sloth Surprised](https://youtu.be/DXiWUUSb-Eo) | Harpy Eagle vs Sloth: The Eagle Expected Prey… But the Sloth |
| 9.6 ✅ | 134,851 | Bound | [Why it Sucks To Be Born As a Harpy Eagle](https://youtu.be/Vg2iqFhbEtE) | Why it Sucks To Be Born As a Harpy Eagle |
| 6.0 ✅ | 324,942 | Nhật Ký Hoang Dã | [Đại Bàng Harpy - Vị Vua Bầu Trời Amazon | Khám Phá Thế Giới Động Vật H](https://youtu.be/xarp30Yd_bI) | [CON VẬT] - Vị Vua Bầu Trời Amazon | Khám Phá Thế Giới Động  |
| 6.0 ✅ | 134,809 | WAY AWAY | [Harpy Eagle Feeding (4k)[bonus video]](https://youtu.be/mMwwCKSnfws) | Harpy Eagle Feeding ([SỐ]k)[bonus video] |
| 4.9 ✅ | 1,715,495 | BBC Earth | [Inside a Harpy Eagle Nest | Ultimate Killers | BBC Earth](https://youtu.be/T55VjkSWcMQ) | Inside a Harpy Eagle Nest | Ultimate Killers | BBC Earth |
| 2.8 ✅ | 3,322,439 | Real Science | [The Insane Biology of: The Harpy Eagle](https://youtu.be/R1HAEGyk4Co) | The Insane Biology of: The Harpy Eagle |
| 0.2 | 150,793 | James Toland | [Your Life as a Harpy Eagle](https://youtu.be/CSqiUa77dwE) | Your Life as a Harpy Eagle |

## Việc của agent (trước `pipeline.py seo`)
1. Chọn 2-3 khuôn ✅ hợp với nghịch lý chính của tập; viết lại bằng **giọng kênh** (phần trước `| Tập N` ≤ 60 ký tự, có ?! hoặc số).
2. Ưu tiên đưa tên con vật vào 40 ký tự đầu nếu đa số video thắng làm vậy (loài ít người tìm: bán bằng nghịch lý).
3. Giữ luật kênh: **luôn có đuôi `| Tập N`** (TASTE-72, `format_long_title` tự gắn), không hứa điều video không có. Ghi tiêu đề chọn vào `seo.title`.
4. Ghi 2 phương án còn lại vào `seo.title_alternatives` để thử A/B trong Studio (Test & Compare).