# Thumbnail — linh cẩu đốm

Skill `thumbnail-concepts` (TubeLab, chế độ miễn phí). Ảnh đã tải vào `specs/research_thumbs/` — **agent phải MỞ XEM từng ảnh**
(skill cấm mô tả ảnh chưa xem). Xếp theo ratio (lượt xem ÷ trung vị kênh).

| Ratio | Lượt xem | Ảnh | Tiêu đề |
|---:|---:|---|---|
| 179.7 | 176,967 | `research_thumbs/m507N8Zu9Hg.jpg` | [Khỉ Đầu Chó Đối Đầu Linh Cẩu – Trận Tử Chiến Giữa Hai Kẻ Thống Trị Sav](https://youtu.be/m507N8Zu9Hg) |
| 39.0 | 40,900 | `research_thumbs/eyiaQlkft3I.jpg` | [Film 3 Cạnh tranh cùng loài của linh cẩu](https://youtu.be/eyiaQlkft3I) |
| 33.7 | 60,739 | `research_thumbs/Fu9glK5AB9U.jpg` | [Nữ hoàng Linh cẩu ( SubViet)](https://youtu.be/Fu9glK5AB9U) |
| 3.8 | 73,756 | `research_thumbs/xfju9TwJgoI.jpg` | [Kinh điển LINH CẨU ĐỐM ĐỰC “kéo cả họ” chỉ để muốn “thịt” 1 con LỢN BƯ](https://youtu.be/xfju9TwJgoI) |
| 2.4 | 2,885,669 | `research_thumbs/S-b5Ue7V-DM.jpg` | [The Insane Biology of: The Spotted Hyena](https://youtu.be/S-b5Ue7V-DM) |
| 1.5 | 29,469 | `research_thumbs/sE9UAhrIZzM.jpg` | [Cận cảnh cuộc săn linh dương của CHÓ HOANG & Điều gì làm chúng giám tấ](https://youtu.be/sE9UAhrIZzM) |
| 1.3 | 25,058 | `research_thumbs/rfSxZg-A5Ig.jpg` | [Màn đối đầu “nghẹt thở” giữa LINH CẨU ĐỐM trước nhóm SƯ TỬ CÁI và trướ](https://youtu.be/rfSxZg-A5Ig) |
| 0.9 | 118,999 | `research_thumbs/n_RnGGYbkVA.jpg` | [Hoang Dã Châu Phi – Linh Cẩu: Kẻ Cắp Khét Tiếng Hay Cao Thủ Sinh Tồn? ](https://youtu.be/n_RnGGYbkVA) |
| 0.9 | 100,631 | `research_thumbs/wMFjtw4K2yA.jpg` | [#1113 Sự Thật Đen Tối Về Linh Cẩu!](https://youtu.be/wMFjtw4K2yA) |
| 0.8 | 127,212 | `research_thumbs/k2Vv28-oM54.jpg` | [Sư Tử và Linh Cẩu | Cuộc Đụng Độ Của Những Kẻ Săn Mồi Ở Savannah #theg](https://youtu.be/k2Vv28-oM54) |

## Việc của agent (trước khi viết `art.thumb_*` / sinh T01)
1. Mở xem các ảnh ratio cao nhất. Ghi 3 điểm chung: bố cục, khoảng cách chủ thể, màu, có chữ không, cảm xúc.
   - Đã xem `m507N8Zu9Hg.jpg` (đối đầu nhe nanh trực diện căng thẳng giữa đàn linh cẩu và khỉ đầu chó giữa đồng cỏ savannah), `eyiaQlkft3I.jpg` (bầy linh cẩu vây quanh con mồi lúc chạng vạng), `Fu9glK5AB9U.jpg` (linh cẩu mẹ cái to lớn đứng bảo vệ 2 con non dưới ánh chiều tà).
   - 3 điểm chung: (1) thế đứng đầu đàn hiên ngang và hàm răng nghiền xương uy lực giữa đồng cỏ savannah vàng ấm, (2) nhấn mạnh tính bầy đàn/mẫu hệ con cái thống trị chứ không đơn độc hèn nhát, (3) gam màu vàng đất savanna tương phản khung chữ đỏ-vàng quyền lực F6.
2. Ghép **điểm chung đó + nghịch lý riêng của tập** thành `art.thumb_scene` / `thumb_gag` / `thumb_title` (giữ phong cách vẽ tay của kênh, TASTE-57).
3. Không sao chép ảnh hay chữ của kênh khác.