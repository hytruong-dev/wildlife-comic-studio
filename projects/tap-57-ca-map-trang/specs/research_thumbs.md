# Thumbnail — cá mập trắng

Skill `thumbnail-concepts` (TubeLab, chế độ miễn phí). Ảnh đã tải vào `specs/research_thumbs/` — **agent phải MỞ XEM từng ảnh**
(skill cấm mô tả ảnh chưa xem). Xếp theo ratio (lượt xem ÷ trung vị kênh).

| Ratio | Lượt xem | Ảnh | Tiêu đề |
|---:|---:|---|---|
| 91.9 | 1,838,844 | `research_thumbs/rTaQVc2QqHw.jpg` | [Bộ Sưu Tập Cá Mập Megalodon Ăn Thịt Siêu Khủng Từ Nhỏ Đến Lớn Nhiều Ki](https://youtu.be/rTaQVc2QqHw) |
| 16.4 | 4,188,777 | `research_thumbs/O2FInaOCqoo.jpg` | [Great White Shark | National Geographic](https://youtu.be/O2FInaOCqoo) |
| 13.0 | 3,314,868 | `research_thumbs/t82m6vPhsEA.jpg` | [Great White Sharks of Guadalupe Island | Most Wanted Sharks](https://youtu.be/t82m6vPhsEA) |
| 6.3 | 2,208,863 | `research_thumbs/ovBvGelWHIk.jpg` | [Great White Shark Mobbed by Gang Of Seals | Planet Earth III | BBC Ear](https://youtu.be/ovBvGelWHIk) |
| 2.0 | 2,384,014 | `research_thumbs/zQukzrJs0s4.jpg` | [The Insane Biology of: The Great White Shark](https://youtu.be/zQukzrJs0s4) |
| None | 73,101,075 | `research_thumbs/UWjOh5y6WZc.jpg` | [Cá mập trong hồ bơi | Phiêu lưu dành cho trẻ em 🦈🏊‍♂️](https://youtu.be/UWjOh5y6WZc) |
| None | 14,152,179 | `research_thumbs/v0Iom_DPJZo.jpg` | [World's Biggest Great White Full Episode | Nat Geo Kids](https://youtu.be/v0Iom_DPJZo) |
| None | 4,526,547 | `research_thumbs/DV7OFrse1hs.jpg` | [Robot Cá Mập Con | Tháng của Cá Mập Con | Baby Shark Pinkfong - Nhạc t](https://youtu.be/DV7OFrse1hs) |
| None | 2,599,521 | `research_thumbs/yrHg-s7JRlE.jpg` | [🦈 BÀI HÁT CÁ MẬP VUI NHỘN | VUI HỌC CÙNG CÁ MẬP | CA NHẠC THIẾU NHI VU](https://youtu.be/yrHg-s7JRlE) |
| None | 2,048,782 | `research_thumbs/MU1YPvdDxjc.jpg` | [Cá Mập Con biến hình 🦈 + Tuyển tập | Baby Shark Pinkfong - Nhạc thiếu ](https://youtu.be/MU1YPvdDxjc) |

## Việc của agent (trước khi viết `art.thumb_*` / sinh T01)
1. Mở xem các ảnh ratio cao nhất. Ghi 3 điểm chung: bố cục, khoảng cách chủ thể, màu, có chữ không, cảm xúc.
   - Đã xem `rTaQVc2QqHw.jpg` (nhiều cá mập cận cảnh mở hàm răng tam giác chiếm kín khung trên nền sáng nổi bật), `O2FInaOCqoo.jpg` (cận cảnh hàm răng trắng sắc lẹm nổi lên mặt nước tối tương phản cực mạnh), `t82m6vPhsEA.jpg` (cá mập trắng toàn thân góc chếch dưới mặt biển xanh thẫm).
   - 3 điểm chung: (1) cận cảnh hàm răng tam giác sắc nhọn chiếm ưu thế thị giác, (2) tương phản màu xanh biển thẫm với bụng trắng cá mập và điểm nhấn cảnh báo vàng/đỏ, (3) cảm xúc uy lực đối đầu kịch tính giữa biển sâu (F7 bình luận trận chiến Orca vs Great White).
2. Ghép **điểm chung đó + nghịch lý riêng của tập** thành `art.thumb_scene` / `thumb_gag` / `thumb_title` (giữ phong cách vẽ tay của kênh, TASTE-57).
3. Không sao chép ảnh hay chữ của kênh khác.