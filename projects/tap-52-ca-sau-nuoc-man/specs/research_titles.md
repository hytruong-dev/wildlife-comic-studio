# Tiêu đề — cá sấu nước mặn

Skill `title-formulas` (TubeLab, chế độ miễn phí). Ratio = lượt xem ÷ trung vị video dài của chính kênh đó.
✅ = công thức đã thắng (ratio ≥ 1.5) ở chủ đề này. Không có index công thức thịnh hành toàn YouTube (cần TubeLab trả phí).

**Tiêu đề hiện tại:** Nghịch Lý Gây Tò Mò?! | Cá Sấu Nước Mặn | Tập 52 (48 ký tự)
- Video thắng: dài TB 61 ký tự; 7/9 để tên con vật trong 40 ký tự đầu.

| Ratio | Lượt xem | Kênh | Tiêu đề | Khuôn |
|---:|---:|---|---|---|
| 352.2 ✅ | 25,182,133 | Săn bắt và hái lượm | [Nơi ở mới của cá sấu, cho cá sấu ăn (Phần 2) | Crocodile’ new home, fe](https://youtu.be/_VZmHnYeWhU) | Nơi ở mới của [CON VẬT], cho [CON VẬT] ăn (Phần [SỐ]) | Croc |
| 259.6 ✅ | 1,869,423 | Khoa học - Đời sống | [ĐỘNG VẬT SĂN MỒI - CÁ SẤU](https://youtu.be/46u2gx4fj-A) | ĐỘNG VẬT SĂN MỒI - [CON VẬT] |
| 139.3 ✅ | 167,188 | Null Seek | [Vũ Khí Chết Chóc Nào Khiến Cá Sấu Nước Mặn Thống Trị Vùng Nước?](https://youtu.be/rO_ogBuTDXY) | Vũ Khí Chết Chóc Nào Khiến [CON VẬT] Thống Trị Vùng Nước? |
| 32.0 ✅ | 262,012 | Động Vật Facts | [Top 10 Con Cá Sấu Lớn Nhất Trên Thế Giới - Động Vật Facts #133](https://youtu.be/QQfD5Ez7sSU) | Top [SỐ]Con [CON VẬT] Lớn Nhất Trên Thế Giới - Động Vật Fact |
| 29.5 ✅ | 383,922 | Hồ Sơ Thế Giới | [Tại Sao Cá Sấu Nước Mặn Là Nỗi Sợ Không Có Hồi Kết](https://youtu.be/Vz6CmVt7d2U) | Tại Sao [CON VẬT] Là Nỗi Sợ Không Có Hồi Kết |
| 17.0 ✅ | 111,568 | UltrexShare | [CÁ SẤU SÔNG NIN (NILE) - CƠN Á.C MỘNG CỦA HÀNG TRIỆU ĐỘNG VẬT MÙA DI C](https://youtu.be/rovJdzDgbQw) | [CON VẬT] SÔNG NIN (NILE) - CƠN Á.C MỘNG CỦA HÀNG TRIỆU ĐỘNG |
| 12.9 ✅ | 120,090 | Wild Planet | [Animal Nature Documentary - Australian Saltwater Crocodile | Wild Plan](https://youtu.be/h5USwEXkI0o) | Animal Nature Documentary - Australian Saltwater Crocodile | |
| 3.0 ✅ | 3,566,415 | Real Science | [The Insane Biology of: The Saltwater Crocodile](https://youtu.be/Z5rCogD4e2k) | The Insane Biology of: The Saltwater Crocodile |
| 1.7 ✅ | 111,225 | SAMURICE | [Loài bò sát MẠNH NHẤT hiện nay - Cá Sấu  | TIÊU ĐIỂM THÚ | SAMURICE](https://youtu.be/3O73-72MToU) | Loài bò sát MẠNH NHẤT hiện nay - [CON VẬT]  | TIÊU ĐIỂM THÚ  |
| 0.9 | 215,896 | Clint's Reptiles | [Saltwater Crocodile, The Best Pet Reptile?](https://youtu.be/O31vhWW3rcQ) | Saltwater Crocodile, The Best Pet Reptile? |
| ? | 7,000,475 | Octonauts | [Octonauts - The Saltwater Crocodile | Cartoons for Kids | Underwater S](https://youtu.be/K-j7WPSknNc) | Octonauts - The Saltwater Crocodile | Cartoons for Kids | Un |
| ? | 3,961,799 | Nat Geo Kids | [Swimming with a Giant Saltwater Crocodile | Fearless Adventures with J](https://youtu.be/rnLMax5LjXY) | Swimming with a Giant Saltwater Crocodile | Fearless Adventu |

## Việc của agent (trước `pipeline.py seo`)
1. Chọn 2-3 khuôn ✅ hợp với nghịch lý chính của tập; viết lại bằng **giọng kênh** (phần trước `| Tập N` ≤ 60 ký tự, có ?! hoặc số).
2. Ưu tiên đưa tên con vật vào 40 ký tự đầu nếu đa số video thắng làm vậy (loài ít người tìm: bán bằng nghịch lý).
3. Giữ luật kênh: **luôn có đuôi `| Tập N`** (TASTE-72, `format_long_title` tự gắn), không hứa điều video không có. Ghi tiêu đề chọn vào `seo.title`.
4. Ghi 2 phương án còn lại vào `seo.title_alternatives` để thử A/B trong Studio (Test & Compare).