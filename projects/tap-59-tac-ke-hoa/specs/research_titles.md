# Tiêu đề — tắc kè hoa

Skill `title-formulas` (TubeLab, chế độ miễn phí). Ratio = lượt xem ÷ trung vị video dài của chính kênh đó.
✅ = công thức đã thắng (ratio ≥ 1.5) ở chủ đề này. Không có index công thức thịnh hành toàn YouTube (cần TubeLab trả phí).

**Tiêu đề hiện tại:** Nghịch Lý Gây Tò Mò?! | Tắc Kè Hoa | Tập 59 (43 ký tự)
- Video thắng: dài TB 45 ký tự; 2/7 để tên con vật trong 40 ký tự đầu.

| Ratio | Lượt xem | Kênh | Tiêu đề | Khuôn |
|---:|---:|---|---|---|
| 439.9 ✅ | 21,554,189 | The Animal Box Office | [Chameleon Changing Color](https://youtu.be/ioblgpA5eTo) | Chameleon Changing Color |
| 182.3 ✅ | 13,031,395 | Săn bắt và hái lượm | [Bắt tắc kè trong khe tường, Đi tìm tắc kè khổng lồ với hy vọng đổi đời](https://youtu.be/c43sl59bUfk) | Bắt [CON VẬT] trong khe tường, Đi tìm [CON VẬT] khổng lồ với |
| 55.8 ✅ | 49,815,981 | Culture Club | [Culture Club - Karma Chameleon](https://youtu.be/5MdOYG4SZjM) | Culture Club - Karma Chameleon |
| 28.1 ✅ | 2,007,102 | Săn bắt và hái lượm | [Cách thuần phục tắc kè (how to tame a tokay gecko)](https://youtu.be/cmIXJ4_TIwI) | Cách thuần phục [CON VẬT] (how to tame a tokay gecko) |
| 9.5 ✅ | 921,502 | WhackyCast | [Becoming a CHAMELEON in VR](https://youtu.be/qxbd7KYVYlc) | Becoming a CHAMELEON in VR |
| 2.1 ✅ | 2,474,007 | CaseOh | [This Game Got Me Addicted… (Meccha Chameleon)](https://youtu.be/l1HyLlgbygE) | This Game Got Me Addicted… (Meccha Chameleon) |
| 2.0 ✅ | 5,092,365 | MoreSidemen | [ALL THE SIDEMEN FINALLY PLAY MECCHA CHAMELEON](https://youtu.be/4Q4TuAzkz4k) | ALL THE SIDEMEN FINALLY PLAY MECCHA CHAMELEON |
| 1.4 | 1,647,813 | Jynxzi Live | [This Game is Hilarious (Meccha Chameleon)](https://youtu.be/OUP1q7gkBTU) | This Game is Hilarious (Meccha Chameleon) |
| ? | 22,348,075 | Illuminated Films | [The Mixed-Up Chameleon (The Very Hungry Caterpillar & Other Stories) |](https://youtu.be/FrmZeXf7ScU) | The Mixed-Up Chameleon (The Very Hungry Caterpillar & Other  |
| ? | 21,026,219 | PapaKids ViệtNam | [Chú Tắc Kè Hoa – Nhạc Thiếu Nhi Vui Nhộn Cho Bé Thư Giãn | Hoạt Hình T](https://youtu.be/ts-zA-B12Yk) | Chú [CON VẬT] – Nhạc Thiếu Nhi Vui Nhộn Cho Bé Thư Giãn | Ho |
| ? | 3,960,751 | Miraculous Ladybug | [MIRACULOUS | 🐞 CHAMELEON 🐾 | FULL EPISODE ▶️ Season 3 Episode 1](https://youtu.be/1rYcox3EUUA) | MIRACULOUS | 🐞 CHAMELEON 🐾 | FULL EPISODE ▶️ Season [SỐ]Epis |
| ? | 2,361,823 | RUBII | [Chameleon](https://youtu.be/YgXVf7Q4xPU) | Chameleon |

## Việc của agent (trước `pipeline.py seo`)
1. Chọn 2-3 khuôn ✅ hợp với nghịch lý chính của tập; viết lại bằng **giọng kênh** (phần trước `| Tập N` ≤ 60 ký tự, có ?! hoặc số).
2. Ưu tiên đưa tên con vật vào 40 ký tự đầu nếu đa số video thắng làm vậy (loài ít người tìm: bán bằng nghịch lý).
3. Giữ luật kênh: **luôn có đuôi `| Tập N`** (TASTE-72, `format_long_title` tự gắn), không hứa điều video không có. Ghi tiêu đề chọn vào `seo.title`.
4. Ghi 2 phương án còn lại vào `seo.title_alternatives` để thử A/B trong Studio (Test & Compare).