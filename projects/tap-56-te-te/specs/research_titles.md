# Tiêu đề — tê tê

Skill `title-formulas` (TubeLab, chế độ miễn phí). Ratio = lượt xem ÷ trung vị video dài của chính kênh đó.
✅ = công thức đã thắng (ratio ≥ 1.5) ở chủ đề này. Không có index công thức thịnh hành toàn YouTube (cần TubeLab trả phí).

**Tiêu đề hiện tại:** Nghịch Lý Gây Tò Mò?! | Tê Tê | Tập 56 (38 ký tự)
- Video thắng: dài TB 67 ký tự; 7/11 để tên con vật trong 40 ký tự đầu.

| Ratio | Lượt xem | Kênh | Tiêu đề | Khuôn |
|---:|---:|---|---|---|
| 10512.7 ✅ | 44,679,163 | Wild is Life Trust Zimbabwe Elephant Nursery | [Pangolin Birth](https://youtu.be/h9zXgZs0YZk) | Pangolin Birth |
| 125.6 ✅ | 9,481,481 | Thắng Tê Tê zz | [ThắnG Tê Tê Giả Làm Ông Nội Tóm Gọn 4 Tên Phá Phách | Grandpa And Gran](https://youtu.be/2C202XujHKo) | ThắnG [CON VẬT] Giả Làm Ông Nội Tóm Gọn [SỐ]Tên Phá Phách |  |
| 75.4 ✅ | 478,664 | VTV24 | [Loài Tê tê có nguy cơ tuyệt chủng tại Việt Nam | VTV24](https://youtu.be/dBTbYa6HBlg) | Loài [CON VẬT] có nguy cơ tuyệt chủng tại Việt Nam | VTV[SỐ] |
| 51.4 ✅ | 3,469,047 | Nat Geo Animals | [Pangolin | World's Weirdest](https://youtu.be/gz4HXyxcess) | Pangolin | World's Weirdest |
| 45.2 ✅ | 8,301,198 | Hello ThắnG Tê Tê | [SÚNG NERF 100 NGHÌN VỚI 500 NGHÌN VỚI 1 TRIỆU CUỘC THI TÌM RA VUA SÁT ](https://youtu.be/LcIXtaXQdhY) | SÚNG NERF [SỐ]NGHÌN VỚI [SỐ]NGHÌN VỚI [SỐ]TRIỆU CUỘC THI TÌM |
| 40.8 ✅ | 3,083,721 | Thắng Tê Tê zz | [NẾU THẮNG TÊ TÊ SỞ HỮU NGƯỜI ĐÁ NGƯỜI RỪNG ĐỘI QUÂN ĐÔNG NHẤT TRONG ST](https://youtu.be/O5xxoS2o_N4) | NẾU THẮNG [CON VẬT] SỞ HỮU NGƯỜI ĐÁ NGƯỜI RỪNG ĐỘI QUÂN ĐÔNG |
| 30.9 ✅ | 2,332,110 | Thắng Tê Tê zz | [THẮNG TÊ TÊ NÂNG CẤP XE TĂNG SẮT LÊN XE TĂNG BẠCH KIM BẮN RA 1000 ROCK](https://youtu.be/TIcX4ZHofzM) | THẮNG [CON VẬT] NÂNG CẤP XE TĂNG SẮT LÊN XE TĂNG BẠCH KIM BẮ |
| 16.7 ✅ | 3,059,174 | Hello ThắnG Tê Tê | [THẮNG TÊ TÊ HẰNG NGA SỐNG Ở CĂN PHÒNG BÍ MẬT TRONG TỦ QUẦN ÁO CÙNG Ten](https://youtu.be/JBT98o7LqHE) | THẮNG [CON VẬT] HẰNG NGA SỐNG Ở CĂN PHÒNG BÍ MẬT TRONG TỦ QU |
| 14.8 ✅ | 1,116,004 | Thắng Tê Tê zz | [ThắnG Tê Tê Chế Tạo Siêu Xe Tăng Chiến Đấu Từ Những Hạt Bi Sắt Xe Của ](https://youtu.be/Ct5m75IbnFg) | ThắnG [CON VẬT] Chế Tạo Siêu Xe Tăng Chiến Đấu Từ Những Hạt  |
| 12.9 ✅ | 1,158,819 | The Dodo | [Rescued Baby Pangolin Loves Piggyback Rides | The Dodo Wild Hearts](https://youtu.be/VWukJh_fWpQ) | Rescued Baby Pangolin Loves Piggyback Rides | The Dodo Wild  |
| 2.6 ✅ | 475,790 | Hello ThắnG Tê Tê | [Thắng Tê Tê Dùng Flycam Phát Hiện Thủy Quái EL GRAN MAJA Có Thật ?](https://youtu.be/xygx8cTvYXo) | Thắng [CON VẬT] Dùng Flycam Phát Hiện Thủy Quái EL GRAN MAJA |
| 0.6 | 714,469 | Real Science | [The Insane Biology of: The Pangolin](https://youtu.be/q1O5B8I6cXs) | The Insane Biology of: The Pangolin |

## Việc của agent (trước `pipeline.py seo`)
1. Chọn 2-3 khuôn ✅ hợp với nghịch lý chính của tập; viết lại bằng **giọng kênh** (phần trước `| Tập N` ≤ 60 ký tự, có ?! hoặc số).
2. Ưu tiên đưa tên con vật vào 40 ký tự đầu nếu đa số video thắng làm vậy (loài ít người tìm: bán bằng nghịch lý).
3. Giữ luật kênh: **luôn có đuôi `| Tập N`** (TASTE-72, `format_long_title` tự gắn), không hứa điều video không có. Ghi tiêu đề chọn vào `seo.title`.
4. Ghi 2 phương án còn lại vào `seo.title_alternatives` để thử A/B trong Studio (Test & Compare).