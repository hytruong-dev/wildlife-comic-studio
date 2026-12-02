# Thumbnail — tê tê

Skill `thumbnail-concepts` (TubeLab, chế độ miễn phí). Ảnh đã tải vào `specs/research_thumbs/` — **agent phải MỞ XEM từng ảnh**
(skill cấm mô tả ảnh chưa xem). Xếp theo ratio (lượt xem ÷ trung vị kênh).

| Ratio | Lượt xem | Ảnh | Tiêu đề |
|---:|---:|---|---|
| 10512.7 | 44,679,163 | `research_thumbs/h9zXgZs0YZk.jpg` | [Pangolin Birth](https://youtu.be/h9zXgZs0YZk) |
| 75.4 | 478,664 | `research_thumbs/dBTbYa6HBlg.jpg` | [Loài Tê tê có nguy cơ tuyệt chủng tại Việt Nam | VTV24](https://youtu.be/dBTbYa6HBlg) |
| 51.4 | 3,469,047 | `research_thumbs/gz4HXyxcess.jpg` | [Pangolin | World's Weirdest](https://youtu.be/gz4HXyxcess) |
| 30.9 | 2,332,110 | `research_thumbs/TIcX4ZHofzM.jpg` | [THẮNG TÊ TÊ NÂNG CẤP XE TĂNG SẮT LÊN XE TĂNG BẠCH KIM BẮN RA 1000 ROCK](https://youtu.be/TIcX4ZHofzM) |
| 16.7 | 3,059,174 | `research_thumbs/JBT98o7LqHE.jpg` | [THẮNG TÊ TÊ HẰNG NGA SỐNG Ở CĂN PHÒNG BÍ MẬT TRONG TỦ QUẦN ÁO CÙNG Ten](https://youtu.be/JBT98o7LqHE) |
| 14.8 | 1,115,913 | `research_thumbs/Ct5m75IbnFg.jpg` | [ThắnG Tê Tê Chế Tạo Siêu Xe Tăng Chiến Đấu Từ Những Hạt Bi Sắt Xe Của ](https://youtu.be/Ct5m75IbnFg) |
| 12.9 | 1,158,819 | `research_thumbs/VWukJh_fWpQ.jpg` | [Rescued Baby Pangolin Loves Piggyback Rides | The Dodo Wild Hearts](https://youtu.be/VWukJh_fWpQ) |
| 7.7 | 1,412,717 | `research_thumbs/VxZD6PvzL-U.jpg` | [THẮNG TÊ TÊ HẰNG NGA SĂN LEGO TITAN SPEAKER MAN MẶC GIÁP SẮT VÀ SIÊU T](https://youtu.be/VxZD6PvzL-U) |
| 2.6 | 475,790 | `research_thumbs/xygx8cTvYXo.jpg` | [Thắng Tê Tê Dùng Flycam Phát Hiện Thủy Quái EL GRAN MAJA Có Thật ?](https://youtu.be/xygx8cTvYXo) |
| 0.6 | 714,464 | `research_thumbs/q1O5B8I6cXs.jpg` | [The Insane Biology of: The Pangolin](https://youtu.be/q1O5B8I6cXs) |

## Việc của agent (trước khi viết `art.thumb_*` / sinh T01)
1. Mở xem các ảnh ratio cao nhất (`h9zXgZs0YZk.jpg`, `dBTbYa6HBlg.jpg`, `gz4HXyxcess.jpg`). 3 điểm chung nổi bật:
   - Bố cục cận cảnh toàn thân/gương mặt sinh vật chiếm 70–85% khung hình (ảnh `h9zXgZs0YZk.jpg` tê tê mẹ cuộn vảy bảo vệ con non; `dBTbYa6HBlg.jpg` cận góc mặt tò mò giữa phông đơn giản + tem tin nóng 24h; `gz4HXyxcess.jpg` cận lớp vảy giáp sừng khép kín nổi khối mạnh + chữ lớn góc dưới trái).
   - Giữ rõ chi tiết kết cấu vảy sừng xếp lớp đặc trưng (nhìn là nhận ra bộ giáp độc nhất vô nhị, không lẫn với nhím hay tatu) kết hợp yếu tố bất ngờ/tương phản (cận cảnh lớp vảy keratin, lưỡi siêu dài hoặc dáng cuộn tròn phòng thủ).
   - Chữ ngắn 2–4 từ độ tương phản cao đặt gọn một bên (`gz4HXyxcess.jpg`) hoặc nhãn tin nóng 24h (`dBTbYa6HBlg.jpg`), khoảng trống thoáng tránh che khuôn mặt/bộ giáp chính.
2. Ghép **điểm chung đó + nghịch lý riêng của tập** thành `art.thumb_scene` / `thumb_gag` / `thumb_title` (giữ phong cách vẽ tay của kênh, TASTE-57).
3. Không sao chép ảnh hay chữ của kênh khác.