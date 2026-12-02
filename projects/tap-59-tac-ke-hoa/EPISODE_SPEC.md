# TẬP 59 — TẮC KÈ HOA · TÀI LIỆU SẢN XUẤT ĐẦY ĐỦ (`tap-59-tac-ke-hoa`)

> Tài liệu sinh tự động từ dữ liệu thật của tập bằng `python src/episode/episode_doc.py projects/tap-59-tac-ke-hoa`.
> Dùng nó làm **khuôn mẫu đối chiếu** khi làm lại/làm tập mới: mỗi câu thoại ↔ 1 hình ↔ 1 prompt ↔ sticker chỉ đúng chi tiết.
> Quy trình chuẩn: `.agents/skills/core/episode-production/SKILL.md` · Hướng dẫn tổng: `docs/QUY_TRINH_SAN_XUAT_TAP_CHUAN.md`.

> **Format kể chuyện:** `F3` · **Persona giọng:** `phien_toa` (`docs/strategy/FORMAT_KE_CHUYEN.md`, `docs/HE_THONG_GIONG_DOC_DA_PHONG_CACH.md`).

## 1. Tổng quan & kết quả

| Mục | Giá trị |
|---|---|
| Con vật | Tắc Kè Hoa |
| Tiêu đề YouTube | Tắc Kè Hoa: Sự Thật Cú Lừa Đổi Màu Trăm Năm?! \| Tập 59 |
| Video dài | `renders/tap-59-tac-ke-hoa_long.mp4` — 8:57.7 (537.7s) |
| Shorts | `renders/tap-59-tac-ke-hoa_shorts.mp4` — 0:40.5 (40.5s) |
| Thumbnail | `renders/tap-59-tac-ke-hoa_thumbnail.jpg` |
| Số hình | dài 52 beat / 46 ảnh riêng; Shorts 9 beat |
| Giọng | VoiceStudio OmniVoice, clone `assets/voice_refs/adam_funny_ep1.wav`, speed 1.05, steps 32, **tempo dài 1.12**, Shorts tempo tự tính (≥ 0.96) |
| Thời lượng tối thiểu video dài | 08:30.0 (TASTE-61) |

## 2. Nhân vật & quy chuẩn hình

Prompt mở đầu chat Gemini (quy chuẩn chung + nhân vật cố định) đã dùng thật:

```text
Tạo hình ảnh (cảnh 1/46 của video YouTube về Tắc Kè Hoa). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Phiên Tòa Minh Oan Quang Tử Lăng Kính & Hồ Sơ Sắc Tố Nano (Prismatic Photonics Trial & Nano-Crystal Sketch): nét vẽ hoạt hình điều tra sắc sảo phối ánh sắc cầu vồng lăng kính, lưới tinh thể lục giác guanine lấp lánh trên giấy hồ sơ kem ấm và bục tòa án gỗ gụ cổ điển; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc. Nhân vật phụ cố định: ngài thẩm phán rùa già đeo kính tròn tóc giả trắng cầm búa tòa án gỗ; bé con hoạt hình ôm quyển truyện tranh cũ tròn mắt ngạc nhiên; chú nhân vật hoạt hình ngơ ngác giơ tấm vải kẻ ô vuông ca-rô thắc mắc; cô trợ lý tòa án mặc áo blouse cầm bản quét não kính lúp khoa học; cụ già râu trắng cầm chiếc điện thoại chiếu video kỹ xảo tắc kè bút màu. 
```

Prompt các hình sau theo mẫu: `HÌNH Lxx (16:9 ngang, cùng quy chuẩn comic 2D whiteboard và cùng nhân vật …; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "<câu>". Bố cục: <TRÁI/GIỮA/PHẢI, ai làm gì, biểu cảm, đạo cụ hình ảnh hóa con số>`

## 3. Lời đọc đưa vào VoiceStudio (nguyên văn, có tag cảm xúc)

Tag chỉ dành cho giọng đọc, **không bao giờ hiện trên phụ đề** (pipeline tự bỏ). Số đọc bằng chữ, phụ đề hiện số qua `display_fix`.

### scene01 — MINH OAN CHO BỊ CÁO ĐỔI MÀU
*Thẻ chương:* KHÔNG HỀ ĐỔI MÀU ĐỂ NGỤY TRANG?!

*Badge:* `KHAI MẠC PHIÊN TÒA` · *mood mặc định:* `nghiem_trang_gia`

**Part 0** → `audio/vs/scene01_p0.wav` (245 ký tự) · mood `nghiem_trang_gia`

```text
Gõ búa khai mạc phiên tòa minh oan thế kỷ! Hôm nay vành móng ngựa phòng xử án không tiếp một sát thủ hung tợn nào nữa, mà đứng trước hội đồng xét xử là bị cáo sặc sỡ nhất vương quốc bò sát — kẻ mang oan án suốt hàng trăm năm mang tên Tắc Kè Hoa!
```
**Part 1** → `audio/vs/scene01_p1.wav` (232 ký tự) · mood `don_dap`

```text
[surprise-oh] Tội danh giả tạo từng in trắng đen trong hàng tá sách vở cũ chính là: 'đổi màu da như tắc kè hoa để tàng hình ngụy trang theo mọi đồ vật xung quanh'! Nhưng xin lỗi quý vị — toàn bộ nhân loại đã bị một cú lừa ngoạn mục!
```
**Part 2** → `audio/vs/scene01_p2.wav` (205 ký tự) · mood `hao_hung`

```text
Hôm nay ban luật sư bào chữa xin đặt mật danh thân thương cho ngài là Bị Cáo Đổi Màu! Và ngay bây giờ chúng tôi sẽ trình lên ba tập bằng chứng khoa học rúng động khiến cả phòng xử án phải mắt tròn mắt dẹt!
```
**Part 3** → `audio/vs/scene01_p3.wav` (144 ký tự) · 🎭 cameo `be_con`

```text
Thưa thẩm phán ơi, hồi nhỏ cháu đọc truyện thấy bảo đặt con tắc kè hoa lên tấm vải kẻ ca-rô hay cái bánh chưng là nó biến hình y hệt luôn mà ạ?!
```
**Part 4** → `audio/vs/scene01_p4.wav` (241 ký tự) · mood `bi_hai`

```text
[laughter] Bé con bị mấy bức ảnh ghép ngày xưa lừa rồi cháu ơi! Công trình nghiên cứu chấn động năm hai ngàn không trăm mười lăm vừa bóc phốt sạch sẽ: Bị Cáo Đổi Màu đổi sắc tố chủ yếu KHÔNG phải để bắt chước màu tường hay tấm vải ca-rô đâu!
```
**Part 5** → `audio/vs/scene01_p5.wav` (295 ký tự) · mood `hao_hung`

```text
Nó đổi màu như một chiếc màn hình cảm xúc sống để 'nói chuyện' với đồng loại, khoe sắc tán tỉnh, cảnh báo đối thủ và điều chỉnh nhiệt độ cơ thể! Chưa kể ngài còn giấu hai món siêu công nghệ đỉnh cao: chiếc lưỡi tên lửa bắn nhanh hơn siêu xe và đôi mắt tháp pháo xoay ba trăm sáu mươi độ độc lập!
```
**Part 6** → `audio/vs/scene01_p6.wav` (254 ký tự) · mood `tram_bi_an`

```text
Hầu hết các loài của gia đình Bị Cáo Đổi Màu đều có xuất xứ từ hòn đảo thần tiên Madagascar — nơi sinh sống của cả loài khổng lồ dài gần sáu mươi tám xăng-ti-mét lẫn loài tí hon nhỏ xíu chỉ dài hai mươi hai mi-li-mét đứng vừa trên đầu móng tay người lớn!
```
**Part 7** → `audio/vs/scene01_p7.wav` (151 ký tự) · mood `tram_bi_an`

```text
Hơn thế nữa, hơn một nửa số loài tắc kè hoa quý hiếm nhất hành tinh hiện chỉ sinh sống độc quyền trên những khu rừng nhiệt đới ở đảo Madagascar xa xôi!
```

### scene02 — NHẮN TIN & CHỈNH NHIỆT
*Thẻ chương:* KHÔNG DÙNG MỰC MÀ DÙNG TINH THỂ NANO

*Badge:* `NHÂN CHỨNG 2015` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene02_p0.wav` (154 ký tự) · mood `nghiem_trang_gia`

```text
Mời hội đồng xét xử mời ngay nhân chứng số một bước lên bục: công trình công bố năm hai ngàn không trăm mười lăm của nhóm nhà sinh vật học Đại học Geneva!
```
**Part 1** → `audio/vs/scene02_p1.wav` (205 ký tự) · mood `tram_bi_an`

```text
Trước đây ai cũng tưởng Bị Cáo Đổi Màu đổi sắc giống cách họa sĩ đổ từng xô sơn màu đỏ xanh lên da. Nhưng khi soi kính hiển vi điện tử cực mạnh vào lớp da trong suốt của ngài, cả hội đồng lập tức bật ngửa!
```
**Part 2** → `audio/vs/scene02_p2.wav` (269 ký tự) · mood `hao_hung`

```text
[surprise-wa] Bí mật thực sự nằm ở hai tầng tế bào chứa hàng tỷ TINH THỂ QUANG TỬ hình học siêu nhỏ xếp ngăn nắp như mạng tinh thể na-nô! Ở trạng thái bình tĩnh thư giãn, các tinh thể tầng trên xếp khít chặt vào nhau nên chỉ phản xạ bước sóng ánh sáng xanh lam dịu mắt!
```
**Part 3** → `audio/vs/scene02_p3.wav` (195 ký tự) · mood `don_dap`

```text
Nhưng chỉ cần một gã đối thủ đực láo xược bước lại gần lãnh thổ hay gặp cô nàng xinh đẹp muốn làm quen, Bị Cáo Đổi Màu lập tức kéo giãn khoảng cách giữa các tinh thể na-nô ra chỉ vài phần tỷ mét!
```
**Part 4** → `audio/vs/scene02_p4.wav` (210 ký tự) · mood `hao_hung`

```text
Ngay tức khắc, mạng lưới tinh thể nới rộng đó bẻ gãy tia sáng theo bước sóng dài hơn, biến cả lớp da xanh ngọc thành rực vàng, cam cháy hoặc đỏ rực như chiếc bảng hiệu đèn LED đang hét lớn: 'Coi chừng tao đấy!'
```
**Part 5** → `audio/vs/scene02_p5.wav` (112 ký tự) · 🎭 cameo `chu_ngo_ngac`

```text
Ủa tòa ơi, vậy còn lớp tinh thể tầng sâu hơn dưới da thì làm nhiệm vụ gì thế ạ, bộ dự phòng khi lớp trên hỏng ạ?
```
**Part 6** → `audio/vs/scene02_p6.wav` (306 ký tự) · mood `bi_hai`

```text
[laughter] Sai luôn rồi anh bạn ngơ ngác ơi! Lớp tinh thể tầng sâu ấy đóng vai trò như tấm phim cách nhiệt chống nắng thông minh! Khi trời nắng gắt, nó phản xạ tia hồng ngoại giúp Bị Cáo Đổi Màu giữ mát cơ thể; còn sáng sớm trời lạnh thì nó chuyển sang gam tối thẫm để hấp thụ nhanh từng giọt nắng sưởi ấm!
```
**Part 7** → `audio/vs/scene02_p7.wav` (250 ký tự) · mood `nghiem_trang_gia`

```text
Thế còn câu chuyện ngụy trang sao ạ? Thực ra màu mặc định bình thường của tắc kè hoa vốn đã tiệp với lá cây xanh hoặc cành cây khô sẵn rồi, nên chẳng cần đổi theo phông nền sặc sỡ nào hết — nó chỉ bật đèn màu khi cần giao tiếp cảm xúc thật mạnh thôi!
```
**Part 8** → `audio/vs/scene02_p8.wav` (187 ký tự) · mood `am_ap`

```text
Cũng vì sự nhạy cảm tâm lý này mà các bác sĩ thú y chỉ cần nhìn màu da của Bị Cáo Đổi Màu là đoán ngay được nó đang vui, đang buồn ngủ, đang bị stress hay đang hừng hực khí thế chiến đấu!
```
**Part 9** → `audio/vs/scene02_p9.wav` (230 ký tự) · mood `hao_hung`

```text
Thậm chí giới khoa học còn khám phá ra ở nhiều loài tắc kè hoa sống tại sa mạc Namibia, phản xạ nhiệt sâu của lớp tinh thể thứ hai giúp chúng sống sót dưới cái nắng gay gắt mà các loài thằn lằn khác phải chui xuống hang trốn nóng!
```

### scene03 — CÚ BẮN 1/100 GIÂY & KEO BỌT 400 LẦN
*Thẻ chương:* GIA TỐC KỶ LỤC & ĐẦU HÚT CHÂN KHÔNG

*Badge:* `VẬT CHỨNG TỐC ĐỘ` · *mood mặc định:* `don_dap`

**Part 0** → `audio/vs/scene03_p0.wav` (146 ký tự) · mood `don_dap`

```text
Chuyển sang vật chứng số hai khiến mọi kỹ sư chế tạo máy bắn tên lửa phải ngả mũ chào thua: cơ cấu chiếc LƯỠI LÒ XO siêu thanh của Bị Cáo Đổi Màu!
```
**Part 1** → `audio/vs/scene03_p1.wav` (198 ký tự) · mood `tram_bi_an`

```text
Nhiều người tưởng tắc kè hoa thè lưỡi ra là dùng cơ bắp đẩy từ từ như các loài thằn lằn bình thường. Thế nhưng khi bật camera quay chậm siêu tốc lên kiểm chứng trước tòa, sự thật làm tất cả nín thở!
```
**Part 2** → `audio/vs/scene03_p2.wav` (202 ký tự) · mood `hao_hung`

```text
[surprise-oh] Chiếc lưỡi của Bị Cáo Đổi Màu có thể phóng dài vượt gấp HAI LẦN chiều dài thân mình — tức là giống như một người trưởng thành bỗng bắn lưỡi ra xa qua cả nửa căn phòng khách trong chớp mắt!
```
**Part 3** → `audio/vs/scene03_p3.wav` (264 ký tự) · mood `don_dap`

```text
Và tốc độ phóng của nó mới thực sự phi thực tế: nhờ hệ thống các ống mô đàn hồi cuộn chặt lên một xương sụn như dây thun súng cao su kéo căng hết cỡ, chỉ cần tháo chốt là chiếc lưỡi tăng tốc từ không lên gần một trăm cây số giờ chỉ trong khoảng MỘT PHẦN TRĂM GIÂY!
```
**Part 4** → `audio/vs/scene03_p4.wav` (124 ký tự) · mood `hao_hung`

```text
Gia tốc ấy mạnh hơn cả phi công lái máy bay phản lực lúc phóng ghế thoát hiểm, đặc biệt ở những loài tắc kè hoa nhỏ bé nhất!
```
**Part 5** → `audio/vs/scene03_p5.wav` (127 ký tự) · mood `nghiem_trang_gia`

```text
Chưa dừng lại ở tốc độ tia chớp, đầu chiếc lưỡi kia tại sao con châu chấu hay bọ ngựa bám vào lại không bao giờ giãy thoát nổi?
```
**Part 6** → `audio/vs/scene03_p6.wav` (240 ký tự) · mood `don_dap`

```text
Bởi vì phần chóp lưỡi của Bị Cáo Đổi Màu tích hợp hai cơ chế song kiếm hợp bích: vừa co lõm vào ngay khoảnh khắc chạm mồi biến thành chiếc CỐC HÚT CHÂN KHÔNG cực mạnh, vừa phủ lớp nước bọt đặc quánh dính gấp BỐN TRĂM LẦN nước bọt con người!
```
**Part 7** → `audio/vs/scene03_p7.wav` (173 ký tự) · mood `hao_hung`

```text
Nhờ siêu keo sinh học kết hợp lực hút chân không ấy, Bị Cáo Đổi Màu nhẹ nhàng kéo gọn con mồi nặng tới gần bằng một phần ba trọng lượng cơ thể mình vào miệng trong nháy mắt!
```
**Part 8** → `audio/vs/scene03_p8.wav` (217 ký tự) · mood `nghiem_trang_gia`

```text
Thậm chí vào những ngày đông lạnh giá khiến loài bò sát máu lạnh khác lờ đờ chậm chạp, hệ thống bắn lò xo đàn hồi của Bị Cáo Đổi Màu gần như chẳng bị suy giảm tốc độ tẹo nào — đúng là vũ khí cơ học vượt qua thời tiết!
```
**Part 9** → `audio/vs/scene03_p9.wav` (190 ký tự) · mood `don_dap`

```text
Khi thu chiếc lưỡi dài hàng chục xăng-ti-mét vào khoang miệng trong tích tắc, xương móng đàn hồi tự động xếp gọn trở lại vào vị trí ban đầu sẵn sàng cho phát bắn tiếp theo ngay sau vài giây!
```

### scene04 — KINH NGẠC ĐÔI MẮT ĐA NHIỆM & BÀN TAY KÌM
*Thẻ chương:* NHÌN HAI HƯỚNG RỒI KHÓA MỤC TIÊU

*Badge:* `HỒ SƠ QUAN SÁT` · *mood mặc định:* `hao_hung`

**Part 0** → `audio/vs/scene04_p0.wav` (155 ký tự) · 🎭 cameo `co_tro_ly`

```text
Cô trợ lý ơi, khi bị cáo đang xoay mắt trái ra sau lưng mà mắt phải vẫn liếc thẳng về phía trước thế kia thì làm sao mà não bộ không bị rối tung lên vậy ạ?
```
**Part 1** → `audio/vs/scene04_p1.wav` (167 ký tự) · mood `bi_hai`

```text
[laughter] Câu hỏi cực hay luôn cô trợ lý ơi! Hãy đưa vật chứng số ba lên màn hình quét não: ĐÔI MẮT THÁP PHÁO ĐỘC LẬP xoay gần ba trăm sáu mươi độ của Bị Cáo Đổi Màu!
```
**Part 2** → `audio/vs/scene04_p2.wav` (212 ký tự) · mood `hao_hung`

```text
Đôi mắt hình nón đặc biệt ấy được bọc gọn trong lớp mí mắt vảy kín chỉ chừa một lỗ con ngươi nhỏ xíu ở đỉnh, cho phép hai con mắt hoạt động như hai chiếc camera an ninh chạy hoàn toàn tách rời nhau trên hai trục!
```
**Part 3** → `audio/vs/scene04_p3.wav` (208 ký tự) · mood `don_dap`

```text
Trong chế độ tuần tra an ninh, Bị Cáo Đổi Màu cùng lúc quét trọn vẹn gần ba trăm sáu mươi độ xung quanh mình: mắt phải canh chừng con chim săn mồi phía sau cành lá, còn mắt trái dò tìm chú dế mèn bò bên dưới!
```
**Part 4** → `audio/vs/scene04_p4.wav` (180 ký tự) · mood `hao_hung`

```text
Thế nhưng ngay khoảnh khắc phát hiện bữa trưa ngon lành, một phép màu thần kinh lập tức xảy ra: CẢ HAI CON MẮT đồng loạt xoay hướng về phía trước hội tụ vào ĐÚNG MỘT ĐIỂM DUY NHẤT!
```
**Part 5** → `audio/vs/scene04_p5.wav` (208 ký tự) · mood `nghiem_trang_gia`

```text
Lúc đó nó chuyển sang chế độ đo khoảng cách ba chiều chuẩn xác tới từng mi-li-mét bằng giác mạc phóng đại như ống kính máy ảnh chuyên nghiệp — tính đúng cự ly từng mi-li-mét trước khi bóp cò chiếc lưỡi lò xo!
```
**Part 6** → `audio/vs/scene04_p6.wav` (280 ký tự) · mood `am_ap`

```text
Và nhìn xuống bốn bàn chân của ngài kìa: năm ngón chân được hàn dính tự nhiên thành hai chiếc kìm càng cua đối xứng cực khéo léo để kẹp chặt mọi cành cây trơn trượt, cộng thêm chiếc đuôi cuộn xoắn ốc hoạt động hệt cánh tay thứ năm giúp ngài đứng yên lắc lư hệt chiếc lá trong gió!
```
**Part 7** → `audio/vs/scene04_p7.wav` (160 ký tự) · mood `bi_hai`

```text
Cái dáng đi giật cục tiến hai bước lùi một bước trông ngồ ngộ buồn cười ấy hóa ra lại là chiến thuật giả làm cành lá rung rinh trước gió rừng cực kỳ thông minh!
```
**Part 8** → `audio/vs/scene04_p8.wav` (181 ký tự) · mood `nghiem_trang_gia`

```text
Chưa dừng lại ở đôi mắt xoay tròn, Bị Cáo Đổi Màu còn có mí mắt hàn kín chỉ để lộ lỗ đồng tử tí hon giúp giảm chói nắng và tập trung ánh sáng như ống ngắm của thợ săn chuyên nghiệp!
```

### scene05 — BÓC PHỐT ẢNH GHÉP & CHUYỆN NUÔI NHỐT
*Thẻ chương:* ĐỪNG ÉP TẮC KÈ LÊN VẢI CA-RÔ NỮA!

*Badge:* `ĐỐI CHẤT LỜI ĐỒN` · *mood mặc định:* `bi_hai`

**Part 0** → `audio/vs/scene05_p0.wav` (175 ký tự) · 🎭 cameo `ong_gia_ke`

```text
Này cháu ơi, trên mạng ông thấy đầy video con tắc kè hoa leo lên cây bút màu xanh đỏ tím vàng rồi đổi đúng cái màu vỏ bút đó trong nháy mắt, chả lẽ toàn đồ dựng kỹ xảo à cháu?
```
**Part 1** → `audio/vs/scene05_p1.wav` (295 ký tự) · mood `bi_hai`

```text
[laughter] Cụ ơi, hàng trăm triệu người từng tin sái cổ mấy đoạn clip dựng kỹ xảo máy tính nổi tiếng đó đấy ạ! Thực tế ngoài đời, nếu cụ đặt Bị Cáo Đổi Màu lên một chiếc hộp sơn màu hồng cánh sen hay bàn cờ vua kẻ ô vuông, nó sẽ đứng ngơ ngác nhìn cụ chứ không bao giờ biến thành hình ca-rô đâu!
```
**Part 2** → `audio/vs/scene05_p2.wav` (264 ký tự) · mood `nghiem_trang_gia`

```text
Bảng màu tự nhiên của mỗi loài tắc kè hoa bị giới hạn bởi chính cấu trúc tinh thể na-nô di truyền sẵn trong gen của loài đó! Ví dụ loài tắc kè hoa báo có thể chuyển tông xanh sang đỏ cam rực rỡ, còn nhiều loài khác chỉ xoay quanh tông xanh lá, vàng nâu và đen sẫm!
```
**Part 3** → `audio/vs/scene05_p3.wav` (260 ký tự) · mood `am_ap`

```text
Hơn nữa, việc cố tình đặt Bị Cáo Đổi Màu lên những vật thể lạ màu sặc sỡ để ép nó đổi màu liên tục thực ra khiến nó bị căng thẳng hoảng sợ tột độ — lúc nó chuyển sang màu đen thẫm hoặc đốm sẫm không phải 'ngụy trang thất bại' đâu mà là đang la hét xin tha đấy!
```
**Part 4** → `audio/vs/scene05_p4.wav` (222 ký tự) · mood `am_ap`

```text
Thật kỳ diệu khi biết điều nhỏ nhoi này đúng không quý vị: hiểu đúng ngôn ngữ màu sắc của Bị Cáo Đổi Màu giúp chúng ta tôn trọng bản chất tự nhiên tuyệt vời thay vì biến nó thành đồ chơi mua vui cho những tin đồn sai lệch!
```
**Part 5** → `audio/vs/scene05_p5.wav` (238 ký tự) · mood `bi_hai`

```text
Đặc biệt hơn nữa, khi đứng trước gương tự nhìn thấy hình ảnh phản chiếu của chính mình, chú tắc kè hoa đực ngây thơ tưởng đó là kẻ thù xâm chiếm cành cây nên lập tức bật ngay bộ đèn led đỏ rực để dọa 'đối thủ trong gương' cực kỳ hài hước!
```
**Part 6** → `audio/vs/scene05_p6.wav` (199 ký tự) · mood `am_ap`

```text
Một số loài ở đảo Madagascar thậm chí chỉ có vòng đời ngắn ngủi kéo dài chưa đầy một năm — sống cực nhanh, đẻ trứng an toàn dưới đất ẩm trước mùa khô rồi để thế hệ tiếp theo tự nở ra đón mùa mưa mới!
```

### scene06 — BẢN ÁN VÔ TỘI & BÓNG ĐEN TẬP 60 CUỐI MÙA
*Thẻ chương:* ĐẾ CHẾ NỮ QUYỀN ĐỒNG CỎ CHÂU PHI

*Badge:* `TUYÊN ÁN MINH OAN` · *mood mặc định:* `am_ap`

**Part 0** → `audio/vs/scene06_p0.wav` (333 ký tự) · mood `am_ap`

```text
Hội đồng xét xử xin tuyên bố đóng hồ sơ vụ án Tập năm mươi chín: Bị Cáo Đổi Màu Tắc Kè Hoa hoàn toàn VÔ TỘI trước lời đồn trăm năm! Nó không phải chuyên gia tàng hình theo hình vẽ nhân tạo, mà là bậc thầy truyền thông bằng tinh thể quang tử na-nô, pháo thủ lưỡi lò xo một phần trăm giây và sở hữu camera kép xoay ba trăm sáu mươi độ!
```
**Part 1** → `audio/vs/scene06_p1.wav` (176 ký tự) · mood `am_ap`

```text
Bạn ấn tượng nhất với điều nào hôm nay: tinh thể quang tử nói chuyện, chiếc lưỡi bắn một phần trăm giây hay đôi mắt nhìn hai hướng cùng lúc? Hãy bình luận suy nghĩ của bạn nhé!
```
**Part 2** → `audio/vs/scene06_p2.wav` (178 ký tự) · mood `tram_bi_an`

```text
[surprise-oh] KHOAN ĐÃ! Chuông khép mùa của bộ sưu tập mười tập từ năm mươi mốt đến sáu mươi vừa đổ dồn trên đồng cỏ hoang dã châu Phi để đón BÀ TRÙM TỐI THƯỢNG CỦA TẬP SÁU MƯƠI!
```
**Part 3** → `audio/vs/scene06_p3.wav` (197 ký tự) · mood `tram_bi_an`

```text
Bóng đen bí ẩn đang bước lên ngai vàng đế chế nữ quyền kia sở hữu luật lệ khiến cả châu Phi sững sờ: con cái to lớn cầm quyền tối thượng, còn con đực trưởng thành địa vị THẤP HƠN CẢ CON NON mới đẻ!
```
**Part 4** → `audio/vs/scene06_p4.wav` (329 ký tự) · mood `tram_bi_an`

```text
Kẻ từng bị phim hoạt hình vu oan chỉ biết ăn trộm xác thối này thực ra tự đi săn tới sáu mươi đến tám mươi phần trăm bữa ăn, hàm răng nghiền nát cả xương với lực cắn trên một ngàn một trăm PSI... và tiếng cười khanh khách nổi tiếng hóa ra là tín hiệu báo căng thẳng! Bạn đoán xem BÀ TRÙM ĐẾ CHẾ NỮ QUYỀN Tập sáu mươi là loài nào?
```
**Part 5** → `audio/vs/scene06_p5.wav` (26 ký tự) · mood `tram_bi_an`

```text
Bình luận đáp án ngay nhé!
```

### Shorts → `audio/vs/shorts.wav`

```text
[surprise-oh] Bạn đã bị lừa suốt bao năm qua: tắc kè hoa KHÔNG hề đổi màu để ngụy trang biến hình theo bức tường hay tấm vải ca-rô đâu! Nghiên cứu đột phá năm hai ngàn không trăm mười lăm vừa minh oan hoàn toàn cho sinh vật kỳ diệu này! Hóa ra dưới lớp da tắc kè hoa chứa hàng tỷ tinh thể quang tử na-nô xếp như mạng lưới gương! [laughter] Khi muốn 'nói chuyện' tán tỉnh hoặc cảnh báo đối thủ, nó kéo giãn các tinh thể đó để đổi ánh sáng xanh sang đỏ rực hệt như bật bảng đèn LED cảm xúc! Không chỉ vậy, tắc kè hoa còn bắn chiếc lưỡi lò xo dài gấp đôi cơ thể trong đúng một phần trăm giây với lớp nước bọt dính gấp bốn trăm lần nước bọt người! Đúng là bậc thầy công nghệ nano của tự nhiên chứ chẳng phải ảo thuật tàng hình như tin đồn đâu nhé!
```

**Whisper prompt:** `Tắc Kè Hoa, Bị Cáo Đổi Màu, Teyssier 2015, tinh thể na-nô, iridophore, 360 độ, 1/100 giây, nước bọt, 400 lần, Madagascar, Linh Cẩu Đốm`

**display_fix (chữ đọc → chữ hiện trên phụ đề):**

| Lời đọc | Phụ đề |
|---|---|
| Tập năm mươi chín | Tập 59 |
| Tập sáu mươi | Tập 60 |
| sáu mươi | 60 |
| năm mươi chín | 59 |
| năm hai ngàn không trăm mười lăm | năm 2015 |
| hai ngàn không trăm mười lăm | 2015 |
| một trăm năm | 100 năm |
| hàng trăm năm | hàng trăm năm |
| ba trăm sáu mươi độ | 360° |
| một phần trăm giây | 1/100 giây |
| bốn trăm lần | 400 lần |
| hai lần | 2 lần |
| hai hướng | 2 hướng |
| mười lăm | 15 |
| sáu mươi tám xăng-ti-mét | 68cm |
| hai mươi hai mi-li-mét | 22mm |
| sáu mươi phần trăm | 60% |
| tám mươi phần trăm | 80% |
| một ngàn một trăm PSI | 1.100 PSI |
| sáu mươi ki-lô-mét mỗi giờ | 60km/h |
| hai trăm | 200 |
| ba trăm | 300 |
| một trăm | 100 |
| hai trăm năm mươi ngàn | 250.000 |
| hàng triệu năm | hàng triệu năm |
| BỐN TRĂM LẦN | 400 lần |
| hàng trăm triệu | hàng trăm triệu |
| SÁU MƯƠI | 60 |
| HAI LẦN | 2 lần |
| một năm | 1 năm |
| trăm năm | trăm năm |
| năm mươi | 50 |
| MỘT PHẦN TRĂM GIÂY | 1/100 giây |

## 4. Phân cảnh video dài — từng beat

Cột *Lời thoại lúc hình hiện* lấy từ `audio/long_words_fixed.json` (đúng những chữ giọng đọc nói khi hình trên màn hình). Sticker: `giá trị · nhãn · bên/y · target[x,y]` (tỉ lệ 0..1 trên ảnh gốc, là điểm mũi tên chỉ vào).

### scene01 · MINH OAN CHO BỊ CÁO ĐỔI MÀU · 87.8s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:12.0 (12.0s) | L01 | Gõ búa khai mạc phiên tòa minh oan thế kỷ! Hôm nay vành móng ngựa phòng xử án không tiếp một sát thủ hung tợn nào nữa, mà đứng trước hội đồng xét xử là bị cáo sặc sỡ nhất vương quốc bò sát — kẻ mang oan án suốt hàng trăm năm mang tên Tắc Kè Hoa! |  | Phòng xử án ánh sáng lăng kính cầu vồng rực rỡ: ngài thẩm phán rùa già đeo kính tròn tóc giả trắng cầm búa tòa án gỗ gõ búa gỗ vang dội lên bàn cân công lý trong khi chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc bước lên vành móng ngựa. |
| b02 | 00:12.0–00:22.4 (10.5s) | L02 | Tội danh giả tạo từng in trắng đen trong hàng tá sách vở cũ chính là: 'đổi màu da như tắc kè hoa để tàng hình ngụy trang theo mọi đồ vật xung quanh'! Nhưng xin lỗi quý vị — toàn bộ nhân loại đã bị một cú lừa ngoạn mục! |  | Tờ cáo trạng đóng mộc 'ĐỔI MÀU NGỤY TRANG 100 NĂM' trên bàn chứng cứ bị dấu X đỏ khổng lồ gạch phăng đầy bất ngờ. KHÔNG có chú tắc kè hoa đeo cà vạt đen trong cảnh này. |
| b03 | 00:22.4–00:33.1 (10.7s) | L03 | Hôm nay ban luật sư bào chữa xin đặt mật danh thân thương cho ngài là Bị Cáo Đổi Màu! Và ngay bây giờ chúng tôi sẽ trình lên ba tập bằng chứng khoa học rúng động khiến cả phòng xử án phải mắt tròn mắt dẹt! |  | Bàn luật sư bào chữa dựng 3 tập hồ sơ bằng chứng ánh sáng lăng kính bên cạnh chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc đang xoay hai mắt nhìn hóm hỉnh. |
| b04 | 00:33.1–00:41.1 (7.9s) | L04 | Thưa thẩm phán ơi, hồi nhỏ cháu đọc truyện thấy bảo đặt con tắc kè hoa lên tấm vải kẻ ca-rô hay cái bánh chưng là nó biến hình y hệt luôn mà ạ?! |  | BÊN TRÁI bé con hoạt hình ôm quyển truyện tranh cũ tròn mắt ngạc nhiên ôm quyển sách cũ vẽ vải ca-rô thắc mắc; BÊN PHẢI hình ảnh chiếc bánh chưng xanh và tấm vải ca-rô có dấu hỏi vàng. KHÔNG có chú tắc kè hoa đeo cà vạt đen trong cảnh này. |
| b05 | 00:41.1–00:52.2 (11.1s) | L05 | Bé con bị mấy bức ảnh ghép ngày xưa lừa rồi cháu ơi! Công trình nghiên cứu chấn động năm 2015 vừa bóc phốt sạch sẽ: Bị Cáo Đổi Màu đổi sắc tố chủ yếu KHÔNG phải để bắt chước màu tường hay tấm vải ca-rô đâu! | **NĂM 2015** · bóc phốt giả thuyết cũ · L/320 · [0.5, 0.5] | Nhân chứng nghiên cứu năm 2015 bước lên giơ bảng kính hiển vi bóc phốt bức ảnh ghép vải ca-rô nổi tiếng. |
| b06 | 00:52.2–00:59.7 (7.4s) | L06 | Nó đổi màu như một chiếc màn hình cảm xúc sống để 'nói chuyện' với đồng loại, khoe sắc tán tỉnh, cảnh báo đối thủ và điều chỉnh nhiệt độ cơ thể! |  | chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc bật bảng biểu cảm cảm xúc lơ lửng trên đầu cùng hình vẽ chiếc lưỡi tên lửa và đôi mắt tháp pháo xoay 360°. |
| b07 | 00:59.7–01:07.7 (8.0s) | L06 | Chưa kể ngài còn giấu hai món siêu công nghệ đỉnh cao: chiếc lưỡi tên lửa bắn nhanh hơn siêu xe và đôi mắt tháp pháo xoay 360° độc lập! |  | chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc bật bảng biểu cảm cảm xúc lơ lửng trên đầu cùng hình vẽ chiếc lưỡi tên lửa và đôi mắt tháp pháo xoay 360°. |
| b08 | 01:07.7–01:17.3 (9.6s) | L07 | Hầu hết các loài của gia đình Bị Cáo Đổi Màu đều có xuất xứ từ hòn đảo thần tiên Madagascar — nơi sinh sống của cả loài khổng lồ dài gần 68cm lẫn loài tí hon nhỏ xíu chỉ | **68CM MAX** · loài nhỏ chỉ 22mm · R/330 · [0.65, 0.5] | Bản đồ đảo Madagascar đặt cạnh hai thái cực kích thước: loài Parson dài tới 68cm và chú tắc kè tí hon 22mm đậu gọn trên đầu móng tay. |
| b09 | 01:17.3–01:27.8 (10.5s) | L07 | dài 22mm đứng vừa trên đầu móng tay người lớn! Hơn thế nữa, hơn một nửa số loài tắc kè hoa quý hiếm nhất hành tinh hiện chỉ sinh sống độc quyền trên những khu rừng nhiệt đới ở đảo Madagascar xa xôi! |  | Bản đồ đảo Madagascar đặt cạnh hai thái cực kích thước: loài Parson dài tới 68cm và chú tắc kè tí hon 22mm đậu gọn trên đầu móng tay. |

### scene02 · NHẮN TIN & CHỈNH NHIỆT · 106.9s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:07.4 (7.4s) | L08 | Mời hội đồng xét xử mời ngay nhân chứng số một bước lên bục: công trình công bố năm 2015 của nhóm nhà sinh vật học Đại học Geneva! |  | Phiên điều trần nhân chứng năm 2015 từ Đại học Geneva mang mẫu kính hiển vi đặt ngay trước bục tòa án. KHÔNG có chú tắc kè hoa đeo cà vạt đen trong cảnh này. |
| b02 | 00:07.4–00:18.2 (10.7s) | L09 | Trước đây ai cũng tưởng Bị Cáo Đổi Màu đổi sắc giống cách họa sĩ đổ từng xô sơn màu đỏ xanh lên da. Nhưng khi soi kính hiển vi điện tử cực mạnh vào lớp da trong suốt của ngài, cả hội đồng lập tức bật ngửa! |  | So sánh hai giả thuyết: TRÁI xô sơn họa sĩ vẽ tắc kè bị gạch X đỏ; PHẢI kính hiển vi điện tử soi thấy lớp da trong suốt kỳ diệu. KHÔNG có chú tắc kè hoa đeo cà vạt đen trong cảnh này. |
| b03 | 00:18.2–00:31.8 (13.6s) | L10 | Bí mật thực sự nằm ở hai tầng tế bào chứa hàng tỷ TINH THỂ QUANG TỬ hình học siêu nhỏ xếp ngăn nắp như mạng tinh thể na-nô! Ở trạng thái bình tĩnh thư giãn, các tinh thể tầng trên xếp khít chặt vào nhau nên chỉ phản xạ bước sóng ánh sáng xanh lam dịu mắt! |  | Phóng đại lớp da của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc: hàng tỷ TINH THỂ QUANG TỬ lục giác xếp khít ngăn nắp phản xạ tia sáng xanh lam êm dịu. |
| b04 | 00:31.8–00:41.0 (9.2s) | L11 | Nhưng chỉ cần một gã đối thủ đực láo xược bước lại gần lãnh thổ hay gặp cô nàng xinh đẹp muốn làm quen, Bị Cáo Đổi Màu lập tức kéo giãn khoảng cách giữa các tinh thể na-nô ra chỉ vài phần tỷ mét! |  | Khi gặp chú tắc kè đối thủ đứng gần cành cây, chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc phồng cổ kéo giãn khoảng cách mạng lưới tinh thể nano trong da. |
| b05 | 00:41.0–00:52.1 (11.1s) | L12 | Ngay tức khắc, mạng lưới tinh thể nới rộng đó bẻ gãy tia sáng theo bước sóng dài hơn, biến cả lớp da xanh ngọc thành rực vàng, cam cháy hoặc đỏ rực như chiếc bảng hiệu đèn LED đang hét lớn: 'Coi chừng tao đấy!' |  | Lớp da của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc chuyển rực từ xanh ngọc sang vàng cam và đỏ rực phát sáng như bảng đèn LED cảnh báo cực ngầu. |
| b06 | 00:52.1–00:59.2 (7.1s) | L13 | Ủa tòa ơi, vậy còn lớp tinh thể tầng sâu hơn dưới da thì làm nhiệm vụ gì thế ạ, bộ dự phòng khi lớp trên hỏng ạ? |  | BÊN TRÁI chú nhân vật hoạt hình ngơ ngác giơ tấm vải kẻ ô vuông ca-rô thắc mắc gãi đầu thắc mắc; BÊN PHẢI sơ đồ cắt lớp chỉ xuống tầng tế bào tinh thể sâu bên dưới lớp da xanh. KHÔNG có chú tắc kè hoa đeo cà vạt đen trong cảnh này. |
| b07 | 00:59.2–01:06.2 (6.9s) | L14 | Sai luôn rồi anh bạn ngơ ngác ơi! Lớp tinh thể tầng sâu ấy đóng vai trò như tấm phim cách nhiệt chống nắng thông minh! Khi trời nắng gắt, nó phản |  | Tầng tinh thể sâu dưới da chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc đóng vai tấm phim cách nhiệt phản xạ tia hồng ngoại mặt trời trưa nóng và đổi sẫm sưởi ấm buổi sáng. |
| b08 | 01:06.2–01:13.7 (7.5s) | L14 | xạ tia hồng ngoại giúp Bị Cáo Đổi Màu giữ mát cơ thể; còn sáng sớm trời lạnh thì nó chuyển sang gam tối thẫm để hấp thụ nhanh từng giọt nắng sưởi ấm! |  | Tầng tinh thể sâu dưới da chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc đóng vai tấm phim cách nhiệt phản xạ tia hồng ngoại mặt trời trưa nóng và đổi sẫm sưởi ấm buổi sáng. |
| b09 | 01:13.7–01:25.5 (11.8s) | L15 | Thế còn câu chuyện ngụy trang sao ạ? Thực ra màu mặc định bình thường của tắc kè hoa vốn đã tiệp với lá cây xanh hoặc cành cây khô sẵn rồi, nên chẳng cần đổi theo phông nền sặc sỡ nào hết — nó chỉ bật đèn màu khi cần giao tiếp cảm xúc thật mạnh thôi! |  | chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc xanh lá nằm bình thản hòa quyện tự nhiên giữa cành lá xanh sẵn có mà không cần biến màu sặc sỡ giả tạo. |
| b10 | 01:25.5–01:34.6 (9.1s) | L16 | Cũng vì sự nhạy cảm tâm lý này mà các bác sĩ thú y chỉ cần nhìn màu da của Bị Cáo Đổi Màu là đoán ngay được nó đang vui, đang buồn ngủ, đang bị stress hay đang hừng hực khí thế chiến đấu! |  | Bác sĩ thú y mỉm cười ghi chép bảng tâm trạng cầu vồng của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc: vui tươi, buồn ngủ hay hừng hực chiến đấu. |
| b11 | 01:34.6–01:46.9 (12.3s) | L17 | Thậm chí giới khoa học còn khám phá ra ở nhiều loài tắc kè hoa sống tại sa mạc Namibia, phản xạ nhiệt sâu của lớp tinh thể thứ hai giúp chúng sống sót dưới cái nắng gay gắt mà các loài thằn lằn khác phải chui xuống hang trốn nóng! |  | chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc đứng bình thản dưới ánh nắng gay gắt sa mạc Namibia nhờ lớp tinh thể sâu phản xạ tia nhiệt. |

### scene03 · CÚ BẮN 1/100 GIÂY & KEO BỌT 400 LẦN · 92.9s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:07.2 (7.2s) | L18 | Chuyển sang vật chứng số hai khiến mọi kỹ sư chế tạo máy bắn tên lửa phải ngả mũ chào thua: cơ cấu chiếc LƯỠI LÒ XO siêu thanh của Bị Cáo Đổi Màu! |  | Vật chứng số hai đặt trên bàn tòa: mô hình giải phẫu cơ chế chiếc LƯỠI LÒ XO siêu tốc của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc phát sáng. |
| b02 | 00:07.2–00:17.9 (10.8s) | L19 | Nhiều người tưởng tắc kè hoa thè lưỡi ra là dùng cơ bắp đẩy từ từ như các loài thằn lằn bình thường. Thế nhưng khi bật camera quay chậm siêu tốc lên kiểm chứng trước tòa, sự thật làm tất cả nín thở! |  | Ống kính camera quay chậm siêu tốc chiếu thẳng vào đầu chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc chuẩn bị ghi hình khoảnh khắc bóp cò chiếc lưỡi. |
| b03 | 00:17.9–00:27.6 (9.7s) | L20 | Chiếc lưỡi của Bị Cáo Đổi Màu có thể phóng dài vượt gấp 2 lần chiều dài thân mình — tức là giống như một người trưởng thành bỗng bắn lưỡi ra xa qua cả nửa căn phòng khách trong chớp mắt! | **DÀI GẤP 2** · vượt cả chiều dài thân · L/330 · [0.45, 0.5] | chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc phóng chiếc lưỡi dài vượt gấp 2 lần toàn bộ chiều dài thân mình vươn tít qua khung hình như sợi dây tên lửa. |
| b04 | 00:27.6–00:40.1 (12.4s) | L21 | Và tốc độ phóng của nó mới thực sự phi thực tế: nhờ hệ thống các ống mô đàn hồi cuộn chặt lên một xương sụn như dây thun súng cao su kéo căng hết cỡ, chỉ cần tháo chốt là chiếc lưỡi tăng tốc từ không lên gần 100 cây số giờ chỉ trong khoảng 1/100 giây! | **1/100 GIÂY** · nhanh hơn cả siêu xe · R/330 · [0.65, 0.5] | Sơ đồ cắt lớp chiếc lưỡi đàn hồi quấn quanh xương sụn như súng cao su căng hết cỡ bắn vọt trong chớp mắt đúng 1/100 giây. |
| b05 | 00:40.1–00:46.7 (6.6s) | L22 | Gia tốc ấy mạnh hơn cả phi công lái máy bay phản lực lúc phóng ghế thoát hiểm, đặc biệt ở những loài tắc kè hoa nhỏ bé nhất! |  | So sánh hài hước: chú châu chấu giật mình bay lơ lửng khi chiếc lưỡi phóng với gia tốc mạnh hơn phi công phóng ghế thoát hiểm. |
| b06 | 00:46.7–00:52.9 (6.2s) | L23 | Chưa dừng lại ở tốc độ tia chớp, đầu chiếc lưỡi kia tại sao con châu chấu hay bọ ngựa bám vào lại không bao giờ giãy thoát nổi? |  | Kính lúp phóng đại đầu chiếc lưỡi chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc kẹp chặt con bọ ngựa không thể giãy thoát dù kích thước to gần bằng miệng. |
| b07 | 00:52.9–01:04.3 (11.5s) | L24 | Bởi vì phần chóp lưỡi của Bị Cáo Đổi Màu tích hợp hai cơ chế song kiếm hợp bích: vừa co lõm vào ngay khoảnh khắc chạm mồi biến thành chiếc CỐC HÚT CHÂN KHÔNG cực mạnh, vừa phủ lớp nước bọt đặc quánh dính gấp 400 lần nước bọt con người! | **DÍNH X400** · siêu keo + giác hút · L/340 · [0.5, 0.52] | Phẫu thuật đầu lưỡi ở GIỮA: chóp lưỡi lõm thành CỐC HÚT CHÂN KHÔNG phủ keo nước bọt đặc dính gấp 400 lần nước bọt người. |
| b08 | 01:04.3–01:13.6 (9.3s) | L25 | Nhờ siêu keo sinh học kết hợp lực hút chân không ấy, Bị Cáo Đổi Màu nhẹ nhàng kéo gọn con mồi nặng tới gần bằng một phần ba trọng lượng cơ thể mình vào miệng trong nháy mắt! |  | chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc kéo gọn chú côn trùng nặng gần bằng 1/3 cơ thể mình thu hồi vào miệng trong nháy mắt ngon lành. |
| b09 | 01:13.6–01:23.7 (10.1s) | L26 | Thậm chí vào những ngày đông lạnh giá khiến loài bò sát máu lạnh khác lờ đờ chậm chạp, hệ thống bắn lò xo đàn hồi của Bị Cáo Đổi Màu gần như chẳng bị suy giảm tốc độ tẹo nào — đúng là vũ khí cơ học vượt qua thời tiết! |  | chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc quàng khăn len giữa trời đông mát lạnh vẫn giữ nguyên tốc độ bắn lò xo siêu đẳng nhờ cơ chế đàn hồi cơ học. |
| b10 | 01:23.7–01:32.9 (9.2s) | L27 | Khi thu chiếc lưỡi dài hàng chục xăng-ti-mét vào khoang miệng trong tích tắc, xương móng đàn hồi tự động xếp gọn trở lại vào vị trí ban đầu sẵn sàng cho phát bắn tiếp theo ngay sau vài giây! |  | Xương móng đàn hồi xếp gọn chiếc lưỡi dài của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc trở lại khoang miệng sẵn sàng phát bắn kế tiếp. |

### scene04 · KINH NGẠC ĐÔI MẮT ĐA NHIỆM & BÀN TAY KÌM · 87.3s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:07.9 (7.9s) | L28 | Cô trợ lý ơi, khi bị cáo đang xoay mắt trái ra sau lưng mà mắt phải vẫn liếc thẳng về phía trước thế kia thì làm sao mà não bộ không bị rối tung lên vậy ạ? |  | BÊN TRÁI là cô trợ lý tòa án mặc áo blouse cầm bản quét não kính lúp khoa học cầm bảng scan não ngỡ ngàng; BÊN PHẢI là chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc xoay mắt trái nhìn ra sau còn mắt phải liếc về phía trước. |
| b02 | 00:07.9–00:16.1 (8.2s) | L28 | Câu hỏi cực hay luôn cô trợ lý ơi! Hãy đưa vật chứng số ba lên màn hình quét não: ĐÔI MẮT THÁP PHÁO ĐỘC LẬP xoay gần 360° của Bị Cáo Đổi Màu! |  | BÊN TRÁI là cô trợ lý tòa án mặc áo blouse cầm bản quét não kính lúp khoa học cầm bảng scan não ngỡ ngàng; BÊN PHẢI là chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc xoay mắt trái nhìn ra sau còn mắt phải liếc về phía trước. |
| b03 | 00:16.1–00:27.4 (11.3s) | L29 | Đôi mắt hình nón đặc biệt ấy được bọc gọn trong lớp mí mắt vảy kín chỉ chừa một lỗ con ngươi nhỏ xíu ở đỉnh, cho phép hai con mắt hoạt động như hai chiếc camera an ninh chạy hoàn toàn tách rời nhau trên hai trục! |  | Cận cảnh đôi mắt hình nón tháp pháo bọc vảy kín chừa lỗ con ngươi nhỏ của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc hoạt động trên hai trục độc lập hoàn toàn. |
| b04 | 00:27.4–00:37.3 (9.9s) | L30 | Trong chế độ tuần tra an ninh, Bị Cáo Đổi Màu cùng lúc quét trọn vẹn gần 360° xung quanh mình: mắt phải canh chừng con chim săn mồi phía sau cành lá, còn mắt trái dò tìm chú dế mèn bò bên dưới! | **XOAY 360°** · nhìn 2 hướng cùng lúc · R/320 · [0.58, 0.45] | Góc nhìn toàn cảnh 360°: mắt phải chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc canh chừng chú chim trên tán cây sau lưng, mắt trái rình chú dế bên dưới. |
| b05 | 00:37.3–00:47.0 (9.7s) | L31 | Thế nhưng ngay khoảnh khắc phát hiện bữa trưa ngon lành, một phép màu thần kinh lập tức xảy ra: CẢ HAI CON MẮT đồng loạt xoay hướng về phía trước hội tụ vào ĐÚNG MỘT ĐIỂM DUY NHẤT! |  | Khoảnh khắc nhìn thẳng mục tiêu ngộ nghĩnh: cả hai con mắt tháp pháo của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc đồng loạt hướng về phía trước chập tia laser đỏ đúng một con dế. |
| b06 | 00:47.0–00:56.9 (9.9s) | L32 | Lúc đó nó chuyển sang chế độ đo khoảng cách ba chiều chuẩn xác tới từng mi-li-mét bằng giác mạc phóng đại như ống kính máy ảnh chuyên nghiệp — tính đúng cự ly từng mi-li-mét trước khi bóp cò chiếc lưỡi lò xo! |  | Thước đo 3D lấy nét mi-li-mét bằng giác mạc phóng đại của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc trước khoảnh khắc bấm nút bắn lưỡi. |
| b07 | 00:56.9–01:10.8 (13.9s) | L33 | Và nhìn xuống bốn bàn chân của ngài kìa: năm ngón chân được hàn dính tự nhiên thành hai chiếc kìm càng cua đối xứng cực khéo léo để kẹp chặt mọi cành cây trơn trượt, cộng thêm chiếc đuôi cuộn xoắn ốc hoạt động hệt cánh tay thứ năm giúp ngài đứng yên lắc lư hệt chiếc lá trong gió! |  | Bàn chân kìm càng cua hai nhánh đối xứng của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc kẹp chặt cành cây trơn trượt kết hợp chiếc đuôi xoắn ốc làm cánh tay thứ năm. |
| b08 | 01:10.8–01:18.8 (8.0s) | L34 | Cái dáng đi giật cục tiến hai bước lùi một bước trông ngồ ngộ buồn cười ấy hóa ra lại là chiến thuật giả làm cành lá rung rinh trước gió rừng cực kỳ thông minh! |  | chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc bước đi giật cục tiến hai bước lùi một bước bắt chước hệt chiếc lá xanh rung rinh trước gió rừng. |
| b09 | 01:18.8–01:27.3 (8.5s) | L35 | Chưa dừng lại ở đôi mắt xoay tròn, Bị Cáo Đổi Màu còn có mí mắt hàn kín chỉ để lộ lỗ đồng tử tí hon giúp giảm chói nắng và tập trung ánh sáng như ống ngắm của thợ săn chuyên nghiệp! |  | Cận cảnh lỗ đồng tử tí hon nằm giữa mí mắt vảy kín của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc hoạt động như ống ngắm thợ săn. |

### scene05 · BÓC PHỐT ẢNH GHÉP & CHUYỆN NUÔI NHỐT · 81.3s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:09.7 (9.7s) | L36 | Này cháu ơi, trên mạng ông thấy đầy video con tắc kè hoa leo lên cây bút màu xanh đỏ tím vàng rồi đổi đúng cái màu vỏ bút đó trong nháy mắt, chả lẽ toàn đồ dựng kỹ xảo à cháu? |  | BÊN TRÁI cụ già râu trắng cầm chiếc điện thoại chiếu video kỹ xảo tắc kè bút màu giơ điện thoại phát clip tắc kè đổi màu theo cây bút màu; BÊN PHẢI dấu mộc 'KỸ XẢO CGI' đóng thẳng vào màn hình. KHÔNG có chú tắc kè hoa đeo cà vạt đen trong cảnh này. |
| b02 | 00:09.7–00:23.8 (14.1s) | L37 | Cụ ơi, hàng trăm triệu người từng tin sái cổ mấy đoạn clip dựng kỹ xảo máy tính nổi tiếng đó đấy ạ! Thực tế ngoài đời, nếu cụ đặt Bị Cáo Đổi Màu lên một chiếc hộp sơn màu hồng cánh sen hay bàn cờ vua kẻ ô vuông, nó sẽ đứng ngơ ngác nhìn cụ chứ không bao giờ biến thành hình ca-rô đâu! |  | Cảnh hài hước: chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc ngồi trên bàn cờ vua kẻ ô vuông đen trắng ngơ ngác nhún vai bất lực chứ hoàn toàn không biến thành bàn cờ. |
| b03 | 00:23.8–00:36.1 (12.3s) | L38 | Bảng màu tự nhiên của mỗi loài tắc kè hoa bị giới hạn bởi chính cấu trúc tinh thể na-nô di truyền sẵn trong gen của loài đó! Ví dụ loài tắc kè hoa báo có thể chuyển tông xanh sang đỏ cam rực rỡ, còn nhiều loài khác chỉ xoay quanh tông xanh lá, vàng nâu và đen sẫm! |  | Hai bảng màu phổ khác nhau đặt cạnh hai loài tắc kè hoa chứng minh mỗi loài có bộ gen tinh thể màu riêng giới hạn. |
| b04 | 00:36.1–00:48.8 (12.7s) | L39 | Hơn nữa, việc cố tình đặt Bị Cáo Đổi Màu lên những vật thể lạ màu sặc sỡ để ép nó đổi màu liên tục thực ra khiến nó bị căng thẳng hoảng sợ tột độ — lúc nó chuyển sang màu đen thẫm hoặc đốm sẫm không phải 'ngụy trang thất bại' đâu mà là đang la hét xin tha đấy! |  | Chú chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc bị đặt lên đồ vật sặc sỡ bỗng chuyển đốm xám sẫm mồ hôi rơi tỏ ý căng thẳng mệt mỏi kêu xin được để yên. |
| b05 | 00:48.8–00:59.7 (10.9s) | L40 | Thật kỳ diệu khi biết điều nhỏ nhoi này đúng không quý vị: hiểu đúng ngôn ngữ màu sắc của Bị Cáo Đổi Màu giúp chúng ta tôn trọng bản chất tự nhiên tuyệt vời thay vì biến nó thành đồ chơi mua vui cho những tin đồn sai lệch! |  | chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc mỉm cười thư giãn trong ngôi nhà cây xanh yên tĩnh với màu xanh dịu nhẹ hạnh phúc. |
| b06 | 00:59.7–01:11.4 (11.7s) | L41 | Đặc biệt hơn nữa, khi đứng trước gương tự nhìn thấy hình ảnh phản chiếu của chính mình, chú tắc kè hoa đực ngây thơ tưởng đó là kẻ thù xâm chiếm cành cây nên lập tức bật ngay bộ đèn led đỏ rực để dọa 'đối thủ trong gương' cực kỳ hài hước! |  | Cảnh hài hước: chú chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc đực đứng trước chiếc gương soi liền bật toàn thân đỏ rực lên dọa 'kẻ thù trong gương' đầy buồn cười. |
| b07 | 01:11.4–01:21.3 (9.9s) | L42 | Một số loài ở đảo Madagascar thậm chí chỉ có vòng đời ngắn ngủi kéo dài chưa đầy 1 năm — sống cực nhanh, đẻ trứng an toàn dưới đất ẩm trước mùa khô rồi để thế hệ tiếp theo tự nở ra đón mùa mưa mới! |  | Những quả trứng trắng nhỏ dưới lớp đất ẩm Madagascar nở ra chú chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc tí hon đón mùa mưa mới. |

### scene06 · BẢN ÁN VÔ TỘI & BÓNG ĐEN TẬP 60 CUỐI MÙA · 61.3s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:07.7 (7.7s) | L43 | Hội đồng xét xử xin tuyên bố đóng hồ sơ vụ án Tập 59: Bị Cáo Đổi Màu Tắc Kè Hoa hoàn toàn VÔ TỘI trước lời đồn trăm năm! Nó không phải chuyên gia |  | ngài thẩm phán rùa già đeo kính tròn tóc giả trắng cầm búa tòa án gỗ đóng dấu mộc xanh 'VÔ TỘI' rực rỡ lên hồ sơ Tập 59 trả lại danh dự cho chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc rạng rỡ giữa cầu vồng quang tử. |
| b02 | 00:07.7–00:16.2 (8.4s) | L43 | tàng hình theo hình vẽ nhân tạo, mà là bậc thầy truyền thông bằng tinh thể quang tử na-nô, pháo thủ lưỡi lò xo 1/100 giây và sở hữu camera kép xoay 360°! |  | ngài thẩm phán rùa già đeo kính tròn tóc giả trắng cầm búa tòa án gỗ đóng dấu mộc xanh 'VÔ TỘI' rực rỡ lên hồ sơ Tập 59 trả lại danh dự cho chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc rạng rỡ giữa cầu vồng quang tử. |
| b03 | 00:16.2–00:24.9 (8.8s) | L44 | Bạn ấn tượng nhất với điều nào hôm nay: tinh thể quang tử nói chuyện, chiếc lưỡi bắn 1/100 giây hay đôi mắt nhìn 2 hướng cùng lúc? Hãy bình luận suy nghĩ của bạn nhé! |  | Ba huy hiệu tỏa sáng quanh chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc: mạng tinh thể nano, lưỡi lò xo 1/100 giây và đôi mắt xoay 360 độ cùng dấu hỏi. |
| b04 | 00:24.9–00:33.8 (8.9s) | L45 | KHOAN ĐÃ! Chuông khép mùa của bộ sưu tập mười tập từ 50 mốt đến 60 vừa đổ dồn trên đồng cỏ hoang dã châu Phi để đón BÀ TRÙM TỐI THƯỢNG CỦA TẬP 60! |  | Cảnh teaser Tập 60 cuối mùa cực kỳ bí ẩn: trên ngai vàng đồng cỏ châu Phi dưới hoàng hôn rực đỏ nổi lên BÓNG ĐEN NỮ HOÀNG SĂN MỒI đứng hiên ngang giữa đàn dưới kèm dấu hỏi chấm vàng. KHÔNG có chú tắc kè hoa đeo cà vạt đen trong cảnh này. |
| b05 | 00:33.8–00:47.2 (13.4s) | L46 | Bóng đen bí ẩn đang bước lên ngai vàng đế chế nữ quyền kia sở hữu luật lệ khiến cả châu Phi sững sờ: con cái to lớn cầm quyền tối thượng, còn con đực trưởng thành địa vị THẤP HƠN CẢ CON NON mới đẻ! Kẻ từng bị phim hoạt hình vu oan chỉ biết ăn trộm xác thối này thực ra |  | Cảnh teaser Tập 60: BÓNG ĐEN BÀ TRÙM NỮ QUYỀN đội vương miện đè bẹp chữ đực trưởng thành xuống dưới con non, bên cạnh hàm răng 1.100 PSI nghiền xương trắng kèm dấu hỏi lớn. KHÔNG có chú tắc kè hoa đeo cà vạt đen trong cảnh này. |
| b06 | 00:47.2–01:01.3 (14.1s) | L46 | tự đi săn tới 60 đến 80% bữa ăn, hàm răng nghiền nát cả xương với lực cắn trên 1.100 PSI... và tiếng cười khanh khách nổi tiếng hóa ra là tín hiệu báo căng thẳng! Bạn đoán xem BÀ TRÙM ĐẾ CHẾ NỮ QUYỀN Tập 60 là loài nào? Bình luận đáp án ngay nhé! |  | Cảnh teaser Tập 60: BÓNG ĐEN BÀ TRÙM NỮ QUYỀN đội vương miện đè bẹp chữ đực trưởng thành xuống dưới con non, bên cạnh hàm răng 1.100 PSI nghiền xương trắng kèm dấu hỏi lớn. KHÔNG có chú tắc kè hoa đeo cà vạt đen trong cảnh này. |

## 5. Phân cảnh Shorts — từng beat

Banner: **BẠN ĐÃ BỊ LỪA: / TẮC KÈ ĐỔI MÀU ĐỂ...** · giọng 39.0s + đệm 1.5s

| Beat | Bắt đầu | Ảnh | Lời thoại | Sticker |
|---|---|---|---|---|
| s01 | 00:00.0 | S01 | Bạn đã bị lừa suốt bao năm qua: tắc kè hoa KHÔNG |  |
| s02 | 00:03.6 | S01b | hề đổi màu để ngụy trang biến hình theo bức tường hay tấm vải ca-rô đâu! |  |
| s03 | 00:07.2 | S02 | Nghiên cứu đột phá năm 2015 vừa minh oan hoàn toàn cho sinh vật kỳ diệu này! | **MINH OAN** · khám phá năm 2015 · L/580 · [0.5, 0.5] |
| s04 | 00:12.3 | S03 | Hóa ra dưới lớp da tắc kè hoa chứa hàng tỷ tinh thể quang tử na-nô xếp như mạng lưới gương! |  |
| s05 | 00:17.5 | S04 | Khi muốn 'nói chuyện' tán tỉnh hoặc cảnh báo đối thủ, nó kéo giãn |  |
| s06 | 00:21.1 | S04b | các tinh thể đó để đổi ánh sáng xanh sang đỏ rực hệt như bật bảng đèn LED cảm xúc! |  |
| s07 | 00:25.3 | S05 | Không chỉ vậy, tắc kè hoa còn bắn chiếc lưỡi lò xo dài gấp đôi cơ thể trong đúng 1/100 giây | **1/100 GIÂY** · lưỡi dài gấp 2 thân · R/600 · [0.5, 0.5] |
| s08 | 00:31.2 | S06 | với lớp nước bọt dính gấp 400 lần nước bọt người! | **DÍNH X400** · keo sinh học siêu dính · L/620 · [0.5, 0.5] |
| s09 | 00:33.9 | S07 | Đúng là bậc thầy công nghệ nano của tự nhiên chứ chẳng phải ảo thuật tàng hình như tin đồn đâu nhé! |  |

## 6. Prompt Gemini đầy đủ (nguyên văn đã gửi)

<details><summary>L01</summary>

```text
HÌNH L01 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Gõ búa khai mạc phiên tòa minh oan thế kỷ! Hôm nay vành móng ngựa phòng xử án không tiếp một sát thủ hung tợn nào nữa, mà đứng trước hội đồng xét xử là bị cáo sặc sỡ nhất vương quốc bò sát — kẻ mang oan án suốt hàng trăm năm mang tên Tắc Kè Hoa!". Bố cục: Phòng xử án ánh sáng lăng kính cầu vồng rực rỡ: ngài thẩm phán rùa già đeo kính tròn tóc giả trắng cầm búa tòa án gỗ gõ búa gỗ vang dội lên bàn cân công lý trong khi chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc bước lên vành móng ngựa.
```
</details>

<details><summary>L02</summary>

```text
HÌNH L02 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tội danh giả tạo từng in trắng đen trong hàng tá sách vở cũ chính là: 'đổi màu da như tắc kè hoa để tàng hình ngụy trang theo mọi đồ vật xung quanh'! Nhưng xin lỗi quý vị — toàn bộ nhân loại đã bị một cú lừa ngoạn mục!". Bố cục: Tờ cáo trạng đóng mộc 'ĐỔI MÀU NGỤY TRANG 100 NĂM' trên bàn chứng cứ bị dấu X đỏ khổng lồ gạch phăng đầy bất ngờ. KHÔNG có chú tắc kè hoa đeo cà vạt đen trong cảnh này.
```
</details>

<details><summary>L03</summary>

```text
HÌNH L03 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hôm nay ban luật sư bào chữa xin đặt mật danh thân thương cho ngài là Bị Cáo Đổi Màu! Và ngay bây giờ chúng tôi sẽ trình lên ba tập bằng chứng khoa học rúng động khiến cả phòng xử án phải mắt tròn mắt dẹt!". Bố cục: Bàn luật sư bào chữa dựng 3 tập hồ sơ bằng chứng ánh sáng lăng kính bên cạnh chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc đang xoay hai mắt nhìn hóm hỉnh.
```
</details>

<details><summary>L04</summary>

```text
HÌNH L04 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thưa thẩm phán ơi, hồi nhỏ cháu đọc truyện thấy bảo đặt con tắc kè hoa lên tấm vải kẻ ca-rô hay cái bánh chưng là nó biến hình y hệt luôn mà ạ?!". Bố cục: BÊN TRÁI bé con hoạt hình ôm quyển truyện tranh cũ tròn mắt ngạc nhiên ôm quyển sách cũ vẽ vải ca-rô thắc mắc; BÊN PHẢI hình ảnh chiếc bánh chưng xanh và tấm vải ca-rô có dấu hỏi vàng. KHÔNG có chú tắc kè hoa đeo cà vạt đen trong cảnh này.
```
</details>

<details><summary>L05</summary>

```text
HÌNH L05 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bé con bị mấy bức ảnh ghép ngày xưa lừa rồi cháu ơi! Công trình nghiên cứu chấn động năm 2015 vừa bóc phốt sạch sẽ: Bị Cáo Đổi Màu đổi sắc tố chủ yếu KHÔNG phải để bắt chước màu tường hay tấm vải ca-rô đâu!". Bố cục: Nhân chứng nghiên cứu năm 2015 bước lên giơ bảng kính hiển vi bóc phốt bức ảnh ghép vải ca-rô nổi tiếng.
```
</details>

<details><summary>L06</summary>

```text
HÌNH L06 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nó đổi màu như một chiếc màn hình cảm xúc sống để 'nói chuyện' với đồng loại, khoe sắc tán tỉnh, cảnh báo đối thủ và điều chỉnh nhiệt độ cơ thể! Chưa kể ngài còn giấu hai món siêu công nghệ đỉnh cao: chiếc lưỡi tên lửa bắn nhanh hơn siêu xe và đôi mắt tháp pháo xoay 360° độc lập!". Bố cục: chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc bật bảng biểu cảm cảm xúc lơ lửng trên đầu cùng hình vẽ chiếc lưỡi tên lửa và đôi mắt tháp pháo xoay 360°.
```
</details>

<details><summary>L07</summary>

```text
HÌNH L07 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hầu hết các loài của gia đình Bị Cáo Đổi Màu đều có xuất xứ từ hòn đảo thần tiên Madagascar — nơi sinh sống của cả loài khổng lồ dài gần 68cm lẫn loài tí hon nhỏ xíu chỉ dài 22mm đứng vừa trên đầu móng tay người lớn! Hơn thế nữa, hơn một nửa số loài tắc kè hoa quý hiếm nhất hành tinh hiện chỉ sinh sống độc quyền trên những khu rừng nhiệt đới ở đảo Madagascar xa xôi!". Bố cục: Bản đồ đảo Madagascar đặt cạnh hai thái cực kích thước: loài Parson dài tới 68cm và chú tắc kè tí hon 22mm đậu gọn trên đầu móng tay.
```
</details>

<details><summary>L08</summary>

```text
HÌNH L08 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mời hội đồng xét xử mời ngay nhân chứng số một bước lên bục: công trình công bố năm 2015 của nhóm nhà sinh vật học Đại học Geneva!". Bố cục: Phiên điều trần nhân chứng năm 2015 từ Đại học Geneva mang mẫu kính hiển vi đặt ngay trước bục tòa án. KHÔNG có chú tắc kè hoa đeo cà vạt đen trong cảnh này.
```
</details>

<details><summary>L09</summary>

```text
HÌNH L09 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trước đây ai cũng tưởng Bị Cáo Đổi Màu đổi sắc giống cách họa sĩ đổ từng xô sơn màu đỏ xanh lên da. Nhưng khi soi kính hiển vi điện tử cực mạnh vào lớp da trong suốt của ngài, cả hội đồng lập tức bật ngửa!". Bố cục: So sánh hai giả thuyết: TRÁI xô sơn họa sĩ vẽ tắc kè bị gạch X đỏ; PHẢI kính hiển vi điện tử soi thấy lớp da trong suốt kỳ diệu. KHÔNG có chú tắc kè hoa đeo cà vạt đen trong cảnh này.
```
</details>

<details><summary>L10</summary>

```text
HÌNH L10 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bí mật thực sự nằm ở hai tầng tế bào chứa hàng tỷ TINH THỂ QUANG TỬ hình học siêu nhỏ xếp ngăn nắp như mạng tinh thể na-nô! Ở trạng thái bình tĩnh thư giãn, các tinh thể tầng trên xếp khít chặt vào nhau nên chỉ phản xạ bước sóng ánh sáng xanh lam dịu mắt!". Bố cục: Phóng đại lớp da của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc: hàng tỷ TINH THỂ QUANG TỬ lục giác xếp khít ngăn nắp phản xạ tia sáng xanh lam êm dịu.
```
</details>

<details><summary>L11</summary>

```text
HÌNH L11 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng chỉ cần một gã đối thủ đực láo xược bước lại gần lãnh thổ hay gặp cô nàng xinh đẹp muốn làm quen, Bị Cáo Đổi Màu lập tức kéo giãn khoảng cách giữa các tinh thể na-nô ra chỉ vài phần tỷ mét!". Bố cục: Khi gặp chú tắc kè đối thủ đứng gần cành cây, chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc phồng cổ kéo giãn khoảng cách mạng lưới tinh thể nano trong da.
```
</details>

<details><summary>L12</summary>

```text
HÌNH L12 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngay tức khắc, mạng lưới tinh thể nới rộng đó bẻ gãy tia sáng theo bước sóng dài hơn, biến cả lớp da xanh ngọc thành rực vàng, cam cháy hoặc đỏ rực như chiếc bảng hiệu đèn LED đang hét lớn: 'Coi chừng tao đấy!'". Bố cục: Lớp da của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc chuyển rực từ xanh ngọc sang vàng cam và đỏ rực phát sáng như bảng đèn LED cảnh báo cực ngầu.
```
</details>

<details><summary>L13</summary>

```text
HÌNH L13 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ủa tòa ơi, vậy còn lớp tinh thể tầng sâu hơn dưới da thì làm nhiệm vụ gì thế ạ, bộ dự phòng khi lớp trên hỏng ạ?". Bố cục: BÊN TRÁI chú nhân vật hoạt hình ngơ ngác giơ tấm vải kẻ ô vuông ca-rô thắc mắc gãi đầu thắc mắc; BÊN PHẢI sơ đồ cắt lớp chỉ xuống tầng tế bào tinh thể sâu bên dưới lớp da xanh. KHÔNG có chú tắc kè hoa đeo cà vạt đen trong cảnh này.
```
</details>

<details><summary>L14</summary>

```text
HÌNH L14 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sai luôn rồi anh bạn ngơ ngác ơi! Lớp tinh thể tầng sâu ấy đóng vai trò như tấm phim cách nhiệt chống nắng thông minh! Khi trời nắng gắt, nó phản xạ tia hồng ngoại giúp Bị Cáo Đổi Màu giữ mát cơ thể; còn sáng sớm trời lạnh thì nó chuyển sang gam tối thẫm để hấp thụ nhanh từng giọt nắng sưởi ấm!". Bố cục: Tầng tinh thể sâu dưới da chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc đóng vai tấm phim cách nhiệt phản xạ tia hồng ngoại mặt trời trưa nóng và đổi sẫm sưởi ấm buổi sáng.
```
</details>

<details><summary>L15</summary>

```text
HÌNH L15 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế còn câu chuyện ngụy trang sao ạ? Thực ra màu mặc định bình thường của tắc kè hoa vốn đã tiệp với lá cây xanh hoặc cành cây khô sẵn rồi, nên chẳng cần đổi theo phông nền sặc sỡ nào hết — nó chỉ bật đèn màu khi cần giao tiếp cảm xúc thật mạnh thôi!". Bố cục: chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc xanh lá nằm bình thản hòa quyện tự nhiên giữa cành lá xanh sẵn có mà không cần biến màu sặc sỡ giả tạo.
```
</details>

<details><summary>L16</summary>

```text
HÌNH L16 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cũng vì sự nhạy cảm tâm lý này mà các bác sĩ thú y chỉ cần nhìn màu da của Bị Cáo Đổi Màu là đoán ngay được nó đang vui, đang buồn ngủ, đang bị stress hay đang hừng hực khí thế chiến đấu!". Bố cục: Bác sĩ thú y mỉm cười ghi chép bảng tâm trạng cầu vồng của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc: vui tươi, buồn ngủ hay hừng hực chiến đấu.
```
</details>

<details><summary>L17</summary>

```text
HÌNH L17 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí giới khoa học còn khám phá ra ở nhiều loài tắc kè hoa sống tại sa mạc Namibia, phản xạ nhiệt sâu của lớp tinh thể thứ hai giúp chúng sống sót dưới cái nắng gay gắt mà các loài thằn lằn khác phải chui xuống hang trốn nóng!". Bố cục: chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc đứng bình thản dưới ánh nắng gay gắt sa mạc Namibia nhờ lớp tinh thể sâu phản xạ tia nhiệt.
```
</details>

<details><summary>L18</summary>

```text
HÌNH L18 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chuyển sang vật chứng số hai khiến mọi kỹ sư chế tạo máy bắn tên lửa phải ngả mũ chào thua: cơ cấu chiếc LƯỠI LÒ XO siêu thanh của Bị Cáo Đổi Màu!". Bố cục: Vật chứng số hai đặt trên bàn tòa: mô hình giải phẫu cơ chế chiếc LƯỠI LÒ XO siêu tốc của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc phát sáng.
```
</details>

<details><summary>L19</summary>

```text
HÌNH L19 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhiều người tưởng tắc kè hoa thè lưỡi ra là dùng cơ bắp đẩy từ từ như các loài thằn lằn bình thường. Thế nhưng khi bật camera quay chậm siêu tốc lên kiểm chứng trước tòa, sự thật làm tất cả nín thở!". Bố cục: Ống kính camera quay chậm siêu tốc chiếu thẳng vào đầu chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc chuẩn bị ghi hình khoảnh khắc bóp cò chiếc lưỡi.
```
</details>

<details><summary>L20</summary>

```text
HÌNH L20 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chiếc lưỡi của Bị Cáo Đổi Màu có thể phóng dài vượt gấp 2 lần chiều dài thân mình — tức là giống như một người trưởng thành bỗng bắn lưỡi ra xa qua cả nửa căn phòng khách trong chớp mắt!". Bố cục: chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc phóng chiếc lưỡi dài vượt gấp 2 lần toàn bộ chiều dài thân mình vươn tít qua khung hình như sợi dây tên lửa.
```
</details>

<details><summary>L21</summary>

```text
HÌNH L21 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và tốc độ phóng của nó mới thực sự phi thực tế: nhờ hệ thống các ống mô đàn hồi cuộn chặt lên một xương sụn như dây thun súng cao su kéo căng hết cỡ, chỉ cần tháo chốt là chiếc lưỡi tăng tốc từ không lên gần 100 cây số giờ chỉ trong khoảng 1/100 giây!". Bố cục: Sơ đồ cắt lớp chiếc lưỡi đàn hồi quấn quanh xương sụn như súng cao su căng hết cỡ bắn vọt trong chớp mắt đúng 1/100 giây.
```
</details>

<details><summary>L22</summary>

```text
HÌNH L22 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Gia tốc ấy mạnh hơn cả phi công lái máy bay phản lực lúc phóng ghế thoát hiểm, đặc biệt ở những loài tắc kè hoa nhỏ bé nhất!". Bố cục: So sánh hài hước: chú châu chấu giật mình bay lơ lửng khi chiếc lưỡi phóng với gia tốc mạnh hơn phi công phóng ghế thoát hiểm.
```
</details>

<details><summary>L23</summary>

```text
HÌNH L23 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa dừng lại ở tốc độ tia chớp, đầu chiếc lưỡi kia tại sao con châu chấu hay bọ ngựa bám vào lại không bao giờ giãy thoát nổi?". Bố cục: Kính lúp phóng đại đầu chiếc lưỡi chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc kẹp chặt con bọ ngựa không thể giãy thoát dù kích thước to gần bằng miệng.
```
</details>

<details><summary>L24</summary>

```text
HÌNH L24 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bởi vì phần chóp lưỡi của Bị Cáo Đổi Màu tích hợp hai cơ chế song kiếm hợp bích: vừa co lõm vào ngay khoảnh khắc chạm mồi biến thành chiếc CỐC HÚT CHÂN KHÔNG cực mạnh, vừa phủ lớp nước bọt đặc quánh dính gấp 400 lần nước bọt con người!". Bố cục: Phẫu thuật đầu lưỡi ở GIỮA: chóp lưỡi lõm thành CỐC HÚT CHÂN KHÔNG phủ keo nước bọt đặc dính gấp 400 lần nước bọt người.
```
</details>

<details><summary>L25</summary>

```text
HÌNH L25 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ siêu keo sinh học kết hợp lực hút chân không ấy, Bị Cáo Đổi Màu nhẹ nhàng kéo gọn con mồi nặng tới gần bằng một phần ba trọng lượng cơ thể mình vào miệng trong nháy mắt!". Bố cục: chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc kéo gọn chú côn trùng nặng gần bằng 1/3 cơ thể mình thu hồi vào miệng trong nháy mắt ngon lành.
```
</details>

<details><summary>L26</summary>

```text
HÌNH L26 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí vào những ngày đông lạnh giá khiến loài bò sát nước màu lạnh khác lờ đờ chậm chạp, hệ thống bắn lò xo đàn hồi của Bị Cáo Đổi Màu gần như chẳng bị suy giảm tốc độ tẹo nào — đúng là vũ khí cơ học vượt qua thời tiết!". Bố cục: chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc quàng khăn len giữa trời đông mát lạnh vẫn giữ nguyên tốc độ bắn lò xo siêu đẳng nhờ cơ chế đàn hồi cơ học.
```
</details>

<details><summary>L27</summary>

```text
HÌNH L27 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi thu chiếc lưỡi dài hàng chục xăng-ti-mét vào khoang miệng trong tích tắc, xương móng đàn hồi tự động xếp gọn trở lại vào vị trí ban đầu sẵn sàng cho phát bắn tiếp theo ngay sau vài giây!". Bố cục: Xương móng đàn hồi xếp gọn chiếc lưỡi dài của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc trở lại khoang miệng sẵn sàng phát bắn kế tiếp.
```
</details>

<details><summary>L28</summary>

```text
HÌNH L28 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cô trợ lý ơi, khi bị cáo đang xoay mắt trái ra sau lưng mà mắt phải vẫn liếc thẳng về phía trước thế kia thì làm sao mà não bộ không bị rối tung lên vậy ạ? Câu hỏi cực hay luôn cô trợ lý ơi! Hãy đưa vật chứng số ba lên màn hình quét não: ĐÔI MẮT THÁP PHÁO ĐỘC LẬP xoay gần 360° của Bị Cáo Đổi Màu!". Bố cục: BÊN TRÁI là cô trợ lý tòa án mặc áo blouse cầm bản quét não kính lúp khoa học cầm bảng scan não ngỡ ngàng; BÊN PHẢI là chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc xoay mắt trái nhìn ra sau còn mắt phải liếc về phía trước.
```
</details>

<details><summary>L29</summary>

```text
HÌNH L29 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đôi mắt hình nón đặc biệt ấy được bọc gọn trong lớp mí mắt vảy kín chỉ chừa một lỗ con ngươi nhỏ xíu ở đỉnh, cho phép hai con mắt hoạt động như hai chiếc ống kính quan sát hoạt hình vui nhộn chạy hoàn toàn tách rời nhau trên hai trục!". Bố cục: Cận cảnh đôi mắt hình nón tháp pháo bọc vảy kín chừa lỗ con ngươi nhỏ của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc hoạt động trên hai trục độc lập hoàn toàn.
```
</details>

<details><summary>L30</summary>

```text
HÌNH L30 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong chế độ tuần tra an ninh, Bị Cáo Đổi Màu cùng lúc quét trọn vẹn gần 360° xung quanh mình: mắt phải canh chừng con chim săn mồi phía sau cành lá, còn mắt trái dò tìm chú dế mèn bò bên dưới!". Bố cục: Góc nhìn toàn cảnh 360°: mắt phải chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc canh chừng chú chim trên tán cây sau lưng, mắt trái rình chú dế bên dưới.
```
</details>

<details><summary>L31</summary>

```text
HÌNH L31 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng ngay khoảnh khắc phát hiện bữa trưa ngon lành, một phép màu thần kinh lập tức xảy ra: CẢ HAI CON MẮT đồng loạt xoay hướng về phía trước hội tụ vào ĐÚNG MỘT ĐIỂM DUY NHẤT!". Bố cục: Khoảnh khắc nhìn thẳng mục tiêu ngộ nghĩnh: cả hai con mắt tháp pháo của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc đồng loạt hướng về phía trước chập tia laser đỏ đúng một con dế.
```
</details>

<details><summary>L32</summary>

```text
HÌNH L32 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Lúc đó nó chuyển sang chế độ đo khoảng cách ba chiều chuẩn xác tới từng mi-li-mét bằng giác mạc phóng đại như ống kính máy ảnh chuyên nghiệp — tính đúng cự ly từng mi-li-mét trước khi bóp cò chiếc lưỡi lò xo!". Bố cục: Thước đo 3D lấy nét mi-li-mét bằng giác mạc phóng đại của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc trước khoảnh khắc bấm nút bắn lưỡi.
```
</details>

<details><summary>L33</summary>

```text
HÌNH L33 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và nhìn xuống bốn bàn chân của ngài kìa: năm ngón chân được hàn dính tự nhiên thành hai chiếc kìm càng cua đối xứng cực khéo léo để kẹp chặt mọi cành cây trơn trượt, cộng thêm chiếc đuôi cuộn xoắn ốc hoạt động hệt cánh tay thứ năm giúp ngài đứng yên lắc lư hệt chiếc lá trong gió!". Bố cục: Bàn chân kìm càng cua hai nhánh đối xứng của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc kẹp chặt cành cây trơn trượt kết hợp chiếc đuôi xoắn ốc làm cánh tay thứ năm.
```
</details>

<details><summary>L34</summary>

```text
HÌNH L34 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cái dáng đi giật cục tiến hai bước lùi một bước trông ngồ ngộ buồn cười ấy hóa ra lại là chiến thuật giả làm cành lá rung rinh trước gió rừng cực kỳ thông minh!". Bố cục: chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc bước đi giật cục tiến hai bước lùi một bước bắt chước hệt chiếc lá xanh rung rinh trước gió rừng.
```
</details>

<details><summary>L35</summary>

```text
HÌNH L35 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa dừng lại ở đôi mắt xoay tròn, Bị Cáo Đổi Màu còn có mí mắt hàn kín chỉ để lộ lỗ đồng tử tí hon giúp giảm chói nắng và tập trung ánh sáng như ống ngắm của thợ săn chuyên nghiệp!". Bố cục: Cận cảnh lỗ đồng tử tí hon nằm giữa mí mắt vảy kín của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc hoạt động như ống ngắm thợ săn.
```
</details>

<details><summary>L36</summary>

```text
HÌNH L36 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Này cháu ơi, trên mạng ông thấy đầy video con tắc kè hoa leo lên cây bút màu xanh đỏ tím vàng rồi đổi đúng cái màu vỏ bút đó trong nháy mắt, chả lẽ toàn đồ dựng kỹ xảo à cháu?". Bố cục: BÊN TRÁI cụ già râu trắng cầm chiếc điện thoại chiếu video kỹ xảo tắc kè bút màu giơ điện thoại phát clip tắc kè đổi màu theo cây bút màu; BÊN PHẢI dấu mộc 'KỸ XẢO CGI' đóng thẳng vào màn hình. KHÔNG có chú tắc kè hoa đeo cà vạt đen trong cảnh này.
```
</details>

<details><summary>L37</summary>

```text
HÌNH L37 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cụ ơi, hàng trăm triệu người từng tin sái cổ mấy đoạn clip dựng kỹ xảo máy tính nổi tiếng đó đấy ạ! Thực tế ngoài đời, nếu cụ đặt Bị Cáo Đổi Màu lên một chiếc hộp sơn màu hồng cánh sen hay bàn cờ vua kẻ ô vuông, nó sẽ đứng ngơ ngác nhìn cụ chứ không bao giờ biến thành hình ca-rô đâu!". Bố cục: Cảnh hài hước: chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc ngồi trên bàn cờ vua kẻ ô vuông đen trắng ngơ ngác nhún vai bất lực chứ hoàn toàn không biến thành bàn cờ.
```
</details>

<details><summary>L38</summary>

```text
HÌNH L38 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bảng màu tự nhiên của mỗi loài tắc kè hoa bị giới hạn bởi chính cấu trúc tinh thể na-nô di truyền sẵn trong gen của loài đó! Ví dụ loài tắc kè hoa báo có thể chuyển tông xanh sang đỏ cam rực rỡ, còn nhiều loài khác chỉ xoay quanh tông xanh lá, vàng nâu và đen sẫm!". Bố cục: Hai bảng màu phổ khác nhau đặt cạnh hai loài tắc kè hoa chứng minh mỗi loài có bộ gen tinh thể màu riêng giới hạn.
```
</details>

<details><summary>L39</summary>

```text
HÌNH L39 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hơn nữa, việc cố tình đặt Bị Cáo Đổi Màu lên những vật thể lạ màu sặc sỡ để ép nó đổi màu liên tục thực ra khiến nó bị căng thẳng hoảng sợ tột độ — lúc nó chuyển sang màu đen thẫm hoặc đốm sẫm không phải 'ngụy trang thất bại' đâu mà là đang la hét xin tha đấy!". Bố cục: Chú chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc bị đặt lên đồ vật sặc sỡ bỗng chuyển đốm xám sẫm mồ hôi rơi tỏ ý căng thẳng mệt mỏi kêu xin được để yên.
```
</details>

<details><summary>L40</summary>

```text
HÌNH L40 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thật kỳ diệu khi biết điều nhỏ nhoi này đúng không quý vị: hiểu đúng ngôn ngữ màu sắc của Bị Cáo Đổi Màu giúp chúng ta tôn trọng bản chất tự nhiên tuyệt vời thay vì biến nó thành đồ chơi mua vui cho những tin đồn sai lệch!". Bố cục: chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc mỉm cười thư giãn trong ngôi nhà cây xanh yên tĩnh với màu xanh dịu nhẹ hạnh phúc.
```
</details>

<details><summary>L41</summary>

```text
HÌNH L41 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đặc biệt hơn nữa, khi đứng trước gương tự nhìn thấy hình ảnh phản chiếu của chính mình, chú tắc kè hoa đực ngây thơ tưởng đó là kẻ thù xâm chiếm cành cây nên lập tức bật ngay bộ đèn led đỏ rực để dọa 'đối thủ trong gương' cực kỳ hài hước!". Bố cục: Cảnh hài hước: chú chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc đực đứng trước chiếc gương soi liền bật toàn thân đỏ rực lên dọa 'kẻ thù trong gương' đầy buồn cười.
```
</details>

<details><summary>L42</summary>

```text
HÌNH L42 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Một số loài ở đảo Madagascar thậm chí chỉ có vòng đời ngắn ngủi kéo dài chưa đầy 1 năm — sống cực nhanh, đẻ trứng an toàn dưới đất ẩm trước mùa khô rồi để thế hệ tiếp theo tự nở ra đón mùa mưa mới!". Bố cục: Những quả trứng trắng nhỏ dưới lớp đất ẩm Madagascar nở ra chú chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc tí hon đón mùa mưa mới.
```
</details>

<details><summary>L43</summary>

```text
HÌNH L43 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hội đồng xét xử xin tuyên bố đóng hồ sơ vụ án Tập 59: Bị Cáo Đổi Màu Tắc Kè Hoa hoàn toàn VÔ TỘI trước lời đồn trăm năm! Nó không phải chuyên gia tàng hình theo hình vẽ nhân tạo, mà là bậc thầy truyền thông bằng tinh thể quang tử na-nô, pháo thủ lưỡi lò xo 1/100 giây và sở hữu camera kép xoay 360°!". Bố cục: ngài thẩm phán rùa già đeo kính tròn tóc giả trắng cầm búa tòa án gỗ đóng dấu mộc xanh 'VÔ TỘI' rực rỡ lên hồ sơ Tập 59 trả lại danh dự cho chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc rạng rỡ giữa cầu vồng quang tử.
```
</details>

<details><summary>L44</summary>

```text
HÌNH L44 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bạn ấn tượng nhất với điều nào hôm nay: tinh thể quang tử nói chuyện, chiếc lưỡi bắn 1/100 giây hay đôi mắt nhìn 2 hướng cùng lúc? Hãy bình luận suy nghĩ của bạn nhé!". Bố cục: Ba huy hiệu tỏa sáng quanh chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc: mạng tinh thể nano, lưỡi lò xo 1/100 giây và đôi mắt xoay 360 độ cùng dấu hỏi.
```
</details>

<details><summary>L45</summary>

```text
HÌNH L45 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "KHOAN ĐÃ! Chuông khép mùa của bộ sưu tập mười tập từ 50 mốt đến 60 vừa đổ dồn trên đồng cỏ hoang dã châu Phi để đón BÀ TRÙM TỐI THƯỢNG CỦA TẬP 60!". Bố cục: Cảnh teaser Tập 60 cuối mùa cực kỳ bí ẩn: trên ngai vàng đồng cỏ châu Phi dưới hoàng hôn rực đỏ nổi lên BÓNG ĐEN NỮ HOÀNG SĂN MỒI đứng hiên ngang giữa đàn dưới kèm dấu hỏi chấm vàng. KHÔNG có chú tắc kè hoa đeo cà vạt đen trong cảnh này.
```
</details>

<details><summary>L46</summary>

```text
HÌNH L46 (16:9 ngang, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bóng đen bí ẩn đang bước lên ngai vàng đế chế nữ quyền kia sở hữu luật lệ khiến cả châu Phi sững sờ: con cái to lớn cầm quyền tối thượng, còn con đực trưởng thành địa vị THẤP HƠN CẢ CON NON mới đẻ! Kẻ từng bị phim hoạt hình vu oan chỉ biết ăn trộm xác thối này thực ra tự đi săn tới 60 đến 80% bữa ăn, hàm răng nghiền nát cả xương với lực cắn trên 1.100 PSI... và tiếng cười khanh khách nổi tiếng hóa ra là tín hiệu báo căng thẳng! Bạn đoán xem BÀ TRÙM ĐẾ CHẾ NỮ QUYỀN Tập 60 là loài nào? Bình luận đáp án ngay nhé!". Bố cục: Cảnh teaser Tập 60: BÓNG ĐEN BÀ TRÙM NỮ QUYỀN đội vương miện đè bẹp chữ đực trưởng thành xuống dưới con non, bên cạnh hàm răng 1.100 PSI nghiền xương trắng kèm dấu hỏi lớn. KHÔNG có chú tắc kè hoa đeo cà vạt đen trong cảnh này.
```
</details>

<details><summary>S01</summary>

```text
HÌNH S01 (DỌC 9:16, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Bạn đã bị lừa suốt bao năm qua: tắc kè hoa KHÔNG hề đổi màu để ngụy trang biến hình theo bức tường hay tấm vải ca-rô đâu!". Bố cục: chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc giật mình chỉ tay gạt phăng bức tường vải kẻ ô vuông ca-rô có chữ X đỏ gạch bỏ lời đồn ngụy trang giả.
```
</details>

<details><summary>S02</summary>

```text
HÌNH S02 (DỌC 9:16, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Nghiên cứu đột phá năm 2015 vừa minh oan hoàn toàn cho sinh vật kỳ diệu này!". Bố cục: Nhân chứng tòa án năm 2015 soi kính hiển vi chứng minh bản án oan trăm năm được gỡ bỏ hoàn toàn trước tòa. KHÔNG có chú tắc kè hoa đeo cà vạt đen trong cảnh này.
```
</details>

<details><summary>S03</summary>

```text
HÌNH S03 (DỌC 9:16, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Hóa ra dưới lớp da tắc kè hoa chứa hàng tỷ tinh thể quang tử na-nô xếp như mạng lưới gương!". Bố cục: Phóng đại lớp da của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc: hàng tỷ tinh thể quang tử nano lục giác xếp thẳng hàng như gương phản chiếu ánh sáng.
```
</details>

<details><summary>S04</summary>

```text
HÌNH S04 (DỌC 9:16, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Khi muốn 'nói chuyện' tán tỉnh hoặc cảnh báo đối thủ, nó kéo giãn các tinh thể đó để đổi ánh sáng xanh sang đỏ rực hệt như bật bảng đèn LED cảm xúc!". Bố cục: chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc kéo giãn mạng tinh thể biến đổi từ xanh lam sang đỏ cam rực rỡ phát sáng biểu tượng cảm xúc nói chuyện.
```
</details>

<details><summary>S05</summary>

```text
HÌNH S05 (DỌC 9:16, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Không chỉ vậy, tắc kè hoa còn bắn chiếc lưỡi lò xo dài gấp đôi cơ thể trong đúng 1/100 giây với lớp". Bố cục: chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc bắn chiếc lưỡi lò xo dài gấp 2 lần cơ thể phóng như tia chớp chỉ mất 1/100 giây cực nhanh.
```
</details>

<details><summary>S06</summary>

```text
HÌNH S06 (DỌC 9:16, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "nước bọt dính gấp 400 lần nước bọt người!". Bố cục: Chú châu chấu dính chặt không thể thoát trên đầu chóp lưỡi phủ keo nước bọt dính gấp 400 lần người của chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc.
```
</details>

<details><summary>S07</summary>

```text
HÌNH S07 (DỌC 9:16, phong cách Phiên Tòa Lăng Kính Quang Tử & Tinh Thể Nano (Prismatic Photonics Trial) và nhân vật chú tắc kè hoa hoạt hình đeo cà vạt đen nhỏ và đuôi cuộn xoắn ốc; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Đúng là bậc thầy công nghệ nano của tự nhiên chứ chẳng phải ảo thuật tàng hình như tin đồn đâu nhé!". Bố cục: chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc đeo dấu mộc VÔ TỘI xoay hai mắt nhìn hóm hỉnh tỏa sáng cầu vồng công nghệ nano trên cành cây, khép lại câu chuyện.
```
</details>

<details><summary>_first_long</summary>

```text
Tạo hình ảnh (cảnh 1/46 của video YouTube về Tắc Kè Hoa). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Phiên Tòa Minh Oan Quang Tử Lăng Kính & Hồ Sơ Sắc Tố Nano (Prismatic Photonics Trial & Nano-Crystal Sketch): nét vẽ hoạt hình điều tra sắc sảo phối ánh sắc cầu vồng lăng kính, lưới tinh thể lục giác guanine lấp lánh trên giấy hồ sơ kem ấm và bục tòa án gỗ gụ cổ điển; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc. Nhân vật phụ cố định: ngài thẩm phán rùa già đeo kính tròn tóc giả trắng cầm búa tòa án gỗ; bé con hoạt hình ôm quyển truyện tranh cũ tròn mắt ngạc nhiên; chú nhân vật hoạt hình ngơ ngác giơ tấm vải kẻ ô vuông ca-rô thắc mắc; cô trợ lý tòa án mặc áo blouse cầm bản quét não kính lúp khoa học; cụ già râu trắng cầm chiếc điện thoại chiếu video kỹ xảo tắc kè bút màu. 
```
</details>

<details><summary>_first_shorts</summary>

```text
Tạo hình ảnh (cảnh 1/7 của video YouTube Shorts về Tắc Kè Hoa). QUY CHUẨN CHUNG cho mọi cảnh: tỉ lệ DỌC 9:16; phong cách Phiên Tòa Minh Oan Quang Tử Lăng Kính & Hồ Sơ Sắc Tố Nano (Prismatic Photonics Trial & Nano-Crystal Sketch): nét vẽ hoạt hình điều tra sắc sảo phối ánh sắc cầu vồng lăng kính, lưới tinh thể lục giác guanine lấp lánh trên giấy hồ sơ kem ấm và bục tòa án gỗ gụ cổ điển; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú tắc kè hoa hoạt hình dễ thương sặc sỡ xanh lam pha điểm cam vàng rực rỡ, đeo chiếc cà vạt đen nhỏ của bị cáo trước tòa, hai mắt xoay độc lập ngộ nghĩnh và đuôi cuộn xoắn ốc. Nhân vật phụ: ngài thẩm phán rùa già đeo kính tròn tóc giả trắng cầm búa tòa án gỗ; bé con hoạt hình ôm quyển truyện tranh cũ tròn mắt ngạc nhiên; chú nhân vật hoạt hình ngơ ngác giơ tấm vải kẻ ô vuông ca-rô thắc mắc; cô trợ lý tòa án mặc áo blouse cầm bản quét não kính lúp khoa học; cụ già râu trắng cầm chiếc điện thoại chiếu video kỹ xảo tắc kè bút màu. 
```
</details>

## 7. SEO

- **title:** Tắc Kè Hoa: Sự Thật Cú Lừa Đổi Màu Trăm Năm?! | Tập 59
- **hook_paragraph:** Phiên tòa minh oan cho lời đồn trăm năm về Tắc Kè Hoa: công trình năm 2015 chứng minh nó dùng tinh thể quang tử guanine dưới da để giao tiếp cảm xúc và điều chỉnh nhiệt độ chứ không bắt chước vải ca-rô, kết hợp chiếc lưỡi lò xo bắn nhanh trong 1/100 giây và đôi mắt tháp pháo xoay 360° độc lập!
- **question:** Bạn bất ngờ nhất với sự thật nào của Tắc Kè Hoa: đổi màu bằng tinh thể nano để giao tiếp, lưỡi bắn 1/100 giây hay đôi mắt nhìn hai hướng cùng lúc? Và bạn đoán BÀ TRÙM ĐẾ CHẾ NỮ QUYỀN Tập 60 châu Phi là loài nào?
- **next_teaser:** Tập 60 (Cuối chùm 51-60): Biệt đội Đế Chế Nữ Quyền đồng cỏ châu Phi — nơi con cái cầm quyền tối thượng, tự săn 60-80% bữa ăn và nghiền xương 1.100 PSI!
- **shorts_title:** Tắc kè hoa KHÔNG đổi màu để ngụy trang — sự thật gây sốc?! 🦎🌈 #độngvật #tắckè
- **shorts_desc:** Nghiên cứu 2015 chứng minh Tắc Kè Hoa điều chỉnh tinh thể quang tử nano trong da để giao tiếp cảm xúc và giữ nhiệt chứ không phải để bắt chước đồ vật — cộng lưỡi bắn nhanh 1/100 giây!
- **bullets:** Nghiên cứu 2015 (Univ. Geneva): tinh thể quang tử nano guanine đổi bước sóng ánh sáng để 'nói chuyện' · Tầng tinh thể sâu hơn phản xạ tia hồng ngoại điều hòa thân nhiệt nắng nóng · Chiếc lưỡi đàn hồi dài gấp 2 thân bắn ra trong 1/100 giây với nước bọt dính gấp 400 lần người · Đôi mắt tháp pháo xoay độc lập 360° rồi hội tụ lấy nét 3D trước khi bắn
- **tags:** tắc kè hoa, tac ke hoa, tắc kè hoa đổi màu, vì sao tắc kè hoa đổi màu, sự thật tắc kè hoa, vẽ chuyện hoang dã, thế giới động vật, khoa học động vật, tập 59

## 8. Lệnh tái tạo tập này (theo thứ tự)

```bash
python src/episode/pipeline.py check  projects/tap-59-tac-ke-hoa
python src/episode/pipeline.py tts    projects/tap-59-tac-ke-hoa     # chạy nền; part đã có trong audio/vs/ được giữ
python src/episode/pipeline.py align  projects/tap-59-tac-ke-hoa     # match >= 0.9 mỗi chương
python src/episode/pipeline.py spec   projects/tap-59-tac-ke-hoa     # phải in 'spec OK'
python scripts/audit_beats.py projects/tap-59-tac-ke-hoa              # Image reuse: {} ; mọi hold 3-15s
python src/episode/pipeline.py render projects/tap-59-tac-ke-hoa --force
python scripts/beat_sheet.py projects/tap-59-tac-ke-hoa               # xem renders/beat_audit/sceneXX.jpg
python scripts/hum_probe.py projects/tap-59-tac-ke-hoa/audio/shorts.wav projects/tap-59-tac-ke-hoa/renders/tap-59-tac-ke-hoa_shorts.mp4
python src/episode/pipeline.py qa     projects/tap-59-tac-ke-hoa
python src/episode/pipeline.py seo    projects/tap-59-tac-ke-hoa
python src/episode/episode_doc.py     projects/tap-59-tac-ke-hoa
```
