# Tiêu đề — cá mập trắng

Skill `title-formulas` (TubeLab, chế độ miễn phí). Ratio = lượt xem ÷ trung vị video dài của chính kênh đó.
✅ = công thức đã thắng (ratio ≥ 1.5) ở chủ đề này. Không có index công thức thịnh hành toàn YouTube (cần TubeLab trả phí).

**Tiêu đề hiện tại:** Nghịch Lý Gây Tò Mò?! | Cá Mập Trắng | Tập 57 (45 ký tự)
- Video thắng: dài TB 63 ký tự; 2/6 để tên con vật trong 40 ký tự đầu.

| Ratio | Lượt xem | Kênh | Tiêu đề | Khuôn |
|---:|---:|---|---|---|
| 3323.6 ✅ | 11,300,346 | Soi Sáng | [Cá Mập Trắng Đã Khiến Megalodon Biến Mất Như Thế Nào?](https://youtu.be/_dRHkCHjYw0) | [CON VẬT] Đã Khiến Megalodon Biến Mất Như Thế Nào? |
| 847.2 ✅ | 20,757,341 | Discovery | [18-Foot Shark Attacks Cage | Great White Serial Killer](https://youtu.be/73PW56YHvXs) | [SỐ]-Foot Shark Attacks Cage | Great White Serial Killer |
| 107.1 ✅ | 3,372,638 | Kem Ốc Chanel | [Tổng hợp Kem Ốc Chanel bắt cá mập hung giữ, khủng long cá mập, cứu con](https://youtu.be/kQfJ0KscW4Q) | Tổng hợp Kem Ốc Chanel bắt [CON VẬT] hung giữ, khủng long [C |
| 74.6 ✅ | 6,195,317 | Nomadic Kayak Fishing | [MASSIVE GREAT WHITE SHARK HUNTS MY KAYAK! ( Terrifying SOLO Encounter ](https://youtu.be/bsZOn0R8VH8) | MASSIVE GREAT WHITE SHARK HUNTS MY KAYAK! ( Terrifying SOLO  |
| 16.4 ✅ | 4,188,777 | National Geographic | [Great White Shark | National Geographic](https://youtu.be/O2FInaOCqoo) | Great White Shark | National Geographic |
| 10.2 ✅ | 3,561,848 | BBC Earth | [Great White Shark Attack and Breach | Planet Earth | BBC Earth](https://youtu.be/Qzxy3GtSzt0) | Great White Shark Attack and Breach | Planet Earth | BBC Ear |
| ? | 217,300,649 | Pinkfong! Cá mập con - Nhạc thiếu nhi | [Cá Mập Con 🦈  Baby Shark Dance | + Tuyển tập | Pinkfong! - Nhạc thiếu ](https://youtu.be/mhrGj4ZAuyY) | [CON VẬT] Con 🦈  Baby Shark Dance | + Tuyển tập | Pinkfong!  |
| ? | 73,101,075 | VaniMani Tiếng Việt | [Cá mập trong hồ bơi | Phiêu lưu dành cho trẻ em 🦈🏊‍♂️](https://youtu.be/UWjOh5y6WZc) | [CON VẬT] trong hồ bơi | Phiêu lưu dành cho trẻ em 🦈🏊‍♂️ |
| ? | 35,118,462 | JunyTony - Kids Songs & Stories | [Great White Shark vs. Orca Rematch! | Who Will Be the Winner? | Animal](https://youtu.be/v2_gvi5AoCc) | Great White Shark vs. Orca Rematch! | Who Will Be the Winner |
| ? | 34,076,422 | Little Fox - Kids Stories and Songs | [Meet the Animals | Great White Shark | Wild Animals | Stories for Kind](https://youtu.be/64HZet6ei8k) | Meet the Animals | Great White Shark | Wild Animals | Storie |
| ? | 14,152,179 | Nat Geo Kids | [World's Biggest Great White Full Episode | Nat Geo Kids](https://youtu.be/v0Iom_DPJZo) | World's Biggest Great White Full Episode | Nat Geo Kids |
| ? | 4,526,547 | Pinkfong! Cá mập con - Nhạc thiếu nhi | [Robot Cá Mập Con | Tháng của Cá Mập Con | Baby Shark Pinkfong - Nhạc t](https://youtu.be/DV7OFrse1hs) | Robot [CON VẬT] Con | Tháng của [CON VẬT] Con | Baby Shark P |

## Việc của agent (trước `pipeline.py seo`)
1. Chọn 2-3 khuôn ✅ hợp với nghịch lý chính của tập; viết lại bằng **giọng kênh** (phần trước `| Tập N` ≤ 60 ký tự, có ?! hoặc số).
2. Ưu tiên đưa tên con vật vào 40 ký tự đầu nếu đa số video thắng làm vậy (loài ít người tìm: bán bằng nghịch lý).
3. Giữ luật kênh: **luôn có đuôi `| Tập N`** (TASTE-72, `format_long_title` tự gắn), không hứa điều video không có. Ghi tiêu đề chọn vào `seo.title`.
4. Ghi 2 phương án còn lại vào `seo.title_alternatives` để thử A/B trong Studio (Test & Compare).