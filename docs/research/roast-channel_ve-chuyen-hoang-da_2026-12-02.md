# 🔥 Channel Roast: [Wild Tales Sketch - Vẽ Chuyện Hoang Dã](https://www.youtube.com/channel/UCMX7XBHXoiq_kWIUo73n1Vw)

Skill `roast-channel` (TubeLab) chạy ở **chế độ miễn phí** (`yt-dlp`, **02/12/2026**). Thiếu so với bản TubeLab MCP: không có CTR / retention nội bộ Studio, không có danh sách kênh tương tự tự động hay outlier toàn niche; dùng dữ liệu công khai của chính kênh và đối chiếu trực tiếp với mốc **23/11/2026**.
Số liệu gốc: `outliers_Wild_Tales_Sketch_Vẽ_Chuyện_Hoang_Dã_2026-12-02.md` (so với `outliers_Wild_Tales_Sketch_Vẽ_Chuyện_Hoang_Dã_2026-11-23.md` và `roast-channel_ve-chuyen-hoang-da_2026-11-23.md`).

- **Chẩn đoán:** Từ 23/11 → 02/12 (+9 ngày), tốc độ tăng sub giảm **72%** (69 → 78 sub, còn **1,0 sub/ngày** so với 3,63 sub/ngày trước đó), trung vị Shorts tụt từ **1.400 → 1.250** (0/10 Shorts mới nhất vượt 1.200 view), video dài mới gần như mất phân phối ban đầu (0–28 view), và chuỗi Mega giảm ~50% mỗi mùa (**227 → 127 → 48**).
- **Định vị:** Loài vật kỳ lạ + khoa học có thật + tranh vẽ tay hài hước lồng tiếng Việt; **78 người đăng ký**, 34 video dài (trung vị **36 view**), 36 Shorts (trung vị **1.250 view**).
- **Tài sản riêng:** Tranh minh họa vẽ tay nhất quán nhân vật + giọng kể hài + số liệu khoa học kiểm chứng.

## ✅ Cái đang chạy

1. **Loài có "siêu năng lực vật lý" + con số đo được vẫn là động lực chính.**
   - [Cá Cung Thủ — Ep 20](https://youtu.be/uEOTKQcGiGQ) · 388 view · 10,93× trung vị · 15,7 ngày
   - [Lươn Điện — Ep 17](https://youtu.be/ubQ5nlwFwHY) · 340 view · 9,58× · 18,7 ngày
   - [Kiến Nổ — Ep 28](https://youtu.be/HTha5orQDbQ) · 77 view · 2,17× · 6,7 ngày
   - **Vì sao:** Cơ chế vật lý/hóa học cụ thể (860V, khúc xạ 3m, bom keo) tạo câu hỏi tò mò rõ ràng và giữ chân người xem.

2. **Nhóm sinh vật tái sinh / tự vệ cực đoan vẫn kéo view tốt ngay cả ở đợt gần đây.**
   - [Hải Sâm — Ep 23](https://youtu.be/Vvz75e4gSjI) · 170 view · 4,79× · 11,7 ngày
   - [Kỳ Nhông Axolotl — Ep 22](https://youtu.be/_FRAi_hMatQ) · 109 view · 3,07× · 12,7 ngày
   - [Cá Mút Đá — Ep 24](https://youtu.be/K610mvcP2q0) · 81 view · 2,28× · 10,7 ngày

3. **Shorts nhóm siêu năng lực / gây sốc vẫn giữ nền 1.000–1.700 tốt hơn nhóm "dễ thương".**
   - [Hải Sâm Shorts](https://www.youtube.com/shorts/3Vqsv2NjElM) · 1.500 · [Cá Mút Đá Shorts](https://www.youtube.com/shorts/-HmBMTT14-I) · 1.700 · [Axolotl Shorts](https://www.youtube.com/shorts/tnS-dJmIzgY) · 1.700

## ⚠️ 5 nguyên nhân đang kéo kênh lại

1. **Xung đột ngôn ngữ từ `English metadata` (rủi ro bóp đề xuất cao nhất).**
   - `upload_youtube.cjs` trước đây tự gọi `addEnglish` đăng tiêu đề/mô tả tiếng Anh dù giọng đọc và chữ trên video là 100% tiếng Việt, khiến người dùng giao diện tiếng Anh bấm vào rồi thoát ngay trong 3–5 giây đầu.
   - **Sửa:** Đã tắt mặc định `English metadata` trong `src/episode/upload_youtube.cjs` từ **02/12/2026** (chỉ bật nếu truyền `--english`), đồng thời nên gỡ bản dịch tiếng Anh ở các tập gần đây trong Studio nếu chưa có audio tiếng Anh.

2. **Tần suất đăng quá dày (1 video dài + 1 Shorts mỗi ngày) trên kênh 78 sub.**
   - Kênh nhỏ bắn ~2 video/ngày khiến video mới đè vòng thử nghiệm phân phối 48–72 giờ của video trước: [Ep 26 Wombat](https://youtu.be/gbNn4hDOF0Q) (3 view, 8,7 ngày), [Ep 30 Hải Ly](https://youtu.be/mk4y7BDSvKE) (1 view, 4,7 ngày), [Ep 31 Chim Cắt](https://youtu.be/7mo4j23bGE0) (28 view, 2,7 ngày), [Ep 32 Chuột Chũi](https://youtu.be/sEECUAyj7Ac) (2 view), [Ep 33 Ếch Gỗ](https://youtu.be/W2_eIz2xpKk) (0 view).
   - **Sửa:** Giãn lịch từ 7 video dài/tuần xuống **2–3 video dài/tuần** (VD: Thứ 3 – Thứ 5 – Thứ 7 lúc 17:00; Shorts xen kẽ cách ngày lúc 11:30).

3. **Mất "mỏ neo tên loài" & mệt mỏi định dạng (Format Fatigue) ở Mega.**
   - Nhiều tập mở đầu tiêu đề mờ nhạt bằng `"Sinh Vật..."` / `"The Creature That..."` không nêu tên loài hoặc chọn loài ít kịch tính ([Hải Ly — 1 view](https://youtu.be/mk4y7BDSvKE), [Hà Mã — 2 view](https://youtu.be/D8LcXZejE_M), [Capybara — 12 view](https://youtu.be/zmduiBy2GC0)) → trượt cả bản dài lẫn Shorts.
   - Chuỗi Mega lặp cùng lời hứa `"10 ... Champions: Who Wins Season X?!"` nên rơi đều theo từng mùa: [Mega 01](https://youtu.be/I_Th6_Vfrmg) **227** → [Mega 02](https://youtu.be/RXs5TOV1TOw) **127** → [Mega 03](https://youtu.be/Uv9bObwYZ_0) **48 view**.
   - **Sửa:** Luôn đặt **tên loài + con số/nghịch lý vật lý** ở nửa đầu tiêu đề; Mega đổi lời hứa theo chủ đề rộng/cốt truyện riêng thay vì `"Season X"`.

4. **Tỷ lệ chuyển đổi sub từ Shorts rất thấp (~0,09%: ~10.000 view Shorts trong 9 ngày → +9 sub).**
   - Mức khỏe mạnh thường đạt **0,3%–0,8%**; Shorts hiện kết thúc bằng kết luận trọn vẹn nên người xem lướt tiếp mà không cần bấm Đăng ký hoặc sang bản dài.
   - **Sửa:** Chèn **1 câu hỏi tranh luận / bình chọn ngắn** ở 3 giây cuối Shorts + ghim comment ở bản dài để kích thích bình luận và bấm Đăng ký.

5. **2 lỗi kỹ thuật Studio làm hụt session time ngay khi phát hành.**
   - Log đăng Tập 51 ghi nhận: `PLAYLIST NOT SET (playlist "Thế Giới Động Vật" not found in dialog)` → video dài không được gom vào chuỗi tự động phát.
   - `Shorts "Video có liên quan"` vẫn phải gắn tay nếu kênh chưa hoàn tất xác minh tính năng nâng cao một lần trong Studio.
   - **Sửa:** Đối chiếu lại đúng tên playlist trong `config/channel.json` và xác minh tính năng nâng cao trong YouTube Studio.

## 🧪 Kế hoạch cải thiện & 3 thử nghiệm tiếp theo (14–30 ngày)

1. **Ngừng xuất bản `English metadata` (đã áp dụng trong `upload_youtube.cjs`) + dọn bản dịch ở 5–10 tập mới nhất.**
   - **Đo lường trong Studio Analytics:** Tỷ lệ người xem từ Việt Nam và retention 30 giây đầu của Tập 52+ so với Ep 30–33.
   - **Đạt nếu:** Retention 30 giây đầu bản dài tăng ≥ 10 điểm % và không còn các tập kẹt ở 0–3 view sau 72 giờ.

2. **Giãn lịch thử nghiệm xuống 3 tập/tuần cho chuỗi Tập 51–60 (dàn săn mồi nổi tiếng).**
   - **Đặt cược vào:** Các loài có nhu cầu tìm kiếm tự nhiên cao hơn hẳn nhóm gặm nhấm/thú hiền lành (Rắn Hổ Mang Chúa, Cá Sấu Nước Mặn, Rồng Komodo, Megalodon, Cá Mập Trắng).
   - **Đạt nếu:** Trung vị video dài nhóm Tập 51–60 vượt mốc **70–100 view** (gấp 2–3× trung vị 36 hiện tại).

3. **Thêm câu hỏi bình chọn ở giây cuối Shorts + sửa tên Playlist `"Thế Giới Động Vật"`.**
   - **Đạt nếu:** Tốc độ tăng sub hồi phục từ **1,0 sub/ngày → ≥ 3,0 sub/ngày** và Shorts mới lấy lại mốc **≥ 1.500 view/video**.

_Ghi chú: Cần đối chiếu thêm CTR, Retention curve và nguồn lưu lượng (Browse vs Shorts vs Search) trực tiếp trong YouTube Studio để khóa kết luận._

