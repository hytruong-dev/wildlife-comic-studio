# Thumbnail — đại bàng harpy

Skill `thumbnail-concepts` (TubeLab, chế độ miễn phí). Ảnh đã tải vào `specs/research_thumbs/` — **agent phải MỞ XEM từng ảnh**
(skill cấm mô tả ảnh chưa xem). Xếp theo ratio (lượt xem ÷ trung vị kênh).

| Ratio | Lượt xem | Ảnh | Tiêu đề |
|---:|---:|---|---|
| 355.9 | 551,615 | `research_thumbs/TXF1vWsRPjs.jpg` | [Tại Sao Ngay Cả Sư Tử Cũng Sợ Đại Bàng](https://youtu.be/TXF1vWsRPjs) |
| 112.8 | 439,932 | `research_thumbs/C8VEOx5kM0M.jpg` | [The Amazing Harpy Eagle | Animal River Challenge | Real Wild](https://youtu.be/C8VEOx5kM0M) |
| 68.1 | 4,596,541 | `research_thumbs/x9n1z4pU_Qs.jpg` | [⚠️ 7 khoảnh khắc săn mồi của Đại Bàng vô tình được camera ghi lại](https://youtu.be/x9n1z4pU_Qs) |
| 22.9 | 185,884 | `research_thumbs/t3MOe6KIG9E.jpg` | [ĐẠI BÀNG ĐẦU TRẮNG VS ĐẠI BÀNG HARPY | Con Nào Sẽ Thắng - Và Đáng Sợ N](https://youtu.be/t3MOe6KIG9E) |
| 17.7 | 2,074,001 | `research_thumbs/DXiWUUSb-Eo.jpg` | [Harpy Eagle vs Sloth: The Eagle Expected Prey… But the Sloth Surprised](https://youtu.be/DXiWUUSb-Eo) |
| 9.6 | 134,851 | `research_thumbs/Vg2iqFhbEtE.jpg` | [Why it Sucks To Be Born As a Harpy Eagle](https://youtu.be/Vg2iqFhbEtE) |
| 6.0 | 324,942 | `research_thumbs/xarp30Yd_bI.jpg` | [Đại Bàng Harpy - Vị Vua Bầu Trời Amazon | Khám Phá Thế Giới Động Vật H](https://youtu.be/xarp30Yd_bI) |
| 4.7 | 255,842 | `research_thumbs/A04cMQXFh0g.jpg` | [Đại Bàng Vàng - Thợ Săn Bầu Trời | Khám Phá Thế Giới Động Vật Hoang Dã](https://youtu.be/A04cMQXFh0g) |
| 2.8 | 3,322,439 | `research_thumbs/R1HAEGyk4Co.jpg` | [The Insane Biology of: The Harpy Eagle](https://youtu.be/R1HAEGyk4Co) |
| 1.1 | 1,580,755 | `research_thumbs/QyewFt3aeBY.jpg` | [jeff corwin and harpy eagle](https://youtu.be/QyewFt3aeBY) |

## Việc của agent (trước khi viết `art.thumb_*` / sinh T01)
1. Mở xem các ảnh ratio cao nhất. Ghi 3 điểm chung: bố cục, khoảng cách chủ thể, màu, có chữ không, cảm xúc.
   - Đã xem `TXF1vWsRPjs.jpg` (đại bàng sải cánh khổng lồ lao xuống giơ vuốt tấn công khiến sư tử giật mình + chữ đỏ viền trắng ngắn bên phải), `C8VEOx5kM0M.jpg` (cận cảnh cực lớn ánh mắt sắc lạnh và mỏ cong + bộ lông đĩa mặt đại bàng Harpy), `DXiWUUSb-Eo.jpg` (đại bàng Harpy xòe cánh đối đầu trực diện chú lười bám thân cây).
   - 3 điểm chung: (1) khoe bộ móng vuốt khổng lồ 13cm đang mở ra sẵn sàng tóm mồi hoặc cận cảnh mắt-mỏ sắc lạnh, (2) bố cục hành động đối xứng giữa bầu trời/tán rừng Amazon, (3) chữ ngắn tương phản mạnh bên vùng trống đối diện.
2. Ghép **điểm chung đó + nghịch lý riêng của tập** thành `art.thumb_scene` / `thumb_gag` / `thumb_title` (giữ phong cách vẽ tay của kênh, TASTE-57).
3. Không sao chép ảnh hay chữ của kênh khác.