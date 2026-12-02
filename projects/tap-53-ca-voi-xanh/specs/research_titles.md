# Tiêu đề — cá voi xanh

Skill `title-formulas` (TubeLab, chế độ miễn phí). Ratio = lượt xem ÷ trung vị video dài của chính kênh đó.
✅ = công thức đã thắng (ratio ≥ 1.5) ở chủ đề này. Không có index công thức thịnh hành toàn YouTube (cần TubeLab trả phí).

**Tiêu đề hiện tại:** Nghịch Lý Gây Tò Mò?! | Cá Voi Xanh | Tập 53 (44 ký tự)
- Video thắng: dài TB 47 ký tự; 6/9 để tên con vật trong 40 ký tự đầu.

| Ratio | Lượt xem | Kênh | Tiêu đề | Khuôn |
|---:|---:|---|---|---|
| 9408.5 ✅ | 630,370 | WMM Travels | [Curious Adult Blue Whale](https://youtu.be/BFq9DhBsKi0) | Curious Adult Blue Whale |
| 1467.6 ✅ | 2,128,015 | Nguyen Hong Diep | [Loài cá voi sát thủ](https://youtu.be/KmJpGib9at8) | Loài [CON VẬT] sát thủ |
| 60.0 ✅ | 270,086 | KGH RELAX and Mr Bill Bean | [Không Giới Hạn #72: CÁ VOI BỐ ĐỜI](https://youtu.be/pXEI4iio4iM) | Không Giới Hạn #[SỐ]: [CON VẬT] BỐ ĐỜI |
| 24.7 ✅ | 767,217 | KTT world | [Cá voi xanh loại cá khổng lồ của đại dương](https://youtu.be/5RdL_EiwWoA) | [CON VẬT] loại cá khổng lồ của đại dương |
| 8.7 ✅ | 957,052 | VFacts | [#1059 Cá Voi Xanh Quá VÔ LÝ - Tại Sao Chúng Vẫn Tồn Tại?](https://youtu.be/zd2dxvjrM6A) | #[SỐ][CON VẬT] Quá VÔ LÝ - Tại Sao Chúng Vẫn Tồn Tại? |
| 8.4 ✅ | 872,710 | TIN 3 PHÚT BÍ ẨN | [Decoding the Evolutionary Secrets Behind the BLUE WHALE: The Largest C](https://youtu.be/1yDOkUvsiys) | Decoding the Evolutionary Secrets Behind the BLUE WHALE: The |
| 7.5 ✅ | 1,365,389 | Challenge Me - Hãy Thách Thức Tôi | [Cận cảnh Cá Voi Xanh Khổng Lồ đến Bình Định săn mồi](https://youtu.be/w-H2sNXQ0sA) | Cận cảnh [CON VẬT] Khổng Lồ đến Bình Định săn mồi |
| 6.0 ✅ | 311,304 | Hoạt Hình Khám Phá Khoa Học Cùng Dr.Binocs | [Bí mật TUYỆT VỜI về NHỮNG CON CÁ VOI| Vương Quốc Kiến Thức Của Binocs](https://youtu.be/VoqsFV2ffX8) | Bí mật TUYỆT VỜI về NHỮNG CON [CON VẬT]| Vương Quốc Kiến Thứ |
| 2.0 ✅ | 504,386 | National Geographic | [Blue Whale | National Geographic](https://youtu.be/-Wvwy2qpaUE) | Blue Whale | National Geographic |
| ? | 1,222,019 | BONG BONG | [🐋 BÀI HÁT CÁ VOI VUI NHỘN | VUI HỌC CÙNG CÁ VOI | CA NHẠC THIẾU NHI VU](https://youtu.be/00Tb-C9l8LY) | 🐋 BÀI HÁT [CON VẬT] VUI NHỘN | VUI HỌC CÙNG [CON VẬT] | CA N |
| ? | 852,987 | CBeebies | [Octonauts 🐳 Blue Whale Rescue | Earth Day | CBeebies](https://youtu.be/ZrSewOEnGPg) | Octonauts 🐳 Blue Whale Rescue | Earth Day | CBeebies |
| ? | 160,691 | BONG BONG | [🐳 BÀI HÁT CÁ VOI XANH VUI NHỘN | VUI HỌC CÙNG CÁ VOI XANH | CA NHẠC TH](https://youtu.be/0kQTDVs56hA) | 🐳 BÀI HÁT [CON VẬT] VUI NHỘN | VUI HỌC CÙNG [CON VẬT] | CA N |

## Việc của agent (trước `pipeline.py seo`)
1. Chọn 2-3 khuôn ✅ hợp với nghịch lý chính của tập; viết lại bằng **giọng kênh** (phần trước `| Tập N` ≤ 60 ký tự, có ?! hoặc số).
2. Ưu tiên đưa tên con vật vào 40 ký tự đầu nếu đa số video thắng làm vậy (loài ít người tìm: bán bằng nghịch lý).
3. Giữ luật kênh: **luôn có đuôi `| Tập N`** (TASTE-72, `format_long_title` tự gắn), không hứa điều video không có. Ghi tiêu đề chọn vào `seo.title`.
4. Ghi 2 phương án còn lại vào `seo.title_alternatives` để thử A/B trong Studio (Test & Compare).