# Tiêu đề — rồng komodo

Skill `title-formulas` (TubeLab, chế độ miễn phí). Ratio = lượt xem ÷ trung vị video dài của chính kênh đó.
✅ = công thức đã thắng (ratio ≥ 1.5) ở chủ đề này. Không có index công thức thịnh hành toàn YouTube (cần TubeLab trả phí).

**Tiêu đề hiện tại:** Nghịch Lý Gây Tò Mò?! | Rồng Komodo | Tập 54 (44 ký tự)
- Video thắng: dài TB 54 ký tự; 2/7 để tên con vật trong 40 ký tự đầu.

| Ratio | Lượt xem | Kênh | Tiêu đề | Khuôn |
|---:|---:|---|---|---|
| 22743.7 ✅ | 1,842,242 | Dr. Virus ASMR | [komodo dragon hunting goat secretly](https://youtu.be/2-ft8z0dFaA) | komodo dragon hunting goat secretly |
| 176.3 ✅ | 1,040,206 | khoa học khám phá | [[ VTV2 ] THẾ GIỚI ĐỘNG VẬT - RỒNG KOMODO](https://youtu.be/vM1MAy2-vGw) | [ VTV[SỐ]] THẾ GIỚI ĐỘNG VẬT - [CON VẬT] |
| 126.4 ✅ | 20,602,358 | How to Survive Show | [How To Survive a Komodo Dragon Attack](https://youtu.be/V3H2uZUDHlg) | How To Survive a Komodo Dragon Attack |
| 89.8 ✅ | 736,755 | Động Vật Facts | [6 Loài Động Vật Có Thể Đánh Bại Rồng Komodo - Động Vật Facts #77](https://youtu.be/Ra942tZ9yU4) | [SỐ]Loài Động Vật Có Thể Đánh Bại [CON VẬT] - Động Vật Facts |
| 5.5 ✅ | 369,650 | Khám Phá Lạ Kỳ | [Rồng KOMODO -Quái vật săn mồi bằng Nước Dãi kinh tởm nhất thế giới độn](https://youtu.be/tU6-S1z8_g8) | [CON VẬT] -Quái vật săn mồi bằng Nước Dãi kinh tởm nhất thế  |
| 3.0 ✅ | 1,148,582 | Brave Wilderness and iodyne | [Coyote Peterson vs. Komodo Dragon: Dangerous Face-Off!](https://youtu.be/CkwlxY1iLXo) | Coyote Peterson vs. Komodo Dragon: Dangerous Face-Off! |
| 1.9 ✅ | 1,095,031 | TED-Ed | [Can you survive a Komodo dragon bite? - Achmad Ariefiandy](https://youtu.be/0pF6ZLCxceM) | Can you survive a Komodo dragon bite? - Achmad Ariefiandy |
| 0.9 | 229,222 | Clint's Reptiles | [Komodo Dragon, The Best Pet Lizard?](https://youtu.be/HVhONGuGEZ8) | Komodo Dragon, The Best Pet Lizard? |
| 0.3 | 206,395 | James Toland | [Your Life as a Komodo Dragon](https://youtu.be/k_6S32S0QZg) | Your Life as a Komodo Dragon |
| ? | 15,732,945 | BBC Earth | [Largest Lizard on Earth | The Komodo Dragon | Deadly 60 | Indonesia | ](https://youtu.be/28FzV5OHqMU) | Largest Lizard on Earth | The Komodo Dragon | Deadly [SỐ]| I |
| ? | 4,659,897 | Kratts Series | [wild Kratts - Komodo Dragon - full episode - English - Kratts series -](https://youtu.be/mdVvlxKFfiI) | wild Kratts - Komodo Dragon - full episode - English - Kratt |
| ? | 287,509 | Block Tales - Topic | [Komodo Dragon](https://youtu.be/pMGsiGYqIJg) | Komodo Dragon |

## Việc của agent (trước `pipeline.py seo`)
1. Chọn 2-3 khuôn ✅ hợp với nghịch lý chính của tập; viết lại bằng **giọng kênh** (phần trước `| Tập N` ≤ 60 ký tự, có ?! hoặc số).
2. Ưu tiên đưa tên con vật vào 40 ký tự đầu nếu đa số video thắng làm vậy (loài ít người tìm: bán bằng nghịch lý).
3. Giữ luật kênh: **luôn có đuôi `| Tập N`** (TASTE-72, `format_long_title` tự gắn), không hứa điều video không có. Ghi tiêu đề chọn vào `seo.title`.
4. Ghi 2 phương án còn lại vào `seo.title_alternatives` để thử A/B trong Studio (Test & Compare).