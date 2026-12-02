# Thumbnail — tắc kè hoa

Skill `thumbnail-concepts` (TubeLab, chế độ miễn phí). Ảnh đã tải vào `specs/research_thumbs/` — **agent phải MỞ XEM từng ảnh**
(skill cấm mô tả ảnh chưa xem). Xếp theo ratio (lượt xem ÷ trung vị kênh).

| Ratio | Lượt xem | Ảnh | Tiêu đề |
|---:|---:|---|---|
| 439.9 | 21,554,189 | `research_thumbs/ioblgpA5eTo.jpg` | [Chameleon Changing Color](https://youtu.be/ioblgpA5eTo) |
| 182.3 | 13,031,395 | `research_thumbs/c43sl59bUfk.jpg` | [Bắt tắc kè trong khe tường, Đi tìm tắc kè khổng lồ với hy vọng đổi đời](https://youtu.be/c43sl59bUfk) |
| 55.8 | 49,815,981 | `research_thumbs/5MdOYG4SZjM.jpg` | [Culture Club - Karma Chameleon](https://youtu.be/5MdOYG4SZjM) |
| None | 45,523,621 | `research_thumbs/Ka1L2a3E6Ag.jpg` | [Chú Tắc Kè Hoa | Bài Hát Thiếu Nhi Có Âm Thanh | Tiếng Tắc Kè](https://youtu.be/Ka1L2a3E6Ag) |
| None | 22,348,282 | `research_thumbs/FrmZeXf7ScU.jpg` | [The Mixed-Up Chameleon (The Very Hungry Caterpillar & Other Stories) |](https://youtu.be/FrmZeXf7ScU) |
| None | 21,026,035 | `research_thumbs/ts-zA-B12Yk.jpg` | [Chú Tắc Kè Hoa – Nhạc Thiếu Nhi Vui Nhộn Cho Bé Thư Giãn | Hoạt Hình T](https://youtu.be/ts-zA-B12Yk) |
| None | 7,765,712 | `research_thumbs/bkfkaJprICw.jpg` | [Chú Tắc Kè Thú Vị | Bạn Mới Thú Cưng Dễ Thương Của Tớ | Little Angel t](https://youtu.be/bkfkaJprICw) |
| None | 6,014,065 | `research_thumbs/3e-Ee7WNHwY.jpg` | [Chú Tắc Kè Hoa - Nhạc Thiếu Nhi Vui Nhộn Cho Bé Thư Giãn - Hoạt Hình T](https://youtu.be/3e-Ee7WNHwY) |
| None | 5,564,779 | `research_thumbs/CuOPiMCMqwU.jpg` | [Tổng Hợp Nhạc Thiếu Nhi Vui Nhộn | Chú Tắc Kè Hoa, Con Cua, Cá Mập Con](https://youtu.be/CuOPiMCMqwU) |
| None | 4,402,119 | `research_thumbs/wDKa8X_1_VM.jpg` | [Giải cứu chú tắc kè hoa | Biệt đội siêu cứu hộ | hoạt hình thiếu nhi v](https://youtu.be/wDKa8X_1_VM) |

## Việc của agent (trước khi viết `art.thumb_*` / sinh T01)
1. Mở xem các ảnh ratio cao nhất. Ghi 3 điểm chung: bố cục, khoảng cách chủ thể, màu, có chữ không, cảm xúc.
   - Đã xem `ioblgpA5eTo.jpg` (cận cảnh tắc kè hoa xanh dương rực rỡ bám cành cây trên nền lá xanh làm nổi bật hạt sắc tố da), `c43sl59bUfk.jpg` (tắc kè bám dọc bên trái, nhân vật chỉ tay bên phải + chữ vàng lớn ở góc trên phải nền sáng).
   - 3 điểm chung: (1) màu da sặc sỡ tương phản hoàn toàn với nền lá xanh tự nhiên (phản ánh giao tiếp sắc tố chứ không phải ẩn mình), (2) cận cảnh đôi mắt xoay 360° và bàn tay kẹp cành cây đặc trưng, (3) bố cục tách rõ nhân vật/tắc kè và mảng chữ phá giải lầm tưởng.
2. Ghép **điểm chung đó + nghịch lý riêng của tập** thành `art.thumb_scene` / `thumb_gag` / `thumb_title` (giữ phong cách vẽ tay của kênh, TASTE-57).
3. Không sao chép ảnh hay chữ của kênh khác.