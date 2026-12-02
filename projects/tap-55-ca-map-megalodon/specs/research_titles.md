# Tiêu đề — cá mập megalodon

Skill `title-formulas` (TubeLab, chế độ miễn phí). Ratio = lượt xem ÷ trung vị video dài của chính kênh đó.
✅ = công thức đã thắng (ratio ≥ 1.5) ở chủ đề này. Không có index công thức thịnh hành toàn YouTube (cần TubeLab trả phí).

**Tiêu đề hiện tại:** Megalodon: Ai Đã Hạ Sát Quái Vật Biển 60 Tấn?! | Tập 55 (55 ký tự)
- Video thắng: dài TB 65 ký tự; 1/12 để tên con vật trong 40 ký tự đầu.

| Ratio | Lượt xem | Kênh | Tiêu đề | Khuôn |
|---:|---:|---|---|---|
| 2747.4 ✅ | 6,868,416 | Top 5 Best | [10 Recordings of the Megalodon That May Prove It Exists](https://youtu.be/nnSdjyT1Eqg) | [SỐ]Recordings of the Megalodon That May Prove It Exists |
| 2394.7 ✅ | 8,142,094 | Soi Sáng | [Sẽ Ra Sao Nếu Megalodon Chạm Trán Với Loài Trăn Lớn Nhất](https://youtu.be/GDJcQUxXqcQ) | Sẽ Ra Sao Nếu Megalodon Chạm Trán Với Loài Trăn Lớn Nhất |
| 1391.8 ✅ | 4,732,273 | Soi Sáng | [Sẽ Ra Sao Nếu Megalodon Gặp Loài Cá Có Lực Cắn Khủng Nhất](https://youtu.be/bPzOjxRJvmA) | Sẽ Ra Sao Nếu Megalodon Gặp Loài Cá Có Lực Cắn Khủng Nhất |
| 694.1 ✅ | 24,294,047 | Battlefield of Dinosaurs | [Megalodon vs Mosasaurus! ĐẠI CHIẾN "SĂN MỒI & CHIẾN ĐẤU" vs Tất Cả Bò ](https://youtu.be/1jPMHzV1z_4) | Megalodon vs Mosasaurus! ĐẠI CHIẾN "SĂN MỒI & CHIẾN ĐẤU" vs  |
| 451.8 ✅ | 1,536,059 | Soi Sáng | [Megalodon Vs Khủng Long Biển Lớn Nhất Trong Trận Quyết Chiến Cuối Cùng](https://youtu.be/YobYrMGyARI) | Megalodon Vs Khủng Long Biển Lớn Nhất Trong Trận Quyết Chiến |
| 107.1 ✅ | 3,372,638 | Kem Ốc Chanel | [Tổng hợp Kem Ốc Chanel bắt cá mập hung giữ, khủng long cá mập, cứu con](https://youtu.be/kQfJ0KscW4Q) | Tổng hợp Kem Ốc Chanel bắt [CON VẬT] hung giữ, khủng long [C |
| 53.9 ✅ | 13,378,374 | ClipZone: High Octane Hits | [The Meg | A Second Megalodon | ClipZone: High Octane Hits](https://youtu.be/NXDnjeUfOSY) | The Meg | A Second Megalodon | ClipZone: High Octane Hits |
| 53.6 ✅ | 1,687,073 | Kem Ốc Chanel | [Tổng hợp Kem Ốc Chanel ra bờ ao bắt cá mập hung giữ, con rắn, godzila,](https://youtu.be/MLmrFNWnIoM) | Tổng hợp Kem Ốc Chanel ra bờ ao bắt [CON VẬT] hung giữ, con  |
| 46.8 ✅ | 41,707,488 | Julian Johnson-mortimer | [Megalodon The Revenge](https://youtu.be/iFEb36lMYjo) | Megalodon The Revenge |
| 17.2 ✅ | 2,774,421 | Spinosnack | [I Simulated Megalodon In the Modern Ocean, Chaos Followed](https://youtu.be/xQbYQQjWR2k) | I Simulated Megalodon In the Modern Ocean, Chaos Followed |
| 14.7 ✅ | 13,123,394 | Julian Johnson-mortimer | [Livyatan & Megalodon animation](https://youtu.be/MEIiCc4_vjo) | Livyatan & Megalodon animation |
| 8.6 ✅ | 1,906,565 | ĐỘNG TIIN | [A Close-up Look at the 'ANCIENT MONSTER' Capable of Killing the 100-To](https://youtu.be/V1d2pSCJSms) | A Close-up Look at the 'ANCIENT MONSTER' Capable of Killing  |

## Việc của agent (trước `pipeline.py seo`)
1. Chọn 2-3 khuôn ✅ hợp với nghịch lý chính của tập; viết lại bằng **giọng kênh** (phần trước `| Tập N` ≤ 60 ký tự, có ?! hoặc số).
2. Ưu tiên đưa tên con vật vào 40 ký tự đầu nếu đa số video thắng làm vậy (loài ít người tìm: bán bằng nghịch lý).
3. Giữ luật kênh: **luôn có đuôi `| Tập N`** (TASTE-72, `format_long_title` tự gắn), không hứa điều video không có. Ghi tiêu đề chọn vào `seo.title`.
4. Ghi 2 phương án còn lại vào `seo.title_alternatives` để thử A/B trong Studio (Test & Compare).