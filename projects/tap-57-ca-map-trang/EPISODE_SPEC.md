# TẬP 57 — CÁ MẬP TRẮNG · TÀI LIỆU SẢN XUẤT ĐẦY ĐỦ (`tap-57-ca-map-trang`)

> Tài liệu sinh tự động từ dữ liệu thật của tập bằng `python src/episode/episode_doc.py projects/tap-57-ca-map-trang`.
> Dùng nó làm **khuôn mẫu đối chiếu** khi làm lại/làm tập mới: mỗi câu thoại ↔ 1 hình ↔ 1 prompt ↔ sticker chỉ đúng chi tiết.
> Quy trình chuẩn: `.agents/skills/core/episode-production/SKILL.md` · Hướng dẫn tổng: `docs/QUY_TRINH_SAN_XUAT_TAP_CHUAN.md`.

> **Format kể chuyện:** `F7` · **Persona giọng:** `binh_luan_vien` (`docs/strategy/FORMAT_KE_CHUYEN.md`, `docs/HE_THONG_GIONG_DOC_DA_PHONG_CACH.md`).

## 1. Tổng quan & kết quả

| Mục | Giá trị |
|---|---|
| Con vật | Cá Mập Trắng |
| Tiêu đề YouTube | Cá Mập Trắng: Vì Sao Hung Thần 2 Tấn Bỏ Chạy Cả Năm?! \| Tập 57 |
| Video dài | `renders/tap-57-ca-map-trang_long.mp4` — 8:59.3 (539.3s) |
| Shorts | `renders/tap-57-ca-map-trang_shorts.mp4` — 0:40.9 (40.9s) |
| Thumbnail | `renders/tap-57-ca-map-trang_thumbnail.jpg` |
| Số hình | dài 50 beat / 41 ảnh riêng; Shorts 9 beat |
| Giọng | VoiceStudio OmniVoice, clone `assets/voice_refs/adam_funny_ep1.wav`, speed 1.05, steps 32, **tempo dài 1.12**, Shorts tempo tự tính (≥ 1.02) |
| Thời lượng tối thiểu video dài | 08:30.0 (TASTE-61) |

## 2. Nhân vật & quy chuẩn hình

Prompt mở đầu chat Gemini (quy chuẩn chung + nhân vật cố định) đã dùng thật:

```text
Tạo hình ảnh (cảnh 1/41 của video YouTube về Cá Mập Trắng). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Bình Luận Trực Tiếp Đấu Trường Biển Sâu & Bảng Điểm Thể Thao Retro (Deep-Sea Arena Sports Broadcast & Scoreboard Ink): nét vẽ thể thao kịch tính sắc sảo kết hợp bảng tỷ số xanh navy - vàng gold, vạch sân vận động đại dương và mũi tên chiến thuật cam rực; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng. Nhân vật phụ cố định: anh bình luận viên thể thao đeo tai nghe micro đứng trên bục bình luận đại dương xanh; chú nhân vật hoạt hình ngơ ngác đội mũ cổ động viên giơ cờ hỏi ngạc nhiên; cụ già khán giả râu trắng cầm cặp kính xem rạp phim hàm cá mập lo lắng. 
```

Prompt các hình sau theo mẫu: `HÌNH Lxx (16:9 ngang, cùng quy chuẩn comic 2D whiteboard và cùng nhân vật …; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "<câu>". Bố cục: <TRÁI/GIỮA/PHẢI, ai làm gì, biểu cảm, đạo cụ hình ảnh hóa con số>`

## 3. Lời đọc đưa vào VoiceStudio (nguyên văn, có tag cảm xúc)

Tag chỉ dành cho giọng đọc, **không bao giờ hiện trên phụ đề** (pipeline tự bỏ). Số đọc bằng chữ, phụ đề hiện số qua `display_fix`.

### scene01 — CÚ CHẠY MẤT TĂM
*Thẻ chương:* SÁT THỦ 2 TẤN RỜI SÂN CHỈ SAU VÀI GIỜ

*Badge:* `KHAI MẠC ĐẤU TRƯỜNG` · *mood mặc định:* `don_dap`

**Part 0** → `audio/vs/scene01_p0.wav` (250 ký tự) · mood `don_dap`

```text
Chào mừng toàn thể khán giả đã quay lại khán đài bình luận trực tiếp trận thư hùng đỉnh cao của đại dương! Hôm nay chúng ta không xem đá bóng trên cỏ đâu mà đặt ngay máy quay dưới đáy sân vận động lạnh buốt ngoài khơi đảo Farallon và bờ biển Nam Phi!
```
**Part 1** → `audio/vs/scene01_p1.wav` (337 ký tự) · mood `hao_hung`

```text
[surprise-oh] Ở góc khán đài màu xanh thẫm là đương kim vô địch phòng vé Hollywood suốt nhiều thập kỷ: Cá Mập Trắng vĩ đại! Dài tới sáu mét, nặng hai tấn với hơn ba trăm chiếc răng tam giác bén ngót, ngài vẫn tự hào mang danh hiệu tối cao — nhưng hôm nay giới bình luận thể thao gọi ngài bằng biệt danh đầy kịch tính: Vua Biển Trốn Chạy!
```
**Part 2** → `audio/vs/scene01_p2.wav` (142 ký tự) · 🎭 cameo `phat_thanh_vien`

```text
Khoan đã anh bình luận viên ơi! Con cá mập trắng khét tiếng ăn thịt hung dữ nhất biển cả mà lại đi bỏ chạy mất dép như võ sĩ sợ đòn là sao ạ?!
```
**Part 3** → `audio/vs/scene01_p3.wav` (165 ký tự) · mood `bi_hai`

```text
[laughter] Câu hỏi quá chí mạng luôn đồng nghiệp ơi! Nếu chỉ xem phim ảnh thì ai cũng tưởng Vua Biển Trốn Chạy bất khả chiến bại, đánh đâu thắng đó không có đối thủ.
```
**Part 4** → `audio/vs/scene01_p4.wav` (207 ký tự) · mood `tram_bi_an`

```text
Thế nhưng bảng dữ liệu truyền hình trực tiếp thu từ các con chip định vị vệ tinh ngoài đảo Farallon năm hai ngàn không trăm lẻ chín lại ghi nhận một vụ bỏ trận tập thể điên rồ nhất lịch sử thể thao tự nhiên!
```
**Part 5** → `audio/vs/scene01_p5.wav` (282 ký tự) · mood `hao_hung`

```text
Hãy thắt chặt dây an toàn trên ghế bình luận đi quý vị: ngay sau tiếng còi khai cuộc, chúng ta sẽ tua chậm từng hiệp đấu để giải mã bộ trang bị tối tân của võ sĩ hai tấn này... và danh tính cặp sát thủ đen trắng từng khiến nhà vua đại dương hoảng loạn rút lui không kèn không trống!
```
**Part 6** → `audio/vs/scene01_p6.wav` (223 ký tự) · mood `hao_hung`

```text
Để quý vị dễ hình dung quy mô thể chất, nếu dựng thẳng Vua Biển Trốn Chạy cạnh một chiếc xe buýt mini thì chiều dài sáu mét của nó vẫn nhỉnh hơn hẳn cùng bộ vây đuôi hình trăng khuyết đẩy nước mạnh như chân vịt tàu cao tốc!
```
**Part 7** → `audio/vs/scene01_p7.wav` (183 ký tự) · mood `tram_bi_an`

```text
Và điểm đặc biệt của đội quân Cá Mập Trắng chính là đôi mắt đen láy tưởng vô hồn nhưng thực ra luôn xoay đảo liên tục để quan sát kỹ con mồi trước khi quyết định tấn công hay rút lui!
```

### scene02 — KIỂM TRA CHỈ SỐ VUA BIỂN
*Thẻ chương:* CẢM BIẾN ĐỌC NHỊP TIM DƯỚI CÁT

*Badge:* `HIỆP 1 · CHỈ SỐ VŨ KHÍ` · *mood mặc định:* `hao_hung`

**Part 0** → `audio/vs/scene02_p0.wav` (189 ký tự) · mood `hao_hung`

```text
Tiếng còi hiệp một vang lên! Trước khi nói chuyện thua trận, hãy công tâm nhìn lại bảng chỉ số thể lực khủng khiếp của Vua Biển Trốn Chạy! Nó không hề yếu chút nào đâu thưa quý vị khán giả!
```
**Part 1** → `audio/vs/scene02_p1.wav` (249 ký tự) · mood `don_dap`

```text
Nhìn vào khoang miệng ngài kìa: ba trăm chiếc răng cưa hình tam giác dài tới bảy xăng-ti-mét xếp thành nhiều hàng liên tiếp! Hễ chiếc răng phía trước bị sứt khi va chạm xương hải cẩu thì chiếc dự bị phía sau lập tức trượt lên thế chỗ trong vài ngày!
```
**Part 2** → `audio/vs/scene02_p2.wav` (345 ký tự) · mood `nghiem_trang_gia`

```text
Không dừng lại ở bộ hàm siêu bén, chiếc mõm nhọn của Vua Biển Trốn Chạy còn được tích hợp hàng trăm lỗ nhỏ chứa đầy chất nhầy gọi là cơ quan cảm biến Lorenzini! Chỉ cần một chú hải cẩu hay con cá đang nấp dưới lớp cát biển co cơ hoặc đập tim phát ra xung điện nhỏ bằng vài phần tỷ vôn, hệ thống radar sinh học đó bắt sóng nét căng ngay tức khắc!
```
**Part 3** → `audio/vs/scene02_p3.wav` (254 ký tự) · mood `don_dap`

```text
Và cú bứt tốc đánh úp từ dưới lên mới thực sự là thương hiệu làm nên tên tuổi của ngài! Nhờ bó cơ lưng giữ thân nhiệt ấm hơn nước biển tới mười bốn độ C, Vua Biển Trốn Chạy lao thẳng từ đáy sâu như một quả ngư lôi ở tốc độ năm mươi sáu ki-lô-mét mỗi giờ!
```
**Part 4** → `audio/vs/scene02_p4.wav` (243 ký tự) · mood `hao_hung`

```text
[surprise-wa] Với đà lao kinh hồn đó, cả khối thịt nặng hai tấn bật tung lên khỏi mặt sóng cao tới ba mét giữa không trung để tung cú đớp gọn gàng! Mạnh mẽ là thế — ấy vậy mà vừa bước sang hiệp hai, cả sân vận động đại dương bỗng nhiên im bặt!
```
**Part 5** → `audio/vs/scene02_p5.wav` (191 ký tự) · mood `don_dap`

```text
Thậm chí các nhà giải phẫu học còn đếm được trong suốt cả cuộc đời chiến đấu kéo dài hàng chục năm, một chú Cá Mập Trắng có thể thay rụng từ hai mươi ngàn tới ba mươi ngàn chiếc răng sắc lẹm!
```
**Part 6** → `audio/vs/scene02_p6.wav` (178 ký tự) · mood `hao_hung`

```text
Lớp sụn nhẹ thay cho xương nặng giúp cơ thể hai tấn xoay trở cực kỳ linh hoạt dưới nước sâu, biến nó thành cỗ máy săn mồi hiệu suất bậc nhất từng tồn tại suốt hàng triệu năm qua!
```
**Part 7** → `audio/vs/scene02_p7.wav` (170 ký tự) · mood `nghiem_trang_gia`

```text
Không dừng lại ở khứu giác siêu nhạy ngửi được mùi dầu cá pha loãng hàng cây số, bộ vây ngực lớn của ngài hoạt động hệt đôi cánh tàu lượn giữ thăng bằng cực kỳ chuẩn xác!
```

### scene03 — HỒ SƠ ĐỊNH VỊ ĐẢO FARALLON 2009
*Thẻ chương:* BIỆT TĂM GẦN CẢ NĂM CHỈ VÌ MỘT ĐỘI KHÁCH

*Badge:* `HIỆP 2 · SỰ KIỆN FARALLON` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene03_p0.wav` (237 ký tự) · mood `tram_bi_an`

```text
Bước vào hiệp hai đầy kịch tính: năm hai ngàn không trăm lẻ chín, các nhà khoa học hải dương học gắn thiết bị định vị lên hàng loạt cá thể Vua Biển Trốn Chạy đang dự tiệc hải cẩu voi béo múp quanh hòn đảo Farallon gần bờ biển California!
```
**Part 1** → `audio/vs/scene03_p1.wav` (296 ký tự) · mood `don_dap`

```text
Mọi ngày khu vực này là 'nhà hàng năm sao' đông đúc bậc nhất của hàng chục chiến binh cá mập trắng to lớn. Thế nhưng chỉ một buổi sáng, radar vệ tinh bỗng ghi nhận đôi vây lưng đen trắng khổng lồ tiến vào rìa sân vận động — đúng rồi quý vị ơi, đội khách chính là Cá Voi Sát Thủ ở Tập ba mươi lăm!
```
**Part 2** → `audio/vs/scene03_p2.wav` (123 ký tự) · mood `bi_hai`

```text
Đoán xem phản ứng của toàn bộ dàn siêu sao cá mập trắng lúc ấy ra sao? Có hợp sức dàn trận bảo vệ lãnh thổ không? Không hề!
```
**Part 3** → `audio/vs/scene03_p3.wav` (260 ký tự) · mood `don_dap`

```text
[surprise-oh] Chỉ trong vòng vài giờ đồng hồ kể từ lúc bầy Cá Voi Sát Thủ lướt ngang qua, TẤT CẢ mọi con cá mập trắng có gắn chíp định vị đều lập tức nhấn ga bơi thẳng ra khơi xa hàng trăm cây số... và bỏ trống hoàn toàn bàn tiệc hải cẩu suốt gần một năm trời!
```
**Part 4** → `audio/vs/scene03_p4.wav` (128 ký tự) · 🎭 cameo `chu_ngo_ngac`

```text
Ủa bình luận viên ơi, sao bầy cá mập trắng to khỏe như thế mà không con nào dám ở lại đấu một hiệp thử sức xem ai thắng hả chú?!
```
**Part 5** → `audio/vs/scene03_p5.wav` (322 ký tự) · mood `bi_hai`

```text
[laughter] Bởi vì trong thế giới hoang dã, anh bạn ngơ ngác ơi, đội nào biết rõ mình không có cửa thắng thì chạy trước một năm luôn là chiến thuật giữ mạng thông minh nhất! Chúng thà nhịn bữa tiệc hải cẩu béo bở chứ nhất quyết không đánh cược mạng sống với đội quân cá voi nặng gấp ba lần và thông minh bậc nhất đại dương!
```
**Part 6** → `audio/vs/scene03_p6.wav` (279 ký tự) · mood `tram_bi_an`

```text
Điều khiến giới khoa học kinh ngạc hơn nữa là bằng cách phân tích dữ liệu vệ tinh nhiều năm liên tiếp, họ nhận ra ngay cả khi bầy Cá Voi Sát Thủ chỉ bơi lướt qua chớp nhoáng chứ chưa hề săn giết con nào ở Farallon, mùi hương và sóng âm cảnh báo cũng đủ đẩy sạch dàn Cá Mập Trắng!
```
**Part 7** → `audio/vs/scene03_p7.wav` (161 ký tự) · mood `bi_hai`

```text
Nghĩa là ký ức tiến hóa cảnh giác trước Cá Voi Sát Thủ đã ăn sâu vào bản năng sinh tồn của loài cá mập trắng tới mức thà bỏ ăn cả mùa còn hơn đứng lại chạm trán!
```

### scene04 — BÍ KÍP LẬT NGỬA TẠI NAM PHI
*Thẻ chương:* TRẠNG THÁI TÊ LIỆT BẤT ĐỘNG TRƯƠNG LỰC

*Badge:* `HIỆP 3 · CẶP BÀI TRÙNG NAM PHI` · *mood mặc định:* `don_dap`

**Part 0** → `audio/vs/scene04_p0.wav` (272 ký tự) · mood `don_dap`

```text
Nhưng câu chuyện ở đảo Farallon mới chỉ là màn khởi động nhẹ! Hãy chuyển ngay máy quay trực tiếp sang vùng biển Nam Phi từ năm hai ngàn mười bảy đến năm hai ngàn không trăm hai mươi hai để chứng kiến cặp tiền đạo sát thủ nổi tiếng nhất thế giới mang tên Port và Starboard!
```
**Part 1** → `audio/vs/scene04_p1.wav` (190 ký tự) · mood `hao_hung`

```text
Hai chú Cá Voi Sát Thủ đực có chiếc vây lưng đổ rạp sang trái và sang phải đặc trưng này đã biến Vua Biển Trốn Chạy từ kẻ săn mồi đỉnh cao trở thành món 'hộp cơm đặc sản' ngay giữa ban ngày!
```
**Part 2** → `audio/vs/scene04_p2.wav` (232 ký tự) · mood `don_dap`

```text
Hãy nhìn cách cặp sát thủ phối hợp chiến thuật cực kỳ quái chiêu trong pha quay chậm VAR! Đầu tiên, một con húc mạnh vào mạn sườn Vua Biển Trốn Chạy để cắt đứt đà bơi, rồi ngay lập tức dùng đầu và vây lật ngửa bụng đối thủ lên trời!
```
**Part 3** → `audio/vs/scene04_p3.wav` (311 ký tự) · mood `nghiem_trang_gia`

```text
[surprise-wa] Đòn lật ngửa này đánh trúng đúng huyệt tử sinh học của loài cá mập mang tên trạng thái bất động trương lực! Chỉ cần bị lật ngửa bụng lên trên, toàn bộ hệ thần kinh của Vua Biển Trốn Chạy lập tức rơi vào trạng thái đơ cứng hôn mê trong suốt gần mười lăm phút không phản kháng nổi một cái quẫy đuôi!
```
**Part 4** → `audio/vs/scene04_p4.wav` (277 ký tự) · mood `tram_bi_an`

```text
Và hành động tiếp theo mới khiến hàng triệu khán giả sửng sốt: cặp Port và Starboard rạch một đường cực kỳ chuẩn xác ngay dưới vây ngực để lấy trọn vẹn ĐÚNG LÁ GAN giàu dầu squalene chiếm gần một phần ba trọng lượng cơ thể cá mập, rồi bỏ nguyên phần thân còn lại chẳng thèm ăn!
```
**Part 5** → `audio/vs/scene04_p5.wav` (184 ký tự) · mood `bi_hai`

```text
Khán giả ngoài đời cũng hay ví von hài hước cảnh này giống như việc mở cả hộp bánh trung thu sang trọng nhưng chỉ ăn đúng phần nhân trứng muối béo ngậy nhất rồi bỏ hết phần vỏ lại vậy!
```
**Part 6** → `audio/vs/scene04_p6.wav` (273 ký tự) · mood `nghiem_trang_gia`

```text
Vì sao cặp Port và Starboard lại mê mẩn lá gan của Vua Biển Trốn Chạy đến vậy? Vì trong đại dương thiếu lớp mỡ dày dưới da như hải cẩu, toàn bộ năng lượng dự trữ của cá mập đều dồn vào lá gan khổng lồ chứa đầy dầu squalene giàu năng lượng gấp nhiều lần thịt cá bình thường!
```
**Part 7** → `audio/vs/scene04_p7.wav` (203 ký tự) · mood `don_dap`

```text
Thậm chí các nhà hải dương học Nam Phi còn phát hiện sau nhiều vụ tấn công của cặp Port và Starboard, cả ngành du lịch lặn lồng xem cá mập ở vịnh Gansbaai bỗng vắng bóng cá mập trắng suốt nhiều năm liền!
```
**Part 8** → `audio/vs/scene04_p8.wav` (220 ký tự) · mood `tram_bi_an`

```text
Hơn thế nữa, chính bản năng lặn tránh và truyền tin cảnh báo cực nhanh của Cá Mập Trắng còn giúp các nhà sinh học đại dương nhận ra cấu trúc mạng lưới xã hội bí ẩn dưới biển sâu phức tạp hơn rất nhiều so với suy nghĩ cũ!
```

### scene05 — 100 TRIỆU CÁ MẬP VS 10 NGƯỜI
*Thẻ chương:* SỰ THẬT PHÍA SAU CHIẾC LỒNG THÉP

*Badge:* `HIỆP PHỤ · BÓC PHỐT HOLLYWOOD` · *mood mặc định:* `bi_hai`

**Part 0** → `audio/vs/scene05_p0.wav` (251 ký tự) · mood `nghiem_trang_gia`

```text
Và trong hiệp phụ hôm nay, ban bình luận xin phép giải đáp một thắc mắc cực nóng mà hàng chục ngàn người xem bình luận suốt bao năm nay: liệu Vua Biển Trốn Chạy có thật sự là 'quái vật khát máu chuyên rình săn con người' như phim Hàm Cá Mập hay không?
```
**Part 1** → `audio/vs/scene05_p1.wav` (129 ký tự) · 🎭 cameo `ong_gia_ke`

```text
Này bình luận viên ơi, ông thấy trên phim con cá mập cứ húc rầm rầm vào lồng sắt thợ lặn rồi nhai người rào rạo, ghê quá cháu ơi!
```
**Part 2** → `audio/vs/scene05_p2.wav` (263 ký tự) · mood `bi_hai`

```text
[laughter] Cụ ơi, thống kê khoa học toàn cầu sẽ khiến cả khán đài phải giật mình đảo ngược tỷ số đấy ạ! Trung bình mỗi năm trên toàn thế giới chỉ ghi nhận khoảng dưới mười ca tử vong do cá mập cắn — ít hơn cả số người gặp tai nạn vì rơi dừa hay chụp ảnh tự sướng!
```
**Part 3** → `audio/vs/scene05_p3.wav` (252 ký tự) · mood `hao_hung`

```text
Phần lớn các cú táp nhầm xảy ra là do người lướt ván nằm sấp chèo tay trên mặt sóng trông góc nhìn từ dưới lên giống hệt hình bóng chú hải cẩu! Hầu hết cá mập trắng sau một nhát thử nhận ra đây không phải món thịt mỡ quen thuộc liền nhả ra bơi đi ngay!
```
**Part 4** → `audio/vs/scene05_p4.wav` (287 ký tự) · mood `tram_bi_an`

```text
Trong khi ngược lại trên bảng tỷ số tàn khốc của nhân loại: mỗi năm con người chúng ta đánh bắt tới gần MỘT TRĂM TRIỆU con cá mập đủ loại chỉ để lấy vây và dầu gan! Nếu xét sòng phẳng xem ai mới là kẻ đáng sợ thật sự thì Vua Biển Trốn Chạy mới là đội bóng đang lâm vào nguy cơ bị xóa sổ!
```
**Part 5** → `audio/vs/scene05_p5.wav` (244 ký tự) · mood `hao_hung`

```text
Thậm chí các nhà nghiên cứu còn phát hiện Vua Biển Trốn Chạy biết vượt đại dương hàng ngàn cây số tới vùng 'Quán cà phê Cá Mập Trắng' bí ẩn giữa Thái Bình Dương để giao lưu kiếm ăn, chứ chẳng hề quanh quẩn bãi tắm chỉ để rình người như lời đồn!
```
**Part 6** → `audio/vs/scene05_p6.wav` (223 ký tự) · mood `hao_hung`

```text
Ngoài ra, tuổi thọ thật sự của Cá Mập Trắng ngoài tự nhiên từng làm giới sinh học sững sờ: phân tích đồng vị phóng xạ trong đốt sống chứng minh chúng có thể sống tới bảy mươi năm hoặc hơn — lâu ngang tuổi thọ một con người!
```
**Part 7** → `audio/vs/scene05_p7.wav` (178 ký tự) · mood `am_ap`

```text
Mỗi cú sinh sản của cá mập trắng mẹ cũng vô cùng chật vật khi phải mang thai tới mười hai đến mười tám tháng mới sinh được vài chú cá con dài chừng một mét rưỡi tự lập hoàn toàn!
```

### scene06 — KHÉP LẠI TRẬN ĐẤU & BÓNG ĐEN AMAZON TẬP 58
*Thẻ chương:* VUỐT DÀI BẰNG GẤU XÁM TRÊN TÁN RỪNG

*Badge:* `BẾ MẠC · TỔNG KẾT TỶ SỐ` · *mood mặc định:* `am_ap`

**Part 0** → `audio/vs/scene06_p0.wav` (233 ký tự) · mood `am_ap`

```text
Tiếng còi mãn cuộc vang lên! Trận đấu hôm nay cho thấy dù mang biệt danh Vua Biển Trốn Chạy trước bầy Cá Voi Sát Thủ quá tầm, Cá Mập Trắng vẫn là kiến trúc sư giữ cân bằng tuyệt vời cho hệ sinh thái đại dương suốt hàng triệu năm qua!
```
**Part 1** → `audio/vs/scene06_p1.wav` (219 ký tự) · mood `am_ap`

```text
Theo bạn, nếu hai chú Vua Biển Trốn Chạy trưởng thành phối hợp chiến thuật cùng nhau thì liệu có xoay chuyển nổi thế trận trước cặp Port và Starboard không? Hãy bình luận đội hình dự đoán của bạn ngay dưới khán đài nhé!
```
**Part 2** → `audio/vs/scene06_p2.wav` (252 ký tự) · mood `tram_bi_an`

```text
[surprise-oh] KHOAN ĐÃ! Bộ phận kỹ thuật vừa nối đường dây từ xưởng chế tác vũ khí giữa rừng rậm Amazon để chuẩn bị cho Tập năm mươi tám! Trên màn hình radar vừa hiện lên BÓNG ĐEN CỦA MỘT CHIẾN BINH BIẾT BAY khổng lồ ẩn mình trên ngọn cây cao chót vót!
```
**Part 3** → `audio/vs/scene06_p3.wav` (343 ký tự) · mood `tram_bi_an`

```text
Bóng đen bí ẩn này sở hữu khuôn mặt lông xòe rộng như đĩa ăng-ten thu âm thanh... và cặp móng vuốt sau dài tới mười ba xăng-ti-mét — TO NGANG MÓNG GẤU XÁM BẮC MỸ dùng để bóp nát xương và nhấc bổng cả khỉ lẫn con lười ngay giữa không trung! Bạn đoán xem cỗ máy săn mồi trên tán rừng Tập năm mươi tám là loài chim nào? Bình luận đáp án ngay nhé!
```

### Shorts → `audio/vs/shorts.wav`

```text
[surprise-oh] Kẻ săn mồi khiến cả thế giới khiếp sợ dài sáu mét nặng hai tấn với ba trăm chiếc răng tam giác... lại bỏ chạy biệt tăm cả năm trời chỉ vì nhìn thấy một đôi vây lưng màu đen trắng! Hung thần bị dọa sợ đó chính là Cá Mập Trắng! Năm hai ngàn không trăm lẻ chín tại đảo Farallon, thiết bị định vị ghi nhận toàn bộ cá mập trắng đồng loạt bỏ chạy ngay trong vài giờ sau khi Cá Voi Sát Thủ xuất hiện! [laughter] Thậm chí ở Nam Phi, cặp Cá Voi Sát Thủ tên Port và Starboard còn nắm thóp được tử huyệt của Cá Mập Trắng: chúng lật ngửa con cá mập khiến nó rơi vào trạng thái tê liệt đơ cứng rồi phẫu thuật lấy đúng... lá gan béo chiếm gần một phần ba cơ thể và bỏ phần thịt còn lại! Đúng là núi cao còn có núi cao hơn giữa lòng đại dương!
```

**Whisper prompt:** `Cá Mập Trắng, Vua Biển Trốn Chạy, Farallon, Port, Starboard, Cá Voi Sát Thủ, Tập 35, Lorenzini, squalene, 300 răng, 2 tấn, 100 triệu`

**display_fix (chữ đọc → chữ hiện trên phụ đề):**

| Lời đọc | Phụ đề |
|---|---|
| Tập năm mươi bảy | Tập 57 |
| Tập năm mươi tám | Tập 58 |
| Tập ba mươi lăm | Tập 35 |
| năm mươi tám | 58 |
| năm mươi bảy | 57 |
| ba mươi lăm | 35 |
| năm hai ngàn không trăm lẻ chín | năm 2009 |
| hai ngàn không trăm lẻ chín | 2009 |
| năm hai ngàn không trăm hai mươi hai | năm 2022 |
| hai ngàn không trăm hai mươi hai | 2022 |
| sáu mét | 6m |
| hai tấn | 2 tấn |
| ba trăm chiếc răng | 300 chiếc răng |
| bảy xăng-ti-mét | 7cm |
| mười bốn độ C | 14°C |
| năm mươi sáu ki-lô-mét mỗi giờ | 56km/h |
| ba mét | 3m |
| mười lăm phút | 15 phút |
| một phần ba | 1/3 |
| một trăm triệu | 100 triệu |
| mười người | 10 người |
| hai mươi lăm phần trăm | 25% |
| ba mươi phần trăm | 30% |
| mười ba xăng-ti-mét | 13cm |
| hai ngàn | 2.000 |
| ba trăm | 300 |
| hàng triệu năm | hàng triệu năm |
| một năm | 1 năm |
| mười bảy | 17 |
| MỘT TRĂM TRIỆU | 100 triệu |
| mười ca | 10 ca |
| hai mươi lăm ngàn | 25.000 |
| ba trăm ngàn | 300.000 |
| hai ngàn cây số | 2.000km |
| năm mươi | 50 |
| hai mươi ngàn | 20.000 |
| ba mươi ngàn | 30.000 |
| bảy mươi năm | 70 năm |
| mười hai đến mười tám tháng | 12-18 tháng |
| mười hai | 12 |
| mười tám | 18 |

## 4. Phân cảnh video dài — từng beat

Cột *Lời thoại lúc hình hiện* lấy từ `audio/long_words_fixed.json` (đúng những chữ giọng đọc nói khi hình trên màn hình). Sticker: `giá trị · nhãn · bên/y · target[x,y]` (tỉ lệ 0..1 trên ảnh gốc, là điểm mũi tên chỉ vào).

### scene01 · CÚ CHẠY MẤT TĂM · 91.0s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:11.9 (11.9s) | L01 | Chào mừng toàn thể khán giả đã quay lại khán đài bình luận trực tiếp trận thư hùng đỉnh cao của đại dương! Hôm nay chúng ta không xem đá bóng trên cỏ đâu mà đặt ngay máy quay dưới đáy sân vận động lạnh buốt ngoài khơi đảo Farallon và bờ biển Nam Phi! |  | Sân vận động thể thao đáy biển rực ánh đèn pha vàng xanh: anh bình luận viên thể thao đeo tai nghe micro đứng trên bục bình luận đại dương xanh cầm micro bình luận hào hứng trước bảng tỷ số điện tử lớn ngoài đảo Farallon. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này. |
| b02 | 00:11.9–00:20.6 (8.7s) | L02 | Ở góc khán đài màu xanh thẫm là đương kim vô địch phòng vé Hollywood suốt nhiều thập kỷ: Cá Mập Trắng vĩ đại! Dài tới 6m, nặng 2 tấn với hơn 300 | **6M - 2 TẤN** · 300 răng tam giác bén · L/320 · [0.42, 0.5] | Khán đài góc xanh đón chào chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng dài 6m nặng 2 tấn khoe 300 chiếc răng tam giác bén ngót cùng chiếc cúp vô địch phòng vé Hollywood. |
| b03 | 00:20.6–00:29.7 (9.1s) | L02 | chiếc răng tam giác bén ngót, ngài vẫn tự hào mang danh hiệu tối cao — nhưng hôm nay giới bình luận thể thao gọi ngài bằng biệt danh đầy kịch tính: Vua Biển Trốn Chạy! |  | Khán đài góc xanh đón chào chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng dài 6m nặng 2 tấn khoe 300 chiếc răng tam giác bén ngót cùng chiếc cúp vô địch phòng vé Hollywood. |
| b04 | 00:29.7–00:36.9 (7.2s) | L03 | Khoan đã anh bình luận viên ơi! Con cá mập trắng khét tiếng ăn thịt hung dữ nhất biển cả mà lại đi bỏ chạy mất dép như võ sĩ sợ đòn là sao ạ?! |  | BÊN TRÁI là anh bình luận viên thể thao đeo tai nghe micro đứng trên bục bình luận đại dương xanh đồng nghiệp tròn mắt hỏi; BÊN PHẢI là hình bóng võ sĩ cá mập chạy thục mạng rời bỏ chiếc đai vô địch trên sàn đấu. |
| b05 | 00:36.9–00:44.8 (8.0s) | L04 | Câu hỏi quá chí mạng luôn đồng nghiệp ơi! Nếu chỉ xem phim ảnh thì ai cũng tưởng Vua Biển Trốn Chạy bất khả chiến bại, đánh đâu thắng đó không có đối thủ. |  | Tấm áp phích phim Hollywood vẽ cá mập hung dữ bị mũi tên phân tích thể thao gạch chéo phản bác hài hước. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này. |
| b06 | 00:44.8–00:55.0 (10.2s) | L05 | Thế nhưng bảng dữ liệu truyền hình trực tiếp thu từ các con chip định vị vệ tinh ngoài đảo Farallon năm 2009 lại ghi nhận một vụ bỏ trận tập thể điên rồ nhất lịch sử thể thao tự nhiên! | **NĂM 2009** · dữ liệu chip Farallon · R/330 · [0.58, 0.5] | Màn hình VAR năm 2009 gắn vệ tinh trên đảo Farallon hiện biểu đồ những dấu chấm cá mập lao thẳng ra xa khỏi đấu trường. |
| b07 | 00:55.0–01:02.1 (7.1s) | L06 | Hãy thắt chặt dây an toàn trên ghế bình luận đi quý vị: ngay sau tiếng còi khai cuộc, chúng ta sẽ tua chậm từng hiệp đấu để giải mã |  | Trọng tài thổi còi vang dội khai cuộc trận đấu: BÊN TRÁI chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng khởi động găng tay đấm bốc; BÊN PHẢI bóng hai vây lưng đen trắng ẩn hiện trong sương nước. |
| b08 | 01:02.1–01:09.9 (7.8s) | L06 | bộ trang bị tối tân của võ sĩ 2 tấn này... và danh tính cặp sát thủ đen trắng từng khiến nhà vua đại dương hoảng loạn rút lui không kèn không trống! |  | Trọng tài thổi còi vang dội khai cuộc trận đấu: BÊN TRÁI chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng khởi động găng tay đấm bốc; BÊN PHẢI bóng hai vây lưng đen trắng ẩn hiện trong sương nước. |
| b09 | 01:09.9–01:20.1 (10.2s) | L07 | Để quý vị dễ hình dung quy mô thể chất, nếu dựng thẳng Vua Biển Trốn Chạy cạnh một chiếc xe buýt mini thì chiều dài 6m của nó vẫn nhỉnh hơn hẳn cùng bộ vây đuôi hình trăng khuyết đẩy nước |  | chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng dài 6m nằm cạnh chiếc xe buýt mini trên nền sân vận động đại dương với bộ vây đuôi trăng khuyết sắc nét. |
| b10 | 01:20.1–01:31.0 (10.9s) | L07 | mạnh như chân vịt tàu cao tốc! Và điểm đặc biệt của đội quân Cá Mập Trắng chính là đôi mắt đen láy tưởng vô hồn nhưng thực ra luôn xoay đảo liên tục để quan sát kỹ con mồi trước khi quyết định tấn công hay rút lui! |  | chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng dài 6m nằm cạnh chiếc xe buýt mini trên nền sân vận động đại dương với bộ vây đuôi trăng khuyết sắc nét. |

### scene02 · KIỂM TRA CHỈ SỐ VUA BIỂN · 89.6s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:10.2 (10.2s) | L08 | Tiếng còi hiệp một vang lên! Trước khi nói chuyện thua trận, hãy công tâm nhìn lại bảng chỉ số thể lực khủng khiếp của Vua Biển Trốn Chạy! Nó không hề yếu chút nào đâu thưa quý vị khán giả! |  | Bảng chỉ số hiệp 1: chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng bước lên sàn kiểm tra sức mạnh với thông số thể lực phát sáng xanh navy và vàng gold. |
| b02 | 00:10.2–00:23.9 (13.7s) | L09 | Nhìn vào khoang miệng ngài kìa: 300 chiếc răng cưa hình tam giác dài tới 7cm xếp thành nhiều hàng liên tiếp! Hễ chiếc răng phía trước bị sứt khi va chạm xương hải cẩu thì chiếc dự bị phía sau lập tức trượt lên thế chỗ trong vài ngày! Không dừng lại ở bộ hàm siêu bén, | **300 RĂNG** · dài 7cm thay liên tục · R/330 · [0.55, 0.5] | Cận cảnh khoang miệng chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng: 300 chiếc răng tam giác dài 7cm xếp tầng như băng chuyền tự động trượt lên thay thế răng gãy. |
| b03 | 00:23.9–00:30.8 (6.8s) | L10 | chiếc mõm nhọn của Vua Biển Trốn Chạy còn được tích hợp hàng trăm lỗ nhỏ chứa đầy chất nhầy gọi là cơ quan cảm biến Lorenzini! Chỉ cần một chú hải cẩu |  | Cận cảnh mũi chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng với các chấm cảm biến Lorenzini phát tia radar điện trường màu vàng bắt gọn nhịp tim chú hải cẩu nấp dưới cát. |
| b04 | 00:30.8–00:38.2 (7.4s) | L10 | hay con cá đang nấp dưới lớp cát biển co cơ hoặc đập tim phát ra xung điện nhỏ bằng vài phần tỷ vôn, hệ thống radar sinh học đó bắt sóng nét căng ngay tức khắc! |  | Cận cảnh mũi chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng với các chấm cảm biến Lorenzini phát tia radar điện trường màu vàng bắt gọn nhịp tim chú hải cẩu nấp dưới cát. |
| b05 | 00:38.2–00:50.7 (12.5s) | L11 | Và cú bứt tốc đánh úp từ dưới lên mới thực sự là thương hiệu làm nên tên tuổi của ngài! Nhờ bó cơ lưng giữ thân nhiệt ấm hơn nước biển tới 14°C, Vua Biển Trốn Chạy lao thẳng từ đáy sâu như một quả ngư lôi ở tốc độ 56km/h! | **56 KM/H** · cơ lõi ấm hơn 14°C · L/340 · [0.45, 0.5] | Ảnh nhiệt cho thấy bó cơ lõi ấm hơn nước biển 14°C giúp chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng phóng đi như quả ngư lôi với đồng hồ đo tốc độ 56km/h. |
| b06 | 00:50.7–01:02.8 (12.1s) | L12 | Với đà lao kinh hồn đó, cả khối thịt nặng 2 tấn bật tung lên khỏi mặt sóng cao tới 3m giữa không trung để tung cú đớp gọn gàng! Mạnh mẽ là thế — ấy vậy mà vừa bước sang hiệp hai, cả sân vận động đại dương bỗng nhiên im bặt! | **BẬT CAO 3M** · tung cú đớp trên không · R/330 · [0.6, 0.45] | Cú bật nhảy ngoạn mục của chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng nặng 2 tấn vọt lên khỏi mặt sóng cao tới 3m giữa không trung đón ánh đèn sân vận động. |
| b07 | 01:02.8–01:11.9 (9.2s) | L13 | Thậm chí các nhà giải phẫu học còn đếm được trong suốt cả cuộc đời chiến đấu kéo dài hàng chục năm, một chú Cá Mập Trắng có thể thay rụng từ 20.000 tới 30.000 chiếc răng sắc lẹm! |  | Núi hóa thạch 20.000 chiếc răng tam giác trắng muốt tượng trưng cho dây chuyền thay răng suốt đời của chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng. |
| b08 | 01:11.9–01:21.5 (9.6s) | L13 | Lớp sụn nhẹ thay cho xương nặng giúp cơ thể 2 tấn xoay trở cực kỳ linh hoạt dưới nước sâu, biến nó thành cỗ máy săn mồi hiệu suất bậc nhất từng tồn tại suốt hàng triệu năm qua! |  | Núi hóa thạch 20.000 chiếc răng tam giác trắng muốt tượng trưng cho dây chuyền thay răng suốt đời của chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng. |
| b09 | 01:21.5–01:29.6 (8.1s) | L14 | Không dừng lại ở khứu giác siêu nhạy ngửi được mùi dầu cá pha loãng hàng cây số, bộ vây ngực lớn của ngài hoạt động hệt đôi cánh tàu lượn giữ thăng bằng cực kỳ chuẩn xác! |  | Mũi tàu ngầm cảm biến khứu giác của chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng ngửi thấy giọt mùi hương đại dương từ xa hàng cây số. |

### scene03 · HỒ SƠ ĐỊNH VỊ ĐẢO FARALLON 2009 · 89.1s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:11.9 (11.9s) | L15 | Bước vào hiệp hai đầy kịch tính: năm 2009, các nhà khoa học hải dương học gắn thiết bị định vị lên hàng loạt cá thể Vua Biển Trốn Chạy đang dự tiệc hải cẩu voi béo múp quanh hòn đảo Farallon gần bờ biển California! |  | Bản đồ hải trình đảo Farallon năm 2009: hàng chục con chíp định vị xanh sáng trên lưng bầy cá mập trắng quây quanh bầy hải cẩu voi béo. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này. |
| b02 | 00:11.9–00:25.8 (13.9s) | L16 | Mọi ngày khu vực này là 'nhà hàng năm sao' đông đúc bậc nhất của hàng chục chiến binh cá mập trắng to lớn. Thế nhưng chỉ một buổi sáng, radar vệ tinh bỗng ghi nhận đôi vây lưng đen trắng khổng lồ tiến vào rìa sân vận động — đúng rồi quý vị ơi, đội khách chính là Cá Voi Sát Thủ ở Tập 35! |  | Cảnh biến cố bất ngờ: hai chiếc vây lưng đen trắng khổng lồ của đội khách Cá Voi Sát Thủ Tập 35 từ tốn tiến vào rìa sân đấu ngoài đảo Farallon. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này. |
| b03 | 00:25.8–00:32.0 (6.2s) | L17 | Đoán xem phản ứng của toàn bộ dàn siêu sao cá mập trắng lúc ấy ra sao? Có hợp sức dàn trận bảo vệ lãnh thổ không? Không hề! |  | Bảng chiến thuật đặt dấu hỏi đỏ giữa sân: liệu chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng đứng lại giao chiến hay lập tức quay đầu bỏ chạy? |
| b04 | 00:32.0–00:44.2 (12.2s) | L18 | Chỉ trong vòng vài giờ đồng hồ kể từ lúc bầy Cá Voi Sát Thủ lướt ngang qua, TẤT CẢ mọi con cá mập trắng có gắn chíp định vị đều lập tức nhấn ga bơi thẳng ra khơi xa hàng trăm cây số... và bỏ trống hoàn toàn bàn tiệc hải cẩu suốt gần 1 năm trời! | **RÚT CẢ NĂM** · chạy sau đúng vài giờ · L/330 · [0.5, 0.5] | Cảnh hài hước: toàn bộ bầy chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng đeo đồng hồ bấm giờ đồng loạt nhấn ga bơi thục mạng ra khơi bỏ trống cả bàn tiệc suốt gần một năm. |
| b05 | 00:44.2–00:52.5 (8.3s) | L19 | Ủa bình luận viên ơi, sao bầy cá mập trắng to khỏe như thế mà không con nào dám ở lại đấu một hiệp thử sức xem ai thắng hả chú?! |  | BÊN TRÁI là chú nhân vật hoạt hình ngơ ngác đội mũ cổ động viên giơ cờ hỏi ngạc nhiên đội mũ cổ động viên giơ hai tay thắc mắc; BÊN PHẢI là chiếc cân giữa 2 tấn cá mập trắng và 6 tấn cá voi sát thủ khổng lồ. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này. |
| b06 | 00:52.5–00:59.8 (7.3s) | L20 | Bởi vì trong thế giới hoang dã, anh bạn ngơ ngác ơi, đội nào biết rõ mình không có cửa thắng thì chạy trước 1 năm luôn là chiến thuật giữ |  | chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng ôm va li quay đầu bơi đi với biểu cảm tỉnh táo 'rút lui chiến thuật' thay vì đánh cược mạng sống trước đội khách nặng gấp 3 lần. |
| b07 | 00:59.8–01:07.6 (7.8s) | L20 | mạng thông minh nhất! Chúng thà nhịn bữa tiệc hải cẩu béo bở chứ nhất quyết không đánh cược mạng sống với đội quân cá voi nặng gấp ba lần và thông minh bậc nhất đại dương! |  | chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng ôm va li quay đầu bơi đi với biểu cảm tỉnh táo 'rút lui chiến thuật' thay vì đánh cược mạng sống trước đội khách nặng gấp 3 lần. |
| b08 | 01:07.6–01:17.9 (10.3s) | L21 | Điều khiến giới khoa học kinh ngạc hơn nữa là bằng cách phân tích dữ liệu vệ tinh nhiều năm liên tiếp, họ nhận ra ngay cả khi bầy Cá Voi Sát Thủ chỉ bơi lướt qua chớp nhoáng chứ chưa hề săn giết con nào ở Farallon, |  | Sóng âm thanh cảnh báo của Cá Voi Sát Thủ lan trên bản đồ vệ tinh khiến toàn bộ chấm sáng chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng dạt hết ra xa khỏi đảo Farallon. |
| b09 | 01:17.9–01:29.1 (11.1s) | L21 | mùi hương và sóng âm cảnh báo cũng đủ đẩy sạch dàn Cá Mập Trắng! Nghĩa là ký ức tiến hóa cảnh giác trước Cá Voi Sát Thủ đã ăn sâu vào bản năng sinh tồn của loài cá mập trắng tới mức thà bỏ ăn cả mùa còn hơn đứng lại chạm trán! |  | Sóng âm thanh cảnh báo của Cá Voi Sát Thủ lan trên bản đồ vệ tinh khiến toàn bộ chấm sáng chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng dạt hết ra xa khỏi đảo Farallon. |

### scene04 · BÍ KÍP LẬT NGỬA TẠI NAM PHI · 105.3s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:13.1 (13.1s) | L22 | Nhưng câu chuyện ở đảo Farallon mới chỉ là màn khởi động nhẹ! Hãy chuyển ngay máy quay trực tiếp sang vùng biển Nam Phi từ năm 2.000 17 đến năm 2022 để chứng kiến cặp tiền đạo sát thủ nổi tiếng nhất thế giới mang tên Port và Starboard! |  | Bản đồ bờ biển Nam Phi năm 2022: spotlight rọi vào hai chiếc vây lưng đổ sang trái và phải đặc trưng của cặp Port & Starboard. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này. |
| b02 | 00:13.1–00:23.3 (10.2s) | L23 | Hai chú Cá Voi Sát Thủ đực có chiếc vây lưng đổ rạp sang trái và sang phải đặc trưng này đã biến Vua Biển Trốn Chạy từ kẻ săn mồi đỉnh cao trở thành món 'hộp cơm đặc sản' ngay giữa ban ngày! |  | Cặp tiền đạo Cá Voi Sát Thủ Port & Starboard giơ nĩa thìa biến hộp cơm hình cá mập thành món đặc sản ngay giữa ban ngày. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này. |
| b03 | 00:23.3–00:35.1 (11.8s) | L24 | Hãy nhìn cách cặp sát thủ phối hợp chiến thuật cực kỳ quái chiêu trong pha quay chậm VAR! Đầu tiên, một con húc mạnh vào mạn sườn Vua Biển Trốn Chạy để cắt đứt đà bơi, rồi ngay lập tức dùng đầu và vây lật ngửa bụng đối thủ lên trời! |  | Phân tích quay chậm VAR chiến thuật: một chú cá voi sát thủ húc ngang sườn cắt đà bơi rồi lật ngửa bụng chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng hướng thẳng lên mặt trời. |
| b04 | 00:35.1–00:48.9 (13.8s) | L25 | Đòn lật ngửa này đánh trúng đúng huyệt tử sinh học của loài cá mập mang tên trạng thái bất động trương lực! Chỉ cần bị lật ngửa bụng lên trên, toàn bộ hệ thần kinh của Vua Biển Trốn Chạy lập tức rơi vào trạng thái đơ cứng hôn mê trong suốt gần 15 phút không phản kháng nổi một cái quẫy đuôi! | **ĐƠ 15 PHÚT** · bất động khi lật ngửa · R/330 · [0.58, 0.5] | Khi bị lật ngửa bụng lên trên, chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng rơi vào trạng thái tê liệt đơ cứng mắt tròn xoe kèm đồng hồ đếm 15 phút bất động hoàn toàn. |
| b05 | 00:48.9–01:02.7 (13.8s) | L26 | Và hành động tiếp theo mới khiến hàng triệu khán giả sửng sốt: cặp Port và Starboard rạch một đường cực kỳ chuẩn xác ngay dưới vây ngực để lấy trọn vẹn ĐÚNG LÁ GAN giàu dầu squalene chiếm gần 1/3 trọng lượng cơ thể cá mập, rồi bỏ nguyên phần thân còn lại chẳng thèm ăn! | **GAN 1/3** · giàu dầu năng lượng · L/340 · [0.5, 0.52] | Giải phẫu Y khoa VAR: cặp Port & Starboard nhắm chuẩn xác vào lá GAN béo giàu năng lượng chiếm gần 1/3 trọng lượng cơ thể chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng mà bỏ lại thân. |
| b06 | 01:02.7–01:11.8 (9.1s) | L27 | Khán giả ngoài đời cũng hay ví von hài hước cảnh này giống như việc mở cả hộp bánh trung thu sang trọng nhưng chỉ ăn đúng phần nhân trứng muối béo ngậy nhất rồi bỏ hết phần vỏ lại vậy! |  | Ẩn dụ hài hước trên đĩa: chiếc bánh trung thu khổng lồ bị khoét lấy đúng viên trứng muối vàng ươm ở giữa và để nguyên vỏ bánh. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này. |
| b07 | 01:11.8–01:24.7 (12.9s) | L28 | Vì sao cặp Port và Starboard lại mê mẩn lá gan của Vua Biển Trốn Chạy đến vậy? Vì trong đại dương thiếu lớp mỡ dày dưới da như hải cẩu, toàn bộ năng lượng dự trữ của cá mập đều dồn vào lá gan khổng lồ chứa đầy dầu squalene giàu năng lượng gấp nhiều lần thịt cá bình thường! |  | Sơ đồ cắt lớp y khoa làm nổi bật lá gan vàng óng chứa đầy dầu năng lượng squalene bên trong cơ thể chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng. |
| b08 | 01:24.7–01:34.8 (10.1s) | L29 | Thậm chí các nhà hải dương học Nam Phi còn phát hiện sau nhiều vụ tấn công của cặp Port và Starboard, cả ngành du lịch lặn lồng xem cá mập ở vịnh Gansbaai bỗng vắng bóng cá mập trắng suốt nhiều năm liền! |  | Tấm bảng 'TẠM VẮNG MẶT' treo trên lồng lặn thép trống không tại vịnh Gansbaai Nam Phi sau khi cặp Port & Starboard xuất hiện. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này. |
| b09 | 01:34.8–01:45.3 (10.6s) | L29 | Hơn thế nữa, chính bản năng lặn tránh và truyền tin cảnh báo cực nhanh của Cá Mập Trắng còn giúp các nhà sinh học đại dương nhận ra cấu trúc mạng lưới xã hội bí ẩn dưới biển sâu phức tạp hơn rất nhiều so với suy nghĩ cũ! |  | Tấm bảng 'TẠM VẮNG MẶT' treo trên lồng lặn thép trống không tại vịnh Gansbaai Nam Phi sau khi cặp Port & Starboard xuất hiện. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này. |

### scene05 · 100 TRIỆU CÁ MẬP VS 10 NGƯỜI · 92.5s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:12.0 (12.0s) | L30 | Và trong hiệp phụ hôm nay, ban bình luận xin phép giải đáp một thắc mắc cực nóng mà hàng chục ngàn người xem bình luận suốt bao năm nay: liệu Vua Biển Trốn Chạy có thật sự là 'quái vật khát máu chuyên rình săn con người' như phim Hàm Cá Mập hay không? |  | Hiệp phụ trên khán đài: anh bình luận viên thể thao đeo tai nghe micro đứng trên bục bình luận đại dương xanh cầm bảng hỏi lớn bóc phốt hình ảnh cá mập 'khát nước màu' trong phim ảnh cũ. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này. |
| b02 | 00:12.0–00:18.8 (6.8s) | L31 | Này bình luận viên ơi, ông thấy trên phim con cá mập cứ húc rầm rầm vào lồng sắt thợ lặn rồi nhai người rào rạo, ghê quá cháu ơi! |  | BÊN TRÁI là cụ già khán giả râu trắng cầm cặp kính xem rạp phim hàm cá mập lo lắng cầm kính xem phim rạp run rẩy chỉ tay; BÊN PHẢI là khung ảnh giả trong phim lồng sắt thợ lặn. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này. |
| b03 | 00:18.8–00:31.5 (12.8s) | L32 | Cụ ơi, thống kê khoa học toàn cầu sẽ khiến cả khán đài phải giật mình đảo ngược tỷ số đấy ạ! Trung bình mỗi năm trên toàn thế giới chỉ ghi nhận khoảng dưới 10 ca tử vong do cá mập cắn — ít hơn cả số người gặp tai nạn vì rơi dừa hay chụp ảnh tự sướng! | **<10 CA/NĂM** · ít hơn tai nạn rơi dừa · L/330 · [0.5, 0.5] | Bảng tỷ số thực tế thế giới làm cụ già khán giả râu trắng cầm cặp kính xem rạp phim hàm cá mập lo lắng tròn mắt: dưới 10 người tử vong do cá mập mỗi năm, ít hơn cả tai nạn rơi dừa. |
| b04 | 00:31.5–00:45.0 (13.5s) | L33 | Phần lớn các cú táp nhầm xảy ra là do người lướt ván nằm sấp chèo tay trên mặt sóng trông góc nhìn từ dưới lên giống hệt hình bóng chú hải cẩu! Hầu hết cá mập trắng sau một nhát thử nhận ra đây không phải món thịt mỡ quen thuộc liền nhả ra bơi đi ngay! |  | Góc nhìn từ đáy biển lên mặt sóng: người chèo ván lướt sóng trông bóng giống hệt chú hải cẩu khiến chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng cắn nhầm rồi vội nhả ra. |
| b05 | 00:45.0–00:58.8 (13.8s) | L34 | Trong khi ngược lại trên bảng tỷ số tàn khốc của nhân loại: mỗi năm con người chúng ta đánh bắt tới gần 100 triệu con cá mập đủ loại chỉ để lấy vây và dầu gan! Nếu xét sòng phẳng xem ai mới là kẻ đáng sợ thật sự thì Vua Biển Trốn Chạy mới là đội bóng đang lâm vào nguy cơ bị xóa sổ! | **100 TRIỆU** · cá mập bị bắt mỗi năm · R/340 · [0.62, 0.5] | Bảng tỷ số gây sốc đảo chiều hoàn toàn: 100 triệu con cá mập bị con người đánh bắt mỗi năm khiến chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng đứng buồn bên cột bảo tồn. |
| b06 | 00:58.8–01:11.8 (13.0s) | L35 | Thậm chí các nhà nghiên cứu còn phát hiện Vua Biển Trốn Chạy biết vượt đại dương hàng ngàn cây số tới vùng 'Quán cà phê Cá Mập Trắng' bí ẩn giữa Thái Bình Dương để giao lưu kiếm ăn, chứ chẳng hề quanh quẩn bãi tắm chỉ để rình người như lời đồn! |  | Bản đồ di cư xuyên Thái Bình Dương dẫn tới vùng 'Quán cà phê Cá Mập Trắng' giữa biển khơi nơi chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng bơi hàng ngàn cây số kiếm ăn. |
| b07 | 01:11.8–01:23.7 (11.9s) | L36 | Ngoài ra, tuổi thọ thật sự của Cá Mập Trắng ngoài tự nhiên từng làm giới sinh học sững sờ: phân tích đồng vị phóng xạ trong đốt sống chứng minh chúng có thể sống tới 70 năm hoặc hơn — lâu ngang tuổi thọ một con người! |  | Tấm bảng kỷ lục 70 năm trên đốt sống của chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng bên cạnh chiếc bánh sinh nhật đại dương. |
| b08 | 01:23.7–01:32.5 (8.8s) | L37 | Mỗi cú sinh sản của cá mập trắng mẹ cũng vô cùng chật vật khi phải mang thai tới 12-18 tháng mới sinh được vài chú cá con dài chừng một mét rưỡi tự lập hoàn toàn! |  | Chú cá mập trắng con dài 1,5m mới sinh đã bơi độc lập dũng cảm giữa dòng hải lưu đại dương xanh. |

### scene06 · KHÉP LẠI TRẬN ĐẤU & BÓNG ĐEN AMAZON TẬP 58 · 51.6s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:11.6 (11.6s) | L38 | Tiếng còi mãn cuộc vang lên! Trận đấu hôm nay cho thấy dù mang biệt danh Vua Biển Trốn Chạy trước bầy Cá Voi Sát Thủ quá tầm, Cá Mập Trắng vẫn là kiến trúc sư giữ cân bằng tuyệt vời cho hệ sinh thái đại dương suốt hàng triệu năm qua! |  | Tiếng còi mãn cuộc sân vận động: chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng vẫy vây chào khán đài trên nền biển xanh sạch đẹp giữ cân bằng sinh thái đại dương. |
| b02 | 00:11.6–00:22.6 (10.9s) | L39 | Theo bạn, nếu hai chú Vua Biển Trốn Chạy trưởng thành phối hợp chiến thuật cùng nhau thì liệu có xoay chuyển nổi thế trận trước cặp Port và Starboard không? Hãy bình luận đội hình dự đoán của bạn ngay dưới khán đài nhé! |  | Đội hình chiến thuật giả tưởng: hai chú chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng trao đổi bảng chiến thuật xem có đối đầu nổi cặp vây lưng Port & Starboard không cùng dấu hỏi. |
| b03 | 00:22.6–00:35.0 (12.4s) | L40 | KHOAN ĐÃ! Bộ phận kỹ thuật vừa nối đường dây từ xưởng chế tác vũ khí giữa rừng rậm Amazon để chuẩn bị cho Tập 58! Trên màn hình radar vừa hiện lên BÓNG ĐEN CỦA MỘT CHIẾN BINH BIẾT BAY khổng lồ ẩn mình trên ngọn cây cao chót vót! |  | Cảnh teaser Tập 58 cực kỳ bí ẩn: giữa ngọn cây cao chót vót rừng rậm Amazon hiện ra BÓNG ĐEN CHIM SĂN MỒI KHỔNG LỒ sải cánh lượn lờ trên tán lá kèm dấu hỏi chấm vàng. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này. |
| b04 | 00:35.0–00:43.1 (8.1s) | L41 | Bóng đen bí ẩn này sở hữu khuôn mặt lông xòe rộng như đĩa ăng-ten thu âm thanh... và cặp móng vuốt sau dài tới 13cm — TO NGANG MÓNG GẤU XÁM BẮC MỸ dùng |  | Cảnh teaser Tập 58: cận cảnh BÓNG ĐEN ĐẦU ĐĨA LÔNG như ăng-ten radar cùng cặp MÓNG VUỐT SAU dài 13cm to ngang vuốt gấu xám Bắc Mỹ nhấc bổng bóng dáng khỉ trên tán rừng kèm dấu hỏi lớn. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này. |
| b05 | 00:43.1–00:51.6 (8.5s) | L41 | để bóp nát xương và nhấc bổng cả khỉ lẫn con lười ngay giữa không trung! Bạn đoán xem cỗ máy săn mồi trên tán rừng Tập 58 là loài chim nào? Bình luận đáp án ngay nhé! |  | Cảnh teaser Tập 58: cận cảnh BÓNG ĐEN ĐẦU ĐĨA LÔNG như ăng-ten radar cùng cặp MÓNG VUỐT SAU dài 13cm to ngang vuốt gấu xám Bắc Mỹ nhấc bổng bóng dáng khỉ trên tán rừng kèm dấu hỏi lớn. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này. |

## 5. Phân cảnh Shorts — từng beat

Banner: **HUNG THẦN ĐẠI DƯƠNG / BỎ CHẠY VÌ KẺ NÀY?!** · giọng 39.4s + đệm 1.5s

| Beat | Bắt đầu | Ảnh | Lời thoại | Sticker |
|---|---|---|---|---|
| s01 | 00:00.0 | S01 | Kẻ săn mồi khiến cả thế giới khiếp sợ dài 6m nặng 2 tấn với 300 chiếc răng tam giác... | **6M - 2 TẤN** · 300 răng tam giác sắc · L/580 · [0.5, 0.48] |
| s02 | 00:05.7 | S02 | lại bỏ chạy biệt tăm cả năm trời chỉ vì nhìn thấy một đôi vây lưng màu đen trắng! |  |
| s03 | 00:10.0 | S03 | Hung thần bị dọa sợ đó chính là Cá Mập Trắng! |  |
| s04 | 00:12.7 | S04 | Năm 2009 tại đảo Farallon, thiết bị định vị ghi nhận toàn bộ | **RÚT CẢ NĂM** · chạy sau đúng vài giờ · R/600 · [0.5, 0.5] |
| s05 | 00:17.1 | S04b | cá mập trắng đồng loạt bỏ chạy ngay trong vài giờ sau khi Cá Voi Sát Thủ xuất hiện! |  |
| s06 | 00:21.9 | S05 | Thậm chí ở Nam Phi, cặp Cá Voi Sát Thủ tên Port và Starboard còn nắm thóp được tử huyệt của Cá Mập |  |
| s07 | 00:27.5 | S06 | Trắng: chúng lật ngửa con cá mập khiến nó rơi vào trạng thái tê liệt đơ cứng rồi phẫu |  |
| s08 | 00:31.6 | S07 | thuật lấy đúng... lá gan béo chiếm gần 1/3 cơ thể và bỏ phần thịt còn lại! | **GAN 1/3** · nhân giàu năng lượng · L/620 · [0.5, 0.5] |
| s09 | 00:36.3 | S08 | Đúng là núi cao còn có núi cao hơn giữa lòng đại dương! |  |

## 6. Prompt Gemini đầy đủ (nguyên văn đã gửi)

<details><summary>L01</summary>

```text
HÌNH L01 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chào mừng toàn thể khán giả đã quay lại khán đài bình luận trực tiếp trận thư hùng đỉnh cao của đại dương! Hôm nay chúng ta không xem đá bóng trên cỏ đâu mà đặt ngay máy quay dưới đáy sân vận động lạnh buốt ngoài khơi đảo Farallon và bờ biển Nam Phi!". Bố cục: Sân vận động thể thao đáy biển rực ánh đèn pha vàng xanh: anh bình luận viên thể thao đeo tai nghe micro đứng trên bục bình luận đại dương xanh cầm micro bình luận hào hứng trước bảng tỷ số điện tử lớn ngoài đảo Farallon. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này.
```
</details>

<details><summary>L02</summary>

```text
HÌNH L02 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ở góc khán đài màu xanh thẫm là đương kim vô địch phòng vé Hollywood suốt nhiều thập kỷ: Cá Mập Trắng vĩ đại! Dài tới 6m, nặng 2 tấn với hơn 300 chiếc răng tam giác bén ngót, ngài vẫn tự hào mang danh hiệu tối cao — nhưng hôm nay giới bình luận thể thao gọi ngài bằng biệt danh đầy kịch tính: Vua Biển Trốn Chạy!". Bố cục: Khán đài góc xanh đón chào chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng dài 6m nặng 2 tấn khoe 300 chiếc răng tam giác bén ngót cùng chiếc cúp vô địch phòng vé Hollywood.
```
</details>

<details><summary>L03</summary>

```text
HÌNH L03 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã anh bình luận viên ơi! Con cá mập trắng khét tiếng ăn thịt hung dữ nhất biển cả mà lại đi bỏ chạy mất dép như võ sĩ sợ đòn là sao ạ?!". Bố cục: BÊN TRÁI là anh bình luận viên thể thao đeo tai nghe micro đứng trên bục bình luận đại dương xanh đồng nghiệp tròn mắt hỏi; BÊN PHẢI là hình bóng võ sĩ cá mập chạy thục mạng rời bỏ chiếc đai vô địch trên sàn đấu.
```
</details>

<details><summary>L04</summary>

```text
HÌNH L04 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Câu hỏi quá chí mạng luôn đồng nghiệp ơi! Nếu chỉ xem phim ảnh thì ai cũng tưởng Vua Biển Trốn Chạy bất khả chiến bại, đánh đâu thắng đó không có đối thủ.". Bố cục: Tấm áp phích phim Hollywood vẽ cá mập hung dữ bị mũi tên phân tích thể thao gạch chéo phản bác hài hước. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này.
```
</details>

<details><summary>L05</summary>

```text
HÌNH L05 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng bảng dữ liệu truyền hình trực tiếp thu từ các con chip định vị vệ tinh ngoài đảo Farallon năm 2009 lại ghi nhận một vụ bỏ trận tập thể điên rồ nhất lịch sử thể thao tự nhiên!". Bố cục: Màn hình VAR năm 2009 gắn vệ tinh trên đảo Farallon hiện biểu đồ những dấu chấm cá mập lao thẳng ra xa khỏi đấu trường.
```
</details>

<details><summary>L06</summary>

```text
HÌNH L06 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy thắt chặt dây an toàn trên ghế bình luận đi quý vị: ngay sau tiếng còi khai cuộc, chúng ta sẽ tua chậm từng hiệp đấu để giải mã bộ trang bị tối tân của võ sĩ 2 tấn này... và danh tính cặp sát thủ đen trắng từng khiến nhà vua đại dương hoảng loạn rút lui không kèn không trống!". Bố cục: Trọng tài thổi còi vang dội khai cuộc trận đấu: BÊN TRÁI chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng khởi động găng tay đấm bốc; BÊN PHẢI bóng hai vây lưng đen trắng ẩn hiện trong sương nước.
```
</details>

<details><summary>L07</summary>

```text
HÌNH L07 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Để quý vị dễ hình dung quy mô thể chất, nếu dựng thẳng Vua Biển Trốn Chạy cạnh một chiếc xe buýt mini thì chiều dài 6m của nó vẫn nhỉnh hơn hẳn cùng bộ vây đuôi hình trăng khuyết đẩy nước mạnh như chân vịt tàu cao tốc! Và điểm đặc biệt của đội quân Cá Mập Trắng chính là đôi mắt đen láy tưởng vô hồn nhưng thực ra luôn xoay đảo liên tục để quan sát kỹ con mồi trước khi quyết định tấn công hay rút lui!". Bố cục: chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng dài 6m nằm cạnh chiếc xe buýt mini trên nền sân vận động đại dương với bộ vây đuôi trăng khuyết sắc nét.
```
</details>

<details><summary>L08</summary>

```text
HÌNH L08 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tiếng còi hiệp một vang lên! Trước khi nói chuyện thua trận, hãy công tâm nhìn lại bảng chỉ số thể lực khủng khiếp của Vua Biển Trốn Chạy! Nó không hề yếu chút nào đâu thưa quý vị khán giả!". Bố cục: Bảng chỉ số hiệp 1: chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng bước lên sàn kiểm tra sức mạnh với thông số thể lực phát sáng xanh navy và vàng gold.
```
</details>

<details><summary>L09</summary>

```text
HÌNH L09 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhìn vào khoang miệng ngài kìa: 300 chiếc răng cưa hình tam giác dài tới 7cm xếp thành nhiều hàng liên tiếp! Hễ chiếc răng phía trước bị sứt khi va chạm xương hải cẩu thì chiếc dự bị phía sau lập tức trượt lên thế chỗ trong vài ngày! Không dừng lại ở bộ hàm siêu bén,". Bố cục: Cận cảnh khoang miệng chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng: 300 chiếc răng tam giác dài 7cm xếp tầng như băng chuyền tự động trượt lên thay thế răng gãy.
```
</details>

<details><summary>L10</summary>

```text
HÌNH L10 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "chiếc mõm nhọn của Vua Biển Trốn Chạy còn được tích hợp hàng trăm lỗ nhỏ chứa đầy chất nhầy gọi là cơ quan cảm biến Lorenzini! Chỉ cần một chú hải cẩu hay con cá đang nấp dưới lớp cát biển co cơ hoặc đập tim phát ra xung điện nhỏ bằng vài phần tỷ vôn, hệ thống radar sinh học đó bắt sóng nét căng ngay tức khắc!". Bố cục: Cận cảnh mũi chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng với các chấm cảm biến Lorenzini phát tia radar điện trường màu vàng bắt gọn nhịp tim chú hải cẩu nấp dưới cát.
```
</details>

<details><summary>L11</summary>

```text
HÌNH L11 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và cú bứt tốc đánh úp từ dưới lên mới thực sự là thương hiệu làm nên tên tuổi của ngài! Nhờ bó cơ lưng giữ thân nhiệt ấm hơn nước biển tới 14°C, Vua Biển Trốn Chạy lao thẳng từ đáy sâu như một quả ngư lôi ở tốc độ 56km/h!". Bố cục: Ảnh nhiệt cho thấy bó cơ lõi ấm hơn nước biển 14°C giúp chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng phóng đi như quả ngư lôi với đồng hồ đo tốc độ 56km/h.
```
</details>

<details><summary>L12</summary>

```text
HÌNH L12 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Với đà lao kinh hồn đó, cả khối thịt nặng 2 tấn bật tung lên khỏi mặt sóng cao tới 3m giữa không trung để tung cú đớp gọn gàng! Mạnh mẽ là thế — ấy vậy mà vừa bước sang hiệp hai, cả sân vận động đại dương bỗng nhiên im bặt!". Bố cục: Cú bật nhảy ngoạn mục của chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng nặng 2 tấn vọt lên khỏi mặt sóng cao tới 3m giữa không trung đón ánh đèn sân vận động.
```
</details>

<details><summary>L13</summary>

```text
HÌNH L13 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí các nhà giải phẫu học còn đếm được trong suốt cả cuộc đời chiến đấu kéo dài hàng chục năm, một chú Cá Mập Trắng có thể thay rụng từ 20.000 tới 30.000 chiếc răng sắc lẹm! Lớp sụn nhẹ thay cho xương nặng giúp cơ thể 2 tấn xoay trở cực kỳ linh hoạt dưới nước sâu, biến nó thành cỗ máy săn mồi hiệu suất bậc nhất từng tồn tại suốt hàng triệu năm qua!". Bố cục: Núi hóa thạch 20.000 chiếc răng tam giác trắng muốt tượng trưng cho dây chuyền thay răng suốt đời của chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng.
```
</details>

<details><summary>L14</summary>

```text
HÌNH L14 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không dừng lại ở khứu giác siêu nhạy ngửi được mùi dầu cá pha loãng hàng cây số, bộ vây ngực lớn của ngài hoạt động hệt đôi cánh tàu lượn giữ thăng bằng cực kỳ chuẩn xác!". Bố cục: Mũi tàu ngầm cảm biến khứu giác của chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng ngửi thấy giọt mùi hương đại dương từ xa hàng cây số.
```
</details>

<details><summary>L15</summary>

```text
HÌNH L15 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bước vào hiệp hai đầy kịch tính: năm 2009, các nhà khoa học hải dương học gắn thiết bị định vị lên hàng loạt cá thể Vua Biển Trốn Chạy đang dự tiệc hải cẩu voi béo múp quanh hòn đảo Farallon gần bờ biển California!". Bố cục: Bản đồ hải trình đảo Farallon năm 2009: hàng chục con chíp định vị xanh sáng trên lưng bầy cá mập trắng quây quanh bầy hải cẩu voi béo. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này.
```
</details>

<details><summary>L16</summary>

```text
HÌNH L16 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mọi ngày khu vực này là 'nhà hàng năm sao' đông đúc bậc nhất của hàng chục chiến binh cá mập trắng to lớn. Thế nhưng chỉ một buổi sáng, radar vệ tinh bỗng ghi nhận đôi vây lưng đen trắng khổng lồ tiến vào rìa sân vận động — đúng rồi quý vị ơi, đội khách chính là Cá Voi Sát Thủ ở Tập 35!". Bố cục: Cảnh biến cố bất ngờ: hai chiếc vây lưng đen trắng khổng lồ của đội khách Cá Voi Sát Thủ Tập 35 từ tốn tiến vào rìa sân đấu ngoài đảo Farallon. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này.
```
</details>

<details><summary>L17</summary>

```text
HÌNH L17 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đoán xem phản ứng của toàn bộ dàn siêu sao cá mập trắng lúc ấy ra sao? Có hợp sức dàn trận bảo vệ lãnh thổ không? Không hề!". Bố cục: Bảng chiến thuật đặt dấu hỏi đỏ giữa sân: liệu chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng đứng lại giao chiến hay lập tức quay đầu bỏ chạy?
```
</details>

<details><summary>L18</summary>

```text
HÌNH L18 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chỉ trong vòng vài giờ đồng hồ kể từ lúc bầy Cá Voi Sát Thủ lướt ngang qua, TẤT CẢ mọi con cá mập trắng có gắn chíp định vị đều lập tức nhấn ga bơi thẳng ra khơi xa hàng trăm cây số... và bỏ trống hoàn toàn bàn tiệc hải cẩu suốt gần 1 năm trời!". Bố cục: Cảnh hài hước: toàn bộ bầy chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng đeo đồng hồ bấm giờ đồng loạt nhấn ga bơi thục mạng ra khơi bỏ trống cả bàn tiệc suốt gần một năm.
```
</details>

<details><summary>L19</summary>

```text
HÌNH L19 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ủa bình luận viên ơi, sao bầy cá mập trắng to khỏe như thế mà không con nào dám ở lại đấu một hiệp thử sức xem ai thắng hả chú?!". Bố cục: BÊN TRÁI là chú nhân vật hoạt hình ngơ ngác đội mũ cổ động viên giơ cờ hỏi ngạc nhiên đội mũ cổ động viên giơ hai tay thắc mắc; BÊN PHẢI là chiếc cân giữa 2 tấn cá mập trắng và 6 tấn cá voi sát thủ khổng lồ. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này.
```
</details>

<details><summary>L20</summary>

```text
HÌNH L20 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bởi vì trong thế giới hoang dã, anh bạn ngơ ngác ơi, đội nào biết rõ mình không có cửa thắng thì chạy trước 1 năm luôn là chiến thuật giữ mạng thông minh nhất! Chúng thà nhịn bữa tiệc hải cẩu béo bở chứ nhất quyết không đánh cược mạng sống với đội quân cá voi nặng gấp ba lần và thông minh bậc nhất đại dương!". Bố cục: chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng ôm va li quay đầu bơi đi với biểu cảm tỉnh táo 'rút lui chiến thuật' thay vì đánh cược mạng sống trước đội khách nặng gấp 3 lần.
```
</details>

<details><summary>L21</summary>

```text
HÌNH L21 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Điều khiến giới khoa học kinh ngạc hơn nữa là bằng cách phân tích dữ liệu vệ tinh nhiều năm liên tiếp, họ nhận ra ngay cả khi bầy Cá Voi Sát Thủ chỉ bơi lướt qua chớp nhoáng chứ chưa hề săn giết con nào ở Farallon, mùi hương và sóng âm cảnh báo cũng đủ đẩy sạch dàn Cá Mập Trắng! Nghĩa là ký ức tiến hóa cảnh giác trước Cá Voi Sát Thủ đã ăn sâu vào bản năng sinh tồn của loài cá mập trắng tới mức thà bỏ ăn cả mùa còn hơn đứng lại chạm trán!". Bố cục: Sóng âm thanh cảnh báo của Cá Voi Sát Thủ lan trên bản đồ vệ tinh khiến toàn bộ chấm sáng chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng dạt hết ra xa khỏi đảo Farallon.
```
</details>

<details><summary>L22</summary>

```text
HÌNH L22 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng câu chuyện ở đảo Farallon mới chỉ là màn khởi động nhẹ! Hãy chuyển ngay máy quay trực tiếp sang vùng biển Nam Phi từ năm 2.000 17 đến năm 2022 để chứng kiến cặp tiền đạo sát thủ nổi tiếng nhất thế giới mang tên Port và Starboard!". Bố cục: Bản đồ bờ biển Nam Phi năm 2022: spotlight rọi vào hai chiếc vây lưng đổ sang trái và phải đặc trưng của cặp Port & Starboard. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này.
```
</details>

<details><summary>L23</summary>

```text
HÌNH L23 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hai chú Cá Voi Sát Thủ đực có chiếc vây lưng đổ rạp sang trái và sang phải đặc trưng này đã biến Vua Biển Trốn Chạy từ kẻ săn mồi đỉnh cao trở thành món 'hộp cơm đặc sản' ngay giữa ban ngày!". Bố cục: Cặp tiền đạo Cá Voi Sát Thủ Port & Starboard giơ nĩa thìa biến hộp cơm hình cá mập thành món đặc sản ngay giữa ban ngày. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này.
```
</details>

<details><summary>L24</summary>

```text
HÌNH L24 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy nhìn cách cặp sát thủ phối hợp chiến thuật cực kỳ quái chiêu trong pha quay chậm VAR! Đầu tiên, một con húc mạnh vào mạn sườn Vua Biển Trốn Chạy để cắt đứt đà bơi, rồi ngay lập tức dùng đầu và vây lật ngửa bụng đối thủ lên trời!". Bố cục: Phân tích quay chậm VAR chiến thuật: một chú cá voi sát thủ húc ngang sườn cắt đà bơi rồi lật ngửa bụng chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng hướng thẳng lên mặt trời.
```
</details>

<details><summary>L25</summary>

```text
HÌNH L25 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đòn lật ngửa này đánh trúng đúng huyệt tử sinh học của loài cá mập mang tên trạng thái bất động trương lực! Chỉ cần bị lật ngửa bụng lên trên, toàn bộ hệ thần kinh của Vua Biển Trốn Chạy lập tức rơi vào trạng thái đơ cứng hôn mê trong suốt gần 15 phút không phản kháng nổi một cái quẫy đuôi!". Bố cục: Khi bị lật ngửa bụng lên trên, chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng rơi vào trạng thái tê liệt đơ cứng mắt tròn xoe kèm đồng hồ đếm 15 phút bất động hoàn toàn.
```
</details>

<details><summary>L26</summary>

```text
HÌNH L26 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và hành động tiếp theo mới khiến hàng triệu khán giả sửng sốt: cặp Port và Starboard rạch một đường cực kỳ chuẩn xác ngay dưới vây ngực để lấy trọn vẹn ĐÚNG LÁ GAN giàu dầu squalene chiếm gần 1/3 trọng lượng cơ thể cá mập, rồi bỏ nguyên phần thân còn lại chẳng thèm ăn!". Bố cục: Giải phẫu Y khoa VAR: cặp Port & Starboard nhắm chuẩn xác vào lá GAN béo giàu năng lượng chiếm gần 1/3 trọng lượng cơ thể chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng mà bỏ lại thân.
```
</details>

<details><summary>L27</summary>

```text
HÌNH L27 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khán giả ngoài đời cũng hay ví von hài hước cảnh này giống như việc mở cả hộp bánh trung thu sang trọng nhưng chỉ ăn đúng phần nhân trứng muối béo ngậy nhất rồi bỏ hết phần vỏ lại vậy!". Bố cục: Ẩn dụ hài hước trên đĩa: chiếc bánh trung thu khổng lồ bị khoét lấy đúng viên trứng muối vàng ươm ở giữa và để nguyên vỏ bánh. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này.
```
</details>

<details><summary>L28</summary>

```text
HÌNH L28 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vì sao cặp Port và Starboard lại mê mẩn lá gan của Vua Biển Trốn Chạy đến vậy? Vì trong đại dương thiếu lớp mỡ dày dưới da như hải cẩu, toàn bộ năng lượng dự trữ của cá mập đều dồn vào lá gan khổng lồ chứa đầy dầu squalene giàu năng lượng gấp nhiều lần thịt cá bình thường!". Bố cục: Sơ đồ cắt lớp y khoa làm nổi bật lá gan vàng óng chứa đầy dầu năng lượng squalene bên trong cơ thể chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng.
```
</details>

<details><summary>L29</summary>

```text
HÌNH L29 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí các nhà hải dương học Nam Phi còn phát hiện sau nhiều vụ tấn công của cặp Port và Starboard, cả ngành du lịch lặn lồng xem cá mập ở vịnh Gansbaai bỗng vắng bóng cá mập trắng suốt nhiều năm liền! Hơn thế nữa, chính bản năng lặn tránh và truyền tin cảnh báo cực nhanh của Cá Mập Trắng còn giúp các nhà sinh học đại dương nhận ra cấu trúc mạng lưới xã hội bí ẩn dưới biển sâu phức tạp hơn rất nhiều so với suy nghĩ cũ!". Bố cục: Tấm bảng 'TẠM VẮNG MẶT' treo trên lồng lặn thép trống không tại vịnh Gansbaai Nam Phi sau khi cặp Port & Starboard xuất hiện. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này.
```
</details>

<details><summary>L30</summary>

```text
HÌNH L30 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và trong hiệp phụ hôm nay, ban bình luận xin phép giải đáp một thắc mắc cực nóng mà hàng chục ngàn người xem bình luận suốt bao năm nay: liệu Vua Biển Trốn Chạy có thật sự là 'quái vật khát nước màu chuyên rình săn con người' như phim Hàm Cá Mập hay không?". Bố cục: Hiệp phụ trên khán đài: anh bình luận viên thể thao đeo tai nghe micro đứng trên bục bình luận đại dương xanh cầm bảng hỏi lớn bóc phốt hình ảnh cá mập 'khát nước màu' trong phim ảnh cũ. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này.
```
</details>

<details><summary>L31</summary>

```text
HÌNH L31 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Này bình luận viên ơi, ông thấy trên phim con cá mập cứ húc rầm rầm vào lồng sắt thợ lặn rồi nhai người rào rạo, ghê quá cháu ơi!". Bố cục: BÊN TRÁI là cụ già khán giả râu trắng cầm cặp kính xem rạp phim hàm cá mập lo lắng cầm kính xem phim rạp run rẩy chỉ tay; BÊN PHẢI là khung ảnh giả trong phim lồng sắt thợ lặn. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này.
```
</details>

<details><summary>L32</summary>

```text
HÌNH L32 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cụ ơi, thống kê khoa học toàn cầu sẽ khiến cả khán đài phải giật mình đảo ngược tỷ số đấy ạ! Trung bình mỗi năm trên toàn thế giới chỉ ghi nhận khoảng dưới 10 ca tử vong do cá mập cắn — ít hơn cả số người gặp tai nạn vì rơi dừa hay chụp ảnh tự sướng!". Bố cục: Bảng tỷ số thực tế thế giới làm cụ già khán giả râu trắng cầm cặp kính xem rạp phim hàm cá mập lo lắng tròn mắt: dưới 10 người tử vong do cá mập mỗi năm, ít hơn cả tai nạn rơi dừa.
```
</details>

<details><summary>L33</summary>

```text
HÌNH L33 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Phần lớn các cú táp nhầm xảy ra là do người lướt ván nằm sấp chèo tay trên mặt sóng trông góc nhìn từ dưới lên giống hệt hình bóng chú hải cẩu! Hầu hết cá mập trắng sau một nhát thử nhận ra đây không phải món thịt mỡ quen thuộc liền nhả ra bơi đi ngay!". Bố cục: Góc nhìn từ đáy biển lên mặt sóng: người chèo ván lướt sóng trông bóng giống hệt chú hải cẩu khiến chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng cắn nhầm rồi vội nhả ra.
```
</details>

<details><summary>L34</summary>

```text
HÌNH L34 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong khi ngược lại trên bảng tỷ số tàn khốc của nhân loại: mỗi năm con người chúng ta đánh bắt tới gần 100 triệu con cá mập đủ loại chỉ để lấy vây và dầu gan! Nếu xét sòng phẳng xem ai mới là kẻ đáng sợ thật sự thì Vua Biển Trốn Chạy mới là đội bóng đang lâm vào nguy cơ bị xóa sổ!". Bố cục: Bảng tỷ số gây sốc đảo chiều hoàn toàn: 100 triệu con cá mập bị con người đánh bắt mỗi năm khiến chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng đứng buồn bên cột bảo tồn.
```
</details>

<details><summary>L35</summary>

```text
HÌNH L35 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí các nhà nghiên cứu còn phát hiện Vua Biển Trốn Chạy biết vượt đại dương hàng ngàn cây số tới vùng 'Quán cà phê Cá Mập Trắng' bí ẩn giữa Thái Bình Dương để giao lưu kiếm ăn, chứ chẳng hề quanh quẩn bãi tắm chỉ để rình người như lời đồn!". Bố cục: Bản đồ di cư xuyên Thái Bình Dương dẫn tới vùng 'Quán cà phê Cá Mập Trắng' giữa biển khơi nơi chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng bơi hàng ngàn cây số kiếm ăn.
```
</details>

<details><summary>L36</summary>

```text
HÌNH L36 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngoài ra, tuổi thọ thật sự của Cá Mập Trắng ngoài tự nhiên từng làm giới sinh học sững sờ: phân tích đồng vị phóng xạ trong đốt sống chứng minh chúng có thể sống tới 70 năm hoặc hơn — lâu ngang tuổi thọ một con người!". Bố cục: Tấm bảng kỷ lục 70 năm trên đốt sống của chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng bên cạnh chiếc bánh sinh nhật đại dương.
```
</details>

<details><summary>L37</summary>

```text
HÌNH L37 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mỗi cú sinh sản của cá mập trắng mẹ cũng vô cùng chật vật khi phải mang thai tới 12-18 tháng mới sinh được vài chú cá con dài chừng một mét rưỡi tự lập hoàn toàn!". Bố cục: Chú cá mập trắng con dài 1,5m mới sinh đã bơi độc lập dũng cảm giữa dòng hải lưu đại dương xanh.
```
</details>

<details><summary>L38</summary>

```text
HÌNH L38 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tiếng còi mãn cuộc vang lên! Trận đấu hôm nay cho thấy dù mang biệt danh Vua Biển Trốn Chạy trước bầy Cá Voi Sát Thủ quá tầm, Cá Mập Trắng vẫn là kiến trúc sư giữ cân bằng tuyệt vời cho hệ sinh thái đại dương suốt hàng triệu năm qua!". Bố cục: Tiếng còi mãn cuộc sân vận động: chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng vẫy vây chào khán đài trên nền biển xanh sạch đẹp giữ cân bằng sinh thái đại dương.
```
</details>

<details><summary>L39</summary>

```text
HÌNH L39 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Theo bạn, nếu hai chú Vua Biển Trốn Chạy trưởng thành phối hợp chiến thuật cùng nhau thì liệu có xoay chuyển nổi thế trận trước cặp Port và Starboard không? Hãy bình luận đội hình dự đoán của bạn ngay dưới khán đài nhé!". Bố cục: Đội hình chiến thuật giả tưởng: hai chú chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng trao đổi bảng chiến thuật xem có đối đầu nổi cặp vây lưng Port & Starboard không cùng dấu hỏi.
```
</details>

<details><summary>L40</summary>

```text
HÌNH L40 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "KHOAN ĐÃ! Bộ phận kỹ thuật vừa nối đường dây từ xưởng chế tác vũ khí giữa rừng rậm Amazon để chuẩn bị cho Tập 58! Trên màn hình radar vừa hiện lên BÓNG ĐEN CỦA MỘT CHIẾN BINH BIẾT BAY khổng lồ ẩn mình trên ngọn cây cao chót vót!". Bố cục: Cảnh teaser Tập 58 cực kỳ bí ẩn: giữa ngọn cây cao chót vót rừng rậm Amazon hiện ra BÓNG ĐEN CHIM SĂN MỒI KHỔNG LỒ sải cánh lượn lờ trên tán lá kèm dấu hỏi chấm vàng. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này.
```
</details>

<details><summary>L41</summary>

```text
HÌNH L41 (16:9 ngang, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bóng đen bí ẩn này sở hữu khuôn mặt lông xòe rộng như đĩa ăng-ten thu âm thanh... và cặp móng vuốt sau dài tới 13cm — TO NGANG MÓNG GẤU XÁM BẮC MỸ dùng để bóp nát xương và nhấc bổng cả khỉ lẫn con lười ngay giữa không trung! Bạn đoán xem cỗ máy săn mồi trên tán rừng Tập 58 là loài chim nào? Bình luận đáp án ngay nhé!". Bố cục: Cảnh teaser Tập 58: cận cảnh BÓNG ĐEN ĐẦU ĐĨA LÔNG như ăng-ten radar cùng cặp MÓNG VUỐT SAU dài 13cm to ngang vuốt gấu xám Bắc Mỹ nhấc bổng bóng dáng khỉ trên tán rừng kèm dấu hỏi lớn. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này.
```
</details>

<details><summary>S01</summary>

```text
HÌNH S01 (DỌC 9:16, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Kẻ săn mồi khiến cả thế giới khiếp sợ dài 6m nặng 2 tấn với 300 chiếc răng tam giác...". Bố cục: chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng dài 6m nặng 2 tấn khoe hàng 300 chiếc răng tam giác bén ngót giữa sân vận động đại dương.
```
</details>

<details><summary>S02</summary>

```text
HÌNH S02 (DỌC 9:16, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "lại bỏ chạy biệt tăm cả năm trời chỉ vì nhìn thấy một đôi vây lưng màu đen trắng!". Bố cục: chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng giật mình ngoái nhìn khi thấy bóng dáng hai chiếc vây lưng đen trắng khổng lồ trồi lên mặt biển.
```
</details>

<details><summary>S03</summary>

```text
HÌNH S03 (DỌC 9:16, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Hung thần bị dọa sợ đó chính là Cá Mập Trắng!". Bố cục: chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng đeo băng đô võ sĩ quay ngoắt 180 độ tăng tốc bỏ chạy thục mạng khỏi đấu trường biển sâu.
```
</details>

<details><summary>S04</summary>

```text
HÌNH S04 (DỌC 9:16, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Năm 2009 tại đảo Farallon, thiết bị định vị ghi nhận toàn bộ cá mập trắng đồng loạt bỏ chạy ngay trong vài giờ sau khi Cá Voi Sát Thủ xuất hiện!". Bố cục: Bản đồ vệ tinh đảo Farallon năm 2009 hiện biểu đồ tất cả cá mập trắng biến mất chỉ sau vài giờ khi Cá Voi Sát Thủ đi ngang. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này.
```
</details>

<details><summary>S05</summary>

```text
HÌNH S05 (DỌC 9:16, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Thậm chí ở Nam Phi, cặp Cá Voi Sát Thủ tên Port và Starboard còn nắm thóp được tử huyệt của Cá Mập Trắng:". Bố cục: Bờ biển Nam Phi giới thiệu cặp tiền đạo Port & Starboard với hai chiếc vây lưng đổ nghiêng đặc trưng áp sát từ hai bên. KHÔNG có chú cá mập trắng đeo băng đô đỏ trong cảnh này.
```
</details>

<details><summary>S06</summary>

```text
HÌNH S06 (DỌC 9:16, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "chúng lật ngửa con cá mập khiến nó rơi vào trạng thái tê liệt đơ cứng rồi phẫu thuật". Bố cục: chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng bị lật ngửa bụng lên trên rơi vào trạng thái tê liệt đơ cứng hoàn toàn không nhúc nhích nổi.
```
</details>

<details><summary>S07</summary>

```text
HÌNH S07 (DỌC 9:16, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "lấy đúng... lá gan béo chiếm gần 1/3 cơ thể và bỏ phần thịt còn lại!". Bố cục: Bảng giải phẫu chỉ đúng lá gan béo chiếm gần 1/3 trọng lượng cơ thể được cặp cá voi sát thủ nhắm tới trong khi bỏ lại phần thân.
```
</details>

<details><summary>S08</summary>

```text
HÌNH S08 (DỌC 9:16, phong cách Bình Luận Đấu Trường Thể Thao Biển Sâu (Deep-Sea Arena Broadcast) và nhân vật chú cá mập trắng đeo băng đô đỏ và đai vô địch vàng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Đúng là núi cao còn có núi cao hơn giữa lòng đại dương!". Bố cục: Hai chú Cá Voi Sát Thủ chạm vây chiến thắng giữa sân vận động đại dương trong khi chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng đeo va li bơi ra xa, khép lại câu chuyện.
```
</details>

<details><summary>_first_long</summary>

```text
Tạo hình ảnh (cảnh 1/41 của video YouTube về Cá Mập Trắng). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Bình Luận Trực Tiếp Đấu Trường Biển Sâu & Bảng Điểm Thể Thao Retro (Deep-Sea Arena Sports Broadcast & Scoreboard Ink): nét vẽ thể thao kịch tính sắc sảo kết hợp bảng tỷ số xanh navy - vàng gold, vạch sân vận động đại dương và mũi tên chiến thuật cam rực; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng. Nhân vật phụ cố định: anh bình luận viên thể thao đeo tai nghe micro đứng trên bục bình luận đại dương xanh; chú nhân vật hoạt hình ngơ ngác đội mũ cổ động viên giơ cờ hỏi ngạc nhiên; cụ già khán giả râu trắng cầm cặp kính xem rạp phim hàm cá mập lo lắng. 
```
</details>

<details><summary>_first_shorts</summary>

```text
Tạo hình ảnh (cảnh 1/8 của video YouTube Shorts về Cá Mập Trắng). QUY CHUẨN CHUNG cho mọi cảnh: tỉ lệ DỌC 9:16; phong cách Bình Luận Trực Tiếp Đấu Trường Biển Sâu & Bảng Điểm Thể Thao Retro (Deep-Sea Arena Sports Broadcast & Scoreboard Ink): nét vẽ thể thao kịch tính sắc sảo kết hợp bảng tỷ số xanh navy - vàng gold, vạch sân vận động đại dương và mũi tên chiến thuật cam rực; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú cá mập trắng hoạt hình mạnh mẽ thân trên xanh xám bụng trắng, đeo chiếc đai vô địch vàng và băng đô thể thao đỏ trên đầu, hàm răng tam giác đặc trưng. Nhân vật phụ: anh bình luận viên thể thao đeo tai nghe micro đứng trên bục bình luận đại dương xanh; chú nhân vật hoạt hình ngơ ngác đội mũ cổ động viên giơ cờ hỏi ngạc nhiên; cụ già khán giả râu trắng cầm cặp kính xem rạp phim hàm cá mập lo lắng. 
```
</details>

## 7. SEO

- **title:** Cá Mập Trắng: Vì Sao Hung Thần 2 Tấn Bỏ Chạy Cả Năm?! | Tập 57
- **hook_paragraph:** Tường thuật trực tiếp cuộc đụng độ chấn động đại dương: vì sao Cá Mập Trắng nặng 2 tấn sở hữu 300 răng tam giác và radar điện trường Lorenzini vẫn lập tức bỏ chạy gần cả năm khỏi đảo Farallon khi Cá Voi Sát Thủ (Tập 35) xuất hiện, và cách cặp sát thủ Port & Starboard lật ngửa moi đúng lá gan!
- **question:** Theo bạn, nếu hai chú Cá Mập Trắng trưởng thành hợp sức đấu lại cặp Port & Starboard thì có xoay chuyển nổi thế trận không? Và bạn đoán bóng đen trên tán rừng Amazon có vuốt dài 13cm ngang gấu xám ở Tập 58 là loài chim nào?
- **next_teaser:** Tập 58: Kỹ sư vũ khí phân tích cỗ máy săn mồi trên tán rừng Amazon có móng vuốt sau dài 13cm to hơn cả vuốt gấu xám, chuyên bắt khỉ và lười!
- **shorts_title:** Hung thần 2 tấn bỏ chạy biệt tăm cả năm vì vây đen này?! 🦈⚡ #độngvật #cámập
- **shorts_desc:** Dữ liệu định vị chứng minh Cá Mập Trắng rời bỏ đảo Farallon chỉ trong vài giờ khi Cá Voi Sát Thủ xuất hiện — và ở Nam Phi cặp Port & Starboard còn biết lật ngửa nó để moi đúng lá gan béo!
- **bullets:** Vũ khí Cá Mập Trắng: 300 chiếc răng cưa 7cm, cơ quan Lorenzini dò nhịp tim và cú lao 56km/h · Sự kiện đảo Farallon (2009): toàn bộ cá mập trắng bỏ chạy trong vài giờ khi Orca đi ngang · Chiến thuật của cặp Port & Starboard Nam Phi: lật ngửa gây tê liệt trương lực (tonic immobility) · Sự thật bảo tồn: <10 vụ tử vong/năm toàn cầu so với gần 100 triệu cá mập bị con người đánh bắt
- **tags:** cá mập trắng, ca map trang, cá mập trắng vs cá voi sát thủ, cá voi sát thủ săn cá mập trắng, port và starboard, động vật đại dương, vẽ chuyện hoang dã, thế giới động vật, tập 57

## 8. Lệnh tái tạo tập này (theo thứ tự)

```bash
python src/episode/pipeline.py check  projects/tap-57-ca-map-trang
python src/episode/pipeline.py tts    projects/tap-57-ca-map-trang     # chạy nền; part đã có trong audio/vs/ được giữ
python src/episode/pipeline.py align  projects/tap-57-ca-map-trang     # match >= 0.9 mỗi chương
python src/episode/pipeline.py spec   projects/tap-57-ca-map-trang     # phải in 'spec OK'
python scripts/audit_beats.py projects/tap-57-ca-map-trang              # Image reuse: {} ; mọi hold 3-15s
python src/episode/pipeline.py render projects/tap-57-ca-map-trang --force
python scripts/beat_sheet.py projects/tap-57-ca-map-trang               # xem renders/beat_audit/sceneXX.jpg
python scripts/hum_probe.py projects/tap-57-ca-map-trang/audio/shorts.wav projects/tap-57-ca-map-trang/renders/tap-57-ca-map-trang_shorts.mp4
python src/episode/pipeline.py qa     projects/tap-57-ca-map-trang
python src/episode/pipeline.py seo    projects/tap-57-ca-map-trang
python src/episode/episode_doc.py     projects/tap-57-ca-map-trang
```
