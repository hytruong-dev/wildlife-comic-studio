# TẬP 51 — RẮN HỔ MANG CHÚA · TÀI LIỆU SẢN XUẤT ĐẦY ĐỦ (`tap-51-ran-ho-mang-chua`)

> Tài liệu sinh tự động từ dữ liệu thật của tập bằng `python src/episode/episode_doc.py projects/tap-51-ran-ho-mang-chua`.
> Dùng nó làm **khuôn mẫu đối chiếu** khi làm lại/làm tập mới: mỗi câu thoại ↔ 1 hình ↔ 1 prompt ↔ sticker chỉ đúng chi tiết.
> Quy trình chuẩn: `.agents/skills/core/episode-production/SKILL.md` · Hướng dẫn tổng: `docs/QUY_TRINH_SAN_XUAT_TAP_CHUAN.md`.

> **Format kể chuyện:** `F6` · **Persona giọng:** `ong_trum` (`docs/strategy/FORMAT_KE_CHUYEN.md`, `docs/HE_THONG_GIONG_DOC_DA_PHONG_CACH.md`).

## 1. Tổng quan & kết quả

| Mục | Giá trị |
|---|---|
| Con vật | Rắn Hổ Mang Chúa |
| Tiêu đề YouTube | Rắn Hổ Mang Chúa: Chuyên Ăn Rắn Độc & Xây Nhà Hai Tầng?! \| Tập 51 |
| Video dài | `renders/tap-51-ran-ho-mang-chua_long.mp4` — 10:09.4 (609.4s) |
| Shorts | `renders/tap-51-ran-ho-mang-chua_shorts.mp4` — 0:42.8 (42.8s) |
| Thumbnail | `renders/tap-51-ran-ho-mang-chua_thumbnail.jpg` |
| Số hình | dài 68 beat / 67 ảnh riêng; Shorts 10 beat |
| Giọng | VoiceStudio OmniVoice, clone `assets/voice_refs/adam_funny_ep1.wav`, speed 1.05, steps 32, **tempo dài 1.12**, Shorts tempo tự tính (≥ 1.1) |
| Thời lượng tối thiểu video dài | 08:30.0 (TASTE-61) |

## 2. Nhân vật & quy chuẩn hình

Prompt mở đầu chat Gemini (quy chuẩn chung + nhân vật cố định) đã dùng thật:

```text
Tạo hình ảnh (cảnh 1/67 của video YouTube về Rắn Hổ Mang Chúa). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Hồ Sơ Đế Chế Rừng Già & Tranh Khắc Mực Vàng Kim (Imperial Syndicate Ink & Gold Botanical Engraving): nét mực đen sắc nét, mảng màu đỏ nhung ruby, vàng kim vương miện, hổ phách và xanh lục bảo rừng rậm cổ điển; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng. Nhân vật phụ cố định: bé con hoạt hình ngây thơ đội mũ khám phá rừng tròn mắt ngạc nhiên chỉ tay; chú nhân vật hoạt hình ngơ ngác đội nón lá tròn gãi đầu tò mò; cô trợ lý phòng độc chất mặc áo khoác phòng thí nghiệm cầm bảng đo dữ liệu; cụ già kể chuyện hoạt hình đeo kính tròn cầm gậy tre rừng chỉ về phía lùm lá; chú lửng mật hoạt hình đeo kính râm đen ngầu lòi đội nón phớt nhỏ từ Tập 1. 
```

Prompt các hình sau theo mẫu: `HÌNH Lxx (16:9 ngang, cùng quy chuẩn comic 2D whiteboard và cùng nhân vật …; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "<câu>". Bố cục: <TRÁI/GIỮA/PHẢI, ai làm gì, biểu cảm, đạo cụ hình ảnh hóa con số>`

## 3. Lời đọc đưa vào VoiceStudio (nguyên văn, có tag cảm xúc)

Tag chỉ dành cho giọng đọc, **không bao giờ hiện trên phụ đề** (pipeline tự bỏ). Số đọc bằng chữ, phụ đề hiện số qua `display_fix`.

### scene01 — VUA CỦA CÁC LOÀI RẮN
*Thẻ chương:* DỰNG THÂN NHÌN THẲNG MẮT NGƯỜI

*Badge:* `HỒ SƠ ĐẾ CHẾ` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene01_p0.wav` (358 ký tự) · mood `tram_bi_an`

```text
Đêm nay, chúng ta không mở phòng khám bệnh án, cũng chẳng bước vào đấu trường ồn ào. Hãy kéo rèm nhung đỏ xuống, thắp ngọn đèn dầu cổ điển trên bàn gỗ gụ, và mở tập hồ sơ niêm phong bằng sáp đỏ có đóng dấu hình vương miện này ra. [surprise-oh] Bên trong là gia phả của một đế chế ngầm khét tiếng suốt hàng triệu năm giữa các khu rừng rậm Đông Nam Á và Ấn Độ!
```
**Part 1** → `audio/vs/scene01_p1.wav` (225 ký tự) · mood `tram_bi_an`

```text
Thưa các quý vị khán giả đang theo dõi kênh, nhân vật chính tối nay không phải kẻ tầm thường đi kiếm ăn bằng cách rình chuột ngoài ruộng lúa. Nó là kẻ đứng trên đỉnh tháp quyền lực của toàn bộ thế giới loài bò sát không chân!
```
**Part 2** → `audio/vs/scene01_p2.wav` (321 ký tự) · mood `hao_hung`

```text
Giới giang hồ rừng xanh gọi nó là Rắn Hổ Mang Chúa, nhưng trong mật ngữ của đế chế tự nhiên, hãy gọi đúng danh hiệu của ngài: Bố Già Rừng Rậm! Hãy nhìn vào thông số chiều dài khiến mọi đối thủ phải nín thở im bặt: một cá thể trưởng thành có thể dài tới năm phẩy năm mét, thậm chí kỷ lục ghi nhận đạt gần năm phẩy tám mét!
```
**Part 3** → `audio/vs/scene01_p3.wav` (160 ký tự) · mood `hao_hung`

```text
Tức là nó dài ngang một chiếc xe bán tải cỡ lớn đang đậu ngoài sân nhà bạn vậy! Nhưng điều làm cả thế giới phải rùng mình không chỉ nằm ở chiều dài quá khổ kia.
```
**Part 4** → `audio/vs/scene01_p4.wav` (114 ký tự) · 🎭 cameo `be_con`

```text
Chú ơi, con rắn dài năm mét chắc cũng chỉ biết trườn sát mặt đất giống mấy con rắn nước ở ao làng cháu thôi chứ ạ?
```
**Part 5** → `audio/vs/scene01_p5.wav` (299 ký tự) · mood `don_dap`

```text
[laughter] Cháu ơi, suy nghĩ đó mà gặp Bố Già Rừng Rậm ngoài rừng thật thì đúng là hết hồn luôn đấy! Khác với các họ hàng rắn thông thường chỉ ngóc đầu thấp lè tè ngang mắt cá chân, Bố Già Rừng Rậm có một tuyệt chiêu thị uy đẳng cấp đế vương: nó có thể dựng thẳng một phần ba cơ thể lên không trung!
```
**Part 6** → `audio/vs/scene01_p6.wav` (357 ký tự) · mood `don_dap`

```text
Với một cá thể dài năm phẩy năm mét, cú dựng thân đó vươn cao tới một phẩy tám mét, ngang tầm nhìn thẳng vào mắt một người đàn ông trưởng thành đứng đối diện! Hãy tưởng tượng bạn đang đi dạo trong rừng trúc mát mẻ, bỗng có một vị đại ca mặc áo bành cổ đứng sừng sững cao bằng bạn, nhìn chằm chằm vào mắt bạn rồi từ từ bành chiếc mang rộng như chiếc quạt mo!
```
**Part 7** → `audio/vs/scene01_p7.wav` (95 ký tự) · mood `don_dap`

```text
Không phải để xin tiền đâu, mà để nhắc nhẹ rằng: đây là địa bàn của tôi, mời cậu đi đường vòng!
```

### scene02 — CÁC BĂNG ĐẢNG RẮN KHÁC
*Thẻ chương:* TÊN KHOA HỌC NGHĨA LÀ KẺ ĂN RẮN

*Badge:* `THỰC ĐƠN ĐẾ CHẾ` · *mood mặc định:* `nghiem_trang_gia`

**Part 0** → `audio/vs/scene02_p0.wav` (351 ký tự) · mood `nghiem_trang_gia`

```text
Trong thế giới ngầm của rừng rậm, tại sao mọi con rắn khác từ rắn ráo, rắn hổ mang thường cho đến rắn cạp nia kịch độc đều phải tắt tiếng ngay khi nghe tiếng xào xạc của Bố Già Rừng Rậm? Hãy lật sang trang hồ sơ thứ hai để xem thực đơn bữa tối của vị quân vương này! Báo cáo điều tra chính thức ghi rõ: tên khoa học của ngài là Ô-phi-ô-pha-gút hannah.
```
**Part 1** → `audio/vs/scene02_p1.wav` (121 ký tự) · mood `nghiem_trang_gia`

```text
Dịch nguyên văn từ tiếng Hy Lạp cổ đại sang tiếng Việt bình dân, từ Ô-phi-ô-pha-gút có nghĩa là... Kẻ chuyên ăn thịt rắn!
```
**Part 2** → `audio/vs/scene02_p2.wav` (228 ký tự) · mood `hao_hung`

```text
[surprise-wa] Đúng vậy, bạn không hề nghe nhầm đâu! Rắn thông thường đi săn ếch nhái, săn chuột đồng hay chim sẻ cho nhẹ bụng. Còn Bố Già Rừng Rậm thì coi các băng đảng rắn khác chính là món mì sợi khoái khẩu hàng ngày của mình!
```
**Part 3** → `audio/vs/scene02_p3.wav` (177 ký tự) · mood `hao_hung`

```text
Từ rắn nước hiền lành, trăn nhỏ béo múp, cho tới những tay anh chị mang đầy nọc độc như rắn hổ mang thường hay rắn cạp nong, tất cả đều nằm gọn trong thực đơn điểm tâm của ngài!
```
**Part 4** → `audio/vs/scene02_p4.wav` (286 ký tự) · mood `hao_hung`

```text
Chỉ cần chạm mặt trên cùng một con đường mòn, Bố Già không cần nói nhiều, lao tới ngoạm chặt sau gáy đối thủ rồi nuốt chửng nguyên con dài cả mét như chúng ta húp một sợi phở khổng lồ vậy! [laughter] Đúng chuẩn phong cách ông trùm dọn dẹp sạch sẽ đối thủ cạnh tranh theo đúng nghĩa đen!
```
**Part 5** → `audio/vs/scene02_p5.wav` (134 ký tự) · 🎭 cameo `chu_ngo_ngac`

```text
Khoan đã, thế nếu mấy con rắn độc kia cắn trả ngược lại vào mồm ngài thì sao hả sếp? Chẳng lẽ ngài mang sẵn thuốc giải trong túi áo à?
```
**Part 6** → `audio/vs/scene02_p6.wav` (160 ký tự) · mood `tram_bi_an`

```text
Hỏi rất hay đấy anh bạn tò mò! Khi xơi một con rắn độc như rắn hổ mang thường, Bố Già Rừng Rậm đúng là có nguy cơ bị chính món ăn tối của mình phản đòn cắn lại.
```
**Part 7** → `audio/vs/scene02_p7.wav` (238 ký tự) · mood `tram_bi_an`

```text
Nhưng cơ thể của vị vua này sở hữu hệ miễn dịch tự nhiên cực kỳ lì lợm trước nọc độc của nhiều loài rắn khác, kết hợp với chiến thuật khóa gáy chuẩn xác khiến con mồi chưa kịp mở miệng đã bị tiêm nọc làm tê liệt hệ thần kinh ngay lập tức!
```
**Part 8** → `audio/vs/scene02_p8.wav` (288 ký tự) · mood `tram_bi_an`

```text
Tuy vậy, đừng tưởng ngài bất tử nhé: đối với nọc độc của một số loài rắn lục thuộc họ khác, Bố Già vẫn có thể dính đòn đau điếng nếu sơ suất! Vì thế giới đế vương luôn chọn cách ra tay chớp nhoáng từ phía sau đầu, đúng kiểu làm ăn gọn gàng không để lại dấu vết của một tay trùm lão luyện.
```

### scene03 — SỰ THẬT ĐẰNG SAU LIỀU NỌC 500MG
*Thẻ chương:* BẺ LÁI KHOA HỌC VỀ HUYỀN THOẠI HẠ VOI

*Badge:* `VŨ KHÍ NỌC ĐỘC` · *mood mặc định:* `don_dap`

**Part 0** → `audio/vs/scene03_p0.wav` (285 ký tự) · mood `don_dap`

```text
Bây giờ chúng ta bước vào kho vũ khí tối mật của đế chế này: hai chiếc răng nanh rỗng và tuyến nọc khổng lồ nằm hai bên thái dương! Có bao giờ bạn nghe lời đồn đại râm ran trên mạng rằng: chỉ một phát cắn của Rắn Hổ Mang Chúa là đủ hạ gục một con voi châu Á to lớn trong nháy mắt chưa?
```
**Part 1** → `audio/vs/scene03_p1.wav` (87 ký tự) · mood `don_dap`

```text
Hãy kiểm chứng lời đồn huyền thoại này bằng dữ liệu độc chất học thực thụ ngay lập tức!
```
**Part 2** → `audio/vs/scene03_p2.wav` (335 ký tự) · mood `hao_hung`

```text
[surprise-oh] Sự thật khoa học về sản lượng vũ khí của Bố Già Rừng Rậm là cực kỳ đáng nể: nếu xét từng giọt đơn lẻ, độ độc trên mỗi mi-li-gam của ngài thực ra KHÔNG phải mạnh nhất thế giới rắn, thua xa rắn biển hay rắn Taipan nội địa ở Úc! Nhưng thứ khiến ngài trở thành nỗi kinh hoàng thực sự chính là... DUNG TÍCH BÌNH XĂNG KHỔNG LỒ!
```
**Part 3** → `audio/vs/scene03_p3.wav` (357 ký tự) · mood `hao_hung`

```text
Trong một cú táp giữ chặt, Bố Già có thể bơm ra từ hai trăm đến năm trăm mi-li-gam nọc độc khô, thậm chí trong phòng thí nghiệm từng ghi nhận lượng nọc tối đa lên tới gần một ngàn mi-li-gam tức là trọn vẹn một gam nọc đặc sệt! Lượng nọc khổng lồ này dư sức kết liễu hai mươi người trưởng thành chỉ trong một lần cắn nếu không được tiêm huyết thanh kịp thời!
```
**Part 4** → `audio/vs/scene03_p4.wav` (105 ký tự) · 🎭 cameo `co_tro_ly`

```text
Báo cáo tổng chỉ huy, phòng độc chất đã tính toán xong: còn chuyện hạ gục con voi nặng bốn tấn thì sao ạ?
```
**Part 5** → `audio/vs/scene03_p5.wav` (345 ký tự) · mood `nghiem_trang_gia`

```text
[laughter] Cảm ơn cô trợ lý đã bóc phốt lời đồn đúng lúc! Các nhà độc chất học đã lấy máy tính ra bấm từng con số hẳn hoi rồi: xét theo tỷ lệ trọng lượng cơ thể khổng lồ của một con voi trưởng thành, một cú cắn trung bình năm trăm mi-li-gam trên lý thuyết vẫn chưa đủ đô để đánh gục ngay một chú voi to khỏe nếu chỉ cắn vào lớp da dày trên chân!
```
**Part 6** → `audio/vs/scene03_p6.wav` (349 ký tự) · mood `nghiem_trang_gia`

```text
Trừ khi con rắn táp đúng vào chóp mũi mềm mỏng đầy mạch máu ở đầu vòi voi và giữ chặt bơm liên tục nhiều lần! Một vết cắn vào chân voi giống như muỗi đốt inox, nhưng đối với con người hay chó sói thì hỗn hợp độc tố thần kinh trong nọc sẽ chặn đứng tín hiệu từ não xuống cơ hoành, khiến nạn nhân ngạt thở và tim ngừng đập chỉ trong vòng ba mươi phút!
```
**Part 7** → `audio/vs/scene03_p7.wav` (152 ký tự) · mood `nghiem_trang_gia`

```text
Ngoài ra, trong nọc của ngài còn chứa một hoạt chất đặc biệt tên là Ô-ha-nin giúp làm chậm nhịp tim và gây buồn ngủ li bì cho con mồi trước khi ngã gục.
```

### scene04 — KIẾN TRÚC SƯ TỔ LÁ 2 TẦNG GIỮ NHIỆT
*Thẻ chương:* BỎ TỔ TRƯỚC KHI NỞ ĐỂ KHỎI ĂN CON

*Badge:* `BÀ CHỦ XÂY TỔ` · *mood mặc định:* `bi_hai`

**Part 0** → `audio/vs/scene04_p0.wav` (319 ký tự) · mood `bi_hai`

```text
Đằng sau vẻ mặt lạnh lùng tàn nhẫn của một băng đảng khét tiếng rừng xanh, hồ sơ mật tiết lộ một khía cạnh gia đình cực kỳ éo le và ấm áp khiến bất kỳ ai nghe xong cũng phải ngỡ ngàng! Bạn có biết rằng trong hơn ba ngàn loài rắn đang bò trườn trên Trái Đất này, hầu hết các bà mẹ rắn đều đẻ trứng xong vào hốc đá rồi...
```
**Part 1** → `audio/vs/scene04_p1.wav` (69 ký tự) · mood `bi_hai`

```text
quay lưng bỏ đi biệt tăm không thèm ngoái lại nhìn mặt con hay không?
```
**Part 2** → `audio/vs/scene04_p2.wav` (264 ký tự) · mood `hao_hung`

```text
[surprise-ah] Riêng Hoàng hậu của Bố Già Rừng Rậm lại phá bỏ hoàn toàn quy tắc vô tâm đó! Rắn Hổ Mang Chúa là loài rắn DUY NHẤT trên toàn thế giới biết tự tay gom lá khô, cành cây mục và mùn rừng để xây dựng một ngôi nhà hai tầng thực thụ cho đàn con sắp chào đời!
```
**Part 3** → `audio/vs/scene04_p3.wav` (320 ký tự) · mood `hao_hung`

```text
Cô rắn mẹ dùng phần thân trước cuộn tròn như chiếc xe ủi đất mini, cần mẫn hốt từng đống lá khô vun thành một gò đất cao vững chãi! Tầng dưới là buồng ấp giữ từ hai mươi đến bốn mươi quả trứng trắng muốt, tận dụng hơi ấm tỏa ra tự nhiên từ quá trình phân hủy lá mục để giữ nhiệt ổn định suốt sáu mươi đến chín mươi ngày.
```
**Part 4** → `audio/vs/scene04_p4.wav` (174 ký tự) · mood `hao_hung`

```text
Còn tầng trên là một mái vòm sang trọng nơi bà mẹ cuộn mình nằm gác suốt hai đến ba tháng trời, nhịn đói hoàn toàn để bảo vệ đàn trứng khỏi lũ cầy, kỳ đà hay lợn rừng háu ăn!
```
**Part 5** → `audio/vs/scene04_p5.wav` (127 ký tự) · 🎭 cameo `ong_gia_ke`

```text
Này cháu ơi, ngày xưa ông nghe kể bà mẹ rắn nằm canh tổ kỹ thế mà sao đúng lúc trứng sắp nở lại tự dưng bỏ nhà đi mất biệt vậy?
```
**Part 6** → `audio/vs/scene04_p6.wav` (274 ký tự) · mood `bi_hai`

```text
[laughter] Ông cụ hỏi trúng ngay cú bẻ lái bi hài nhất của tự nhiên đấy ạ! Ngay trước ngày những đứa con bé bỏng khẽ nứt vỏ chui ra khỏi tổ chỉ vài hôm, người mẹ vĩ đại ấy bỗng nhiên lặng lẽ trườn đi biệt tích vào rừng sâu! Tại sao lại bỏ đi ngay giờ phút thiêng liêng nhất?
```
**Part 7** → `audio/vs/scene04_p7.wav` (317 ký tự) · mood `bi_hai`

```text
Lý do rất đơn giản nhưng nghe hơi phũ phàng: bởi vì bản năng Ô-phi-ô-pha-gút thích ăn thịt rắn khác trong người bà mẹ quá mạnh! Nếu ở lại nhìn thấy ba mươi chú rắn con ngoe nguẩy giống hệt những sợi bún tươi ngon lành bò ra trước mặt, bà mẹ có thể... lỡ miệng nuốt sạch chính đàn con mình vừa nhịn đói ba tháng để ấp!
```
**Part 8** → `audio/vs/scene04_p8.wav` (106 ký tự) · mood `bi_hai`

```text
[sigh] Đúng là tình mẫu tử đỉnh cao của thế giới ngầm: yêu con bằng cách... tự cách ly mình ra xa cái bếp!
```

### scene05 — CUỘC CHẠM TRÁN VỚI LỬNG MẬT TẬP 1
*Thẻ chương:* KHÁNG NỌC VÀ BỎ CHẠY KHI THẤY NGƯỜI

*Badge:* `KHẮC TINH BÁO ĐỜI` · *mood mặc định:* `don_dap`

**Part 0** → `audio/vs/scene05_p0.wav` (358 ký tự) · mood `don_dap`

```text
Thống trị bầu trời tán lá thấp và nắm giữ liều nọc kinh hoàng như vậy, nhưng liệu đế chế của Bố Già Rừng Rậm có đối thủ nào dám vác mặt tới đập bàn đòi nợ không? Câu trả lời là CÓ! Và không ai xa lạ, đó chính là anh bạn cũ từng mở màn Tập một của kênh chúng ta: gã Chí Phèo nặng mười hai ki-lô-gam mang tên Lửng Mật và người anh em họ hàng gần là Cầy Mangut!
```
**Part 1** → `audio/vs/scene05_p1.wav` (89 ký tự) · mood `don_dap`

```text
Hãy tưởng tượng cảnh tượng hài hước nhất rừng rậm khi hai kẻ liều mạng này giáp mặt nhau!
```
**Part 2** → `audio/vs/scene05_p2.wav` (266 ký tự) · mood `hao_hung`

```text
Bố Già Rừng Rậm dựng thân bành mang oai phong lẫm liệt tung cú mổ sấm sét! Nhưng trớ trêu thay, lớp da cao su dày sáu mi-li-mét lỏng lẻo của Lửng Mật kết hợp với các thụ thể thần kinh biến dị chống nọc giúp gã bất cần đời kia miễn nhiễm cực cao với độc tố thần kinh!
```
**Part 3** → `audio/vs/scene05_p3.wav` (356 ký tự) · mood `hao_hung`

```text
Kể cả khi bị dính một phát cắn trực diện khiến cơ thể ngấm độc, gã Chí Phèo chỉ việc lăn đùng ra... ngủ một giấc ngon lành khoảng hai tiếng đồng hồ để gan giải độc xong xuôi, rồi bật dậy ung dung tiếp tục nhai nốt bữa tiệc rắn đang dở! Gặp phải khách hàng cù nhầy kiểu đó, ngay cả vị vua rắn dài năm mét cũng chỉ biết lắc đầu ngao ngán mà rút lui cho lành!
```
**Part 4** → `audio/vs/scene05_p4.wav` (129 ký tự) · 🎭 cameo `chu_ngo_ngac`

```text
Ủa thế bình thường ông trùm này hung dữ lắm hả bác, gặp người đi rừng chắc ngài lao ra rượt đuổi chạy không kịp mất dép luôn nhỉ?
```
**Part 5** → `audio/vs/scene05_p5.wav` (361 ký tự) · mood `nghiem_trang_gia`

```text
[laughter] Thêm một hiểu lầm to đùng nữa của phim ảnh đấy bạn ơi! Dù mang danh là hung thần nhưng thực chất tính cách của Bố Già Rừng Rậm cực kỳ... hướng nội và ngại giao tiếp! Khi cảm nhận thấy bước chân người rung chuyển từ xa truyền qua xương hàm dưới siêu nhạy, chín mươi phần trăm thời gian là ngài sẽ lẳng lặng chuồn lẹ vào bụi rậm trốn cho đỡ phiền phức!
```
**Part 6** → `audio/vs/scene05_p6.wav` (285 ký tự) · mood `nghiem_trang_gia`

```text
Ngài chỉ dựng thân bành mang và gầm gừ bằng tiếng khè trầm đục như tiếng chó gầm khi bị dồn vào đường cùng không còn lối thoát mà thôi! Giống hệt một ông trùm thực thụ, ngài không bao giờ lãng phí lượng nọc quý giá để cắn bừa những sinh vật to xác không ăn được như con người chúng ta!
```

### scene06 — VÌ SAO RỪNG GIÀ CẦN ÔNG TRÙM NÀY
*Thẻ chương:* BÀI HỌC SINH THÁI & BÓNG ĐEN TẬP 52

*Badge:* `TRẬT TỰ ĐẾ CHẾ` · *mood mặc định:* `am_ap`

**Part 0** → `audio/vs/scene06_p0.wav` (146 ký tự) · mood `am_ap`

```text
Nhiều khán giả từng thắc mắc rằng một loài rắn mang nọc độc nguy hiểm như vậy sao các nhà khoa học vẫn ngày đêm cứu hộ và bảo vệ nó trong Sách Đỏ?
```
**Part 1** → `audio/vs/scene06_p1.wav` (315 ký tự) · mood `am_ap`

```text
Sự thật sinh thái học trả lời câu hỏi đó vô cùng thuyết phục: chính nhờ thực đơn chuyên ăn rắn khác, Bố Già Rừng Rậm đóng vai trò như một vị cảnh sát trưởng thầm lặng điều tiết số lượng các loài rắn độc nhỏ hơn như rắn hổ mang thường hay cạp nia vốn thường xuyên bò vào khu dân cư gây nguy hiểm cho bà con nông dân!
```
**Part 2** → `audio/vs/scene06_p2.wav` (302 ký tự) · mood `am_ap`

```text
Không có vị ông trùm này kiểm soát, đám rắn độc nhỏ sẽ bùng nổ mất kiểm soát khắp các đồng ruộng! Chưa hết, hoạt chất Ô-ha-nin quý giá chiết xuất từ nọc rắn hổ mang chúa còn đang được giới y học nghiên cứu làm thuốc giảm đau thần kinh mạnh gấp nhiều lần các loại thuốc thông thường mà không gây nghiện!
```
**Part 3** → `audio/vs/scene06_p3.wav` (237 ký tự) · mood `am_ap`

```text
Vậy là hồ sơ đế chế của Bố Già Rừng Rậm đã khép lại với một cái kết đầy bất ngờ: bên dưới chiếc áo choàng đáng sợ dài năm phẩy năm mét là một kiến trúc sư xây tổ mẫu mực và người gác đền thầm lặng cho sự cân bằng của rừng già Đông Nam Á!
```
**Part 4** → `audio/vs/scene06_p4.wav` (321 ký tự) · mood `am_ap`

```text
Nếu vô tình chạm mặt ngài ngoài thiên nhiên, đừng hoảng loạn tấn công, hãy lùi lại giữ khoảng cách an toàn để cả hai bên cùng bình an! Và bạn nghĩ sao: giữa vai trò ông trùm ăn thịt đồng loại hay người mẹ nhịn đói hai tháng xây nhà hai tầng, điều gì ở loài rắn này làm bạn kinh ngạc nhất? Hãy bình luận ngay bên dưới nhé!
```
**Part 5** → `audio/vs/scene06_p5.wav` (357 ký tự) · mood `tram_bi_an`

```text
Khoan đã, trước khi rời khỏi khu rừng già này, hãy nhìn xuống đầm lầy nước mặn tăm tối phía xa kia! Một bóng đen khổng lồ dài hơn sáu mét với bộ hàm bọc thép đang từ từ nổi lên mặt nước như chiếc tàu ngầm bọc sắt! Kẻ bí ẩn của tập năm mươi hai sở hữu cú táp mạnh nhất từng được máy đo lực ghi nhận trong thế giới động vật còn sống, mạnh gấp nhiều lần sư tử!
```
**Part 6** → `audio/vs/scene06_p6.wav` (334 ký tự) · mood `tram_bi_an`

```text
Thế nhưng điểm yếu chí mạng của gã quái vật đầm lầy ấy lại buồn cười đến mức... chỉ một cuộn băng keo bán ngoài tiệm tạp hóa cũng đủ khóa chặt bộ hàm tử thần đó lại không mở ra nổi! Bạn đoán xem bóng đen khổng lồ kỳ quặc ấy là loài sinh vật nào? Hãy viết tên dự đoán của bạn vào phần bình luận để chờ màn giải mã kỹ thuật tập sau nhé!
```

### Shorts → `audio/vs/shorts.wav`

```text
[surprise-oh] Trong thế giới ngầm rừng xanh, Rắn Hổ Mang Chúa chính là Bố Già Rừng Rậm chuyên ăn thịt các băng đảng rắn khác, kể cả rắn độc! Là loài rắn độc dài nhất hành tinh lên tới năm phẩy năm mét, ngài còn có tuyệt chiêu dựng đứng một phần ba thân người lên cao tới một phẩy tám mét để nhìn thẳng vào mắt đối thủ! Tên khoa học của ngài có nghĩa đen là Kẻ Ăn Thịt Rắn: chạm mặt hổ mang thường hay cạp nia là ngài ngoạm gáy nuốt chửng gọn gàng như húp mì sợi! Chỉ một cú cắn, ngài bơm tới năm trăm mi-li-gam nọc độc đủ sức hạ gục hai mươi người trưởng thành! [laughter] Ấy vậy mà bà mẹ của đế chế này lại là loài rắn duy nhất trên thế giới biết tự vun lá khô xây tổ hai tầng ấm áp để ấp bốn mươi quả trứng suốt hai tháng! Và đúng lúc trứng sắp nở, bà mẹ âm thầm bỏ đi vào rừng sâu... chỉ để tránh lỡ miệng ăn nhầm chính đàn con mới nở của mình!
```

**Whisper prompt:** `Rắn Hổ Mang Chúa, Ophiophagus hannah, Bố Già Rừng Rậm, Lửng Mật, Ohannin, năm phẩy năm mét, năm trăm mi-li-gam, một phần ba, hai mươi tới bốn mươi quả trứng`

**display_fix (chữ đọc → chữ hiện trên phụ đề):**

| Lời đọc | Phụ đề |
|---|---|
| Tập năm mươi mốt | Tập 51 |
| hàng triệu năm | hàng triệu năm |
| triệu năm | triệu năm |
| năm mươi hai | 52 |
| năm phẩy năm mét | 5,5m |
| Năm phẩy năm mét | 5,5m |
| năm phẩy tám mét | 5,8m |
| một phẩy tám mét | 1,8m |
| một phần ba | 1/3 |
| Một phần ba | 1/3 |
| hai phần ba | 2/3 |
| hai trăm đến năm trăm mi-li-gam | 200-500mg |
| năm trăm mi-li-gam | 500mg |
| Năm trăm mi-li-gam | 500mg |
| một ngàn mi-li-gam | 1.000mg |
| hai mươi người | 20 người |
| ba mươi phút | 30 phút |
| ba mươi chú | 30 chú |
| hai mươi đến bốn mươi quả | 20-40 quả |
| bốn mươi quả | 40 quả |
| sáu mươi đến chín mươi ngày | 60-90 ngày |
| hai đến ba tháng | 2-3 tháng |
| hai tháng | 2 tháng |
| ba tháng | 3 tháng |
| bốn tấn | 4 tấn |
| mười hai ki-lô-gam | 12kg |
| mười hai cân | 12kg |
| sáu mi-li-mét | 6mm |
| hai tiếng | 2 tiếng |
| chín mươi phần trăm | 90% |
| Chín mươi phần trăm | 90% |
| một trăm phần trăm | 100% |
| ba ngàn | 3.000 |
| năm mét | 5m |
| sáu mét | 6m |
| Tập một | Tập 1 |
| Ô-phi-ô-pha-gút | Ophiophagus |
| Ô-ha-nin | Ohannin |

## 4. Phân cảnh video dài — từng beat

Cột *Lời thoại lúc hình hiện* lấy từ `audio/long_words_fixed.json` (đúng những chữ giọng đọc nói khi hình trên màn hình). Sticker: `giá trị · nhãn · bên/y · target[x,y]` (tỉ lệ 0..1 trên ảnh gốc, là điểm mũi tên chỉ vào).

### scene01 · VUA CỦA CÁC LOÀI RẮN · 95.2s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:04.5 (4.5s) | L01 | Đêm nay, chúng ta không mở phòng khám bệnh án, cũng chẳng bước vào đấu trường ồn ào. |  | Bàn gỗ gụ cổ điển kiểu bàn làm việc đế chế ở GIỮA khung hình: tấm rèm nhung đỏ hé mở hai bên, chiếc đèn dầu đồng thau tỏa ánh sáng vàng ấm soi vào tập hồ sơ da cổ buộc nơ có dấu sáp đỏ hình vương miện. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b02 | 00:04.5–00:12.1 (7.7s) | L02 | Hãy kéo rèm nhung đỏ xuống, thắp ngọn đèn dầu cổ điển trên bàn gỗ gụ, và mở tập hồ sơ niêm phong bằng sáp đỏ có đóng dấu hình vương miện này ra. |  | Cận cảnh bàn gỗ cổ: bàn tay họa sĩ hoạt hình mở phong bì sáp đỏ hình vương miện vàng lấp lánh, hé lộ bức ảnh phác họa rừng rậm nhiệt đới Đông Nam Á và Ấn Độ. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b03 | 00:12.1–00:17.6 (5.4s) | L03 | Bên trong là gia phả của một đế chế ngầm khét tiếng suốt hàng triệu năm giữa các khu rừng rậm Đông Nam Á và Ấn Độ! |  | Bản đồ gia phả cổ điển trải rộng ở GIỮA có hình vương miện vàng phát sáng trên đỉnh kim tự tháp rừng rậm, bóng dáng rắn hổ mang chúa oai phong ở đỉnh tháp trong khi ếch và chuột đồng đứng dưới đáy. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b04 | 00:17.6–00:28.5 (10.9s) | L04 | Thưa các quý vị khán giả đang theo dõi kênh, nhân vật chính tối nay không phải kẻ tầm thường đi kiếm ăn bằng cách rình chuột ngoài ruộng lúa. Nó là kẻ đứng trên đỉnh tháp quyền lực của toàn bộ thế giới loài bò sát không chân! |  | BÊN TRÁI chú rắn đồng cỏ nhỏ bé rình một chú chuột nhắt bên ruộng lúa; BÊN PHẢI là ngai vàng khắc họa tiết rắn hổ mang uy nghi tỏa hào quang vàng kim. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b05 | 00:28.5–00:41.3 (12.8s) | L05 | Giới giang hồ rừng xanh gọi nó là Rắn Hổ Mang Chúa, nhưng trong mật ngữ của đế chế tự nhiên, hãy gọi đúng danh hiệu của ngài: Bố Già Rừng Rậm! Hãy nhìn vào thông số chiều dài khiến mọi đối thủ phải nín thở im bặt: một cá thể trưởng thành có thể dài |  | Chân dung cận cảnh quyền uy ở GIỮA: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng bành mang rộng lấp lánh họa tiết vàng kim, khoanh tròn đuôi trên chiếc ghế bành gỗ nhung đỏ như một vị vua thực thụ. |
| b06 | 00:41.3–00:45.2 (3.9s) | L06 | tới 5,5m, thậm chí kỷ lục ghi nhận đạt gần 5,8m! | **5,5 - 5,8M** · rắn độc dài nhất · L/320 · [0.35, 0.52] | Chia khung so sánh tỷ lệ cực đại: TRÁI là chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng trải dài toàn bộ chiều ngang cùng thước dây màu vàng kim 5,5m-5,8m; PHẢI đặt chiếc xe bán tải đồ chơi hoạt hình dài bằng đúng thân rắn. |
| b07 | 00:45.2–00:53.9 (8.6s) | L07 | Tức là nó dài ngang một chiếc xe bán tải cỡ lớn đang đậu ngoài sân nhà bạn vậy! Nhưng điều làm cả thế giới phải rùng mình không chỉ nằm ở chiều dài quá khổ kia. |  | Đặt ở GIỮA khung: một chiếc xe bán tải hoạt hình màu xanh lá đậu trước sân nhà, bên cạnh là chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng trườn song song dài ngang bằng từ đầu xe tới đuôi xe. |
| b08 | 00:53.9–01:00.4 (6.5s) | L08 | Chú ơi, con rắn dài 5m chắc cũng chỉ biết trườn sát mặt đất giống mấy con rắn nước ở ao làng cháu thôi chứ ạ? |  | BÊN TRÁI là bé con hoạt hình ngây thơ đội mũ khám phá rừng tròn mắt ngạc nhiên chỉ tay cầm chiếc vợt bắt bướm chỉ tay xuống ao sen; BÊN PHẢI là chú rắn nước bé tí xanh rêu trườn sát lùm cỏ thấp ngang mắt cá chân. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b09 | 01:00.4–01:11.9 (11.5s) | L09 | Cháu ơi, suy nghĩ đó mà gặp Bố Già Rừng Rậm ngoài rừng thật thì đúng là hết hồn luôn đấy! Khác với các họ hàng rắn thông thường chỉ ngóc đầu thấp lè tè ngang mắt cá chân, Bố Già Rừng Rậm có một tuyệt chiêu thị uy đẳng cấp đế vương: nó có thể dựng |  | BÊN PHẢI là chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đột ngột dựng thẳng thân cao vút vượt khỏi lùm tre xanh rì; BÊN TRÁI là một chú khỉ hoạt hình đeo ba lô giật mình ngã ngửa mũ bay lên trời. |
| b10 | 01:11.9–01:17.0 (5.1s) | L10 | thẳng 1/3 cơ thể lên không trung! Với một cá thể dài 5,5m, cú dựng thân đó vươn cao | **1/3 THÂN** · dựng thẳng đứng · R/360 · [0.5, 0.42] | Ở GIỮA là sơ đồ minh họa giải phẫu: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng dựng thẳng đúng 1/3 thân phía trên lên thẳng đứng như chiếc cột đèn, dùng phần thân dưới cuộn làm bệ đỡ vững chắc có mũi tên chỉ tỉ lệ 1/3. |
| b11 | 01:17.0–01:21.1 (4.1s) | L11 | tới 1,8m, ngang tầm nhìn thẳng vào mắt một người đàn ông trưởng thành đứng đối diện! | **CAO 1,8M** · ngang tầm mắt người · L/320 · [0.52, 0.48] | Cảnh đối diện trực diện căng thẳng: BÊN TRÁI là chú thám hiểm hoạt hình đội mũ rộng vành đứng thẳng lưng, BÊN PHẢI là chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng dựng cổ cao ngang tầm mắt nhìn thẳng mặt chú thám hiểm với thước đo 1,8m ở giữa. |
| b12 | 01:21.1–01:30.5 (9.4s) | L12 | Hãy tưởng tượng bạn đang đi dạo trong rừng trúc mát mẻ, bỗng có một vị đại ca mặc áo bành cổ đứng sừng sững cao bằng bạn, nhìn chằm chằm vào mắt bạn rồi từ từ bành chiếc mang rộng như chiếc quạt mo! |  | Con đường mòn xuyên rừng trúc mát mẻ ở GIỮA: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng mặc áo bành cổ đỏ đứng sừng sững ngay giữa đường, bành mang rộng như chiếc quạt mo vàng rực trước mặt một chú thám hiểm ngỡ ngàng. |
| b13 | 01:30.5–01:35.2 (4.7s) | L13 | Không phải để xin tiền đâu, mà để nhắc nhẹ rằng: đây là địa bàn của tôi, mời cậu đi đường vòng! |  | Ở GIỮA chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng giơ chiếc gậy chỉ huy đế chế mạ vàng ra hiệu lịch sự chỉ hướng đi đường vòng vào lối rừng bên cạnh. |

### scene02 · CÁC BĂNG ĐẢNG RẮN KHÁC · 105.5s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:08.2 (8.2s) | L14 | Trong thế giới ngầm của rừng rậm, tại sao mọi con rắn khác từ rắn ráo, rắn hổ mang thường cho đến rắn cạp nia kịch độc đều phải tắt tiếng ngay khi nghe tiếng xào xạc của Bố Già Rừng Rậm? |  | Bầu không khí tĩnh lặng trong rừng: BÊN PHẢI đám rắn nhỏ (rắn ráo xanh, rắn cạp nia sọc vàng đen) run rẩy bịt miệng núp sau gốc cây, BÊN TRÁI chỉ thấy chiếc bóng đen khổng lồ có vương miện hắt trên mặt đất. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b02 | 00:08.2–00:18.6 (10.4s) | L15 | Hãy lật sang trang hồ sơ thứ hai để xem thực đơn bữa tối của vị quân vương này! Báo cáo điều tra chính thức ghi rõ: tên khoa học của ngài là Ophiophagus hannah. Dịch nguyên văn từ tiếng Hy Lạp cổ đại sang tiếng Việt bình |  | Một cuộn giấy da cổ màu vàng nhạt đặt ở GIỮA khung vẽ sơ đồ danh bạ thực đơn đế chế, có biểu tượng con dấu sáp đỏ và kính lúp soi dòng chữ Hy Lạp cổ. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b03 | 00:18.6–00:30.5 (11.9s) | L16 | dân, từ Ophiophagus có nghĩa là... Kẻ chuyên ăn thịt rắn! Đúng vậy, bạn không hề nghe nhầm đâu! |  | Đặt ở GIỮA khung: chiếc đĩa ăn sứ trắng vẽ hai cái nĩa và đũa vàng, bên trên đĩa vẽ hình rắn cuộn tròn minh họa nghĩa đen Kẻ ăn thịt rắn. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b04 | 00:30.5–00:34.0 (3.5s) | L17 | Rắn thông thường đi săn ếch nhái, săn chuột đồng hay chim sẻ cho nhẹ |  | Chia đôi so sánh thực đơn: BÊN TRÁI các chú rắn nhỏ ngồi bàn ăn có đĩa ếch xanh và chuột đồng xám ngộ nghĩnh; BÊN PHẢI là khung thực đơn bí mật màu đỏ nhung có dấu hỏi vàng. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b05 | 00:34.0–00:39.7 (5.7s) | L18 | bụng. Còn Bố Già Rừng Rậm thì coi các băng đảng rắn khác chính là món mì sợi khoái khẩu hàng ngày của mình! |  | Ở GIỮA chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng ngồi ghế bành sang trọng quấn khăn ăn đỏ chấm bi vàng, mở thực đơn vàng vẽ hình nhiều loài rắn màu xanh, vàng sọc đen đang hoảng hốt bỏ chạy. |
| b06 | 00:39.7–00:49.1 (9.5s) | L19 | Từ rắn nước hiền lành, trăn nhỏ béo múp, cho tới những tay anh chị mang đầy nọc độc như rắn hổ mang thường hay rắn cạp nong, tất cả đều nằm gọn trong thực đơn điểm tâm của ngài! |  | BÊN TRÁI đến BÊN PHẢI xếp hàng các nhân vật rắn hoạt hình sợ hãi: rắn nước xanh, trăn nhỏ mũm mĩm, rắn hổ mang thường đeo kính và rắn cạp nong sọc vàng đen vác hành lý chạy trốn. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b07 | 00:49.1–00:59.8 (10.7s) | L20 | Chỉ cần chạm mặt trên cùng một con đường mòn, Bố Già không cần nói nhiều, lao tới ngoạm chặt sau gáy đối thủ rồi nuốt chửng nguyên con dài cả mét như chúng ta húp một sợi phở khổng lồ vậy! |  | Cảnh hài hước ở GIỮA: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng cầm đôi đũa vàng khổng lồ gắp một sợi mì khổng lồ hóa trang hình chú rắn xanh mắt tròn ngơ ngác như chuẩn bị húp một tô phở, phong cách hoạt hình thiếu nhi vui nhộn, tuyệt đối không bạo lực. |
| b08 | 00:59.8–01:04.5 (4.6s) | L21 | Đúng chuẩn phong cách ông trùm dọn dẹp sạch sẽ đối thủ cạnh tranh theo đúng nghĩa đen! |  | Ở GIỮA chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đội vương miện vàng bình tĩnh lau miệng bằng khăn ăn nhung đỏ, tay cầm chổi vàng quét sạch tấm thảm rừng xanh. |
| b09 | 01:04.5–01:12.2 (7.8s) | L22 | Khoan đã, thế nếu mấy con rắn độc kia cắn trả ngược lại vào mồm ngài thì sao hả sếp? Chẳng lẽ ngài mang sẵn thuốc giải trong túi áo à? |  | BÊN TRÁI là chú nhân vật hoạt hình ngơ ngác đội nón lá tròn gãi đầu tò mò gãi đầu tròn mắt thắc mắc chỉ sang một cái túi áo vẽ dấu thập đỏ đựng chai thuốc giải nhỏ màu xanh ngọc ở BÊN PHẢI. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b10 | 01:12.2–01:20.4 (8.2s) | L23 | Hỏi rất hay đấy anh bạn tò mò! Khi xơi một con rắn độc như rắn hổ mang thường, Bố Già Rừng Rậm đúng là có nguy cơ bị chính món ăn tối của mình phản đòn cắn lại. |  | Trong không gian bếp hài hước: BÊN TRÁI một chú rắn hổ mang thường lém lỉnh quay đầu định phản đòn; BÊN PHẢI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đeo găng tay nấu bếp bọc thép bình thản đỡ gạt nhẹ. |
| b11 | 01:20.4–01:31.7 (11.3s) | L24 | Nhưng cơ thể của vị vua này sở hữu hệ miễn dịch tự nhiên cực kỳ lì lợm trước nọc độc của nhiều loài rắn khác, kết hợp với chiến thuật khóa gáy chuẩn xác khiến con mồi chưa kịp mở miệng đã bị tiêm nọc làm tê liệt hệ thần kinh ngay lập tức! |  | Ở GIỮA là mô phỏng vui nhộn cơ chế miễn dịch: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đeo khiên chắn vàng kim lấp lánh bật nảy những giọt nọc màu xanh lá cây văng tung tóe ra ngoài như hạt mưa rơi trên áo mưa. |
| b12 | 01:31.7–01:45.5 (13.8s) | L25 | Tuy vậy, đừng tưởng ngài bất tử nhé: đối với nọc độc của một số loài rắn lục thuộc họ khác, Bố Già vẫn có thể dính đòn đau điếng nếu sơ suất! Vì thế giới đế vương luôn chọn cách ra tay chớp nhoáng từ phía sau đầu, đúng kiểu làm ăn gọn gàng không để lại dấu vết của một tay trùm lão luyện. |  | BÊN TRÁI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng giơ tay né một chú rắn lục nhỏ màu xanh lá có hai răng nanh nhấp nháy dấu chấm than vàng ở BÊN PHẢI, nhấn mạnh sự cảnh giác khôn ngoan. |

### scene03 · SỰ THẬT ĐẰNG SAU LIỀU NỌC 500MG · 99.2s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:06.3 (6.3s) | L26 | Bây giờ chúng ta bước vào kho vũ khí tối mật của đế chế này: hai chiếc răng nanh rỗng và tuyến nọc khổng lồ nằm hai bên thái dương! |  | Bản vẽ giải phẫu cận cảnh khoang miệng rắn hổ mang chúa ở GIỮA khung: hai chiếc răng nanh trắng rỗng như ống tiêm gắn nối với hai túi tuyến vàng óng hai bên thái dương, nền nét mực vàng kim. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b02 | 00:06.3–00:13.4 (7.1s) | L27 | Có bao giờ bạn nghe lời đồn đại râm ran trên mạng rằng: chỉ một phát cắn của Rắn Hổ Mang Chúa là đủ hạ gục một con voi châu Á to lớn trong nháy mắt chưa? |  | Cảnh phóng đại kiểu truyền thuyết: BÊN TRÁI một chú rắn hổ mang chúa hoạt hình nhỏ bé; BÊN PHẢI một chú voi châu Á to lớn màu xám đang giật mình nhảy tót lên hòn đá. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b03 | 00:13.4–00:22.1 (8.7s) | L28 | Hãy kiểm chứng lời đồn huyền thoại này bằng dữ liệu độc chất học thực thụ ngay lập tức! Sự thật khoa học về sản lượng vũ khí của Bố Già Rừng Rậm là cực kỳ đáng nể: |  | Thí nghiệm so sánh từng giọt đơn lẻ: BÊN TRÁI một ống nhỏ giọt ghi hình rắn Taipan Úc rơi một giọt màu tím sáng rực; BÊN PHẢI một giọt màu vàng của hổ mang chúa nhỏ hơn đặt cạnh trên cân tiểu ly. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b04 | 00:22.1–00:29.7 (7.6s) | L28 | nếu xét từng giọt đơn lẻ, độ độc trên mỗi mi-li-gam của ngài thực ra KHÔNG phải mạnh nhất thế giới rắn, thua xa rắn biển hay rắn Taipan nội địa ở Úc! |  | Thí nghiệm so sánh từng giọt đơn lẻ: BÊN TRÁI một ống nhỏ giọt ghi hình rắn Taipan Úc rơi một giọt màu tím sáng rực; BÊN PHẢI một giọt màu vàng của hổ mang chúa nhỏ hơn đặt cạnh trên cân tiểu ly. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b05 | 00:29.7–00:38.6 (8.9s) | L29 | Nhưng thứ khiến ngài trở thành nỗi kinh hoàng thực sự chính là... DUNG TÍCH BÌNH XĂNG KHỔNG LỒ! Trong một cú táp giữ chặt, Bố Già có thể bơm |  | Đồ họa hài hước chỉ bình xăng: BÊN PHẢI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đứng cạnh một chiếc bình chứa thủy tinh khổng lồ cao ngang người đầy ắp chất lỏng màu vàng hổ phách lấp lánh. |
| b06 | 00:38.6–00:47.3 (8.7s) | L30 | ra từ 200-500mg nọc độc khô, thậm chí trong phòng thí nghiệm từng ghi nhận lượng nọc tối đa lên tới gần 1.000mg tức là trọn vẹn một gam nọc đặc sệt! | **500-1000MG** · lượng nọc mỗi cú táp · L/330 · [0.5, 0.5] | Cận cảnh cốc đong phòng thí nghiệm ở GIỮA: tuyến nọc nhỏ từng giọt vào cốc đong thủy tinh có vạch chia từ 200-500mg và vạch kỷ lục kịch trần 1.000mg sáng rực. |
| b07 | 00:47.3–00:54.3 (7.0s) | L31 | Lượng nọc khổng lồ này dư sức kết liễu 20 người trưởng thành chỉ trong một lần cắn nếu không được tiêm huyết thanh kịp thời! | **20 NGƯỜI** · cảnh báo liều 1 cú cắn · R/360 · [0.7, 0.52] | BÊN TRÁI đặt bình nọc 1.000mg khổng lồ màu vàng óng; BÊN PHẢI hiển thị sơ đồ biểu tượng 20 hình bóng người tí hon màu xanh đứng dưới chiếc dù cứu thương dấu thập đỏ. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b08 | 00:54.3–01:02.9 (8.6s) | L32 | Báo cáo tổng chỉ huy, phòng độc chất đã tính toán xong: còn chuyện hạ gục con voi nặng 4 tấn thì sao ạ? Cảm ơn cô trợ lý đã bóc phốt lời đồn đúng lúc! |  | BÊN TRÁI là cô trợ lý phòng độc chất mặc áo khoác phòng thí nghiệm cầm bảng đo dữ liệu cầm máy tính bảng và kính lúp chỉ về phía mô hình chú voi xám khổng lồ đặt trên bàn cân 4 tấn ở BÊN PHẢI. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b09 | 01:02.9–01:15.8 (12.9s) | L33 | Các nhà độc chất học đã lấy máy tính ra bấm từng con số hẳn hoi rồi: xét theo tỷ lệ trọng lượng cơ thể khổng lồ của một con voi trưởng thành, một cú cắn trung bình 500mg trên lý thuyết vẫn chưa đủ đô để đánh gục ngay một chú voi to khỏe nếu chỉ cắn vào lớp da dày trên chân! |  | Cảnh kiểm chứng hài hước: BÊN TRÁI chiếc máy tính cầm tay nảy dấu chéo đỏ X bên cạnh chân con voi to như cột đình; BÊN PHẢI chú voi vẫn đứng thản nhiên vẫy tai ăn chuối vì lớp da dày. |
| b10 | 01:15.8–01:21.3 (5.5s) | L34 | Trừ khi con rắn táp đúng vào chóp mũi mềm mỏng đầy mạch máu ở đầu vòi voi và giữ chặt bơm liên tục nhiều lần! |  | Cảnh phóng đại mũi vòi voi ở TRÁI có chóp mũi mềm vẽ mạch nước màu xanh đỏ tỉ mỉ; ở PHẢI chiếc đồng hồ bấm giờ cảnh báo mức độ nhạy cảm của vùng chóp mũi. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b11 | 01:21.3–01:32.0 (10.7s) | L35 | Một vết cắn vào chân voi giống như muỗi đốt inox, nhưng đối với con người hay chó sói thì hỗn hợp độc tố thần kinh trong nọc sẽ chặn đứng tín hiệu từ não xuống cơ hoành, khiến nạn nhân ngạt thở và tim ngừng đập chỉ trong vòng 30 phút! | **30 PHÚT** · tốc độ khóa hô hấp · R/350 · [0.72, 0.5] | Sơ đồ khoa học đường truyền tín hiệu thần kinh phổi tim màu xanh phát sáng tắt dần bên cạnh đồng hồ cát đếm ngược 30 phút ở PHẢI; ở TRÁI hình chiếc lá phổi và trái tim đang chạy chậm lại. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b12 | 01:32.0–01:39.2 (7.2s) | L36 | Ngoài ra, trong nọc của ngài còn chứa một hoạt chất đặc biệt tên là Ohannin giúp làm chậm nhịp tim và gây buồn ngủ li bì cho con mồi trước khi ngã gục. |  | Ở GIỮA một phân tử hình ngôi sao vàng óng ánh nhãn Ohannin đang gắn những chiếc gối bông nhỏ màu xanh dịu lên hình trái tim và đám mây buồn ngủ bay quanh chú chuột thí nghiệm hoạt hình. |

### scene04 · KIẾN TRÚC SƯ TỔ LÁ 2 TẦNG GIỮ NHIỆT · 99.9s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:09.3 (9.3s) | L37 | Đằng sau vẻ mặt lạnh lùng tàn nhẫn của một băng đảng khét tiếng rừng xanh, hồ sơ mật tiết lộ một khía cạnh gia đình cực kỳ éo le và ấm áp khiến bất kỳ ai nghe xong cũng phải ngỡ ngàng! |  | Chia đôi tương phản: BÊN TRÁI khung cảnh hoàng gia ấm áp bên chiếc lò sưởi gỗ; BÊN PHẢI trang hồ sơ bí mật mở ra hình những chiếc lá khô xếp lớp giữa rừng tre. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b02 | 00:09.3–00:19.9 (10.7s) | L38 | Bạn có biết rằng trong hơn 3.000 loài rắn đang bò trườn trên Trái Đất này, hầu hết các bà mẹ rắn đều đẻ trứng xong vào hốc đá rồi... quay lưng bỏ đi biệt tăm không thèm ngoái lại nhìn mặt con hay không? |  | BÊN TRÁI các cô rắn thông thường đẻ vài quả trứng vào hốc đá rồi đeo kính râm kéo va-li đi du lịch bỏ lại ổ trứng trơ trọi giữa hang lạnh. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b03 | 00:19.9–00:33.0 (13.0s) | L39 | Riêng Hoàng hậu của Bố Già Rừng Rậm lại phá bỏ hoàn toàn quy tắc vô tâm đó! Rắn Hổ Mang Chúa là loài rắn DUY NHẤT trên toàn thế giới biết tự tay gom lá khô, cành cây mục và mùn rừng để xây dựng một ngôi nhà hai tầng thực thụ cho đàn con sắp chào đời! |  | Cảnh đáng yêu ở GIỮA: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đội vương miện hoàng hậu nhỏ xíu màu hồng vàng, đeo mũ bảo hộ công trường màu vàng, đang chuẩn bị bản vẽ thiết kế ngôi nhà 2 tầng. |
| b04 | 00:33.0–00:40.3 (7.3s) | L40 | Cô rắn mẹ dùng phần thân trước cuộn tròn như chiếc xe ủi đất mini, cần mẫn hốt từng đống lá khô vun thành một gò đất cao vững chãi! |  | Ở GIỮA chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng dùng phần thân trước cuộn tròn như chiếc xe ủi đất mini, cần mẫn hốt từng đống lá khô và cành trúc vun thành gò đất cao vững chãi. |
| b05 | 00:40.3–00:49.8 (9.5s) | L41 | Tầng dưới là buồng ấp giữ từ 20-40 quả trứng trắng muốt, tận dụng hơi ấm tỏa ra tự nhiên từ quá trình phân hủy lá mục để giữ nhiệt ổn định suốt 60-90 ngày. | **40 TRỨNG** · trong tổ lá 2 tầng · L/330 · [0.5, 0.65]<br>**60-90 NGÀY** · nhịn ăn gác tổ · R/420 · [0.5, 0.35] | Mặt cắt kiến trúc hai tầng đẹp mắt của chiếc tổ lá ở GIỮA: tầng dưới ủ ấm 20-40 quả trứng trắng muốt có hơi ấm bốc lên từ lá mục màu cam dịu suốt 60-90 ngày. |
| b06 | 00:49.8–00:59.1 (9.3s) | L42 | Còn tầng trên là một mái vòm sang trọng nơi bà mẹ cuộn mình nằm gác suốt 2-3 tháng trời, nhịn đói hoàn toàn để bảo vệ đàn trứng khỏi lũ cầy, kỳ đà hay lợn rừng háu ăn! |  | Trên tầng mái vòm sang trọng của tổ lá, chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng cuộn tròn nằm gác suốt 2-3 tháng, trừng mắt xua đuổi một chú kỳ đà và một chú lợn rừng tinh nghịch ở bên phải. |
| b07 | 00:59.1–01:06.5 (7.4s) | L43 | Này cháu ơi, ngày xưa ông nghe kể bà mẹ rắn nằm canh tổ kỹ thế mà sao đúng lúc trứng sắp nở lại tự dưng bỏ nhà đi mất biệt vậy? |  | BÊN TRÁI là cụ già kể chuyện hoạt hình đeo kính tròn cầm gậy tre rừng chỉ về phía lùm lá chống gậy tre chỉ tay vào ngôi nhà lá bỏ trống vừa có vết vỏ trứng nứt nhẹ ở BÊN PHẢI. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b08 | 01:06.5–01:16.8 (10.3s) | L44 | Ông cụ hỏi trúng ngay cú bẻ lái bi hài nhất của tự nhiên đấy ạ! Ngay trước ngày những đứa con bé bỏng khẽ nứt vỏ chui ra khỏi tổ chỉ vài hôm, người mẹ vĩ đại ấy bỗng nhiên lặng lẽ trườn đi biệt tích vào rừng sâu! |  | Cảnh hài hước cảm động: BÊN TRÁI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng lặng lẽ xách túi hành lý nhỏ quay lưng bước vào rừng tre xanh mù sương; BÊN PHẢI trong ổ lá bắt đầu có vết nứt trên vỏ trứng trắng. |
| b09 | 01:16.8–01:25.6 (8.8s) | L45 | Tại sao lại bỏ đi ngay giờ phút thiêng liêng nhất? Lý do rất đơn giản nhưng nghe hơi phũ phàng: bởi vì bản năng Ophiophagus thích ăn thịt rắn khác trong người bà mẹ quá mạnh! |  | BONG BÓNG SUY NGHĨ hài hước của chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng ở GIỮA: trong bong bóng suy nghĩ hiện hình 30 chú rắn con vàng lục dễ thương bò ngoe nguẩy trông y hệt một bát mì phở tươi khổng lồ khiến mẹ rắn vã mồ hôi lắc đầu quay đi. |
| b10 | 01:25.6–01:39.9 (14.3s) | L46 | Nếu ở lại nhìn thấy 30 chú rắn con ngoe nguẩy giống hệt những sợi bún tươi ngon lành bò ra trước mặt, bà mẹ có thể... lỡ miệng nuốt sạch chính đàn con mình vừa nhịn đói 3 tháng để ấp! Đúng là tình mẫu tử đỉnh cao của thế giới ngầm: yêu con bằng cách... tự cách ly mình ra xa cái bếp! |  | Cảnh chốt chương hài hước ấm áp: BÊN TRÁI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đeo biển cấm vào bếp trước cái tổ ấm; BÊN PHẢI đàn rắn con đáng yêu vừa chui khỏi vỏ trứng vẫy đuôi chào mẹ từ xa. |

### scene05 · CUỘC CHẠM TRÁN VỚI LỬNG MẬT TẬP 1 · 91.4s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:04.1 (4.1s) | L47 | Thống trị bầu trời tán lá thấp và nắm giữ liều nọc kinh hoàng như vậy, nhưng liệu đế |  | Sân khấu đối đầu rừng xanh: BÊN TRÁI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng dựng cao đầu bành mang vàng rực; BÊN PHẢI là chú lửng mật hoạt hình đeo kính râm đen ngầu lòi đội nón phớt nhỏ từ Tập 1 khoanh tay cười khẩy cùng một chú cầy mangut nhỏ lanh lợi đứng cạnh. |
| b02 | 00:04.1–00:16.6 (12.5s) | L48 | chế của Bố Già Rừng Rậm có đối thủ nào dám vác mặt tới đập bàn đòi nợ không? Câu trả lời là CÓ! Và không ai xa lạ, đó chính là anh bạn cũ từng mở màn Tập 1 của kênh chúng ta: gã Chí Phèo nặng 12kg mang tên Lửng Mật và người anh em họ hàng gần là Cầy Mangut! |  | Khoảnh khắc giao chiến hài hước: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng vươn cổ lao xuống táp vào lưng chú lửng mật hoạt hình đeo kính râm đen ngầu lòi đội nón phớt nhỏ từ Tập 1, nhưng lớp da lưng dày 6mm của chú lửng mật hoạt hình đeo kính râm đen ngầu lòi đội nón phớt nhỏ từ Tập 1 đàn hồi như chiếc áo giá |
| b03 | 00:16.6–00:25.5 (8.8s) | L49 | Hãy tưởng tượng cảnh tượng hài hước nhất rừng rậm khi hai kẻ liều mạng này giáp mặt nhau! Bố Già Rừng Rậm dựng thân bành mang oai phong lẫm liệt tung cú mổ sấm sét! |  | Trên sàn đấu rừng trúc: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng dựng thân bành mang đối đầu trực diện anh chàng Lửng Mật nhỏ bé nhưng lì lợm. |
| b04 | 00:25.5–00:35.3 (9.8s) | L50 | Nhưng trớ trêu thay, lớp da cao su dày 6mm lỏng lẻo của Lửng Mật kết hợp với các thụ thể thần kinh biến dị chống nọc giúp gã bất cần đời kia miễn nhiễm cực cao với độc tố thần kinh! | **DA 6MM** · giáp cao su Lửng Mật · R/350 · [0.68, 0.55] | Cú mổ sấm sét của chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng bật ngược lại trên lớp da cao su lỏng lẻo của Lửng Mật khiến cả hai tròn mắt. |
| b05 | 00:35.3–00:47.5 (12.2s) | L51 | Kể cả khi bị dính một phát cắn trực diện khiến cơ thể ngấm độc, gã Chí Phèo chỉ việc lăn đùng ra... ngủ một giấc ngon lành khoảng 2 tiếng đồng hồ để gan giải độc xong xuôi, rồi bật dậy ung dung tiếp tục nhai nốt bữa tiệc rắn đang dở! | **NGỦ 2H** · giải độc dậy ăn tiếp · L/340 · [0.3, 0.52] | Cảnh kinh điển từ Tập 1: BÊN TRÁI chú lửng mật hoạt hình đeo kính râm đen ngầu lòi đội nón phớt nhỏ từ Tập 1 nằm lăn ra ngáy khò khò với cái đồng hồ báo thức 2 tiếng trên bụng; BÊN PHẢI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng giương mắt ngơ ngác không tin nổi vào mắt mình. |
| b06 | 00:47.5–00:55.0 (7.4s) | L52 | Gặp phải khách hàng cù nhầy kiểu đó, ngay cả vị vua rắn dài 5m cũng chỉ biết lắc đầu ngao ngán mà rút lui cho lành! |  | BÊN PHẢI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng dài 5m đeo ba lô lắc đầu ngao ngán quay bước bỏ đi nhẹ nhàng, nhường lại phần đĩa bữa tối cho chú lửng mật hoạt hình đeo kính râm đen ngầu lòi đội nón phớt nhỏ từ Tập 1 đang ngáp ngủ thức dậy ở BÊN TRÁI. |
| b07 | 00:55.0–01:01.6 (6.7s) | L53 | Ủa thế bình thường ông trùm này hung dữ lắm hả bác, gặp người đi rừng chắc ngài lao ra rượt đuổi chạy không kịp mất dép luôn nhỉ? |  | BÊN TRÁI là chú nhân vật hoạt hình ngơ ngác đội nón lá tròn gãi đầu tò mò giả vờ ôm tim chạy thục mạng bay dép; BÊN PHẢI là tưởng tượng hài hước về một con rắn hoạt hình to tướng rượt theo sau. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b08 | 01:01.6–01:10.1 (8.5s) | L54 | Thêm một hiểu lầm to đùng nữa của phim ảnh đấy bạn ơi! Dù mang danh là hung thần nhưng thực chất tính cách của Bố Già Rừng Rậm cực kỳ... hướng nội và ngại giao tiếp! |  | Cảnh hài hước ở GIỮA: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đeo cặp kính cận, ngồi đọc sách hướng nội bên tách trà hoa cúc trên chiếc ghế bành đỏ, tỏ vẻ cực kỳ ngại giao tiếp. |
| b09 | 01:10.1–01:18.0 (7.8s) | L55 | Khi cảm nhận thấy bước chân người rung chuyển từ xa truyền qua xương hàm dưới siêu nhạy, 90% thời gian là ngài sẽ lẳng lặng chuồn lẹ vào bụi rậm trốn cho đỡ phiền phức! | **90% TRỐN** · lùi lại khi gặp người · R/350 · [0.7, 0.52] | Cảnh khoa học bẻ lái: BÊN TRÁI một người đi rừng dậm chân nhẹ tạo sóng rung động xanh truyền dọc mặt đất; BÊN PHẢI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng áp xương hàm dưới nghe rung rồi chuồn lẹ vào lùm cây rậm. |
| b10 | 01:18.0–01:31.4 (13.5s) | L56 | Ngài chỉ dựng thân bành mang và gầm gừ bằng tiếng khè trầm đục như tiếng chó gầm khi bị dồn vào đường cùng không còn lối thoát mà thôi! Giống hệt một ông trùm thực thụ, ngài không bao giờ lãng phí lượng nọc quý giá để cắn bừa những sinh vật to xác không ăn được như con người chúng ta! |  | Ở GIỮA chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng bị dồn vào góc vách đá hẹp, đành dựng thân bành mang phát sóng âm gầm gừ trầm đục hình loa phóng thanh để cảnh cáo nhẹ mà không cắn bừa. |

### scene06 · VÌ SAO RỪNG GIÀ CẦN ÔNG TRÙM NÀY · 97.9s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:07.3 (7.3s) | L57 | Nhiều khán giả từng thắc mắc rằng một loài rắn mang nọc độc nguy hiểm như vậy sao các nhà khoa học vẫn ngày đêm cứu hộ và bảo vệ nó trong Sách Đỏ? |  | Cảnh rừng xanh yên bình: ở GIỮA chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đội thêm chiếc mũ cảnh sát trưởng vàng đồng đứng gác trên ngã ba đường mòn rừng, chặn đường không cho bầy rắn nhỏ tràn ra ruộng lúa làng quê. |
| b02 | 00:07.3–00:15.4 (8.1s) | L58 | Sự thật sinh thái học trả lời câu hỏi đó vô cùng thuyết phục: chính nhờ thực đơn chuyên ăn rắn khác, Bố Già Rừng Rậm đóng vai trò như một vị cảnh sát trưởng thầm |  | Chia đôi cảnh: BÊN TRÁI một cánh đồng lúa yên bình có hàng rào cảnh sát trưởng bảo vệ; BÊN PHẢI minh họa đám rắn nhỏ tràn xuống ruộng nếu thiếu sự cân bằng tự nhiên. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b03 | 00:15.4–00:28.0 (12.6s) | L59 | lặng điều tiết số lượng các loài rắn độc nhỏ hơn như rắn hổ mang thường hay cạp nia vốn thường xuyên bò vào khu dân cư gây nguy hiểm cho bà con nông dân! Không có vị ông trùm này kiểm soát, đám rắn độc nhỏ sẽ bùng nổ mất kiểm soát khắp các đồng ruộng! |  | Bản đồ ruộng đồng và làng mạc yên bình nhờ chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đeo huy hiệu cảnh sát trưởng tuần tra xua đuổi rắn độc nhỏ. |
| b04 | 00:28.0–00:37.5 (9.5s) | L60 | Chưa hết, hoạt chất Ohannin quý giá chiết xuất từ nọc rắn hổ mang chúa còn đang được giới y học nghiên cứu làm thuốc giảm đau thần kinh mạnh gấp nhiều lần các loại thuốc thông thường mà không gây nghiện! |  | BÊN TRÁI là ống nghiệm thủy tinh chứa tinh thể Ohannin vàng lấp lánh; BÊN PHẢI là nhà khoa học hoạt hình giơ ngón tay cái trước viên thuốc giảm đau thế hệ mới an toàn không gây nghiện. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b05 | 00:37.5–00:48.9 (11.4s) | L61 | Vậy là hồ sơ đế chế của Bố Già Rừng Rậm đã khép lại với một cái kết đầy bất ngờ: bên dưới chiếc áo choàng đáng sợ dài 5,5m là một kiến trúc sư xây tổ mẫu mực và người gác đền thầm lặng cho sự cân bằng của rừng già Đông Nam Á! |  | Khung tổng kết trang trọng: ở GIỮA chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đóng cuốn sổ hồ sơ da sáp đỏ lại, một tay đặt lên tổ lá hai tầng ấm áp, nở nụ cười điềm tĩnh uy nghiêm. |
| b06 | 00:48.9–00:55.0 (6.1s) | L62 | Nếu vô tình chạm mặt ngài ngoài thiên nhiên, đừng hoảng loạn tấn công, hãy lùi lại giữ khoảng cách an toàn để cả hai bên cùng bình |  | BÊN TRÁI người đi bộ đường rừng giơ tay chào lịch sự và đi lùi giữ khoảng cách an toàn; BÊN PHẢI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng khẽ cúi vương miện gật đầu rồi trườn đi vào rừng sâu. |
| b07 | 00:55.0–01:04.6 (9.6s) | L63 | an! Và bạn nghĩ sao: giữa vai trò ông trùm ăn thịt đồng loại hay người mẹ nhịn đói 2 tháng xây nhà hai tầng, điều gì ở loài rắn này làm bạn kinh ngạc nhất? Hãy bình luận ngay bên dưới nhé! |  | Biển báo cảnh báo lịch sự giữa rừng Đông Nam Á: người đi bộ nhẹ nhàng lùi lại giữ khoảng cách an toàn với chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đang mỉm cười. |
| b08 | 01:04.6–01:09.2 (4.6s) | L64 | Khoan đã, trước khi rời khỏi khu rừng già này, hãy nhìn xuống đầm lầy nước mặn tăm tối phía xa |  | Cảnh teaser Tập 52 cực kỳ bí ẩn: giữa đầm lầy nước mặn sương mù tối thẫm xuất hiện một BÓNG ĐEN KHỔNG LỒ dài hơn 6 mét giống tàu ngầm có sống lưng gai góc nổi lên mặt nước kèm dấu hỏi chấm vàng rực. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b09 | 01:09.2–01:21.7 (12.6s) | L65 | kia! Một bóng đen khổng lồ dài hơn 6m với bộ hàm bọc thép đang từ từ nổi lên mặt nước như chiếc tàu ngầm bọc sắt! Kẻ bí ẩn của tập 52 sở hữu cú táp mạnh nhất từng được máy đo lực ghi nhận trong thế giới động vật còn sống, mạnh gấp nhiều lần sư tử! |  | Cảnh teaser Tập 52 cực kỳ bí ẩn: dưới đầm lầy tối đen nổi lên BÓNG ĐEN dài hơn 6m bọc giáp gai nhọn kèm hàm răng khổng lồ và dấu hỏi vàng. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b10 | 01:21.7–01:30.5 (8.8s) | L66 | Thế nhưng điểm yếu chí mạng của gã quái vật đầm lầy ấy lại buồn cười đến mức... chỉ một cuộn băng keo bán ngoài tiệm tạp hóa cũng đủ khóa chặt bộ hàm tử thần đó lại không mở ra nổi! |  | Cảnh teaser hài hước Tập 52: chiếc BÓNG ĐEN HÀM KHỦNG có bộ răng lởm chởm bị một cuộn băng keo màu xám bạc quấn đúng một vòng ở đầu mõm làm hai mắt đen ngơ ngác chớp chớp kèm dấu hỏi chấm lớn ở giữa. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |
| b11 | 01:30.5–01:37.9 (7.3s) | L67 | Bạn đoán xem bóng đen khổng lồ kỳ quặc ấy là loài sinh vật nào? Hãy viết tên dự đoán của bạn vào phần bình luận để chờ màn giải mã kỹ thuật tập sau nhé! |  | Cuộn băng keo bạc nhỏ xíu nằm cạnh bóng đen hàm tử thần Tập 52 dưới đầm lầy kèm dấu hỏi lớn mời bình luận. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này. |

## 5. Phân cảnh Shorts — từng beat

Banner: **CHUYÊN ĂN RẮN ĐỘC / VÀ TỰ XÂY NHÀ HAI TẦNG?!** · giọng 41.3s + đệm 1.5s

| Beat | Bắt đầu | Ảnh | Lời thoại | Sticker |
|---|---|---|---|---|
| s01 | 00:00.0 | S01 | Trong thế giới ngầm rừng xanh, Rắn Hổ Mang Chúa chính là Bố Già Rừng Rậm chuyên ăn thịt các băng đảng rắn khác, kể cả rắn độc! |  |
| s02 | 00:06.5 | S02 | Là loài rắn độc dài nhất hành tinh lên tới 5,5m, | **5,5 MÉT** · rắn độc dài nhất · L/580 · [0.48, 0.5] |
| s03 | 00:09.8 | S03 | ngài còn có tuyệt chiêu dựng đứng 1/3 thân người lên cao tới 1,8m để nhìn thẳng vào mắt đối thủ! | **CAO 1,8M** · nhìn thẳng mắt người · R/600 · [0.5, 0.45] |
| s04 | 00:15.4 | S04 | Tên khoa học của ngài có nghĩa đen là Kẻ Ăn Thịt Rắn: |  |
| s05 | 00:18.0 | S05 | chạm mặt hổ mang thường hay cạp nia là ngài ngoạm gáy nuốt chửng gọn gàng như húp mì sợi! |  |
| s06 | 00:22.3 | S06 | Chỉ một cú cắn, ngài bơm tới 500mg nọc độc đủ sức hạ gục 20 người trưởng thành! | **500 MG** · đủ hạ 20 người · L/620 · [0.5, 0.52] |
| s07 | 00:27.7 | S07 | Ấy vậy mà bà mẹ của đế chế này lại là loài rắn duy nhất trên thế giới biết tự vun lá khô xây tổ hai tầng ấm áp |  |
| s08 | 00:33.1 | S08 | để ấp 40 quả trứng suốt 2 tháng! | **40 TRỨNG** · ấp trong tổ 2 tầng · R/640 · [0.5, 0.65] |
| s09 | 00:35.1 | S09 | Và đúng lúc trứng sắp nở, bà mẹ âm thầm bỏ đi vào rừng |  |
| s10 | 00:38.4 | S10 | sâu... chỉ để tránh lỡ miệng ăn nhầm chính đàn con mới nở của mình! |  |

## 6. Prompt Gemini đầy đủ (nguyên văn đã gửi)

<details><summary>L01</summary>

```text
HÌNH L01 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đêm nay, chúng ta không mở phòng khám bệnh án, cũng chẳng bước vào đấu trường ồn ào.". Bố cục: Bàn gỗ gụ cổ điển kiểu bàn làm việc đế chế ở GIỮA khung hình: tấm rèm nhung đỏ hé mở hai bên, chiếc đèn dầu đồng thau tỏa ánh sáng vàng ấm soi vào tập hồ sơ da cổ buộc nơ có dấu sáp đỏ hình vương miện. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L02</summary>

```text
HÌNH L02 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy kéo rèm nhung đỏ xuống, thắp ngọn đèn dầu cổ điển trên bàn gỗ gụ, và mở tập hồ sơ niêm phong bằng sáp đỏ có đóng dấu hình vương miện này ra.". Bố cục: Cận cảnh bàn gỗ cổ: bàn tay họa sĩ hoạt hình mở phong bì sáp đỏ hình vương miện vàng lấp lánh, hé lộ bức ảnh phác họa rừng rậm nhiệt đới Đông Nam Á và Ấn Độ. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L03</summary>

```text
HÌNH L03 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bên trong là gia phả của một đế chế ngầm khét tiếng suốt hàng triệu năm giữa các khu rừng rậm Đông Nam Á và Ấn Độ!". Bố cục: Bản đồ gia phả cổ điển trải rộng ở GIỮA có hình vương miện vàng phát sáng trên đỉnh kim tự tháp rừng rậm, bóng dáng rắn hổ mang chúa oai phong ở đỉnh tháp trong khi ếch và chuột đồng đứng dưới đáy. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L04</summary>

```text
HÌNH L04 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thưa các quý vị khán giả đang theo dõi kênh, nhân vật chính tối nay không phải kẻ tầm thường đi kiếm ăn bằng cách rình chuột ngoài ruộng lúa. Nó là kẻ đứng trên đỉnh tháp quyền lực của toàn bộ thế giới loài bò sát không chân!". Bố cục: BÊN TRÁI chú rắn đồng cỏ nhỏ bé rình một chú chuột nhắt bên ruộng lúa; BÊN PHẢI là ngai vàng khắc họa tiết rắn hổ mang uy nghi tỏa hào quang vàng kim. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L05</summary>

```text
HÌNH L05 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Giới giang hồ rừng xanh gọi nó là Rắn Hổ Mang Chúa, nhưng trong mật ngữ của đế chế tự nhiên, hãy gọi đúng danh hiệu của ngài: Bố Già Rừng Rậm! Hãy nhìn vào thông số chiều dài khiến mọi đối thủ phải nín thở im bặt: một cá thể trưởng thành có thể dài tới". Bố cục: Chân dung cận cảnh quyền uy ở GIỮA: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng bành mang rộng lấp lánh họa tiết vàng kim, khoanh tròn đuôi trên chiếc ghế bành gỗ nhung đỏ như một vị vua thực thụ.
```
</details>

<details><summary>L06</summary>

```text
HÌNH L06 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "5,5m, thậm chí kỷ lục ghi nhận đạt gần 5,8m!". Bố cục: Chia khung so sánh tỷ lệ cực đại: TRÁI là chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng trải dài toàn bộ chiều ngang cùng thước dây màu vàng kim 5,5m-5,8m; PHẢI đặt chiếc xe bán tải đồ chơi hoạt hình dài bằng đúng thân rắn.
```
</details>

<details><summary>L07</summary>

```text
HÌNH L07 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tức là nó dài ngang một chiếc xe bán tải cỡ lớn đang đậu ngoài sân nhà bạn vậy! Nhưng điều làm cả thế giới phải rùng mình không chỉ nằm ở chiều dài quá khổ kia.". Bố cục: Đặt ở GIỮA khung: một chiếc xe bán tải hoạt hình màu xanh lá đậu trước sân nhà, bên cạnh là chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng trườn song song dài ngang bằng từ đầu xe tới đuôi xe.
```
</details>

<details><summary>L08</summary>

```text
HÌNH L08 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chú ơi, con rắn dài 5m chắc cũng chỉ biết trườn sát mặt đất giống mấy con rắn nước ở ao làng cháu thôi chứ ạ?". Bố cục: BÊN TRÁI là bé con hoạt hình ngây thơ đội mũ khám phá rừng tròn mắt ngạc nhiên chỉ tay cầm chiếc vợt bắt bướm chỉ tay xuống ao sen; BÊN PHẢI là chú rắn nước bé tí xanh rêu trườn sát lùm cỏ thấp ngang mắt cá chân. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L09</summary>

```text
HÌNH L09 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cháu ơi, suy nghĩ đó mà gặp Bố Già Rừng Rậm ngoài rừng thật thì đúng là hết hồn luôn đấy! Khác với các họ hàng rắn thông thường chỉ ngóc đầu thấp lè tè ngang mắt cá chân, Bố Già Rừng Rậm có một tuyệt chiêu thị uy đẳng cấp đế vương: nó có thể dựng thẳng". Bố cục: BÊN PHẢI là chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đột ngột dựng thẳng thân cao vút vượt khỏi lùm tre xanh rì; BÊN TRÁI là một chú khỉ hoạt hình đeo ba lô giật mình ngã ngửa mũ bay lên trời.
```
</details>

<details><summary>L10</summary>

```text
HÌNH L10 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "1/3 cơ thể lên không trung! Với một cá thể dài 5,5m, cú dựng thân đó vươn cao tới". Bố cục: Ở GIỮA là sơ đồ minh họa giải phẫu: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng dựng thẳng đúng 1/3 thân phía trên lên thẳng đứng như chiếc cột đèn, dùng phần thân dưới cuộn làm bệ đỡ vững chắc có mũi tên chỉ tỉ lệ 1/3.
```
</details>

<details><summary>L11</summary>

```text
HÌNH L11 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "1,8m, ngang tầm nhìn thẳng vào mắt một người đàn ông trưởng thành đứng đối diện!". Bố cục: Cảnh đối diện trực diện căng thẳng: BÊN TRÁI là chú thám hiểm hoạt hình đội mũ rộng vành đứng thẳng lưng, BÊN PHẢI là chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng dựng cổ cao ngang tầm mắt nhìn thẳng mặt chú thám hiểm với thước đo 1,8m ở giữa.
```
</details>

<details><summary>L12</summary>

```text
HÌNH L12 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy tưởng tượng bạn đang đi dạo trong rừng trúc mát mẻ, bỗng có một vị đại ca mặc áo bành cổ đứng sừng sững cao bằng bạn, nhìn chằm chằm vào mắt bạn rồi từ từ bành chiếc mang rộng như chiếc quạt mo!". Bố cục: Con đường mòn xuyên rừng trúc mát mẻ ở GIỮA: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng mặc áo bành cổ đỏ đứng sừng sững ngay giữa đường, bành mang rộng như chiếc quạt mo vàng rực trước mặt một chú thám hiểm ngỡ ngàng.
```
</details>

<details><summary>L13</summary>

```text
HÌNH L13 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không phải để xin tiền đâu, mà để nhắc nhẹ rằng: đây là địa bàn của tôi, mời cậu đi đường vòng!". Bố cục: Ở GIỮA chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng giơ chiếc gậy chỉ huy đế chế mạ vàng ra hiệu lịch sự chỉ hướng đi đường vòng vào lối rừng bên cạnh.
```
</details>

<details><summary>L14</summary>

```text
HÌNH L14 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong thế giới ngầm của rừng rậm, tại sao mọi con rắn khác từ rắn ráo, rắn hổ mang thường cho đến rắn cạp nia kịch độc đều phải tắt tiếng ngay khi nghe tiếng xào xạc của Bố Già Rừng Rậm?". Bố cục: Bầu không khí tĩnh lặng trong rừng: BÊN PHẢI đám rắn nhỏ (rắn ráo xanh, rắn cạp nia sọc vàng đen) run rẩy bịt miệng núp sau gốc cây, BÊN TRÁI chỉ thấy chiếc bóng đen khổng lồ có vương miện hắt trên mặt đất. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L15</summary>

```text
HÌNH L15 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy lật sang trang hồ sơ thứ hai để xem thực đơn bữa tối của vị quân vương này! Báo cáo điều tra chính thức ghi rõ: tên khoa học của ngài là Ophiophagus hannah. Dịch nguyên văn từ tiếng Hy Lạp cổ đại sang tiếng Việt bình dân,". Bố cục: Một cuộn giấy da cổ màu vàng nhạt đặt ở GIỮA khung vẽ sơ đồ danh bạ thực đơn đế chế, có biểu tượng con dấu sáp đỏ và kính lúp soi dòng chữ Hy Lạp cổ. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L16</summary>

```text
HÌNH L16 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "từ Ophiophagus có nghĩa là... Kẻ chuyên ăn thịt rắn! Đúng vậy, bạn không hề nghe nhầm đâu!". Bố cục: Đặt ở GIỮA khung: chiếc đĩa ăn sứ trắng vẽ hai cái nĩa và đũa vàng, bên trên đĩa vẽ hình rắn cuộn tròn minh họa nghĩa đen Kẻ ăn thịt rắn. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L17</summary>

```text
HÌNH L17 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Rắn thông thường đi săn ếch nhái, săn chuột đồng hay chim sẻ cho nhẹ bụng.". Bố cục: Chia đôi so sánh thực đơn: BÊN TRÁI các chú rắn nhỏ ngồi bàn ăn có đĩa ếch xanh và chuột đồng xám ngộ nghĩnh; BÊN PHẢI là khung thực đơn bí mật màu đỏ nhung có dấu hỏi vàng. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L18</summary>

```text
HÌNH L18 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Còn Bố Già Rừng Rậm thì coi các băng đảng rắn khác chính là món mì sợi khoái khẩu hàng ngày của mình!". Bố cục: Ở GIỮA chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng ngồi ghế bành sang trọng quấn khăn ăn đỏ chấm bi vàng, mở thực đơn vàng vẽ hình nhiều loài rắn màu xanh, vàng sọc đen đang hoảng hốt bỏ chạy.
```
</details>

<details><summary>L19</summary>

```text
HÌNH L19 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Từ rắn nước hiền lành, trăn nhỏ béo múp, cho tới những tay anh chị mang đầy nọc độc như rắn hổ mang thường hay rắn cạp nong, tất cả đều nằm gọn trong thực đơn điểm tâm của ngài!". Bố cục: BÊN TRÁI đến BÊN PHẢI xếp hàng các nhân vật rắn hoạt hình sợ hãi: rắn nước xanh, trăn nhỏ mũm mĩm, rắn hổ mang thường đeo kính và rắn cạp nong sọc vàng đen vác hành lý chạy trốn. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L20</summary>

```text
HÌNH L20 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chỉ cần chạm mặt trên cùng một con đường mòn, Bố Già không cần nói nhiều, lao tới ngoạm chặt sau gáy đối thủ rồi nuốt chửng nguyên con dài cả mét như chúng ta húp một sợi phở khổng lồ vậy!". Bố cục: Cảnh hài hước ở GIỮA: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng cầm đôi đũa vàng khổng lồ gắp một sợi mì khổng lồ hóa trang hình chú rắn xanh mắt tròn ngơ ngác như chuẩn bị húp một tô phở, phong cách hoạt hình thiếu nhi vui nhộn, tuyệt đối không bạo lực.
```
</details>

<details><summary>L21</summary>

```text
HÌNH L21 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đúng chuẩn phong cách ông trùm dọn dẹp sạch sẽ đối thủ cạnh tranh theo đúng nghĩa đen!". Bố cục: Ở GIỮA chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đội vương miện vàng bình tĩnh lau miệng bằng khăn ăn nhung đỏ, tay cầm chổi vàng quét sạch tấm thảm rừng xanh.
```
</details>

<details><summary>L22</summary>

```text
HÌNH L22 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã, thế nếu mấy con rắn độc kia cắn trả ngược lại vào mồm ngài thì sao hả sếp? Chẳng lẽ ngài mang sẵn thuốc giải trong túi áo à?". Bố cục: BÊN TRÁI là chú nhân vật hoạt hình ngơ ngác đội nón lá tròn gãi đầu tò mò gãi đầu tròn mắt thắc mắc chỉ sang một cái túi áo vẽ dấu thập đỏ đựng chai thuốc giải nhỏ màu xanh ngọc ở BÊN PHẢI. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L23</summary>

```text
HÌNH L23 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hỏi rất hay đấy anh bạn tò mò! Khi xơi một con rắn độc như rắn hổ mang thường, Bố Già Rừng Rậm đúng là có nguy cơ bị chính món ăn tối của mình phản đòn cắn lại. Nhưng". Bố cục: Trong không gian bếp hài hước: BÊN TRÁI một chú rắn hổ mang thường lém lỉnh quay đầu định phản đòn; BÊN PHẢI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đeo găng tay nấu bếp bọc thép bình thản đỡ gạt nhẹ.
```
</details>

<details><summary>L24</summary>

```text
HÌNH L24 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "cơ thể của vị vua này sở hữu hệ miễn dịch tự nhiên cực kỳ lì lợm trước nọc độc của nhiều loài rắn khác, kết hợp với chiến thuật khóa gáy chuẩn xác khiến con mồi chưa kịp mở miệng đã bị tiêm nọc làm tê liệt hệ thần kinh ngay lập tức!". Bố cục: Ở GIỮA là mô phỏng vui nhộn cơ chế miễn dịch: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đeo khiên chắn vàng kim lấp lánh bật nảy những giọt nọc màu xanh lá cây văng tung tóe ra ngoài như hạt mưa rơi trên áo mưa.
```
</details>

<details><summary>L25</summary>

```text
HÌNH L25 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tuy vậy, đừng tưởng ngài bất tử nhé: đối với nọc độc của một số loài rắn lục thuộc họ khác, Bố Già vẫn có thể dính đòn đau điếng nếu sơ suất! Vì thế giới đế vương luôn chọn cách ra tay chớp nhoáng từ phía sau đầu, đúng kiểu làm ăn gọn gàng không để lại dấu vết của một tay trùm lão luyện.". Bố cục: BÊN TRÁI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng giơ tay né một chú rắn lục nhỏ màu xanh lá có hai răng nanh nhấp nháy dấu chấm than vàng ở BÊN PHẢI, nhấn mạnh sự cảnh giác khôn ngoan.
```
</details>

<details><summary>L26</summary>

```text
HÌNH L26 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bây giờ chúng ta bước vào kho vũ khí tối mật của đế chế này: hai chiếc răng nanh rỗng và tuyến nọc khổng lồ nằm hai bên thái dương!". Bố cục: Bản vẽ giải phẫu cận cảnh khoang miệng rắn hổ mang chúa ở GIỮA khung: hai chiếc răng nanh trắng rỗng như ống tiêm gắn nối với hai túi tuyến vàng óng hai bên thái dương, nền nét mực vàng kim. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L27</summary>

```text
HÌNH L27 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Có bao giờ bạn nghe lời đồn đại râm ran trên mạng rằng: chỉ một phát cắn của Rắn Hổ Mang Chúa là đủ hạ gục một con voi châu Á to lớn trong nháy mắt chưa?". Bố cục: Cảnh phóng đại kiểu truyền thuyết: BÊN TRÁI một chú rắn hổ mang chúa hoạt hình nhỏ bé; BÊN PHẢI một chú voi châu Á to lớn màu xám đang giật mình nhảy tót lên hòn đá. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L28</summary>

```text
HÌNH L28 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy kiểm chứng lời đồn huyền thoại này bằng dữ liệu độc chất học thực thụ ngay lập tức! Sự thật khoa học về sản lượng vũ khí của Bố Già Rừng Rậm là cực kỳ đáng nể: nếu xét từng giọt đơn lẻ, độ độc trên mỗi mi-li-gam của ngài thực ra KHÔNG phải mạnh nhất thế giới rắn, thua xa rắn biển hay rắn Taipan nội địa ở Úc!". Bố cục: Thí nghiệm so sánh từng giọt đơn lẻ: BÊN TRÁI một ống nhỏ giọt ghi hình rắn Taipan Úc rơi một giọt màu tím sáng rực; BÊN PHẢI một giọt màu vàng của hổ mang chúa nhỏ hơn đặt cạnh trên cân tiểu ly. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L29</summary>

```text
HÌNH L29 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng thứ khiến ngài trở thành nỗi kinh hoàng thực sự chính là... DUNG TÍCH BÌNH XĂNG KHỔNG LỒ! Trong một cú táp giữ chặt, Bố Già có thể bơm ra từ". Bố cục: Đồ họa hài hước chỉ bình xăng: BÊN PHẢI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đứng cạnh một chiếc bình chứa thủy tinh khổng lồ cao ngang người đầy ắp chất lỏng màu vàng hổ phách lấp lánh.
```
</details>

<details><summary>L30</summary>

```text
HÌNH L30 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "200-500mg nọc độc khô, thậm chí trong phòng thí nghiệm từng ghi nhận lượng nọc tối đa lên tới gần 1.000mg tức là trọn vẹn một gam nọc đặc sệt!". Bố cục: Cận cảnh cốc đong phòng thí nghiệm ở GIỮA: tuyến nọc nhỏ từng giọt vào cốc đong thủy tinh có vạch chia từ 200-500mg và vạch kỷ lục kịch trần 1.000mg sáng rực.
```
</details>

<details><summary>L31</summary>

```text
HÌNH L31 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Lượng nọc khổng lồ này dư sức kết liễu 20 người trưởng thành chỉ trong một lần cắn nếu không được tiêm huyết thanh kịp thời!". Bố cục: BÊN TRÁI đặt bình nọc 1.000mg khổng lồ màu vàng óng; BÊN PHẢI hiển thị sơ đồ biểu tượng 20 hình bóng người tí hon màu xanh đứng dưới chiếc dù cứu thương dấu thập đỏ. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L32</summary>

```text
HÌNH L32 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Báo cáo tổng chỉ huy, phòng độc chất đã tính toán xong: còn chuyện hạ gục con voi nặng 4 tấn thì sao ạ? Cảm ơn cô trợ lý đã bóc phốt lời đồn đúng lúc!". Bố cục: BÊN TRÁI là cô trợ lý phòng độc chất mặc áo khoác phòng thí nghiệm cầm bảng đo dữ liệu cầm máy tính bảng và kính lúp chỉ về phía mô hình chú voi xám khổng lồ đặt trên bàn cân 4 tấn ở BÊN PHẢI. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L33</summary>

```text
HÌNH L33 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các nhà độc chất học đã lấy máy tính ra bấm từng con số hẳn hoi rồi: xét theo tỷ lệ trọng lượng cơ thể khổng lồ của một con voi trưởng thành, một cú cắn trung bình 500mg trên lý thuyết vẫn chưa đủ đô để đánh gục ngay một chú voi to khỏe nếu chỉ cắn vào lớp da dày trên chân!". Bố cục: Cảnh kiểm chứng hài hước: BÊN TRÁI chiếc máy tính cầm tay nảy dấu chéo đỏ X bên cạnh chân con voi to như cột đình; BÊN PHẢI chú voi vẫn đứng thản nhiên vẫy tai ăn chuối vì lớp da dày.
```
</details>

<details><summary>L34</summary>

```text
HÌNH L34 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trừ khi con rắn táp đúng vào chóp mũi mềm mỏng đầy mạch nước màu ở đầu vòi voi và giữ chặt bơm liên tục nhiều lần!". Bố cục: Cảnh phóng đại mũi vòi voi ở TRÁI có chóp mũi mềm vẽ mạch nước màu xanh đỏ tỉ mỉ; ở PHẢI chiếc đồng hồ bấm giờ cảnh báo mức độ nhạy cảm của vùng chóp mũi. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L35</summary>

```text
HÌNH L35 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Một vết cắn vào chân voi giống như muỗi đốt inox, nhưng đối với con người hay chó sói thì hỗn hợp độc tố thần kinh trong nọc sẽ chặn đứng tín hiệu từ não xuống cơ hoành, khiến nạn nhân ngạt thở và tim ngừng đập chỉ trong vòng 30 phút!". Bố cục: Sơ đồ khoa học đường truyền tín hiệu thần kinh phổi tim màu xanh phát sáng tắt dần bên cạnh đồng hồ cát đếm ngược 30 phút ở PHẢI; ở TRÁI hình chiếc lá phổi và trái tim đang chạy chậm lại. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L36</summary>

```text
HÌNH L36 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngoài ra, trong nọc của ngài còn chứa một hoạt chất đặc biệt tên là Ohannin giúp làm chậm nhịp tim và gây buồn ngủ li bì cho con mồi trước khi ngã gục.". Bố cục: Ở GIỮA một phân tử hình ngôi sao vàng óng ánh nhãn Ohannin đang gắn những chiếc gối bông nhỏ màu xanh dịu lên hình trái tim và đám mây buồn ngủ bay quanh chú chuột thí nghiệm hoạt hình.
```
</details>

<details><summary>L37</summary>

```text
HÌNH L37 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đằng sau vẻ mặt lạnh lùng tàn nhẫn của một băng đảng khét tiếng rừng xanh, hồ sơ mật tiết lộ một khía cạnh gia đình cực kỳ éo le và ấm áp khiến bất kỳ ai nghe xong cũng phải ngỡ ngàng!". Bố cục: Chia đôi tương phản: BÊN TRÁI khung cảnh hoàng gia ấm áp bên chiếc lò sưởi gỗ; BÊN PHẢI trang hồ sơ bí mật mở ra hình những chiếc lá khô xếp lớp giữa rừng tre. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L38</summary>

```text
HÌNH L38 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bạn có biết rằng trong hơn 3.000 loài rắn đang bò trườn trên Trái Đất này, hầu hết các bà mẹ rắn đều đẻ trứng xong vào hốc đá rồi... quay lưng bỏ đi biệt tăm không thèm ngoái lại nhìn mặt con hay không?". Bố cục: BÊN TRÁI các cô rắn thông thường đẻ vài quả trứng vào hốc đá rồi đeo kính râm kéo va-li đi du lịch bỏ lại ổ trứng trơ trọi giữa hang lạnh. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L39</summary>

```text
HÌNH L39 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Riêng Hoàng hậu của Bố Già Rừng Rậm lại phá bỏ hoàn toàn quy tắc vô tâm đó! Rắn Hổ Mang Chúa là loài rắn DUY NHẤT trên toàn thế giới biết tự tay gom lá khô, cành cây mục và mùn rừng để xây dựng một ngôi nhà hai tầng thực thụ cho đàn con sắp chào đời!". Bố cục: Cảnh đáng yêu ở GIỮA: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đội vương miện hoàng hậu nhỏ xíu màu hồng vàng, đeo mũ bảo hộ công trường màu vàng, đang chuẩn bị bản vẽ thiết kế ngôi nhà 2 tầng.
```
</details>

<details><summary>L40</summary>

```text
HÌNH L40 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cô rắn mẹ dùng phần thân trước cuộn tròn như chiếc xe ủi đất mini, cần mẫn hốt từng đống lá khô vun thành một gò đất cao vững chãi!". Bố cục: Ở GIỮA chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng dùng phần thân trước cuộn tròn như chiếc xe ủi đất mini, cần mẫn hốt từng đống lá khô và cành trúc vun thành gò đất cao vững chãi.
```
</details>

<details><summary>L41</summary>

```text
HÌNH L41 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tầng dưới là buồng ấp giữ từ 20-40 quả trứng trắng muốt, tận dụng hơi ấm tỏa ra tự nhiên từ quá trình phân hủy lá mục để giữ nhiệt ổn định suốt 60-90 ngày.". Bố cục: Mặt cắt kiến trúc hai tầng đẹp mắt của chiếc tổ lá ở GIỮA: tầng dưới ủ ấm 20-40 quả trứng trắng muốt có hơi ấm bốc lên từ lá mục màu cam dịu suốt 60-90 ngày.
```
</details>

<details><summary>L42</summary>

```text
HÌNH L42 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Còn tầng trên là một mái vòm sang trọng nơi bà mẹ cuộn mình nằm gác suốt 2-3 tháng trời, nhịn đói hoàn toàn để bảo vệ đàn trứng khỏi lũ cầy, kỳ đà hay lợn rừng háu ăn!". Bố cục: Trên tầng mái vòm sang trọng của tổ lá, chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng cuộn tròn nằm gác suốt 2-3 tháng, trừng mắt xua đuổi một chú kỳ đà và một chú lợn rừng tinh nghịch ở bên phải.
```
</details>

<details><summary>L43</summary>

```text
HÌNH L43 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Này cháu ơi, ngày xưa ông nghe kể bà mẹ rắn nằm canh tổ kỹ thế mà sao đúng lúc trứng sắp nở lại tự dưng bỏ nhà đi mất biệt vậy?". Bố cục: BÊN TRÁI là cụ già kể chuyện hoạt hình đeo kính tròn cầm gậy tre rừng chỉ về phía lùm lá chống gậy tre chỉ tay vào ngôi nhà lá bỏ trống vừa có vết vỏ trứng nứt nhẹ ở BÊN PHẢI. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L44</summary>

```text
HÌNH L44 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ông cụ hỏi trúng ngay cú bẻ lái bi hài nhất của tự nhiên đấy ạ! Ngay trước ngày những đứa con bé bỏng khẽ nứt vỏ chui ra khỏi tổ chỉ vài hôm, người mẹ vĩ đại ấy bỗng nhiên lặng lẽ trườn đi biệt tích vào rừng sâu!". Bố cục: Cảnh hài hước cảm động: BÊN TRÁI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng lặng lẽ xách túi hành lý nhỏ quay lưng bước vào rừng tre xanh mù sương; BÊN PHẢI trong ổ lá bắt đầu có vết nứt trên vỏ trứng trắng.
```
</details>

<details><summary>L45</summary>

```text
HÌNH L45 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tại sao lại bỏ đi ngay giờ phút thiêng liêng nhất? Lý do rất đơn giản nhưng nghe hơi phũ phàng: bởi vì bản năng Ophiophagus thích ăn thịt rắn khác trong người bà mẹ quá mạnh!". Bố cục: BONG BÓNG SUY NGHĨ hài hước của chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng ở GIỮA: trong bong bóng suy nghĩ hiện hình 30 chú rắn con vàng lục dễ thương bò ngoe nguẩy trông y hệt một bát mì phở tươi khổng lồ khiến mẹ rắn vã mồ hôi lắc đầu quay đi.
```
</details>

<details><summary>L46</summary>

```text
HÌNH L46 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu ở lại nhìn thấy 30 chú rắn con ngoe nguẩy giống hệt những sợi bún tươi ngon lành bò ra trước mặt, bà mẹ có thể... lỡ miệng nuốt sạch chính đàn con mình vừa nhịn đói 3 tháng để ấp! Đúng là tình mẫu tử đỉnh cao của thế giới ngầm: yêu con bằng cách... tự cách ly mình ra xa cái bếp!". Bố cục: Cảnh chốt chương hài hước ấm áp: BÊN TRÁI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đeo biển cấm vào bếp trước cái tổ ấm; BÊN PHẢI đàn rắn con đáng yêu vừa chui khỏi vỏ trứng vẫy đuôi chào mẹ từ xa.
```
</details>

<details><summary>L47</summary>

```text
HÌNH L47 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thống trị bầu trời tán lá thấp và nắm giữ liều nọc kinh hoàng như vậy, nhưng liệu đế chế của". Bố cục: Sân khấu đối đầu rừng xanh: BÊN TRÁI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng dựng cao đầu bành mang vàng rực; BÊN PHẢI là chú lửng mật hoạt hình đeo kính râm đen ngầu lòi đội nón phớt nhỏ từ Tập 1 khoanh tay cười khẩy cùng một chú cầy mangut nhỏ lanh lợi đứng cạnh.
```
</details>

<details><summary>L48</summary>

```text
HÌNH L48 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bố Già Rừng Rậm có đối thủ nào dám vác mặt tới đập bàn đòi nợ không? Câu trả lời là CÓ! Và không ai xa lạ, đó chính là anh bạn cũ từng mở màn Tập 1 của kênh chúng ta: gã Chí Phèo nặng 12kg mang tên Lửng Mật và người anh em họ hàng gần là Cầy Mangut!". Bố cục: Khoảnh khắc giao chiến hài hước: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng vươn cổ lao xuống táp vào lưng chú lửng mật hoạt hình đeo kính râm đen ngầu lòi đội nón phớt nhỏ từ Tập 1, nhưng lớp da lưng dày 6mm của chú lửng mật hoạt hình đeo kính râm đen ngầu lòi đội nón phớt nhỏ từ Tập 1 đàn hồi như chiếc áo giáp cao su làm nanh rắn nảy bật lên kèm tia lửa hoạt hình.
```
</details>

<details><summary>L49</summary>

```text
HÌNH L49 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy tưởng tượng cảnh tượng hài hước nhất rừng rậm khi hai kẻ liều mạng này giáp mặt nhau! Bố Già Rừng Rậm dựng thân bành mang oai phong lẫm liệt tung cú mổ sấm sét!". Bố cục: Trên sàn đấu rừng trúc: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng dựng thân bành mang đối đầu trực diện anh chàng Lửng Mật nhỏ bé nhưng lì lợm.
```
</details>

<details><summary>L50</summary>

```text
HÌNH L50 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng trớ trêu thay, lớp da cao su dày 6mm lỏng lẻo của Lửng Mật kết hợp với các thụ thể thần kinh biến dị chống nọc giúp gã bất cần đời kia miễn nhiễm cực cao với độc tố thần kinh!". Bố cục: Cú mổ sấm sét của chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng bật ngược lại trên lớp da cao su lỏng lẻo của Lửng Mật khiến cả hai tròn mắt.
```
</details>

<details><summary>L51</summary>

```text
HÌNH L51 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Kể cả khi bị dính một phát cắn trực diện khiến cơ thể ngấm độc, gã Chí Phèo chỉ việc lăn đùng ra... ngủ một giấc ngon lành khoảng 2 tiếng đồng hồ để gan giải độc xong xuôi, rồi bật dậy ung dung tiếp tục nhai nốt bữa tiệc rắn đang dở!". Bố cục: Cảnh kinh điển từ Tập 1: BÊN TRÁI chú lửng mật hoạt hình đeo kính râm đen ngầu lòi đội nón phớt nhỏ từ Tập 1 nằm lăn ra ngáy khò khò với cái đồng hồ báo thức 2 tiếng trên bụng; BÊN PHẢI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng giương mắt ngơ ngác không tin nổi vào mắt mình.
```
</details>

<details><summary>L52</summary>

```text
HÌNH L52 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Gặp phải khách hàng cù nhầy kiểu đó, ngay cả vị vua rắn dài 5m cũng chỉ biết lắc đầu ngao ngán mà rút lui cho lành!". Bố cục: BÊN PHẢI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng dài 5m đeo ba lô lắc đầu ngao ngán quay bước bỏ đi nhẹ nhàng, nhường lại phần đĩa bữa tối cho chú lửng mật hoạt hình đeo kính râm đen ngầu lòi đội nón phớt nhỏ từ Tập 1 đang ngáp ngủ thức dậy ở BÊN TRÁI.
```
</details>

<details><summary>L53</summary>

```text
HÌNH L53 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ủa thế bình thường ông trùm này hung dữ lắm hả bác, gặp người đi rừng chắc ngài lao ra rượt đuổi chạy không kịp mất dép luôn nhỉ?". Bố cục: BÊN TRÁI là chú nhân vật hoạt hình ngơ ngác đội nón lá tròn gãi đầu tò mò giả vờ ôm tim chạy thục mạng bay dép; BÊN PHẢI là tưởng tượng hài hước về một con rắn hoạt hình to tướng rượt theo sau. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L54</summary>

```text
HÌNH L54 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thêm một hiểu lầm to đùng nữa của phim ảnh đấy bạn ơi! Dù mang danh là hung thần nhưng thực chất tính cách của Bố Già Rừng Rậm cực kỳ... hướng nội và ngại giao tiếp!". Bố cục: Cảnh hài hước ở GIỮA: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đeo cặp kính cận, ngồi đọc sách hướng nội bên tách trà hoa cúc trên chiếc ghế bành đỏ, tỏ vẻ cực kỳ ngại giao tiếp.
```
</details>

<details><summary>L55</summary>

```text
HÌNH L55 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi cảm nhận thấy bước chân người rung chuyển từ xa truyền qua xương hàm dưới siêu nhạy, 90% thời gian là ngài sẽ lẳng lặng chuồn lẹ vào bụi rậm trốn cho đỡ phiền phức!". Bố cục: Cảnh khoa học bẻ lái: BÊN TRÁI một người đi rừng dậm chân nhẹ tạo sóng rung động xanh truyền dọc mặt đất; BÊN PHẢI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng áp xương hàm dưới nghe rung rồi chuồn lẹ vào lùm cây rậm.
```
</details>

<details><summary>L56</summary>

```text
HÌNH L56 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngài chỉ dựng thân bành mang và gầm gừ bằng tiếng khè trầm đục như tiếng chó gầm khi bị dồn vào đường cùng không còn lối thoát mà thôi! Giống hệt một ông trùm thực thụ, ngài không bao giờ lãng phí lượng nọc quý giá để cắn bừa những sinh vật to xác không ăn được như con người chúng ta!". Bố cục: Ở GIỮA chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng bị dồn vào góc vách đá hẹp, đành dựng thân bành mang phát sóng âm gầm gừ trầm đục hình loa phóng thanh để cảnh cáo nhẹ mà không cắn bừa.
```
</details>

<details><summary>L57</summary>

```text
HÌNH L57 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhiều khán giả từng thắc mắc rằng một loài rắn mang nọc độc nguy hiểm như vậy sao các nhà khoa học vẫn ngày đêm cứu hộ và bảo vệ nó trong Sách Đỏ?". Bố cục: Cảnh rừng xanh yên bình: ở GIỮA chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đội thêm chiếc mũ cảnh sát trưởng vàng đồng đứng gác trên ngã ba đường mòn rừng, chặn đường không cho bầy rắn nhỏ tràn ra ruộng lúa làng quê.
```
</details>

<details><summary>L58</summary>

```text
HÌNH L58 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sự thật sinh thái học trả lời câu hỏi đó vô cùng thuyết phục: chính nhờ thực đơn chuyên ăn rắn khác, Bố Già Rừng Rậm đóng vai trò như một vị cảnh sát trưởng thầm lặng". Bố cục: Chia đôi cảnh: BÊN TRÁI một cánh đồng lúa yên bình có hàng rào cảnh sát trưởng bảo vệ; BÊN PHẢI minh họa đám rắn nhỏ tràn xuống ruộng nếu thiếu sự cân bằng tự nhiên. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L59</summary>

```text
HÌNH L59 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "điều tiết số lượng các loài rắn độc nhỏ hơn như rắn hổ mang thường hay cạp nia vốn thường xuyên bò vào khu dân cư gây nguy hiểm cho bà con nông dân! Không có vị ông trùm này kiểm soát, đám rắn độc nhỏ sẽ bùng nổ mất kiểm soát khắp các đồng ruộng!". Bố cục: Bản đồ ruộng đồng và làng mạc yên bình nhờ chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đeo huy hiệu cảnh sát trưởng tuần tra xua đuổi rắn độc nhỏ.
```
</details>

<details><summary>L60</summary>

```text
HÌNH L60 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa hết, hoạt chất Ohannin quý giá chiết xuất từ nọc rắn hổ mang chúa còn đang được giới y học nghiên cứu làm thuốc giảm đau thần kinh mạnh gấp nhiều lần các loại thuốc thông thường mà không gây nghiện!". Bố cục: BÊN TRÁI là ống nghiệm thủy tinh chứa tinh thể Ohannin vàng lấp lánh; BÊN PHẢI là nhà khoa học hoạt hình giơ ngón tay cái trước viên thuốc giảm đau thế hệ mới an toàn không gây nghiện. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L61</summary>

```text
HÌNH L61 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vậy là hồ sơ đế chế của Bố Già Rừng Rậm đã khép lại với một cái kết đầy bất ngờ: bên dưới chiếc áo choàng đáng sợ dài 5,5m là một kiến trúc sư xây tổ mẫu mực và người gác đền thầm lặng cho sự cân bằng của rừng già Đông Nam Á!". Bố cục: Khung tổng kết trang trọng: ở GIỮA chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đóng cuốn sổ hồ sơ da sáp đỏ lại, một tay đặt lên tổ lá hai tầng ấm áp, nở nụ cười điềm tĩnh uy nghiêm.
```
</details>

<details><summary>L62</summary>

```text
HÌNH L62 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu vô tình chạm mặt ngài ngoài thiên nhiên, đừng hoảng loạn tấn công, hãy lùi lại giữ khoảng cách an toàn để cả hai bên cùng bình an!". Bố cục: BÊN TRÁI người đi bộ đường rừng giơ tay chào lịch sự và đi lùi giữ khoảng cách an toàn; BÊN PHẢI chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng khẽ cúi vương miện gật đầu rồi trườn đi vào rừng sâu.
```
</details>

<details><summary>L63</summary>

```text
HÌNH L63 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và bạn nghĩ sao: giữa vai trò ông trùm ăn thịt đồng loại hay người mẹ nhịn đói 2 tháng xây nhà hai tầng, điều gì ở loài rắn này làm bạn kinh ngạc nhất? Hãy bình luận ngay bên dưới nhé!". Bố cục: Biển báo cảnh báo lịch sự giữa rừng Đông Nam Á: người đi bộ nhẹ nhàng lùi lại giữ khoảng cách an toàn với chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đang mỉm cười.
```
</details>

<details><summary>L64</summary>

```text
HÌNH L64 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã, trước khi rời khỏi khu rừng già này, hãy nhìn xuống đầm lầy nước mặn tăm tối phía xa kia!". Bố cục: Cảnh teaser Tập 52 cực kỳ bí ẩn: giữa đầm lầy nước mặn sương mù tối thẫm xuất hiện một BÓNG ĐEN KHỔNG LỒ dài hơn 6 mét giống tàu ngầm có sống lưng gai góc nổi lên mặt nước kèm dấu hỏi chấm vàng rực. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L65</summary>

```text
HÌNH L65 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Một bóng đen khổng lồ dài hơn 6m với bộ hàm bọc thép đang từ từ nổi lên mặt nước như chiếc tàu ngầm bọc sắt! Kẻ bí ẩn của tập 52 sở hữu cú táp mạnh nhất từng được máy đo lực ghi nhận trong thế giới động vật còn sống, mạnh gấp nhiều lần sư tử!". Bố cục: Cảnh teaser Tập 52 cực kỳ bí ẩn: dưới đầm lầy tối đen nổi lên BÓNG ĐEN dài hơn 6m bọc giáp gai nhọn kèm hàm răng khổng lồ và dấu hỏi vàng. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L66</summary>

```text
HÌNH L66 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng điểm yếu chí mạng của gã quái vật đầm lầy ấy lại buồn cười đến mức... chỉ một cuộn băng keo bán ngoài tiệm tạp hóa cũng đủ khóa chặt bộ hàm tử thần đó lại không mở ra nổi!". Bố cục: Cảnh teaser hài hước Tập 52: chiếc BÓNG ĐEN HÀM KHỦNG có bộ răng lởm chởm bị một cuộn băng keo màu xám bạc quấn đúng một vòng ở đầu mõm làm hai mắt đen ngơ ngác chớp chớp kèm dấu hỏi chấm lớn ở giữa. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>L67</summary>

```text
HÌNH L67 (16:9 ngang, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bạn đoán xem bóng đen khổng lồ kỳ quặc ấy là loài sinh vật nào? Hãy viết tên dự đoán của bạn vào phần bình luận để chờ màn giải mã kỹ thuật tập sau nhé!". Bố cục: Cuộn băng keo bạc nhỏ xíu nằm cạnh bóng đen hàm tử thần Tập 52 dưới đầm lầy kèm dấu hỏi lớn mời bình luận. KHÔNG có chú rắn hổ mang chúa đội vương miện trong cảnh này.
```
</details>

<details><summary>S01</summary>

```text
HÌNH S01 (DỌC 9:16, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Trong thế giới ngầm rừng xanh, Rắn Hổ Mang Chúa chính là Bố Già Rừng Rậm chuyên ăn thịt các băng đảng rắn khác, kể cả rắn độc!". Bố cục: Cảnh mở đầu ấn tượng: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng dựng thân oai nghiêm giữa rừng tre mặc áo choàng đỏ, dùng đũa vàng gắp một chú rắn xanh mắt tròn ngơ ngác trên đĩa sứ trắng.
```
</details>

<details><summary>S02</summary>

```text
HÌNH S02 (DỌC 9:16, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Là loài rắn độc dài nhất hành tinh lên tới 5,5m,". Bố cục: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đứng thẳng tắp bên thước đo 5,5m với biểu tượng vương miện sáng chói trên đỉnh đầu.
```
</details>

<details><summary>S03</summary>

```text
HÌNH S03 (DỌC 9:16, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "ngài còn có tuyệt chiêu dựng đứng 1/3 thân người lên cao tới 1,8m để nhìn thẳng vào mắt đối thủ!". Bố cục: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng dựng đứng 1/3 thân lên cao 1,8m nhìn ngang thẳng mắt với một chú thám hiểm đội nón đang tròn mắt đứng hình.
```
</details>

<details><summary>S04</summary>

```text
HÌNH S04 (DỌC 9:16, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Tên khoa học của ngài có nghĩa đen là Kẻ Ăn Thịt Rắn:". Bố cục: Cuộn giấy cổ hiện biểu tượng thực đơn hoàng gia vẽ hàng loạt rắn độc nhỏ đang bỏ chạy tán loạn.
```
</details>

<details><summary>S05</summary>

```text
HÌNH S05 (DỌC 9:16, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "chạm mặt hổ mang thường hay cạp nia là ngài ngoạm gáy nuốt chửng gọn gàng như húp mì sợi!". Bố cục: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng há miệng húp gọn sợi mì hóa trang thành rắn hổ mang thường giống húp tô phở, phong cách hoạt hình thiếu nhi vui nhộn, tuyệt đối không bạo lực.
```
</details>

<details><summary>S06</summary>

```text
HÌNH S06 (DỌC 9:16, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Chỉ một cú cắn, ngài bơm tới 500mg nọc độc đủ sức hạ gục 20 người trưởng thành!". Bố cục: Ống đong thủy tinh đầy 500mg nọc vàng hổ phách lấp lánh cùng biểu tượng cảnh báo đỏ nguy hiểm.
```
</details>

<details><summary>S07</summary>

```text
HÌNH S07 (DỌC 9:16, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Ấy vậy mà bà mẹ của đế chế này lại là loài rắn duy nhất trên thế giới biết tự vun lá khô xây tổ hai tầng ấm áp". Bố cục: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đội mũ bảo hộ công trường màu vàng chăm chỉ hốt lá khô và cành cây vun thành chiếc tổ 2 tầng ấm áp.
```
</details>

<details><summary>S08</summary>

```text
HÌNH S08 (DỌC 9:16, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "để ấp 40 quả trứng suốt 2 tháng!". Bố cục: Mặt cắt chiếc tổ 2 tầng: tầng dưới có 40 quả trứng trắng tỏa nhiệt cam ấm, tầng trên chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng nằm gác suốt 2 tháng.
```
</details>

<details><summary>S09</summary>

```text
HÌNH S09 (DỌC 9:16, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Và đúng lúc trứng sắp nở, bà mẹ âm thầm bỏ đi vào rừng sâu...". Bố cục: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng đeo ba lô nhỏ lặng lẽ rón rén trườn vào rừng sương mù phía trái, ngoái lại nhìn ổ trứng đang khẽ nứt ở góc phải.
```
</details>

<details><summary>S10</summary>

```text
HÌNH S10 (DỌC 9:16, phong cách Hồ Sơ Đế Chế Rừng Già nét mực khắc vàng kim (Imperial Syndicate Ink & Gold) và nhân vật chú rắn hổ mang chúa đội vương miện vàng tí hon mặc áo choàng đỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "chỉ để tránh lỡ miệng ăn nhầm chính đàn con mới nở của mình!". Bố cục: Bong bóng suy nghĩ hài hước của chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng: 30 chú rắn con bé xíu ngoe nguẩy trông y hệt bát mì tươi khiến mẹ rắn vã mồ hôi lắc đầu quay bước, khép lại câu chuyện trọn vẹn.
```
</details>

<details><summary>_first_long</summary>

```text
Tạo hình ảnh (cảnh 1/67 của video YouTube về Rắn Hổ Mang Chúa). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Hồ Sơ Đế Chế Rừng Già & Tranh Khắc Mực Vàng Kim (Imperial Syndicate Ink & Gold Botanical Engraving): nét mực đen sắc nét, mảng màu đỏ nhung ruby, vàng kim vương miện, hổ phách và xanh lục bảo rừng rậm cổ điển; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng. Nhân vật phụ cố định: bé con hoạt hình ngây thơ đội mũ khám phá rừng tròn mắt ngạc nhiên chỉ tay; chú nhân vật hoạt hình ngơ ngác đội nón lá tròn gãi đầu tò mò; cô trợ lý phòng độc chất mặc áo khoác phòng thí nghiệm cầm bảng đo dữ liệu; cụ già kể chuyện hoạt hình đeo kính tròn cầm gậy tre rừng chỉ về phía lùm lá; chú lửng mật hoạt hình đeo kính râm đen ngầu lòi đội nón phớt nhỏ từ Tập 1. 
```
</details>

<details><summary>_first_shorts</summary>

```text
Tạo hình ảnh (cảnh 1/10 của video YouTube Shorts về Rắn Hổ Mang Chúa). QUY CHUẨN CHUNG cho mọi cảnh: tỉ lệ DỌC 9:16; phong cách Hồ Sơ Đế Chế Rừng Già & Tranh Khắc Mực Vàng Kim (Imperial Syndicate Ink & Gold Botanical Engraving): nét mực đen sắc nét, mảng màu đỏ nhung ruby, vàng kim vương miện, hổ phách và xanh lục bảo rừng rậm cổ điển; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú rắn hổ mang chúa Ophiophagus hoạt hình uy nghi mang chiếc áo choàng nhung đỏ nhỏ có cổ áo mạ vàng và đội vương miện vàng tí hon trên đầu bành rộng. Nhân vật phụ: bé con hoạt hình ngây thơ đội mũ khám phá rừng tròn mắt ngạc nhiên chỉ tay; chú nhân vật hoạt hình ngơ ngác đội nón lá tròn gãi đầu tò mò; cô trợ lý phòng độc chất mặc áo khoác phòng thí nghiệm cầm bảng đo dữ liệu; cụ già kể chuyện hoạt hình đeo kính tròn cầm gậy tre rừng chỉ về phía lùm lá; chú lửng mật hoạt hình đeo kính râm đen ngầu lòi đội nón phớt nhỏ từ Tập 1. 
```
</details>

## 7. SEO

- **title:** Rắn Hổ Mang Chúa: Chuyên Ăn Rắn Độc & Xây Nhà Hai Tầng?! | Tập 51
- **hook_paragraph:** Rắn Hổ Mang Chúa dài tới 5,5m, dựng thẳng 1/3 thân nhìn ngang mắt người và chuyên đi săn ăn thịt chính các loài rắn độc khác! Đằng sau liều nọc 500mg hạ 20 người lại là loài rắn DUY NHẤT trên Trái Đất biết gom lá xây tổ 2 tầng ấp trứng suốt 2 tháng — rồi âm thầm bỏ đi trước lúc con nở vì lý do dở khóc dở cười!
- **question:** Giữa cú dựng thân cao 1,8m nhìn thẳng mắt người và chuyện bà mẹ bỏ tổ để khỏi ăn nhầm con, sự thật nào về Rắn Hổ Mang Chúa khiến bạn bất ngờ nhất? Và bạn đoán bóng đen Tập 52 bị băng keo khóa miệng là ai?
- **next_teaser:** Tập 52: Quái vật đầm lầy dài 6m sở hữu lực cắn mạnh nhất hành tinh... nhưng chỉ một cuộn băng keo lại khóa chặt được miệng nó!
- **shorts_title:** Loài rắn chuyên ĂN THỊT RẮN ĐỘC & tự xây nhà 2 tầng?! 🐍👑 #độngvật #rắnhổmangchúa
- **shorts_desc:** Rắn Hổ Mang Chúa dài 5,5m không chỉ đứng cao 1,8m và mang 500mg nọc độc, mà còn là loài rắn duy nhất biết gom lá xây tổ hai tầng rồi lặng lẽ bỏ đi trước lúc trứng nở!
- **bullets:** Dựng đứng 1/3 cơ thể cao tới 1,8m nhìn thẳng mặt người trưởng thành · Tên khoa học Ophiophagus nghĩa đen là Kẻ Ăn Thịt Rắn — thực đơn chính là rắn độc · Bơm 200-500mg nọc khô mỗi cú cắn (tối đa 1.000mg), giải mã huyền thoại hạ gục voi · Loài rắn duy nhất tự vun lá xây tổ 2 tầng ấp 20-40 trứng suốt 60-90 ngày · Cuộc đụng độ bất ngờ với khắc tinh Lửng Mật (Tập 1) miễn nhiễm nọc thần kinh
- **tags:** rắn hổ mang chúa, ran ho mang chua, king cobra, rắn ăn thịt rắn, rắn hổ chúa, động vật kỳ lạ, vẽ chuyện hoang dã, khoa học động vật, thế giới động vật, tập 51

## 8. Lệnh tái tạo tập này (theo thứ tự)

```bash
python src/episode/pipeline.py check  projects/tap-51-ran-ho-mang-chua
python src/episode/pipeline.py tts    projects/tap-51-ran-ho-mang-chua     # chạy nền; part đã có trong audio/vs/ được giữ
python src/episode/pipeline.py align  projects/tap-51-ran-ho-mang-chua     # match >= 0.9 mỗi chương
python src/episode/pipeline.py spec   projects/tap-51-ran-ho-mang-chua     # phải in 'spec OK'
python scripts/audit_beats.py projects/tap-51-ran-ho-mang-chua              # Image reuse: {} ; mọi hold 3-15s
python src/episode/pipeline.py render projects/tap-51-ran-ho-mang-chua --force
python scripts/beat_sheet.py projects/tap-51-ran-ho-mang-chua               # xem renders/beat_audit/sceneXX.jpg
python scripts/hum_probe.py projects/tap-51-ran-ho-mang-chua/audio/shorts.wav projects/tap-51-ran-ho-mang-chua/renders/tap-51-ran-ho-mang-chua_shorts.mp4
python src/episode/pipeline.py qa     projects/tap-51-ran-ho-mang-chua
python src/episode/pipeline.py seo    projects/tap-51-ran-ho-mang-chua
python src/episode/episode_doc.py     projects/tap-51-ran-ho-mang-chua
```
