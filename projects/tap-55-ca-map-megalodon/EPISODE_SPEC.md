# TẬP 55 — CÁ MẬP MEGALODON · TÀI LIỆU SẢN XUẤT ĐẦY ĐỦ (`tap-55-ca-map-megalodon`)

> Tài liệu sinh tự động từ dữ liệu thật của tập bằng `python src/episode/episode_doc.py projects/tap-55-ca-map-megalodon`.
> Dùng nó làm **khuôn mẫu đối chiếu** khi làm lại/làm tập mới: mỗi câu thoại ↔ 1 hình ↔ 1 prompt ↔ sticker chỉ đúng chi tiết.
> Quy trình chuẩn: `.agents/skills/core/episode-production/SKILL.md` · Hướng dẫn tổng: `docs/QUY_TRINH_SAN_XUAT_TAP_CHUAN.md`.

> **Format kể chuyện:** `F5` · **Persona giọng:** `nha_khoa_hoc` (`docs/strategy/FORMAT_KE_CHUYEN.md`, `docs/HE_THONG_GIONG_DOC_DA_PHONG_CACH.md`).

## 1. Tổng quan & kết quả

| Mục | Giá trị |
|---|---|
| Con vật | Cá Mập Megalodon |
| Tiêu đề YouTube | Megalodon: Ai Đã Hạ Sát Quái Vật Biển 60 Tấn?! \| Tập 55 |
| Video dài | `renders/tap-55-ca-map-megalodon_long.mp4` — 8:57.5 (537.5s) |
| Shorts | `renders/tap-55-ca-map-megalodon_shorts.mp4` — 0:45.2 (45.2s) |
| Thumbnail | `renders/tap-55-ca-map-megalodon_thumbnail.jpg` |
| Số hình | dài 55 beat / 46 ảnh riêng; Shorts 11 beat |
| Giọng | VoiceStudio OmniVoice, clone `assets/voice_refs/adam_funny_ep1.wav`, speed 1.05, steps 32, **tempo dài 1.12**, Shorts tempo tự tính (≥ 1.1) |
| Thời lượng tối thiểu video dài | 08:30.0 (TASTE-61) |

## 2. Nhân vật & quy chuẩn hình

Prompt mở đầu chat Gemini (quy chuẩn chung + nhân vật cố định) đã dùng thật:

```text
Tạo hình ảnh (cảnh 1/46 của video YouTube về Cá Mập Megalodon). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Pháp Y Hóa Thạch Cổ Sinh Học & Phòng Thí Nghiệm Đen-Tím Neon (Prehistoric Fossil Forensics & Bio-Lab Spectrometer): nét vẽ kỹ thuật sắc bén kết hợp mô hình khung xương sụn 3D phát quang, biểu đồ phổ đồng vị kẽm và nhiệt ảnh hồng ngoại đại dương cổ đại; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang. Nhân vật phụ cố định: cô trợ lý phòng pháp y cổ sinh vật học mặc áo blouse cầm chiếc răng hóa thạch lớn; chú nhân vật hoạt hình ngơ ngác đội nón thí nghiệm tròn mắt hỏi ngạc nhiên; cụ già thủy thủ râu trắng đeo kính tròn cầm máy tính bảng đọc tin đồn biển sâu. 
```

Prompt các hình sau theo mẫu: `HÌNH Lxx (16:9 ngang, cùng quy chuẩn comic 2D whiteboard và cùng nhân vật …; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "<câu>". Bố cục: <TRÁI/GIỮA/PHẢI, ai làm gì, biểu cảm, đạo cụ hình ảnh hóa con số>`

## 3. Lời đọc đưa vào VoiceStudio (nguyên văn, có tag cảm xúc)

Tag chỉ dành cho giọng đọc, **không bao giờ hiện trên phụ đề** (pipeline tự bỏ). Số đọc bằng chữ, phụ đề hiện số qua `display_fix`.

### scene01 — MỞ HỒ SƠ PHÁP Y ĐẠI DƯƠNG CỔ ĐẠI
*Thẻ chương:* CHIẾC RĂNG TO BẰNG CẢ BÀN TAY

*Badge:* `PHÁP Y HÓA THẠCH` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene01_p0.wav` (256 ký tự) · mood `tram_bi_an`

```text
Chào mừng cả phòng thí nghiệm quay lại ca giải mã pháp y cổ sinh học tối mật! Hôm nay chúng ta không soi mẫu vật đang bơi ngoài biển đâu, mà sẽ đặt lên bàn kính hiển vi một chiếc răng hóa thạch màu đen bóng nặng trịch to bằng cả bàn tay người trưởng thành!
```
**Part 1** → `audio/vs/scene01_p1.wav` (171 ký tự) · mood `tram_bi_an`

```text
[surprise-oh] Đây là chứng tích sót lại của gã trùm đại dương từng thống trị suốt hai mươi triệu năm: Cá Mập Megalodon, kẻ được chúng tôi đặt mật danh là Bá Chủ Hóa Thạch!
```
**Part 2** → `audio/vs/scene01_p2.wav` (221 ký tự) · mood `hao_hung`

```text
Hồ sơ tái dựng ba chiều công bố gần đây khiến mọi nhà khoa học phải đứng bật dậy khỏi ghế: Bá Chủ Hóa Thạch dài từ mười lăm đến mười tám mét và nặng từ năm mươi đến sáu mươi tấn — nặng ngang mười con voi châu Phi gộp lại!
```
**Part 3** → `audio/vs/scene01_p3.wav` (212 ký tự) · mood `don_dap`

```text
Với hai trăm bảy mươi sáu chiếc răng cưa khổng lồ mỗi chiếc dài tới mười tám xăng-ti-mét, lực cắn tối đa của nó từng đạt một trăm tám mươi ngàn Newton, dư sức cắn đứt đôi một con cá voi cổ đại chỉ trong vài nhát!
```
**Part 4** → `audio/vs/scene01_p4.wav` (159 ký tự) · 🎭 cameo `co_tro_ly`

```text
Thưa giáo sư, khủng khiếp bất khả chiến bại như thế thì sao bỗng dưng khoảng ba triệu sáu trăm ngàn năm trước nó lại biến mất sạch sẽ không còn một mống vậy ạ?
```
**Part 5** → `audio/vs/scene01_p5.wav` (213 ký tự) · mood `nghiem_trang_gia`

```text
[laughter] Câu hỏi triệu đô đấy cô trợ lý ơi! Chúng ta sẽ bật máy phân tích đồng vị qua năm cấp độ thí nghiệm cực hạn để truy tìm xem: rốt cuộc hung thủ nào đã hạ gục gã sát thủ vĩ đại nhất từng bơi dưới đáy biển!
```
**Part 6** → `audio/vs/scene01_p6.wav` (214 ký tự) · mood `hao_hung`

```text
Hơn thế nữa, dấu vết hàm răng cưa của Bá Chủ Hóa Thạch còn xuất hiện từ châu Mỹ, châu Âu sang tới tận bờ biển châu Á — chứng minh đây từng là kẻ thống trị toàn cầu đúng nghĩa suốt hàng triệu năm trước khi biến mất!
```

### scene02 — GIẢI MÃ HÀM RĂNG 18CM
*Thẻ chương:* SO SÁNH RĂNG MEGALODON VS CÁ MẬP TRẮNG

*Badge:* `THỬ THÁCH CẤP 1` · *mood mặc định:* `hao_hung`

**Part 0** → `audio/vs/scene02_p0.wav` (311 ký tự) · mood `hao_hung`

```text
Ở cấp độ thí nghiệm thứ nhất, hãy đặt chiếc răng của Bá Chủ Hóa Thạch lên bàn cân so sánh ngay cạnh chiếc răng của Cá Mập Trắng hiện đại! Một chiếc răng cá mập trắng trưởng thành chỉ dài khoảng sáu xăng-ti-mét — trông khá đáng sợ cho tới khi ta đặt chiếc răng hóa thạch mười tám xăng-ti-mét xuống ngay bên cạnh!
```
**Part 1** → `audio/vs/scene02_p1.wav` (200 ký tự) · mood `don_dap`

```text
[surprise-wa] Dài gấp ba lần và dày đặc như một chiếc rìu đá thời tiền sử! Khung hàm của nó rộng tới mức hai người đàn ông trưởng thành đứng cạnh nhau vẫn lọt thỏm vào bên trong mà chưa chạm mép răng!
```
**Part 2** → `audio/vs/scene02_p2.wav` (258 ký tự) · mood `nghiem_trang_gia`

```text
Nhưng tại sao bộ xương toàn thân của gã khổng lồ này lại biến mất gần hết chỉ để lại răng? Bởi vì cũng giống mọi loài cá mập khác, toàn bộ khung xương của nó làm bằng SỤN mềm dễ phân hủy, chỉ có lớp men răng siêu cứng mới hóa thạch trường tồn cùng thời gian!
```
**Part 3** → `audio/vs/scene02_p3.wav` (312 ký tự) · mood `don_dap`

```text
Thú vị hơn nữa là dây chuyền thay răng không biết mệt mỏi: miệng Bá Chủ Hóa Thạch có tới năm hàng răng dự bị xếp lớp phía sau như băng đạn súng liên thanh tự động! Hễ chiếc nào gãy khi xé thịt cá voi là chiếc mới lập tức trượt lên thế chỗ sau vài ngày, giúp nó thay hơn bốn mươi ngàn chiếc răng suốt cả cuộc đời!
```
**Part 4** → `audio/vs/scene02_p4.wav` (232 ký tự) · mood `nghiem_trang_gia`

```text
Và tốc độ chuyển hóa năng lượng mới đáng kinh ngạc: với thân hình sáu mươi tấn đồ sộ, mỗi ngày Bá Chủ Hóa Thạch phải nạp vào người tới gần một trăm ngàn đơn vị calo — tương đương ăn sạch hơn nửa tấn thịt cá voi mới đủ xăng vận hành!
```
**Part 5** → `audio/vs/scene02_p5.wav` (257 ký tự) · mood `hao_hung`

```text
Thậm chí các hóa thạch xương cá voi cổ đại tìm thấy ở Nam Mỹ còn lưu lại vết răng cưa cực sâu cho thấy chiến thuật săn mồi tàn khốc của nó: nó thường tấn công thẳng vào vùng đuôi hoặc khung xương lồng ngực con mồi để làm mất khả năng bơi trước khi kết liễu!
```
**Part 6** → `audio/vs/scene02_p6.wav` (244 ký tự) · mood `bi_hai`

```text
Chưa hết đâu nhé, khi đo độ rộng chân răng bằng công thức cổ sinh học, các nhà khoa học còn bất ngờ nhận ra chỉ cần tìm thấy một chiếc răng lẻ mọc ở vị trí cửa hàm là họ có thể suy ngược ra chiều dài cả con quái vật như đo kích cỡ giày dép vậy!
```
**Part 7** → `audio/vs/scene02_p7.wav` (216 ký tự) · mood `tram_bi_an`

```text
Tuy nhiên cũng chính thói quen chỉ tìm thấy răng rải rác suốt nhiều thế kỷ từng khiến con người nhầm lẫn tai hại: thuở xưa nhiều học giả còn tưởng răng cá mập hóa thạch là lưỡi rồng hóa đá rơi từ trên trời xuống đấy!
```

### scene03 — BÍ MẬT CƠ THỂ ẤM HƠN NƯỚC BIỂN
*Thẻ chương:* ĐIỂM YẾU TỪ CHÍNH CỖ MÁY SƯỞI ẤM

*Badge:* `THỬ THÁCH CẤP 2` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene03_p0.wav` (225 ký tự) · mood `tram_bi_an`

```text
Bây giờ tăng độ khó lên cấp độ hai với máy đo nhiệt độ hóa thạch năm hai ngàn không trăm hai mươi ba! Trước đây mọi người vẫn mặc định cá mập tiền sử là sinh vật máu lạnh hoàn toàn phụ thuộc vào nhiệt độ nước biển xung quanh.
```
**Part 1** → `audio/vs/scene03_p1.wav` (195 ký tự) · mood `nghiem_trang_gia`

```text
Nhưng khi dùng kỹ thuật đo đồng vị kết tụ trong men răng công bố trên tạp chí khoa học danh tiếng, cả phòng lab phải tròn mắt kinh ngạc! Hóa ra Bá Chủ Hóa Thạch thực chất là sinh vật MÁU ẤM vùng!
```
**Part 2** → `audio/vs/scene03_p2.wav` (253 ký tự) · mood `hao_hung`

```text
[surprise-oh] Nó duy trì thân nhiệt cơ thể luôn ấm hơn nước biển lạnh xung quanh khoảng bảy độ C! Nhờ bộ sưởi nội bộ đó mà nó có thể bơi lội săn mồi suốt ngày đêm ở vận tốc hành trình năm ki-lô-mét mỗi giờ qua khắp các vùng biển từ nhiệt đới đến ôn đới!
```
**Part 3** → `audio/vs/scene03_p3.wav` (113 ký tự) · 🎭 cameo `chu_ngo_ngac`

```text
Ủa giáo sư ơi, cơ thể ấm hơn nước biển thì càng khỏe mạnh chứ sao lại thành điểm yếu khiến nó tuyệt chủng được ạ?
```
**Part 4** → `audio/vs/scene03_p4.wav` (197 ký tự) · mood `bi_hai`

```text
[laughter] Câu trả lời nằm ngay ở hóa đơn tiền điện đấy anh bạn ngơ ngác ơi! Duy trì lò sưởi cho khối thịt nặng sáu mươi tấn nóng hơn nước biển bảy độ C đòi hỏi mức tiêu thụ calo khổng lồ mỗi ngày!
```
**Part 5** → `audio/vs/scene03_p5.wav` (235 ký tự) · mood `don_dap`

```text
Khi Trái Đất bước vào thời kỳ lạnh giá làm mực nước biển hạ thấp và nguồn mồi cá voi cổ đại di cư dạt hết về hai cực băng giá, chiếc lò sưởi siêu sang kia lập tức trở thành quả bom ngốn năng lượng khiến kẻ khổng lồ lâm vào cảnh đói lả!
```
**Part 6** → `audio/vs/scene03_p6.wav` (214 ký tự) · mood `hao_hung`

```text
Thêm vào đó, nghiên cứu mới về kích thước cá thể con non càng cho thấy áp lực sinh tồn khắc nghiệt ngay từ lúc mới chào đời! Cá mập Megalodon sơ sinh đã dài tới khoảng hai mét — to ngang một người lớn trưởng thành!
```
**Part 7** → `audio/vs/scene03_p7.wav` (320 ký tự) · mood `don_dap`

```text
Các nhà khoa học phát hiện nhiều bằng chứng cho thấy các bà mẹ sinh con ở các vùng vịnh nông ấm áp để tránh bị những kẻ săn mồi khổng lồ khác xơi tái con non! Khi mực nước biển tụt xuống làm hàng loạt vùng vịnh nông biến mất thành đất liền khô ráo, những nhà trẻ đại dương an toàn của Bá Chủ Hóa Thạch cũng bốc hơi theo!
```
**Part 8** → `audio/vs/scene03_p8.wav` (183 ký tự) · mood `tram_bi_an`

```text
Thế hệ con non mất chỗ trú ẩn, còn thế hệ cha mẹ lại mất nguồn thức ăn dồi dào gần bờ, tạo thành gọng kìm kép khóa chặt đường sống của loài quái thú vĩ đại từng ngự trị mọi đại dương!
```
**Part 9** → `audio/vs/scene03_p9.wav` (146 ký tự) · mood `tram_bi_an`

```text
Mỗi cú hạ nhiệt độ đại dương chỉ vài độ cũng đủ làm sụp đổ mạng lưới sinh sản ven bờ mà loài cá mập khổng lồ này đã phụ thuộc suốt hàng triệu năm!
```

### scene04 — ĐẤU TAY ĐÔI TỔ TIÊN CÁ MẬP TRẮNG
*Thẻ chương:* PHÁT HIỆN ĐỒNG VỊ KẼM NĂM 2022

*Badge:* `THỬ THÁCH CẤP 3` · *mood mặc định:* `don_dap`

**Part 0** → `audio/vs/scene04_p0.wav` (182 ký tự) · mood `nghiem_trang_gia`

```text
Cấp độ ba mới thực sự là cú nổ chấn động hồ sơ pháp y năm hai ngàn không trăm hai mươi hai! Trước giờ nhiều phim ảnh vẫn vẽ cảnh Megalodon bất khả chiến bại, chẳng con nào dám hó hé.
```
**Part 1** → `audio/vs/scene04_p1.wav` (161 ký tự) · mood `tram_bi_an`

```text
Nhưng khi nhóm chuyên gia phân tích tỷ lệ đồng vị KẼM bên trong men răng hóa thạch để soi xem ai ăn món gì ở thời kỳ đó, một nghi phạm cực kỳ bất ngờ đã lộ diện!
```
**Part 2** → `audio/vs/scene04_p2.wav` (163 ký tự) · mood `don_dap`

```text
[surprise-wa] Hóa ra kẻ đẩy Bá Chủ Hóa Thạch vào bước đường cùng không phải quái vật ngoài hành tinh nào, mà chính là... TỔ TIÊN CÁ MẬP TRẮNG nhỏ bé hơn nhiều lần!
```
**Part 3** → `audio/vs/scene04_p3.wav` (214 ký tự) · mood `don_dap`

```text
Dù chỉ nhỏ xíu với cân nặng khoảng hai tấn so với quái vật sáu mươi tấn, nhưng kết quả phổ đồng vị kẽm chứng minh hai loài này đã săn TRÙNG HỆT một nhóm con mồi cá voi và hải cẩu cỡ vừa trong suốt thời kỳ biển cạn!
```
**Part 4** → `audio/vs/scene04_p4.wav` (232 ký tự) · mood `hao_hung`

```text
Thử tưởng tượng trên cùng một bàn tiệc ngày càng vơi thức ăn: một gã khổng lồ chậm chạp cần nạp hàng tạ thịt mỗi ngày để nuôi cái lò sưởi sáu mươi tấn, đối đầu với bầy cá mập trắng gọn nhẹ nhanh nhẹn tốn ít cơm hơn gấp mấy chục lần!
```
**Part 5** → `audio/vs/scene04_p5.wav` (176 ký tự) · mood `bi_hai`

```text
Không cần cắn nhau tay đôi sinh tử, chỉ riêng việc nhanh chân cướp sạch mồi của đàn con mới sinh cũng đủ khiến gã trùm nặng sáu mươi tấn hết sạch thức ăn và biến mất vĩnh viễn!
```
**Part 6** → `audio/vs/scene04_p6.wav` (330 ký tự) · mood `nghiem_trang_gia`

```text
Ngoài ra, kết cấu giải phẫu cơ thể thực sự của Bá Chủ Hóa Thạch mới đây cũng khiến giới cổ sinh học tranh luận sôi nổi! Thay vì hình dáng mập tròn hệt cá mập trắng phóng đại như phim Hollywood từng vẽ, phân tích cột sống hóa thạch cho thấy thân hình thật của nó có thể thon dài hơn một chút để giảm sức cản nước khi bơi đường dài!
```
**Part 7** → `audio/vs/scene04_p7.wav` (254 ký tự) · mood `bi_hai`

```text
Thậm chí các nhà nghiên cứu còn ví von sự thất thế của Bá Chủ Hóa Thạch giống hệt một chiếc xe tăng hạng nặng tốn xăng giữa thời kỳ khan hiếm nhiên liệu: trong khi đối thủ chạy chiếc xe máy gọn nhẹ lạng lách hớt hết mọi miếng mồi béo bở quanh rạn san hô!
```
**Part 8** → `audio/vs/scene04_p8.wav` (194 ký tự) · mood `hao_hung`

```text
Lịch sử tự nhiên thật trớ trêu: những gã khổng lồ ăn tạp quá cỡ thường sụp đổ đầu tiên khi hệ sinh thái rung lắc, nhường lại sân chơi đại dương cho họ hàng cỡ trung nhanh nhẹn linh hoạt hơn hẳn!
```

### scene05 — SỰ THẬT RÃNH MARIANA & LIVYATAN
*Thẻ chương:* VÌ SAO KHÔNG THỂ TRỐN DƯỚI BIỂN SÂU

*Badge:* `THỬ THÁCH CẤP 4` · *mood mặc định:* `bi_hai`

**Part 0** → `audio/vs/scene05_p0.wav` (148 ký tự) · 🎭 cameo `ong_gia_ke`

```text
Này cháu ơi, trên mạng ông thấy đầy video bảo con cá mập khổng lồ này vẫn đang trốn dưới rãnh biển sâu nhất thế giới chưa chết đâu, thật không cháu?
```
**Part 1** → `audio/vs/scene05_p1.wav` (296 ký tự) · mood `bi_hai`

```text
[laughter] Cụ ơi, kết quả thí nghiệm cấp độ bốn xin phép bóc phốt sạch sẽ tin đồn lãng mạn đó ạ! Để con quái vật sáu mươi tấn duy trì thân nhiệt ấm hơn nước biển bảy độ C mà trốn dưới đáy vực tối đen lạnh buốt quanh năm thiếu vắng cá voi béo để ăn, nó sẽ chết đói và đóng băng chỉ trong vài tuần!
```
**Part 2** → `audio/vs/scene05_p2.wav` (304 ký tự) · mood `don_dap`

```text
Hơn nữa, nếu một đàn cá mập dài mười tám mét còn sống, hàng ngàn cái răng thay thế mỗi con dài gần một gang tay đã phải dạt lên bãi biển suốt ba triệu năm qua rồi! Thêm nữa, những loài cá biển sâu thật sự đều phải tiến hóa kích thước cực gọn và trao đổi chất siêu chậm để sống sót qua cơn đói triền miên.
```
**Part 3** → `audio/vs/scene05_p3.wav` (289 ký tự) · mood `tram_bi_an`

```text
Thực tế là từ ba triệu sáu trăm ngàn năm trở lại đây, tầng địa chất hoàn toàn vắng bóng dấu răng mới của nó! Và ngoài cá mập trắng ra, thời đại đó nó còn từng phải chia sẻ đại dương với kỳ phùng địch thủ có răng dài tới ba mươi sáu xăng-ti-mét mang tên cá nhà táng cổ đại Livyatan nữa đấy!
```
**Part 4** → `audio/vs/scene05_p4.wav` (268 ký tự) · mood `nghiem_trang_gia`

```text
Cả hai siêu quái thú đều sở hữu lực cắn hủy diệt nhưng cuối cùng đều ngã gục trước cuộc đại thay máu của đại dương thời băng hà! Riêng dấu vết răng nanh của Livyatan dài gần gấp đôi răng Megalodon nhưng cũng không cứu nổi vị vua cá nhà táng ấy trước biến động khí hậu.
```
**Part 5** → `audio/vs/scene05_p5.wav` (254 ký tự) · mood `hao_hung`

```text
Nếu đứng trên boong tàu nhìn xuống mặt nước khi Bá Chủ Hóa Thạch còn sống, riêng chiếc vây lưng hình tam giác nhô lên khỏi sóng biển của nó đã cao tới gần hai mét — cao ngang ngửa một vận động viên bóng rổ chuyên nghiệp đang đứng thẳng trên mặt biển vậy!
```
**Part 6** → `audio/vs/scene05_p6.wav` (242 ký tự) · mood `tram_bi_an`

```text
Thậm chí giới khoa học ngày nay còn tìm thấy những chiếc răng hóa thạch có dấu vết bị san hô bám đầy dưới đáy biển cổ đại, trở thành manh mối quý giá giúp lập bản đồ đường di cư xuyên lục địa của gã sát thủ khổng lồ này trước khi tuyệt chủng!
```

### scene06 — BÀI HỌC TUYỆT CHỦNG & BÓNG ĐEN TẬP 56
*Thẻ chương:* BÓNG ĐEN VẢY MÓNG TAY TẬP 56

*Badge:* `CẤP ĐỘ TỐI THƯỢNG` · *mood mặc định:* `am_ap`

**Part 0** → `audio/vs/scene06_p0.wav` (196 ký tự) · mood `am_ap`

```text
Khép lại năm cấp độ thí nghiệm pháp y hóa thạch, Bá Chủ Hóa Thạch để lại một bài học sinh tồn sâu sắc cho mọi sinh vật trên hành tinh: to lớn nhất và mạnh nhất KHÔNG bao giờ đồng nghĩa với bất tử!
```
**Part 1** → `audio/vs/scene06_p1.wav` (185 ký tự) · mood `am_ap`

```text
Khi biến đổi khí hậu ập đến làm thay đổi nhiệt độ đại dương, chính sự linh hoạt gọn nhẹ và tiết kiệm năng lượng như tổ tiên cá mập trắng mới giúp sinh vật trụ vững tới tận ngày hôm nay!
```
**Part 2** → `audio/vs/scene06_p2.wav` (129 ký tự) · mood `am_ap`

```text
Theo bạn, nếu Megalodon đối đầu với Cá Voi Sát Thủ thời hiện đại thì bên nào sẽ chiếm ưu thế? Hãy bình luận suy luận của bạn nhé!
```
**Part 3** → `audio/vs/scene06_p3.wav` (356 ký tự) · mood `tram_bi_an`

```text
Khoan đã! Chuông báo động phóng viên hiện trường vừa reo inh ỏi tại khu rừng Cúc Phương ở Việt Nam cho bản tin hai mươi bốn giờ Tập năm mươi sáu! Dưới ánh đèn pin ban đêm xuất hiện một BÓNG ĐEN kỳ dị mặc bộ giáp vảy xếp chồng lấp lánh như áo giáp rồng — thứ từng bị săn lùng làm 'thần dược' giá hàng chục triệu đồng nhưng sự thật khoa học lại cấu tạo từ...
```
**Part 4** → `audio/vs/scene06_p4.wav` (40 ký tự) · mood `tram_bi_an`

```text
chất keratin giống hệt MÓNG TAY của bạn!
```
**Part 5** → `audio/vs/scene06_p5.wav` (277 ký tự) · mood `tram_bi_an`

```text
Sinh vật nhỏ bé hiền lành này không hề có răng nhưng nuốt tới bảy mươi triệu con côn trùng mỗi năm nhờ chiếc lưỡi dài bốn mươi xăng-ti-mét có gốc cắm tận xuống... xương chậu! Bạn đoán xem bóng đen quý hiếm đang có mặt ngay tại Việt Nam tập sau là ai? Bình luận ngay đáp án nhé!
```

### Shorts → `audio/vs/shorts.wav`

```text
[surprise-oh] Sát thủ đại dương lớn nhất mọi thời đại dài mười tám mét nặng sáu mươi tấn — nhưng lại bị đánh bại và đẩy tới tuyệt chủng bởi một con cá mập... nhỏ bé hơn nhiều lần! Kẻ khổng lồ đó chính là Cá Mập Megalodon với hai trăm bảy mươi sáu chiếc răng dài tới mười tám xăng-ti-mét! Nhưng tại sao con quái vật cắn nát cá voi ấy lại biến mất khoảng ba triệu sáu trăm ngàn năm trước? [laughter] Hai phát hiện chấn động năm hai ngàn không trăm hai mươi hai và hai ngàn không trăm hai mươi ba đã tìm ra sự thật! Hóa ra Megalodon có thân nhiệt MÁU ẤM hơn nước biển bảy độ C nên mỗi ngày tốn gần một trăm ngàn calo để sưởi ấm cái thân sáu mươi tấn! Khi đại dương lạnh dần, chính tổ tiên Cá Mập Trắng nhỏ hơn nhiều lần đã cạnh tranh trực tiếp cùng nguồn mồi cá voi! Nhờ cơ thể gọn nhẹ ít tốn cơm hơn, tổ tiên Cá Mập Trắng đã thắng cuộc đua sinh tồn và tiễn gã khổng lồ vào bảo tàng hóa thạch!
```

**Whisper prompt:** `Megalodon, Otodus megalodon, Bá Chủ Hóa Thạch, PNAS, kẽm, Cá Mập Trắng, 18m, 50 tấn, 18cm, Tê Tê`

**display_fix (chữ đọc → chữ hiện trên phụ đề):**

| Lời đọc | Phụ đề |
|---|---|
| Tập năm mươi lăm | Tập 55 |
| Tập năm mươi sáu | Tập 56 |
| Tập năm mươi hai | Tập 52 |
| Tập năm mươi ba | Tập 53 |
| năm mươi sáu | 56 |
| mười tám mét | 18m |
| Mười tám mét | 18m |
| mười lăm đến mười tám mét | 15-18m |
| mười lăm đến hai mươi mét | 15-20m |
| hai mươi mét | 20m |
| sáu mét | 6m |
| bốn đến sáu mét | 4-6m |
| mười con voi | 10 con voi |
| năm mươi đến sáu mươi tấn | 50-60 tấn |
| năm mươi tấn | 50 tấn |
| sáu mươi tấn | 60 tấn |
| hai tấn | 2 tấn |
| mười tám xăng-ti-mét | 18cm |
| ba mươi sáu xăng-ti-mét | 36cm |
| bốn mươi xăng-ti-mét | 40cm |
| sáu xăng-ti-mét | 6cm |
| ba lần | 3 lần |
| năm lần | 5 lần |
| mười lần | 10 lần |
| bốn năm lần | 4-5 lần |
| hai trăm bảy mươi sáu chiếc răng | 276 chiếc răng |
| năm hàng răng | 5 hàng răng |
| bốn mươi ngàn chiếc răng | 40.000 chiếc răng |
| bảy độ C | 7°C |
| ba triệu sáu trăm ngàn năm | 3,6 triệu năm |
| hai mươi triệu năm | 20 triệu năm |
| mười triệu năm | 10 triệu năm |
| ba triệu năm | 3 triệu năm |
| năm hai ngàn không trăm hai mươi ba | năm 2023 |
| hai ngàn không trăm hai mươi ba | 2023 |
| năm hai ngàn không trăm hai mươi hai | năm 2022 |
| hai ngàn không trăm hai mươi hai | 2022 |
| năm một ngàn sáu trăm sáu mươi bảy | năm 1667 |
| một trăm ngàn | 100.000 |
| mười tám ngàn Newton | 18.000 N |
| mười sáu ngàn Newton | 16.000 N |
| bốn mươi ngàn Newton | 40.000 N |
| một trăm tám mươi ngàn Newton | 180.000 N |
| bảy mươi triệu | 70 triệu |
| hai trăm ngàn | 200.000 |
| hai mươi phần trăm | 20% |
| hai mươi bốn giờ | 24 giờ |
| bốn lăm | 45 |
| năm ki-lô-mét mỗi giờ | 5km/h |
| mười bảy cây số | 17km |
| ba mét | 3m |
| hai mét | 2m |
| hàng triệu năm | hàng triệu năm |
| triệu năm | triệu năm |
| năm mươi lăm | 55 |
| nửa tấn | 0,5 tấn |
| hai mươi ki-lô-mét mỗi giờ | 20km/h |
| mười bảy phần trăm | 17% |
| hai trăm năm mươi ngàn | 250.000 |
| bốn mươi lăm | 45 |

## 4. Phân cảnh video dài — từng beat

Cột *Lời thoại lúc hình hiện* lấy từ `audio/long_words_fixed.json` (đúng những chữ giọng đọc nói khi hình trên màn hình). Sticker: `giá trị · nhãn · bên/y · target[x,y]` (tỉ lệ 0..1 trên ảnh gốc, là điểm mũi tên chỉ vào).

### scene01 · MỞ HỒ SƠ PHÁP Y ĐẠI DƯƠNG CỔ ĐẠI · 72.4s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:08.6 (8.6s) | L01 | Chào mừng cả phòng thí nghiệm quay lại ca giải mã pháp y cổ sinh học tối mật! Hôm nay chúng ta không soi mẫu vật đang bơi ngoài biển đâu, mà sẽ đặt lên bàn kính hiển vi |  | Phòng thí nghiệm pháp y cổ sinh vật học tối tân màu tím-neon: nhà khoa học hoạt hình đặt một chiếc RĂNG HÓA THẠCH màu đen bóng khổng lồ to bằng cả bàn tay người lên kính hiển vi phát sáng. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |
| b02 | 00:08.6–00:13.5 (4.9s) | L02 | một chiếc răng hóa thạch màu đen bóng nặng trịch to bằng cả bàn tay người trưởng thành! |  | So sánh kích thước cận cảnh: chiếc răng hóa thạch màu đen bóng đặt gọn trên lòng bàn tay mở rộng phát sáng tím neon làm người xem kinh ngạc. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |
| b03 | 00:13.5–00:21.4 (7.9s) | L03 | Đây là chứng tích sót lại của gã trùm đại dương từng thống trị suốt 20 triệu năm: Cá Mập Megalodon, kẻ được chúng tôi đặt mật danh là Bá Chủ Hóa Thạch! |  | Bản đồ kỷ nguyên 20 triệu năm trải rộng ở GIỮA có chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang dài 18m bơi tuần tra đỉnh chuỗi thức ăn đại dương cổ đại. |
| b04 | 00:21.4–00:28.8 (7.4s) | L04 | Hồ sơ tái dựng ba chiều công bố gần đây khiến mọi nhà khoa học phải đứng bật dậy khỏi ghế: Bá Chủ Hóa Thạch dài từ 15-18m và |  | Màn hình tái dựng 3D phát quang trên lưới xanh tím hiển thị dáng vóc khổng lồ dài 15-18m của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang. |
| b05 | 00:28.8–00:33.4 (4.7s) | L05 | nặng từ 50-60 tấn — nặng ngang 10 con voi châu Phi gộp lại! Với | **50-60 TẤN** · bằng 10 con voi · L/320 · [0.35, 0.5] | Cân thăng bằng phòng thí nghiệm: BÊN TRÁI chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang 50-60 tấn đặt cân thăng bằng ngang ngửa với đúng 10 chú voi châu Phi đứng xếp hàng ở BÊN PHẢI. |
| b06 | 00:33.4–00:43.0 (9.6s) | L06 | 276 chiếc răng cưa khổng lồ mỗi chiếc dài tới 18cm, lực cắn tối đa của nó từng đạt 180.000 N, dư sức cắn đứt đôi một con cá voi cổ đại chỉ trong vài nhát! | **180.000 N** · cắn đứt đôi cá voi · R/340 · [0.62, 0.5] | Cận cảnh hàm răng 3D phát quang của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang: 276 chiếc răng cưa 18cm gắn máy đo lực ép bật lên con số kỷ lục 180.000 N đủ cắn đôi cá voi cổ đại. |
| b07 | 00:43.0–00:51.7 (8.7s) | L07 | Thưa giáo sư, khủng khiếp bất khả chiến bại như thế thì sao bỗng dưng khoảng 3,6 triệu năm trước nó lại biến mất sạch sẽ không còn một mống vậy ạ? | **3,6 TRIỆU** · biến mất bí ẩn · R/330 · [0.68, 0.5] | BÊN TRÁI là cô trợ lý phòng pháp y cổ sinh vật học mặc áo blouse cầm chiếc răng hóa thạch lớn giơ ống nghiệm rỗng hỏi ngơ ngác; BÊN PHẢI là khung ảnh biển cổ đại trống không sau mốc thời gian 3,6 triệu năm. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |
| b08 | 00:51.7–01:01.2 (9.5s) | L08 | Câu hỏi triệu đô đấy cô trợ lý ơi! Chúng ta sẽ bật máy phân tích đồng vị qua năm cấp độ thí nghiệm cực hạn để truy tìm xem: rốt cuộc hung thủ nào đã hạ gục gã sát thủ vĩ đại nhất từng bơi dưới đáy biển! |  | Trong phòng thí nghiệm neon tím: giáo sư bật máy phân tích đồng vị hiện 5 cấp độ thí nghiệm phát sáng để truy tìm hung thủ ẩn mặt. |
| b09 | 01:01.2–01:12.4 (11.2s) | L09 | Hơn thế nữa, dấu vết hàm răng cưa của Bá Chủ Hóa Thạch còn xuất hiện từ châu Mỹ, châu Âu sang tới tận bờ biển châu Á — chứng minh đây từng là kẻ thống trị toàn cầu đúng nghĩa suốt hàng triệu năm trước khi biến mất! |  | Bản đồ cổ sinh thế giới đánh dấu các điểm phát hiện răng chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang từ châu Mỹ sang châu Âu tới châu Á đầy rẫy ký hiệu định vị tím neon. |

### scene02 · GIẢI MÃ HÀM RĂNG 18CM · 100.1s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:08.4 (8.4s) | L10 | Ở cấp độ thí nghiệm thứ nhất, hãy đặt chiếc răng của Bá Chủ Hóa Thạch lên bàn cân so sánh ngay cạnh chiếc răng của Cá Mập Trắng hiện đại! Một chiếc răng | **DÀI 18CM** · gấp 3 cá mập trắng · R/330 · [0.65, 0.5] | Trên bàn cân so sánh cấp độ 1: TRÁI là chiếc răng cá mập trắng hiện đại 6cm đặt cạnh chiếc răng hóa thạch đen bóng 18cm khổng lồ bên PHẢI. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |
| b02 | 00:08.4–00:17.6 (9.2s) | L10 | cá mập trắng trưởng thành chỉ dài khoảng 6cm — trông khá đáng sợ cho tới khi ta đặt chiếc răng hóa thạch 18cm xuống ngay bên cạnh! |  | Trên bàn cân so sánh cấp độ 1: TRÁI là chiếc răng cá mập trắng hiện đại 6cm đặt cạnh chiếc răng hóa thạch đen bóng 18cm khổng lồ bên PHẢI. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |
| b03 | 00:17.6–00:26.2 (8.6s) | L11 | Dài gấp 3 lần và dày đặc như một chiếc rìu đá thời tiền sử! Khung hàm của nó rộng tới mức hai người đàn ông trưởng thành đứng cạnh nhau vẫn lọt thỏm vào bên trong mà chưa chạm mép răng! |  | Bộ khung hàm sụn khổng lồ dựng đứng ở GIỮA khung: hai người đàn ông hoạt hình đội mũ bảo hộ đứng thẳng cạnh nhau bên trong vòng hàm mà đầu vẫn chưa chạm răng. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |
| b04 | 00:26.2–00:38.4 (12.2s) | L12 | Nhưng tại sao bộ xương toàn thân của gã khổng lồ này lại biến mất gần hết chỉ để lại răng? Bởi vì cũng giống mọi loài cá mập khác, toàn bộ khung xương của nó làm bằng SỤN mềm dễ phân hủy, chỉ có lớp men răng siêu cứng mới hóa thạch trường tồn cùng thời gian! |  | Sơ đồ cắt lớp giải phẫu: bộ xương SỤN mềm của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang tan biến trong cát biển thời gian, chỉ còn lại những chiếc răng men cứng màu đen hóa thạch còn nguyên vẹn. |
| b05 | 00:38.4–00:50.8 (12.4s) | L13 | Thú vị hơn nữa là dây chuyền thay răng không biết mệt mỏi: miệng Bá Chủ Hóa Thạch có tới 5 hàng răng dự bị xếp lớp phía sau như băng đạn súng liên thanh tự động! Hễ chiếc nào gãy khi xé thịt cá voi là chiếc mới lập tức trượt lên thế chỗ sau vài ngày, giúp nó |  | Cơ chế dây chuyền băng đạn tự động 5 hàng răng dự bị bên trong hàm chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang: một chiếc răng gãy rơi ra thì răng mới phía sau lập tức trượt lên thế chỗ. |
| b06 | 00:50.8–00:52.9 (2.1s) | L14 | thay hơn 40.000 chiếc răng suốt cả cuộc đời! | **40K RĂNG** · thay mới suốt cuộc đời · L/330 · [0.5, 0.5] | Núi hóa thạch khổng lồ chất cao tới 40.000 chiếc răng đen bóng tượng trưng cho cả cuộc đời săn mồi không ngừng nghỉ của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang. |
| b07 | 00:52.9–01:03.8 (10.9s) | L15 | Và tốc độ chuyển hóa năng lượng mới đáng kinh ngạc: với thân hình 60 tấn đồ sộ, mỗi ngày Bá Chủ Hóa Thạch phải nạp vào người tới gần 100.000 đơn vị calo — tương đương ăn sạch hơn 0,5 tấn thịt cá voi mới đủ xăng vận hành! | **100K CALO** · nửa tấn thịt mỗi ngày · L/350 · [0.45, 0.5] | Bữa tiệc năng lượng: trước mặt chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang 60 tấn chất đống thịt cá voi nặng 0,5 tấn cùng đồng hồ calo phát sáng mức 100.000 mỗi ngày. |
| b08 | 01:03.8–01:17.5 (13.7s) | L16 | Thậm chí các hóa thạch xương cá voi cổ đại tìm thấy ở Nam Mỹ còn lưu lại vết răng cưa cực sâu cho thấy chiến thuật săn mồi tàn khốc của nó: nó thường tấn công thẳng vào vùng đuôi hoặc khung xương lồng ngực con mồi để làm mất khả năng bơi trước khi kết liễu! |  | Bản đồ cổ sinh Nam Mỹ với các mẫu xương cá voi in hằn vết răng cưa sâu hoắm của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang đánh dấu vùng đuôi và lồng ngực con mồi. |
| b09 | 01:17.5–01:28.6 (11.1s) | L17 | Chưa hết đâu nhé, khi đo độ rộng chân răng bằng công thức cổ sinh học, các nhà khoa học còn bất ngờ nhận ra chỉ cần tìm thấy một chiếc răng lẻ mọc ở vị trí cửa hàm là họ có thể suy ngược ra chiều dài cả con quái vật như đo kích cỡ |  | Nhà cổ sinh học hoạt hình cầm thước cặp đo chiều rộng chân răng cửa hàm rồi phóng chiếu thành đường nét chiều dài toàn thân chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang. |
| b10 | 01:28.6–01:40.1 (11.5s) | L17 | giày dép vậy! Tuy nhiên cũng chính thói quen chỉ tìm thấy răng rải rác suốt nhiều thế kỷ từng khiến con người nhầm lẫn tai hại: thuở xưa nhiều học giả còn tưởng răng cá mập hóa thạch là lưỡi rồng hóa đá rơi từ trên trời xuống đấy! |  | Nhà cổ sinh học hoạt hình cầm thước cặp đo chiều rộng chân răng cửa hàm rồi phóng chiếu thành đường nét chiều dài toàn thân chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang. |

### scene03 · BÍ MẬT CƠ THỂ ẤM HƠN NƯỚC BIỂN · 103.2s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:11.1 (11.1s) | L18 | Bây giờ tăng độ khó lên cấp độ hai với máy đo nhiệt độ hóa thạch năm 2023! Trước đây mọi người vẫn mặc định cá mập tiền sử là sinh vật máu lạnh hoàn toàn phụ thuộc vào nhiệt độ nước biển xung quanh. | **NĂM 2023** · đo đồng vị men răng · L/330 · [0.5, 0.5] | Máy đo nhiệt độ đồng vị năm 2023 chiếu tia laser tím vào chiếc răng hóa thạch đặt trên bệ thí nghiệm cấp độ 2, làm màn hình phổ kế sáng rực. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |
| b02 | 00:11.1–00:20.8 (9.8s) | L19 | Nhưng khi dùng kỹ thuật đo đồng vị kết tụ trong men răng công bố trên tạp chí khoa học danh tiếng, cả phòng lab phải tròn mắt kinh ngạc! Hóa ra Bá Chủ Hóa Thạch thực chất là sinh vật MÁU ẤM vùng! |  | Chia đôi so sánh: TRÁI cuốn sách cũ vẽ cá mập nước màu lạnh xanh băng; PHẢI kết quả quét tia hồng ngoại rực đỏ cam từ tạp chí khoa học. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |
| b03 | 00:20.8–00:33.4 (12.5s) | L20 | Nó duy trì thân nhiệt cơ thể luôn ấm hơn nước biển lạnh xung quanh khoảng 7°C! Nhờ bộ sưởi nội bộ đó mà nó có thể bơi lội săn mồi suốt ngày đêm ở vận tốc hành trình 5km/h qua khắp các vùng biển từ nhiệt đới đến ôn đới! | **ẤM +7°C** · sinh vật máu ấm vùng · R/330 · [0.55, 0.5] | Ảnh nhiệt hồng ngoại cực đẹp của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang: phần lõi thân thể phát sáng màu đỏ cam rực rỡ ấm hơn nước biển xung quanh tới 7°C khi bơi 5km/h. |
| b04 | 00:33.4–00:40.0 (6.6s) | L21 | Ủa giáo sư ơi, cơ thể ấm hơn nước biển thì càng khỏe mạnh chứ sao lại thành điểm yếu khiến nó tuyệt chủng được ạ? |  | BÊN TRÁI là chú nhân vật hoạt hình ngơ ngác đội nón thí nghiệm tròn mắt hỏi ngạc nhiên giơ hai tay thắc mắc trước biểu tượng ngọn lửa ấm áp bên trong hình bóng cá mập ở BÊN PHẢI. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |
| b05 | 00:40.0–00:49.4 (9.4s) | L22 | Câu trả lời nằm ngay ở hóa đơn tiền điện đấy anh bạn ngơ ngác ơi! Duy trì lò sưởi cho khối thịt nặng 60 tấn nóng hơn nước biển 7°C đòi hỏi mức tiêu thụ calo khổng lồ mỗi ngày! |  | Cảnh bi hài: chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang ngồi run rẩy nhìn hóa đơn tiền điện dài ngoằng và chiếc lò sưởi khổng lồ gắn trên lưng giữa biển lạnh. |
| b06 | 00:49.4–01:00.6 (11.2s) | L23 | Khi Trái Đất bước vào thời kỳ lạnh giá làm mực nước biển hạ thấp và nguồn mồi cá voi cổ đại di cư dạt hết về hai cực băng giá, chiếc lò sưởi siêu sang kia lập tức trở thành quả bom ngốn năng lượng khiến kẻ khổng lồ lâm vào cảnh đói lả! |  | Bản đồ Trái Đất phủ băng trắng xóa: đàn cá voi cổ đại bơi di cư tản về hai cực làm chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang ở vùng giữa đói meo nhìn đĩa trống không. |
| b07 | 01:00.6–01:12.0 (11.4s) | L24 | Thêm vào đó, nghiên cứu mới về kích thước cá thể con non càng cho thấy áp lực sinh tồn khắc nghiệt ngay từ lúc mới chào đời! Cá mập Megalodon sơ sinh đã dài tới khoảng 2m — to ngang một người lớn trưởng thành! | **CON NON 2M** · bằng cả người lớn · R/330 · [0.6, 0.5] | Chú cá mập Megalodon con mới chào đời đã dài tới 2m đứng sánh vai đo chiều cao ngang một người đàn ông trưởng thành trong phòng lab. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |
| b08 | 01:12.0–01:19.6 (7.6s) | L25 | Các nhà khoa học phát hiện nhiều bằng chứng cho thấy các bà mẹ sinh con ở các vùng vịnh nông ấm áp để tránh bị những kẻ săn mồi khổng lồ khác xơi tái con non! |  | Vịnh biển nông ấm áp hóa thành bãi cát khô ráo khi mực nước biển tụt xuống, khiến nhà trẻ đại dương của cá thể con non bốc hơi mất dấu. |
| b09 | 01:19.6–01:27.1 (7.5s) | L25 | Khi mực nước biển tụt xuống làm hàng loạt vùng vịnh nông biến mất thành đất liền khô ráo, những nhà trẻ đại dương an toàn của Bá Chủ Hóa Thạch cũng bốc hơi theo! |  | Vịnh biển nông ấm áp hóa thành bãi cát khô ráo khi mực nước biển tụt xuống, khiến nhà trẻ đại dương của cá thể con non bốc hơi mất dấu. |
| b10 | 01:27.1–01:36.0 (8.9s) | L26 | Thế hệ con non mất chỗ trú ẩn, còn thế hệ cha mẹ lại mất nguồn thức ăn dồi dào gần bờ, tạo thành gọng kìm kép khóa chặt đường sống của loài quái thú vĩ đại từng ngự trị mọi đại dương! |  | Gọng kìm kép khổng lồ màu tím-đỏ siết chặt biểu tượng chuỗi thức ăn: một bên mất nhà trẻ con non, một bên mất nguồn cá voi trưởng thành. |
| b11 | 01:36.0–01:43.2 (7.2s) | L27 | Mỗi cú hạ nhiệt độ đại dương chỉ vài độ cũng đủ làm sụp đổ mạng lưới sinh sản ven bờ mà loài cá mập khổng lồ này đã phụ thuộc suốt hàng triệu năm! |  | Nhiệt kế đại dương trượt mạnh xuống vạch xanh lạnh băng làm hệ thống sinh sản ven bờ của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang rung chuyển tắt đèn. |

### scene04 · ĐẤU TAY ĐÔI TỔ TIÊN CÁ MẬP TRẮNG · 94.2s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:08.8 (8.8s) | L28 | Cấp độ ba mới thực sự là cú nổ chấn động hồ sơ pháp y năm 2022! Trước giờ nhiều phim ảnh vẫn vẽ cảnh Megalodon bất khả chiến bại, chẳng con nào dám hó hé. | **KẼM 2022** · soi bậc dinh dưỡng · L/330 · [0.5, 0.48] | Cấp độ 3 năm 2022: trên màn hình phổ khối tím neon, chuyên gia cho chạy phân tích đồng vị KẼM bên trong men răng hóa thạch để lộ dấu vết nghi phạm mới. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |
| b02 | 00:08.8–00:17.1 (8.3s) | L29 | Nhưng khi nhóm chuyên gia phân tích tỷ lệ đồng vị KẼM bên trong men răng hóa thạch để soi xem ai ăn món gì ở thời kỳ đó, một nghi phạm cực kỳ bất ngờ đã lộ diện! |  | Biểu đồ phổ đồng vị kẽm phát sáng chớp đỏ trên kính hiển vi, nối hai đường dữ liệu trùng khớp nhau làm chuyên gia giật nảy mình. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |
| b03 | 00:17.1–00:24.5 (7.4s) | L30 | Hóa ra kẻ đẩy Bá Chủ Hóa Thạch vào bước đường cùng không phải quái vật ngoài hành tinh nào, mà chính là... TỔ TIÊN CÁ MẬP TRẮNG nhỏ bé hơn nhiều lần! |  | Ánh đèn pha sân khấu chiếu thẳng vào tổ tiên Cá Mập Trắng nhỏ gọn nở nụ cười tinh quái giữa vòng kính lúp pháp y. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |
| b04 | 00:24.5–00:34.7 (10.2s) | L31 | Dù chỉ nhỏ xíu với cân nặng khoảng 2 tấn so với quái vật 60 tấn, nhưng kết quả phổ đồng vị kẽm chứng minh hai loài này đã săn TRÙNG HỆT một nhóm con mồi cá voi và hải cẩu cỡ vừa trong suốt thời kỳ biển cạn! | **2T VS 60T** · tranh cùng nguồn mồi · R/340 · [0.68, 0.52] | Đối chiếu cân nặng: BÊN TRÁI chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang 60 tấn giật mình trố mắt nhìn BÊN PHẢI là tổ tiên Cá Mập Trắng nhỏ bé nặng 2 tấn đang giành cùng một chú hải cẩu. |
| b05 | 00:34.7–00:47.0 (12.4s) | L32 | Thử tưởng tượng trên cùng một bàn tiệc ngày càng vơi thức ăn: một gã khổng lồ chậm chạp cần nạp hàng tạ thịt mỗi ngày để nuôi cái lò sưởi 60 tấn, đối đầu với bầy cá mập trắng gọn nhẹ nhanh nhẹn tốn ít cơm hơn gấp mấy chục lần! |  | Bàn tiệc biển ngày càng cạn đĩa: đàn cá mập trắng nhỏ nhẹ nhanh nhẹn ăn sạch phần cá trên bàn trước mũi gã khổng lồ chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang chậm chạp đói bụng. |
| b06 | 00:47.0–00:55.8 (8.8s) | L33 | Không cần cắn nhau tay đôi sinh tử, chỉ riêng việc nhanh chân cướp sạch mồi của đàn con mới sinh cũng đủ khiến gã trùm nặng 60 tấn hết sạch thức ăn và biến mất vĩnh viễn! |  | Đàn cá mập trắng lanh lợi lạng lách ăn hết con mồi quanh rạn biển, bỏ lại chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang mồ hôi nhễ nhại ôm bụng đói meo. |
| b07 | 00:55.8–01:03.2 (7.4s) | L34 | Ngoài ra, kết cấu giải phẫu cơ thể thực sự của Bá Chủ Hóa Thạch mới đây cũng khiến giới cổ sinh học tranh luận sôi nổi! Thay vì hình dáng mập tròn hệt cá mập |  | So sánh giải phẫu thân hình mới: TRÁI là dáng mập tròn kiểu phim cũ, PHẢI là dáng thon dài thủy động lực học chuẩn xác theo cột sống hóa thạch của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang. |
| b08 | 01:03.2–01:11.2 (8.0s) | L34 | trắng phóng đại như phim Hollywood từng vẽ, phân tích cột sống hóa thạch cho thấy thân hình thật của nó có thể thon dài hơn một chút để giảm sức cản nước khi bơi đường dài! |  | So sánh giải phẫu thân hình mới: TRÁI là dáng mập tròn kiểu phim cũ, PHẢI là dáng thon dài thủy động lực học chuẩn xác theo cột sống hóa thạch của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang. |
| b09 | 01:11.2–01:22.4 (11.1s) | L35 | Thậm chí các nhà nghiên cứu còn ví von sự thất thế của Bá Chủ Hóa Thạch giống hệt một chiếc xe tăng hạng nặng tốn xăng giữa thời kỳ khan hiếm nhiên liệu: trong khi đối thủ chạy chiếc xe máy gọn nhẹ lạng lách hớt hết mọi miếng mồi béo |  | Ẩn dụ hài hước: chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang giống chiếc xe tăng cổ đại cồng kềnh cạn bình xăng giữa lúc bầy cá mập trắng phóng xe máy gọn nhẹ vượt mặt hớt sạch cá. |
| b10 | 01:22.4–01:34.2 (11.8s) | L35 | bở quanh rạn san hô! Lịch sử tự nhiên thật trớ trêu: những gã khổng lồ ăn tạp quá cỡ thường sụp đổ đầu tiên khi hệ sinh thái rung lắc, nhường lại sân chơi đại dương cho họ hàng cỡ trung nhanh nhẹn linh hoạt hơn hẳn! |  | Ẩn dụ hài hước: chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang giống chiếc xe tăng cổ đại cồng kềnh cạn bình xăng giữa lúc bầy cá mập trắng phóng xe máy gọn nhẹ vượt mặt hớt sạch cá. |

### scene05 · SỰ THẬT RÃNH MARIANA & LIVYATAN · 88.7s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:07.9 (7.9s) | L36 | Này cháu ơi, trên mạng ông thấy đầy video bảo con cá mập khổng lồ này vẫn đang trốn dưới rãnh biển sâu nhất thế giới chưa chết đâu, thật không cháu? |  | BÊN TRÁI là cụ già thủy thủ râu trắng đeo kính tròn cầm máy tính bảng đọc tin đồn biển sâu cầm máy tính bảng đọc tin đồn trên mạng; BÊN PHẢI là bóng đen cá mập bơi trong bức ảnh giả dưới rãnh biển sâu Mariana. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |
| b02 | 00:07.9–00:14.7 (6.8s) | L37 | Cụ ơi, kết quả thí nghiệm cấp độ bốn xin phép bóc phốt sạch sẽ tin đồn lãng mạn đó ạ! Để con quái vật 60 tấn duy trì thân nhiệt |  | Thí nghiệm cấp độ 4 bóc phốt: chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang nước màu ấm 60 tấn đặt dưới đáy vực tối đen lạnh buốt không có cá voi béo lập tức hóa khối băng lạnh run cầm cập. |
| b03 | 00:14.7–00:22.1 (7.4s) | L37 | ấm hơn nước biển 7°C mà trốn dưới đáy vực tối đen lạnh buốt quanh năm thiếu vắng cá voi béo để ăn, nó sẽ chết đói và đóng băng chỉ trong vài tuần! |  | Thí nghiệm cấp độ 4 bóc phốt: chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang nước màu ấm 60 tấn đặt dưới đáy vực tối đen lạnh buốt không có cá voi béo lập tức hóa khối băng lạnh run cầm cập. |
| b04 | 00:22.1–00:29.0 (6.9s) | L38 | Hơn nữa, nếu một đàn cá mập dài 18m còn sống, hàng ngàn cái răng thay thế mỗi con dài gần một gang tay đã phải dạt lên bãi biển suốt 3 |  | Bãi biển trống trơn suốt 3 triệu năm: hàng ngàn chiếc răng hóa thạch đen sẫm nằm trong đá cổ, hoàn toàn không có chiếc răng trắng mới nào dạt vào bờ cát. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |
| b05 | 00:29.0–00:36.4 (7.4s) | L38 | triệu năm qua rồi! Thêm nữa, những loài cá biển sâu thật sự đều phải tiến hóa kích thước cực gọn và trao đổi chất siêu chậm để sống sót qua cơn đói triền miên. |  | Bãi biển trống trơn suốt 3 triệu năm: hàng ngàn chiếc răng hóa thạch đen sẫm nằm trong đá cổ, hoàn toàn không có chiếc răng trắng mới nào dạt vào bờ cát. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |
| b06 | 00:36.4–00:50.6 (14.1s) | L39 | Thực tế là từ 3,6 triệu năm trở lại đây, tầng địa chất hoàn toàn vắng bóng dấu răng mới của nó! Và ngoài cá mập trắng ra, thời đại đó nó còn từng phải chia sẻ đại dương với kỳ phùng địch thủ có răng dài tới 36cm mang tên cá nhà táng cổ đại Livyatan nữa đấy! | **RĂNG 36CM** · địch thủ Livyatan · R/340 · [0.68, 0.5] | Màn đụng độ lịch sử thời cổ đại: TRÁI là chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang đối mặt PHẢI là kỳ phùng địch thủ cá nhà táng cổ đại Livyatan có hàm răng dài tới 36cm. |
| b07 | 00:50.6–01:03.3 (12.7s) | L40 | Cả hai siêu quái thú đều sở hữu lực cắn hủy diệt nhưng cuối cùng đều ngã gục trước cuộc đại thay máu của đại dương thời băng hà! Riêng dấu vết răng nanh của Livyatan dài gần gấp đôi răng Megalodon nhưng cũng không cứu nổi vị vua cá nhà táng ấy trước biến động khí hậu. |  | Hai biểu tượng huyền thoại Megalodon và Livyatan cùng mờ dần hóa thành tấm bảng hóa thạch trong viện bảo tàng khi kỷ băng hà kéo tới. |
| b08 | 01:03.3–01:16.9 (13.6s) | L41 | Nếu đứng trên boong tàu nhìn xuống mặt nước khi Bá Chủ Hóa Thạch còn sống, riêng chiếc vây lưng hình tam giác nhô lên khỏi sóng biển của nó đã cao tới gần 2m — cao ngang ngửa một vận động viên bóng rổ chuyên nghiệp đang đứng thẳng trên mặt biển vậy! | **VÂY ~2M** · cao ngang người lớn · L/330 · [0.45, 0.5] | Trên boong tàu biển nhìn xuống: chiếc vây lưng hình tam giác nhô lên khỏi sóng nước của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang cao tới gần 2m — cao ngang ngửa một vận động viên bóng rổ đứng bên cạnh. |
| b09 | 01:16.9–01:28.7 (11.9s) | L42 | Thậm chí giới khoa học ngày nay còn tìm thấy những chiếc răng hóa thạch có dấu vết bị san hô bám đầy dưới đáy biển cổ đại, trở thành manh mối quý giá giúp lập bản đồ đường di cư xuyên lục địa của gã sát thủ khổng lồ này trước khi tuyệt chủng! |  | Chiếc răng hóa thạch chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang nằm dưới đáy đại dương phủ đầy san hô cổ đại được đèn quét laser lập bản đồ di cư xuyên lục địa. |

### scene06 · BÀI HỌC TUYỆT CHỦNG & BÓNG ĐEN TẬP 56 · 58.7s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:09.0 (9.0s) | L43 | Khép lại năm cấp độ thí nghiệm pháp y hóa thạch, Bá Chủ Hóa Thạch để lại một bài học sinh tồn sâu sắc cho mọi sinh vật trên hành tinh: to lớn nhất và mạnh nhất KHÔNG bao giờ đồng nghĩa |  | Cấp độ tối thượng: cán cân tiến hóa đặt chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang 60 tấn bên cạnh chú Cá Mập Trắng nhỏ gọn nhanh nhẹn, chứng minh linh hoạt tiết kiệm năng lượng mới là chìa khóa sống sót. |
| b02 | 00:09.0–00:18.9 (9.9s) | L43 | với bất tử! Khi biến đổi khí hậu ập đến làm thay đổi nhiệt độ đại dương, chính sự linh hoạt gọn nhẹ và tiết kiệm năng lượng như tổ tiên cá mập trắng mới giúp sinh vật trụ vững tới tận ngày hôm nay! |  | Cấp độ tối thượng: cán cân tiến hóa đặt chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang 60 tấn bên cạnh chú Cá Mập Trắng nhỏ gọn nhanh nhẹn, chứng minh linh hoạt tiết kiệm năng lượng mới là chìa khóa sống sót. |
| b03 | 00:18.9–00:25.5 (6.5s) | L44 | Theo bạn, nếu Megalodon đối đầu với Cá Voi Sát Thủ thời hiện đại thì bên nào sẽ chiếm ưu thế? Hãy bình luận suy luận của bạn nhé! |  | Đấu trường giả tưởng đối đầu giữa Cá Voi Sát Thủ đen trắng sắc sảo và chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang giữa đại dương cùng dấu hỏi bình luận lơ lửng. |
| b04 | 00:25.5–00:35.0 (9.5s) | L45 | Khoan đã! Chuông báo động phóng viên hiện trường vừa reo inh ỏi tại khu rừng Cúc Phương ở Việt Nam cho bản tin 24 giờ Tập 56! Dưới ánh đèn pin ban đêm xuất hiện một BÓNG ĐEN kỳ dị |  | Cảnh teaser Tập 56 cực kỳ bí ẩn: giữa rừng Cúc Phương Việt Nam ban đêm dưới ánh đèn pin hiện ra BÓNG ĐEN nhỏ nhắn bọc vảy xếp lớp lấp lánh giống áo giáp rồng kèm dấu hỏi chấm vàng. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |
| b05 | 00:35.0–00:45.2 (10.2s) | L45 | mặc bộ giáp vảy xếp chồng lấp lánh như áo giáp rồng — thứ từng bị săn lùng làm 'thần dược' giá hàng chục triệu đồng nhưng sự thật khoa học lại cấu tạo từ... chất keratin giống hệt MÓNG TAY của bạn! |  | Cảnh teaser Tập 56 cực kỳ bí ẩn: giữa rừng Cúc Phương Việt Nam ban đêm dưới ánh đèn pin hiện ra BÓNG ĐEN nhỏ nhắn bọc vảy xếp lớp lấp lánh giống áo giáp rồng kèm dấu hỏi chấm vàng. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |
| b06 | 00:45.2–00:58.7 (13.5s) | L46 | Sinh vật nhỏ bé hiền lành này không hề có răng nhưng nuốt tới 70 triệu con côn trùng mỗi năm nhờ chiếc lưỡi dài 40cm có gốc cắm tận xuống... xương chậu! Bạn đoán xem bóng đen quý hiếm đang có mặt ngay tại Việt Nam tập sau là ai? Bình luận ngay đáp án nhé! |  | Cảnh teaser Tập 56: bên cạnh bộ vảy keratin giống hệt MÓNG TAY người đặt kính lúp soi, BÓNG ĐEN bí ẩn thè chiếc lưỡi siêu dài 40cm có gốc cắm xuống tận xương chậu hút 70 triệu con côn trùng kèm dấu hỏi lớn. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này. |

## 5. Phân cảnh Shorts — từng beat

Banner: **SÁT THỦ 60 TẤN / THUA CÁ MẬP NHỎ HƠN?!** · giọng 43.7s + đệm 1.5s

| Beat | Bắt đầu | Ảnh | Lời thoại | Sticker |
|---|---|---|---|---|
| s01 | 00:00.0 | S01 | Sát thủ đại dương lớn nhất mọi thời đại dài 18m nặng 60 tấn | **18M - 60T** · sát thủ đại dương · L/580 · [0.5, 0.5] |
| s02 | 00:04.0 | S02 | — nhưng lại bị đánh bại và đẩy tới tuyệt chủng bởi một con cá mập... nhỏ bé hơn nhiều lần! |  |
| s03 | 00:08.6 | S03 | Kẻ khổng lồ đó chính là Cá Mập Megalodon với 276 chiếc răng dài tới 18cm! | **276 RĂNG** · mỗi chiếc dài 18cm · R/600 · [0.5, 0.5] |
| s04 | 00:14.0 | S04 | Nhưng tại sao con |  |
| s05 | 00:15.2 | S05 | quái vật cắn nát cá voi ấy lại biến mất khoảng 3,6 triệu năm trước? |  |
| s06 | 00:19.3 | S06 | Hai phát hiện chấn động năm 2022 và 2023 đã tìm ra sự thật! |  |
| s07 | 00:24.2 | S07 | Hóa ra Megalodon có thân nhiệt MÁU ẤM hơn nước biển 7°C nên | **ẤM +7°C** · tốn 100K calo mỗi ngày · L/620 · [0.5, 0.5] |
| s08 | 00:27.9 | S07b | mỗi ngày tốn gần 100.000 calo để sưởi ấm cái thân 60 tấn! |  |
| s09 | 00:31.9 | S08 | Khi đại dương lạnh dần, chính tổ tiên Cá Mập Trắng nhỏ hơn nhiều lần đã cạnh tranh trực tiếp cùng nguồn mồi cá voi! |  |
| s10 | 00:37.3 | S09 | Nhờ cơ thể gọn nhẹ ít tốn cơm hơn, tổ tiên Cá Mập Trắng |  |
| s11 | 00:40.5 | S09b | đã thắng cuộc đua sinh tồn và tiễn gã khổng lồ vào bảo tàng hóa thạch! |  |

## 6. Prompt Gemini đầy đủ (nguyên văn đã gửi)

<details><summary>L01</summary>

```text
HÌNH L01 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chào mừng cả phòng thí nghiệm quay lại ca giải mã pháp y cổ sinh học tối mật! Hôm nay chúng ta không soi mẫu vật đang bơi ngoài biển đâu, mà sẽ đặt lên bàn kính hiển vi một". Bố cục: Phòng thí nghiệm pháp y cổ sinh vật học tối tân màu tím-neon: nhà khoa học hoạt hình đặt một chiếc RĂNG HÓA THẠCH màu đen bóng khổng lồ to bằng cả bàn tay người lên kính hiển vi phát sáng. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này.
```
</details>

<details><summary>L02</summary>

```text
HÌNH L02 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "chiếc răng hóa thạch màu đen bóng nặng trịch to bằng cả bàn tay người trưởng thành!". Bố cục: So sánh kích thước cận cảnh: chiếc răng hóa thạch màu đen bóng đặt gọn trên lòng bàn tay mở rộng phát sáng tím neon làm người xem kinh ngạc. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này.
```
</details>

<details><summary>L03</summary>

```text
HÌNH L03 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đây là chứng tích sót lại của gã trùm đại dương từng thống trị suốt 20 triệu năm: Cá Mập Megalodon, kẻ được chúng tôi đặt mật danh là Bá Chủ Hóa Thạch!". Bố cục: Bản đồ kỷ nguyên 20 triệu năm trải rộng ở GIỮA có chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang dài 18m bơi tuần tra đỉnh chuỗi thức ăn đại dương cổ đại.
```
</details>

<details><summary>L04</summary>

```text
HÌNH L04 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hồ sơ tái dựng ba chiều công bố gần đây khiến mọi nhà khoa học phải đứng bật dậy khỏi ghế: Bá Chủ Hóa Thạch dài từ 15-18m và". Bố cục: Màn hình tái dựng 3D phát quang trên lưới xanh tím hiển thị dáng vóc khổng lồ dài 15-18m của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang.
```
</details>

<details><summary>L05</summary>

```text
HÌNH L05 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "nặng từ 50-60 tấn — nặng ngang 10 con voi châu Phi gộp lại! Với". Bố cục: Cân thăng bằng phòng thí nghiệm: BÊN TRÁI chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang 50-60 tấn đặt cân thăng bằng ngang ngửa với đúng 10 chú voi châu Phi đứng xếp hàng ở BÊN PHẢI.
```
</details>

<details><summary>L06</summary>

```text
HÌNH L06 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "276 chiếc răng cưa khổng lồ mỗi chiếc dài tới 18cm, lực cắn tối đa của nó từng đạt 180.000 N, dư sức cắn đứt đôi một con cá voi cổ đại chỉ trong vài nhát!". Bố cục: Cận cảnh hàm răng 3D phát quang của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang: 276 chiếc răng cưa 18cm gắn máy đo lực ép bật lên con số kỷ lục 180.000 N đủ cắn đôi cá voi cổ đại.
```
</details>

<details><summary>L07</summary>

```text
HÌNH L07 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thưa giáo sư, khủng khiếp bất khả chiến bại như thế thì sao bỗng dưng khoảng 3,6 triệu năm trước nó lại biến mất sạch sẽ không còn một mống vậy ạ?". Bố cục: BÊN TRÁI là cô trợ lý phòng pháp y cổ sinh vật học mặc áo blouse cầm chiếc răng hóa thạch lớn giơ ống nghiệm rỗng hỏi ngơ ngác; BÊN PHẢI là khung ảnh biển cổ đại trống không sau mốc thời gian 3,6 triệu năm. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này.
```
</details>

<details><summary>L08</summary>

```text
HÌNH L08 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Câu hỏi triệu đô đấy cô trợ lý ơi! Chúng ta sẽ bật máy phân tích đồng vị qua năm cấp độ thí nghiệm cực hạn để truy tìm xem: rốt cuộc hung thủ nào đã hạ gục gã sát thủ vĩ đại nhất từng bơi dưới đáy biển!". Bố cục: Trong phòng thí nghiệm neon tím: giáo sư bật máy phân tích đồng vị hiện 5 cấp độ thí nghiệm phát sáng để truy tìm hung thủ ẩn mặt.
```
</details>

<details><summary>L09</summary>

```text
HÌNH L09 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hơn thế nữa, dấu vết hàm răng cưa của Bá Chủ Hóa Thạch còn xuất hiện từ châu Mỹ, châu Âu sang tới tận bờ biển châu Á — chứng minh đây từng là kẻ thống trị toàn cầu đúng nghĩa suốt hàng triệu năm trước khi biến mất!". Bố cục: Bản đồ cổ sinh thế giới đánh dấu các điểm phát hiện răng chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang từ châu Mỹ sang châu Âu tới châu Á đầy rẫy ký hiệu định vị tím neon.
```
</details>

<details><summary>L10</summary>

```text
HÌNH L10 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ở cấp độ thí nghiệm thứ nhất, hãy đặt chiếc răng của Bá Chủ Hóa Thạch lên bàn cân so sánh ngay cạnh chiếc răng của Cá Mập Trắng hiện đại! Một chiếc răng cá mập trắng trưởng thành chỉ dài khoảng 6cm — trông khá đáng sợ cho tới khi ta đặt chiếc răng hóa thạch 18cm xuống ngay bên cạnh!". Bố cục: Trên bàn cân so sánh cấp độ 1: TRÁI là chiếc răng cá mập trắng hiện đại 6cm đặt cạnh chiếc răng hóa thạch đen bóng 18cm khổng lồ bên PHẢI. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này.
```
</details>

<details><summary>L11</summary>

```text
HÌNH L11 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Dài gấp 3 lần và dày đặc như một chiếc rìu đá thời tiền sử! Khung hàm của nó rộng tới mức hai người đàn ông trưởng thành đứng cạnh nhau vẫn lọt thỏm vào bên trong mà chưa chạm mép răng!". Bố cục: Bộ khung hàm sụn khổng lồ dựng đứng ở GIỮA khung: hai người đàn ông hoạt hình đội mũ bảo hộ đứng thẳng cạnh nhau bên trong vòng hàm mà đầu vẫn chưa chạm răng. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này.
```
</details>

<details><summary>L12</summary>

```text
HÌNH L12 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng tại sao bộ xương toàn thân của gã khổng lồ này lại biến mất gần hết chỉ để lại răng? Bởi vì cũng giống mọi loài cá mập khác, toàn bộ khung xương của nó làm bằng SỤN mềm dễ phân hủy, chỉ có lớp men răng siêu cứng mới hóa thạch trường tồn cùng thời gian!". Bố cục: Sơ đồ cắt lớp giải phẫu: bộ xương SỤN mềm của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang tan biến trong cát biển thời gian, chỉ còn lại những chiếc răng men cứng màu đen hóa thạch còn nguyên vẹn.
```
</details>

<details><summary>L13</summary>

```text
HÌNH L13 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thú vị hơn nữa là dây chuyền thay răng không biết mệt mỏi: miệng Bá Chủ Hóa Thạch có tới 5 hàng răng dự bị xếp lớp phía sau như băng giọt nước liên thanh tự động! Hễ chiếc nào gãy khi xé thịt cá voi là chiếc mới lập tức trượt lên thế chỗ sau vài ngày, giúp nó thay hơn". Bố cục: Cơ chế dây chuyền băng đạn tự động 5 hàng răng dự bị bên trong hàm chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang: một chiếc răng gãy rơi ra thì răng mới phía sau lập tức trượt lên thế chỗ.
```
</details>

<details><summary>L14</summary>

```text
HÌNH L14 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "40.000 chiếc răng suốt cả cuộc đời!". Bố cục: Núi hóa thạch khổng lồ chất cao tới 40.000 chiếc răng đen bóng tượng trưng cho cả cuộc đời săn mồi không ngừng nghỉ của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang.
```
</details>

<details><summary>L15</summary>

```text
HÌNH L15 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và tốc độ chuyển hóa năng lượng mới đáng kinh ngạc: với thân hình 60 tấn đồ sộ, mỗi ngày Bá Chủ Hóa Thạch phải nạp vào người tới gần 100.000 đơn vị calo — tương đương ăn sạch hơn 0,5 tấn thịt cá voi mới đủ xăng vận hành!". Bố cục: Bữa tiệc năng lượng: trước mặt chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang 60 tấn chất đống thịt cá voi nặng 0,5 tấn cùng đồng hồ calo phát sáng mức 100.000 mỗi ngày.
```
</details>

<details><summary>L16</summary>

```text
HÌNH L16 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí các hóa thạch xương cá voi cổ đại tìm thấy ở Nam Mỹ còn lưu lại vết răng cưa cực sâu cho thấy chiến thuật săn mồi tàn khốc của nó: nó thường tấn công thẳng vào vùng đuôi hoặc khung xương lồng ngực con mồi để làm mất khả năng bơi trước khi kết liễu!". Bố cục: Bản đồ cổ sinh Nam Mỹ với các mẫu xương cá voi in hằn vết răng cưa sâu hoắm của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang đánh dấu vùng đuôi và lồng ngực con mồi.
```
</details>

<details><summary>L17</summary>

```text
HÌNH L17 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa hết đâu nhé, khi đo độ rộng chân răng bằng công thức cổ sinh học, các nhà khoa học còn bất ngờ nhận ra chỉ cần tìm thấy một chiếc răng lẻ mọc ở vị trí cửa hàm là họ có thể suy ngược ra chiều dài cả con quái vật như đo kích cỡ giày dép vậy! Tuy nhiên cũng chính thói quen chỉ tìm thấy răng rải rác suốt nhiều thế kỷ từng khiến con người nhầm lẫn tai hại: thuở xưa nhiều học giả còn tưởng răng cá mập hóa thạch là lưỡi rồng hóa đá rơi từ trên trời xuống đấy!". Bố cục: Nhà cổ sinh học hoạt hình cầm thước cặp đo chiều rộng chân răng cửa hàm rồi phóng chiếu thành đường nét chiều dài toàn thân chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang.
```
</details>

<details><summary>L18</summary>

```text
HÌNH L18 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bây giờ tăng độ khó lên cấp độ hai với máy đo nhiệt độ hóa thạch năm 2023! Trước đây mọi người vẫn mặc định cá mập tiền sử là sinh vật nước màu lạnh hoàn toàn phụ thuộc vào nhiệt độ nước biển xung quanh.". Bố cục: Máy đo nhiệt độ đồng vị năm 2023 chiếu tia laser tím vào chiếc răng hóa thạch đặt trên bệ thí nghiệm cấp độ 2, làm màn hình phổ kế sáng rực. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này.
```
</details>

<details><summary>L19</summary>

```text
HÌNH L19 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng khi dùng kỹ thuật đo đồng vị kết tụ trong men răng công bố trên tạp chí khoa học danh tiếng, cả phòng lab phải tròn mắt kinh ngạc! Hóa ra Bá Chủ Hóa Thạch thực chất là sinh vật nước màu ẤM vùng!". Bố cục: Chia đôi so sánh: TRÁI cuốn sách cũ vẽ cá mập nước màu lạnh xanh băng; PHẢI kết quả quét tia hồng ngoại rực đỏ cam từ tạp chí khoa học. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này.
```
</details>

<details><summary>L20</summary>

```text
HÌNH L20 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nó duy trì thân nhiệt cơ thể luôn ấm hơn nước biển lạnh xung quanh khoảng 7°C! Nhờ bộ sưởi nội bộ đó mà nó có thể bơi lội săn mồi suốt ngày đêm ở vận tốc hành trình 5km/h qua khắp các vùng biển từ nhiệt đới đến ôn đới!". Bố cục: Ảnh nhiệt hồng ngoại cực đẹp của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang: phần lõi thân thể phát sáng màu đỏ cam rực rỡ ấm hơn nước biển xung quanh tới 7°C khi bơi 5km/h.
```
</details>

<details><summary>L21</summary>

```text
HÌNH L21 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ủa giáo sư ơi, cơ thể ấm hơn nước biển thì càng khỏe mạnh chứ sao lại thành điểm yếu khiến nó tuyệt chủng được ạ?". Bố cục: BÊN TRÁI là chú nhân vật hoạt hình ngơ ngác đội nón thí nghiệm tròn mắt hỏi ngạc nhiên giơ hai tay thắc mắc trước biểu tượng ngọn lửa ấm áp bên trong hình bóng cá mập ở BÊN PHẢI. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này.
```
</details>

<details><summary>L22</summary>

```text
HÌNH L22 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Câu trả lời nằm ngay ở hóa đơn tiền điện đấy anh bạn ngơ ngác ơi! Duy trì lò sưởi cho khối thịt nặng 60 tấn nóng hơn nước biển 7°C đòi hỏi mức tiêu thụ calo khổng lồ mỗi ngày!". Bố cục: Cảnh bi hài: chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang ngồi run rẩy nhìn hóa đơn tiền điện dài ngoằng và chiếc lò sưởi khổng lồ gắn trên lưng giữa biển lạnh.
```
</details>

<details><summary>L23</summary>

```text
HÌNH L23 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi Trái Đất bước vào thời kỳ lạnh giá làm mực nước biển hạ thấp và nguồn mồi cá voi cổ đại di cư dạt hết về hai cực băng giá, chiếc lò sưởi siêu sang kia lập tức trở thành quả bom ngốn năng lượng khiến kẻ khổng lồ lâm vào cảnh đói lả!". Bố cục: Bản đồ Trái Đất phủ băng trắng xóa: đàn cá voi cổ đại bơi di cư tản về hai cực làm chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang ở vùng giữa đói meo nhìn đĩa trống không.
```
</details>

<details><summary>L24</summary>

```text
HÌNH L24 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thêm vào đó, nghiên cứu mới về kích thước cá thể con non càng cho thấy áp lực sinh tồn khắc nghiệt ngay từ lúc mới chào đời! Cá mập Megalodon sơ sinh đã dài tới khoảng 2m — to ngang một người lớn trưởng thành!". Bố cục: Chú cá mập Megalodon con mới chào đời đã dài tới 2m đứng sánh vai đo chiều cao ngang một người đàn ông trưởng thành trong phòng lab. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này.
```
</details>

<details><summary>L25</summary>

```text
HÌNH L25 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các nhà khoa học phát hiện nhiều bằng chứng cho thấy các bà mẹ sinh con ở các vùng vịnh nông ấm áp để tránh bị những kẻ săn mồi khổng lồ khác xơi tái con non! Khi mực nước biển tụt xuống làm hàng loạt vùng vịnh nông biến mất thành đất liền khô ráo, những nhà trẻ đại dương an toàn của Bá Chủ Hóa Thạch cũng bốc hơi theo!". Bố cục: Vịnh biển nông ấm áp hóa thành bãi cát khô ráo khi mực nước biển tụt xuống, khiến nhà trẻ đại dương của cá thể con non bốc hơi mất dấu.
```
</details>

<details><summary>L26</summary>

```text
HÌNH L26 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế hệ con non mất chỗ trú ẩn, còn thế hệ cha mẹ lại mất nguồn thức ăn dồi dào gần bờ, tạo thành gọng kìm kép khóa chặt đường sống của loài quái thú vĩ đại từng ngự trị mọi đại dương!". Bố cục: Gọng kìm kép khổng lồ màu tím-đỏ siết chặt biểu tượng chuỗi thức ăn: một bên mất nhà trẻ con non, một bên mất nguồn cá voi trưởng thành.
```
</details>

<details><summary>L27</summary>

```text
HÌNH L27 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mỗi cú hạ nhiệt độ đại dương chỉ vài độ cũng đủ làm sụp đổ mạng lưới sinh sản ven bờ mà loài cá mập khổng lồ này đã phụ thuộc suốt hàng triệu năm!". Bố cục: Nhiệt kế đại dương trượt mạnh xuống vạch xanh lạnh băng làm hệ thống sinh sản ven bờ của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang rung chuyển tắt đèn.
```
</details>

<details><summary>L28</summary>

```text
HÌNH L28 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cấp độ ba mới thực sự là cú nổ chấn động hồ sơ pháp y năm 2022! Trước giờ nhiều phim ảnh vẫn vẽ cảnh Megalodon bất khả chiến bại, chẳng con nào dám hó hé.". Bố cục: Cấp độ 3 năm 2022: trên màn hình phổ khối tím neon, chuyên gia cho chạy phân tích đồng vị KẼM bên trong men răng hóa thạch để lộ dấu vết nghi phạm mới. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này.
```
</details>

<details><summary>L29</summary>

```text
HÌNH L29 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng khi nhóm chuyên gia phân tích tỷ lệ đồng vị KẼM bên trong men răng hóa thạch để soi xem ai ăn món gì ở thời kỳ đó, một nghi phạm cực kỳ bất ngờ đã lộ diện!". Bố cục: Biểu đồ phổ đồng vị kẽm phát sáng chớp đỏ trên kính hiển vi, nối hai đường dữ liệu trùng khớp nhau làm chuyên gia giật nảy mình. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này.
```
</details>

<details><summary>L30</summary>

```text
HÌNH L30 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hóa ra kẻ đẩy Bá Chủ Hóa Thạch vào bước đường cùng không phải quái vật ngoài hành tinh nào, mà chính là... TỔ TIÊN CÁ MẬP TRẮNG nhỏ bé hơn nhiều lần!". Bố cục: Ánh đèn pha sân khấu chiếu thẳng vào tổ tiên Cá Mập Trắng nhỏ gọn nở nụ cười tinh quái giữa vòng kính lúp pháp y. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này.
```
</details>

<details><summary>L31</summary>

```text
HÌNH L31 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Dù chỉ nhỏ xíu với cân nặng khoảng 2 tấn so với quái vật 60 tấn, nhưng kết quả phổ đồng vị kẽm chứng minh hai loài này đã săn TRÙNG HỆT một nhóm con mồi cá voi và hải cẩu cỡ vừa trong suốt thời kỳ biển cạn!". Bố cục: Đối chiếu cân nặng: BÊN TRÁI chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang 60 tấn giật mình trố mắt nhìn BÊN PHẢI là tổ tiên Cá Mập Trắng nhỏ bé nặng 2 tấn đang giành cùng một chú hải cẩu.
```
</details>

<details><summary>L32</summary>

```text
HÌNH L32 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thử tưởng tượng trên cùng một bàn tiệc ngày càng vơi thức ăn: một gã khổng lồ chậm chạp cần nạp hàng tạ thịt mỗi ngày để nuôi cái lò sưởi 60 tấn, đối đầu với bầy cá mập trắng gọn nhẹ nhanh nhẹn tốn ít cơm hơn gấp mấy chục lần!". Bố cục: Bàn tiệc biển ngày càng cạn đĩa: đàn cá mập trắng nhỏ nhẹ nhanh nhẹn ăn sạch phần cá trên bàn trước mũi gã khổng lồ chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang chậm chạp đói bụng.
```
</details>

<details><summary>L33</summary>

```text
HÌNH L33 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không cần cắn nhau tay đôi sinh tử, chỉ riêng việc nhanh chân cướp sạch mồi của đàn con mới sinh cũng đủ khiến gã trùm nặng 60 tấn hết sạch thức ăn và biến mất vĩnh viễn!". Bố cục: Đàn cá mập trắng lanh lợi lạng lách ăn hết con mồi quanh rạn biển, bỏ lại chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang mồ hôi nhễ nhại ôm bụng đói meo.
```
</details>

<details><summary>L34</summary>

```text
HÌNH L34 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngoài ra, kết cấu giải phẫu cơ thể thực sự của Bá Chủ Hóa Thạch mới đây cũng khiến giới cổ sinh học tranh luận sôi nổi! Thay vì hình dáng mập tròn hệt cá mập trắng phóng đại như phim Hollywood từng vẽ, phân tích cột sống hóa thạch cho thấy thân hình thật của nó có thể thon dài hơn một chút để giảm sức cản nước khi bơi đường dài!". Bố cục: So sánh giải phẫu thân hình mới: TRÁI là dáng mập tròn kiểu phim cũ, PHẢI là dáng thon dài thủy động lực học chuẩn xác theo cột sống hóa thạch của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang.
```
</details>

<details><summary>L35</summary>

```text
HÌNH L35 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí các nhà nghiên cứu còn ví von sự thất thế của Bá Chủ Hóa Thạch giống hệt một chiếc xe tăng hạng nặng tốn xăng giữa thời kỳ khan hiếm nhiên liệu: trong khi đối thủ chạy chiếc xe máy gọn nhẹ lạng lách hớt hết mọi miếng mồi béo bở quanh rạn san hô! Lịch sử tự nhiên thật trớ trêu: những gã khổng lồ ăn tạp quá cỡ thường sụp đổ đầu tiên khi hệ sinh thái rung lắc, nhường lại sân chơi đại dương cho họ hàng cỡ trung nhanh nhẹn linh hoạt hơn hẳn!". Bố cục: Ẩn dụ hài hước: chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang giống chiếc xe tăng cổ đại cồng kềnh cạn bình xăng giữa lúc bầy cá mập trắng phóng xe máy gọn nhẹ vượt mặt hớt sạch cá.
```
</details>

<details><summary>L36</summary>

```text
HÌNH L36 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Này cháu ơi, trên mạng ông thấy đầy video bảo con cá mập khổng lồ này vẫn đang trốn dưới rãnh biển sâu nhất thế giới chưa chết đâu, thật không cháu?". Bố cục: BÊN TRÁI là cụ già thủy thủ râu trắng đeo kính tròn cầm máy tính bảng đọc tin đồn biển sâu cầm máy tính bảng đọc tin đồn trên mạng; BÊN PHẢI là bóng đen cá mập bơi trong bức ảnh giả dưới rãnh biển sâu Mariana. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này.
```
</details>

<details><summary>L37</summary>

```text
HÌNH L37 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cụ ơi, kết quả thí nghiệm cấp độ bốn xin phép bóc phốt sạch sẽ tin đồn lãng mạn đó ạ! Để con quái vật 60 tấn duy trì thân nhiệt ấm hơn nước biển 7°C mà trốn dưới đáy vực tối đen lạnh buốt quanh năm thiếu vắng cá voi béo để ăn, nó sẽ chết đói và đóng băng chỉ trong vài tuần!". Bố cục: Thí nghiệm cấp độ 4 bóc phốt: chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang nước màu ấm 60 tấn đặt dưới đáy vực tối đen lạnh buốt không có cá voi béo lập tức hóa khối băng lạnh run cầm cập.
```
</details>

<details><summary>L38</summary>

```text
HÌNH L38 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hơn nữa, nếu một đàn cá mập dài 18m còn sống, hàng ngàn cái răng thay thế mỗi con dài gần một gang tay đã phải dạt lên bãi biển suốt 3 triệu năm qua rồi! Thêm nữa, những loài cá biển sâu thật sự đều phải tiến hóa kích thước cực gọn và trao đổi chất siêu chậm để sống sót qua cơn đói triền miên.". Bố cục: Bãi biển trống trơn suốt 3 triệu năm: hàng ngàn chiếc răng hóa thạch đen sẫm nằm trong đá cổ, hoàn toàn không có chiếc răng trắng mới nào dạt vào bờ cát. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này.
```
</details>

<details><summary>L39</summary>

```text
HÌNH L39 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thực tế là từ 3,6 triệu năm trở lại đây, tầng địa chất hoàn toàn vắng bóng dấu răng mới của nó! Và ngoài cá mập trắng ra, thời đại đó nó còn từng phải chia sẻ đại dương với kỳ phùng địch thủ có răng dài tới 36cm mang tên cá nhà táng cổ đại Livyatan nữa đấy!". Bố cục: Màn đụng độ lịch sử thời cổ đại: TRÁI là chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang đối mặt PHẢI là kỳ phùng địch thủ cá nhà táng cổ đại Livyatan có hàm răng dài tới 36cm.
```
</details>

<details><summary>L40</summary>

```text
HÌNH L40 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cả hai siêu quái thú đều sở hữu lực cắn hủy diệt nhưng cuối cùng đều ngã gục trước cuộc đại thay nước màu của đại dương thời băng hà! Riêng dấu vết răng nanh của Livyatan dài gần gấp đôi răng Megalodon nhưng cũng không cứu nổi vị vua cá nhà táng ấy trước biến động khí hậu.". Bố cục: Hai biểu tượng huyền thoại Megalodon và Livyatan cùng mờ dần hóa thành tấm bảng hóa thạch trong viện bảo tàng khi kỷ băng hà kéo tới.
```
</details>

<details><summary>L41</summary>

```text
HÌNH L41 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu đứng trên boong tàu nhìn xuống mặt nước khi Bá Chủ Hóa Thạch còn sống, riêng chiếc vây lưng hình tam giác nhô lên khỏi sóng biển của nó đã cao tới gần 2m — cao ngang ngửa một vận động viên bóng rổ chuyên nghiệp đang đứng thẳng trên mặt biển vậy!". Bố cục: Trên boong tàu biển nhìn xuống: chiếc vây lưng hình tam giác nhô lên khỏi sóng nước của chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang cao tới gần 2m — cao ngang ngửa một vận động viên bóng rổ đứng bên cạnh.
```
</details>

<details><summary>L42</summary>

```text
HÌNH L42 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí giới khoa học ngày nay còn tìm thấy những chiếc răng hóa thạch có dấu vết bị san hô bám đầy dưới đáy biển cổ đại, trở thành manh mối quý giá giúp lập bản đồ đường di cư xuyên lục địa của gã sát thủ khổng lồ này trước khi tuyệt chủng!". Bố cục: Chiếc răng hóa thạch chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang nằm dưới đáy đại dương phủ đầy san hô cổ đại được đèn quét laser lập bản đồ di cư xuyên lục địa.
```
</details>

<details><summary>L43</summary>

```text
HÌNH L43 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khép lại năm cấp độ thí nghiệm pháp y hóa thạch, Bá Chủ Hóa Thạch để lại một bài học sinh tồn sâu sắc cho mọi sinh vật trên hành tinh: to lớn nhất và mạnh nhất KHÔNG bao giờ đồng nghĩa với bất tử! Khi biến đổi khí hậu ập đến làm thay đổi nhiệt độ đại dương, chính sự linh hoạt gọn nhẹ và tiết kiệm năng lượng như tổ tiên cá mập trắng mới giúp sinh vật trụ vững tới tận ngày hôm nay!". Bố cục: Cấp độ tối thượng: cán cân tiến hóa đặt chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang 60 tấn bên cạnh chú Cá Mập Trắng nhỏ gọn nhanh nhẹn, chứng minh linh hoạt tiết kiệm năng lượng mới là chìa khóa sống sót.
```
</details>

<details><summary>L44</summary>

```text
HÌNH L44 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Theo bạn, nếu Megalodon đối đầu với Cá Voi Sát Thủ thời hiện đại thì bên nào sẽ chiếm ưu thế? Hãy bình luận suy luận của bạn nhé!". Bố cục: Đấu trường giả tưởng đối đầu giữa Cá Voi Sát Thủ đen trắng sắc sảo và chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang giữa đại dương cùng dấu hỏi bình luận lơ lửng.
```
</details>

<details><summary>L45</summary>

```text
HÌNH L45 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã! Chuông báo động phóng viên hiện trường vừa reo inh ỏi tại khu rừng Cúc Phương ở Việt Nam cho bản tin 24 giờ Tập 56! Dưới ánh đèn pin ban đêm xuất hiện một BÓNG ĐEN kỳ dị mặc bộ giáp vảy xếp chồng lấp lánh như áo giáp rồng — thứ từng bị săn lùng làm 'thần dược' giá hàng chục triệu đồng nhưng sự thật khoa học lại cấu tạo từ... chất keratin giống hệt MÓNG TAY của bạn!". Bố cục: Cảnh teaser Tập 56 cực kỳ bí ẩn: giữa rừng Cúc Phương Việt Nam ban đêm dưới ánh đèn pin hiện ra BÓNG ĐEN nhỏ nhắn bọc vảy xếp lớp lấp lánh giống áo giáp rồng kèm dấu hỏi chấm vàng. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này.
```
</details>

<details><summary>L46</summary>

```text
HÌNH L46 (16:9 ngang, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sinh vật nhỏ bé hiền lành này không hề có răng nhưng nuốt tới 70 triệu con côn trùng mỗi năm nhờ chiếc lưỡi dài 40cm có gốc cắm tận xuống... xương chậu! Bạn đoán xem bóng đen quý hiếm đang có mặt ngay tại Việt Nam tập sau là ai? Bình luận ngay đáp án nhé!". Bố cục: Cảnh teaser Tập 56: bên cạnh bộ vảy keratin giống hệt MÓNG TAY người đặt kính lúp soi, BÓNG ĐEN bí ẩn thè chiếc lưỡi siêu dài 40cm có gốc cắm xuống tận xương chậu hút 70 triệu con côn trùng kèm dấu hỏi lớn. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này.
```
</details>

<details><summary>S01</summary>

```text
HÌNH S01 (DỌC 9:16, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Sát thủ đại dương lớn nhất mọi thời đại dài 18m nặng 60 tấn —". Bố cục: chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang dài 18m nặng 60 tấn lao giữa đại dương cổ đại đầy uy phong trên lưới xanh tím.
```
</details>

<details><summary>S02</summary>

```text
HÌNH S02 (DỌC 9:16, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "nhưng lại bị đánh bại và đẩy tới tuyệt chủng bởi một con cá mập... nhỏ bé hơn nhiều lần!". Bố cục: chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang trố mắt nhìn chú Cá Mập Trắng nhỏ gọn giơ bảng thắng cuộc trước mặt.
```
</details>

<details><summary>S03</summary>

```text
HÌNH S03 (DỌC 9:16, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Kẻ khổng lồ đó chính là Cá Mập Megalodon với 276 chiếc răng dài tới 18cm!". Bố cục: chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang há miệng khoe hàng 276 chiếc răng cưa khổng lồ dài 18cm trắng sáng sắc bén.
```
</details>

<details><summary>S04</summary>

```text
HÌNH S04 (DỌC 9:16, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Nhưng tại sao con quái vật". Bố cục: Kính lúp phòng pháp y soi mốc thời gian 3,6 triệu năm trước dưới đáy biển tối kèm dấu hỏi chấm tím neon. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này.
```
</details>

<details><summary>S05</summary>

```text
HÌNH S05 (DỌC 9:16, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "cắn nát cá voi ấy lại biến mất khoảng 3,6 triệu năm trước?". Bố cục: Bóng dáng chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang ngoạm hàm răng 18cm đầy uy lực rồi mờ dần vào dấu vết đá cổ đại màu tím neon.
```
</details>

<details><summary>S06</summary>

```text
HÌNH S06 (DỌC 9:16, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Hai phát hiện chấn động năm 2022 và 2023 đã tìm ra sự thật!". Bố cục: Máy quét phổ kế từ năm 2022 và năm 2023 chớp đèn tím xác nhận dấu vết đồng vị trong men răng hóa thạch. KHÔNG có chú cá mập Megalodon đeo kính bảo hộ trong cảnh này.
```
</details>

<details><summary>S07</summary>

```text
HÌNH S07 (DỌC 9:16, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Hóa ra Megalodon có thân nhiệt nước màu ẤM hơn nước biển 7°C nên mỗi ngày tốn gần 100.000 calo để sưởi ấm cái thân 60 tấn!". Bố cục: Máy quét hồng ngoại phủ ánh sáng đỏ rực cho thấy cơ thể chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang ấm hơn nước biển tới 7°C cần 100.000 calo mỗi ngày.
```
</details>

<details><summary>S08</summary>

```text
HÌNH S08 (DỌC 9:16, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Khi đại dương lạnh dần, chính tổ tiên Cá Mập Trắng nhỏ hơn nhiều lần đã cạnh tranh trực tiếp cùng nguồn mồi cá voi!". Bố cục: Đại dương lạnh dần đóng băng khiến cá voi di cư, đẩy chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang và tổ tiên Cá Mập Trắng tranh giành cùng nguồn mồi.
```
</details>

<details><summary>S09</summary>

```text
HÌNH S09 (DỌC 9:16, phong cách Pháp Y Hóa Thí Nghiệm Cổ Sinh Học Đen-Tím Neon (Prehistoric Fossil Forensics) và nhân vật chú cá mập Megalodon hoạt hình đeo kính bảo hộ tím neon; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Nhờ cơ thể gọn nhẹ ít tốn cơm hơn, tổ tiên Cá Mập Trắng đã thắng cuộc đua sinh tồn và tiễn gã khổng lồ vào bảo tàng hóa thạch!". Bố cục: Tổ tiên Cá Mập Trắng đeo huy chương vàng vẫy vây chiến thắng cuộc đua sinh tồn trong khi chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang hóa thạch bước vào bảo tàng, khép lại câu chuyện.
```
</details>

<details><summary>_first_long</summary>

```text
Tạo hình ảnh (cảnh 1/46 của video YouTube về Cá Mập Megalodon). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Pháp Y Hóa Thạch Cổ Sinh Học & Phòng Thí Nghiệm Đen-Tím Neon (Prehistoric Fossil Forensics & Bio-Lab Spectrometer): nét vẽ kỹ thuật sắc bén kết hợp mô hình khung xương sụn 3D phát quang, biểu đồ phổ đồng vị kẽm và nhiệt ảnh hồng ngoại đại dương cổ đại; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang. Nhân vật phụ cố định: cô trợ lý phòng pháp y cổ sinh vật học mặc áo blouse cầm chiếc răng hóa thạch lớn; chú nhân vật hoạt hình ngơ ngác đội nón thí nghiệm tròn mắt hỏi ngạc nhiên; cụ già thủy thủ râu trắng đeo kính tròn cầm máy tính bảng đọc tin đồn biển sâu. 
```
</details>

<details><summary>_first_shorts</summary>

```text
Tạo hình ảnh (cảnh 1/9 của video YouTube Shorts về Cá Mập Megalodon). QUY CHUẨN CHUNG cho mọi cảnh: tỉ lệ DỌC 9:16; phong cách Pháp Y Hóa Thạch Cổ Sinh Học & Phòng Thí Nghiệm Đen-Tím Neon (Prehistoric Fossil Forensics & Bio-Lab Spectrometer): nét vẽ kỹ thuật sắc bén kết hợp mô hình khung xương sụn 3D phát quang, biểu đồ phổ đồng vị kẽm và nhiệt ảnh hồng ngoại đại dương cổ đại; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú cá mập Megalodon cổ đại hoạt hình khổng lồ màu xám xanh sẫm, đeo kính bảo hộ phòng thí nghiệm màu tím neon trên trán và tấm thẻ mẫu vật hóa thạch mã vạch cài bên mang. Nhân vật phụ: cô trợ lý phòng pháp y cổ sinh vật học mặc áo blouse cầm chiếc răng hóa thạch lớn; chú nhân vật hoạt hình ngơ ngác đội nón thí nghiệm tròn mắt hỏi ngạc nhiên; cụ già thủy thủ râu trắng đeo kính tròn cầm máy tính bảng đọc tin đồn biển sâu. 
```
</details>

## 7. SEO

- **title:** Megalodon: Ai Đã Hạ Sát Quái Vật Biển 60 Tấn?! | Tập 55
- **hook_paragraph:** Cá Mập Megalodon dài tới 18m nặng 60 tấn với hàm răng 18cm cắn nát cá voi — nhưng hai nghiên cứu đột phá năm 2022 và 2023 vừa chứng minh thủ phạm góp phần tiễn sát thủ tiền sử này vào tuyệt chủng lại chính là tổ tiên... Cá Mập Trắng nhỏ bé hơn nhiều lần!
- **question:** Bạn nghĩ sao: nếu Megalodon đối đầu Cá Voi Sát Thủ hoặc Mosasaurus thì ai thắng? Và bạn đoán bóng đen Tập 56 có vảy làm từ chất giống móng tay sống ở Cúc Phương Việt Nam là loài nào?
- **next_teaser:** Tập 56: Phóng sự 24h về loài thú có bộ giáp vảy bị đồn là 'thần dược' giá chục triệu... nhưng sự thật chỉ là keratin như móng tay người!
- **shorts_title:** Sát thủ 60 tấn bị đánh bại bởi... một con cá mập nhỏ hơn?! 🦈🔬 #độngvật #megalodon
- **shorts_desc:** Phân tích hóa thạch 2022-2023 tiết lộ: Cá Mập Megalodon 60 tấn thân nhiệt máu ấm quá tốn năng lượng nên đã thua cuộc đua nguồn mồi trước tổ tiên Cá Mập Trắng nhỏ gọn hơn!
- **bullets:** Thông số kỷ lục: dài 15-18m, nặng 50-60 tấn, 276 chiếc răng cưa dài 18cm · Nghiên cứu PNAS (2023): Megalodon máu ấm hơn nước biển 7°C nên ngốn calo khổng lồ · Đồng vị kẽm (2022): cạnh tranh trực tiếp cùng nguồn mồi với tổ tiên Cá Mập Trắng · Giải mã khoa học vì sao Megalodon không thể trốn sống dưới đáy rãnh sâu Mariana
- **tags:** megalodon, cá mập megalodon, ca map megalodon, cá mập tiền sử, tuyệt chủng megalodon, động vật tiền sử, vẽ chuyện hoang dã, thế giới động vật, khoa học động vật, tập 55

## 8. Lệnh tái tạo tập này (theo thứ tự)

```bash
python src/episode/pipeline.py check  projects/tap-55-ca-map-megalodon
python src/episode/pipeline.py tts    projects/tap-55-ca-map-megalodon     # chạy nền; part đã có trong audio/vs/ được giữ
python src/episode/pipeline.py align  projects/tap-55-ca-map-megalodon     # match >= 0.9 mỗi chương
python src/episode/pipeline.py spec   projects/tap-55-ca-map-megalodon     # phải in 'spec OK'
python scripts/audit_beats.py projects/tap-55-ca-map-megalodon              # Image reuse: {} ; mọi hold 3-15s
python src/episode/pipeline.py render projects/tap-55-ca-map-megalodon --force
python scripts/beat_sheet.py projects/tap-55-ca-map-megalodon               # xem renders/beat_audit/sceneXX.jpg
python scripts/hum_probe.py projects/tap-55-ca-map-megalodon/audio/shorts.wav projects/tap-55-ca-map-megalodon/renders/tap-55-ca-map-megalodon_shorts.mp4
python src/episode/pipeline.py qa     projects/tap-55-ca-map-megalodon
python src/episode/pipeline.py seo    projects/tap-55-ca-map-megalodon
python src/episode/episode_doc.py     projects/tap-55-ca-map-megalodon
```
