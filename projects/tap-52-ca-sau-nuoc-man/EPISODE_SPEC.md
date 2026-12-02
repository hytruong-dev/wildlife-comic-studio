# TẬP 52 — CÁ SẤU NƯỚC MẶN · TÀI LIỆU SẢN XUẤT ĐẦY ĐỦ (`tap-52-ca-sau-nuoc-man`)

> Tài liệu sinh tự động từ dữ liệu thật của tập bằng `python src/episode/episode_doc.py projects/tap-52-ca-sau-nuoc-man`.
> Dùng nó làm **khuôn mẫu đối chiếu** khi làm lại/làm tập mới: mỗi câu thoại ↔ 1 hình ↔ 1 prompt ↔ sticker chỉ đúng chi tiết.
> Quy trình chuẩn: `.agents/skills/core/episode-production/SKILL.md` · Hướng dẫn tổng: `docs/QUY_TRINH_SAN_XUAT_TAP_CHUAN.md`.

> **Format kể chuyện:** `F2` · **Persona giọng:** `ky_su_vu_khi` (`docs/strategy/FORMAT_KE_CHUYEN.md`, `docs/HE_THONG_GIONG_DOC_DA_PHONG_CACH.md`).

## 1. Tổng quan & kết quả

| Mục | Giá trị |
|---|---|
| Con vật | Cá Sấu Nước Mặn |
| Tiêu đề YouTube | Cá Sấu Nước Mặn: Cắn 3.700 PSI Nhưng Thua Cuộn Băng Keo?! \| Tập 52 |
| Video dài | `renders/tap-52-ca-sau-nuoc-man_long.mp4` — 9:10.7 (550.7s) |
| Shorts | `renders/tap-52-ca-sau-nuoc-man_shorts.mp4` — 0:41.9 (41.9s) |
| Thumbnail | `renders/tap-52-ca-sau-nuoc-man_thumbnail.jpg` |
| Số hình | dài 54 beat / 40 ảnh riêng; Shorts 9 beat |
| Giọng | VoiceStudio OmniVoice, clone `assets/voice_refs/adam_funny_ep1.wav`, speed 1.05, steps 32, **tempo dài 1.12**, Shorts tempo tự tính (≥ 1.1) |
| Thời lượng tối thiểu video dài | 08:30.0 (TASTE-61) |

## 2. Nhân vật & quy chuẩn hình

Prompt mở đầu chat Gemini (quy chuẩn chung + nhân vật cố định) đã dùng thật:

```text
Tạo hình ảnh (cảnh 1/40 của video YouTube về Cá Sấu Nước Mặn). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Bản Vẽ Cơ Khí Đầm Lầy Đen-Vàng & Khung Giáp Thủy Lực Bọc Thép (Armored Hydraulic Swamp Blueprint): nét mực kỹ thuật sắc nét kết hợp lớp vảy giáp xanh rêu đậm, các chỉ số áp lực màu vàng cam công nghiệp, lò xo thủy lực và bu-lông thép; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng. Nhân vật phụ cố định: cô phát thanh viên phòng đo áp lực cầm micro bảng kiểm định vàng; chú nhân vật hoạt hình ngơ ngác đội nón bảo hộ gãi đầu tròn mắt nhìn; gã khổng lồ cá sấu hoạt hình đeo băng đô đỏ chuẩn bị xoay tròn giữa hồ nước; cô trợ lý kỹ sư cầm kính lúp soi chấm cảm biến đen trên bản vẽ. 
```

Prompt các hình sau theo mẫu: `HÌNH Lxx (16:9 ngang, cùng quy chuẩn comic 2D whiteboard và cùng nhân vật …; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "<câu>". Bố cục: <TRÁI/GIỮA/PHẢI, ai làm gì, biểu cảm, đạo cụ hình ảnh hóa con số>`

## 3. Lời đọc đưa vào VoiceStudio (nguyên văn, có tag cảm xúc)

Tag chỉ dành cho giọng đọc, **không bao giờ hiện trên phụ đề** (pipeline tự bỏ). Số đọc bằng chữ, phụ đề hiện số qua `display_fix`.

### scene01 — QUÁI THÚ ĐẦM LẦY DÀI 6 MÉT
*Thẻ chương:* ÁP LỰC RĂNG TẬP TRUNG 350.000 PSI

*Badge:* `HỒ SƠ VŨ KHÍ` · *mood mặc định:* `hao_hung`

**Part 0** → `audio/vs/scene01_p0.wav` (297 ký tự) · mood `hao_hung`

```text
Chào mừng cả đội kỹ thuật quay lại phòng giải mã vũ khí sinh học cấp độ tối mật! [surprise-oh] Hôm nay trên bàn thử nghiệm chịu lực của chúng ta không phải cỗ máy thủy lực bằng thép đúc, mà là một bản thiết kế cổ đại đã tồn tại suốt hai trăm triệu năm mà chẳng cần nâng cấp lấy một con ốc vít nào!
```
**Part 1** → `audio/vs/scene01_p1.wav` (238 ký tự) · mood `hao_hung`

```text
Hãy nhìn ra đầm lầy nước lợ mù sương đằng kia: loài bò sát lớn nhất còn sống trên Trái Đất đang từ từ trồi lên mặt nước. Kỹ sư chúng tôi gọi nó là Cỗ Máy Hàm Sắt, còn dân gian gọi bằng cái tên nghe đã thấy lạnh sống lưng: Cá Sấu Nước Mặn!
```
**Part 2** → `audio/vs/scene01_p2.wav` (223 ký tự) · mood `tram_bi_an`

```text
Các đồng nghiệp có tin một sinh vật nặng hơn một tấn và dài tới sáu mét, cá biệt có con chạm ngưỡng bảy mét, lại chỉ dùng đúng hai khối cơ sau gáy để tạo ra cú ép mạnh nhất từng đo được trong toàn bộ giới động vật còn sống?
```
**Part 3** → `audio/vs/scene01_p3.wav` (217 ký tự) · mood `tram_bi_an`

```text
Năm hai ngàn không trăm mười hai, tiến sĩ Ê-ríc-sơn cùng đội ngũ kỹ sư sinh cơ học đã thực hiện một bài kiểm tra cực kỳ thót tim: đặt máy đo lực bọc thép thẳng vào miệng toàn bộ hai mươi ba loài cá sấu trên hành tinh!
```
**Part 4** → `audio/vs/scene01_p4.wav` (106 ký tự) · 🎭 cameo `phat_thanh_vien`

```text
Tin khẩn từ phòng đo áp lực: kim đồng hồ vừa vọt kịch trần phá vỡ mọi kỷ lục lịch sử loài bò sát còn sống!
```
**Part 5** → `audio/vs/scene01_p5.wav` (245 ký tự) · mood `don_dap`

```text
[surprise-wa] Kết quả khiến cả đội kỹ thuật muốn đánh rơi luôn kẹp hồ sơ xuống sàn! Một con Cá Sấu Nước Mặn dài năm phẩy hai mét đã tạo ra lực đóng hàm đạt mức kinh hoàng: ba ngàn bảy trăm PSI, tương đương mười sáu ngàn bốn trăm sáu mươi Newton!
```
**Part 6** → `audio/vs/scene01_p6.wav` (326 ký tự) · mood `don_dap`

```text
Để dễ hình dung con số điên rồ này: lực cắn của con người chúng ta chỉ quanh quẩn một trăm năm mươi đến hai trăm PSI, sư tử và hổ dũng mãnh đạt khoảng một ngàn PSI, còn gã cục súc Hà Mã ở Tập mười hai cũng mới nhích tới một ngàn tám trăm PSI. Nghĩa là Cỗ Máy Hàm Sắt ép mạnh gấp đôi sư tử và gần hai mươi lần lực nhai của bạn!
```
**Part 7** → `audio/vs/scene01_p7.wav` (215 ký tự) · mood `don_dap`

```text
Đỉnh cao hơn nữa là tại ngay mũi nhọn của từng chiếc răng nanh hình nón, áp lực tập trung vọt lên tới ba trăm năm mươi ngàn PSI, đủ sức đâm thủng cả mai rùa đá dày cộp hay bẻ gập vỏ thùng phuy sắt như bẻ bánh tráng!
```

### scene02 — ĐIỂM YẾU TỪ MỘT CUỘN BĂNG KEO
*Thẻ chương:* MẠNH NHẤT KHI CẮN NHƯNG YẾU KHI HÁ

*Badge:* `CƠ CHẾ NẠP ĐẠN` · *mood mặc định:* `nghiem_trang_gia`

**Part 0** → `audio/vs/scene02_p0.wav` (290 ký tự) · mood `nghiem_trang_gia`

```text
Nghe xong thông số ba ngàn bảy trăm PSI chắc ai cũng nghĩ bộ hàm của Cỗ Máy Hàm Sắt là thứ vũ khí hoàn hảo không tì vết, hễ gặp ngoài thực địa là hết đường chạy đúng không? Khoan đã đội kỹ thuật ơi! Bây giờ hãy mở nắp ca-pô hộp sọ của nó ra để soi kỹ sơ đồ phân bố dây cáp cơ bắp bên trong!
```
**Part 1** → `audio/vs/scene02_p1.wav` (271 ký tự) · mood `nghiem_trang_gia`

```text
Đây chính là cú lỗi thiết kế buồn cười nhất lịch sử chế tạo vũ khí của tự nhiên! Nếu chỉ nhìn vẻ ngoài hầm hố với lớp vảy sừng dày đặc như thép tấm trên lưng, chẳng ai ngờ một chi tiết cơ học đơn giản bên dưới cổ họng lại là điểm yếu chí mạng khiến cả đội kỹ sư bật cười!
```
**Part 2** → `audio/vs/scene02_p2.wav` (347 ký tự) · mood `bi_hai`

```text
Để đạt được lực ép hủy diệt kia, nhà thiết kế tạo hóa đã dồn tới tám mươi phần trăm đến chín mươi phần trăm ngân sách cơ bắp vào nhóm cơ khép hàm khổng lồ phình to hai bên mang tai! Nhìn từ trên xuống, đầu con cá sấu giống hệt hai khối động cơ tăng áp kẹp sát cạnh nhau chỉ có đúng một nhiệm vụ duy nhất: SẬP XUỐNG thật mạnh! Vậy còn phần cơ để...
```
**Part 3** → `audio/vs/scene02_p3.wav` (181 ký tự) · mood `bi_hai`

```text
MỞ HÀM LÊN thì sao? [laughter] Trời đất ơi, tạo hóa dường như quên lắp luôn bộ kích nâng! Nhóm cơ mở hàm của con quái vật sáu mét này mỏng dính, bé xíu và yếu xìu một cách thảm hại!
```
**Part 4** → `audio/vs/scene02_p4.wav` (107 ký tự) · 🎭 cameo `chu_ngo_ngac`

```text
Ủa anh kỹ sư ơi, yếu tới mức nào ạ? Chẳng lẽ một người tay không cũng đè được mồm con cá sấu nặng cả tấn à?
```
**Part 5** → `audio/vs/scene02_p5.wav` (228 ký tự) · mood `bi_hai`

```text
[laughter] Đúng chuẩn không sai một ly nào luôn anh bạn ngơ ngác ơi! Chính vì động cơ mở hàm quá yếu ớt, một người trưởng thành hoàn toàn có thể dùng hai bàn tay giữ chặt mõm của Cỗ Máy Hàm Sắt không cho nó há miệng ra được nữa!
```
**Part 6** → `audio/vs/scene02_p6.wav` (322 ký tự) · mood `bi_hai`

```text
Thậm chí, các nhân viên cứu hộ bò sát chuyên nghiệp trên thực tế chỉ cần quấn quanh đầu mõm nó bằng đúng một cuộn băng keo bạc loại bán ngoài tiệm tạp hóa, hoặc vài sợi dây thun bản to! Vậy là cỗ máy sở hữu lực cắn mạnh nhất hành tinh lập tức biến thành... một khúc gỗ có vảy nằm chớp mắt ngoan ngoãn chờ đưa đi khám bệnh!
```
**Part 7** → `audio/vs/scene02_p7.wav` (159 ký tự) · mood `bi_hai`

```text
[sigh] Đúng là nghịch lý trớ trêu bậc nhất kỹ thuật cơ khí: đóng cửa sắt bằng búa tạ ba ngàn bảy trăm PSI, nhưng khóa chốt bên ngoài chỉ cần một mẩu băng dính!
```
**Part 8** → `audio/vs/scene02_p8.wav` (349 ký tự) · mood `hao_hung`

```text
Không chỉ có lỗi thiết kế ở khớp hàm, lớp vỏ giáp sần sùi trên lưng của Cỗ Máy Hàm Sắt cũng ẩn chứa một công nghệ tản nhiệt mặt trời cực kỳ độc đáo! Hàng trăm tấm xương cứng dưới da lưng đóng vai trò như những tấm pin năng lượng mặt trời mini hấp thụ ánh nắng sáng sớm, bơm thẳng nhiệt lượng vào dòng máu để khởi động động cơ máu lạnh đang ngủ đông!
```
**Part 9** → `audio/vs/scene02_p9.wav` (245 ký tự) · mood `hao_hung`

```text
Thậm chí ngay cả chuyện sinh nở của bầy con cũng được quyết định hoàn toàn bằng... nhiệt kế trong tổ bùn: nếu nhiệt độ ổ trứng quanh mức ba mươi hai độ C sẽ nở ra toàn chiến binh đực, còn ấm hơn hay mát hơn một chút lại cho ra toàn tiểu thư cái!
```

### scene03 — XOAY TRÒN 360° VÌ RĂNG KHÔNG BIẾT NHAI
*Thẻ chương:* ĐỘNG LỰC HỌC XOAY TRÒN TRONG NƯỚC

*Badge:* `THỰC CHIẾN 360` · *mood mặc định:* `don_dap`

**Part 0** → `audio/vs/scene03_p0.wav` (156 ký tự) · mood `hao_hung`

```text
Giờ đội kỹ thuật hãy kiểm tra sang hệ thống răng miệng của Cỗ Máy Hàm Sắt xem tại sao nó cắn mạnh như máy ép thủy lực mà lại... không bao giờ biết nhai cơm!
```
**Part 1** → `audio/vs/scene03_p1.wav` (333 ký tự) · mood `hao_hung`

```text
Nếu bạn soi đèn pin vào hàng răng lởm chởm của cá sấu, bạn sẽ phát hiện một sự thật ngỡ ngàng: toàn bộ hàng chục chiếc răng của nó đều có hình nón tròn nhọn hoắt giống y hệt những chiếc đinh sắt đóng cọc, hoàn toàn không có răng hàm phẳng để nghiền nát thức ăn như bò, cũng chẳng có răng sắc dẹt kiểu lưỡi cưa để cắt thịt như cá mập!
```
**Part 2** → `audio/vs/scene03_p2.wav` (294 ký tự) · mood `don_dap`

```text
Hàm răng hình nón chỉ giỏi đúng một việc: ghim chặt con mồi không cho trượt thoát! Vậy khi tóm được con mồi to nặng hàng trăm ký ngoài bờ sông, không nhai được thì nó nuốt kiểu gì? Hãy lùi ra xa năm mét để chứng kiến chế độ thực chiến đáng sợ nhất mang tên: Cú Xoay Tử Thần ba trăm sáu mươi độ!
```
**Part 3** → `audio/vs/scene03_p3.wav` (118 ký tự) · 🎭 cameo `ga_khong_lo`

```text
Gừ... Mồi to quá nuốt không trôi thì ta biến cả cái thân một tấn này thành mũi khoan máy giặt quay tay luôn cho nhanh!
```
**Part 4** → `audio/vs/scene03_p4.wav` (286 ký tự) · mood `don_dap`

```text
[surprise-oh] Chuẩn xác từng mi-li-mét vật lý luôn đấy gã khổng lồ ơi! Khi hàm răng đã khóa chặt vào mục tiêu, Cỗ Máy Hàm Sắt thu bốn chân sát vào sườn, quất mạnh chiếc đuôi dài đầy cơ bắp để làm trục xoay và bắt đầu cuộn tròn toàn bộ cơ thể sáu mét quanh trục dọc với tốc độ chóng mặt!
```
**Part 5** → `audio/vs/scene03_p5.wav` (254 ký tự) · mood `don_dap`

```text
Nhờ lực mô-men xoắn cực đại tạo ra từ khối lượng thân thể khổng lồ cộng với lực đẩy thủy động lực dưới nước, cú xoay ba trăm sáu mươi độ biến con cá sấu thành một chiếc máy vặn đinh khổng lồ dễ dàng tách từng phần thức ăn vừa miệng để ngửa cổ nuốt chửng!
```
**Part 6** → `audio/vs/scene03_p6.wav` (208 ký tự) · mood `don_dap`

```text
Trong thí nghiệm đo lực năm hai ngàn không trăm mười hai, nhóm kỹ sư phải chèn chặt giữ đầu con vật không cho xoay, bởi chỉ cần nó kích hoạt động cơ xoay tròn là vỡ nát ngay toàn bộ cảm biến phòng thí nghiệm!
```

### scene04 — VAN TIM ĐẶC BIỆT & CẢM BIẾN DA MẶT
*Thẻ chương:* CẢM BIẾN SÓNG NƯỚC ISO TRÊN HÀM

*Badge:* `BỌC GIÁP TÀNG HÌNH` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene04_p0.wav` (206 ký tự) · mood `tram_bi_an`

```text
Nếu vũ khí hạng nặng đã khủng khiếp như thế thì hệ thống dẫn đường và tàng hình dưới đáy nước của Cỗ Máy Hàm Sắt hoạt động ra sao? Hãy tắt hết đèn pha trong phòng lab và chuyển sang chế độ quan sát ban đêm!
```
**Part 1** → `audio/vs/scene04_p1.wav` (194 ký tự) · mood `tram_bi_an`

```text
Dưới mặt nước đục ngầu không nhìn thấy bàn tay, con cá sấu dài sáu mét nằm im phăng phắc như một khúc gỗ mục trôi sông, nhưng thực chất toàn bộ bề mặt mõm của nó đang bật radar dò tìm siêu nhạy!
```
**Part 2** → `audio/vs/scene04_p2.wav` (126 ký tự) · 🎭 cameo `co_tro_ly`

```text
Báo cáo chỉ huy trưởng, kính hiển vi quét vừa phát hiện hàng ngàn chấm đen nhỏ li ti phủ kín quanh hai viền hàm của mẫu vật ạ!
```
**Part 3** → `audio/vs/scene04_p3.wav` (243 ký tự) · mood `hao_hung`

```text
[surprise-ah] Chính xác cô trợ lý ơi! Hàng bốn ngàn chấm đen tí hon nằm dọc theo hàm trên và hàm dưới chính là hệ thống cảm biến áp suất thủy tĩnh tối tân mang tên cơ quan ISO! Những chấm cảm biến này nhạy gấp nhiều lần đầu ngón tay con người!
```
**Part 4** → `audio/vs/scene04_p4.wav` (230 ký tự) · mood `hao_hung`

```text
Chỉ cần một giọt mưa nhẹ chạm mặt nước cách đó vài mét hay bàn chân con mồi khẽ khuấy nhẹ gợn sóng lăn tăn giữa đêm tối, mạng lưới bốn ngàn cảm biến lập tức vẽ ra bản đồ tọa độ ba chiều chính xác đến từng phân trong bộ não cá sấu!
```
**Part 5** → `audio/vs/scene04_p5.wav` (198 ký tự) · mood `hao_hung`

```text
Chưa hết đâu nhé: để phục kích kiên nhẫn suốt nhiều tiếng dưới nước mà không phải nổi lên thở làm lộ vị trí, bộ tim của Cỗ Máy Hàm Sắt được trang bị hẳn một chiếc van điều hướng mạch máu thông minh!
```
**Part 6** → `audio/vs/scene04_p6.wav` (352 ký tự) · mood `hao_hung`

```text
Thông thường một cú lặn săn mồi chỉ kéo dài khoảng mười lăm phút, nhưng khi cần nằm ẩn mình trốn bão hay rình rập lâu dài, chiếc van đặc biệt này tự động chuyển hướng dòng máu giàu khí các-bô-níc đi tắt khỏi phổi sang dạ dày, giúp nó tiết kiệm tối đa oxy và... giúp dạ dày tiết ra lượng axit đậm đặc gấp mười lần để tiêu hóa luôn cả xương cứng và sừng!
```
**Part 7** → `audio/vs/scene04_p7.wav` (122 ký tự) · mood `hao_hung`

```text
Nhờ công nghệ chuyển mạch van tim kỳ diệu ấy, cá sấu có thể nín thở nằm im dưới đáy sông lên tới gần hai giờ đồng hồ liền!
```
**Part 8** → `audio/vs/scene04_p8.wav` (254 ký tự) · mood `don_dap`

```text
Thêm một chi tiết kỹ thuật khiến giới kỹ sư hàng hải phải trầm trồ: trong khi bạn đang lo lắng làm sao Cỗ Máy Hàm Sắt xoay sở giữa biển khơi nước mặn mà không bị mất nước hay ngộ độc muối, nó đã âm thầm lắp đặt sẵn bộ lọc nước muối ngay trên... đầu lưỡi!
```
**Part 9** → `audio/vs/scene04_p9.wav` (239 ký tự) · mood `don_dap`

```text
Dọc bề mặt lưỡi cá sấu nước mặn có hàng chục tuyến tiết muối chuyên dụng, liên tục bơm muối thừa từ máu ra ngoài để giúp nó bơi vượt đại dương hàng trăm cây số từ hòn đảo này sang lục địa khác mà chẳng cần mang theo lấy một chai nước ngọt!
```
**Part 10** → `audio/vs/scene04_p10.wav` (316 ký tự) · mood `hao_hung`

```text
Và đôi mắt của nó cũng tích hợp hẳn một chiếc kính lặn tự động trong suốt gọi là màng nháy mắt thứ ba! Mỗi khi lặn sâu xuống bùn đục, tấm kính chắn gió sinh học này trượt ngang qua nhãn cầu, vừa bảo vệ mắt khỏi cành cây va đập vừa giữ tầm nhìn rõ nét dưới đáy sông giống hệt kính bơi của vận động viên chuyên nghiệp!
```
**Part 11** → `audio/vs/scene04_p11.wav` (189 ký tự) · mood `hao_hung`

```text
Khi bơi nổi trên mặt nước, cặp lỗ mũi và hai mắt nhô cao trên đỉnh đầu tạo thành kính tiềm vọng tàu ngầm hoàn hảo, giúp toàn bộ thân hình nặng một tấn tàng hình tuyệt đối dưới làn nước tối!
```

### scene05 — SO KÈ VỚI HÀ MÃ VÀ BÓNG ĐEN 180KG
*Thẻ chương:* BÀI HỌC KỸ THUẬT & BÓNG ĐEN TẬP 53

*Badge:* `HỒ SƠ BẢO TRÌ` · *mood mặc định:* `am_ap`

**Part 0** → `audio/vs/scene05_p0.wav` (285 ký tự) · mood `am_ap`

```text
Khép lại bản vẽ kỹ thuật của Cỗ Máy Hàm Sắt, cả đội kỹ thuật đều phải ngả mũ thán phục trước sự thực dụng đỉnh cao của tạo hóa: bỏ qua bộ răng nhai rườm rà, dồn hết công suất vào lực đóng ba ngàn bảy trăm PSI, lắp thêm van tim nín thở hai tiếng và bốn ngàn cảm biến gợn sóng quanh mõm!
```
**Part 1** → `audio/vs/scene05_p1.wav` (277 ký tự) · mood `am_ap`

```text
Thậm chí suốt hàng triệu năm, hệ thống răng thay thế của nó hoạt động như băng chuyền tự động: cứ chiếc răng nanh nào mòn hay gãy trong lúc xoay tròn xé mồi là chiếc răng mới bên dưới lập tức đẩy lên thay chỗ, giúp một con cá sấu có thể thay hàng ngàn chiếc răng suốt cuộc đời!
```
**Part 2** → `audio/vs/scene05_p2.wav` (297 ký tự) · mood `am_ap`

```text
Và đó cũng là lời giải đáp cho cuộc tranh luận kinh điển giữa các khán giả: dù Hà Mã có lực cắn một ngàn tám trăm PSI rất đáng gờm trên sông cạn châu Phi, nhưng xét riêng về chỉ số áp lực khóa hàm và cảm biến săn mồi dưới nước mặn, Cá Sấu Nước Mặn vẫn giữ vững chiếc cúp vàng cơ học không đối thủ!
```
**Part 3** → `audio/vs/scene05_p3.wav` (357 ký tự) · mood `am_ap`

```text
Nhưng nhớ nhé: đừng bao giờ thử thách chiếc mõm bọc thép ấy ngoài tự nhiên, bởi ngoài cuộn băng keo trong phòng cứu hộ chuyên nghiệp ra thì chẳng ai muốn lại gần nơi có lực ép ba trăm năm mươi ngàn PSI trên từng đầu răng đâu! Câu hỏi dành cho đội kỹ thuật hôm nay: bạn ấn tượng với con số ba ngàn bảy trăm PSI hay cú lật kèo bị cuộn băng keo khóa miệng hơn?
```
**Part 4** → `audio/vs/scene05_p4.wav` (263 ký tự) · mood `tram_bi_an`

```text
Khoan đã! Cả đội kỹ thuật hãy tắt máy đo đầm lầy ngay lập tức và hướng màn hình sonar ra ngoài đại dương sâu thẳm! Một BÓNG ĐEN KHỔNG LỒ dài ba mươi mét nặng tới một trăm năm mươi tấn vừa lướt qua đáy biển khiến cả chiếc tàu ngầm nghiên cứu trông nhỏ như hạt đậu!
```
**Part 5** → `audio/vs/scene05_p5.wav` (253 ký tự) · mood `tram_bi_an`

```text
Bên trong lồng ngực vĩ đại của gã khổng lồ tập năm mươi ba chứa một trái tim nặng tới một trăm tám mươi ki-lô-gam — nặng ngang một chiếc xe máy phân khối lớn — nhưng mỗi khi lặn sâu kiếm ăn, trái tim ấy bỗng giảm nhịp xuống chỉ còn đập hai lần mỗi phút!
```
**Part 6** → `audio/vs/scene05_p6.wav` (217 ký tự) · mood `tram_bi_an`

```text
Vậy nhưng sinh vật to lớn nhất lịch sử Trái Đất ấy lại sống bằng cách nuốt những con mồi bé xíu chỉ bằng đốt ngón tay! Bạn đoán được bóng đen đại dương bí ẩn tập sau là ai chưa? Hãy bình luận đáp án ngay bên dưới nhé!
```

### Shorts → `audio/vs/shorts.wav`

```text
[surprise-oh] Cá Sấu Nước Mặn sở hữu lực cắn mạnh nhất từng đo được trên hành tinh: ba ngàn bảy trăm PSI, mạnh gấp đôi sư tử và gần hai mươi lần lực cắn của con người! Với thân hình bọc giáp dài tới sáu mét nặng hơn một tấn, nó chỉ cần ngoạm hàm răng hình nón rồi xoay tròn ba trăm sáu mươi độ là xé toạc con mồi ngay trong nước! Ấy vậy mà... tạo hóa lại tặng cho cỗ máy hủy diệt này một cú lỗi thiết kế cực kỳ hài hước! [laughter] Tám mươi phần trăm cơ bắp được dồn sạch cho động cơ ĐÓNG hàm, còn nhóm cơ MỞ hàm lên lại yếu xìu đến đáng thương! Yếu tới mức chỉ một cuộn băng keo bạc loại bán ngoài tiệm tạp hóa quấn một vòng quanh mõm cũng đủ khóa chặt bộ hàm mạnh nhất hành tinh khiến nó không há miệng nổi! Đúng là nghịch lý kỹ thuật trớ trêu: đóng cửa bằng búa tạ, nhưng chốt khóa ngoài lại thua đúng một mẩu băng keo!
```

**Whisper prompt:** `Cá Sấu Nước Mặn, Crocodylus porosus, Cỗ Máy Hàm Sắt, Erickson, PSI, Newton, death roll, ISO, một cuộn băng keo, Hà Mã, một trăm tám mươi ki-lô-gam`

**display_fix (chữ đọc → chữ hiện trên phụ đề):**

| Lời đọc | Phụ đề |
|---|---|
| Tập năm mươi hai | Tập 52 |
| năm mươi ba | 53 |
| Năm hai ngàn không trăm mười hai | Năm 2012 |
| năm hai ngàn không trăm mười hai | năm 2012 |
| hai ngàn không trăm mười hai | 2012 |
| ba ngàn bảy trăm PSI | 3.700 PSI |
| Ba ngàn bảy trăm PSI | 3.700 PSI |
| mười sáu ngàn bốn trăm sáu mươi Newton | 16.460 N |
| ba trăm năm mươi ngàn PSI | 350.000 PSI |
| một trăm năm mươi đến hai trăm PSI | 150-200 PSI |
| một trăm năm mươi | 150 |
| hai trăm PSI | 200 PSI |
| một ngàn PSI | 1.000 PSI |
| một ngàn tám trăm PSI | 1.800 PSI |
| hai mươi ba loài | 23 loài |
| sáu mét | 6m |
| Sáu mét | 6m |
| bảy mét | 7m |
| năm phẩy hai mét | 5,2m |
| ba mươi mét | 30m |
| năm mét | 5m |
| một tấn | 1 tấn |
| ba trăm sáu mươi độ | 360° |
| Ba trăm sáu mươi độ | 360° |
| Tám mươi phần trăm | 80% |
| tám mươi phần trăm | 80% |
| chín mươi phần trăm | 90% |
| hai mươi lần | 20 lần |
| mười lần | 10 lần |
| một trăm năm mươi tấn | 150 tấn |
| hàng trăm cây số | hàng trăm km |
| ba mươi hai độ C | 32°C |
| một trăm tám mươi ki-lô-gam | 180kg |
| hai giờ | 2 giờ |
| hai tiếng | 2 tiếng |
| mười lăm phút | 15 phút |
| bốn ngàn | 4.000 |
| hai mươi năm | 20 năm |
| hàng triệu năm | hàng triệu năm |
| triệu năm | triệu năm |
| hai trăm triệu năm | 200 triệu năm |
| một cuộn băng keo | 1 cuộn băng keo |
| Một cuộn băng keo | 1 cuộn băng keo |
| Tập mười hai | Tập 12 |
| khí các-bô-níc | CO2 |
| Ê-ríc-sơn | Erickson |

## 4. Phân cảnh video dài — từng beat

Cột *Lời thoại lúc hình hiện* lấy từ `audio/long_words_fixed.json` (đúng những chữ giọng đọc nói khi hình trên màn hình). Sticker: `giá trị · nhãn · bên/y · target[x,y]` (tỉ lệ 0..1 trên ảnh gốc, là điểm mũi tên chỉ vào).

### scene01 · QUÁI THÚ ĐẦM LẦY DÀI 6 MÉT · 91.8s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:07.6 (7.6s) | L01 | Chào mừng cả đội kỹ thuật quay lại phòng giải mã vũ khí sinh học cấp độ tối mật! Hôm nay trên bàn thử nghiệm chịu lực của chúng ta không phải |  | Bàn bản vẽ kỹ thuật CAD màu xanh thép: ở GIỮA là bản thiết kế cỗ máy thủy lực đầm lầy khắc ký hiệu thời gian 200 triệu năm với bánh răng đồng thau nguyên vẹn chưa hề rỉ sét. KHÔNG có chú cá sấu nước mặn đeo kính kỹ sư trong cảnh này. |
| b02 | 00:07.6–00:15.8 (8.2s) | L01 | cỗ máy thủy lực bằng thép đúc, mà là một bản thiết kế cổ đại đã tồn tại suốt 200 triệu năm mà chẳng cần nâng cấp lấy một con ốc vít nào! |  | Bàn bản vẽ kỹ thuật CAD màu xanh thép: ở GIỮA là bản thiết kế cỗ máy thủy lực đầm lầy khắc ký hiệu thời gian 200 triệu năm với bánh răng đồng thau nguyên vẹn chưa hề rỉ sét. KHÔNG có chú cá sấu nước mặn đeo kính kỹ sư trong cảnh này. |
| b03 | 00:15.8–00:28.2 (12.4s) | L02 | Hãy nhìn ra đầm lầy nước lợ mù sương đằng kia: loài bò sát lớn nhất còn sống trên Trái Đất đang từ từ trồi lên mặt nước. Kỹ sư chúng tôi gọi nó là Cỗ Máy Hàm Sắt, còn dân gian gọi bằng cái tên nghe đã thấy lạnh sống lưng: Cá Sấu Nước Mặn! |  | Cảnh đầm lầy nước lợ mờ sương ở GIỮA: chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng trồi phần đầu bọc vảy thép xanh rêu lên sát mặt nước lặng, đôi mắt kính kỹ sư vàng hổ phách ánh lên đầy tự tin. |
| b04 | 00:28.2–00:39.0 (10.8s) | L03 | Các đồng nghiệp có tin một sinh vật nặng hơn 1 tấn và dài tới 6m, cá biệt có con chạm ngưỡng 7m, lại chỉ dùng đúng hai khối cơ sau gáy để tạo ra cú ép mạnh nhất từng đo được trong toàn bộ giới động vật còn sống? | **DÀI 6-7M** · bò sát lớn nhất · L/330 · [0.35, 0.5] | Chia khung tỷ lệ: BÊN TRÁI chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng dài 6m nằm cạnh thước đo CAD vàng cam; BÊN PHẢI là sơ đồ phóng đại hai khối cơ khổng lồ sau gáy phát sáng rực màu cam đỏ công nghiệp. |
| b05 | 00:39.0–00:49.8 (10.8s) | L04 | Năm 2012, tiến sĩ Erickson cùng đội ngũ kỹ sư sinh cơ học đã thực hiện một bài kiểm tra cực kỳ thót tim: đặt máy đo lực bọc thép thẳng vào miệng toàn bộ 23 loài cá sấu trên hành tinh! |  | Trong phòng thử nghiệm chịu lực ở GIỮA: nhóm kỹ sư mặc đồ bảo hộ hồi hộp đưa thanh cảm biến kim loại bọc cao su vào giữa hàm của 23 loài cá sấu xếp hàng bên cạnh. |
| b06 | 00:49.8–00:55.4 (5.6s) | L05 | Tin khẩn từ phòng đo áp lực: kim đồng hồ vừa vọt kịch trần phá vỡ mọi kỷ lục lịch sử loài bò sát còn sống! |  | BÊN TRÁI là cô phát thanh viên phòng đo áp lực cầm micro bảng kiểm định vàng cầm micro chỉ về phía đồng hồ đo áp suất kim loại ở BÊN PHẢI đang rung bần bật kim quay kịch vạch đỏ. KHÔNG có chú cá sấu nước mặn đeo kính kỹ sư trong cảnh này. |
| b07 | 00:55.4–01:02.4 (7.1s) | L06 | Kết quả khiến cả đội kỹ thuật muốn đánh rơi luôn kẹp hồ sơ xuống sàn! Một con Cá Sấu Nước Mặn dài 5,2m đã tạo ra lực đóng hàm đạt mức kinh |  | Phòng đo áp lực hỗn loạn hài hước: hai kỹ sư đeo kính bảo hộ đánh rơi kẹp hồ sơ gỗ xuống sàn trong khi kim đồng hồ áp suất ở PHẢI rung lên bần bật. |
| b08 | 01:02.4–01:06.5 (4.1s) | L07 | hoàng: 3.700 PSI, tương đương 16.460 N! | **3.700 PSI** · cú cắn kỷ lục thế giới · R/330 · [0.65, 0.45] | Ở GIỮA chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng cắn phập vào chiếc máy đo lực bọc thép làm tia lửa điện cam văng ra, màn hình kết nối bật vọt lên con số áp suất khổng lồ 3.700 PSI tương đương 16.460 N. |
| b09 | 01:06.5–01:14.0 (7.5s) | L08 | Để dễ hình dung con số điên rồ này: lực cắn của con người chúng ta chỉ quanh quẩn 150-200 PSI, sư tử và hổ dũng mãnh đạt khoảng 1.000 PSI, | **X2 SƯ TỬ** · gấp 20 lần người · L/360 · [0.75, 0.35] | Bảng xếp hạng so sánh lực ép gồm 4 thanh cột dọc từ TRÁI sang PHẢI: người 150-200 PSI thấp lè tè, sư tử 1.000 PSI, Hà Mã Tập 12 1.800 PSI, và cột cuối của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng cao vút gấp 20 lần vọt lên 3.700 PSI. |
| b10 | 01:14.0–01:21.7 (7.6s) | L08 | còn gã cục súc Hà Mã ở Tập 12 cũng mới nhích tới 1.800 PSI. Nghĩa là Cỗ Máy Hàm Sắt ép mạnh gấp đôi sư tử và gần 20 lần lực nhai của bạn! |  | Bảng xếp hạng so sánh lực ép gồm 4 thanh cột dọc từ TRÁI sang PHẢI: người 150-200 PSI thấp lè tè, sư tử 1.000 PSI, Hà Mã Tập 12 1.800 PSI, và cột cuối của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng cao vút gấp 20 lần vọt lên 3.700 PSI. |
| b11 | 01:21.7–01:31.8 (10.1s) | L09 | Đỉnh cao hơn nữa là tại ngay mũi nhọn của từng chiếc răng nanh hình nón, áp lực tập trung vọt lên tới 350.000 PSI, đủ sức đâm thủng cả mai rùa đá dày cộp hay bẻ gập vỏ thùng phuy sắt như bẻ bánh tráng! | **350K PSI** · áp lực ngay đầu răng · R/350 · [0.5, 0.5] | Sơ đồ phóng đại đầu răng hình nón bằng kính lúp ở GIỮA: mũi nhọn chiếc răng trắng tụ lực 350.000 PSI xuyên gọn qua mai rùa đá hoạt hình và làm bẹp chiếc thùng phuy sắt rỗng như chiếc bánh tráng. |

### scene02 · ĐIỂM YẾU TỪ MỘT CUỘN BĂNG KEO · 124.1s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:08.4 (8.4s) | L10 | Nghe xong thông số 3.700 PSI chắc ai cũng nghĩ bộ hàm của Cỗ Máy Hàm Sắt là thứ vũ khí hoàn hảo không tì vết, hễ gặp ngoài thực địa là hết đường chạy đúng không? Khoan đã đội |  | Ở GIỮA bản vẽ mặt cắt nắp ca-pô hộp sọ của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng mở tung ra như nắp động cơ xe đua, để lộ hệ thống piston và dây cáp cơ học phức tạp bên trong. |
| b02 | 00:08.4–00:17.5 (9.1s) | L10 | kỹ thuật ơi! Bây giờ hãy mở nắp ca-pô hộp sọ của nó ra để soi kỹ sơ đồ phân bố dây cáp cơ bắp bên trong! Đây chính là cú lỗi thiết kế buồn cười nhất lịch sử chế tạo vũ khí của tự nhiên! |  | Ở GIỮA bản vẽ mặt cắt nắp ca-pô hộp sọ của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng mở tung ra như nắp động cơ xe đua, để lộ hệ thống piston và dây cáp cơ học phức tạp bên trong. |
| b03 | 00:17.5–00:26.3 (8.8s) | L11 | Nếu chỉ nhìn vẻ ngoài hầm hố với lớp vảy sừng dày đặc như thép tấm trên lưng, chẳng ai ngờ một chi tiết cơ học đơn giản bên dưới cổ họng lại là điểm yếu chí mạng khiến cả đội kỹ sư bật cười! |  | BÊN TRÁI chụp cận cảnh lớp vảy sừng trên lưng chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng dày như thép tấm công nghiệp; BÊN PHẢI mũi tên nhấp nháy dấu chấm than chỉ xuống dưới cổ họng khiến cả đội kỹ sư bật cười. |
| b04 | 00:26.3–00:36.7 (10.4s) | L12 | Để đạt được lực ép hủy diệt kia, nhà thiết kế tạo hóa đã dồn tới 80% đến 90% ngân sách cơ bắp vào nhóm cơ khép hàm khổng lồ phình to hai bên mang tai! Nhìn từ trên xuống, đầu con cá sấu | **80-90% CƠ** · dồn hết cho đóng hàm · L/340 · [0.45, 0.5] | Nhìn từ trên xuống hộp sọ ở GIỮA: hai khối cơ khép hàm chiếm 80%-90% hai bên mang tai nở phồng như hai khối động cơ tăng áp màu cam rực có mũi tên ép chặt vào nhau. |
| b05 | 00:36.7–00:47.5 (10.8s) | L12 | giống hệt hai khối động cơ tăng áp kẹp sát cạnh nhau chỉ có đúng một nhiệm vụ duy nhất: SẬP XUỐNG thật mạnh! Vậy còn phần cơ để... MỞ HÀM LÊN thì sao? Trời đất ơi, tạo hóa dường như quên lắp luôn bộ kích nâng! |  | Nhìn từ trên xuống hộp sọ ở GIỮA: hai khối cơ khép hàm chiếm 80%-90% hai bên mang tai nở phồng như hai khối động cơ tăng áp màu cam rực có mũi tên ép chặt vào nhau. |
| b06 | 00:47.5–00:52.2 (4.6s) | L13 | Nhóm cơ mở hàm của con quái vật 6m này mỏng dính, bé xíu và yếu xìu một cách thảm hại! |  | Cảnh hài hước ở GIỮA: chiếc cần cẩu mở hàm bên dưới mõm chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng bé tí xíu như sợi dây thun mỏng tang bị gãy gập, khiến chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng n |
| b07 | 00:52.2–01:01.8 (9.6s) | L14 | Ủa anh kỹ sư ơi, yếu tới mức nào ạ? Chẳng lẽ một người tay không cũng đè được mồm con cá sấu nặng cả tấn à? Đúng chuẩn không sai một ly nào luôn anh bạn ngơ ngác ơi! |  | BÊN TRÁI là chú nhân vật hoạt hình ngơ ngác đội nón bảo hộ gãi đầu tròn mắt nhìn giơ hai bàn tay trống không tròn mắt chỉ về phía chiếc bóng cá sấu nặng 1 tấn ở BÊN PHẢI. KHÔNG có chú cá sấu nước mặn đeo kính kỹ sư trong cảnh này. |
| b08 | 01:01.8–01:09.4 (7.6s) | L15 | Chính vì động cơ mở hàm quá yếu ớt, một người trưởng thành hoàn toàn có thể dùng hai bàn tay giữ chặt mõm của Cỗ Máy Hàm Sắt không cho nó há miệng ra được nữa! |  | Một nhân viên cứu hộ mặc áo gile xanh điềm tĩnh dùng một bàn tay đặt nhẹ giữ đầu mõm của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng, làm cỗ máy nặng 1 tấn nằm im phăng phắc. |
| b09 | 01:09.4–01:16.9 (7.5s) | L16 | Thậm chí, các nhân viên cứu hộ bò sát chuyên nghiệp trên thực tế chỉ cần quấn quanh đầu mõm nó bằng đúng 1 cuộn băng keo bạc loại bán ngoài tiệm tạp hóa, hoặc vài | **1 BĂNG KEO** · khóa hàm 3.700 PSI · R/340 · [0.55, 0.48] | Cảnh hài hước kinh điển ở GIỮA: 1 cuộn băng keo bạc loại bán ở tiệm tạp hóa lăn tới quấn đúng 1 vòng quanh đầu mõm chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng, biến nó thành khúc gỗ có vảy nằm chớp mắt ngoan ngoãn chờ khám. |
| b10 | 01:16.9–01:25.0 (8.0s) | L16 | sợi dây thun bản to! Vậy là cỗ máy sở hữu lực cắn mạnh nhất hành tinh lập tức biến thành... một khúc gỗ có vảy nằm chớp mắt ngoan ngoãn chờ đưa đi khám bệnh! |  | Cảnh hài hước kinh điển ở GIỮA: 1 cuộn băng keo bạc loại bán ở tiệm tạp hóa lăn tới quấn đúng 1 vòng quanh đầu mõm chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng, biến nó thành khúc gỗ có vảy nằm chớp mắt ngoan ngoãn chờ khám. |
| b11 | 01:25.0–01:32.8 (7.8s) | L17 | Đúng là nghịch lý trớ trêu bậc nhất kỹ thuật cơ khí: đóng cửa sắt bằng búa tạ 3.700 PSI, nhưng khóa chốt bên ngoài chỉ cần một mẩu băng dính! |  | So sánh đôi hài hước: TRÁI là chiếc búa tạ sắt khổng lồ ghi đóng cửa 3.700 PSI; PHẢI là mẩu băng keo nhỏ xíu dán khóa chốt bên ngoài kèm biểu tượng cười chảy nước mắt. |
| b12 | 01:32.8–01:41.7 (8.9s) | L18 | Không chỉ có lỗi thiết kế ở khớp hàm, lớp vỏ giáp sần sùi trên lưng của Cỗ Máy Hàm Sắt cũng ẩn chứa một công nghệ tản nhiệt mặt trời cực kỳ độc đáo! Hàng trăm |  | Cảnh ánh nắng sớm chiếu lên lưng chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng ở GIỮA: các tấm vảy xương cứng hoạt động giống tấm pin năng lượng mặt trời mini hấp thụ tia nắng vàng khởi động động cơ nước màu lạnh. |
| b13 | 01:41.7–01:51.2 (9.5s) | L18 | tấm xương cứng dưới da lưng đóng vai trò như những tấm pin năng lượng mặt trời mini hấp thụ ánh nắng sáng sớm, bơm thẳng nhiệt lượng vào dòng máu để khởi động động cơ máu lạnh đang ngủ đông! |  | Cảnh ánh nắng sớm chiếu lên lưng chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng ở GIỮA: các tấm vảy xương cứng hoạt động giống tấm pin năng lượng mặt trời mini hấp thụ tia nắng vàng khởi động động cơ nước màu lạnh. |
| b14 | 01:51.2–02:04.1 (12.9s) | L19 | Thậm chí ngay cả chuyện sinh nở của bầy con cũng được quyết định hoàn toàn bằng... nhiệt kế trong tổ bùn: nếu nhiệt độ ổ trứng quanh mức 32°C sẽ nở ra toàn chiến binh đực, còn ấm hơn hay mát hơn một chút lại cho ra toàn tiểu thư cái! | **32°C** · nhiệt độ ổ trứng · L/350 · [0.5, 0.48] | Cảnh hài hước về ổ trứng trong bùn: ở GIỮA cắm chiếc nhiệt kế to chỉ mức 32°C làm những chú cá sấu con đội mũ chiến binh đực hoặc nơ hồng tiểu thư cái nở ra theo nhiệt độ. |

### scene03 · XOAY TRÒN 360° VÌ RĂNG KHÔNG BIẾT NHAI · 81.9s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:12.7 (12.7s) | L20 | Giờ đội kỹ thuật hãy kiểm tra sang hệ thống răng miệng của Cỗ Máy Hàm Sắt xem tại sao nó cắn mạnh như máy ép thủy lực mà lại... không bao giờ biết nhai cơm! Nếu bạn soi đèn pin vào hàng răng lởm chởm của cá sấu, bạn sẽ phát hiện một |  | Soi đèn pin khám miệng ở GIỮA: kỹ sư rọi đèn vào hàng răng hình nón tròn đều tăm tắp giống những chiếc đinh sắt đóng cọc của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng, hoàn toàn không có răng hàm nghiền hay răng cưa. |
| b02 | 00:12.7–00:26.0 (13.4s) | L20 | sự thật ngỡ ngàng: toàn bộ hàng chục chiếc răng của nó đều có hình nón tròn nhọn hoắt giống y hệt những chiếc đinh sắt đóng cọc, hoàn toàn không có răng hàm phẳng để nghiền nát thức ăn như bò, cũng chẳng có răng sắc dẹt kiểu lưỡi cưa để cắt thịt như cá mập! |  | Soi đèn pin khám miệng ở GIỮA: kỹ sư rọi đèn vào hàng răng hình nón tròn đều tăm tắp giống những chiếc đinh sắt đóng cọc của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng, hoàn toàn không có răng hàm nghiền hay răng cưa. |
| b03 | 00:26.0–00:34.5 (8.5s) | L21 | Hàm răng hình nón chỉ giỏi đúng một việc: ghim chặt con mồi không cho trượt thoát! Vậy khi tóm được con mồi to nặng hàng trăm ký ngoài bờ sông, không nhai được thì nó nuốt kiểu gì? |  | Bảng so sánh 3 mẫu răng ở GIỮA: răng bò phẳng để nghiền cỏ, răng cá mập hình tam giác cưa, và răng chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng hình nón chỉ dùng ghim chặt mục tiêu. |
| b04 | 00:34.5–00:41.0 (6.5s) | L22 | Hãy lùi ra xa 5m để chứng kiến chế độ thực chiến đáng sợ nhất mang tên: Cú Xoay Tử Thần 360°! Gừ... |  | Biển cảnh báo công trường 5m đặt ở góc TRÁI dưới nước khi chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng chuẩn bị kích hoạt chế độ xoay tròn trong hồ nước sủi bọt. |
| b05 | 00:41.0–00:49.9 (8.9s) | L23 | Mồi to quá nuốt không trôi thì ta biến cả cái thân 1 tấn này thành mũi khoan máy giặt quay tay luôn cho nhanh! Chuẩn xác từng mi-li-mét vật lý luôn đấy gã khổng lồ ơi! |  | gã khổng lồ cá sấu hoạt hình đeo băng đô đỏ chuẩn bị xoay tròn giữa hồ nước mặc đồ võ sĩ gồng cơ cuộn tròn tạo xoáy nước như cánh quạt máy giặt quay tay giữa đầm lầy. |
| b06 | 00:49.9–00:59.9 (10.0s) | L24 | Khi hàm răng đã khóa chặt vào mục tiêu, Cỗ Máy Hàm Sắt thu bốn chân sát vào sườn, quất mạnh chiếc đuôi dài đầy cơ bắp để làm trục xoay và bắt đầu cuộn tròn toàn bộ cơ thể 6m quanh trục dọc với tốc độ chóng mặt! |  | Sơ đồ động lực học ở GIỮA: chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng thu bốn chân ép sát vào sườn, quất đuôi dài làm trục xoay tạo vòng xoáy mũi tên tròn quanh trục dọc thân. |
| b07 | 00:59.9–01:12.0 (12.1s) | L25 | Nhờ lực mô-men xoắn cực đại tạo ra từ khối lượng thân thể khổng lồ cộng với lực đẩy thủy động lực dưới nước, cú xoay 360° biến con cá sấu thành một chiếc máy vặn đinh khổng lồ dễ dàng tách từng phần thức ăn vừa miệng để ngửa cổ nuốt chửng! | **XOAY 360°** · tách thức ăn vừa miệng · L/330 · [0.5, 0.5] | Cơ thể 6m của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng xoay tròn 360° trong lốc xoáy nước màu xanh lam trông như chiếc máy vặn đinh khổng lồ tách gọn khối thức ăn giả định thành miếng vừa nuốt. |
| b08 | 01:12.0–01:21.9 (9.8s) | L26 | Trong thí nghiệm đo lực năm 2012, nhóm kỹ sư phải chèn chặt giữ đầu con vật không cho xoay, bởi chỉ cần nó kích hoạt động cơ xoay tròn là vỡ nát ngay toàn bộ cảm biến phòng thí nghiệm! |  | Cảnh phòng lab hài hước: hai kỹ sư phải giữ chặt đầu mô hình cá sấu không cho xoay vì sợ lực quay đánh văng tung tóe toàn bộ máy cảm biến xung quanh trong thí nghiệm năm 2012. |

### scene04 · VAN TIM ĐẶC BIỆT & CẢM BIẾN DA MẶT · 137.1s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:09.5 (9.5s) | L27 | Nếu vũ khí hạng nặng đã khủng khiếp như thế thì hệ thống dẫn đường và tàng hình dưới đáy nước của Cỗ Máy Hàm Sắt hoạt động ra sao? Hãy tắt hết đèn pha trong phòng lab và chuyển sang chế độ quan sát |  | Chế độ ban đêm xanh thẫm: trong nước đục ngầu không nhìn rõ tay, chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng nổi lờ đờ trông y hệt một khúc gỗ mục trôi sông nhưng đầu mõm đang phát tín hiệu radar xanh. |
| b02 | 00:09.5–00:19.8 (10.3s) | L27 | ban đêm! Dưới mặt nước đục ngầu không nhìn thấy bàn tay, con cá sấu dài 6m nằm im phăng phắc như một khúc gỗ mục trôi sông, nhưng thực chất toàn bộ bề mặt mõm của nó đang bật radar dò tìm siêu nhạy! |  | Chế độ ban đêm xanh thẫm: trong nước đục ngầu không nhìn rõ tay, chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng nổi lờ đờ trông y hệt một khúc gỗ mục trôi sông nhưng đầu mõm đang phát tín hiệu radar xanh. |
| b03 | 00:19.8–00:28.5 (8.7s) | L28 | Báo cáo chỉ huy trưởng, kính hiển vi quét vừa phát hiện hàng ngàn chấm đen nhỏ li ti phủ kín quanh hai viền hàm của mẫu vật ạ! Chính xác cô trợ lý ơi! |  | BÊN TRÁI cô trợ lý kỹ sư cầm kính lúp soi chấm cảm biến đen trên bản vẽ cầm kính lúp tròn phóng đại mảng da hàm của mô hình cá sấu ở BÊN PHẢI có hàng chấm đen li ti xếp hàng ngay ngắn. KHÔNG có chú cá sấu nước mặn đeo kính kỹ sư trong cảnh này. |
| b04 | 00:28.5–00:39.1 (10.6s) | L29 | Hàng 4.000 chấm đen tí hon nằm dọc theo hàm trên và hàm dưới chính là hệ thống cảm biến áp suất thủy tĩnh tối tân mang tên cơ quan ISO! Những chấm cảm biến này nhạy gấp nhiều lần đầu ngón tay con người! | **4.000 ĐIỂM** · dò gợn sóng từ xa · R/330 · [0.52, 0.5] | Cận cảnh bản vẽ kỹ thuật 4.000 điểm cảm biến áp suất ISO phát sáng xanh neon dọc viền hàm của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng, bên cạnh là đầu ngón tay người so sánh độ nhạy. |
| b05 | 00:39.1–00:51.3 (12.2s) | L30 | Chỉ cần một giọt mưa nhẹ chạm mặt nước cách đó vài mét hay bàn chân con mồi khẽ khuấy nhẹ gợn sóng lăn tăn giữa đêm tối, mạng lưới 4.000 cảm biến lập tức vẽ ra bản đồ tọa độ ba chiều chính xác đến từng phân trong bộ não cá sấu! |  | Một giọt nước nhỏ rơi xuống mặt hồ cách xa vài mét tạo vòng sóng lăn tăn chạm tới mõm chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng, lập tức hiện ra bản đồ radar 3D màu xanh lá sắc nét trong bộ não. |
| b06 | 00:51.3–01:03.0 (11.6s) | L31 | Chưa hết đâu nhé: để phục kích kiên nhẫn suốt nhiều tiếng dưới nước mà không phải nổi lên thở làm lộ vị trí, bộ tim của Cỗ Máy Hàm Sắt được trang bị hẳn một chiếc van điều hướng mạch máu thông minh! Thông thường |  | Sơ đồ cắt lớp lồng ngực và van tim của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng ở GIỮA: chiếc van cơ học thông minh chuyển hướng dòng chảy từ phổi sang dạ dày như bẻ ghi đường ray xe lửa. |
| b07 | 01:03.0–01:15.3 (12.3s) | L31 | một cú lặn săn mồi chỉ kéo dài khoảng 15 phút, nhưng khi cần nằm ẩn mình trốn bão hay rình rập lâu dài, chiếc van đặc biệt này tự động chuyển hướng dòng máu giàu CO2 đi tắt khỏi phổi sang dạ dày, giúp nó tiết kiệm tối đa oxy và... |  | Sơ đồ cắt lớp lồng ngực và van tim của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng ở GIỮA: chiếc van cơ học thông minh chuyển hướng dòng chảy từ phổi sang dạ dày như bẻ ghi đường ray xe lửa. |
| b08 | 01:15.3–01:27.1 (11.8s) | L32 | giúp dạ dày tiết ra lượng axit đậm đặc gấp 10 lần để tiêu hóa luôn cả xương cứng và sừng! Nhờ công nghệ chuyển mạch van tim kỳ diệu ấy, cá sấu có thể nín thở nằm im dưới đáy sông lên tới gần 2 giờ đồng hồ liền! | **LẶN 2 GIỜ** · nhờ van mạch máu tim · L/350 · [0.5, 0.48] | Trong khoang dạ dày phát sáng màu vàng của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng: dòng axit mạnh gấp 10 lần làm tan rã hoàn toàn mẫu mô hình xương trắng và sừng bò trong 15 phút - 2 giờ. |
| b09 | 01:27.1–01:38.2 (11.1s) | L33 | Thêm một chi tiết kỹ thuật khiến giới kỹ sư hàng hải phải trầm trồ: trong khi bạn đang lo lắng làm sao Cỗ Máy Hàm Sắt xoay sở giữa biển khơi nước mặn mà không bị mất nước hay ngộ độc muối, nó đã âm thầm lắp đặt sẵn bộ lọc nước muối ngay |  | Cận cảnh đầu lưỡi chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng ở GIỮA có hàng chục tuyến lọc muối mini đang bơm các tinh thể muối trắng lấp lánh ra ngoài giúp nó vượt đại dương hàng trăm km dễ dàng. |
| b10 | 01:38.2–01:50.3 (12.1s) | L33 | trên... đầu lưỡi! Dọc bề mặt lưỡi cá sấu nước mặn có hàng chục tuyến tiết muối chuyên dụng, liên tục bơm muối thừa từ máu ra ngoài để giúp nó bơi vượt đại dương hàng trăm km từ hòn đảo này sang lục địa khác mà chẳng cần mang theo lấy một chai nước ngọt! |  | Cận cảnh đầu lưỡi chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng ở GIỮA có hàng chục tuyến lọc muối mini đang bơm các tinh thể muối trắng lấp lánh ra ngoài giúp nó vượt đại dương hàng trăm km dễ dàng. |
| b11 | 01:50.3–02:03.4 (13.0s) | L34 | Và đôi mắt của nó cũng tích hợp hẳn một chiếc kính lặn tự động trong suốt gọi là màng nháy mắt thứ ba! Mỗi khi lặn sâu xuống bùn đục, tấm kính chắn gió sinh học này trượt ngang qua nhãn cầu, vừa bảo vệ mắt khỏi cành cây va đập vừa giữ tầm |  | Góc cận khuôn mặt chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng bật chiếc kính bơi trong suốt màu xanh ngọc tự động trượt qua nhãn cầu khi lặn dưới bùn đục giống kính tiềm vọng tàu ngầm. |
| b12 | 02:03.4–02:17.1 (13.7s) | L34 | nhìn rõ nét dưới đáy sông giống hệt kính bơi của vận động viên chuyên nghiệp! Khi bơi nổi trên mặt nước, cặp lỗ mũi và hai mắt nhô cao trên đỉnh đầu tạo thành kính tiềm vọng tàu ngầm hoàn hảo, giúp toàn bộ thân hình nặng 1 tấn tàng hình tuyệt đối dưới làn nước tối! |  | Góc cận khuôn mặt chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng bật chiếc kính bơi trong suốt màu xanh ngọc tự động trượt qua nhãn cầu khi lặn dưới bùn đục giống kính tiềm vọng tàu ngầm. |

### scene05 · SO KÈ VỚI HÀ MÃ VÀ BÓNG ĐEN 180KG · 95.6s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:14.0 (14.0s) | L35 | Khép lại bản vẽ kỹ thuật của Cỗ Máy Hàm Sắt, cả đội kỹ thuật đều phải ngả mũ thán phục trước sự thực dụng đỉnh cao của tạo hóa: bỏ qua bộ răng nhai rườm rà, dồn hết công suất vào lực đóng 3.700 PSI, lắp thêm van tim nín thở 2 tiếng và 4.000 cảm biến gợn sóng quanh mõm! |  | Bản thiết kế tổng hợp hoàn chỉnh của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng ở GIỮA khung hình: hội tụ lực ép 3.700 PSI, van tim 2 tiếng, 4.000 cảm biến ISO trên nền bản vẽ kỹ thuật giáp thép vàng rực. |
| b02 | 00:14.0–00:27.8 (13.7s) | L36 | Thậm chí suốt hàng triệu năm, hệ thống răng thay thế của nó hoạt động như băng chuyền tự động: cứ chiếc răng nanh nào mòn hay gãy trong lúc xoay tròn xé mồi là chiếc răng mới bên dưới lập tức đẩy lên thay chỗ, giúp một con cá sấu có thể thay hàng ngàn chiếc răng suốt cuộc đời! |  | Sơ đồ băng chuyền tự động bên trong xương hàm dưới của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng: răng cũ rụng ra lập tức có răng mới tinh màu trắng mọc từ dưới đẩy lên thay thế liên tục. |
| b03 | 00:27.8–00:34.6 (6.9s) | L37 | Và đó cũng là lời giải đáp cho cuộc tranh luận kinh điển giữa các khán giả: dù Hà Mã có lực cắn 1.800 PSI rất đáng gờm trên sông |  | Sân khấu đối chiếu thân thiện: BÊN TRÁI Hà Mã Tập 12 cầm biển 1.800 PSI; BÊN PHẢI chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng cầm cúp vàng vô địch áp lực khóa hàm 3.700 PSI giơ tay bắt hòa bình. |
| b04 | 00:34.6–00:42.2 (7.6s) | L37 | cạn châu Phi, nhưng xét riêng về chỉ số áp lực khóa hàm và cảm biến săn mồi dưới nước mặn, Cá Sấu Nước Mặn vẫn giữ vững chiếc cúp vàng cơ học không đối thủ! |  | Sân khấu đối chiếu thân thiện: BÊN TRÁI Hà Mã Tập 12 cầm biển 1.800 PSI; BÊN PHẢI chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng cầm cúp vàng vô địch áp lực khóa hàm 3.700 PSI giơ tay bắt hòa bình. |
| b05 | 00:42.2–00:51.0 (8.8s) | L38 | Nhưng nhớ nhé: đừng bao giờ thử thách chiếc mõm bọc thép ấy ngoài tự nhiên, bởi ngoài cuộn băng keo trong phòng cứu hộ chuyên nghiệp ra thì chẳng ai muốn lại gần nơi có lực ép 350.000 |  | Biển báo an toàn màu vàng đặt giữa chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng và vị khách tham quan đeo mũ bảo hộ đứng nhìn từ xa ngoài bờ rào bảo vệ. |
| b06 | 00:51.0–00:59.8 (8.7s) | L38 | PSI trên từng đầu răng đâu! Câu hỏi dành cho đội kỹ thuật hôm nay: bạn ấn tượng với con số 3.700 PSI hay cú lật kèo bị cuộn băng keo khóa miệng hơn? |  | Biển báo an toàn màu vàng đặt giữa chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng và vị khách tham quan đeo mũ bảo hộ đứng nhìn từ xa ngoài bờ rào bảo vệ. |
| b07 | 00:59.8–01:12.8 (13.0s) | L39 | Khoan đã! Cả đội kỹ thuật hãy tắt máy đo đầm lầy ngay lập tức và hướng màn hình sonar ra ngoài đại dương sâu thẳm! Một BÓNG ĐEN KHỔNG LỒ dài 30m nặng tới 150 tấn vừa lướt qua đáy biển khiến cả chiếc tàu ngầm nghiên cứu trông nhỏ như hạt đậu! |  | Cảnh teaser Tập 53 cực kỳ bí ẩn: màn hình radar sonar đại dương sâu thẳm hiện lên BÓNG ĐEN KHỔNG LỒ dài 30m nặng 150 tấn lướt qua khiến tàu ngầm nghiên cứu nhỏ xíu như hạt đậu kèm dấu hỏi vàng. KHÔNG có chú cá sấu nước mặn đeo kính kỹ sư trong cảnh này. |
| b08 | 01:12.8–01:23.8 (11.1s) | L40 | Bên trong lồng ngực vĩ đại của gã khổng lồ tập 53 chứa một trái tim nặng tới 180kg — nặng ngang một chiếc xe máy phân khối lớn — nhưng mỗi khi lặn sâu kiếm ăn, trái tim ấy bỗng giảm nhịp xuống chỉ |  | Cảnh teaser Tập 53: bên trong bóng đen khổng lồ đại dương phát sáng hình TRÁI TIM nặng 180kg to ngang xe máy nhưng trên màn hình điện tâm đồ tim chỉ nháy chậm chạp đúng 2 nhịp mỗi phút bên cạnh đám sinh vật bé xíu như đốt ngón tay. KHÔNG có chú cá sấu nước mặn đeo kính kỹ sư trong cảnh này. |
| b09 | 01:23.8–01:35.6 (11.8s) | L40 | còn đập hai lần mỗi phút! Vậy nhưng sinh vật to lớn nhất lịch sử Trái Đất ấy lại sống bằng cách nuốt những con mồi bé xíu chỉ bằng đốt ngón tay! Bạn đoán được bóng đen đại dương bí ẩn tập sau là ai chưa? Hãy bình luận đáp án ngay bên dưới nhé! |  | Cảnh teaser Tập 53: bên trong bóng đen khổng lồ đại dương phát sáng hình TRÁI TIM nặng 180kg to ngang xe máy nhưng trên màn hình điện tâm đồ tim chỉ nháy chậm chạp đúng 2 nhịp mỗi phút bên cạnh đám sinh vật bé xíu như đốt ngón tay. KHÔNG có chú cá sấu nước mặn đeo kính kỹ sư trong cảnh này. |

## 5. Phân cảnh Shorts — từng beat

Banner: **LỰC CẮN 3.700 PSI / THUA MỘT CUỘN BĂNG KEO?!** · giọng 40.4s + đệm 1.5s

| Beat | Bắt đầu | Ảnh | Lời thoại | Sticker |
|---|---|---|---|---|
| s01 | 00:00.0 | S01 | Cá Sấu Nước Mặn sở hữu lực cắn mạnh nhất từng đo được trên hành tinh: 3.700 PSI, | **3.700 PSI** · cú cắn mạnh nhất · L/580 · [0.5, 0.5] |
| s02 | 00:04.9 | S02 | mạnh gấp đôi sư tử và gần 20 lần lực cắn của con người! | **X20 NGƯỜI** · gấp đôi chúa sơn lâm · R/600 · [0.5, 0.5] |
| s03 | 00:08.1 | S03 | Với thân hình bọc giáp dài tới 6m nặng hơn 1 tấn, nó chỉ cần ngoạm | **XOAY 360°** · xé mồi không cần nhai · L/620 · [0.5, 0.52] |
| s04 | 00:11.9 | S03b | hàm răng hình nón rồi xoay tròn 360° là xé toạc con mồi ngay trong nước! |  |
| s05 | 00:16.2 | S04 | Ấy vậy mà... tạo hóa lại tặng cho cỗ máy hủy diệt này một cú lỗi thiết kế cực kỳ hài hước! |  |
| s06 | 00:21.2 | S05 | 80% cơ bắp được dồn sạch cho động cơ ĐÓNG hàm, còn nhóm cơ MỞ hàm lên lại yếu xìu đến đáng thương! | **80% ĐÓNG** · cơ mở hàm siêu yếu · R/600 · [0.5, 0.55] |
| s07 | 00:27.2 | S06 | Yếu tới mức chỉ 1 cuộn băng keo bạc loại bán ngoài tiệm tạp hóa quấn một vòng | **1 BĂNG KEO** · khóa cứng hàm cá sấu · L/640 · [0.5, 0.5] |
| s08 | 00:30.6 | S06b | quanh mõm cũng đủ khóa chặt bộ hàm mạnh nhất hành tinh khiến nó không há miệng nổi! |  |
| s09 | 00:34.4 | S07 | Đúng là nghịch lý kỹ thuật trớ trêu: đóng cửa bằng búa tạ, nhưng chốt khóa ngoài lại thua đúng một mẩu băng keo! |  |

## 6. Prompt Gemini đầy đủ (nguyên văn đã gửi)

<details><summary>L01</summary>

```text
HÌNH L01 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chào mừng cả đội kỹ thuật quay lại phòng giải mã vũ khí sinh học cấp độ tối mật! Hôm nay trên bàn thử nghiệm chịu lực của chúng ta không phải cỗ máy thủy lực bằng thép đúc, mà là một bản thiết kế cổ đại đã tồn tại suốt 200 triệu năm mà chẳng cần nâng cấp lấy một con ốc vít nào!". Bố cục: Bàn bản vẽ kỹ thuật CAD màu xanh thép: ở GIỮA là bản thiết kế cỗ máy thủy lực đầm lầy khắc ký hiệu thời gian 200 triệu năm với bánh răng đồng thau nguyên vẹn chưa hề rỉ sét. KHÔNG có chú cá sấu nước mặn đeo kính kỹ sư trong cảnh này.
```
</details>

<details><summary>L02</summary>

```text
HÌNH L02 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy nhìn ra đầm lầy nước lợ mù sương đằng kia: loài bò sát lớn nhất còn sống trên Trái Đất đang từ từ trồi lên mặt nước. Kỹ sư chúng tôi gọi nó là Cỗ Máy Hàm Sắt, còn dân gian gọi bằng cái tên nghe đã thấy lạnh sống lưng: Cá Sấu Nước Mặn!". Bố cục: Cảnh đầm lầy nước lợ mờ sương ở GIỮA: chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng trồi phần đầu bọc vảy thép xanh rêu lên sát mặt nước lặng, đôi mắt kính kỹ sư vàng hổ phách ánh lên đầy tự tin.
```
</details>

<details><summary>L03</summary>

```text
HÌNH L03 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các đồng nghiệp có tin một sinh vật nặng hơn 1 tấn và dài tới 6m, cá biệt có con chạm ngưỡng 7m, lại chỉ dùng đúng hai khối cơ sau gáy để tạo ra cú ép mạnh nhất từng đo được trong toàn bộ giới động vật còn sống?". Bố cục: Chia khung tỷ lệ: BÊN TRÁI chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng dài 6m nằm cạnh thước đo CAD vàng cam; BÊN PHẢI là sơ đồ phóng đại hai khối cơ khổng lồ sau gáy phát sáng rực màu cam đỏ công nghiệp.
```
</details>

<details><summary>L04</summary>

```text
HÌNH L04 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Năm 2012, tiến sĩ Erickson cùng đội ngũ kỹ sư sinh cơ học đã thực hiện một bài kiểm tra cực kỳ thót tim: đặt máy đo lực bọc thép thẳng vào miệng toàn bộ 23 loài cá sấu trên hành tinh!". Bố cục: Trong phòng thử nghiệm chịu lực ở GIỮA: nhóm kỹ sư mặc đồ bảo hộ hồi hộp đưa thanh cảm biến kim loại bọc cao su vào giữa hàm của 23 loài cá sấu xếp hàng bên cạnh.
```
</details>

<details><summary>L05</summary>

```text
HÌNH L05 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tin khẩn từ phòng đo áp lực: kim đồng hồ vừa vọt kịch trần phá vỡ mọi kỷ lục lịch sử loài bò sát còn sống!". Bố cục: BÊN TRÁI là cô phát thanh viên phòng đo áp lực cầm micro bảng kiểm định vàng cầm micro chỉ về phía đồng hồ đo áp suất kim loại ở BÊN PHẢI đang rung bần bật kim quay kịch vạch đỏ. KHÔNG có chú cá sấu nước mặn đeo kính kỹ sư trong cảnh này.
```
</details>

<details><summary>L06</summary>

```text
HÌNH L06 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Kết quả khiến cả đội kỹ thuật muốn đánh rơi luôn kẹp hồ sơ xuống sàn! Một con Cá Sấu Nước Mặn dài 5,2m đã tạo ra lực đóng hàm đạt mức kinh hoàng:". Bố cục: Phòng đo áp lực hỗn loạn hài hước: hai kỹ sư đeo kính bảo hộ đánh rơi kẹp hồ sơ gỗ xuống sàn trong khi kim đồng hồ áp suất ở PHẢI rung lên bần bật.
```
</details>

<details><summary>L07</summary>

```text
HÌNH L07 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "3.700 PSI, tương đương 16.460 N!". Bố cục: Ở GIỮA chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng cắn phập vào chiếc máy đo lực bọc thép làm tia lửa điện cam văng ra, màn hình kết nối bật vọt lên con số áp suất khổng lồ 3.700 PSI tương đương 16.460 N.
```
</details>

<details><summary>L08</summary>

```text
HÌNH L08 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Để dễ hình dung con số điên rồ này: lực cắn của con người chúng ta chỉ quanh quẩn 150-200 PSI, sư tử và hổ dũng mãnh đạt khoảng 1.000 PSI, còn gã cục súc Hà Mã ở Tập 12 cũng mới nhích tới 1.800 PSI. Nghĩa là Cỗ Máy Hàm Sắt ép mạnh gấp đôi sư tử và gần 20 lần lực nhai của bạn!". Bố cục: Bảng xếp hạng so sánh lực ép gồm 4 thanh cột dọc từ TRÁI sang PHẢI: người 150-200 PSI thấp lè tè, sư tử 1.000 PSI, Hà Mã Tập 12 1.800 PSI, và cột cuối của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng cao vút gấp 20 lần vọt lên 3.700 PSI.
```
</details>

<details><summary>L09</summary>

```text
HÌNH L09 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đỉnh cao hơn nữa là tại ngay mũi nhọn của từng chiếc răng nanh hình nón, áp lực tập trung vọt lên tới 350.000 PSI, đủ sức đâm thủng cả mai rùa đá dày cộp hay bẻ gập vỏ thùng phuy sắt như bẻ bánh tráng!". Bố cục: Sơ đồ phóng đại đầu răng hình nón bằng kính lúp ở GIỮA: mũi nhọn chiếc răng trắng tụ lực 350.000 PSI xuyên gọn qua mai rùa đá hoạt hình và làm bẹp chiếc thùng phuy sắt rỗng như chiếc bánh tráng.
```
</details>

<details><summary>L10</summary>

```text
HÌNH L10 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nghe xong thông số 3.700 PSI chắc ai cũng nghĩ bộ hàm của Cỗ Máy Hàm Sắt là thứ vũ khí hoàn hảo không tì vết, hễ gặp ngoài thực địa là hết đường chạy đúng không? Khoan đã đội kỹ thuật ơi! Bây giờ hãy mở nắp ca-pô hộp sọ của nó ra để soi kỹ sơ đồ phân bố dây cáp cơ bắp bên trong! Đây chính là cú lỗi thiết kế buồn cười nhất lịch sử chế tạo vũ khí của tự nhiên!". Bố cục: Ở GIỮA bản vẽ mặt cắt nắp ca-pô hộp sọ của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng mở tung ra như nắp động cơ xe đua, để lộ hệ thống piston và dây cáp cơ học phức tạp bên trong.
```
</details>

<details><summary>L11</summary>

```text
HÌNH L11 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu chỉ nhìn vẻ ngoài hầm hố với lớp vảy sừng dày đặc như thép tấm trên lưng, chẳng ai ngờ một chi tiết cơ học đơn giản bên dưới cổ họng lại là điểm yếu chí mạng khiến cả đội kỹ sư bật cười!". Bố cục: BÊN TRÁI chụp cận cảnh lớp vảy sừng trên lưng chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng dày như thép tấm công nghiệp; BÊN PHẢI mũi tên nhấp nháy dấu chấm than chỉ xuống dưới cổ họng khiến cả đội kỹ sư bật cười.
```
</details>

<details><summary>L12</summary>

```text
HÌNH L12 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Để đạt được lực ép hủy diệt kia, nhà thiết kế tạo hóa đã dồn tới 80% đến 90% ngân sách cơ bắp vào nhóm cơ khép hàm khổng lồ phình to hai bên mang tai! Nhìn từ trên xuống, đầu con cá sấu giống hệt hai khối động cơ tăng áp kẹp sát cạnh nhau chỉ có đúng một nhiệm vụ duy nhất: SẬP XUỐNG thật mạnh! Vậy còn phần cơ để... MỞ HÀM LÊN thì sao? Trời đất ơi, tạo hóa dường như quên lắp luôn bộ kích nâng!". Bố cục: Nhìn từ trên xuống hộp sọ ở GIỮA: hai khối cơ khép hàm chiếm 80%-90% hai bên mang tai nở phồng như hai khối động cơ tăng áp màu cam rực có mũi tên ép chặt vào nhau.
```
</details>

<details><summary>L13</summary>

```text
HÌNH L13 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhóm cơ mở hàm của con quái vật 6m này mỏng dính, bé xíu và yếu xìu một cách thảm hại!". Bố cục: Cảnh hài hước ở GIỮA: chiếc cần cẩu mở hàm bên dưới mõm chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng bé tí xíu như sợi dây thun mỏng tang bị gãy gập, khiến chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng nhăn mặt gồng sức mà hàm trên chẳng nhúc nhích.
```
</details>

<details><summary>L14</summary>

```text
HÌNH L14 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ủa anh kỹ sư ơi, yếu tới mức nào ạ? Chẳng lẽ một người tay không cũng đè được mồm con cá sấu nặng cả tấn à? Đúng chuẩn không sai một ly nào luôn anh bạn ngơ ngác ơi!". Bố cục: BÊN TRÁI là chú nhân vật hoạt hình ngơ ngác đội nón bảo hộ gãi đầu tròn mắt nhìn giơ hai bàn tay trống không tròn mắt chỉ về phía chiếc bóng cá sấu nặng 1 tấn ở BÊN PHẢI. KHÔNG có chú cá sấu nước mặn đeo kính kỹ sư trong cảnh này.
```
</details>

<details><summary>L15</summary>

```text
HÌNH L15 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chính vì động cơ mở hàm quá yếu ớt, một người trưởng thành hoàn toàn có thể dùng hai bàn tay giữ chặt mõm của Cỗ Máy Hàm Sắt không cho nó há miệng ra được nữa!". Bố cục: Một nhân viên cứu hộ mặc áo gile xanh điềm tĩnh dùng một bàn tay đặt nhẹ giữ đầu mõm của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng, làm cỗ máy nặng 1 tấn nằm im phăng phắc.
```
</details>

<details><summary>L16</summary>

```text
HÌNH L16 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí, các nhân viên cứu hộ bò sát chuyên nghiệp trên thực tế chỉ cần quấn quanh đầu mõm nó bằng đúng 1 cuộn băng keo bạc loại bán ngoài tiệm tạp hóa, hoặc vài sợi dây thun bản to! Vậy là cỗ máy sở hữu lực cắn mạnh nhất hành tinh lập tức biến thành... một khúc gỗ có vảy nằm chớp mắt ngoan ngoãn chờ đưa đi khám bệnh!". Bố cục: Cảnh hài hước kinh điển ở GIỮA: 1 cuộn băng keo bạc loại bán ở tiệm tạp hóa lăn tới quấn đúng 1 vòng quanh đầu mõm chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng, biến nó thành khúc gỗ có vảy nằm chớp mắt ngoan ngoãn chờ khám.
```
</details>

<details><summary>L17</summary>

```text
HÌNH L17 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đúng là nghịch lý trớ trêu bậc nhất kỹ thuật cơ khí: đóng cửa sắt bằng búa tạ 3.700 PSI, nhưng khóa chốt bên ngoài chỉ cần một mẩu băng dính!". Bố cục: So sánh đôi hài hước: TRÁI là chiếc búa tạ sắt khổng lồ ghi đóng cửa 3.700 PSI; PHẢI là mẩu băng keo nhỏ xíu dán khóa chốt bên ngoài kèm biểu tượng cười chảy nước mắt.
```
</details>

<details><summary>L18</summary>

```text
HÌNH L18 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không chỉ có lỗi thiết kế ở khớp hàm, lớp vỏ giáp sần sùi trên lưng của Cỗ Máy Hàm Sắt cũng ẩn chứa một công nghệ tản nhiệt mặt trời cực kỳ độc đáo! Hàng trăm tấm xương cứng dưới da lưng đóng vai trò như những tấm pin năng lượng mặt trời mini hấp thụ ánh nắng sáng sớm, bơm thẳng nhiệt lượng vào dòng nước màu để khởi động động cơ nước màu lạnh đang ngủ đông!". Bố cục: Cảnh ánh nắng sớm chiếu lên lưng chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng ở GIỮA: các tấm vảy xương cứng hoạt động giống tấm pin năng lượng mặt trời mini hấp thụ tia nắng vàng khởi động động cơ nước màu lạnh.
```
</details>

<details><summary>L19</summary>

```text
HÌNH L19 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí ngay cả chuyện sinh nở của bầy con cũng được quyết định hoàn toàn bằng... nhiệt kế trong tổ bùn: nếu nhiệt độ ổ trứng quanh mức 32°C sẽ nở ra toàn chiến binh đực, còn ấm hơn hay mát hơn một chút lại cho ra toàn tiểu thư cái!". Bố cục: Cảnh hài hước về ổ trứng trong bùn: ở GIỮA cắm chiếc nhiệt kế to chỉ mức 32°C làm những chú cá sấu con đội mũ chiến binh đực hoặc nơ hồng tiểu thư cái nở ra theo nhiệt độ.
```
</details>

<details><summary>L20</summary>

```text
HÌNH L20 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Giờ đội kỹ thuật hãy kiểm tra sang hệ thống răng miệng của Cỗ Máy Hàm Sắt xem tại sao nó cắn mạnh như máy ép thủy lực mà lại... không bao giờ biết nhai cơm! Nếu bạn soi đèn pin vào hàng răng lởm chởm của cá sấu, bạn sẽ phát hiện một sự thật ngỡ ngàng: toàn bộ hàng chục chiếc răng của nó đều có hình nón tròn nhọn hoắt giống y hệt những chiếc đinh sắt đóng cọc, hoàn toàn không có răng hàm phẳng để nghiền nát thức ăn như bò, cũng chẳng có răng sắc dẹt kiểu lưỡi cưa để cắt thịt như cá mập!". Bố cục: Soi đèn pin khám miệng ở GIỮA: kỹ sư rọi đèn vào hàng răng hình nón tròn đều tăm tắp giống những chiếc đinh sắt đóng cọc của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng, hoàn toàn không có răng hàm nghiền hay răng cưa.
```
</details>

<details><summary>L21</summary>

```text
HÌNH L21 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hàm răng hình nón chỉ giỏi đúng một việc: ghim chặt con mồi không cho trượt thoát! Vậy khi tóm được con mồi to nặng hàng trăm ký ngoài bờ sông, không nhai được thì nó nuốt kiểu gì?". Bố cục: Bảng so sánh 3 mẫu răng ở GIỮA: răng bò phẳng để nghiền cỏ, răng cá mập hình tam giác cưa, và răng chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng hình nón chỉ dùng ghim chặt mục tiêu.
```
</details>

<details><summary>L22</summary>

```text
HÌNH L22 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy lùi ra xa 5m để chứng kiến chế độ thực chiến đáng sợ nhất mang tên: Cú Xoay Tử Thần 360°! Gừ...". Bố cục: Biển cảnh báo công trường 5m đặt ở góc TRÁI dưới nước khi chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng chuẩn bị kích hoạt chế độ xoay tròn trong hồ nước sủi bọt.
```
</details>

<details><summary>L23</summary>

```text
HÌNH L23 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mồi to quá nuốt không trôi thì ta biến cả cái thân 1 tấn này thành mũi khoan máy giặt quay tay luôn cho nhanh! Chuẩn xác từng mi-li-mét vật lý luôn đấy gã khổng lồ ơi!". Bố cục: gã khổng lồ cá sấu hoạt hình đeo băng đô đỏ chuẩn bị xoay tròn giữa hồ nước mặc đồ võ sĩ gồng cơ cuộn tròn tạo xoáy nước như cánh quạt máy giặt quay tay giữa đầm lầy.
```
</details>

<details><summary>L24</summary>

```text
HÌNH L24 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi hàm răng đã khóa chặt vào mục tiêu, Cỗ Máy Hàm Sắt thu bốn chân sát vào sườn, quất mạnh chiếc đuôi dài đầy cơ bắp để làm trục xoay và bắt đầu cuộn tròn toàn bộ cơ thể 6m quanh trục dọc với tốc độ chóng mặt!". Bố cục: Sơ đồ động lực học ở GIỮA: chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng thu bốn chân ép sát vào sườn, quất đuôi dài làm trục xoay tạo vòng xoáy mũi tên tròn quanh trục dọc thân.
```
</details>

<details><summary>L25</summary>

```text
HÌNH L25 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ lực mô-men xoắn cực đại tạo ra từ khối lượng thân thể khổng lồ cộng với lực đẩy thủy động lực dưới nước, cú xoay 360° biến con cá sấu thành một chiếc máy vặn đinh khổng lồ dễ dàng tách từng phần thức ăn vừa miệng để ngửa cổ nuốt chửng!". Bố cục: Cơ thể 6m của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng xoay tròn 360° trong lốc xoáy nước màu xanh lam trông như chiếc máy vặn đinh khổng lồ tách gọn khối thức ăn giả định thành miếng vừa nuốt.
```
</details>

<details><summary>L26</summary>

```text
HÌNH L26 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong thí nghiệm đo lực năm 2012, nhóm kỹ sư phải chèn chặt giữ đầu con vật không cho xoay, bởi chỉ cần nó kích hoạt động cơ xoay tròn là vỡ nát ngay toàn bộ cảm biến phòng thí nghiệm!". Bố cục: Cảnh phòng lab hài hước: hai kỹ sư phải giữ chặt đầu mô hình cá sấu không cho xoay vì sợ lực quay đánh văng tung tóe toàn bộ máy cảm biến xung quanh trong thí nghiệm năm 2012.
```
</details>

<details><summary>L27</summary>

```text
HÌNH L27 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu vũ khí hạng nặng đã khủng khiếp như thế thì hệ thống dẫn đường và tàng hình dưới đáy nước của Cỗ Máy Hàm Sắt hoạt động ra sao? Hãy tắt hết đèn pha trong phòng lab và chuyển sang chế độ quan sát ban đêm! Dưới mặt nước đục ngầu không nhìn thấy bàn tay, con cá sấu dài 6m nằm im phăng phắc như một khúc gỗ mục trôi sông, nhưng thực chất toàn bộ bề mặt mõm của nó đang bật radar dò tìm siêu nhạy!". Bố cục: Chế độ ban đêm xanh thẫm: trong nước đục ngầu không nhìn rõ tay, chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng nổi lờ đờ trông y hệt một khúc gỗ mục trôi sông nhưng đầu mõm đang phát tín hiệu radar xanh.
```
</details>

<details><summary>L28</summary>

```text
HÌNH L28 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Báo cáo chỉ huy trưởng, kính hiển vi quét vừa phát hiện hàng ngàn chấm đen nhỏ li ti phủ kín quanh hai viền hàm của mẫu vật ạ! Chính xác cô trợ lý ơi! Hàng". Bố cục: BÊN TRÁI cô trợ lý kỹ sư cầm kính lúp soi chấm cảm biến đen trên bản vẽ cầm kính lúp tròn phóng đại mảng da hàm của mô hình cá sấu ở BÊN PHẢI có hàng chấm đen li ti xếp hàng ngay ngắn. KHÔNG có chú cá sấu nước mặn đeo kính kỹ sư trong cảnh này.
```
</details>

<details><summary>L29</summary>

```text
HÌNH L29 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "4.000 chấm đen tí hon nằm dọc theo hàm trên và hàm dưới chính là hệ thống cảm biến áp suất thủy tĩnh tối tân mang tên cơ quan ISO! Những chấm cảm biến này nhạy gấp nhiều lần đầu ngón tay con người!". Bố cục: Cận cảnh bản vẽ kỹ thuật 4.000 điểm cảm biến áp suất ISO phát sáng xanh neon dọc viền hàm của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng, bên cạnh là đầu ngón tay người so sánh độ nhạy.
```
</details>

<details><summary>L30</summary>

```text
HÌNH L30 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chỉ cần một giọt mưa nhẹ chạm mặt nước cách đó vài mét hay bàn chân con mồi khẽ khuấy nhẹ gợn sóng lăn tăn giữa đêm tối, mạng lưới 4.000 cảm biến lập tức vẽ ra bản đồ tọa độ ba chiều chính xác đến từng phân trong bộ não cá sấu!". Bố cục: Một giọt nước nhỏ rơi xuống mặt hồ cách xa vài mét tạo vòng sóng lăn tăn chạm tới mõm chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng, lập tức hiện ra bản đồ radar 3D màu xanh lá sắc nét trong bộ não.
```
</details>

<details><summary>L31</summary>

```text
HÌNH L31 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa hết đâu nhé: để phục kích kiên nhẫn suốt nhiều tiếng dưới nước mà không phải nổi lên thở làm lộ vị trí, bộ tim của Cỗ Máy Hàm Sắt được trang bị hẳn một chiếc van điều hướng mạch nước màu thông minh! Thông thường một cú lặn săn mồi chỉ kéo dài khoảng 15 phút, nhưng khi cần nằm ẩn mình trốn bão hay rình rập lâu dài, chiếc van đặc biệt này tự động chuyển hướng dòng nước màu giàu CO2 đi tắt khỏi phổi sang dạ dày, giúp nó tiết kiệm tối đa oxy và...". Bố cục: Sơ đồ cắt lớp lồng ngực và van tim của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng ở GIỮA: chiếc van cơ học thông minh chuyển hướng dòng chảy từ phổi sang dạ dày như bẻ ghi đường ray xe lửa.
```
</details>

<details><summary>L32</summary>

```text
HÌNH L32 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "giúp dạ dày tiết ra lượng axit đậm đặc gấp 10 lần để tiêu hóa luôn cả xương cứng và sừng! Nhờ công nghệ chuyển mạch van tim kỳ diệu ấy, cá sấu có thể nín thở nằm im dưới đáy sông lên tới gần 2 giờ đồng hồ liền!". Bố cục: Trong khoang dạ dày phát sáng màu vàng của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng: dòng axit mạnh gấp 10 lần làm tan rã hoàn toàn mẫu mô hình xương trắng và sừng bò trong 15 phút - 2 giờ.
```
</details>

<details><summary>L33</summary>

```text
HÌNH L33 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thêm một chi tiết kỹ thuật khiến giới kỹ sư hàng hải phải trầm trồ: trong khi bạn đang lo lắng làm sao Cỗ Máy Hàm Sắt xoay sở giữa biển khơi nước mặn mà không bị mất nước hay ngộ độc muối, nó đã âm thầm lắp đặt sẵn bộ lọc nước muối ngay trên... đầu lưỡi! Dọc bề mặt lưỡi cá sấu nước mặn có hàng chục tuyến tiết muối chuyên dụng, liên tục bơm muối thừa từ nước màu ra ngoài để giúp nó bơi vượt đại dương hàng trăm km từ hòn đảo này sang lục địa khác mà chẳng cần mang theo lấy một chai nước ngọt!". Bố cục: Cận cảnh đầu lưỡi chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng ở GIỮA có hàng chục tuyến lọc muối mini đang bơm các tinh thể muối trắng lấp lánh ra ngoài giúp nó vượt đại dương hàng trăm km dễ dàng.
```
</details>

<details><summary>L34</summary>

```text
HÌNH L34 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và đôi mắt của nó cũng tích hợp hẳn một chiếc kính lặn tự động trong suốt gọi là màng nháy mắt thứ ba! Mỗi khi lặn sâu xuống bùn đục, tấm kính chắn gió sinh học này trượt ngang qua nhãn cầu, vừa bảo vệ mắt khỏi cành cây va đập vừa giữ tầm nhìn rõ nét dưới đáy sông giống hệt kính bơi của vận động viên chuyên nghiệp! Khi bơi nổi trên mặt nước, cặp lỗ mũi và hai mắt nhô cao trên đỉnh đầu tạo thành kính tiềm vọng tàu ngầm hoàn hảo, giúp toàn bộ thân hình nặng 1 tấn tàng hình tuyệt đối dưới làn nước tối!". Bố cục: Góc cận khuôn mặt chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng bật chiếc kính bơi trong suốt màu xanh ngọc tự động trượt qua nhãn cầu khi lặn dưới bùn đục giống kính tiềm vọng tàu ngầm.
```
</details>

<details><summary>L35</summary>

```text
HÌNH L35 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khép lại bản vẽ kỹ thuật của Cỗ Máy Hàm Sắt, cả đội kỹ thuật đều phải ngả mũ thán phục trước sự thực dụng đỉnh cao của tạo hóa: bỏ qua bộ răng nhai rườm rà, dồn hết công suất vào lực đóng 3.700 PSI, lắp thêm van tim nín thở 2 tiếng và 4.000 cảm biến gợn sóng quanh mõm!". Bố cục: Bản thiết kế tổng hợp hoàn chỉnh của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng ở GIỮA khung hình: hội tụ lực ép 3.700 PSI, van tim 2 tiếng, 4.000 cảm biến ISO trên nền bản vẽ kỹ thuật giáp thép vàng rực.
```
</details>

<details><summary>L36</summary>

```text
HÌNH L36 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí suốt hàng triệu năm, hệ thống răng thay thế của nó hoạt động như băng chuyền tự động: cứ chiếc răng nanh nào mòn hay gãy trong lúc xoay tròn xé mồi là chiếc răng mới bên dưới lập tức đẩy lên thay chỗ, giúp một con cá sấu có thể thay hàng ngàn chiếc răng suốt cuộc đời!". Bố cục: Sơ đồ băng chuyền tự động bên trong xương hàm dưới của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng: răng cũ rụng ra lập tức có răng mới tinh màu trắng mọc từ dưới đẩy lên thay thế liên tục.
```
</details>

<details><summary>L37</summary>

```text
HÌNH L37 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và đó cũng là lời giải đáp cho cuộc tranh luận kinh điển giữa các khán giả: dù Hà Mã có lực cắn 1.800 PSI rất đáng gờm trên sông cạn châu Phi, nhưng xét riêng về chỉ số áp lực khóa hàm và cảm biến săn mồi dưới nước mặn, Cá Sấu Nước Mặn vẫn giữ vững chiếc cúp vàng cơ học không đối thủ!". Bố cục: Sân khấu đối chiếu thân thiện: BÊN TRÁI Hà Mã Tập 12 cầm biển 1.800 PSI; BÊN PHẢI chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng cầm cúp vàng vô địch áp lực khóa hàm 3.700 PSI giơ tay bắt hòa bình.
```
</details>

<details><summary>L38</summary>

```text
HÌNH L38 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng nhớ nhé: đừng bao giờ thử thách chiếc mõm bọc thép ấy ngoài tự nhiên, bởi ngoài cuộn băng keo trong phòng cứu hộ chuyên nghiệp ra thì chẳng ai muốn lại gần nơi có lực ép 350.000 PSI trên từng đầu răng đâu! Câu hỏi dành cho đội kỹ thuật hôm nay: bạn ấn tượng với con số 3.700 PSI hay cú lật kèo bị cuộn băng keo khóa miệng hơn?". Bố cục: Biển báo an toàn màu vàng đặt giữa chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng và vị khách tham quan đeo mũ bảo hộ đứng nhìn từ xa ngoài bờ rào bảo vệ.
```
</details>

<details><summary>L39</summary>

```text
HÌNH L39 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã! Cả đội kỹ thuật hãy tắt máy đo đầm lầy ngay lập tức và hướng màn hình sonar ra ngoài đại dương sâu thẳm! Một BÓNG ĐEN KHỔNG LỒ dài 30m nặng tới 150 tấn vừa lướt qua đáy biển khiến cả chiếc tàu ngầm nghiên cứu trông nhỏ như hạt đậu!". Bố cục: Cảnh teaser Tập 53 cực kỳ bí ẩn: màn hình radar sonar đại dương sâu thẳm hiện lên BÓNG ĐEN KHỔNG LỒ dài 30m nặng 150 tấn lướt qua khiến tàu ngầm nghiên cứu nhỏ xíu như hạt đậu kèm dấu hỏi vàng. KHÔNG có chú cá sấu nước mặn đeo kính kỹ sư trong cảnh này.
```
</details>

<details><summary>L40</summary>

```text
HÌNH L40 (16:9 ngang, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bên trong lồng ngực vĩ đại của gã khổng lồ tập 53 chứa một trái tim nặng tới 180kg — nặng ngang một chiếc xe máy phân khối lớn — nhưng mỗi khi lặn sâu kiếm ăn, trái tim ấy bỗng giảm nhịp xuống chỉ còn đập hai lần mỗi phút! Vậy nhưng sinh vật to lớn nhất lịch sử Trái Đất ấy lại sống bằng cách nuốt những con mồi bé xíu chỉ bằng đốt ngón tay! Bạn đoán được bóng đen đại dương bí ẩn tập sau là ai chưa? Hãy bình luận đáp án ngay bên dưới nhé!". Bố cục: Cảnh teaser Tập 53: bên trong bóng đen khổng lồ đại dương phát sáng hình TRÁI TIM nặng 180kg to ngang xe máy nhưng trên màn hình điện tâm đồ tim chỉ nháy chậm chạp đúng 2 nhịp mỗi phút bên cạnh đám sinh vật bé xíu như đốt ngón tay. KHÔNG có chú cá sấu nước mặn đeo kính kỹ sư trong cảnh này.
```
</details>

<details><summary>S01</summary>

```text
HÌNH S01 (DỌC 9:16, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Cá Sấu Nước Mặn sở hữu lực cắn mạnh nhất từng đo được trên hành tinh: 3.700 PSI,". Bố cục: chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng vươn mình khỏi mặt nước đầm lầy gầm vang làm đồng hồ áp suất bên cạnh nhảy vọt lên mức 3.700 PSI rực lửa.
```
</details>

<details><summary>S02</summary>

```text
HÌNH S02 (DỌC 9:16, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "mạnh gấp đôi sư tử và gần 20 lần lực cắn của con người!". Bố cục: Bảng so sánh hài hước: hàm của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng ép mạnh gấp đôi sư tử và gấp 20 lần người đang gồng cắn hạt dẻ.
```
</details>

<details><summary>S03</summary>

```text
HÌNH S03 (DỌC 9:16, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Với thân hình bọc giáp dài tới 6m nặng hơn 1 tấn, nó chỉ cần ngoạm hàm răng hình nón rồi xoay tròn 360° là xé toạc con mồi ngay trong nước!". Bố cục: chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng dài 6m nặng 1 tấn thực hiện cú xoay tròn 360° giữa xoáy nước xanh dương trông như mũi khoan khổng lồ.
```
</details>

<details><summary>S04</summary>

```text
HÌNH S04 (DỌC 9:16, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Ấy vậy mà... tạo hóa lại tặng cho cỗ máy hủy diệt này một cú lỗi thiết kế cực kỳ hài hước!". Bố cục: Mặt cắt hộp sọ kỹ thuật của chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng bật nắp lộ lỗi thiết kế hài hước bên trong đầy dấu chấm than vàng.
```
</details>

<details><summary>S05</summary>

```text
HÌNH S05 (DỌC 9:16, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "80% cơ bắp được dồn sạch cho động cơ ĐÓNG hàm, còn nhóm cơ MỞ hàm lên lại yếu xìu đến đáng thương!". Bố cục: Hai khối cơ ĐÓNG hàm 80% phồng to khổng lồ hai bên đầu, đối lập với sợi cơ MỞ hàm bên dưới mỏng tang yếu xìu.
```
</details>

<details><summary>S06</summary>

```text
HÌNH S06 (DỌC 9:16, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Yếu tới mức chỉ 1 cuộn băng keo bạc loại bán ngoài tiệm tạp hóa quấn một vòng quanh mõm cũng đủ khóa chặt bộ hàm mạnh nhất hành tinh khiến nó không há miệng nổi!". Bố cục: 1 cuộn băng keo bạc lăn tới quấn gọn quanh đầu mõm chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng, khóa chặt bộ hàm 3.700 PSI khiến nó chớp mắt ngơ ngác.
```
</details>

<details><summary>S07</summary>

```text
HÌNH S07 (DỌC 9:16, phong cách Bản Vẽ Cơ Khí Đầm Lầy Giáp Thép Đen-Vàng (Armored Swamp Blueprint) và nhân vật chú cá sấu nước mặn đeo kính bảo hộ kỹ sư bọc đinh tán thép; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Đúng là nghịch lý kỹ thuật trớ trêu: đóng cửa bằng búa tạ, nhưng chốt khóa ngoài lại thua đúng một mẩu băng keo!". Bố cục: Bên trái chiếc búa tạ sắt khổng lồ đối diện mẩu băng keo bạc nhỏ bé giữ chặt mõm chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng, khép lại câu chuyện trọn ý.
```
</details>

<details><summary>_first_long</summary>

```text
Tạo hình ảnh (cảnh 1/40 của video YouTube về Cá Sấu Nước Mặn). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Bản Vẽ Cơ Khí Đầm Lầy Đen-Vàng & Khung Giáp Thủy Lực Bọc Thép (Armored Hydraulic Swamp Blueprint): nét mực kỹ thuật sắc nét kết hợp lớp vảy giáp xanh rêu đậm, các chỉ số áp lực màu vàng cam công nghiệp, lò xo thủy lực và bu-lông thép; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng. Nhân vật phụ cố định: cô phát thanh viên phòng đo áp lực cầm micro bảng kiểm định vàng; chú nhân vật hoạt hình ngơ ngác đội nón bảo hộ gãi đầu tròn mắt nhìn; gã khổng lồ cá sấu hoạt hình đeo băng đô đỏ chuẩn bị xoay tròn giữa hồ nước; cô trợ lý kỹ sư cầm kính lúp soi chấm cảm biến đen trên bản vẽ. 
```
</details>

<details><summary>_first_shorts</summary>

```text
Tạo hình ảnh (cảnh 1/7 của video YouTube Shorts về Cá Sấu Nước Mặn). QUY CHUẨN CHUNG cho mọi cảnh: tỉ lệ DỌC 9:16; phong cách Bản Vẽ Cơ Khí Đầm Lầy Đen-Vàng & Khung Giáp Thủy Lực Bọc Thép (Armored Hydraulic Swamp Blueprint): nét mực kỹ thuật sắc nét kết hợp lớp vảy giáp xanh rêu đậm, các chỉ số áp lực màu vàng cam công nghiệp, lò xo thủy lực và bu-lông thép; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú cá sấu nước mặn hoạt hình lực lưỡng mặc áo giáp xanh rêu bọc đinh tán thép, đeo kính bảo hộ kỹ sư màu vàng hổ phách và nụ cười hàm răng nón sáng bóng. Nhân vật phụ: cô phát thanh viên phòng đo áp lực cầm micro bảng kiểm định vàng; chú nhân vật hoạt hình ngơ ngác đội nón bảo hộ gãi đầu tròn mắt nhìn; gã khổng lồ cá sấu hoạt hình đeo băng đô đỏ chuẩn bị xoay tròn giữa hồ nước; cô trợ lý kỹ sư cầm kính lúp soi chấm cảm biến đen trên bản vẽ. 
```
</details>

## 7. SEO

- **title:** Cá Sấu Nước Mặn: Cắn 3.700 PSI Nhưng Thua Cuộn Băng Keo?! | Tập 52
- **hook_paragraph:** Cá Sấu Nước Mặn sở hữu lực cắn mạnh nhất giới động vật còn sống (3.700 PSI — gấp 20 lần người và gấp đôi sư tử) cùng cú xoay tử thần 360°! Nhưng đằng sau bộ giáp 200 triệu năm lại là một 'lỗi thiết kế' cực hài: nhóm cơ MỞ hàm yếu đến mức chỉ một cuộn băng keo cũng đủ khóa miệng nó lại!
- **question:** Bạn ấn tượng hơn với lực cắn kỷ lục 3.700 PSI hay sự thật một cuộn băng keo có thể khóa miệng Cá Sấu Nước Mặn? Và bạn đoán bóng đen dài 30m tim 180kg ở Tập 53 là loài nào?
- **next_teaser:** Tập 53: Sinh vật lớn nhất lịch sử Trái Đất với trái tim 180kg... nhưng khi lặn sâu chỉ đập vỏn vẹn 2 lần mỗi phút!
- **shorts_title:** Lực cắn 3.700 PSI mạnh nhất... nhưng thua 1 cuộn băng keo?! 🐊🔧 #độngvật #cásấunướcmặn
- **shorts_desc:** Cá Sấu Nước Mặn có lực cắn kỷ lục 3.700 PSI và cú xoay 360°, nhưng vì 80-90% cơ dồn để đóng hàm nên chỉ một cuộn băng keo cũng đủ khóa chặt miệng gã khổng lồ này!
- **bullets:** Đo lực thực tế bởi Erickson (2012): kỷ lục 3.700 PSI (16.460 Newton) và 350.000 PSI đầu răng · 80-90% cơ bắp dồn cho động cơ đóng hàm, cơ mở hàm yếu đến mức thua 1 cuộn băng keo · Cơ chế Cú Xoay Tử Thần 360° bù cho bộ răng nón không thể nhai thịt · Mạng lưới 4.000 cảm biến ISO dò gợn sóng và van tim đặc biệt nín thở tới 2 giờ · Bóng đen bí ẩn Tập 53: trái tim 180kg đập chỉ 2 nhịp/phút
- **tags:** cá sấu nước mặn, ca sau nuoc man, saltwater crocodile, lực cắn cá sấu, vũ khí cá sấu, động vật săn mồi, vẽ chuyện hoang dã, thế giới động vật, khoa học động vật, tập 52

## 8. Lệnh tái tạo tập này (theo thứ tự)

```bash
python src/episode/pipeline.py check  projects/tap-52-ca-sau-nuoc-man
python src/episode/pipeline.py tts    projects/tap-52-ca-sau-nuoc-man     # chạy nền; part đã có trong audio/vs/ được giữ
python src/episode/pipeline.py align  projects/tap-52-ca-sau-nuoc-man     # match >= 0.9 mỗi chương
python src/episode/pipeline.py spec   projects/tap-52-ca-sau-nuoc-man     # phải in 'spec OK'
python scripts/audit_beats.py projects/tap-52-ca-sau-nuoc-man              # Image reuse: {} ; mọi hold 3-15s
python src/episode/pipeline.py render projects/tap-52-ca-sau-nuoc-man --force
python scripts/beat_sheet.py projects/tap-52-ca-sau-nuoc-man               # xem renders/beat_audit/sceneXX.jpg
python scripts/hum_probe.py projects/tap-52-ca-sau-nuoc-man/audio/shorts.wav projects/tap-52-ca-sau-nuoc-man/renders/tap-52-ca-sau-nuoc-man_shorts.mp4
python src/episode/pipeline.py qa     projects/tap-52-ca-sau-nuoc-man
python src/episode/pipeline.py seo    projects/tap-52-ca-sau-nuoc-man
python src/episode/episode_doc.py     projects/tap-52-ca-sau-nuoc-man
```
