# PHIM TÀI LIỆU TOÀN TẬP #01 — SƯ TỬ CHÂU PHI · TÀI LIỆU SẢN XUẤT ĐẦY ĐỦ (`tap-61-su-tu-chau-phi`)

> Tài liệu sinh tự động từ dữ liệu thật của tập bằng `python src/episode/episode_doc.py projects/tap-61-su-tu-chau-phi`.
> Dùng nó làm **khuôn mẫu đối chiếu** khi làm lại/làm tập mới: mỗi câu thoại ↔ 1 hình ↔ 1 prompt ↔ sticker chỉ đúng chi tiết.
> Quy trình chuẩn: `.agents/skills/core/episode-production/SKILL.md` · Hướng dẫn tổng: `docs/QUY_TRINH_SAN_XUAT_TAP_CHUAN.md`.

> **Format kể chuyện:** `F_DOC` · **Persona giọng:** `nha_lam_phim_tai_lieu` (`docs/strategy/FORMAT_KE_CHUYEN.md`, `docs/HE_THONG_GIONG_DOC_DA_PHONG_CACH.md`).

## 1. Tổng quan & kết quả

| Mục | Giá trị |
|---|---|
| Con vật | Sư Tử Châu Phi |
| Tiêu đề YouTube | Sư Tử Châu Phi Toàn Tập: Từ Tiếng Gầm 114 dB Đến Liên Minh Mapogo Ngoài Đời Thực |
| Video dài | `renders/tap-61-su-tu-chau-phi_long.mp4` — 38:02.1 (2282.1s) |
| Shorts | `renders/tap-61-su-tu-chau-phi_shorts.mp4` — 0:54.5 (54.5s) |
| Thumbnail | `renders/tap-61-su-tu-chau-phi_thumbnail.jpg` |
| Số hình | dài 234 beat / 233 ảnh riêng; Shorts 12 beat |
| Giọng | VoiceStudio OmniVoice, clone `assets/voice_refs/adam_funny_ep1.wav`, speed 1.05, steps 32, **tempo dài 1.1**, Shorts tempo tự tính (≥ 1.1) |
| Thời lượng tối thiểu video dài | 35:00.0 (TASTE-61) |

## 2. Nhân vật & quy chuẩn hình

Prompt mở đầu chat Gemini (quy chuẩn chung + nhân vật cố định) đã dùng thật:

```text
Tạo hình ảnh (cảnh 1/233 của video YouTube về Sư Tử Châu Phi). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách tranh minh họa vẽ tay đặc trưng cho chủ đề, nét mực sắc nét, màu sắc tương phản cuốn hút, tối giản giàu tính biểu tượng khoa học; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú Sư Tử Châu Phi đực trưởng thành oai vệ với bộ bờm dày màu nâu đen ánh vàng đồng, khuôn mặt sắc sảo biểu cảm giàu cảm xúc, vẽ theo phong cách sổ tay thực địa safari nét mực nâu ấm màu nước vàng thảo nguyên trên nền trắng tinh. Nhân vật phụ cố định: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng; nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari; chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari; nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari; cặp sư tử đực không bờm vùng Tsavo thân hình rắn rỏi bí ẩn dưới ánh trăng đêm, nét vẽ sổ tay thực địa safari; cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari; nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari. 
```

Prompt các hình sau theo mẫu: `HÌNH Lxx (16:9 ngang, cùng quy chuẩn comic 2D whiteboard và cùng nhân vật …; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "<câu>". Bố cục: <TRÁI/GIỮA/PHẢI, ai làm gì, biểu cảm, đạo cụ hình ảnh hóa con số>`

## 3. Lời đọc đưa vào VoiceStudio (nguyên văn, có tag cảm xúc)

Tag chỉ dành cho giọng đọc, **không bao giờ hiện trên phụ đề** (pipeline tự bỏ). Số đọc bằng chữ, phụ đề hiện số qua `display_fix`.

### scene01 — SÁU ANH EM ĐỔI LUẬT CHƠI SABI SAND
*Thẻ chương:* SÁU ANH EM ĐỔI LUẬT THẢO NGUYÊN

*Badge:* `CHƯƠNG 01` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene01_p0.wav` (513 ký tự) · mood `tram_bi_an`

```text
Khi mặt trời đỏ ối vừa chạm đường chân trời của khu bảo tồn Sabi Sand ở Nam Phi vào một buổi chiều năm hai ngàn không trăm lẻ sáu, cả vùng đồng cỏ bỗng im bặt một cách lạ thường. Những bầy linh dương ngừng gặm cỏ, đàn khỉ đầu chó leo vội lên ngọn cây keo cao nhất, còn các kiểm lâm viên lâu năm phải nín thở qua ống nhòm vì cảnh tượng chưa từng thấy trong đời. Từ trong màn bụi vàng bước ra không phải một hay hai chú Sư Tử Châu Phi đực đơn độc, mà là sáu anh em vạm vỡ đi thành một hàng ngang lầm lũi đầy uy lực.
```
**Part 1** → `audio/vs/scene01_p1.wav` (535 ký tự) · mood `nghiem_trang_gia`

```text
Trong tự nhiên hoang dã, sư tử đực thường chỉ liên kết theo cặp đôi hoặc bộ ba để cùng nhau tranh giành lãnh thổ, bởi chia sẻ quyền lực và bạn tình chưa bao giờ là chuyện dễ dàng. Thế nhưng sáu anh em này cùng lớn lên trong một gia tộc khét tiếng mang tên bầy Sparta, cùng chảy chung dòng máu chiến binh và cùng bị đẩy vào thế giới khắc nghiệt từ thuở thiếu niên. Đứng đầu nhóm không phải gã to xác nhất mà là Makulu, người anh cả có chiếc bờm sẫm dày, già hơn các em mình gần hai năm và sở hữu sự điềm tĩnh của một vị tướng lão luyện.
```
**Part 2** → `audio/vs/scene01_p2.wav` (527 ký tự) · mood `hao_hung`

```text
Đi sát bên Makulu là năm người em khác mẹ gồm Pretty Boy, Kinky Tail, Rasta, Dreadlocks và kẻ nổi tiếng đáng sợ nhất trong lịch sử thảo nguyên hiện đại mang cái tên Mr T. Mr T vốn sở hữu chiếc bờm mang phong cách cực kỳ bụi bặm và một tính khí nóng nảy tới mức ngay cả những con sư tử trưởng thành dày dạn kinh nghiệm cũng phải dè chừng mỗi khi chạm mặt. Khi bước vào Sabi Sand, sáu anh em nhà Sparta không đi xin xỏ một góc lãnh thổ nhỏ bé nào cả mà lập tức phát động chiến dịch thâu tóm toàn bộ miền đất trù phú nhất Nam Phi.
```
**Part 3** → `audio/vs/scene01_p3.wav` (546 ký tự) · mood `don_dap`

```text
Chỉ trong vòng hơn một năm đầu tiên, liên minh Mapogo đã lần lượt đánh bại hàng loạt chủ nhân cũ và quét sạch hơn bốn mươi đối thủ cạnh tranh để vẽ lại hoàn toàn bản đồ quyền lực. Diện tích vương quốc mà sáu anh em kiểm soát vào thời kỳ đỉnh cao lên tới bảy mươi ngàn héc-ta, rộng gấp nhiều lần lãnh thổ trung bình của một liên minh sư tử thông thường trên lục địa đen. Tám bầy sư tử cái hùng mạnh với hàng chục thợ săn thiện nghệ lần lượt quy phục dưới quyền bảo hộ của sáu anh em, biến Mapogo thành một đế chế thực sự không có đối thủ xứng tầm.
```
**Part 4** → `audio/vs/scene01_p4.wav` (411 ký tự) · mood `bi_hai`

```text
[laughter] Nếu ví thảo nguyên Sabi Sand lúc bấy giờ như một khu phố cổ yên bình thì sự xuất hiện của liên minh Mapogo giống hệt việc sáu võ sĩ hạng nặng cùng thuê chung một con hẻm rồi đổi luôn luật giao thông. Mỗi đêm buông xuống, thay vì chỉ một giọng trầm đơn lẻ, cả sáu anh em cùng cất tiếng gầm đồng thanh tạo nên một bức tường âm thanh rung chuyển mặt đất khiến mọi kẻ xâm nhập phải quay đầu ngay lập tức.
```
**Part 5** → `audio/vs/scene01_p5.wav` (170 ký tự) · 🎭 cameo `ong_gia_ke`

```text
Ta đã theo dõi thảo nguyên này suốt bốn chục mùa khô rồi, chưa từng thấy một nhóm anh em nào lại biết cách bọc hậu và phối hợp ăn ý như một đội quân thực thụ đến thế đâu!
```
**Part 6** → `audio/vs/scene01_p6.wav` (564 ký tự) · mood `tram_bi_an`

```text
Thế nhưng lịch sử của mọi đế chế vĩ đại, từ loài người cho tới loài Sư Tử Châu Phi, đều ẩn chứa một quy luật tàn nhẫn rằng kẻ thù nguy hiểm nhất đôi khi lại sinh ra từ chính bên trong nội bộ. Suốt sáu năm liền từ hai ngàn không trăm lẻ sáu đến hai ngàn không trăm mười hai, vùng đất rộng bảy mươi ngàn héc-ta kia dần trở nên quá rộng lớn để cả sáu anh em có thể đi tuần cùng nhau. Mr T và người em thân thiết Kinky Tail quyết định tách sang cai quản phần phía Đông rộng lớn, trong khi Makulu cùng ba anh em còn lại giữ chặt địa bàn cốt lõi ở phía Tây giàu con mồi.
```
**Part 7** → `audio/vs/scene01_p7.wav` (362 ký tự) · mood `nghiem_trang_gia`

```text
Sự chia tách tưởng chừng hợp lý về mặt quản lý lãnh thổ ấy lại vô tình mở ra một kẽ hở chết người mà những thế lực trẻ tuổi ở phương Nam đã âm thầm chờ đợi suốt nhiều năm trời. Tháng sáu năm hai ngàn không trăm mười, một liên minh mới gồm năm sư tử đực sung sức mang tên Majingilane đã vượt biên giới tiến thẳng vào lãnh thổ phía Đông chỉ có hai anh em trấn giữ.
```
**Part 8** → `audio/vs/scene01_p8.wav` (578 ký tự) · mood `don_dap`

```text
Trong trận huyết chiến kinh hoàng đêm hôm đó, Kinky Tail rơi vào thế hai đánh năm không cân sức, nhưng vẫn chiến đấu ngoan cường đến hơi thở cuối cùng để bảo vệ vương quốc mình dày công dựng nên. Mr T may mắn thoát khỏi vòng vây với chi chít vết thương và chạy xuyên màn đêm về phía Tây tìm lại các anh em cũ, nhưng trớ trêu thay những năm tháng xa cách đã làm rạn nứt niềm tin thuở nào. Không lâu sau, khi liên minh đối thủ tiến sâu vào vùng lõi, Makulu cùng Pretty Boy dù tuổi đã cao vẫn đứng lên bảo vệ phần đất cuối cùng trong khi đế chế lừng lẫy năm xưa dần đi tới hồi kết.
```
**Part 9** → `audio/vs/scene01_p9.wav` (462 ký tự) · mood `am_ap`

```text
Vào năm hai ngàn không trăm mười hai, khi người anh cả Makulu biến mất lặng lẽ vào sâu trong thảo nguyên ở độ tuổi gần mười lăm năm — một kỷ lục cực hiếm đối với sư tử đực hoang dã — huyền thoại Mapogo chính thức khép lại. Các nhà làm phim tài liệu và giới sinh học đã dành hàng chục năm nghiên cứu câu chuyện có thật này vì nó phơi bày trọn vẹn bản chất của loài Sư Tử Châu Phi: kiêu hãnh, trung thành, đầy tham vọng nhưng cũng cực kỳ mong manh trước thời gian.
```
**Part 10** → `audio/vs/scene01_p10.wav` (526 ký tự) · mood `hao_hung`

```text
Nhưng câu chuyện về sáu anh em Mapogo mới chỉ là một lát cắt nhỏ trong lịch sử hào hùng kéo dài hàng trăm ngàn năm của loài mèo vĩ đại nhất trên mặt đất này. Để hiểu trọn vẹn vì sao một loài mèo lại bỏ lối sống đơn độc của cả họ nhà mèo để dựng nên những đế chế liên minh như Mapogo, chúng ta cần quay ngược đồng hồ về nửa triệu năm trước. Chào mừng bạn đến với tập phim tài liệu toàn tập đầu tiên của kênh: hành trình đi trọn cuộc đời, khoa học giải phẫu và những huyền thoại có thật nhất về Vua Thảo Nguyên — Sư Tử Châu Phi!
```
**Part 11** → `audio/vs/scene01_p11.wav` (333 ký tự) · mood `tram_bi_an`

```text
[surprise-oh] Và bí mật đầu tiên sắp mở ra ngay lát nữa đây sẽ khiến bạn phải bất ngờ: tổ tiên của Sư Tử Châu Phi từng không hề sống riêng ở châu Phi nóng bỏng, mà từng bước đi giữa tuyết trắng của kỷ băng hà! Hãy mở trang hồ sơ cổ sinh học để khám phá thời kỳ hoàng kim khi họ hàng nhà sư tử từng làm bá chủ gần như toàn bộ địa cầu.
```

### scene02 — TỪ SƯ TỬ HANG KỶ BĂNG HÀ ĐẾN HAI PHÂN LOÀI NGÀY NAY
*Thẻ chương:* TỪNG THỐNG TRỊ CẢ ĐỊA CẦU

*Badge:* `CHƯƠNG 02` · *mood mặc định:* `nghiem_trang_gia`

**Part 0** → `audio/vs/scene02_p0.wav` (545 ký tự) · mood `nghiem_trang_gia`

```text
Nếu bạn nghĩ Sư Tử Châu Phi chỉ gắn liền với những trảng cỏ cháy nắng và cây keo tán rộng ở châu Phi, thì hồ sơ di truyền hiện đại sẽ làm đảo lộn hoàn toàn hình dung đó. Trong suốt kỷ nguyên Pleistocene hàng trăm ngàn năm trước, sư tử từng là loài động vật có vú ăn thịt phân bố rộng nhất trên hành tinh, chỉ đứng sau duy nhất loài người chúng ta. Công trình giải mã bộ gen toàn diện đăng trên tạp chí khoa học Viện Hàn lâm Hoa Kỳ năm hai ngàn không trăm hai mươi do nhóm của Marc de Manuel thực hiện đã vẽ lại chính xác cây phả hệ thất lạc này.
```
**Part 1** → `audio/vs/scene02_p1.wav` (534 ký tự) · mood `tram_bi_an`

```text
Theo dữ liệu ADN cổ đại trích xuất từ các mẫu xương hóa thạch, tổ tiên chung của sư tử hiện đại và loài Sư Tử Hang Á-Âu đã tách nhánh vào khoảng năm trăm ngàn năm trước. Sư Tử Hang Á-Âu, mang tên khoa học Panthera spelaea, không hề có chiếc bờm rậm như người anh em châu Phi mà sở hữu bộ lông dày màu xám vàng để chống chọi cái lạnh cắt da của kỷ băng hà. Chúng to lớn hơn sư tử hiện đại khoảng mười đến mười lăm phần trăm và thường xuyên đụng độ trực tiếp với gấu hang khổng lồ, voi ma mút non cùng những bộ lạc thợ săn người cổ đại.
```
**Part 2** → `audio/vs/scene02_p2.wav` (515 ký tự) · mood `hao_hung`

```text
Trên vách hang đá Chauvet tại nước Pháp hơn ba chục ngàn năm tuổi, tổ tiên loài người từng vẽ lại hàng chục chú sư tử hang đang dàn đội hình đi săn sát cạnh nhau cực kỳ sống động. Những bức họa cổ đó chứng minh một chi tiết đáng kinh ngạc: dường như tập tính săn mồi theo nhóm của dòng họ sư tử đã bắt đầu hình thành từ rất sớm giữa miền giá lạnh châu Âu. Nhưng nhánh sư tử cổ đại kỳ vĩ nhất lại băng qua cầu đất liền Bering nối liền nước Nga và Alaska để đặt chân lên châu Mỹ vào khoảng hơn ba trăm ngàn năm trước.
```
**Part 3** → `audio/vs/scene02_p3.wav` (533 ký tự) · mood `don_dap`

```text
Tại vùng đất mới giàu con mồi ấy, chúng tiến hóa thành loài Sư Tử Mỹ Panthera atrox — một trong những cỗ máy đi săn họ mèo lớn nhất từng tồn tại trong lịch sử Trái Đất. Một con Sư Tử Mỹ đực trưởng thành có thể dài hơn ba mét rưỡi tính cả đuôi và nặng vượt mốc ba trăm năm mươi cân, thậm chí những cá thể ngoại cỡ ước tính chạm ngưỡng hơn bốn trăm cân. Tại hố nhựa đường La Brea ở Los Angeles ngày nay, các nhà cổ sinh vật học đã khai quật được hài cốt của gần một trăm cá thể Sư Tử Mỹ từng mắc bẫy khi lao xuống tranh xác voi ma mút.
```
**Part 4** → `audio/vs/scene02_p4.wav` (394 ký tự) · mood `bi_hai`

```text
[laughter] Nếu Sư Tử Hang và Sư Tử Mỹ còn sống đến ngày nay thì câu hỏi muôn thuở trên mạng xã hội rằng hổ hay sư tử mạnh hơn chắc chắn đã có kết quả trong vòng ba giây mà chẳng cần tranh cãi nữa! Đáng tiếc là vào cuối kỷ băng hà khoảng mười hai ngàn năm trước, khi khí hậu ấm lên đột ngột và các loài thú ăn cỏ khổng lồ biến mất hàng loạt, cả Sư Tử Hang lẫn Sư Tử Mỹ đều tuyệt chủng hoàn toàn.
```
**Part 5** → `audio/vs/scene02_p5.wav` (570 ký tự) · mood `nghiem_trang_gia`

```text
Toàn bộ di sản của đế chế họ sư tử từ đó thu gọn lại trong một loài duy nhất còn sống sót cho tới ngày nay: Panthera leo, tổ tiên trực tiếp của những chú Sư Tử Châu Phi mà chúng ta quen thuộc. Nhưng suốt hàng thập kỷ, sách giáo khoa cũ từng chia sư tử thành tới tám hay mười hai phân loài khác nhau theo từng quốc gia như sư tử Transvaal, sư tử Katanga hay sư tử Đông Phi. Mãi đến năm hai ngàn không trăm mười bảy, sau khi phân tích kỹ lưỡng di truyền học, Tổ chức Bảo tồn Thiên nhiên Quốc tế IUCN đã chính thức gộp toàn bộ sư tử hiện đại thành đúng hai phân loài chuẩn.
```
**Part 6** → `audio/vs/scene02_p6.wav` (522 ký tự) · mood `tram_bi_an`

```text
Nhánh thứ nhất mang tên Panthera leo melanochaita, cư trú chủ yếu ở vùng Đông Phi và Nam Phi — nơi sinh sống của những bầy sư tử thảo nguyên Serengeti, Kruger và liên minh Mapogo nổi tiếng. Nhánh thứ hai mang tên Panthera leo leo, phân bố ở vùng Tây Phi, Trung Phi, Bắc Phi trước đây và cả quần thể sư tử châu Á cuối cùng đang ẩn náu trong khu rừng Gir ở Ấn Độ. Điều gây bất ngờ cực lớn cho giới khoa học là sư tử Tây Phi về mặt di truyền lại gần gũi với sư tử Ấn Độ hơn là với chính đồng loại sống ở Đông Phi hay Nam Phi!
```
**Part 7** → `audio/vs/scene02_p7.wav` (423 ký tự) · mood `am_ap`

```text
Cũng thuộc nhánh phía Bắc này từng có một huyền thoại tuyệt đẹp mang tên Sư Tử Barbary vùng dãy núi Atlas Bắc Phi, nổi danh khắp lịch sử La Mã cổ đại nhờ chiếc bờm đen rậm phủ kín tận phần bụng. Đáng buồn là do nạn săn bắn quá mức và mất môi trường sống, cá thể Sư Tử Barbary hoang dã cuối cùng được ghi nhận đã bị bắn hạ tại Maroc vào những năm đầu thế kỷ hai mươi, chỉ còn sót lại vài dòng hậu duệ lai trong các vườn thú.
```
**Part 8** → `audio/vs/scene02_p8.wav` (204 ký tự) · 🎭 cameo `phat_thanh_vien`

```text
Cập nhật bản tin cổ sinh học: hiện tại trong rừng Gir bang Gujarat Ấn Độ, quần thể sư tử châu Á nhờ nỗ lực bảo vệ kiên trì suốt hơn một thế kỷ đã phục hồi từ vài chục cá thể lên hơn sáu trăm bảy mươi con!
```
**Part 9** → `audio/vs/scene02_p9.wav` (531 ký tự) · mood `hao_hung`

```text
Dù thuộc nhánh nào, Sư Tử Châu Phi vẫn là đỉnh cao của hàng triệu năm tiến hóa họ mèo: kích thước đồ sộ, cơ bắp nén chặt như lò xo thép và một bộ não xã hội phức tạp hiếm có. Một chú Sư Tử Châu Phi đực trưởng thành trung bình nặng khoảng một trăm chín mươi cân, còn những cá thể khổng lồ ở miền Nam châu Phi có thể chạm ngưỡng hơn hai trăm bảy mươi cân. Trong khi đó, sư tử cái nhẹ hơn đáng kể, nặng trung bình khoảng một trăm hai mươi đến một trăm năm mươi cân, đổi lại chúng sở hữu thân hình dẻo dai và tốc độ xoay trở tuyệt hảo.
```
**Part 10** → `audio/vs/scene02_p10.wav` (537 ký tự) · mood `tram_bi_an`

```text
Sư tử cũng là loài mèo duy nhất trên Trái Đất có sự khác biệt ngoại hình rõ rệt giữa con đực và con cái — giới sinh học gọi đó là hiện tượng dị hình giới tính nổi bật nhất họ Mèo. Nhờ vậy mà ngay từ khoảng cách hàng trăm mét giữa đồng cỏ mênh mông, bất kỳ sinh vật nào cũng nhận ra ngay đâu là chiến binh canh giữ biên giới và đâu là sát thủ săn mồi chính của cả bầy. Thế nhưng trước khi trở thành những vị vua bất khả xâm phạm nặng hai tạ ấy, mọi chú Sư Tử Châu Phi đều phải bắt đầu từ một sinh linh bé xíu mù lòa nặng chưa đầy hai cân.
```
**Part 11** → `audio/vs/scene02_p11.wav` (351 ký tự) · mood `am_ap`

```text
[sigh] Và con đường từ hang đá sơ sinh đến ngày khoác lên mình chiếc bờm trưởng thành lại là hành trình khốc liệt bậc nhất tự nhiên — nơi tám mươi phần trăm sư tử con sẽ không bao giờ kịp lớn! Hãy cùng bước vào Chương Ba để chứng kiến tận mắt vòng đời sinh tử của một chú Sư Tử Châu Phi từ ngày đầu mở mắt cho đến những năm tháng lưu vong khắc nghiệt.
```

### scene03 — TỪ HANG ĐÁ SƠ SINH ĐẾN KIẾP DU MỤC NOMAD
*Thẻ chương:* 80% KHÔNG KỊP TRƯỞNG THÀNH

*Badge:* `CHƯƠNG 03` · *mood mặc định:* `am_ap`

**Part 0** → `audio/vs/scene03_p0.wav` (547 ký tự) · mood `am_ap`

```text
Sau một trăm mười ngày mang thai, khi cảm nhận cơn chuyển dạ sắp tới, nàng Sư Tử Cái Châu Phi sẽ lặng lẽ tách khỏi đại gia đình để tìm một nơi ẩn náu bí mật nhất trên thảo nguyên. Đó thường là những khe đá chồng lên nhau gọi là kopje hoặc một bụi lau sậy rậm kín gió, nơi linh cẩu và kền kền khó lòng đánh hơi thấy những sinh linh non nớt sắp chào đời. Mỗi lứa sinh thường có từ một đến bốn chú sư tử con, mỗi bé chỉ nặng chừng một cân rưỡi, mắt nhắm nghiền hoàn toàn và khoác bộ lông lốm đốm những chấm tròn màu nâu như ngụy trang trong bóng râm.
```
**Part 1** → `audio/vs/scene03_p1.wav` (525 ký tự) · mood `nghiem_trang_gia`

```text
Trong suốt mười ngày đầu tiên, các bé hoàn toàn bất lực và sống dựa hoàn toàn vào sữa mẹ, cho đến khi đôi mắt xanh xám dần mở ra và đôi chân nhỏ bắt đầu chập chững bước những bước đầu tiên. Đáng kinh ngạc ở chỗ người mẹ không hề ở cố định một chỗ: cứ vài ngày một lần, nàng lại cẩn thận ngậm từng đứa con vào gáy để chuyển sang hang mới nhằm xóa sạch dấu vết mùi hương khỏi kẻ săn mồi. Phải đợi đến khi đàn con cứng cáp ở tuần thứ sáu đến tuần thứ tám, sư tử mẹ mới chính thức đưa các con quay trở lại ra mắt toàn bộ bầy đàn.
```
**Part 2** → `audio/vs/scene03_p2.wav` (394 ký tự) · mood `am_ap`

```text
Khoảnh khắc ấy mở ra một trong những cảnh tượng ấm áp nhất của thế giới hoang dã: bởi sư tử cái trong cùng một bầy thường sinh con gần như cùng một thời điểm, chúng lập nên một nhà trẻ khổng lồ ngoài trời. Mọi bà mẹ đều sẵn sàng cho con của chị em mình bú sữa chung, trông chừng lũ nhỏ khi các thành viên khác đi săn, tạo nên hệ thống nuôi con tập thể bền chặt hiếm thấy trong giới thú ăn thịt.
```
**Part 3** → `audio/vs/scene03_p3.wav` (404 ký tự) · mood `bi_hai`

```text
[laughter] Và bạn biết món đồ chơi yêu thích nhất của những chú sư tử con tám tuần tuổi là gì không? Chính là cái chùm lông ở đầu đuôi của mấy ông bố sư tử đực to xác đang cố gắng đánh một giấc trưa ngon lành! Mấy trò cắn tai, rình mò rồi nhảy bổ vào lưng nhau trông thì vô hại và đáng yêu hết sức, nhưng thực chất đó là những bài học đầu tiên về kỹ thuật giữ thăng bằng, bám cổ con mồi và phối hợp nhóm.
```
**Part 4** → `audio/vs/scene03_p4.wav` (157 ký tự) · 🎭 cameo `be_con`

```text
Này đứng yên nào, tớ đang tập làm thợ săn số một của thảo nguyên đấy! Đợi vài mùa mưa nữa xem, chiếc đuôi của bố cũng không thoát nổi cú vồ thần sầu này đâu!
```
**Part 5** → `audio/vs/scene03_p5.wav` (579 ký tự) · mood `tram_bi_an`

```text
Thế nhưng tuổi thơ thần tiên giữa nhà trẻ thảo nguyên ấy lại mong manh hơn bất cứ ai có thể tưởng tượng, bởi thống kê thực địa cho thấy gần tám mươi phần trăm sư tử con sẽ không qua nổi tuổi hai năm. Kẻ thù đầu tiên là nạn đói mỗi mùa khô kéo dài, khi các đàn linh dương đầu bò di cư xa hàng trăm cây số và trên bàn tiệc bầy đàn, sư tử đực trưởng thành luôn ăn trước còn sư tử con thường chỉ được ăn phần cuối cùng. Ngoài ra, linh cẩu đốm, báo hoa mai, trăn đá và cả những đàn trâu rừng hung dữ luôn rình rập bất kỳ giây phút lơ là nào khi các bà mẹ buộc phải rời hang đi săn xa.
```
**Part 6** → `audio/vs/scene03_p6.wav` (890 ký tự) · mood `nghiem_trang_gia`

```text
Nhưng thảm kịch tàn khốc nhất trong cuộc đời một chú Sư Tử Châu Phi non lại không đến từ linh cẩu hay cơn đói, mà đến từ chính đồng loại của chúng khi quyền lực bầy đàn đổi chủ. Trong công trình kinh điển năm một ngàn chín trăm tám mươi ba, hai nhà sinh học Craig Packer và Anne Pusey đã giải mã hiện tượng gây chấn động mang tên giết con non khi lật đổ bầy đàn. Bởi một liên minh sư tử đực mới chiếm được bầy trung bình chỉ giữ được ngai vàng khoảng hai đến ba năm trước khi bị kẻ trẻ hơn đánh bại, nên mỗi tháng trôi qua với chúng đều là cuộc chạy đua với thời gian. Nếu để sư tử cái tiếp tục nuôi đàn con nhỏ của vị vua cũ suốt gần hai năm, những kẻ thắng trận sẽ mất sạch cơ hội truyền lại dòng gen của chính mình. Do đó, những kẻ xâm nhập mới sẽ tìm cách loại bỏ toàn bộ đàn con dưới chín tháng tuổi để kích thích các bà mẹ nhanh chóng bước vào chu kỳ sinh sản mới chỉ sau vài tuần lễ.
```
**Part 7** → `audio/vs/scene03_p7.wav` (361 ký tự) · mood `am_ap`

```text
Nhưng các bà mẹ sư tử cái không hề cam chịu thụ động: chúng thường liên kết quyết liệt để bảo vệ con, thậm chí sẵn sàng dẫn đàn con lớn trốn biệt khỏi bầy hoặc dùng chiến thuật giao phối giả để đánh lừa kẻ chiếm đóng. Những chú sư tử con nào may mắn sống sót qua tất cả cơn giông tố ấy đến năm hai tuổi sẽ bước vào bước ngoặt chia ly đau lòng nhất của cuộc đời.
```
**Part 8** → `audio/vs/scene03_p8.wav` (485 ký tự) · mood `hao_hung`

```text
Các cô con gái hầu hết sẽ được giữ lại ở cùng mẹ, dì và chị em để kế thừa lãnh thổ suốt đời, trở thành trái tim vững chãi của bầy đàn qua nhiều thế hệ. Ngược lại, những chàng trai trẻ mới lớn vừa nhú chút lông bờm quanh cổ sẽ bị chính cha chú trong bầy gầm gừ xua đuổi không thương tiếc khỏi quê hương! Quy luật nghe có vẻ phũ phàng ấy thực chất là cơ chế thiên tài của tự nhiên nhằm ngăn chặn giao phối cận huyết và giữ cho dòng máu Sư Tử Châu Phi luôn khỏe mạnh qua hàng ngàn thế hệ.
```
**Part 9** → `audio/vs/scene03_p9.wav` (511 ký tự) · mood `tram_bi_an`

```text
Từ khoảnh khắc rời khỏi vòng tay mẹ, những chàng trai trẻ chính thức bước vào kiếp sống lang bạt đầy sóng gió mà các nhà sinh học gọi là giai đoạn du mục — hay nomad. Không có bầy đàn hỗ trợ săn mồi, không có vùng đất an toàn để ngủ yên, chúng buộc phải lần mò trên những hành lang hẹp giữa biên giới của các lãnh chúa trưởng thành hung dữ. Họ phải học cách tự săn những con mồi nhỏ lẻ, thậm chí cướp thịt từ linh cẩu hoặc báo săn, và sống trong cảnh nơm nớp lo sợ bị các ông vua địa phương phát hiện đánh đuổi.
```
**Part 10** → `audio/vs/scene03_p10.wav` (564 ký tự) · mood `don_dap`

```text
Chính trong những năm tháng gian khổ nhất ấy, tình huynh đệ sắt đá ra đời: những anh em ruột hoặc những kẻ lang thang cùng cảnh ngộ kết thành liên minh để nương tựa nhau sinh tồn. Chúng cùng nhau tập luyện qua từng cuộc chạm trán, cơ bắp ngày càng vạm vỡ, tiếng gầm dần trầm xuống đầy nội lực và bộ bờm quanh cổ bắt đầu mọc dày rậm rạp khi chạm mốc bốn đến năm tuổi. Khi hội đủ sức mạnh và sự ăn ý, liên minh du mục sẽ chọn thời cơ thách thức một ông vua đã già yếu để chiếm lấy bầy đàn đầu tiên — chính thức khép lại vòng lặp nghiệt ngã của quyền lực thảo nguyên.
```
**Part 11** → `audio/vs/scene03_p11.wav` (540 ký tự) · mood `hao_hung`

```text
Nếu một chú sư tử đực làm chủ bầy sống được đến mười hay mười hai tuổi ngoài tự nhiên đã là kỳ tích, trong khi sư tử cái nhờ được bầy đàn che chở có thể thọ tới mười lăm hay mười sáu tuổi. Đằng sau hình ảnh oai vệ ấy là cả một cỗ máy sinh học tinh vi được tự nhiên chế tạo suốt nửa triệu năm để sinh tồn giữa vùng đất khắc nghiệt nhất châu Phi. Hãy bước vào Chương Bốn để mổ xẻ toàn bộ kho siêu vũ khí của Sư Tử Châu Phi: từ bí mật dây thanh quản vuông tạo ra tiếng gầm chấn động tám cây số, cho đến cái bẫy nhiệt chết người của bộ bờm đen!
```

### scene04 — TIẾNG GẦM 114 DB & CÁI GIÁ ĐẮT CỦA BỜM ĐEN
*Thẻ chương:* BÍ MẬT BỜM ĐEN & TIẾNG GẦM

*Badge:* `CHƯƠNG 04` · *mood mặc định:* `hao_hung`

**Part 0** → `audio/vs/scene04_p0.wav` (361 ký tự) · mood `hao_hung`

```text
Nếu có một âm thanh đủ sức khiến sống lưng của cả con người hiện đại cũng phải lạnh toát giữa màn đêm yên tĩnh, thì đó chính là tiếng gầm rền vang của Sư Tử Châu Phi. Âm lượng tiếng gầm ở cự ly gần có thể đạt tới một trăm mười bốn đề-xi-ben — tương đương tiếng một chiếc máy cưa xích gào rú ngay sát tai — và truyền đi xa tới tám cây số giữa đồng cỏ phẳng lặng!
```
**Part 1** → `audio/vs/scene04_p1.wav` (982 ký tự) · mood `nghiem_trang_gia`

```text
Nhưng bạn có bao giờ tự hỏi: tại sao mèo nhà, báo săn hay báo sư tử dù có phổi khỏe đến mấy cũng chỉ kêu meo meo hoặc rít lên, còn sư tử lại tạo ra được âm trầm rung chuyển mặt đất như vậy không? Câu trả lời đã được nhóm nhà khoa học Sarah Klemuk, Tobias Riede và Ingo Titze công bố năm hai ngàn không trăm mười một trên tạp chí PLoS ONE sau khi giải phẫu chi tiết thanh quản của sư tử và hổ. Trong khi hầu hết các loài động vật có vú sở hữu dây thanh quản dạng hình tam giác mỏng dễ rung ở tần số cao, thì dây thanh quản của sư tử lại mang hình vuông phẳng và cực kỳ dày đầy mỡ đàn hồi! Cấu trúc hình vuông kỳ lạ ấy cho phép dây thanh quản chịu được áp suất luồng khí cực lớn từ phổi mà không bị rách, đồng thời dễ dàng rung chậm ở tần số siêu trầm chỉ từ bốn mươi đến hai trăm héc. Cộng thêm chiếc xương móng mềm dẻo có thể kéo dài khoang cộng hưởng giống như ống loa kèn đồng cỡ lớn, Sư Tử Châu Phi chẳng cần tốn nhiều sức vẫn phát đi bản tuyên ngôn chủ quyền vang dội khắp vùng.
```
**Part 2** → `audio/vs/scene04_p2.wav` (381 ký tự) · mood `bi_hai`

```text
[laughter] Nói một cách dễ hiểu, sư tử không hề la hét bằng sức trâu, mà nó có sẵn một dàn loa siêu trầm hàng hiệu được tiến hóa lắp miễn phí ngay trong cổ họng từ lúc chào đời! Và điều thú vị là tiếng gầm ấy không chỉ để dọa đối thủ: mỗi chú sư tử sở hữu một chất giọng trầm bổng riêng biệt giống như vân tay, giúp các thành viên trong bầy nhận ra nhau ngay giữa đêm tối mịt mùng.
```
**Part 3** → `audio/vs/scene04_p3.wav` (561 ký tự) · mood `tram_bi_an`

```text
Rời khỏi cổ họng xuống đến phần cổ và vai, chúng ta chạm mặt với biểu tượng nổi tiếng nhất của loài Sư Tử Châu Phi — chiếc bờm kiêu hãnh từng khiến bao thế hệ nhà sinh học phải đau đầu tranh cãi. Suốt hơn một thế kỷ kể từ thời Charles Darwin, ai cũng tin rằng bờm sư tử chỉ có tác dụng làm chiếc áo giáp giảm chấn thương khi các con đực cắn vào cổ nhau trong những trận đấu giành lãnh thổ. Thế nhưng công trình thực nghiệm lừng danh đăng trên tạp chí Science năm hai ngàn không trăm lẻ hai của Peyton West và Craig Packer lại hé lộ một bí mật táo bạo hơn nhiều!
```
**Part 4** → `audio/vs/scene04_p4.wav` (671 ký tự) · mood `hao_hung`

```text
Hai nhà khoa học đã chơi một nước cờ cực kỳ sáng tạo ngay giữa vườn quốc gia Serengeti: họ dựng những con sư tử nhồi bông kích thước thật với bốn kiểu bờm khác nhau — dài, ngắn, vàng nhạt và đen sẫm — rồi phát tiếng gọi để quan sát phản ứng của sư tử hoang dã. Kết quả làm chấn động giới động vật học: gần chín mươi phần trăm các nàng sư tử cái bước thẳng về phía mô hình bờm đen sẫm, còn những con sư tử đực lạ mặt lại dè chừng né xa mô hình bờm đen nhất! Phân tích dữ liệu thực địa kéo dài nhiều thập kỷ xác nhận sư tử bờm đen thường có nồng độ testosterone cao hơn, sức hồi phục vết thương nhanh hơn, ít bị thương nặng hơn và con cái của chúng sống sót cao hơn rõ rệt.
```
**Part 5** → `audio/vs/scene04_p5.wav` (689 ký tự) · mood `nghiem_trang_gia`

```text
Vậy tại sao không phải chú sư tử đực nào cũng tiến hóa để sở hữu một chiếc bờm đen rậm rạp từ đầu đến chân cho oai phong và dễ có bạn đời? Bằng camera tầm nhiệt hồng ngoại chụp trực tiếp trên thảo nguyên, West và Packer đã phát hiện ra cái giá sinh học cực kỳ tàn nhẫn ẩn sau vẻ đẹp quyền lực kia. Màu đen hấp thụ bức xạ mặt trời khủng khiếp, biến bộ bờm dày thành một chiếc áo khoác lông cừu mặc giữa trưa nắng bốn mươi độ, làm thân nhiệt sư tử đực bờm đen tăng cao hơn rõ rệt so với đồng loại bờm vàng. Khi cơ thể liên tục bị quá nhiệt, tinh hoàn sư tử đực sẽ sản sinh tỷ lệ tinh trùng dị dạng cao hơn, khả năng săn mồi ban ngày sụt giảm và chúng phải tiêu tốn nhiều nước hơn để làm mát.
```
**Part 6** → `audio/vs/scene04_p6.wav` (406 ký tự) · mood `bi_hai`

```text
Đó chính là nguyên lý chấp nhận khuyết tật nổi tiếng trong tiến hóa: một chú sư tử bờm đen đang ngầm tuyên bố với cả thảo nguyên rằng mình khỏe tới mức mang theo cái lò sưởi trên cổ suốt mùa hè vẫn đủ sức đánh bại mọi đối thủ! Cũng vì luật cân bằng nhiệt độ ấy mà những chú sư tử sống ở vùng khí hậu cực nóng như Tsavo ở Kenya thường có bờm rất ngắn, thậm chí gần như trụi bờm hoàn toàn để tránh sốc nhiệt!
```
**Part 7** → `audio/vs/scene04_p7.wav` (190 ký tự) · 🎭 cameo `ga_khong_lo`

```text
Hừm, mặc bộ áo lông dày cộp này dưới trời nắng như đổ lửa mà vẫn phải giữ mặt lạnh cho oai thì cũng mệt lắm chứ đùa à! Thôi cho tôi xin phép đi ngủ đủ hai mươi tiếng một ngày để hồi pin nhé!
```
**Part 8** → `audio/vs/scene04_p8.wav` (440 ký tự) · mood `am_ap`

```text
Và câu nói đùa vừa rồi lại là một sự thật khoa học trăm phần trăm: Sư Tử Châu Phi nổi tiếng là một trong những nhà vô địch ngủ nướng bậc nhất giới động vật có vú, dành từ mười tám đến hai mươi tiếng mỗi ngày để nghỉ ngơi! Chúng không hề lười biếng đâu: vì sở hữu khối cơ bắp khổng lồ đốt cực nhiều năng lượng nhưng lại có rất ít tuyến mồ hôi, ngủ dưới bóng râm ban ngày là chiến lược tiết kiệm calo thiên tài để dồn sức bùng nổ vào ban đêm.
```
**Part 9** → `audio/vs/scene04_p9.wav` (734 ký tự) · mood `hao_hung`

```text
Một khi đôi mắt vàng ấy bật chế độ săn mồi, toàn bộ cỗ máy giải phẫu của Sư Tử Châu Phi lập tức lộ nguyên hình đáng sợ. Trong hàm răng của chúng có bốn chiếc răng nanh cong sắc dài từ bảy đến tám xăng-ti-mét, đủ sức xuyên qua lớp da dày của ngựa vằn và kẹp chặt khí quản con mồi lớn chỉ trong vài giây. Lực cắn của sư tử tuy không đứng đầu họ mèo như báo đốm nhưng vẫn đạt mức cực mạnh, kết hợp cùng bộ vuốt sắc bén dài gần bốn xăng-ti-mét có thể thu gọn vào bao da như lưỡi dao bấm để luôn giữ độ sắc hoàn hảo. Trên bề mặt chiếc lưỡi màu hồng của sư tử phủ đầy hàng trăm gai sừng cứng hướng ngược về phía sau gọi là nhú gai, sắc nhám như giấy ráp giúp chúng lột sạch từng thớ thịt bám trên xương và chải sạch ký sinh trùng trên lông.
```
**Part 10** → `audio/vs/scene04_p10.wav` (411 ký tự) · mood `nghiem_trang_gia`

```text
Ở cự ly ngắn, một nàng sư tử cái có thể bứt tốc lên đến gần tám mươi cây số một giờ và tung cú nhảy xa vượt quá mười mét, nhưng trái tim nhỏ so với thân hình khiến chúng chỉ duy trì tốc độ tối đa trong vài giây ngắn ngủi. Một chi tiết tuyệt đẹp nữa nằm ở đôi mắt: phía sau võng mạc sư tử có lớp màng phản chiếu ánh sáng gọi là tapetum lucidum, giúp thị lực ban đêm của chúng nhạy gấp sáu lần mắt người chúng ta!
```
**Part 11** → `audio/vs/scene04_p11.wav` (402 ký tự) · mood `tram_bi_an`

```text
Sở hữu tiếng gầm một trăm mười bốn đề-xi-ben, thị lực xuyên đêm, móng vuốt dao bấm và cú bứt tốc như tên bắn — nhưng tất cả những siêu vũ khí ấy vẫn chưa phải lý do khiến Sư Tử Châu Phi thống trị thảo nguyên. Vũ khí mạnh nhất thực sự của chúng nằm ở một điều mà không một loài mèo lớn nào khác trên Trái Đất làm được: đó là xã hội mẫu hệ gắn kết trọn đời và những màn hợp tác đỉnh cao trong Chương Năm!
```

### scene05 — XÃ HỘI MẪU HỆ, SỰ THẬT VỀ VAI TRÒ SƯ TỬ ĐỰC & SƯ TỬ TRÈO CÂY ISHASHA
*Thẻ chương:* MÈO LỚN DUY NHẤT SỐNG BẦY

*Badge:* `CHƯƠNG 05` · *mood mặc định:* `hao_hung`

**Part 0** → `audio/vs/scene05_p0.wav` (391 ký tự) · mood `hao_hung`

```text
Trong số gần bốn mươi loài thuộc họ nhà Mèo trên khắp hành tinh — từ hổ Siberia uy nghi, báo đốm Nam Mỹ cho đến báo tuyết vùng Himalaya — gần như tất cả đều chọn lối sống ẩn dật một mình. Duy nhất chỉ có Sư Tử Châu Phi phá vỡ truyền thống hàng triệu năm ấy để xây dựng nên những đại gia đình đông đúc gọi là bầy đàn, thường gồm từ mười đến mười lăm thành viên và đôi khi lên tới ba mươi con!
```
**Part 1** → `audio/vs/scene05_p1.wav` (754 ký tự) · mood `nghiem_trang_gia`

```text
Tại sao sư tử lại cần sống bầy trong khi hổ sống một mình vẫn săn mồi cực kỳ thành công? Suốt nhiều thập kỷ, giới khoa học từng cho rằng lý do đơn giản là để dễ săn những con mồi khổng lồ như trâu rừng. Thế nhưng những phân tích thực địa dài hơi của giáo sư Craig Packer lại cho thấy săn mồi chỉ là một phần nhỏ, còn động lực sống còn thực sự lại nằm ở hai chữ: giữ đất và giữ con! Giữa vùng thảo nguyên mênh mông đầy biến động, những khu vực hội tụ đủ nguồn nước, bóng râm và điểm giao nhau của sông suối là bất động sản vàng mà bầy nào cũng muốn tranh giành. Một nàng sư tử đơn độc không bao giờ giữ nổi mảnh đất vàng ấy trước một nhóm ba hay bốn nàng sư tử khác, và càng không thể một mình chống chọi đám sư tử đực ngoại lai hay bầy linh cẩu đông đảo.
```
**Part 2** → `audio/vs/scene05_p2.wav` (556 ký tự) · mood `am_ap`

```text
Vì vậy, trái tim vĩnh cửu của mọi bầy Sư Tử Châu Phi không phải những ông vua bờm đen oai vệ mà chính là hội chị em sư tử cái có chung huyết thống từ bà, mẹ, dì cho đến con gái và cháu gái. Các ông vua sư tử đực có thể đến rồi đi sau vài ba năm ngắn ngủi, nhưng hội chị em sư tử cái có thể gắn bó với nhau và truyền lại vùng lãnh thổ qua hàng chục năm liền không đổi chủ. Mỗi buổi chiều trước khi đi săn, chúng thực hiện nghi thức chào hỏi cực kỳ thân mật là cọ mạnh trán và má vào nhau kèm tiếng rên trầm khe khẽ để chia sẻ mùi hương chung của cả gia tộc.
```
**Part 3** → `audio/vs/scene05_p3.wav` (401 ký tự) · mood `bi_hai`

```text
Và nhắc tới bầy sư tử, chắc hẳn bạn từng nghe câu chuyện trào phúng quen thuộc rằng sư tử cái đi làm còng lưng còn mấy ông sư tử đực chỉ biết nằm phơi bụng chờ ăn sẵn đúng không? Khoan vội oan ức cho các ông vua thảo nguyên nhé! Thực tế khoa học chứng minh sư tử cái đúng là đảm nhiệm từ tám mươi lăm đến chín mươi phần trăm các chuyến săn mồi hằng ngày, nhưng sư tử đực hoàn toàn không hề ăn bám đâu!
```
**Part 4** → `audio/vs/scene05_p4.wav` (214 ký tự) · 🎭 cameo `ba_trum`

```text
Này các cậu phóng viên ghi rõ vào sổ nhé: mấy anh chàng bờm đen kia đừng hòng bị chê là lười! Đêm qua không có anh ấy ra mặt đuổi cổ đám linh cẩu và cản liên minh hàng xóm thì cả đàn con nhà này đã gặp đại họa rồi!
```
**Part 5** → `audio/vs/scene05_p5.wav` (715 ký tự) · mood `hao_hung`

```text
Đúng như lời nữ thủ lĩnh vừa nói, nhiệm vụ sống còn của sư tử đực là tuần tra hàng chục cây số đường biên giới mỗi đêm, đánh dấu lãnh thổ bằng tiếng gầm và nước tiểu, đồng thời sẵn sàng liều mạng quyết đấu với mọi kẻ xâm lược. Chưa dừng lại ở đó, khi mục tiêu là những quái thú siêu nặng như trâu rừng châu Phi trưởng thành nặng gần một tấn hay hươu cao cổ cao năm mét, chính sức nặng cơ bắp của sư tử đực mới là đòn kết liễu quyết định! Hơn nữa, nghiên cứu gắn vòng cổ vệ tinh tại Nam Phi còn phát hiện sư tử đực hoàn toàn tự săn mồi cực giỏi trong các bụi rậm rạp, nơi chiếc bờm nặng không cản trở nhiều bằng đồng cỏ trống trải — chỉ là chúng làm điều đó kín đáo vào ban đêm nên máy quay du khách ít thấy mà thôi!
```
**Part 6** → `audio/vs/scene05_p6.wav` (324 ký tự) · mood `tram_bi_an`

```text
Sư tử vốn là loài săn mồi trên mặt đất nặng nề đến mức hầu hết mọi người đều đinh ninh chúng không hề biết leo trèo như báo hoa mai. Thế nhưng nếu bạn đặt chân tới vùng Ishasha thuộc vườn quốc gia Queen Elizabeth ở Uganda hay khu vực hồ Manyara ở Tanzania, bạn sẽ phải dụi mắt ba lần trước một cảnh tượng tưởng chừng phi lý!
```
**Part 7** → `audio/vs/scene05_p7.wav` (632 ký tự) · mood `hao_hung`

```text
Trên những cành cây sung cổ thụ và cây keo cao cách mặt đất từ bốn đến sáu mét, cả một bầy Sư Tử Châu Phi nặng hàng trăm cân đang vắt vẻo buông thõng bốn chân ngủ trưa ngon lành như những chú mèo khổng lồ! Các nhà sinh thái học đã tìm ra hai lời giải thích vô cùng hợp lý cho biệt tài lạ đời này: thứ nhất, ở những vùng đầm lầy nóng ẩm đó, mặt đất đầy ruồi tsetse hút máu cực kỳ khó chịu nên leo lên cao giúp sư tử thoát khỏi đám côn trùng phiền toái. Thứ hai, tán cây cao đón gió mát hơn mặt đất vài độ C, đồng thời biến thành đài quan sát lý tưởng giúp cả bầy dễ dàng nhìn thấy đàn linh dương Uganda đang gặm cỏ từ xa hàng cây số!
```
**Part 8** → `audio/vs/scene05_p8.wav` (564 ký tự) · mood `am_ap`

```text
Đáng kinh ngạc hơn nữa là tập tính trèo cây ấy không hề được mã hóa cứng trong gen, mà nó là một nét văn hóa địa phương được mẹ truyền cho con qua từng thế hệ bằng cách quan sát và bắt chước! Bầy đàn đoàn kết, phân công chặt chẽ và thậm chí biết sáng tạo cả văn hóa thích nghi môi trường — nhưng màn trình diễn đỉnh cao nhất của Sư Tử Châu Phi vẫn chỉ thực sự bắt đầu khi mặt trời khuất bóng. Hãy mở Chương Sáu để khám phá bí mật săn đêm không trăng do giới khoa học chứng minh và những trận huyết chiến không khoan nhượng với các đối thủ sừng sỏ nhất lục địa đen!
```

### scene06 — CHIẾN THUẬT SĂN ĐÊM KHÔNG TRĂNG & CUỘC CHIẾN VỚI TRÂU RỪNG, LINH CẨU
*Thẻ chương:* ĐÊM KHÔNG TRĂNG ĐÁNG SỢ NHẤT

*Badge:* `CHƯƠNG 06` · *mood mặc định:* `don_dap`

**Part 0** → `audio/vs/scene06_p0.wav` (338 ký tự) · mood `tram_bi_an`

```text
Nếu bạn đang đi cắm trại giữa thảo nguyên Đông Phi và nhìn lên bầu trời đêm thấy vầng trăng tròn vành vạnh sáng rực như chiếc đèn pha, hãy thở phào nhẹ nhõm một chút. Ngược lại, đêm nguy hiểm nhất khi đối mặt với Sư Tử Châu Phi lại chính là những đêm không trăng tối đen như mực — khi bàn tay đưa ra trước mặt cũng chẳng nhìn rõ năm ngón!
```
**Part 1** → `audio/vs/scene06_p1.wav` (850 ký tự) · mood `nghiem_trang_gia`

```text
Sự thật rợn người này đã được chứng minh bằng dữ liệu thực địa khổng lồ trong công trình năm hai ngàn không trăm mười một trên tạp chí PLoS ONE của giáo sư Craig Packer và các cộng sự tại Tanzania. Phân tích hàng trăm cuộc đi săn của đàn sư tử Serengeti suốt nhiều năm kết hợp hồ sơ các vụ sư tử tấn công tại vùng nông thôn Tanzania, nhóm nghiên cứu phát hiện độ đầy của mặt trăng ảnh hưởng trực tiếp tới cái bụng của Vua Thảo Nguyên! Trong những đêm trăng tròn sáng rõ, linh dương đầu bò, ngựa vằn và trâu rừng có thể phát hiện bóng sư tử tiếp cận từ xa để kịp thời bỏ chạy, khiến nhiều đàn sư tử rơi vào cảnh nhịn đói suốt nhiều đêm liền. Ngược lại, vào những đêm không trăng tối mịt, thị lực ban đêm nhạy gấp sáu lần của sư tử biến bóng tối thành tấm áo tàng hình tuyệt đối, giúp chúng dễ dàng áp sát sát rạt con mồi trước khi tung đòn quyết định!
```
**Part 2** → `audio/vs/scene06_p2.wav` (446 ký tự) · mood `don_dap`

```text
Thậm chí công trình của Packer còn phát hiện một quy luật khiến người dân địa phương giật mình: các vụ sư tử tấn công con người tại Tanzania tăng vọt đúng vào giai đoạn vài ngày ngay sau đêm trăng tròn! Lý do cực kỳ logic về mặt sinh học: sau nhiều đêm trăng sáng không bắt nổi con mồi hoang dã nên bụng đói cồn cào, đúng lúc trăng bắt đầu mọc muộn để lại vài tiếng đầu tối đen khi người dân vẫn còn đi lại ngoài trời, sư tử lập tức chớp thời cơ!
```
**Part 3** → `audio/vs/scene06_p3.wav` (666 ký tự) · mood `hao_hung`

```text
Khi bước vào một cuộc săn tập thể điển hình, hội chị em sư tử cái không hề lao bừa vào con mồi mà triển khai một đội hình chiến thuật tinh vi như bàn cờ quân sự. Thường thì hai đến ba nàng sư tử nhanh nhẹn nhất sẽ âm thầm vòng rộng sang hai bên tạo thành hai gọng kìm bên cánh, tận dụng chiều gió để mùi cơ thể không bay về phía đàn linh dương. Trong khi đó, những nàng sư tử to khỏe và giàu kinh nghiệm nhất ẩn mình bất động ở trung tâm giống như một bức tường mai phục kiên nhẫn chờ hiệu lệnh. Đúng khoảnh khắc cánh trái bất ngờ lộ diện khiến con mồi hoảng loạn quay đầu chạy ngược lại, chúng tự đâm thẳng vào vòng tay đã giăng sẵn của đội mai phục giữa trung tâm!
```
**Part 4** → `audio/vs/scene06_p4.wav` (356 ký tự) · mood `nghiem_trang_gia`

```text
Nhờ phối hợp nhịp nhàng như vậy, tỷ lệ săn thành công của sư tử nhảy vọt từ mức chỉ khoảng mười bảy đến mười chín phần trăm khi đi một mình lên khoảng ba mươi phần trăm khi săn theo nhóm! Dù vậy, con số ba mươi phần trăm ấy cũng nói lên một sự thật phũ phàng: cứ mười lần dốc sức lao đi săn thì đến bảy lần Vua Thảo Nguyên phải ngậm ngùi trắng tay quay về!
```
**Part 5** → `audio/vs/scene06_p5.wav` (160 ký tự) · mood `bi_hai`

```text
Thế giới hoang dã rõ ràng chẳng dễ sống như trong phim hoạt hình chút nào: không hề có chuyện chỉ cần gầm một tiếng là đồ ăn tự xếp hàng dâng tới tận miệng đâu!
```
**Part 6** → `audio/vs/scene06_p6.wav` (553 ký tự) · mood `don_dap`

```text
Không chỉ chật vật kiếm ăn, Sư Tử Châu Phi còn phải thường xuyên đối mặt với những kẻ thù truyền kiếp đủ sức lấy mạng cả vị vua nặng hai tạ chỉ sau một sai lầm nhỏ. Đối thủ nguy hiểm hàng đầu chính là trâu rừng châu Phi — những cỗ xe tăng nặng bảy trăm đến tám trăm cân với cặp sừng cứng như thép đúc tạo thành chiếc mũ bảo hiểm kiên cố trên đỉnh trán. Một chú trâu rừng bị cô lập có thể trở thành bữa tiệc thịnh soạn nuôi sống cả bầy sư tử suốt ba ngày, nhưng nếu cả đàn trâu quay lại phản công giải cứu đồng loại thì cục diện đảo ngược trong chớp mắt!
```
**Part 7** → `audio/vs/scene06_p7.wav` (605 ký tự) · mood `tram_bi_an`

```text
[surprise-ah] Kẻ thù truyền kiếp thứ hai nổi tiếng khắp màn ảnh là linh cẩu đốm — nhưng bạn hãy chuẩn bị tinh thần nghe một cú lật kèo khoa học đảo ngược hoàn toàn bộ phim Vua Sư Tử tuổi thơ! Suốt hàng chục năm, ai cũng tưởng linh cẩu chỉ là lũ hèn nhát chuyên ăn xác thối và rình cướp mồi của sư tử, nhưng thực tế nghiên cứu tại Serengeti và Ngorongoro lại chứng minh điều hoàn toàn ngược lại! Linh cẩu đốm là những thợ săn đường dài siêu hạng với lực cắn nghiền nát cả xương ống, tự săn phần lớn khẩu phần của mình — và chính sư tử mới là bên thường xuyên chạy tới cướp thịt từ miệng linh cẩu nhiều hơn!
```
**Part 8** → `audio/vs/scene06_p8.wav` (446 ký tự) · mood `don_dap`

```text
Tuy nhiên, cuộc chiến giữa sư tử và linh cẩu thực chất là cuộc chiến quân số sòng phẳng: khi số lượng linh cẩu áp đảo gấp bốn lần trở lên, chúng lập tức hợp vây đòi lại con mồi, trừ khi một chú sư tử đực trưởng thành xuất hiện! Các nhà khoa học thậm chí ghi nhận sư tử đực mang mối thâm thù bản năng cực lớn với linh cẩu đầu đàn và sẵn sàng lao tới tiêu diệt chúng không phải để ăn thịt mà đơn thuần để loại trừ đối thủ cạnh tranh trong lãnh thổ.
```
**Part 9** → `audio/vs/scene06_p9.wav` (624 ký tự) · mood `nghiem_trang_gia`

```text
Bên bờ sông thì lại là vương quốc của cá sấu sông Nile dài năm mét: trên cạn sư tử có thể dằn mặt cá sấu, nhưng chỉ cần sơ sẩy bước xuống mép nước sâu một bước là cú xoay tử thần có thể kéo cả con sư tử trưởng thành xuống đáy! Còn trước những gã khổng lồ thực sự như voi châu Phi trưởng thành nặng sáu tấn hay hà mã hung dữ nặng ba tấn, ngay cả những liên minh sư tử hùng mạnh nhất cũng biết điều nhường đường từ xa. Thậm chí ngay cả một sinh vật bé xíu như nhím châu Phi với bộ lông gai sắc nhọn dài ba chục xăng-ti-mét cũng có thể khiến một chú sư tử trẻ thiếu kinh nghiệm bị nhiễm trùng nặng nếu quá liều lĩnh vồ vào mặt!
```
**Part 10** → `audio/vs/scene06_p10.wav` (550 ký tự) · mood `tram_bi_an`

```text
Qua hàng triệu năm, Sư Tử Châu Phi đã vượt qua mọi đối thủ tự nhiên trên thảo nguyên — từ trâu rừng, linh cẩu cho đến cá sấu khổng lồ. Thế nhưng khi bước sang kỷ nguyên hiện đại và chạm mặt một loài linh trưởng hai chân biết chế tạo đường sắt, súng trường và cả lòng trắc ẩn sâu sắc, số phận của Vua Thảo Nguyên rẽ sang những ngã rẽ kịch tính chưa từng có! Hãy mở Chương Bảy để lắng nghe ba câu chuyện có thật từng làm chấn động cả thế giới về mối duyên kỳ lạ giữa Sư Tử Châu Phi và con người: cặp bóng ma Tsavo, chú sư tử Christian và bi kịch Cecil!
```

### scene07 — BÓNG MA TSAVO 1898, CHÚ SƯ TỬ CHRISTIAN & BI KỊCH CECIL
*Thẻ chương:* BA CÂU CHUYỆN CHẤN ĐỘNG THẾ GIỚI

*Badge:* `CHƯƠNG 07` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene07_p0.wav` (627 ký tự) · mood `tram_bi_an`

```text
Tháng ba năm một ngàn tám trăm chín mươi tám, giữa vùng đất khô nóng khắc nghiệt gần con sông Tsavo thuộc Kenya ngày nay, hàng ngàn công nhân đang gấp rút dựng một cây cầu sắt cho tuyến đường sắt nối Uganda ra bờ biển. Đột nhiên, một nỗi kinh hoàng không tên bao trùm toàn bộ công trường: cứ mỗi khi đêm không trăng buông xuống, hai bóng thú khổng lồ lặng lẽ luồn qua hàng rào gai cao dày để lôi công nhân biến mất vào màn đêm! Suốt chín tháng trời đằng đẵng, cặp sư tử đực không bờm kỳ lạ ấy đã gieo rắc nỗi sợ hãi tới mức hàng trăm công nhân bỏ chạy tán loạn, khiến cả công trình đường sắt chiến lược phải đình trệ hoàn toàn.
```
**Part 1** → `audio/vs/scene07_p1.wav` (653 ký tự) · mood `nghiem_trang_gia`

```text
Trung tá John Henry Patterson — vị kỹ sư trưởng người Ireland trực tiếp chỉ huy công trình — đã mất hàng tháng trời đặt bẫy, thức trắng đêm trên giàn gỗ cao mới lần lượt hạ được cả hai con vào tháng mười hai năm một ngàn tám trăm chín mươi tám. Trong cuốn hồi ký nổi tiếng sau đó, ông ước tính cặp Bóng Ma Tsavo đã sát hại tới hơn một trăm ba mươi lăm người — một con số kinh hoàng sau này được Hollywood chuyển thể thành bộ phim nổi tiếng Bóng Ma Trong Bóng Tối. Thế nhưng hơn một thế kỷ sau, vào năm hai ngàn không trăm lẻ chín, hai nhà khoa học Justin Yeakel và Bruce Patterson đã làm một cuộc điều tra pháp y sinh học đột phá đăng trên tạp chí PNAS!
```
**Part 2** → `audio/vs/scene07_p2.wav` (435 ký tự) · mood `hao_hung`

```text
Họ lấy mẫu lông và collagen trong xương từ tiêu bản gốc của cặp sư tử Tsavo lưu giữ tại Bảo tàng Field ở Chicago để phân tích tỷ lệ đồng vị bền của carbon và nitơ — giống như đọc lại thực đơn nhật ký mấy tháng cuối đời của chúng! Kết quả khoa học gây bất ngờ lớn: số nạn nhân thực sự mà cặp sư tử Tsavo đã ăn vào khoảng ba mươi lăm người — chỉ bằng khoảng một phần tư lời đồn trăm năm, trong đó một con ăn phần lớn hơn hẳn con còn lại!
```
**Part 3** → `audio/vs/scene07_p3.wav` (589 ký tự) · mood `tram_bi_an`

```text
Và điều quan trọng hơn cả con số là lời giải cho bí ẩn hàng thế kỷ: tại sao hai chú sư tử hoang dã lại bỏ qua thú rừng để mạo hiểm săn con người suốt chín tháng trời? Khi soi kỹ hộp sọ của con sư tử đầu đàn, các nhà khoa học rùng mình phát hiện chiếc răng nanh dưới bên phải của nó bị gãy sát gốc cùng một ổ áp-xe xương hàm sưng tấy cực kỳ đau đớn! Cùng đúng năm một ngàn tám trăm chín mươi tám ấy, đại dịch tả trâu bò rinderpest quét qua Đông Phi đã xóa sổ hàng triệu con trâu và linh dương, đẩy cặp sư tử bị đau răng cùng đường phải chọn con mồi yếu mềm nhất gần nguồn nước là con người!
```
**Part 4** → `audio/vs/scene07_p4.wav` (928 ký tự) · mood `am_ap`

```text
Nếu Tsavo là bóng tối đầy bi kịch giữa người và sư tử, thì câu chuyện có thật thứ hai cách đó bảy mươi năm lại mở ra một điều kỳ diệu ấm áp khiến hàng trăm triệu người trên thế giới phải rơi nước mắt. Vào năm một ngàn chín trăm sáu mươi chín, tại trung tâm thương mại xa hoa bậc nhất London là Harrods, nước Anh khi ấy vẫn chưa ban hành luật cấm bán thú hoang. Tình cờ dạo qua khu trưng bày, hai chàng trai trẻ người Úc là John Rendall và Anthony Bourke sững sờ nhìn thấy một chú sư tử con bé nhỏ đang bị nhốt trong chiếc lồng chật hẹp. Động lòng trắc ẩn, họ quyết định mua chú bé về chăm sóc, đặt tên là Christian và nuôi ngay trong căn hộ nhỏ phía trên một cửa hàng nội thất cổ trên đường King's Road giữa lòng thủ đô London! Chú sư tử nhỏ lớn nhanh như thổi, hiền lành như một chú mèo khổng lồ, thậm chí còn được phép chạy chơi trên bãi cỏ khu vườn nhà thờ địa phương và đi dạo trên ghế sau chiếc xe mui trần giữa phố London!
```
**Part 5** → `audio/vs/scene07_p5.wav` (462 ký tự) · mood `nghiem_trang_gia`

```text
Nhưng chỉ chưa đầy một năm sau, khi Christian đã nặng gần tám mươi cân và chiếc lồng phố thị trở nên quá chật chội, John và Anthony hiểu rằng tình yêu thực sự không phải là giữ mãi chú bên mình mà là trả chú về với quê hương châu Phi. Nhờ sự kết nối của hai diễn viên bộ phim Born Free, họ đã đưa Christian bay sang khu bảo tồn Kora ở Kenya để nhờ nhà bảo tồn huyền thoại George Adamson giúp chú học lại kỹ năng sống hoang dã và hòa nhập vào một bầy sư tử tự do.
```
**Part 6** → `audio/vs/scene07_p6.wav` (740 ký tự) · mood `am_ap`

```text
Một năm sau ngày chia tay, vào năm một ngàn chín trăm bảy mươi mốt, John và Anthony quay lại Kenya để thăm cậu bé năm xưa — bất chấp lời cảnh báo rằng Christian nay đã trở thành thủ lĩnh một bầy sư tử hoang dã và có thể đã hoàn toàn quên họ. Từ trên sườn đồi cao, một chú sư tử đực trưởng thành bờm vàng óng tiến xuống từng bước thận trọng, dừng lại vài giây đánh hơi... rồi bất ngờ lao vọt tới, nhưng thay vì tấn công, Christian nhẹ nhàng ôm chầm lấy cổ hai người bạn cũ và dụi đầu hệt như chú mèo con năm nào! Thậm chí Christian còn dẫn cả hai cô bạn sư tử cái trong bầy mới của mình tới giới thiệu với hai người bạn cũ — một thước phim tư liệu quý giá chứng minh trí nhớ xã hội và tình cảm bền sâu đáng kinh ngạc của loài Sư Tử Châu Phi!
```
**Part 7** → `audio/vs/scene07_p7.wav` (582 ký tự) · mood `tram_bi_an`

```text
Thế nhưng chỉ hơn bốn thập kỷ sau khoảnh khắc đẹp như cổ tích ấy, một vụ việc đau lòng vào tháng bảy năm hai ngàn không trăm mười lăm lại một lần nữa khiến cả hành tinh phải bàng hoàng thức tỉnh. Tại vườn quốc gia Hwange ở Zimbabwe có một vị vua nổi tiếng khắp thế giới mang tên Cecil: mười ba tuổi, sở hữu bộ bờm đen nhánh tuyệt đẹp và đeo vòng cổ định vị GPS thuộc dự án nghiên cứu lâu đời của Đại học Oxford. Cecil vốn rất thân thiện với các xe nghiên cứu và là trụ cột cùng người anh em Jericho bảo vệ hàng chục sư tử cái cùng đàn con nhỏ của chúng khỏi các liên minh bên ngoài.
```
**Part 8** → `audio/vs/scene07_p8.wav` (724 ký tự) · mood `nghiem_trang_gia`

```text
Vào một đêm tháng bảy năm hai ngàn không trăm mười lăm, Cecil bị một nhóm thợ săn chiến lợi phẩm dùng mồi nhử dụ bước ra khỏi ranh giới an toàn của vườn quốc gia rồi bị bắn trọng thương bằng cung tên trước khi bị kết liễu sau nhiều giờ đau đớn. Cái chết oan uổng của Cecil ngay lập tức châm ngòi cho làn sóng phẫn nộ chưa từng có trên toàn cầu, thúc đẩy hàng loạt hãng hàng không lớn cấm vận chuyển chiến lợi phẩm săn bắn và khiến nhiều quốc gia siết chặt luật nhập khẩu liên quan tới sư tử! Và điều khiến các nhà sinh học rơi nước mắt xúc động nhất sau bi kịch ấy chính là chú sư tử Jericho — người đồng đội không hề có cùng huyết thống với Cecil nhưng đã ở lại chiến đấu bảo vệ trọn vẹn đàn con nhỏ của người bạn đã khuất!
```
**Part 9** → `audio/vs/scene07_p9.wav` (444 ký tự) · mood `am_ap`

```text
Ba câu chuyện có thật — Tsavo của sự đau đớn, Christian của tình bạn vượt giống loài và Cecil của lời cảnh tỉnh nhân loại — đều cùng chỉ về một câu hỏi lớn nhất của thế kỷ hai mươi mốt. Liệu trong tương lai vài chục năm nữa, con cháu chúng ta có còn được nghe thấy tiếng gầm một trăm mười bốn đề-xi-ben vang vọng giữa thảo nguyên châu Phi nữa hay không? Hãy cùng bước vào Chương Tám — chương cuối cùng nhưng chứa đựng tia hy vọng rực sáng nhất!
```

### scene08 — BẢO TỒN SƯ TỬ CHÂU PHI & PHÁT MINH LION LIGHTS CỦA CẬU BÉ 11 TUỔI
*Thẻ chương:* ÁNH ĐÈN NHỎ CỨU CẢ ĐẾ CHẾ

*Badge:* `CHƯƠNG 08` · *mood mặc định:* `am_ap`

**Part 0** → `audio/vs/scene08_p0.wav` (546 ký tự) · mood `tram_bi_an`

```text
Nếu bạn nhìn lên tấm bản đồ phân bố của Sư Tử Châu Phi ngày hôm nay và so sánh với đúng một thế kỷ trước, một cảm giác xót xa sẽ ập tới ngay lập tức. Theo đánh giá mới nhất của Sách Đỏ Liên minh Bảo tồn Thiên nhiên Quốc tế IUCN năm hai ngàn không trăm hai mươi bốn, loài Sư Tử Châu Phi đang nằm trong diện Sắp Nguy Cấp ở mức báo động đỏ! Từ con số ước tính khoảng hai trăm ngàn cá thể từng kiêu hãnh đi lại khắp lục địa đen vào thế kỷ trước, ngày nay toàn bộ quần thể sư tử hoang dã chỉ còn vỏn vẹn khoảng hai mươi ngàn đến hai mươi lăm ngàn con!
```
**Part 1** → `audio/vs/scene08_p1.wav` (667 ký tự) · mood `nghiem_trang_gia`

```text
Chúng đã hoàn toàn biến mất khỏi hơn chín mươi phần trăm vùng phân bố lịch sử của mình — trong đó nhánh sư tử Tây Phi còn rơi vào tình trạng Cực Kỳ Nguy Cấp khi chỉ còn vài trăm cá thể trưởng thành sót lại ngoài tự nhiên. Nguyên nhân của cuộc suy giảm khốc liệt ấy không chỉ đến từ săn trộm hay buôn bán xương thú trái phép, mà gốc rễ lớn nhất lại nằm ở sự thu hẹp môi trường sống và xung đột sinh kế hằng ngày giữa người dân với sư tử. Khi các trang trại chăn nuôi bò cừu trải rộng sát ranh giới vườn quốc gia, sư tử đói đôi khi mò vào tấn công gia súc vào ban đêm — và người chăn nuôi để bảo vệ tài sản nuôi sống cả gia đình buộc phải dùng giáo hoặc bả độc trả đũa.
```
**Part 2** → `audio/vs/scene08_p2.wav` (643 ký tự) · mood `am_ap`

```text
[surprise-wa] Bài toán nan giải ấy từng khiến biết bao chuyên gia bảo tồn quốc tế phải bó tay suốt hàng chục năm trời — cho đến khi một lời giải thiên tài lại đến từ một cậu bé chăn bò mười một tuổi người Maasai tại Kenya! Cậu bé ấy tên là Richard Turere, sống ngay rìa phía Nam vườn quốc gia Nairobi tại vùng Kitengela, nơi từ năm chín tuổi cậu đã đảm nhận trọng trách mỗi ngày chăn dắt và canh giữ đàn bò quý giá của cha mình. Suốt nhiều tháng trời, những chú Sư Tử Châu Phi từ trong vườn quốc gia liên tục lẻn vào chuồng lúc nửa đêm cắn chết từng con bò — tài sản lớn nhất của cả gia đình Richard — khiến cậu bé vô cùng đau lòng và mất ngủ.
```
**Part 3** → `audio/vs/scene08_p3.wav` (370 ký tự) · mood `hao_hung`

```text
Thay vì cầm giáo đi giết sư tử, Richard bắt đầu quan sát thật kỹ tập tính của chúng bằng con mắt tinh tường của một nhà khoa học bẩm sinh. Cậu thử đốt lửa trại quanh chuồng nhưng lửa lại vô tình soi sáng giúp sư tử nhìn rõ đàn bò hơn; cậu dựng bù nhìn rơm nhưng sư tử quá thông minh, chỉ sau đúng hai đêm chúng nhận ra bù nhìn chẳng nhúc nhích nên cứ thế nhảy thẳng qua!
```
**Part 4** → `audio/vs/scene08_p4.wav` (485 ký tự) · mood `bi_hai`

```text
Rồi một đêm đi tuần cầm chiếc đèn pin nhỏ trên tay, Richard bỗng phát hiện một chi tiết vàng mười: mỗi khi ánh sáng đèn pin đung đưa di chuyển qua lại, lũ sư tử lập tức khựng lại và lặng lẽ bỏ đi vì tưởng có người đang thức canh gác! Một ý tưởng thiên tài lóe sáng trong đầu cậu bé mười một tuổi chưa từng qua một trường lớp kỹ thuật điện nào: nếu không thể thức cả đêm cầm đèn đi tuần, tại sao không chế ra một hàng đèn tự biết nhấp nháy luân phiên như có người đang đi quanh chuồng?!
```
**Part 5** → `audio/vs/scene08_p5.wav` (432 ký tự) · mood `hao_hung`

```text
Richard tận dụng bình ắc quy xe hơi cũ, một tấm pin năng lượng mặt trời nhỏ, bộ ngắt mạch đèn xi-nhan tháo từ chiếc xe máy hỏng cùng hàng loạt bóng đèn LED tái chế để tự tay đấu nối quanh hàng rào chuồng bò. Mỗi khi màn đêm buông xuống, dãy bóng đèn LED hướng ra ngoài thảo nguyên lập tức chớp tắt nối tiếp nhau theo vòng tròn, đánh lừa hoàn toàn thị giác của lũ sư tử rằng con người đang cầm đuốc đi tuần không ngừng nghỉ suốt đêm!
```
**Part 6** → `audio/vs/scene08_p6.wav` (251 ký tự) · mood `am_ap`

```text
Điều kỳ diệu xảy ra ngay lập tức: kể từ đêm đầu tiên bật hệ thống đèn mang tên Lion Lights ấy lên, gia đình Richard không còn mất thêm một con bò nào nữa — và cả bầy Sư Tử Châu Phi ngoài kia cũng hoàn toàn an toàn, chẳng hề bị thương lấy một sợi lông!
```
**Part 7** → `audio/vs/scene08_p7.wav` (285 ký tự) · 🎭 cameo `phat_thanh_vien`

```text
Tin vui chấn động từ Kenya: phát minh Lion Lights của cậu bé Richard Turere không chỉ đưa em bước lên sân khấu TED toàn cầu năm hai ngàn không trăm mười ba, giành học bổng danh giá mà còn được nhân rộng tới hàng ngàn trang trại khắp châu Phi để người và sư tử cùng chung sống hòa bình!
```
**Part 8** → `audio/vs/scene08_p8.wav` (923 ký tự) · mood `am_ap`

```text
Câu chuyện của Richard Turere dạy cho chúng ta một chân lý tuyệt đẹp: bảo tồn Sư Tử Châu Phi không phải là cuộc chiến chọn người hay chọn thú, mà là dùng trí tuệ và lòng thấu hiểu để hai loài cùng có chỗ đứng dưới bầu trời chung. Nhìn lại toàn bộ hành trình dài chúng ta vừa đi qua hôm nay, từ liên minh sáu anh em Mapogo lẫy lừng ở Sabi Sand cho đến tổ tiên Sư Tử Hang và Sư Tử Mỹ thời băng hà nửa triệu năm trước. Từ vòng đời khốc liệt nơi tám mươi phần trăm sư tử con không kịp trưởng thành, tiếng gầm một trăm mười bốn đề-xi-ben từ dây thanh quản vuông, cái giá nhiệt độ của chiếc bờm đen cho đến xã hội mẫu hệ gắn kết trọn đời và nghệ thuật săn đêm không trăng. Và cuối cùng là những mảnh ghép lịch sử đầy cảm xúc giữa sư tử và loài người: cặp bóng ma Tsavo năm một ngàn tám trăm chín mươi tám, cái ôm đoàn tụ bất hủ của Christian, hồi chuông cảnh tỉnh từ Cecil và ánh sáng hy vọng Lion Lights của cậu bé người Maasai.
```
**Part 9** → `audio/vs/scene08_p9.wav` (439 ký tự) · mood `hao_hung`

```text
Sư Tử Châu Phi chưa bao giờ chỉ là một hình ảnh đẹp trên bìa sách hay một biệt danh Vua Muôn Loài nói cho oai — chúng là nhịp đập sống động nhất của cả hệ sinh thái thảo nguyên châu Phi suốt nửa triệu năm qua. Chừng nào tiếng gầm siêu trầm ấy còn vang lên dưới bầu trời sao châu Phi và chừng nào những ánh đèn trí tuệ như của Richard Turere còn tiếp tục thắp sáng, vương miện của Vua Thảo Nguyên chắc chắn sẽ còn tỏa sáng cho muôn đời sau!
```
**Part 10** → `audio/vs/scene08_p10.wav` (566 ký tự) · mood `am_ap`

```text
Cảm ơn bạn rất nhiều vì đã đồng hành trọn vẹn cùng chúng mình trong tập Phim Tài Liệu Toàn Tập đầu tiên về Sư Tử Châu Phi hôm nay! Trong toàn bộ những câu chuyện có thật vừa rồi — từ liên minh Mapogo, cặp bóng ma Tsavo, cái ôm của Christian cho đến cậu bé Richard Turere — khoảnh khắc nào khiến bạn ấn tượng sâu sắc nhất? Hãy để lại bình luận bên dưới để cùng trò chuyện nhé! Và đừng quên nhấn đăng ký kênh cùng bình luận tên loài động vật mà bạn muốn chúng mình thực hiện tiếp trong Phim Tài Liệu Toàn Tập số hai — hẹn gặp lại bạn trong hành trình kỳ thú tiếp theo!
```

### Shorts → `audio/vs/shorts.wav`

```text
Bạn có biết tại sao sư tử đực bờm càng đen sẫm lại càng được sư tử cái mê mẩn, nhưng chính chiếc bờm ấy lại là bản án mùa hè khủng khiếp nhất?! Năm hai ngàn không trăm lẻ hai, hai nhà khoa học Peyton West và Craig Packer đã đặt những con sư tử giả với màu bờm khác nhau ngay giữa vườn quốc gia Serengeti! Kết quả gây bất ngờ: bờm càng đen chứng tỏ nồng độ testosterone càng cao, sức chiến đấu càng khỏe và con cái sinh ra có tỷ lệ sống sót vượt trội! Nhưng cái giá phải trả cực kỳ đắt đỏ: màu đen hấp thụ nhiệt mặt trời như mặc áo phao mùa hè giữa chảo lửa châu Phi, làm thân nhiệt tăng vọt và giảm chất lượng tinh trùng! Chưa hết đâu! Ngoài đời thực còn có liên minh sáu anh em sư tử Mapogo từng thống trị cả vùng Sabi Sand suốt sáu năm liền và đổi luật chơi của cả thảo nguyên! Chưa kể bí mật tiếng gầm một trăm mười bốn đề-xi-ben vang xa tám cây số, lý do chúng thích săn đêm không trăng, và phát minh đèn chớp cứu cả đàn bò của cậu bé mười một tuổi! Nhưng liệu giữa thế giới hiện đại chỉ còn hơn hai mươi ngàn cá thể, Vua Thảo Nguyên có giữ được vương miện của mình? Hãy bấm vào video tài liệu toàn tập bên dưới để xem trọn hành trình!
```

**Whisper prompt:** ``

**display_fix (chữ đọc → chữ hiện trên phụ đề):**

| Lời đọc | Phụ đề |
|---|---|
| hai ngàn không trăm hai mươi bốn | 2024 |
| hai ngàn không trăm hai mươi | 2020 |
| hai ngàn không trăm mười bảy | 2017 |
| hai ngàn không trăm mười lăm | 2015 |
| hai ngàn không trăm mười ba | 2013 |
| hai ngàn không trăm mười hai | 2012 |
| hai ngàn không trăm mười một | 2011 |
| hai ngàn không trăm mười | 2010 |
| hai ngàn không trăm lẻ chín | 2009 |
| hai ngàn không trăm lẻ sáu | 2006 |
| hai ngàn không trăm lẻ hai | 2002 |
| một ngàn chín trăm tám mươi ba | 1983 |
| một ngàn chín trăm bảy mươi mốt | 1971 |
| một ngàn chín trăm sáu mươi chín | 1969 |
| một ngàn tám trăm chín mươi tám | 1898 |
| năm trăm ngàn năm | 500.000 năm |
| ba trăm ngàn năm | 300.000 năm |
| ba chục ngàn năm | 30.000 năm |
| mười hai ngàn năm | 12.000 năm |
| bảy mươi ngàn héc-ta | 70.000 ha |
| hai trăm ngàn | 200.000 |
| hai mươi lăm ngàn | 25.000 |
| hai mươi ngàn | 20.000 |
| sáu trăm bảy mươi con | 670 con |
| một trăm ba mươi lăm người | 135 người |
| bảy trăm đến tám trăm cân | 700-800kg |
| ba trăm năm mươi cân | 350kg |
| bốn trăm cân | 400kg |
| hai trăm bảy mươi cân | 270kg |
| một trăm chín mươi cân | 190kg |
| một trăm năm mươi cân | 150kg |
| một trăm hai mươi cân | 120kg |
| tám mươi cân | 80kg |
| một trăm mười bốn đề-xi-ben | 114 dB |
| một trăm mười ngày | 110 ngày |
| mười bảy đến mười chín phần trăm | 17-19% |
| tám mươi lăm đến chín mươi phần trăm | 85-90% |
| tám mươi phần trăm | 80% |
| chín mươi phần trăm | 90% |
| tám mươi lăm phần trăm | 85% |
| ba mươi phần trăm | 30% |
| tám mươi cây số một giờ | 80 km/h |
| tám cây số | 8km |
| hai trăm héc | 200Hz |
| bốn mươi héc | 40Hz |
| bốn mươi độ | 40°C |
| ba mét rưỡi | 3,5m |
| hai mươi tiếng | 20 tiếng |
| mười tám tiếng | 18 tiếng |
| mười lăm tháng | 15 tháng |
| mười ba tuổi | 13 tuổi |
| mười một tuổi | 11 tuổi |
| ba chục xăng-ti-mét | 30cm |
| tám xăng-ti-mét | 8cm |
| bảy xăng-ti-mét | 7cm |
| bốn xăng-ti-mét | 4cm |
| bảy mươi năm | 70 năm |
| chín tháng | 9 tháng |
| tám tuần | 8 tuần |
| sáu tuần | 6 tuần |
| sáu anh em | 6 anh em |
| bốn con | 4 con |
| sáu năm | 6 năm |
| ba năm | 3 năm |
| hai năm | 2 năm |
| một năm | 1 năm |
| Một năm | 1 năm |
| tháng bảy năm | tháng 7 năm |
| tháng ba năm | tháng 3 năm |
| hai đánh năm | 2 đánh 5 |
| năm hai tuổi | năm 2 tuổi |
| năm chín tuổi | năm 9 tuổi |
| hàng trăm ngàn năm | hàng trăm ngàn năm |
| trăm ngàn năm | trăm ngàn năm |
| triệu năm | triệu năm |
| trăm năm | trăm năm |
| trăm triệu | trăm triệu |
| không một | không một |
| ba tháng rưỡi | 3,5 tháng |
| ba mươi lăm | 35 |
| hai trăm | 200 |
| một trăm | 100 |
| tám mươi | 80 |
| sáu mươi | 60 |
| năm mươi | 50 |
| bốn mươi | 40 |
| ba mươi | 30 |
| hai mươi | 20 |
| mười tám | 18 |
| mười lăm | 15 |
| mười hai | 12 |
| mười một | 11 |
| mười | 10 |

## 4. Phân cảnh video dài — từng beat

Cột *Lời thoại lúc hình hiện* lấy từ `audio/long_words_fixed.json` (đúng những chữ giọng đọc nói khi hình trên màn hình). Sticker: `giá trị · nhãn · bên/y · target[x,y]` (tỉ lệ 0..1 trên ảnh gốc, là điểm mũi tên chỉ vào).

### scene01 · SÁU ANH EM ĐỔI LUẬT CHƠI SABI SAND · 268.7s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:08.9 (8.9s) | L01 | Khi mặt trời đỏ ối vừa chạm đường chân trời của khu bảo tồn Sabi Sand ở Nam Phi vào một buổi chiều năm 2006, cả vùng đồng cỏ bỗng im bặt một cách lạ thường. | **NĂM 2006** · Sabi Sand Nam Phi · L/360 · [0.5, 0.48] | nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari xuất hiện ngược sáng trên đỉnh gò đất cao của thảo nguyên Sabi Sand dưới ánh hoàng hôn rực lửa, bóng đổ dài xuống đồng cỏ vàng. |
| b02 | 00:08.9–00:17.2 (8.3s) | L02 | Những bầy linh dương ngừng gặm cỏ, đàn khỉ đầu chó leo vội lên ngọn cây keo cao nhất, còn các kiểm lâm viên lâu năm phải nín thở qua ống nhòm vì cảnh tượng chưa từng thấy trong đời. |  | nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari giơ ống nhòm đồng nhìn từ xa với vẻ kinh ngạc, phía xa là đàn linh dương và khỉ đầu chó vội vã tránh đường giữa bụi cỏ. |
| b03 | 00:17.2–00:24.9 (7.7s) | L03 | Từ trong màn bụi vàng bước ra không phải một hay hai chú Sư Tử Châu Phi đực đơn độc, mà là 6 anh em vạm vỡ đi thành một hàng ngang lầm lũi đầy uy lực. | **6 ANH EM** · liên minh cực hiếm · R/380 · [0.5, 0.46] | nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari sải bước đồng loạt qua màn bụi thảo nguyên màu vàng đồng, ánh mắt sắc lạnh đầy khí chất thống trị. |
| b04 | 00:24.9–00:33.0 (8.2s) | L04 | Trong tự nhiên hoang dã, sư tử đực thường chỉ liên kết theo cặp đôi hoặc bộ ba để cùng nhau tranh giành lãnh thổ, bởi chia sẻ quyền lực và bạn tình chưa bao giờ là chuyện dễ dàng. |  | Sơ đồ so sánh kích cỡ liên minh sư tử đực ngoài tự nhiên: cặp hai con phổ biến bên trái và đội hình sáu con khổng lồ hiếm gặp bên phải; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b05 | 00:33.0–00:41.1 (8.1s) | L05 | Thế nhưng 6 anh em này cùng lớn lên trong một gia tộc khét tiếng mang tên bầy Sparta, cùng chảy chung dòng máu chiến binh và cùng bị đẩy vào thế giới khắc nghiệt từ thuở thiếu niên. |  | chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari sáu chú sư tử con lốm đốm tinh nghịch chơi đùa cùng nhau quanh bãi đá kopje dưới sự che chở của nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari. |
| b06 | 00:41.1–00:49.6 (8.5s) | L06 | Đứng đầu nhóm không phải gã to xác nhất mà là Makulu, người anh cả có chiếc bờm sẫm dày, già hơn các em mình gần 2 năm và sở hữu sự điềm tĩnh của một vị tướng lão luyện. |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Makulu bờm đen dày đứng hiên ngang với phong thái điềm tĩnh như vị chỉ huy, đường nét mực nâu cổ điển tinh xảo. |
| b07 | 00:49.6–00:58.6 (9.1s) | L07 | Đi sát bên Makulu là năm người em khác mẹ gồm Pretty Boy, Kinky Tail, Rasta, Dreadlocks và kẻ nổi tiếng đáng sợ nhất trong lịch sử thảo nguyên hiện đại mang cái tên Mr T. |  | Bảng chân dung hồ sơ thực địa vẽ sáu khuôn mặt anh em Mapogo với đặc điểm bờm và vết sẹo riêng biệt theo kiểu sổ tay khám phá; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b08 | 00:58.6–01:08.1 (9.4s) | L08 | Mr T vốn sở hữu chiếc bờm mang phong cách cực kỳ bụi bặm và một tính khí nóng nảy tới mức ngay cả những con sư tử trưởng thành dày dạn kinh nghiệm cũng phải dè chừng mỗi khi chạm mặt. |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Mr T với bờm bờm xù xì ngang tàng và vết sẹo dài trên mũi, ánh mắt rực lửa đầy táo bạo. |
| b09 | 01:08.1–01:17.3 (9.2s) | L09 | Khi bước vào Sabi Sand, 6 anh em nhà Sparta không đi xin xỏ một góc lãnh thổ nhỏ bé nào cả mà lập tức phát động chiến dịch thâu tóm toàn bộ miền đất trù phú nhất Nam Phi. |  | Bản đồ vùng Sabi Sand vẽ tay kiểu sổ tay thực địa với sáu mũi tên đỏ lan rộng đánh dấu vùng lãnh thổ đang bị thâu tóm; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b10 | 01:17.3–01:26.0 (8.6s) | L10 | Chỉ trong vòng hơn 1 năm đầu tiên, liên minh Mapogo đã lần lượt đánh bại hàng loạt chủ nhân cũ và quét sạch hơn 40 đối thủ cạnh tranh để vẽ lại hoàn toàn bản đồ quyền lực. | **>40 ĐỊCH** · bị đánh bại mở cõi · L/400 · [0.5, 0.48] | nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari dàn đội hình vây quanh một vùng lãnh thổ rộng lớn trên bản đồ thảo nguyên, những đường ranh giới cũ bị gạch xóa và vẽ lại. |
| b11 | 01:26.0–01:34.2 (8.2s) | L11 | Diện tích vương quốc mà 6 anh em kiểm soát vào thời kỳ đỉnh cao lên tới 70.000 ha, rộng gấp nhiều lần lãnh thổ trung bình của một liên minh sư tử thông thường trên lục địa đen. |  | Biểu đồ so sánh diện tích lãnh thổ: ô nhỏ của liên minh thông thường cạnh mảng bản đồ khổng lồ màu vàng cam của đế chế Mapogo; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b12 | 01:34.2–01:42.8 (8.6s) | L12 | Tám bầy sư tử cái hùng mạnh với hàng chục thợ săn thiện nghệ lần lượt quy phục dưới quyền bảo hộ của 6 anh em, biến Mapogo thành một đế chế thực sự không có đối thủ xứng tầm. |  | nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari nhiều nàng sư tử cái dẫn đầu các bầy đàn quy tụ quanh ngọn đồi đá nơi nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari đứng gác đầy uy nghi. |
| b13 | 01:42.8–01:52.9 (10.1s) | L13 | Nếu ví thảo nguyên Sabi Sand lúc bấy giờ như một khu phố cổ yên bình thì sự xuất hiện của liên minh Mapogo giống hệt việc sáu võ sĩ hạng nặng cùng thuê chung một con hẻm rồi đổi luôn luật giao thông. |  | Tranh biếm họa nhẹ nhàng kiểu sổ tay: nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari đứng khoanh tay nghiêm nghị bên tấm biển gỗ thảo nguyên vẽ hình dấu chân sư tử, còn vài chú linh cẩu len lén đi vòng xa. |
| b14 | 01:52.9–02:02.3 (9.4s) | L14 | Mỗi đêm buông xuống, thay vì chỉ một giọng trầm đơn lẻ, cả 6 anh em cùng cất tiếng gầm đồng thanh tạo nên một bức tường âm thanh rung chuyển mặt đất khiến mọi kẻ xâm nhập phải quay đầu ngay lập tức. |  | nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari ngửa cổ gầm vang dưới bầu trời đầy sao, các vòng sóng âm lớn màu vàng đồng lan tỏa khắp đồng cỏ Sabi Sand. |
| b15 | 02:02.3–02:11.2 (8.9s) | L15 | Ta đã theo dõi thảo nguyên này suốt bốn chục mùa khô rồi, chưa từng thấy một nhóm anh em nào lại biết cách bọc hậu và phối hợp ăn ý như một đội quân thực thụ đến thế đâu! |  | nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari già dặn ngồi cạnh bếp lửa trại, tay cầm cuốn sổ da cũ kể lại truyền thuyết Mapogo với ánh mắt đầy hồi tưởng. |
| b16 | 02:11.2–02:20.6 (9.3s) | L16 | Thế nhưng lịch sử của mọi đế chế vĩ đại, từ loài người cho tới loài Sư Tử Châu Phi, đều ẩn chứa một quy luật tàn nhẫn rằng kẻ thù nguy hiểm nhất đôi khi lại sinh ra từ chính bên trong nội bộ. |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đứng một mình trên tảng đá chia đôi ánh sáng và bóng tối, báo hiệu rạn nứt sắp xảy ra trong vương quốc. |
| b17 | 02:20.6–02:28.9 (8.3s) | L17 | Suốt 6 năm liền từ 2006 đến 2012, vùng đất rộng 70.000 ha kia dần trở nên quá rộng lớn để cả 6 anh em có thể đi tuần cùng nhau. | **2006-2012** · 6 năm đế chế Mapogo · R/360 · [0.5, 0.48] | Đồng hồ cát và bản đồ Sabi Sand tách làm hai nửa Tây và Đông với dấu chấm vị trí các anh em ngày càng xa nhau; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b18 | 02:28.9–02:38.5 (9.6s) | L18 | Mr T và người em thân thiết Kinky Tail quyết định tách sang cai quản phần phía Đông rộng lớn, trong khi Makulu cùng ba anh em còn lại giữ chặt địa bàn cốt lõi ở phía Tây giàu con mồi. |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Mr T và Kinky Tail quay lưng bước về phía mặt trời mọc bên phải, tách khỏi nhóm bốn anh em đứng phía bên trái. |
| b19 | 02:38.5–02:46.6 (8.1s) | L19 | Sự chia tách tưởng chừng hợp lý về mặt quản lý lãnh thổ ấy lại vô tình mở ra một kẽ hở chết người mà những thế lực trẻ tuổi ở phương Nam đã âm thầm chờ đợi suốt nhiều năm trời. |  | Sơ đồ chiến thuật vẽ hai nhóm Mapogo bị kéo giãn hai đầu, trong khi năm mũi tên xanh sẫm của liên minh mới áp sát từ phía Nam; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b20 | 02:46.6–02:55.5 (8.9s) | L20 | Tháng 6 năm 2010, một liên minh mới gồm năm sư tử đực sung sức mang tên Majingilane đã vượt biên giới tiến thẳng vào lãnh thổ phía Đông chỉ có hai anh em trấn giữ. |  | Năm bóng sư tử đực trẻ khỏe Majingilane lặng lẽ băng qua dòng suối cạn trong ánh trăng mờ để áp sát bờ Đông Sabi Sand; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b21 | 02:55.5–03:04.8 (9.3s) | L21 | Trong trận huyết chiến kinh hoàng đêm hôm đó, Kinky Tail rơi vào thế 2 đánh 5 không cân sức, nhưng vẫn chiến đấu ngoan cường đến hơi thở cuối cùng để bảo vệ vương quốc mình dày công dựng nên. |  | Cảnh minh họa kịch tính mang màu nước đỏ cam hoàng hôn: hai bóng sư tử đứng tựa lưng nhau đối mặt vòng vây năm đối thủ giữa bụi đất mịt mù; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b22 | 03:04.8–03:13.4 (8.6s) | L22 | Mr T may mắn thoát khỏi vòng vây với chi chít vết thương và chạy xuyên màn đêm về phía Tây tìm lại các anh em cũ, nhưng trớ trêu thay những năm tháng xa cách đã làm rạn nứt niềm tin thuở nào. |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Mr T khập khiễng băng qua đồng cỏ đêm với bộ bờm xơ xác, hướng về ngọn đồi đá nơi bốn anh em cũ đang đứng nhìn từ xa. |
| b23 | 03:13.4–03:22.5 (9.1s) | L23 | Không lâu sau, khi liên minh đối thủ tiến sâu vào vùng lõi, Makulu cùng Pretty Boy dù tuổi đã cao vẫn đứng lên bảo vệ phần đất cuối cùng trong khi đế chế lừng lẫy năm xưa dần đi tới hồi kết. |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Makulu già dặn với những vết sẹo thời gian đứng hiên ngang trên mỏm đá trước cơn bão cát thảo nguyên sắp ập đến. |
| b24 | 03:22.5–03:33.5 (11.0s) | L24 | Vào năm 2012, khi người anh cả Makulu biến mất lặng lẽ vào sâu trong thảo nguyên ở độ tuổi gần 15 năm — một kỷ lục cực hiếm đối với sư tử đực hoang dã — huyền thoại Mapogo chính thức khép lại. | **~15 TUỔI** · kỷ lục tuổi thọ đực · L/420 · [0.5, 0.48] | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Makulu bước chậm rãi về phía đường chân trời vàng dịu trong ánh nắng cuối ngày, để lại dấu chân sâu trên nền đất đỏ. |
| b25 | 03:33.5–03:45.0 (11.5s) | L25 | Các nhà làm phim tài liệu và giới sinh học đã dành hàng chục năm nghiên cứu câu chuyện có thật này vì nó phơi bày trọn vẹn bản chất của loài Sư Tử Châu Phi: kiêu hãnh, trung thành, đầy tham vọng nhưng cũng cực kỳ mong manh trước thời gian. |  | nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari đóng nhẹ cuốn sổ ghi chép mang tên Mapogo, đặt cạnh chiếc máy quay phim tài liệu cổ điển giữa thảo nguyên. |
| b26 | 03:45.0–03:53.4 (8.4s) | L26 | Nhưng câu chuyện về 6 anh em Mapogo mới chỉ là một lát cắt nhỏ trong lịch sử hào hùng kéo dài hàng trăm ngàn năm của loài mèo vĩ đại nhất trên mặt đất này. |  | Dòng thời gian lịch sử cổ đại vẽ kiểu cuốn sách mở ra từ thời băng hà đến thảo nguyên châu Phi hiện đại; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b27 | 03:53.4–04:03.1 (9.6s) | L27 | Để hiểu trọn vẹn vì sao một loài mèo lại bỏ lối sống đơn độc của cả họ nhà mèo để dựng nên những đế chế liên minh như Mapogo, chúng ta cần quay ngược đồng hồ về nửa triệu năm trước. |  | Đồng hồ quả lắc cổ điển quay ngược kim giữa hai bức tranh: bên phải là chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng hiện đại, bên trái là bóng dáng sư tử hang khổng lồ thời tiền sử. |
| b28 | 04:03.1–04:13.3 (10.3s) | L28 | Chào mừng bạn đến với tập phim tài liệu toàn tập đầu tiên của kênh: hành trình đi trọn cuộc đời, khoa học giải phẫu và những huyền thoại có thật nhất về Vua Thảo Nguyên — Sư Tử Châu Phi! |  | Bức tranh toàn cảnh sổ tay thực địa hoành tráng: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng, nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari và chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ |
| b29 | 04:13.3–04:22.5 (9.2s) | L29 | Và bí mật đầu tiên sắp mở ra ngay lát nữa đây sẽ khiến bạn phải bất ngờ: tổ tiên của Sư Tử Châu Phi từng không hề sống riêng ở châu Phi nóng bỏng, mà từng bước đi giữa tuyết trắng của kỷ băng hà! |  | Bóng hình sư tử cổ đại khổng lồ bước qua cánh đồng tuyết trắng dưới ánh cực quang xanh lam mờ ảo; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b30 | 04:22.5–04:28.7 (6.2s) | L30 | Hãy mở trang hồ sơ cổ sinh học để khám phá thời kỳ hoàng kim khi họ hàng nhà sư tử từng làm bá chủ gần như toàn bộ địa cầu. |  | nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari giở sang trang tiếp theo của cuốn sổ tay thực địa có hình bản đồ cổ đại và hóa thạch hộp sọ sư tử. |

### scene02 · TỪ SƯ TỬ HANG KỶ BĂNG HÀ ĐẾN HAI PHÂN LOÀI NGÀY NAY · 273.6s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:08.3 (8.3s) | L31 | Nếu bạn nghĩ Sư Tử Châu Phi chỉ gắn liền với những trảng cỏ cháy nắng và cây keo tán rộng ở châu Phi, thì hồ sơ di truyền hiện đại sẽ làm đảo lộn hoàn toàn hình dung đó. |  | Bản đồ thế giới cổ đại vẽ màu nước nâu vàng cho thấy vùng phân bố khổng lồ của họ sư tử trải từ châu Phi, châu Âu, châu Á đến tận Bắc Mỹ; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b02 | 00:08.3–00:16.0 (7.6s) | L32 | Trong suốt kỷ nguyên Pleistocene hàng trăm ngàn năm trước, sư tử từng là loài động vật có vú ăn thịt phân bố rộng nhất trên hành tinh, chỉ đứng sau duy nhất loài người chúng ta. |  | Hình minh họa so sánh dấu chân sư tử và dấu chân người cổ đại in song song trên khắp bốn lục địa; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b03 | 00:16.0–00:25.3 (9.3s) | L33 | Công trình giải mã bộ gen toàn diện đăng trên tạp chí khoa học Viện Hàn lâm Hoa Kỳ năm 2020 do nhóm của Marc de Manuel thực hiện đã vẽ lại chính xác cây phả hệ thất lạc này. | **PNAS 2020** · giải mã ADN cổ đại · L/360 · [0.5, 0.48] | Cuốn sổ khoa học PNAS mở trang cây tiến hóa phát sinh loài vẽ bằng mực nâu sẫm có đánh dấu mốc thời gian; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b04 | 00:25.3–00:33.0 (7.7s) | L34 | Theo dữ liệu ADN cổ đại trích xuất từ các mẫu xương hóa thạch, tổ tiên chung của sư tử hiện đại và loài Sư Tử Hang Á-Âu đã tách nhánh vào khoảng 500.000 năm trước. | **500K NĂM** · tách nhánh tiến hóa · R/380 · [0.5, 0.48] | Sơ đồ nhánh tiến hóa tách đôi rõ nét: một nhánh hướng sang chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng hiện đại, nhánh kia hướng sang chú Sư Tử Hang Á-Âu to lớn không bờm. |
| b05 | 00:33.0–00:42.9 (9.9s) | L35 | Sư Tử Hang Á-Âu, mang tên khoa học Panthera spelaea, không hề có chiếc bờm rậm như người anh em châu Phi mà sở hữu bộ lông dày màu xám vàng để chống chọi cái lạnh cắt da của kỷ băng hà. |  | Minh họa Sư Tử Hang Á-Âu Panthera spelaea cơ bắp vạm vỡ đi trên đồng rêu tuyết lạnh giá, phía sau là vách hang đá có tranh vẽ cổ; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b06 | 00:42.9–00:51.2 (8.3s) | L36 | Chúng to lớn hơn sư tử hiện đại khoảng 10 đến 15 phần trăm và thường xuyên đụng độ trực tiếp với gấu hang khổng lồ, voi ma mút non cùng những bộ lạc thợ săn người cổ đại. |  | Cảnh so sánh kích thước: Sư Tử Hang Á-Âu đứng oai vệ cạnh người anh em hiện đại, phía xa mờ ảo bóng voi ma mút giữa màn tuyết; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b07 | 00:51.2–01:00.2 (9.0s) | L37 | Trên vách hang đá Chauvet tại nước Pháp hơn 30.000 năm tuổi, tổ tiên loài người từng vẽ lại hàng chục chú sư tử hang đang dàn đội hình đi săn sát cạnh nhau cực kỳ sống |  | Tranh vẽ vách hang đá màu đất son đỏ và than đen mô tả đàn sư tử hang đang cúi thấp người lao về phía trước, tay nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari cầm đèn soi chiêm ngưỡng. |
| b08 | 01:00.2–01:09.2 (9.0s) | L38 | động. Những bức họa cổ đó chứng minh một chi tiết đáng kinh ngạc: dường như tập tính săn mồi theo nhóm của dòng họ sư tử đã bắt đầu hình thành từ rất sớm giữa miền giá lạnh châu Âu. |  | Đàn sư tử hang năm con phối hợp vây bắt đàn bò rừng cổ đại giữa thung lũng tuyết trắng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b09 | 01:09.2–01:17.8 (8.7s) | L39 | Nhưng nhánh sư tử cổ đại kỳ vĩ nhất lại băng qua cầu đất liền Bering nối liền nước Nga và Alaska để đặt chân lên châu Mỹ vào khoảng hơn 300.000 năm trước. |  | Bản đồ cầu đất liền Bering màu xanh băng tuyết với đường mũi tên đỏ dẫn đàn sư tử cổ vượt từ Siberia sang lục địa Bắc Mỹ; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b10 | 01:17.8–01:25.6 (7.7s) | L40 | Tại vùng đất mới giàu con mồi ấy, chúng tiến hóa thành loài Sư Tử Mỹ Panthera atrox — một trong những cỗ máy đi săn họ mèo lớn nhất từng tồn tại trong lịch sử Trái Đất. |  | Minh họa Sư Tử Mỹ Panthera atrox khổng lồ với đôi chân dài rắn chắc và hộp sọ đồ sộ hơn hẳn sư tử hiện đại; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b11 | 01:25.6–01:33.9 (8.3s) | L41 | Một con Sư Tử Mỹ đực trưởng thành có thể dài hơn 3,5m tính cả đuôi và nặng vượt mốc 350kg, thậm chí những cá thể ngoại cỡ ước tính chạm ngưỡng hơn 400kg. |  | Biểu đồ so sánh cân nặng trực quan giữa chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng châu Phi 190kg và người anh em khổng lồ Panthera atrox 350kg trở lên; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b12 | 01:33.9–01:43.1 (9.2s) | L42 | Tại hố nhựa đường La Brea ở Los Angeles ngày nay, các nhà cổ sinh vật học đã khai quật được hài cốt của gần 100 cá thể Sư Tử Mỹ từng mắc bẫy khi lao xuống tranh xác voi ma mút. |  | Mặt cắt địa tầng hố nhựa đường La Brea vẽ kiểu sổ tay bảo tàng với hộp sọ Sư Tử Mỹ và đội khảo cổ đang cẩn thận quét bụi; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b13 | 01:43.1–01:51.6 (8.5s) | L43 | Nếu Sư Tử Hang và Sư Tử Mỹ còn sống đến ngày nay thì câu hỏi muôn thuở trên mạng xã hội rằng hổ hay sư tử mạnh hơn chắc chắn đã có kết quả trong vòng ba giây mà chẳng cần tranh cãi nữa! |  | Tranh vui kiểu sổ tay: chú hổ nhỏ hơn ngước nhìn kinh ngạc lên bóng dáng khổng lồ của Sư Tử Mỹ thời tiền sử đang ngồi ngáp dài; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b14 | 01:51.6–02:01.4 (9.8s) | L44 | Đáng tiếc là vào cuối kỷ băng hà khoảng 12.000 năm trước, khi khí hậu ấm lên đột ngột và các loài thú ăn cỏ khổng lồ biến mất hàng loạt, cả Sư Tử Hang lẫn Sư Tử Mỹ đều tuyệt chủng hoàn toàn. | **12.000 NĂM** · tuyệt chủng kỷ băng hà · L/400 · [0.5, 0.48] | Cảnh đồng cỏ băng hà tan chảy dần thành rừng rậm, bóng dáng hai loài sư tử cổ mờ dần như nét phấn trên trang giấy cũ; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b15 | 02:01.4–02:09.9 (8.5s) | L45 | Toàn bộ di sản của đế chế họ sư tử từ đó thu gọn lại trong một loài duy nhất còn sống sót cho tới ngày nay: Panthera leo, tổ tiên trực tiếp của những chú Sư Tử Châu Phi mà chúng ta quen thuộc. |  | Hình ảnh chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đứng sáng rực giữa trang sổ tay, xung quanh là vòng tròn mờ các họ hàng cổ đại đã đi vào dĩ vãng. |
| b16 | 02:09.9–02:18.8 (8.9s) | L46 | Nhưng suốt hàng thập kỷ, sách giáo khoa cũ từng chia sư tử thành tới tám hay 12 phân loài khác nhau theo từng quốc gia như sư tử Transvaal, sư tử Katanga hay sư tử Đông Phi. |  | Chồng thẻ phân loại cũ rích mang nhiều nhãn tên khác nhau nằm rải rác trên bàn làm việc của nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari, bị gạch chéo nhẹ để cập nhật mới. |
| b17 | 02:18.8–02:27.8 (9.0s) | L47 | Mãi đến năm 2017, sau khi phân tích kỹ lưỡng di truyền học, Tổ chức Bảo tồn Thiên nhiên Quốc tế IUCN đã chính thức gộp toàn bộ sư tử hiện đại thành đúng hai phân loài chuẩn. |  | Sơ đồ phân loại chuẩn của IUCN chia sạch sẽ thành đúng hai nhánh lớn đặt cạnh bản đồ châu Phi và Ấn Độ; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b18 | 02:27.8–02:37.4 (9.6s) | L48 | Nhánh thứ nhất mang tên Panthera leo melanochaita, cư trú chủ yếu ở vùng Đông Phi và Nam Phi — nơi sinh sống của những bầy sư tử thảo nguyên Serengeti, Kruger và liên minh Mapogo nổi tiếng. |  | Bản đồ nửa Đông và Nam châu Phi tô màu vàng cam rực rỡ với hình minh họa chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng bờm dày oai vệ đứng giữa thảo nguyên Serengeti. |
| b19 | 02:37.4–02:45.4 (8.0s) | L49 | Nhánh thứ hai mang tên Panthera leo leo, phân bố ở vùng Tây Phi, Trung Phi, Bắc Phi trước đây và cả quần thể sư tử châu Á cuối cùng đang ẩn náu trong khu rừng Gir ở Ấn Độ. |  | Bản đồ vùng Tây Phi nối dài sang Ấn Độ tô màu đất nung với hình minh họa chú sư tử Ấn Độ bờm thưa hơn và có nếp da đặc trưng dọc bụng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b20 | 02:45.4–02:53.0 (7.6s) | L50 | Điều gây bất ngờ cực lớn cho giới khoa học là sư tử Tây Phi về mặt di truyền lại gần gũi với sư tử Ấn Độ hơn là với chính đồng loại sống ở Đông Phi hay Nam Phi! |  | Biểu đồ sợi ADN nối chặt sư tử Tây Phi và sư tử Ấn Độ thành một cặp gần gũi, tách biệt rõ ràng với cụm Đông và Nam Phi; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b21 | 02:53.0–03:02.8 (9.8s) | L51 | Cũng thuộc nhánh phía Bắc này từng có một huyền thoại tuyệt đẹp mang tên Sư Tử Barbary vùng dãy núi Atlas Bắc Phi, nổi danh khắp lịch sử La Mã cổ đại nhờ chiếc bờm đen rậm phủ kín tận phần bụng. |  | Bức họa cổ điển vẽ chú Sư Tử Barbary hùng vĩ đứng trên triền đá núi tuyết Atlas với bộ bờm đen đồ sộ kéo dài qua ngực xuống bụng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b22 | 03:02.8–03:13.7 (10.9s) | L52 | Đáng buồn là do nạn săn bắn quá mức và mất môi trường sống, cá thể Sư Tử Barbary hoang dã cuối cùng được ghi nhận đã bị bắn hạ tại Maroc vào những năm đầu thế kỷ 20, chỉ còn sót lại vài dòng hậu duệ lai trong các vườn thú. |  | Hình ảnh chú Sư Tử Barbary đứng dưới ánh chiều tà trên đỉnh núi Atlas, khung cảnh nhuốm sắc nâu trầm đầy tiếc nuối; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b23 | 03:13.7–03:23.4 (9.7s) | L53 | Cập nhật bản tin cổ sinh học: hiện tại trong rừng Gir bang Gujarat Ấn Độ, quần thể sư tử châu Á nhờ nỗ lực bảo vệ kiên trì suốt hơn một thế kỷ đã phục hồi từ vài chục cá thể lên hơn 670 con! |  | nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari cầm micro cổ điển đứng cạnh bảng thống kê đường cong màu xanh lá đi lên mạnh mẽ tại khu rừng khô Gir Ấn Độ. |
| b24 | 03:23.4–03:33.4 (9.9s) | L54 | Dù thuộc nhánh nào, Sư Tử Châu Phi vẫn là đỉnh cao của hàng triệu năm tiến hóa họ mèo: kích thước đồ sộ, cơ bắp nén chặt như lò xo thép và một bộ não xã hội phức tạp hiếm có. |  | Tranh giải phẫu nghệ thuật phác họa khung cơ bắp rắn chắc và ánh mắt thông minh của chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng giữa trang sổ tay thực địa. |
| b25 | 03:33.4–03:41.8 (8.4s) | L55 | Một chú Sư Tử Châu Phi đực trưởng thành trung bình nặng khoảng 190kg, còn những cá thể khổng lồ ở miền Nam châu Phi có thể chạm ngưỡng hơn 270kg. | **190 KG** · trọng lượng đực lớn · L/380 · [0.5, 0.48] | Thước đo khối lượng minh họa chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng nặng trung bình 190kg và cá thể ngoại cỡ chạm mốc 270kg; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b26 | 03:41.8–03:51.1 (9.3s) | L56 | Trong khi đó, sư tử cái nhẹ hơn đáng kể, nặng trung bình khoảng 100 20 đến 150kg, đổi lại chúng sở hữu thân hình dẻo dai và tốc độ xoay trở tuyệt hảo. | **120-150 KG** · thân hình thon gọn cái · R/400 · [0.5, 0.48] | nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari trong tư thế phóng vút qua bụi cỏ vàng, nét vẽ cơ bắp thanh thoát mềm mại cùng chỉ số cân nặng 120 đến 150kg. |
| b27 | 03:51.1–03:59.9 (8.8s) | L57 | Sư tử cũng là loài mèo duy nhất trên Trái Đất có sự khác biệt ngoại hình rõ rệt giữa con đực và con cái — giới sinh học gọi đó là hiện tượng dị hình giới tính nổi bật nhất họ Mèo. |  | Bức vẽ đặt cạnh nhau chân dung chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng với bộ bờm đồ sộ và nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari không bờm sắc sảo để làm nổi bật sự đối lập tự nhiên. |
| b28 | 03:59.9–04:08.6 (8.7s) | L58 | Nhờ vậy mà ngay từ khoảng cách hàng trăm mét giữa đồng cỏ mênh mông, bất kỳ sinh vật nào cũng nhận ra ngay đâu là chiến binh canh giữ biên giới và đâu là sát thủ săn mồi chính của cả bầy. |  | Toàn cảnh thảo nguyên rộng lớn: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng nằm gác trên gò đất cao còn nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari âm thầm tiến sát bụi cỏ phía xa. |
| b29 | 04:08.6–04:16.9 (8.3s) | L59 | Thế nhưng trước khi trở thành những vị vua bất khả xâm phạm nặng hai tạ ấy, mọi chú Sư Tử Châu Phi đều phải bắt đầu từ một sinh linh bé xíu mù lòa nặng chưa đầy hai cân. |  | Hình ảnh chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari bé bỏng nhắm tịt mắt nằm cuộn tròn gọn lỏn trong lòng bàn tay phác họa kích thước trên trang sổ tay. |
| b30 | 04:16.9–04:26.1 (9.2s) | L60 | Và con đường từ hang đá sơ sinh đến ngày khoác lên mình chiếc bờm trưởng thành lại là hành trình khốc liệt bậc nhất tự nhiên — nơi 80% sư tử con sẽ không bao giờ kịp lớn! | **80% RỦI RO** · không kịp trưởng thành · L/420 · [0.5, 0.48] | chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari nhỏ bé đứng trước con đường thảo nguyên dài hun hút với những bóng mây trầm mặc phía chân trời. |
| b31 | 04:26.1–04:33.6 (7.5s) | L61 | Hãy cùng bước vào Chương Ba để chứng kiến tận mắt vòng đời sinh tử của một chú Sư Tử Châu Phi từ ngày đầu mở mắt cho đến những năm tháng lưu vong khắc nghiệt. |  | nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari mở sang chương mới của cuốn sổ tay có bản vẽ vòng tròn cuộc đời sư tử từ lúc sơ sinh đến lúc trưởng thành. |

### scene03 · TỪ HANG ĐÁ SƠ SINH ĐẾN KIẾP DU MỤC NOMAD · 288.0s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:09.1 (9.1s) | L62 | Sau 110 ngày mang thai, khi cảm nhận cơn chuyển dạ sắp tới, nàng Sư Tử Cái Châu Phi sẽ lặng lẽ tách khỏi đại gia đình để tìm một nơi ẩn náu bí mật nhất trên thảo nguyên. | **110 NGÀY** · thời gian mang thai · L/360 · [0.5, 0.48] | nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari mang bầu lặng lẽ bước vào một khe hang đá kopje khuất sau rặng cây bụi rậm rạp dưới ánh sáng bình minh dịu nhẹ. |
| b02 | 00:09.1–00:17.1 (8.0s) | L63 | Đó thường là những khe đá chồng lên nhau gọi là kopje hoặc một bụi lau sậy rậm kín gió, nơi linh cẩu và kền kền khó lòng đánh hơi thấy những sinh linh non nớt sắp chào đời. |  | Cảnh hang đá kopje ấm cúng phủ bóng cây keo, bên trong có vài bóng chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari bé xíu nằm nép sát vào thân mẹ. |
| b03 | 00:17.1–00:26.6 (9.4s) | L64 | Mỗi lứa sinh thường có từ một đến bốn chú sư tử con, mỗi bé chỉ nặng chừng một cân rưỡi, mắt nhắm nghiền hoàn toàn và khoác bộ lông lốm đốm những chấm tròn màu nâu như ngụy trang trong bóng râm. | **1 - 4 CON** · mỗi lứa sinh tự nhiên · R/380 · [0.5, 0.48] | Cận cảnh chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari sơ sinh lông vàng chấm tròn nâu đáng yêu nằm ngủ say sưa, đôi tai cụp nhỏ xíu vẽ tỉ mỉ theo nét mực nâu ấm. |
| b04 | 00:26.6–00:35.1 (8.5s) | L65 | Trong suốt 10 ngày đầu tiên, các bé hoàn toàn bất lực và sống dựa hoàn toàn vào sữa mẹ, cho đến khi đôi mắt xanh xám dần mở ra và đôi chân nhỏ bắt đầu chập chững bước những bước đầu |  | chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari mở to đôi mắt tròn xoe ngơ ngác tập đi từng bước run rẩy trên phiến đá phẳng dưới ánh nhìn dịu dàng của nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari. |
| b05 | 00:35.1–00:44.1 (9.0s) | L66 | tiên. Đáng kinh ngạc ở chỗ người mẹ không hề ở cố định một chỗ: cứ vài ngày một lần, nàng lại cẩn thận ngậm từng đứa con vào gáy để chuyển sang hang mới nhằm xóa sạch dấu vết mùi hương khỏi kẻ săn mồi. |  | nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari nhẹ nhàng ngậm gáy chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari nhỏ bé đang ngoan ngoãn co bốn chân, băng qua bãi cỏ cao dưới ánh nắng sớm. |
| b06 | 00:44.1–00:50.7 (6.6s) | L67 | Phải đợi đến khi đàn con cứng cáp ở tuần thứ sáu đến tuần thứ tám, sư tử mẹ mới chính thức đưa các con quay trở lại ra mắt toàn bộ bầy đàn. | **6 - 8 TUẦN** · ra mắt toàn bầy đàn · L/400 · [0.5, 0.48] | nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari dẫn đàn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari nhỏ từ khe đá bước ra đồng cỏ rộng, nơi các cô dì sư tử cái khác đang tiến lại đón chào. |
| b07 | 00:50.7–01:00.5 (9.8s) | L68 | Khoảnh khắc ấy mở ra một trong những cảnh tượng ấm áp nhất của thế giới hoang dã: bởi sư tử cái trong cùng một bầy thường sinh con gần như cùng một thời điểm, chúng lập nên một nhà trẻ khổng lồ ngoài trời. |  | Nhóm ba nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari nằm quây thành vòng tròn giữa trảng cỏ, bao bọc bảy tám chú chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari đang nô đùa và bú sữa chung vô cùng đầm ấm. |
| b08 | 01:00.5–01:09.7 (9.2s) | L69 | Mọi bà mẹ đều sẵn sàng cho con của chị em mình bú sữa chung, trông chừng lũ nhỏ khi các thành viên khác đi săn, tạo nên hệ thống nuôi con tập thể bền chặt hiếm thấy trong giới thú ăn thịt. |  | chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari hai chú sư tử con nằm gối đầu lên chân nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari không phải mẹ ruột, xung quanh có các bạn nhỏ khác đang vờn đuôi nhau. |
| b09 | 01:09.7–01:19.9 (10.2s) | L70 | Và bạn biết món đồ chơi yêu thích nhất của những chú sư tử con 8 tuần tuổi là gì không? Chính là cái chùm lông ở đầu đuôi của mấy ông bố sư tử đực to xác đang cố gắng đánh một giấc trưa ngon lành! |  | chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari tinh nghịch chồm lên vồ lấy chùm đuôi của chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng, khiến ông bố to lớn giật mình mở một bên mắt với vẻ bất lực hài hước. |
| b10 | 01:19.9–01:29.3 (9.4s) | L71 | Mấy trò cắn tai, rình mò rồi nhảy bổ vào lưng nhau trông thì vô hại và đáng yêu hết sức, nhưng thực chất đó là những bài học đầu tiên về kỹ thuật giữ thăng bằng, bám cổ con mồi và phối hợp nhóm. |  | Hai chú chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari lăn tròn trên bãi cát vàng vờn bắt nhau đầy hào hứng, kèm mũi tên chú thích nhỏ chỉ động tác tập vồ của thợ săn tương lai. |
| b11 | 01:29.3–01:37.5 (8.2s) | L72 | Này đứng yên nào, tớ đang tập làm thợ săn số một của thảo nguyên đấy! Đợi vài mùa mưa nữa xem, chiếc đuôi của bố cũng không thoát nổi cú vồ thần sầu này đâu! |  | chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari giương cặp móng nhỏ xíu tự hào đứng trên hòn đá thấp, mắt sáng lấp lánh đầy mơ mộng ngây thơ. |
| b12 | 01:37.5–01:46.8 (9.3s) | L73 | Thế nhưng tuổi thơ thần tiên giữa nhà trẻ thảo nguyên ấy lại mong manh hơn bất cứ ai có thể tưởng tượng, bởi thống kê thực địa cho thấy gần 80% sư tử con sẽ không qua nổi tuổi 2 năm. |  | Biểu đồ mười hình bóng sư tử con trên trang sổ tay, trong đó tám hình mờ dần màu xám và chỉ còn hai hình rực rỡ màu vàng đồng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b13 | 01:46.8–01:56.6 (9.9s) | L74 | Kẻ thù đầu tiên là nạn đói mỗi mùa khô kéo dài, khi các đàn linh dương đầu bò di cư xa hàng trăm cây số và trên bàn tiệc bầy đàn, sư tử đực trưởng thành luôn ăn trước còn sư tử con thường chỉ được ăn phần cuối cùng. |  | Bữa ăn căng thẳng giữa mùa khô nứt nẻ: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng gầm nhẹ giữ phần thịt lớn, còn đàn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari nhỏ bé chỉ biết rụt rè đứng nhìn từ xa. |
| b14 | 01:56.6–02:05.3 (8.7s) | L75 | Ngoài ra, linh cẩu đốm, báo hoa mai, trăn đá và cả những đàn trâu rừng hung dữ luôn rình rập bất kỳ giây phút lơ là nào khi các bà mẹ buộc phải rời hang đi săn xa. |  | Hình minh họa góc tối đầy hiểm nguy: bóng linh cẩu đốm và trâu rừng lấp ló sau lùm cây rậm gần nơi đàn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari đang trú ẩn. |
| b15 | 02:05.3–02:14.0 (8.7s) | L76 | Nhưng thảm kịch tàn khốc nhất trong cuộc đời một chú Sư Tử Châu Phi non lại không đến từ linh cẩu hay cơn đói, mà đến từ chính đồng loại của chúng khi quyền lực bầy đàn đổi chủ. |  | Hai bóng sư tử đực ngoại lai khổng lồ tiến vào lãnh thổ trong ánh chiều đỏ rực, phía sau là bóng sư tử chủ bầy cũ đang tháo chạy; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b16 | 02:14.0–02:22.5 (8.5s) | L77 | Trong công trình kinh điển năm 1983, hai nhà sinh học Craig Packer và Anne Pusey đã giải mã hiện tượng gây chấn động mang tên giết con non khi lật đổ bầy đàn. | **NĂM 1983** · Packer & Pusey giải mã · R/360 · [0.5, 0.48] | Trang sách khoa học The American Naturalist năm 1983 mở ra với biểu đồ chu kỳ sinh sản của sư tử cái sau khi thay chủ bầy; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b17 | 02:22.5–02:30.9 (8.4s) | L78 | Bởi một liên minh sư tử đực mới chiếm được bầy trung bình chỉ giữ được ngai vàng khoảng hai đến 3 năm trước khi bị kẻ trẻ hơn đánh bại, nên mỗi tháng trôi qua với chúng đều là cuộc chạy đua với |  | Đồng hồ cát đo nhiệm kỳ hai đến ba năm ngắn ngủi của một vị vua sư tử đực đặt cạnh vương miện vẽ nét mực cổ điển; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b18 | 02:30.9–02:38.1 (7.2s) | L79 | thời gian. Nếu để sư tử cái tiếp tục nuôi đàn con nhỏ của vị vua cũ suốt gần 2 năm, những kẻ thắng trận sẽ mất sạch cơ hội truyền lại dòng gen của chính mình. |  | Sơ đồ thời gian sinh học: nuôi con cũ mất 18 đến 24 tháng đối lập với chu kỳ động dục lại chỉ sau vài tuần; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b19 | 02:38.1–02:46.4 (8.3s) | L80 | Do đó, những kẻ xâm nhập mới sẽ tìm cách loại bỏ toàn bộ đàn con dưới 9 tháng tuổi để kích thích các bà mẹ nhanh chóng bước vào chu kỳ sinh sản mới chỉ sau vài tuần lễ. | **<9 THÁNG** · nhóm non dễ bị hại · L/400 · [0.5, 0.48] | nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari giận dữ gầm gừ chắn ngang trước mặt đàn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari nhỏ bé để liều mình bảo vệ con khỏi bóng tối của kẻ ngoại lai đang tiến gần. |
| b20 | 02:46.4–02:57.0 (10.6s) | L81 | Nhưng các bà mẹ sư tử cái không hề cam chịu thụ động: chúng thường liên kết quyết liệt để bảo vệ con, thậm chí sẵn sàng dẫn đàn con lớn trốn biệt khỏi bầy hoặc dùng chiến thuật giao phối giả để đánh lừa kẻ chiếm đóng. |  | Ba nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari sát cánh tạo thành lá chắn thép bảo vệ đàn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari đang rút nhanh vào rặng cây rậm phía sau. |
| b21 | 02:57.0–03:04.0 (7.0s) | L82 | Những chú sư tử con nào may mắn sống sót qua tất cả cơn giông tố ấy đến năm 2 tuổi sẽ bước vào bước ngoặt chia ly đau lòng nhất của cuộc đời. |  | Hai chú sư tử choai hai tuổi đứng ở ngã ba đường thảo nguyên: con cái quay về phía gia đình, con đực nhìn ra chân trời xa xăm. |
| b22 | 03:04.0–03:12.2 (8.2s) | L83 | Các cô con gái hầu hết sẽ được giữ lại ở cùng mẹ, dì và chị em để kế thừa lãnh thổ suốt đời, trở thành trái tim vững chãi của bầy đàn qua nhiều thế hệ. |  | nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari trưởng thành âu yếm cọ đầu vào cô con gái trẻ tuổi bên cạnh đàn chị em đông đúc trên bãi cỏ vàng. |
| b23 | 03:12.2–03:19.7 (7.5s) | L84 | Ngược lại, những chàng trai trẻ mới lớn vừa nhú chút lông bờm quanh cổ sẽ bị chính cha chú trong bầy gầm gừ xua đuổi không thương tiếc khỏi quê hương! |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng oai nghiêm gầm đuổi hai chú sư tử đực trẻ mới nhú bờm bước ra khỏi ranh giới bụi cỏ của bầy cũ. |
| b24 | 03:19.7–03:29.0 (9.2s) | L85 | Quy luật nghe có vẻ phũ phàng ấy thực chất là cơ chế thiên tài của tự nhiên nhằm ngăn chặn giao phối cận huyết và giữ cho dòng máu Sư Tử Châu Phi luôn khỏe mạnh qua hàng ngàn thế hệ. |  | Sơ đồ di truyền mũi tên xanh cho thấy sư tử đực trẻ di chuyển sang các bầy xa để trao đổi gen đa dạng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b25 | 03:29.0–03:37.4 (8.4s) | L86 | Từ khoảnh khắc rời khỏi vòng tay mẹ, những chàng trai trẻ chính thức bước vào kiếp sống lang bạt đầy sóng gió mà các nhà sinh học gọi là giai đoạn du mục — hay nomad. |  | Hai chú sư tử đực trẻ bờm lơ thơ bước đi cô độc qua vùng đồng cỏ khô cằn rộng lớn dưới bầu trời xám bạc. |
| b26 | 03:37.4–03:45.0 (7.6s) | L87 | Không có bầy đàn hỗ trợ săn mồi, không có vùng đất an toàn để ngủ yên, chúng buộc phải lần mò trên những hành lang hẹp giữa biên giới của các lãnh chúa trưởng thành hung dữ. |  | Bản đồ các vùng lãnh thổ kín mít của bầy lớn, với đường nét đứt ngoằn ngoèo nhỏ xíu là lối đi lén lút của nhóm du mục nomad; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b27 | 03:45.0–03:53.6 (8.6s) | L88 | Họ phải học cách tự săn những con mồi nhỏ lẻ, thậm chí cướp thịt từ linh cẩu hoặc báo săn, và sống trong cảnh nơm nớp lo sợ bị các ông vua địa phương phát hiện đánh đuổi. |  | Hai chàng sư tử du mục trẻ gầy gò thận trọng đi ven lòng suối cạn, tai vểnh lên nghe ngóng từng tiếng động nhỏ. |
| b28 | 03:53.6–04:02.3 (8.6s) | L89 | Chính trong những năm tháng gian khổ nhất ấy, tình huynh đệ sắt đá ra đời: những anh em ruột hoặc những kẻ lang thang cùng cảnh ngộ kết thành liên minh để nương tựa nhau sinh tồn. |  | Ba chú sư tử đực trẻ cọ đầu chào nhau thắm thiết dưới ánh hoàng hôn, kết nên một liên minh sinh tử mới. |
| b29 | 04:02.3–04:10.2 (8.0s) | L90 | Chúng cùng nhau tập luyện qua từng cuộc chạm trán, cơ bắp ngày càng vạm vỡ, tiếng gầm dần trầm xuống đầy nội lực và bộ bờm quanh cổ bắt đầu mọc dày rậm rạp khi chạm mốc bốn đến năm |  | Trình tự bốn bước trưởng thành vẽ liền mạch: từ chú chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari lốm đốm, sư tử choai bờm thưa, chàng du mục rắn rỏi đến chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng bờm đen uy nghiêm. |
| b30 | 04:10.2–04:20.0 (9.8s) | L91 | tuổi. Khi hội đủ sức mạnh và sự ăn ý, liên minh du mục sẽ chọn thời cơ thách thức một ông vua đã già yếu để chiếm lấy bầy đàn đầu tiên — chính thức khép lại vòng lặp nghiệt ngã của quyền lực thảo nguyên. |  | Hai liên minh sư tử đực đối đầu trực diện trên triền đồi bụi mù trong ánh bình minh rực cháy; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b31 | 04:20.0–04:29.9 (9.9s) | L92 | Nếu một chú sư tử đực làm chủ bầy sống được đến 10 hay 12 tuổi ngoài tự nhiên đã là kỳ tích, trong khi sư tử cái nhờ được bầy đàn che chở có thể thọ tới 15 hay 10 sáu tuổi. | **15-16 TUỔI** · tuổi thọ sư tử cái · R/420 · [0.5, 0.48] | Biểu đồ cột tuổi thọ ngoài tự nhiên so sánh sư tử đực 10 đến 12 năm và sư tử cái 15 đến 16 năm; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b32 | 04:29.9–04:37.5 (7.6s) | L93 | Đằng sau hình ảnh oai vệ ấy là cả một cỗ máy sinh học tinh vi được tự nhiên chế tạo suốt nửa triệu năm để sinh tồn giữa vùng đất khắc nghiệt nhất châu Phi. |  | Phác thảo cơ thể chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng với các điểm đánh dấu giải phẫu cổ họng, bộ bờm, hàm răng và bàn chân cơ bắp. |
| b33 | 04:37.5–04:48.0 (10.5s) | L94 | Hãy bước vào Chương Bốn để mổ xẻ toàn bộ kho siêu vũ khí của Sư Tử Châu Phi: từ bí mật dây thanh quản vuông tạo ra tiếng gầm chấn động 8km, cho đến cái bẫy nhiệt chết người của bộ bờm đen! |  | nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari mở bản vẽ giải phẫu chi tiết đặt cạnh kính lúp đồng và máy đo âm thanh cổ điển. |

### scene04 · TIẾNG GẦM 114 DB & CÁI GIÁ ĐẮT CỦA BỜM ĐEN · 304.7s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:08.9 (8.9s) | L95 | Nếu có một âm thanh đủ sức khiến sống lưng của cả con người hiện đại cũng phải lạnh toát giữa màn đêm yên tĩnh, thì đó chính là tiếng gầm rền vang của Sư Tử Châu Phi. |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng ngửa cổ gầm hết cỡ trên mỏm đá đêm, các vòng sóng âm sắc nét màu vàng lửa lan rộng ra khắp khung tranh. |
| b02 | 00:08.9–00:18.9 (10.0s) | L96 | Âm lượng tiếng gầm ở cự ly gần có thể đạt tới 114 dB — tương đương tiếng một chiếc máy cưa xích gào rú ngay sát tai — và truyền đi xa tới 8km giữa đồng cỏ phẳng lặng! | **114 DB** · vang xa tới 8km · L/360 · [0.5, 0.48] | Sơ đồ đo cường độ âm thanh so sánh tiếng gầm sư tử 114 dB với máy cưa xích và đường sóng âm vươn xa 8km trên thảo nguyên; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b03 | 00:18.9–00:28.0 (9.1s) | L97 | Nhưng bạn có bao giờ tự hỏi: tại sao mèo nhà, báo săn hay báo sư tử dù có phổi khỏe đến mấy cũng chỉ kêu meo meo hoặc rít lên, còn sư tử lại tạo ra được âm trầm rung chuyển mặt đất như vậy không? |  | Tranh so sánh trực quan mèo nhà kêu meo meo nhẹ nhàng cạnh chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng phát ra làn sóng âm trầm dày đặc uy lực. |
| b04 | 00:28.0–00:37.4 (9.5s) | L98 | Câu trả lời đã được nhóm nhà khoa học Sarah Klemuk, Tobias Riede và Ingo Titze công bố năm 2011 trên tạp chí PLoS ONE sau khi giải phẫu chi tiết thanh quản của sư tử và hổ. | **PLOS ONE** · giải phẫu thanh quản · R/360 · [0.5, 0.48] | Trang hồ sơ nghiên cứu PLoS ONE năm 2011 với bản vẽ giải phẫu cắt lớp cổ họng và thanh quản sư tử tỉ mỉ như tranh y khoa cổ; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b05 | 00:37.4–00:46.1 (8.6s) | L99 | Trong khi hầu hết các loài động vật có vú sở hữu dây thanh quản dạng hình tam giác mỏng dễ rung ở tần số cao, thì dây thanh quản của sư tử lại mang hình vuông phẳng và cực kỳ dày đầy mỡ đàn hồi! |  | Hình phóng đại so sánh mặt cắt dây thanh quản hình tam giác của thú thường bên trái và dây thanh quản hình vuông phẳng dày của sư tử bên phải; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b06 | 00:46.1–00:54.8 (8.7s) | L100 | Cấu trúc hình vuông kỳ lạ ấy cho phép dây thanh quản chịu được áp suất luồng khí cực lớn từ phổi mà không bị rách, đồng thời dễ dàng rung chậm ở tần số siêu trầm chỉ từ 40 đến 200Hz. | **40 - 200HZ** · tần số siêu trầm · L/400 · [0.5, 0.48] | Sơ đồ luồng khí mũi tên xanh đi qua dây thanh quản hình vuông tạo thành biểu đồ tần số trầm 40Hz đến 200Hz đầy nội lực; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b07 | 00:54.8–01:04.7 (9.9s) | L101 | Cộng thêm chiếc xương móng mềm dẻo có thể kéo dài khoang cộng hưởng giống như ống loa kèn đồng cỡ lớn, Sư Tử Châu Phi chẳng cần tốn nhiều sức vẫn phát đi bản tuyên ngôn chủ quyền vang dội khắp vùng. |  | Hình minh họa cổ họng chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng vẽ ẩn chiếc loa kèn đồng cổ điển khuếch đại sóng âm trầm lan ra không gian. |
| b08 | 01:04.7–01:12.7 (8.0s) | L102 | Nói một cách dễ hiểu, sư tử không hề la hét bằng sức trâu, mà nó có sẵn một dàn loa siêu trầm hàng hiệu được tiến hóa lắp miễn phí ngay trong cổ họng từ lúc chào đời! |  | Tranh minh họa dí dỏm kiểu sổ tay: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đeo cặp kính râm nhỏ đứng cạnh biểu tượng loa subwoofer cổ điển rung nhẹ bụi cỏ xung quanh. |
| b09 | 01:12.7–01:22.6 (9.8s) | L103 | Và điều thú vị là tiếng gầm ấy không chỉ để dọa đối thủ: mỗi chú sư tử sở hữu một chất giọng trầm bổng riêng biệt giống như vân tay, giúp các thành viên trong bầy nhận ra nhau ngay giữa đêm tối mịt mùng. |  | Ba bóng sư tử ở ba góc thảo nguyên tối phát ra ba đường sóng âm hình dạng khác nhau để định vị đồng đội; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b10 | 01:22.6–01:31.9 (9.3s) | L104 | Rời khỏi cổ họng xuống đến phần cổ và vai, chúng ta chạm mặt với biểu tượng nổi tiếng nhất của loài Sư Tử Châu Phi — chiếc bờm kiêu hãnh từng khiến bao thế hệ nhà sinh học phải đau đầu tranh cãi. |  | Cận cảnh chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng quay nghiêng khoe bộ bờm dày màu nâu đen óng ánh, từng sợi lông vẽ bằng nét mực nâu cổ điển tỉ mỉ. |
| b11 | 01:31.9–01:41.0 (9.1s) | L105 | Suốt hơn một thế kỷ kể từ thời Charles Darwin, ai cũng tin rằng bờm sư tử chỉ có tác dụng làm chiếc áo giáp giảm chấn thương khi các con đực cắn vào cổ nhau trong những trận đấu giành lãnh thổ. |  | Bức vẽ kiểu ghi chép cổ điển mô tả hai chú sư tử đực giao chiến bảo vệ vùng cổ dưới bộ bờm rậm như tấm khiên; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b12 | 01:41.0–01:50.0 (8.9s) | L106 | Thế nhưng công trình thực nghiệm lừng danh đăng trên tạp chí Science năm 2002 của Peyton West và Craig Packer lại hé lộ một bí mật táo bạo hơn nhiều! | **NĂM 2002** · thí nghiệm bờm đen · R/380 · [0.5, 0.48] | Trang bìa nhật ký khoa học Science năm 2002 đặt cạnh mô hình sư tử giả có bờm thay đổi màu sắc của hai nhà nghiên cứu; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b13 | 01:50.0–02:03.6 (13.7s) | L107 | Hai nhà khoa học đã chơi một nước cờ cực kỳ sáng tạo ngay giữa vườn quốc gia Serengeti: họ dựng những con sư tử nhồi bông kích thước thật với bốn kiểu bờm khác nhau — dài, ngắn, vàng nhạt và đen sẫm — rồi phát tiếng gọi để quan sát phản ứng của sư tử hoang dã. |  | nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari ngồi trên xe địa hình safari quan sát từ xa bốn mô hình sư tử giả bờm dài ngắn vàng đen đặt giữa bãi cỏ Serengeti. |
| b14 | 02:03.6–02:13.6 (10.0s) | L108 | Kết quả làm chấn động giới động vật học: gần 90% các nàng sư tử cái bước thẳng về phía mô hình bờm đen sẫm, còn những con sư tử đực lạ mặt lại dè chừng né xa mô hình bờm đen nhất! | **~90% CHỌN** · sư tử cái mê bờm đen · L/400 · [0.5, 0.48] | nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari bước thẳng đầy thu hút về phía mô hình bờm đen, trong khi một chú sư tử đực lạ mặt rụt bước tránh xa phía bên kia. |
| b15 | 02:13.6–02:24.8 (11.2s) | L109 | Phân tích dữ liệu thực địa kéo dài nhiều thập kỷ xác nhận sư tử bờm đen thường có nồng độ testosterone cao hơn, sức hồi phục vết thương nhanh hơn, ít bị thương nặng hơn và con cái của chúng sống sót cao hơn rõ rệt. |  | Bảng chỉ số sinh học so sánh bờm đen vượt trội ở ba tiêu chí: nội tiết tố nam, khả năng lành vết thương và tỷ lệ sống của đàn con; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b16 | 02:24.8–02:31.6 (6.8s) | L110 | Vậy tại sao không phải chú sư tử đực nào cũng tiến hóa để sở hữu một chiếc bờm đen rậm rạp từ đầu đến chân cho oai phong và dễ có bạn đời? |  | Hình ảnh chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đứng dưới mặt trời thiêu đốt giữa trưa châu Phi, dấu chấm hỏi lớn đặt cạnh vệt hơi nóng bốc lên từ bộ bờm đen. |
| b17 | 02:31.6–02:38.6 (7.0s) | L111 | Bằng camera tầm nhiệt hồng ngoại chụp trực tiếp trên thảo nguyên, West và Packer đã phát hiện ra cái giá sinh học cực kỳ tàn nhẫn ẩn sau vẻ đẹp quyền lực kia. |  | Ảnh mô phỏng camera hồng ngoại vẽ theo phong cách sổ tay khoa học: bộ bờm đen của sư tử phát sáng màu đỏ cam rực vì hấp thụ nhiệt cực mạnh; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b18 | 02:38.6–02:48.0 (9.4s) | L112 | Màu đen hấp thụ bức xạ mặt trời khủng khiếp, biến bộ bờm dày thành một chiếc áo khoác lông cừu mặc giữa trưa nắng 40°C, làm thân nhiệt sư tử đực bờm đen tăng cao hơn rõ rệt so với đồng loại bờm vàng. |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng nằm thở dốc dưới bóng râm cây keo cạnh biểu đồ nhiệt kế vọt đỏ, mồ hôi tưởng tượng nhỏ giọt hài hước. |
| b19 | 02:48.0–02:56.6 (8.6s) | L113 | Khi cơ thể liên tục bị quá nhiệt, tinh hoàn sư tử đực sẽ sản sinh tỷ lệ tinh trùng dị dạng cao hơn, khả năng săn mồi ban ngày sụt giảm và chúng phải tiêu tốn nhiều nước hơn để làm mát. |  | Sơ đồ cán cân tiến hóa đặt giữa: một bên là sức hấp dẫn và uy quyền của bờm đen, bên kia là áp lực nhiệt và suy giảm sinh sản; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b20 | 02:56.6–03:07.6 (11.0s) | L114 | Đó chính là nguyên lý chấp nhận khuyết tật nổi tiếng trong tiến hóa: một chú sư tử bờm đen đang ngầm tuyên bố với cả thảo nguyên rằng mình khỏe tới mức mang theo cái lò sưởi trên cổ suốt mùa hè vẫn đủ sức đánh bại mọi đối thủ! |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng bờm đen khổng lồ mỉm cười tự tin dưới nắng chói chang như đang khoe chiếc áo choàng hoàng gia siêu nóng, bên cạnh là chú bờm vàng tròn mắt kinh ngạc. |
| b21 | 03:07.6–03:16.3 (8.8s) | L115 | Cũng vì luật cân bằng nhiệt độ ấy mà những chú sư tử sống ở vùng khí hậu cực nóng như Tsavo ở Kenya thường có bờm rất ngắn, thậm chí gần như trụi bờm hoàn toàn để tránh sốc nhiệt! |  | Bản đồ so sánh hai môi trường: sư tử vùng cao nguyên mát mẻ Ngorongoro bờm rậm rạp bên trái đối lập với cặp sư tử đực không bờm vùng Tsavo thân hình rắn rỏi bí ẩn dưới ánh trăng đêm, nét vẽ sổ tay thực địa safari không bờm vùng đất nóng Kenya bên phải. |
| b22 | 03:16.3–03:26.8 (10.5s) | L116 | Hừm, mặc bộ áo lông dày cộp này dưới trời nắng như đổ lửa mà vẫn phải giữ mặt lạnh cho oai thì cũng mệt lắm chứ đùa à! Thôi cho tôi xin phép đi ngủ đủ 20 tiếng một ngày để hồi pin nhé! |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng ngáp một cái thật to rồi nằm lăn kềnh bốn chân lên trời dưới tán cây keo đầy thư thái. |
| b23 | 03:26.8–03:37.0 (10.3s) | L117 | Và câu nói đùa vừa rồi lại là một sự thật khoa học trăm phần trăm: Sư Tử Châu Phi nổi tiếng là một trong những nhà vô địch ngủ nướng bậc nhất giới động vật có vú, dành từ 18 đến 20 tiếng mỗi ngày để nghỉ ngơi! | **18-20 GIỜ** · ngủ mỗi ngày hồi pin · R/400 · [0.5, 0.48] | Đồng hồ tròn hai mươi bốn giờ minh họa mảng xanh dương lớn chiếm mười tám đến hai mươi tiếng ngủ nghỉ của sư tử, chỉ còn vài tiếng săn mồi và tuần tra; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b24 | 03:37.0–03:48.2 (11.1s) | L118 | Chúng không hề lười biếng đâu: vì sở hữu khối cơ bắp khổng lồ đốt cực nhiều năng lượng nhưng lại có rất ít tuyến mồ hôi, ngủ dưới bóng râm ban ngày là chiến lược tiết kiệm calo thiên tài để dồn sức bùng nổ vào ban đêm. |  | Sơ đồ năng lượng cơ thể chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng: cột pin đầy ắp khi nghỉ dưới bóng râm chuẩn bị cho cú bứt tốc ban đêm. |
| b25 | 03:48.2–03:54.8 (6.7s) | L119 | Một khi đôi mắt vàng ấy bật chế độ săn mồi, toàn bộ cỗ máy giải phẫu của Sư Tử Châu Phi lập tức lộ nguyên hình đáng sợ. |  | Cận cảnh đôi mắt màu hổ phách sắc lẹm của nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari phóng to giữa bóng tối thảo nguyên, ánh nhìn khóa chặt mục tiêu. |
| b26 | 03:54.8–04:03.7 (8.8s) | L120 | Trong hàm răng của chúng có bốn chiếc răng nanh cong sắc dài từ bảy đến 8cm, đủ sức xuyên qua lớp da dày của ngựa vằn và kẹp chặt khí quản con mồi lớn chỉ trong vài | **7 - 8 CM** · răng nanh kẹp cổ mồi · L/380 · [0.5, 0.48] | Bản vẽ giải phẫu hộp sọ sư tử tỉ mỉ chỉ rõ bộ răng nanh dài 7 đến 8cm và nhóm răng hàm cắt thịt sắc như kéo thép; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b27 | 04:03.7–04:15.1 (11.5s) | L121 | giây. Lực cắn của sư tử tuy không đứng đầu họ mèo như báo đốm nhưng vẫn đạt mức cực mạnh, kết hợp cùng bộ vuốt sắc bén dài gần 4cm có thể thu gọn vào bao da như lưỡi dao bấm để luôn giữ độ sắc hoàn hảo. |  | Hình phóng đại bàn chân trước vạm vỡ của sư tử với cơ chế khớp gân thu gọn và bung móng vuốt sắc lẹm; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b28 | 04:15.1–04:26.3 (11.2s) | L122 | Trên bề mặt chiếc lưỡi màu hồng của sư tử phủ đầy hàng trăm gai sừng cứng hướng ngược về phía sau gọi là nhú gai, sắc nhám như giấy ráp giúp chúng lột sạch từng thớ thịt bám trên xương và chải sạch ký sinh trùng trên lông. |  | Kính lúp soi cận cảnh các gai sừng nhỏ li ti mọc ngược trên chiếc lưỡi sư tử như bàn chải thép thu nhỏ; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b29 | 04:26.3–04:36.2 (9.9s) | L123 | Ở cự ly ngắn, một nàng sư tử cái có thể bứt tốc lên đến gần 80 km/h và tung cú nhảy xa vượt quá 10 mét, nhưng trái tim nhỏ so với thân hình khiến chúng chỉ duy trì tốc độ tối đa trong vài giây ngắn ngủi. | **~80 KM/H** · bứt tốc quãng cực ngắn · R/420 · [0.5, 0.48] | nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari phóng hết tốc lực trên đồng cỏ với vệt gió sắc nét, ghi chú tốc độ tối đa 80 km/h ở quãng ngắn; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b30 | 04:36.2–04:45.3 (9.2s) | L124 | Một chi tiết tuyệt đẹp nữa nằm ở đôi mắt: phía sau võng mạc sư tử có lớp màng phản chiếu ánh sáng gọi là tapetum lucidum, giúp thị lực ban đêm của chúng nhạy gấp sáu lần mắt người chúng ta! |  | Sơ đồ tia sáng đi qua mắt sư tử phản chiếu ngược lại từ lớp màng tapetum lucidum khiến đôi mắt phát sáng xanh vàng trong đêm; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b31 | 04:45.3–04:55.4 (10.1s) | L125 | Sở hữu tiếng gầm 114 dB, thị lực xuyên đêm, móng vuốt dao bấm và cú bứt tốc như tên bắn — nhưng tất cả những siêu vũ khí ấy vẫn chưa phải lý do khiến Sư Tử Châu Phi thống trị thảo nguyên. |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng và nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari đứng cạnh nhau dưới ánh chiều vàng, xung quanh là bốn biểu tượng giải phẫu đã giải mã. |
| b32 | 04:55.4–05:04.7 (9.3s) | L126 | Vũ khí mạnh nhất thực sự của chúng nằm ở một điều mà không một loài mèo lớn nào khác trên Trái Đất làm được: đó là xã hội mẫu hệ gắn kết trọn đời và những màn hợp tác đỉnh cao trong Chương Năm! |  | Đàn sư tử cái sáu con bước đi sát cánh cùng nhau trên trảng cỏ Serengeti dưới bầu trời mây cao vút. |

### scene05 · XÃ HỘI MẪU HỆ, SỰ THẬT VỀ VAI TRÒ SƯ TỬ ĐỰC & SƯ TỬ TRÈO CÂY ISHASHA · 227.2s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:10.2 (10.2s) | L127 | Trong số gần 40 loài thuộc họ nhà Mèo trên khắp hành tinh — từ hổ Siberia uy nghi, báo đốm Nam Mỹ cho đến báo tuyết vùng Himalaya — gần như tất cả đều chọn lối sống ẩn dật một mình. |  | Tranh so sánh chia đôi: phía trái là hổ, báo hoa mai và báo tuyết mỗi con đi một hướng riêng biệt, phía phải là đại gia đình Sư Tử Châu Phi quây quần bên nhau. |
| b02 | 00:10.2–00:20.5 (10.3s) | L128 | Duy nhất chỉ có Sư Tử Châu Phi phá vỡ truyền thống hàng triệu năm ấy để xây dựng nên những đại gia đình đông đúc gọi là bầy đàn, thường gồm từ 10 đến 15 thành viên và đôi khi lên tới 30 con! | **TỚI 30 CON** · đại gia đình bầy pride · L/360 · [0.5, 0.48] | Toàn cảnh đại gia đình sư tử mười lăm thành viên nghỉ ngơi rải rác quanh một mỏm đá kopje dưới tán cây keo rộng lớn. |
| b03 | 00:20.5–00:30.0 (9.5s) | L129 | Tại sao sư tử lại cần sống bầy trong khi hổ sống một mình vẫn săn mồi cực kỳ thành công? Suốt nhiều thập kỷ, giới khoa học từng cho rằng lý do đơn giản là để dễ săn những con mồi khổng lồ như trâu rừng. |  | Sơ đồ đặt câu hỏi lớn phía trên hình ảnh ba nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari vây quanh một con trâu rừng vạm vỡ trên thảo nguyên. |
| b04 | 00:30.0–00:38.6 (8.6s) | L130 | Thế nhưng những phân tích thực địa dài hơi của giáo sư Craig Packer lại cho thấy săn mồi chỉ là một phần nhỏ, còn động lực sống còn thực sự lại nằm ở hai chữ: giữ đất và giữ con! |  | nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari chỉ vào hai nhánh chính trên bảng sơ đồ sổ tay thực địa: giữ nguồn nước tốt nhất và bảo vệ đàn con khỏi kẻ xâm nhập. |
| b05 | 00:38.6–00:45.9 (7.3s) | L131 | Giữa vùng thảo nguyên mênh mông đầy biến động, những khu vực hội tụ đủ nguồn nước, bóng râm và điểm giao nhau của sông suối là bất động sản vàng mà bầy nào cũng muốn tranh |  | Bản đồ sinh thái tô màu xanh ngọc ở vùng hợp lưu sông suối có cây keo và mỏm đá kopje, nơi các bầy sư tử tập trung sinh sống; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b06 | 00:45.9–00:55.5 (9.5s) | L132 | giành. Một nàng sư tử đơn độc không bao giờ giữ nổi mảnh đất vàng ấy trước một nhóm ba hay bốn nàng sư tử khác, và càng không thể một mình chống chọi đám sư tử đực ngoại lai hay bầy linh cẩu đông đảo. |  | Bốn nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari đứng sát cánh đẩy lùi một nhóm linh cẩu đốm đang tiến sát vùng ven sông. |
| b07 | 00:55.5–01:05.0 (9.5s) | L133 | Vì vậy, trái tim vĩnh cửu của mọi bầy Sư Tử Châu Phi không phải những ông vua bờm đen oai vệ mà chính là hội chị em sư tử cái có chung huyết thống từ bà, mẹ, dì cho đến con gái và cháu gái. |  | Sơ đồ gia phả mẫu hệ hình vòng tròn vàng gắn kết nhiều thế hệ nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari và chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari ở trung tâm vương quốc. |
| b08 | 01:05.0–01:13.5 (8.6s) | L134 | Các ông vua sư tử đực có thể đến rồi đi sau vài 3 năm ngắn ngủi, nhưng hội chị em sư tử cái có thể gắn bó với nhau và truyền lại vùng lãnh thổ qua hàng chục năm liền không đổi chủ. |  | Hình minh họa biểu tượng dòng chảy thời gian: những bóng sư tử đực phía trên thay đổi liên tục, còn nền móng gia đình nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari bên dưới vẫn vững bền. |
| b09 | 01:13.5–01:22.2 (8.6s) | L135 | Mỗi buổi chiều trước khi đi săn, chúng thực hiện nghi thức chào hỏi cực kỳ thân mật là cọ mạnh trán và má vào nhau kèm tiếng rên trầm khe khẽ để chia sẻ mùi hương chung của cả gia tộc. |  | Hai nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari nhắm mắt âu yếm cọ đầu vào nhau đầy tình cảm dưới ánh nắng chiều vàng ấm áp. |
| b10 | 01:22.2–01:31.1 (8.9s) | L136 | Và nhắc tới bầy sư tử, chắc hẳn bạn từng nghe câu chuyện trào phúng quen thuộc rằng sư tử cái đi làm còng lưng còn mấy ông sư tử đực chỉ biết nằm phơi bụng chờ ăn sẵn đúng không? |  | Tranh biếm họa duyên dáng: nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari đeo túi đi săn về mồ hôi nhễ nhại còn chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng nằm gối đầu trên phiến đá quạt mát ngáp dài. |
| b11 | 01:31.1–01:41.7 (10.6s) | L137 | Khoan vội oan ức cho các ông vua thảo nguyên nhé! Thực tế khoa học chứng minh sư tử cái đúng là đảm nhiệm từ 85-90% các chuyến săn mồi hằng ngày, nhưng sư tử đực hoàn toàn không hề ăn bám đâu! | **85 - 90%** · chuyến săn sư tử cái · R/380 · [0.5, 0.48] | Biểu đồ phân công lao động rõ nét: bên trái nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari săn 85-90% mồi thường ngày, bên phải chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đảm nhận tuần tra biên giới và hạ mồi khổng lồ. |
| b12 | 01:41.7–01:53.9 (12.1s) | L138 | Này các cậu phóng viên ghi rõ vào sổ nhé: mấy anh chàng bờm đen kia đừng hòng bị chê là lười! Đêm qua không có anh ấy ra mặt đuổi cổ đám linh cẩu và cản liên minh hàng xóm thì cả đàn con nhà này đã gặp đại họa rồi! |  | nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari đầu đàn chống chân trước đầy uy nghiêm chỉ về phía chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đang đứng gác trên đỉnh đồi xa. |
| b13 | 01:53.9–02:05.5 (11.6s) | L139 | Đúng như lời nữ thủ lĩnh vừa nói, nhiệm vụ sống còn của sư tử đực là tuần tra hàng chục cây số đường biên giới mỗi đêm, đánh dấu lãnh thổ bằng tiếng gầm và nước tiểu, đồng thời sẵn sàng liều mạng quyết đấu với mọi kẻ xâm lược. |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng bước đi hiên ngang dọc ranh giới thảo nguyên trong ánh trăng mờ, phía xa là đường vạch chủ quyền phát sáng vàng nhẹ. |
| b14 | 02:05.5–02:15.9 (10.5s) | L140 | Chưa dừng lại ở đó, khi mục tiêu là những quái thú siêu nặng như trâu rừng châu Phi trưởng thành nặng gần một tấn hay hươu cao cổ cao năm mét, chính sức nặng cơ bắp của sư tử đực mới là đòn kết liễu quyết |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng phối hợp cùng hai nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari ghìm chặt một chú trâu rừng khổng lồ giữa làn bụi đất tung mù. |
| b15 | 02:15.9–02:26.4 (10.5s) | L141 | định! Hơn nữa, nghiên cứu gắn vòng cổ vệ tinh tại Nam Phi còn phát hiện sư tử đực hoàn toàn tự săn mồi cực giỏi trong các bụi rậm rạp, nơi chiếc bờm nặng không cản trở nhiều bằng đồng cỏ trống trải — |  | Bản đồ tín hiệu chấm sáng GPS đêm cho thấy chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng âm thầm phục kích con mồi trong vùng bụi cây rậm rạp kín đáo. |
| b16 | 02:26.4–02:31.0 (4.6s) | L139 | chỉ là chúng làm điều đó kín đáo vào ban đêm nên máy quay du khách ít thấy mà thôi! |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng bước đi hiên ngang dọc ranh giới thảo nguyên trong ánh trăng mờ, phía xa là đường vạch chủ quyền phát sáng vàng nhẹ. |
| b17 | 02:31.0–02:37.6 (6.6s) | L142 | Sư tử vốn là loài săn mồi trên mặt đất nặng nề đến mức hầu hết mọi người đều đinh ninh chúng không hề biết leo trèo như báo hoa mai. |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đứng dưới gốc cây sung cổ thụ ngoái cổ nhìn lên tán lá cao vút với vẻ suy tư thú vị. |
| b18 | 02:37.6–02:47.2 (9.6s) | L143 | Thế nhưng nếu bạn đặt chân tới vùng Ishasha thuộc vườn quốc gia Queen Elizabeth ở Uganda hay khu vực hồ Manyara ở Tanzania, bạn sẽ phải dụi mắt ba lần trước một cảnh tượng tưởng chừng phi lý! |  | Bản đồ vùng Đông Phi đánh dấu nổi bật hai tọa độ đặc biệt là Ishasha Uganda và hồ Manyara Tanzania; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b19 | 02:47.2–02:57.9 (10.8s) | L144 | Trên những cành cây sung cổ thụ và cây keo cao cách mặt đất từ bốn đến sáu mét, cả một bầy Sư Tử Châu Phi nặng hàng trăm cân đang vắt vẻo buông thõng bốn chân ngủ trưa ngon lành như những chú mèo khổng lồ! |  | Cảnh minh họa tuyệt đẹp kiểu sổ tay safari: ba bốn chú nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari và chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng nằm vắt vẻo thư thái trên tán cành to của cây sung cổ thụ, bốn chân buông thõng đung đưa. |
| b20 | 02:57.9–03:09.8 (11.9s) | L145 | Các nhà sinh thái học đã tìm ra hai lời giải thích vô cùng hợp lý cho biệt tài lạ đời này: thứ nhất, ở những vùng đầm lầy nóng ẩm đó, mặt đất đầy ruồi tsetse hút máu cực kỳ khó chịu nên leo lên cao giúp sư tử thoát khỏi đám côn trùng phiền |  | Hình phóng đại những con ruồi tsetse vo ve sát mặt cỏ bên dưới, còn trên cành cao nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari nằm hưởng làn gió mát trong lành có mũi tên gió xanh dịu. |
| b21 | 03:09.8–03:20.0 (10.2s) | L146 | toái. Thứ hai, tán cây cao đón gió mát hơn mặt đất vài độ C, đồng thời biến thành đài quan sát lý tưởng giúp cả bầy dễ dàng nhìn thấy đàn linh dương Uganda đang gặm cỏ từ xa hàng cây số! |  | Góc nhìn từ tán cây nhìn xuống toàn cảnh đồng cỏ rộng lớn với đàn linh dương nhỏ xíu đi qua bên dưới; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b22 | 03:20.0–03:29.4 (9.4s) | L147 | Đáng kinh ngạc hơn nữa là tập tính trèo cây ấy không hề được mã hóa cứng trong gen, mà nó là một nét văn hóa địa phương được mẹ truyền cho con qua từng thế hệ bằng cách quan sát và bắt chước! |  | nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari leo lên thân cây nghiêng ngoái đầu chờ chú chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari nhỏ bé đang hì hục bám móng tập trèo theo phía sau. |
| b23 | 03:29.4–03:39.0 (9.6s) | L148 | Bầy đàn đoàn kết, phân công chặt chẽ và thậm chí biết sáng tạo cả văn hóa thích nghi môi trường — nhưng màn trình diễn đỉnh cao nhất của Sư Tử Châu Phi vẫn chỉ thực sự bắt đầu khi mặt trời khuất bóng. |  | Mặt trời đỏ lặn dần sau rặng cây keo, cả bầy sư tử từ trên cành cây và bãi đá lần lượt đứng dậy duỗi lưng chuẩn bị cho đêm săn. |
| b24 | 03:39.0–03:47.2 (8.2s) | L149 | Hãy mở Chương Sáu để khám phá bí mật săn đêm không trăng do giới khoa học chứng minh và những trận huyết chiến không khoan nhượng với các đối thủ sừng sỏ nhất lục địa đen! |  | nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari xoay trang sổ tay chuyển sang nền mực chàm đêm tối có vẽ vầng trăng khuyết và bóng sư tử đang rình mồi. |

### scene06 · CHIẾN THUẬT SĂN ĐÊM KHÔNG TRĂNG & CUỘC CHIẾN VỚI TRÂU RỪNG, LINH CẨU · 267.9s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:08.3 (8.3s) | L150 | Nếu bạn đang đi cắm trại giữa thảo nguyên Đông Phi và nhìn lên bầu trời đêm thấy vầng trăng tròn vành vạnh sáng rực như chiếc đèn pha, hãy thở phào nhẹ nhõm một chút. |  | Cắm trại safari nhỏ dưới bầu trời trăng tròn sáng tỏ giữa thảo nguyên yên bình, ánh sáng bạc phủ khắp bãi cỏ; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b02 | 00:08.3–00:16.7 (8.4s) | L151 | Ngược lại, đêm nguy hiểm nhất khi đối mặt với Sư Tử Châu Phi lại chính là những đêm không trăng tối đen như mực — khi bàn tay đưa ra trước mặt cũng chẳng nhìn rõ năm ngón! |  | Khung cảnh thảo nguyên tối sẫm đêm không trăng, duy nhất hai cặp mắt vàng phát sáng sắc lẹm của nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari hiện lên từ bụi cỏ. |
| b03 | 00:16.7–00:26.1 (9.4s) | L152 | Sự thật rợn người này đã được chứng minh bằng dữ liệu thực địa khổng lồ trong công trình năm 2011 trên tạp chí PLoS ONE của giáo sư Craig Packer và các cộng sự tại Tanzania. | **NĂM 2011** · đêm tối săn hiệu quả · L/360 · [0.5, 0.48] | Cuốn nhật ký nghiên cứu PLoS ONE năm 2011 đặt cạnh lịch chu kỳ mặt trăng và đồ thị tần suất đi săn của sư tử; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b04 | 00:26.1–00:37.0 (10.9s) | L153 | Phân tích hàng trăm cuộc đi săn của đàn sư tử Serengeti suốt nhiều năm kết hợp hồ sơ các vụ sư tử tấn công tại vùng nông thôn Tanzania, nhóm nghiên cứu phát hiện độ đầy của mặt trăng ảnh hưởng trực tiếp tới cái bụng của Vua Thảo Nguyên! |  | Biểu đồ đường đối nghịch rõ nét: khi độ sáng mặt trăng tăng lên đỉnh, tỷ lệ săn thành công của sư tử tụt dốc mạnh; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b05 | 00:37.0–00:46.5 (9.5s) | L154 | Trong những đêm trăng tròn sáng rõ, linh dương đầu bò, ngựa vằn và trâu rừng có thể phát hiện bóng sư tử tiếp cận từ xa để kịp thời bỏ chạy, khiến nhiều đàn sư tử rơi vào cảnh nhịn đói suốt nhiều đêm liền. |  | Đàn ngựa vằn cảnh giác quay đầu chạy vọt đi dưới ánh trăng tròn sáng rực, để lại nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari đứng nhìn đầy tiếc nuối trong bụi cỏ. |
| b06 | 00:46.5–00:56.2 (9.7s) | L155 | Ngược lại, vào những đêm không trăng tối mịt, thị lực ban đêm nhạy gấp sáu lần của sư tử biến bóng tối thành tấm áo tàng hình tuyệt đối, giúp chúng dễ dàng áp sát sát rạt con mồi trước khi tung đòn quyết định! |  | nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari bò thấp sát mặt đất như bóng ma trong đêm tối, tiến sát chỉ còn cách con mồi vài mét mà đối thủ hoàn toàn không hay biết. |
| b07 | 00:56.2–01:05.2 (8.9s) | L156 | Thậm chí công trình của Packer còn phát hiện một quy luật khiến người dân địa phương giật mình: các vụ sư tử tấn công con người tại Tanzania tăng vọt đúng vào giai đoạn vài ngày ngay sau đêm trăng tròn! |  | Lịch trăng vẽ tay chỉ rõ giai đoạn trăng khuyết đầu tháng sau đêm rằm: ánh trăng mọc muộn tạo khoảng tối đầu đêm khiến sư tử đói lao đi săn sớm; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b08 | 01:05.2–01:17.1 (12.0s) | L157 | Lý do cực kỳ logic về mặt sinh học: sau nhiều đêm trăng sáng không bắt nổi con mồi hoang dã nên bụng đói cồn cào, đúng lúc trăng bắt đầu mọc muộn để lại vài tiếng đầu tối đen khi người dân vẫn còn đi lại ngoài trời, sư tử lập tức chớp thời cơ! |  | Sơ đồ giải thích chuỗi nguyên nhân rõ ràng: trăng sáng gây đói kéo dài cộng với khoảng tối đầu đêm dẫn đến rủi ro xung đột tăng vọt; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b09 | 01:17.1–01:25.7 (8.5s) | L158 | Khi bước vào một cuộc săn tập thể điển hình, hội chị em sư tử cái không hề lao bừa vào con mồi mà triển khai một đội hình chiến thuật tinh vi như bàn cờ quân sự. |  | Bản đồ chiến thuật nhìn từ trên cao vẽ kiểu sổ tay thực địa với các mũi tên vàng mô phỏng đội hình săn cánh cung của bầy sư tử cái; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b10 | 01:25.7–01:34.5 (8.8s) | L159 | Thường thì hai đến ba nàng sư tử nhanh nhẹn nhất sẽ âm thầm vòng rộng sang hai bên tạo thành hai gọng kìm bên cánh, tận dụng chiều gió để mùi cơ thể không bay về phía đàn linh |  | Hai nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari tách ra hai cánh trái phải cúi rạp thân người luồn qua đám cỏ cao ngược chiều gió. |
| b11 | 01:34.5–01:43.0 (8.5s) | L160 | dương. Trong khi đó, những nàng sư tử to khỏe và giàu kinh nghiệm nhất ẩn mình bất động ở trung tâm giống như một bức tường mai phục kiên nhẫn chờ hiệu lệnh. |  | Một nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari vạm vỡ nép sát sau ụ mối ở vị trí trung tâm, cơ chân sau căng cứng như dây cung đã kéo hết cỡ. |
| b12 | 01:43.0–01:52.1 (9.1s) | L161 | Đúng khoảnh khắc cánh trái bất ngờ lộ diện khiến con mồi hoảng loạn quay đầu chạy ngược lại, chúng tự đâm thẳng vào vòng tay đã giăng sẵn của đội mai phục giữa trung tâm! |  | Cảnh bứt tốc kịch tính: cánh trái dồn chú ngựa vằn chạy thẳng vào tầm vồ của nhóm nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari ẩn nấp ở chính giữa bụi cỏ. |
| b13 | 01:52.1–02:00.3 (8.2s) | L162 | Nhờ phối hợp nhịp nhàng như vậy, tỷ lệ săn thành công của sư tử nhảy vọt từ mức chỉ khoảng 17-19% khi đi một mình lên khoảng 30% khi săn theo nhóm! | **~30% ĐẠT** · tăng vọt nhờ săn nhóm · R/380 · [0.5, 0.48] | Biểu đồ hai cột so sánh hiệu suất đi săn: đơn lẻ dưới 20% bên trái và săn nhóm bầy đàn nhảy vọt lên khoảng 30% bên phải; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b14 | 02:00.3–02:08.7 (8.4s) | L163 | Dù vậy, con số 30% ấy cũng nói lên một sự thật phũ phàng: cứ 10 lần dốc sức lao đi săn thì đến bảy lần Vua Thảo Nguyên phải ngậm ngùi trắng tay quay về! |  | nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari ngồi thở dốc giữa đồng cỏ nhìn theo đám bụi mù của đàn linh dương vừa chạy thoát, vẻ mặt đầy kiên nhẫn. |
| b15 | 02:08.7–02:16.6 (7.9s) | L164 | Thế giới hoang dã rõ ràng chẳng dễ sống như trong phim hoạt hình chút nào: không hề có chuyện chỉ cần gầm một tiếng là đồ ăn tự xếp hàng dâng tới tận miệng đâu! |  | Tranh vui kiểu sổ tay: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng ngồi gãi đầu bên chiếc đĩa gỗ trống không trong khi xa xa đàn linh dương vừa chạy vừa ngoái lại lè lưỡi trêu chọc. |
| b16 | 02:16.6–02:24.6 (8.0s) | L165 | Không chỉ chật vật kiếm ăn, Sư Tử Châu Phi còn phải thường xuyên đối mặt với những kẻ thù truyền kiếp đủ sức lấy mạng cả vị vua nặng hai tạ chỉ sau một sai lầm nhỏ. |  | Bức tranh ghép bốn đối thủ sừng sỏ nhất của sư tử vẽ bằng nét mực sắc: trâu rừng, linh cẩu đốm, cá sấu sông Nile và voi châu Phi; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b17 | 02:24.6–02:33.0 (8.4s) | L166 | Đối thủ nguy hiểm hàng đầu chính là trâu rừng châu Phi — những cỗ xe tăng nặng 700-800kg với cặp sừng cứng như thép đúc tạo thành chiếc mũ bảo hiểm kiên cố trên đỉnh trán. |  | Cận cảnh chú trâu rừng châu Phi vạm vỡ cúi thấp cặp sừng đồ sộ, bụi đất tung lên từ bốn vó nặng nề đầy uy hiếp; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b18 | 02:33.0–02:42.9 (9.9s) | L167 | Một chú trâu rừng bị cô lập có thể trở thành bữa tiệc thịnh soạn nuôi sống cả bầy sư tử suốt ba ngày, nhưng nếu cả đàn trâu quay lại phản công giải cứu đồng loại thì cục diện đảo ngược trong chớp mắt! |  | Đàn trâu rừng hàng chục con xếp thành hàng rào sừng đồng loạt lao tới phản công, buộc chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng và nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari phải vội vã nhảy lên thân cây tránh đòn. |
| b19 | 02:42.9–02:51.2 (8.4s) | L168 | Kẻ thù truyền kiếp thứ hai nổi tiếng khắp màn ảnh là linh cẩu đốm — nhưng bạn hãy chuẩn bị tinh thần nghe một cú lật kèo khoa học đảo ngược hoàn toàn bộ phim Vua Sư Tử tuổi thơ! |  | Cảnh đối đầu căng thẳng giữa nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari và một bầy linh cẩu đốm trong ánh trăng xanh lạnh giữa thảo nguyên. |
| b20 | 02:51.2–03:01.4 (10.1s) | L169 | Suốt hàng chục năm, ai cũng tưởng linh cẩu chỉ là lũ hèn nhát chuyên ăn xác thối và rình cướp mồi của sư tử, nhưng thực tế nghiên cứu tại Serengeti và Ngorongoro lại chứng minh điều hoàn toàn ngược lại! |  | Sơ đồ cán cân sự thật: linh cẩu đốm tự săn tới hơn 70% thức ăn của chúng và thường xuyên bị sư tử đánh hơi chạy tới cướp trắng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b21 | 03:01.4–03:11.9 (10.5s) | L170 | Linh cẩu đốm là những thợ săn đường dài siêu hạng với lực cắn nghiền nát cả xương ống, tự săn phần lớn khẩu phần của mình — và chính sư tử mới là bên thường xuyên chạy tới cướp thịt từ miệng linh cẩu nhiều hơn! |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng oai vệ gầm vang xua đuổi nhóm linh cẩu đốm để chiếm lấy con mồi mà đàn linh cẩu vừa mất công hạ gục. |
| b22 | 03:11.9–03:22.3 (10.5s) | L171 | Tuy nhiên, cuộc chiến giữa sư tử và linh cẩu thực chất là cuộc chiến quân số sòng phẳng: khi số lượng linh cẩu áp đảo gấp bốn lần trở lên, chúng lập tức hợp vây đòi lại con mồi, trừ khi một chú sư tử đực trưởng thành xuất hiện! |  | Nhóm tám con linh cẩu đốm bao vây hai nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari, nhưng tất cả lập tức dừng khựng lại khi bóng dáng khổng lồ của chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng tiến tới từ phía sau. |
| b23 | 03:22.3–03:32.4 (10.1s) | L172 | Các nhà khoa học thậm chí ghi nhận sư tử đực mang mối thâm thù bản năng cực lớn với linh cẩu đầu đàn và sẵn sàng lao tới tiêu diệt chúng không phải để ăn thịt mà đơn thuần để loại trừ đối thủ cạnh tranh trong lãnh thổ. |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng ánh mắt rực lửa đuổi gắt theo con linh cẩu cái đầu đàn băng qua trảng cỏ đêm; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b24 | 03:32.4–03:43.0 (10.6s) | L173 | Bên bờ sông thì lại là vương quốc của cá sấu sông Nile dài năm mét: trên cạn sư tử có thể dằn mặt cá sấu, nhưng chỉ cần sơ sẩy bước xuống mép nước sâu một bước là cú xoay tử thần có thể kéo cả con sư tử trưởng thành xuống đáy! |  | nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari cúi uống nước ven bờ sông đục ngầu, ngay sát mặt nước nổi lên đôi mắt và sống lưng gai góc của cá sấu sông Nile rình rập. |
| b25 | 03:43.0–03:51.6 (8.7s) | L174 | Còn trước những gã khổng lồ thực sự như voi châu Phi trưởng thành nặng sáu tấn hay hà mã hung dữ nặng ba tấn, ngay cả những liên minh sư tử hùng mạnh nhất cũng biết điều nhường đường từ xa. |  | nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari chủ động bước tránh sang một bên khi một chú voi đực châu Phi vĩ đại giương rộng đôi tai đi ngang qua lối mòn. |
| b26 | 03:51.6–04:01.3 (9.7s) | L175 | Thậm chí ngay cả một sinh vật bé xíu như nhím châu Phi với bộ lông gai sắc nhọn dài 30cm cũng có thể khiến một chú sư tử trẻ thiếu kinh nghiệm bị nhiễm trùng nặng nếu quá liều lĩnh vồ vào mặt! |  | Chú sư tử trẻ tò mò giật nảy mình lùi lại khi con nhím châu Phi xù bung bộ lông gai trắng đen sắc như giáo mác; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b27 | 04:01.3–04:08.3 (6.9s) | L176 | Qua hàng triệu năm, Sư Tử Châu Phi đã vượt qua mọi đối thủ tự nhiên trên thảo nguyên — từ trâu rừng, linh cẩu cho đến cá sấu khổng lồ. |  | Bóng chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đứng sừng sững giữa vòng tròn biểu tượng các loài thú lớn châu Phi như vị thủ lĩnh bất khuất. |
| b28 | 04:08.3–04:17.6 (9.3s) | L177 | Thế nhưng khi bước sang kỷ nguyên hiện đại và chạm mặt một loài linh trưởng hai chân biết chế tạo đường sắt, súng trường và cả lòng trắc ẩn sâu sắc, số phận của Vua Thảo Nguyên rẽ sang những ngã rẽ kịch tính chưa từng có! |  | Dấu chân chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng in sát cạnh dấu giày bốt của nhà thám hiểm trên nền đất đỏ châu Phi. |
| b29 | 04:17.6–04:27.9 (10.4s) | L178 | Hãy mở Chương Bảy để lắng nghe ba câu chuyện có thật từng làm chấn động cả thế giới về mối duyên kỳ lạ giữa Sư Tử Châu Phi và con người: cặp bóng ma Tsavo, chú sư tử Christian và bi kịch Cecil! |  | nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari mở chiếc rương tư liệu cổ có ba tấm ảnh hồ sơ nhuốm màu thời gian ghi tên Tsavo, Christian và Cecil. |

### scene07 · BÓNG MA TSAVO 1898, CHÚ SƯ TỬ CHRISTIAN & BI KỊCH CECIL · 298.1s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:10.4 (10.4s) | L179 | Tháng 3 năm 1898, giữa vùng đất khô nóng khắc nghiệt gần con sông Tsavo thuộc Kenya ngày nay, hàng ngàn công nhân đang gấp rút dựng một cây cầu sắt cho tuyến đường sắt nối Uganda ra bờ biển. | **NĂM 1898** · bóng ma đường sắt · L/360 · [0.5, 0.48] | Cảnh công trường đường sắt cổ năm 1898 bên dòng sông Tsavo với những túp lều vải trắng dưới ánh trăng mờ ảo; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b02 | 00:10.4–00:20.6 (10.3s) | L180 | Đột nhiên, một nỗi kinh hoàng không tên bao trùm toàn bộ công trường: cứ mỗi khi đêm không trăng buông xuống, hai bóng thú khổng lồ lặng lẽ luồn qua hàng rào gai cao dày để lôi công nhân biến mất vào màn đêm! |  | cặp sư tử đực không bờm vùng Tsavo thân hình rắn rỏi bí ẩn dưới ánh trăng đêm, nét vẽ sổ tay thực địa safari hai chú sư tử đực không bờm trườn êm ru qua rặng gai boma trong đêm tối mịt mùng gần khu lều trại. |
| b03 | 00:20.6–00:30.6 (10.0s) | L181 | Suốt 9 tháng trời đằng đẵng, cặp sư tử đực không bờm kỳ lạ ấy đã gieo rắc nỗi sợ hãi tới mức hàng trăm công nhân bỏ chạy tán loạn, khiến cả công trình đường sắt chiến lược phải đình trệ hoàn toàn. | **9 THÁNG** · đình trệ đường sắt · R/380 · [0.5, 0.48] | Hàng loạt công nhân vội vã thu dọn hành lý lên toa tàu hơi nước rời khỏi công trường Tsavo giữa làn khói trắng mù mịt; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b04 | 00:30.6–00:42.0 (11.4s) | L182 | Trung tá John Henry Patterson — vị kỹ sư trưởng người Ireland trực tiếp chỉ huy công trình — đã mất hàng tháng trời đặt bẫy, thức trắng đêm trên giàn gỗ cao mới lần lượt hạ được cả hai con vào tháng 12 năm 1898. |  | Hình minh họa cổ điển kiểu nhật ký thế kỷ mười chín: kỹ sư Patterson cầm đèn bão quan sát dấu chân lớn in quanh lều trại; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b05 | 00:42.0–00:52.1 (10.1s) | L183 | Trong cuốn hồi ký nổi tiếng sau đó, ông ước tính cặp Bóng Ma Tsavo đã sát hại tới hơn 135 người — một con số kinh hoàng sau này được Hollywood chuyển thể thành bộ phim nổi tiếng Bóng Ma Trong Bóng Tối. |  | Cuốn sách hồi ký cũ bìa da ghi dòng chữ lịch sử đặt cạnh con số ước tính cũ 135 người đang chờ khoa học kiểm chứng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b06 | 00:52.1–01:01.2 (9.1s) | L184 | Thế nhưng hơn một thế kỷ sau, vào năm 2009, hai nhà khoa học Justin Yeakel và Bruce Patterson đã làm một cuộc điều tra pháp y sinh học đột phá đăng trên tạp chí PNAS! | **PNAS 2009** · pháp y đồng vị Tsavo · L/400 · [0.5, 0.48] | Phòng thí nghiệm bảo tàng Field Chicago với nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari và nhà khoa học đang cẩn thận phân tích mẫu lông và xương sọ của cặp sư tử Tsavo. |
| b07 | 01:01.2–01:13.0 (11.8s) | L185 | Họ lấy mẫu lông và collagen trong xương từ tiêu bản gốc của cặp sư tử Tsavo lưu giữ tại Bảo tàng Field ở Chicago để phân tích tỷ lệ đồng vị bền của carbon và nitơ — giống như đọc lại thực đơn nhật ký mấy tháng cuối đời của chúng! |  | Sơ đồ máy quang phổ đồng vị carbon và nitơ giải mã thành phần thức ăn lưu giữ trong từng sợi lông của cặp cặp sư tử đực không bờm vùng Tsavo thân hình rắn rỏi bí ẩn dưới ánh trăng đêm, nét vẽ sổ tay thực địa safari; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b08 | 01:13.0–01:23.7 (10.7s) | L186 | Kết quả khoa học gây bất ngờ lớn: số nạn nhân thực sự mà cặp sư tử Tsavo đã ăn vào khoảng 35 người — chỉ bằng khoảng một phần tư lời đồn trăm năm, trong đó một con ăn phần lớn hơn hẳn con còn lại! | **~35 NGƯỜI** · kết quả pháp y đồng vị · R/400 · [0.5, 0.48] | Biểu đồ so sánh con số truyền thuyết 135 bên trái và kết quả pháp y đồng vị 35 người chính xác hơn nhiều bên phải; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b09 | 01:23.7–01:31.0 (7.3s) | L187 | Và điều quan trọng hơn cả con số là lời giải cho bí ẩn hàng thế kỷ: tại sao hai chú sư tử hoang dã lại bỏ qua thú rừng để mạo hiểm săn con người suốt 9 tháng |  | Bản vẽ hộp sọ gốc của con sư tử Tsavo thứ nhất có kính lúp phóng to phần hàm dưới bên phải đang bị gãy răng nanh và ổ áp-xe sâu; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b10 | 01:31.0–01:40.4 (9.3s) | L188 | trời? Khi soi kỹ hộp sọ của con sư tử đầu đàn, các nhà khoa học rùng mình phát hiện chiếc răng nanh dưới bên phải của nó bị gãy sát gốc cùng một ổ áp-xe xương hàm sưng tấy cực kỳ đau đớn! |  | Minh họa vết tổn thương nặng trên xương hàm khiến chú cặp sư tử đực không bờm vùng Tsavo thân hình rắn rỏi bí ẩn dưới ánh trăng đêm, nét vẽ sổ tay thực địa safari không thể ngoạm cổ ngựa vằn hay trâu rừng giãy giụa mạnh. |
| b11 | 01:40.4–01:52.3 (11.9s) | L189 | Cùng đúng năm 1898 ấy, đại dịch tả trâu bò rinderpest quét qua Đông Phi đã xóa sổ hàng triệu con trâu và linh dương, đẩy cặp sư tử bị đau răng cùng đường phải chọn con mồi yếu mềm nhất gần nguồn nước là con người! |  | Bức tranh kết hợp ba mảnh ghép sự thật: dịch bệnh cạn kiệt con mồi, răng hàm áp-xe đau đớn và tuyến đường sắt đi ngang lãnh thổ Tsavo; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b12 | 01:52.3–02:02.3 (10.0s) | L190 | Nếu Tsavo là bóng tối đầy bi kịch giữa người và sư tử, thì câu chuyện có thật thứ hai cách đó 70 năm lại mở ra một điều kỳ diệu ấm áp khiến hàng trăm triệu người trên thế giới phải rơi nước mắt. |  | Trang sổ tay chuyển sang tông màu vàng mật ong ấm áp với hình ảnh chú chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari dễ thương ngồi bên khung cửa sổ phố London năm 1969. |
| b13 | 02:02.3–02:09.8 (7.5s) | L191 | Vào năm 1969, tại trung tâm thương mại xa hoa bậc nhất London là Harrods, nước Anh khi ấy vẫn chưa ban hành luật cấm bán thú hoang. | **NĂM 1969** · mua tại Harrods London · L/360 · [0.5, 0.48] | Mặt tiền trung tâm thương mại Harrods cổ kính tại London năm 1969 với người qua lại mặc áo choàng thu đông; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b14 | 02:09.8–02:17.9 (8.1s) | L192 | Tình cờ dạo qua khu trưng bày, hai chàng trai trẻ người Úc là John Rendall và Anthony Bourke sững sờ nhìn thấy một chú sư tử con bé nhỏ đang bị nhốt trong chiếc lồng chật |  | Hai chàng trai trẻ mặc áo khoác cổ điển đứng trước gian hàng thú cưng cổ kính London, ánh mắt đầy thương cảm nhìn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari nhỏ bé trong lồng. |
| b15 | 02:17.9–02:27.3 (9.4s) | L193 | hẹp. Động lòng trắc ẩn, họ quyết định mua chú bé về chăm sóc, đặt tên là Christian và nuôi ngay trong căn hộ nhỏ phía trên một cửa hàng nội thất cổ trên đường King's Road giữa lòng thủ đô London! |  | chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari Christian vui vẻ nô đùa giữa những chiếc ghế gỗ cổ điển và thảm len ấm áp bên hai người bạn trẻ ở London. |
| b16 | 02:27.3–02:37.5 (10.2s) | L194 | Chú sư tử nhỏ lớn nhanh như thổi, hiền lành như một chú mèo khổng lồ, thậm chí còn được phép chạy chơi trên bãi cỏ khu vườn nhà thờ địa phương và đi dạo trên ghế sau chiếc xe mui trần giữa phố London! |  | Chú sư tử choai Christian thò đầu qua cửa sổ xe cổ đón gió phố London, người đi đường mỉm cười vẫy tay thích thú; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b17 | 02:37.5–02:48.0 (10.5s) | L195 | Nhưng chỉ chưa đầy 1 năm sau, khi Christian đã nặng gần 80kg và chiếc lồng phố thị trở nên quá chật chội, John và Anthony hiểu rằng tình yêu thực sự không phải là giữ mãi chú bên mình mà là trả chú về với quê hương châu Phi. |  | Hai người bạn trẻ nhìn chú sư tử Christian đã cao lớn đứng bên khung cửa kính hướng mắt ra bầu trời rộng lớn; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b18 | 02:48.0–02:59.1 (11.1s) | L196 | Nhờ sự kết nối của hai diễn viên bộ phim Born Free, họ đã đưa Christian bay sang khu bảo tồn Kora ở Kenya để nhờ nhà bảo tồn huyền thoại George Adamson giúp chú học lại kỹ năng sống hoang dã và hòa nhập vào một bầy sư tử tự do. |  | Máy bay cánh quạt cổ chở lồng Christian đáp xuống đường băng đất đỏ Kenya, nơi ông George Adamson râu bạc đứng đón giữa thảo nguyên; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b19 | 02:59.1–03:10.4 (11.4s) | L197 | 1 năm sau ngày chia tay, vào năm 1971, John và Anthony quay lại Kenya để thăm cậu bé năm xưa — bất chấp lời cảnh báo rằng Christian nay đã trở thành thủ lĩnh một bầy sư tử hoang dã và có thể đã hoàn toàn quên họ. | **NĂM 1971** · màn đoàn tụ lịch sử · R/380 · [0.5, 0.48] | Hai chàng trai trẻ hồi hộp đứng trên bãi đá đất đỏ Kora gọi vang tên Christian về phía ngọn đồi xa dưới ánh nắng vàng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b20 | 03:10.4–03:23.3 (12.9s) | L198 | Từ trên sườn đồi cao, một chú sư tử đực trưởng thành bờm vàng óng tiến xuống từng bước thận trọng, dừng lại vài giây đánh hơi... rồi bất ngờ lao vọt tới, nhưng thay vì tấn công, Christian nhẹ nhàng ôm chầm lấy cổ hai người bạn cũ và dụi đầu hệt như chú mèo con năm |  | Khoảnh khắc xúc động nổi tiếng lịch sử: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Christian đứng bằng hai chân sau vòng hai bàn chân trước mềm mại ôm chặt vai hai chàng trai trong niềm vỡ òa. |
| b21 | 03:23.3–03:34.9 (11.6s) | L199 | nào! Thậm chí Christian còn dẫn cả hai cô bạn sư tử cái trong bầy mới của mình tới giới thiệu với hai người bạn cũ — một thước phim tư liệu quý giá chứng minh trí nhớ xã hội và tình cảm bền sâu đáng kinh ngạc của loài Sư Tử Châu Phi! |  | Christian điềm tĩnh đứng giữa hai người bạn loài người và hai nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari tò mò bước tới làm quen dưới bầu trời Kenya trong xanh. |
| b22 | 03:34.9–03:44.1 (9.2s) | L200 | Thế nhưng chỉ hơn bốn thập kỷ sau khoảnh khắc đẹp như cổ tích ấy, một vụ việc đau lòng vào tháng 7 năm 2015 lại một lần nữa khiến cả hành tinh phải bàng hoàng thức tỉnh. | **NĂM 2015** · bi kịch sư tử Cecil · L/400 · [0.5, 0.48] | Chân dung uy nghiêm đầy trầm tư của chú sư tử bờm đen huyền thoại Cecil tại vườn quốc gia Hwange Zimbabwe; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b23 | 03:44.1–03:54.9 (10.8s) | L201 | Tại vườn quốc gia Hwange ở Zimbabwe có một vị vua nổi tiếng khắp thế giới mang tên Cecil: 13 tuổi, sở hữu bộ bờm đen nhánh tuyệt đẹp và đeo vòng cổ định vị GPS thuộc dự án nghiên cứu lâu đời của Đại học Oxford. |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Cecil bờm đen sẫm đeo chiếc vòng cổ nghiên cứu nhỏ bước đi hiền hòa trên con đường đất vườn quốc gia Hwange. |
| b24 | 03:54.9–04:03.3 (8.4s) | L202 | Cecil vốn rất thân thiện với các xe nghiên cứu và là trụ cột cùng người anh em Jericho bảo vệ hàng chục sư tử cái cùng đàn con nhỏ của chúng khỏi các liên minh bên ngoài. |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Cecil và Jericho nằm cạnh nhau canh chừng đàn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari nhỏ chơi đùa phía sau dưới ánh nắng chiều Zimbabwe. |
| b25 | 04:03.3–04:14.7 (11.4s) | L203 | Vào một đêm tháng 7 năm 2015, Cecil bị một nhóm thợ săn chiến lợi phẩm dùng mồi nhử dụ bước ra khỏi ranh giới an toàn của vườn quốc gia rồi bị bắn trọng thương bằng cung tên trước khi bị kết liễu sau nhiều giờ đau đớn. |  | Ranh giới vườn quốc gia Hwange vẽ đường nét đứt trên bản đồ tối màu với chấm sáng GPS của Cecil bị kéo ra ngoài vùng bảo vệ; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b26 | 04:14.7–04:25.5 (10.9s) | L204 | Cái chết oan uổng của Cecil ngay lập tức châm ngòi cho làn sóng phẫn nộ chưa từng có trên toàn cầu, thúc đẩy hàng loạt hãng hàng không lớn cấm vận chuyển chiến lợi phẩm săn bắn và khiến nhiều quốc gia siết chặt luật nhập khẩu liên quan tới sư |  | Biểu tượng lá chắn bảo tồn màu xanh rực lên quanh hình bóng chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng kèm các mũi tên thay đổi chính sách bảo vệ động vật hoang dã trên thế giới. |
| b27 | 04:25.5–04:36.7 (11.2s) | L205 | tử! Và điều khiến các nhà sinh học rơi nước mắt xúc động nhất sau bi kịch ấy chính là chú sư tử Jericho — người đồng đội không hề có cùng huyết thống với Cecil nhưng đã ở lại chiến đấu bảo vệ trọn vẹn đàn con nhỏ của người bạn đã khuất! |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Jericho đứng vững vàng che chở phía trước đàn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari nhỏ của Cecil dưới bầu trời hoàng hôn ấm áp đầy nhân văn. |
| b28 | 04:36.7–04:46.0 (9.3s) | L206 | Ba câu chuyện có thật — Tsavo của sự đau đớn, Christian của tình bạn vượt giống loài và Cecil của lời cảnh tỉnh nhân loại — đều cùng chỉ về một câu hỏi lớn nhất của thế kỷ 20 mốt. |  | Ba tấm thẻ hồ sơ Tsavo, Christian và Cecil xếp cạnh nhau trên bàn sổ tay của nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari, cùng hướng mũi tên về một dấu hỏi lớn phía trước. |
| b29 | 04:46.0–04:58.1 (12.1s) | L207 | Liệu trong tương lai vài chục năm nữa, con cháu chúng ta có còn được nghe thấy tiếng gầm 114 dB vang vọng giữa thảo nguyên châu Phi nữa hay không? Hãy cùng bước vào Chương Tám — chương cuối cùng nhưng chứa đựng tia hy vọng rực sáng nhất! |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng nhìn ra đường chân trời thảo nguyên rạng sáng với những tia nắng hy vọng đầu tiên bắt đầu ló rạng. |

### scene08 · BẢO TỒN SƯ TỬ CHÂU PHI & PHÁT MINH LION LIGHTS CỦA CẬU BÉ 11 TUỔI · 275.5s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:07.6 (7.6s) | L208 | Nếu bạn nhìn lên tấm bản đồ phân bố của Sư Tử Châu Phi ngày hôm nay và so sánh với đúng một thế kỷ trước, một cảm giác xót xa sẽ ập tới ngay lập tức. |  | Bản đồ châu Phi đặt song song: bên trái một trăm năm trước phủ đầy sắc vàng đồng rực rỡ, bên phải ngày nay chỉ còn những đốm màu nhỏ bé rải rác; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b02 | 00:07.6–00:16.8 (9.1s) | L209 | Theo đánh giá mới nhất của Sách Đỏ Liên minh Bảo tồn Thiên nhiên Quốc tế IUCN năm 2024, loài Sư Tử Châu Phi đang nằm trong diện Sắp Nguy Cấp ở mức báo động đỏ! | **IUCN 2024** · báo động Sắp Nguy Cấp · L/360 · [0.5, 0.48] | Bảng thông số Sách Đỏ IUCN năm 2024 hiển thị biểu tượng cảnh báo Vulnerable màu cam đỏ đặt cạnh chân dung chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b03 | 00:16.8–00:26.5 (9.7s) | L210 | Từ con số ước tính khoảng 200.000 cá thể từng kiêu hãnh đi lại khắp lục địa đen vào thế kỷ trước, ngày nay toàn bộ quần thể sư tử hoang dã chỉ còn vỏn vẹn khoảng 20.000 đến 25.000 con! | **20-25 NGÀN** · sụt giảm gần 90% · R/380 · [0.5, 0.48] | Biểu đồ cột sụt giảm mạnh từ mốc 200.000 cá thể xưa xuống còn 20.000 đến 25.000 cá thể ngày nay vẽ sắc nét trên trang sổ tay; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b04 | 00:26.5–00:37.0 (10.5s) | L211 | Chúng đã hoàn toàn biến mất khỏi hơn 90% vùng phân bố lịch sử của mình — trong đó nhánh sư tử Tây Phi còn rơi vào tình trạng Cực Kỳ Nguy Cấp khi chỉ còn vài trăm cá thể trưởng thành sót lại ngoài tự nhiên. | **MẤT >90%** · vùng phân bố lịch sử · L/400 · [0.5, 0.48] | Bản đồ Tây Phi phóng đại với chỉ vài chấm nhỏ mong manh còn sót lại biểu thị nhánh Panthera leo leo cực kỳ nguy cấp; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b05 | 00:37.0–00:47.0 (10.0s) | L212 | Nguyên nhân của cuộc suy giảm khốc liệt ấy không chỉ đến từ săn trộm hay buôn bán xương thú trái phép, mà gốc rễ lớn nhất lại nằm ở sự thu hẹp môi trường sống và xung đột sinh kế hằng ngày giữa người dân với sư tử. |  | Sơ đồ vòng xoáy xung đột: đất nông nghiệp mở rộng lấn sát thảo nguyên khiến con mồi tự nhiên cạn dần và sư tử buộc phải tiến gần chuồng gia súc; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b06 | 00:47.0–00:58.1 (11.1s) | L213 | Khi các trang trại chăn nuôi bò cừu trải rộng sát ranh giới vườn quốc gia, sư tử đói đôi khi mò vào tấn công gia súc vào ban đêm — và người chăn nuôi để bảo vệ tài sản nuôi sống cả gia đình buộc phải dùng giáo hoặc bả độc trả đũa. |  | Cảnh đêm căng thẳng bên hàng rào gỗ chuồng bò gần thảo nguyên Kenya, phía xa lấp ló bóng dáng chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đang rình rập. |
| b07 | 00:58.1–01:07.7 (9.6s) | L214 | Bài toán nan giải ấy từng khiến biết bao chuyên gia bảo tồn quốc tế phải bó tay suốt hàng chục năm trời — cho đến khi một lời giải thiên tài lại đến từ một cậu bé chăn bò 11 tuổi người Maasai tại Kenya! | **11 TUỔI** · cậu bé Maasai tài trí · R/360 · [0.5, 0.48] | cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari cậu bé người Maasai mười một tuổi trong chiếc áo choàng sọc đỏ đứng giữa thảo nguyên Kitengela với đôi mắt sáng thông minh. |
| b08 | 01:07.7–01:18.1 (10.4s) | L215 | Cậu bé ấy tên là Richard Turere, sống ngay rìa phía Nam vườn quốc gia Nairobi tại vùng Kitengela, nơi từ năm 9 tuổi cậu đã đảm nhận trọng trách mỗi ngày chăn dắt và canh giữ đàn bò quý giá của cha mình. |  | cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari dẫn đàn bò gặm cỏ trên thảo nguyên vàng, phía xa hiện rõ ranh giới tự nhiên của vườn quốc gia Nairobi. |
| b09 | 01:18.1–01:28.6 (10.6s) | L216 | Suốt nhiều tháng trời, những chú Sư Tử Châu Phi từ trong vườn quốc gia liên tục lẻn vào chuồng lúc nửa đêm cắn chết từng con bò — tài sản lớn nhất của cả gia đình Richard — khiến cậu bé vô cùng đau lòng và mất ngủ. |  | cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari ngồi buồn bã bên chiếc hàng rào gỗ chuồng bò sau một đêm bị sư tử đột kích, quyết tâm tìm ra cách bảo vệ đàn bò. |
| b10 | 01:28.6–01:36.0 (7.3s) | L217 | Thay vì cầm giáo đi giết sư tử, Richard bắt đầu quan sát thật kỹ tập tính của chúng bằng con mắt tinh tường của một nhà khoa học bẩm sinh. |  | cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari lặng lẽ quan sát qua khe hàng rào vào ban đêm, ghi nhớ từng chuyển động của chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng trong bóng tối. |
| b11 | 01:36.0–01:48.1 (12.1s) | L218 | Cậu thử đốt lửa trại quanh chuồng nhưng lửa lại vô tình soi sáng giúp sư tử nhìn rõ đàn bò hơn; cậu dựng bù nhìn rơm nhưng sư tử quá thông minh, chỉ sau đúng hai đêm chúng nhận ra bù nhìn chẳng nhúc nhích nên cứ thế nhảy thẳng qua! |  | Tranh minh họa hai lần thử nghiệm thất bại hài hước: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng bình thản đi lướt qua con bù nhìn rơm đứng im bất động cạnh chuồng bò. |
| b12 | 01:48.1–01:59.9 (11.8s) | L219 | Rồi một đêm đi tuần cầm chiếc đèn pin nhỏ trên tay, Richard bỗng phát hiện một chi tiết vàng 10: mỗi khi ánh sáng đèn pin đung đưa di chuyển qua lại, lũ sư tử lập tức khựng lại và lặng lẽ bỏ đi vì tưởng có người đang thức canh gác! |  | cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari cầm đèn pin quét tia sáng qua lại dọc hàng rào, khiến bóng chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng bên ngoài giật mình quay đầu rút lui vào bụi cỏ. |
| b13 | 01:59.9–02:11.6 (11.6s) | L220 | Một ý tưởng thiên tài lóe sáng trong đầu cậu bé 11 tuổi chưa từng qua một trường lớp kỹ thuật điện nào: nếu không thể thức cả đêm cầm đèn đi tuần, tại sao không chế ra một hàng đèn tự biết nhấp nháy luân phiên như có người đang đi quanh chuồng?! |  | Bóng đèn ý tưởng sáng rực phía trên đầu cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari đang hào hứng vẽ sơ đồ mạch điện đơn giản lên nền đất đỏ. |
| b14 | 02:11.6–02:22.9 (11.3s) | L221 | Richard tận dụng bình ắc quy xe hơi cũ, một tấm pin năng lượng mặt trời nhỏ, bộ ngắt mạch đèn xi-nhan tháo từ chiếc xe máy hỏng cùng hàng loạt bóng đèn LED tái chế để tự tay đấu nối quanh hàng rào chuồng bò. |  | Bản vẽ kỹ thuật sổ tay mộc mạc nhưng cực kỳ rõ ràng của hệ thống Lion Lights: tấm pin mặt trời nối ắc quy, bộ chớp xi-nhan và vòng đèn LED quanh chuồng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b15 | 02:22.9–02:34.3 (11.4s) | L222 | Mỗi khi màn đêm buông xuống, dãy bóng đèn LED hướng ra ngoài thảo nguyên lập tức chớp tắt nối tiếp nhau theo vòng tròn, đánh lừa hoàn toàn thị giác của lũ sư tử rằng con người đang cầm đuốc đi tuần không ngừng nghỉ suốt đêm! |  | Chuồng bò nhà cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari rực sáng chuỗi đèn LED nhấp nháy nối đuôi nhau giữa đêm tối, khiến chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đứng từ xa ngơ ngác rồi bình yên bỏ đi. |
| b16 | 02:34.3–02:46.7 (12.4s) | L223 | Điều kỳ diệu xảy ra ngay lập tức: kể từ đêm đầu tiên bật hệ thống đèn mang tên Lion Lights ấy lên, gia đình Richard không còn mất thêm một con bò nào nữa — và cả bầy Sư Tử Châu Phi ngoài kia cũng hoàn toàn an toàn, chẳng hề bị thương lấy một sợi lông! |  | Cảnh bình minh yên bình: đàn bò khỏe mạnh bước ra khỏi chuồng bên cạnh cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari cười rạng rỡ, còn xa xa chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng cùng đàn chú Sư Tử Con bé nhỏ lông và |
| b17 | 02:46.7–03:00.3 (13.6s) | L224 | Tin vui chấn động từ Kenya: phát minh Lion Lights của cậu bé Richard Turere không chỉ đưa em bước lên sân khấu TED toàn cầu năm 2013, giành học bổng danh giá mà còn được nhân rộng tới hàng ngàn trang trại khắp châu Phi để người và sư tử cùng chung sống hòa bình! | **TED 2013** · Lion Lights nhân rộng · L/380 · [0.5, 0.48] | cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari tự tin đứng trên sân khấu thuyết trình TED năm 2013 giới thiệu mô hình chiếc đèn chớp Lion Lights trước hàng ngàn tràng pháo tay. |
| b18 | 03:00.3–03:11.5 (11.2s) | L225 | Câu chuyện của Richard Turere dạy cho chúng ta một chân lý tuyệt đẹp: bảo tồn Sư Tử Châu Phi không phải là cuộc chiến chọn người hay chọn thú, mà là dùng trí tuệ và lòng thấu hiểu để hai loài cùng có chỗ đứng dưới bầu trời chung. |  | cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari đứng cạnh nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari nhìn ra vùng thảo nguyên xanh rộng mở nơi ánh đèn nhỏ bảo vệ hòa bình cho cả hai phí |
| b19 | 03:11.5–03:20.9 (9.3s) | L226 | Nhìn lại toàn bộ hành trình dài chúng ta vừa đi qua hôm nay, từ liên minh 6 anh em Mapogo lẫy lừng ở Sabi Sand cho đến tổ tiên Sư Tử Hang và Sư Tử Mỹ thời băng hà nửa triệu năm trước. |  | Bức tranh ghép tổng kết phần đầu cuốn sổ tài liệu: liên minh nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari, Sư Tử Hang tiền sử và chú chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari lốm đốm trong hang đá kopje. |
| b20 | 03:20.9–03:32.3 (11.5s) | L227 | Từ vòng đời khốc liệt nơi 80% sư tử con không kịp trưởng thành, tiếng gầm 114 dB từ dây thanh quản vuông, cái giá nhiệt độ của chiếc bờm đen cho đến xã hội mẫu hệ gắn kết trọn đời và nghệ thuật săn đêm không trăng. |  | Bức tranh ghép tổng kết phần hai: sơ đồ dây thanh quản, bộ bờm đen Science 2002, sư tử trèo cây Ishasha và màn săn đêm không trăng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b21 | 03:32.3–03:45.0 (12.7s) | L228 | Và cuối cùng là những mảnh ghép lịch sử đầy cảm xúc giữa sư tử và loài người: cặp bóng ma Tsavo năm 1898, cái ôm đoàn tụ bất hủ của Christian, hồi chuông cảnh tỉnh từ Cecil và ánh sáng hy vọng Lion Lights của cậu bé người Maasai. |  | Bức tranh ghép tổng kết phần ba: tiêu bản Tsavo, cái ôm đoàn tụ Christian, chân dung Cecil và ánh đèn Lion Lights của cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari. |
| b22 | 03:45.0–03:56.1 (11.1s) | L229 | Sư Tử Châu Phi chưa bao giờ chỉ là một hình ảnh đẹp trên bìa sách hay một biệt danh Vua Muôn Loài nói cho oai — chúng là nhịp đập sống động nhất của cả hệ sinh thái thảo nguyên châu Phi suốt nửa triệu năm qua. |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng, nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari và đàn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari đứng hiên ngang trên  |
| b23 | 03:56.1–04:08.2 (12.0s) | L230 | Chừng nào tiếng gầm siêu trầm ấy còn vang lên dưới bầu trời sao châu Phi và chừng nào những ánh đèn trí tuệ như của Richard Turere còn tiếp tục thắp sáng, vương miện của Vua Thảo Nguyên chắc chắn sẽ còn tỏa sáng cho muôn đời sau! |  | Toàn cảnh hùng vĩ dưới bầu trời đêm đầy sao chuyển sang bình minh vàng rực, bóng chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng ngẩng cao đầu đầy kiêu hãnh. |
| b24 | 04:08.2–04:14.9 (6.7s) | L231 | Cảm ơn bạn rất nhiều vì đã đồng hành trọn vẹn cùng chúng mình trong tập Phim Tài Liệu Toàn Tập đầu tiên về Sư Tử Châu Phi hôm nay! |  | nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari mỉm cười khép lại cuốn sổ tay thực địa dày dặn mang bìa hình Sư Tử Châu Phi trên bàn gỗ cổ điển. |
| b25 | 04:14.9–04:26.8 (11.9s) | L232 | Trong toàn bộ những câu chuyện có thật vừa rồi — từ liên minh Mapogo, cặp bóng ma Tsavo, cái ôm của Christian cho đến cậu bé Richard Turere — khoảnh khắc nào khiến bạn ấn tượng sâu sắc nhất? Hãy để lại bình luận bên dưới để cùng trò chuyện nhé! |  | Bốn thẻ minh họa nhỏ Mapogo, Tsavo, Christian và Lion Lights xếp hình cánh quạt mời khán giả bình chọn; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả. |
| b26 | 04:26.8–04:35.5 (8.8s) | L233 | Và đừng quên nhấn đăng ký kênh cùng bình luận tên loài động vật mà bạn muốn chúng mình thực hiện tiếp trong Phim Tài Liệu Toàn Tập số hai — hẹn gặp lại bạn trong hành trình kỳ thú tiếp theo! |  | chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng vẫy nhẹ bàn chân thân thiện cạnh biểu tượng cuốn sách tài liệu số hai đang hé mở đầy bí ẩn cho tập kế tiếp. |

## 5. Phân cảnh Shorts — từng beat

Banner: **SƯ TỬ CHÂU PHI / BÍ MẬT BỜM ĐEN & LIÊN MINH MAPOGO** · giọng 53.0s + đệm 1.5s

| Beat | Bắt đầu | Ảnh | Lời thoại | Sticker |
|---|---|---|---|---|
| s01 | 00:00.0 | S01 | Bạn có biết tại sao sư tử đực bờm càng đen sẫm lại càng được sư tử cái mê mẩn, nhưng chính chiếc bờm ấy lại là bản án mùa hè khủng khiếp nhất?! |  |
| s02 | 00:06.6 | S02 | Năm 2002, hai nhà khoa học Peyton West và Craig Packer | **NĂM 2002** · thí nghiệm bờm đen · L/520 · [0.5, 0.48] |
| s03 | 00:09.9 | S08 | đã đặt những con sư tử giả với màu bờm khác nhau ngay giữa vườn quốc gia Serengeti! |  |
| s04 | 00:14.1 | S03 | Kết quả gây bất ngờ: bờm càng đen chứng tỏ nồng độ testosterone càng cao, sức chiến đấu càng khỏe và con cái sinh ra có tỷ lệ sống sót vượt |  |
| s05 | 00:20.6 | S04 | trội! Nhưng cái giá phải trả cực kỳ đắt đỏ: màu đen hấp thụ nhiệt mặt trời như mặc áo phao mùa hè giữa chảo lửa châu Phi, |  |
| s06 | 00:26.4 | S09 | làm thân nhiệt tăng vọt và giảm chất lượng tinh trùng! |  |
| s07 | 00:28.6 | S05 | Chưa hết đâu! Ngoài đời thực còn có liên minh 6 anh em sư tử Mapogo |  |
| s08 | 00:32.4 | S10 | từng thống trị cả vùng Sabi Sand suốt 6 năm liền và đổi luật chơi của cả thảo nguyên! |  |
| s09 | 00:36.6 | S11 | Chưa kể bí mật tiếng gầm 114 dB vang xa 8km, lý do chúng thích săn đêm không trăng, | **114 DB** · tiếng gầm vang xa 8km · R/520 · [0.5, 0.48] |
| s10 | 00:41.4 | S06 | và phát minh đèn chớp cứu cả đàn bò của cậu bé 11 tuổi! |  |
| s11 | 00:44.3 | S12 | Nhưng liệu giữa thế giới hiện đại chỉ còn hơn 20.000 cá thể, Vua Thảo Nguyên có giữ được vương miện của mình? |  |
| s12 | 00:49.4 | S07 | Hãy bấm vào video tài liệu toàn tập bên dưới để xem trọn hành trình! |  |

## 6. Prompt Gemini đầy đủ (nguyên văn đã gửi)

<details><summary>L01</summary>

```text
HÌNH L01 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi mặt trời đỏ ối vừa chạm đường chân trời của khu bảo tồn Sabi Sand ở Nam Phi vào một buổi chiều năm 2006, cả vùng đồng cỏ bỗng im bặt một cách lạ thường.". Bố cục: nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari xuất hiện ngược sáng trên đỉnh gò đất cao của thảo nguyên Sabi Sand dưới ánh hoàng hôn rực lửa, bóng đổ dài xuống đồng cỏ vàng.
```
</details>

<details><summary>L02</summary>

```text
HÌNH L02 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Những bầy linh dương ngừng gặm cỏ, đàn khỉ đầu chó leo vội lên ngọn cây keo cao nhất, còn các kiểm lâm viên lâu năm phải nín thở qua ống nhòm vì cảnh tượng chưa từng thấy trong đời.". Bố cục: nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari giơ ống nhòm đồng nhìn từ xa với vẻ kinh ngạc, phía xa là đàn linh dương và khỉ đầu chó vội vã tránh đường giữa bụi cỏ.
```
</details>

<details><summary>L03</summary>

```text
HÌNH L03 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Từ trong màn bụi vàng bước ra không phải một hay hai chú Sư Tử Châu Phi đực đơn độc, mà là 6 anh em vạm vỡ đi thành một hàng ngang lầm lũi đầy uy lực.". Bố cục: nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari sải bước đồng loạt qua màn bụi thảo nguyên màu vàng đồng, ánh mắt sắc lạnh đầy khí chất thống trị.
```
</details>

<details><summary>L04</summary>

```text
HÌNH L04 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong tự nhiên hoang dã, sư tử đực thường chỉ liên kết theo cặp đôi hoặc bộ ba để cùng nhau tranh giành lãnh thổ, bởi chia sẻ quyền lực và bạn tình chưa bao giờ là chuyện dễ dàng.". Bố cục: Sơ đồ so sánh kích cỡ liên minh sư tử đực ngoài tự nhiên: cặp hai con phổ biến bên trái và đội hình sáu con khổng lồ hiếm gặp bên phải; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L05</summary>

```text
HÌNH L05 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng 6 anh em này cùng lớn lên trong một gia tộc khét tiếng mang tên bầy Sparta, cùng chảy chung dòng nước màu chiến binh và cùng bị đẩy vào thế giới khắc nghiệt từ thuở thiếu niên.". Bố cục: chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari sáu chú sư tử con lốm đốm tinh nghịch chơi đùa cùng nhau quanh bãi đá kopje dưới sự che chở của nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari.
```
</details>

<details><summary>L06</summary>

```text
HÌNH L06 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đứng đầu nhóm không phải gã to xác nhất mà là Makulu, người anh cả có chiếc bờm sẫm dày, già hơn các em mình gần 2 năm và sở hữu sự điềm tĩnh của một vị tướng lão luyện.". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Makulu bờm đen dày đứng hiên ngang với phong thái điềm tĩnh như vị chỉ huy, đường nét mực nâu cổ điển tinh xảo.
```
</details>

<details><summary>L07</summary>

```text
HÌNH L07 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đi sát bên Makulu là năm người em khác mẹ gồm Pretty Boy, Kinky Tail, Rasta, Dreadlocks và kẻ nổi tiếng đáng sợ nhất trong lịch sử thảo nguyên hiện đại mang cái tên Mr T.". Bố cục: Bảng chân dung hồ sơ thực địa vẽ sáu khuôn mặt anh em Mapogo với đặc điểm bờm và vết sẹo riêng biệt theo kiểu sổ tay khám phá; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L08</summary>

```text
HÌNH L08 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mr T vốn sở hữu chiếc bờm mang phong cách cực kỳ bụi bặm và một tính khí nóng nảy tới mức ngay cả những con sư tử trưởng thành dày dạn kinh nghiệm cũng phải dè chừng mỗi khi chạm mặt.". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Mr T với bờm bờm xù xì ngang tàng và vết sẹo dài trên mũi, ánh mắt rực lửa đầy táo bạo.
```
</details>

<details><summary>L09</summary>

```text
HÌNH L09 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi bước vào Sabi Sand, 6 anh em nhà Sparta không đi xin xỏ một góc lãnh thổ nhỏ bé nào cả mà lập tức phát động chiến dịch thâu tóm toàn bộ miền đất trù phú nhất Nam Phi.". Bố cục: Bản đồ vùng Sabi Sand vẽ tay kiểu sổ tay thực địa với sáu mũi tên đỏ lan rộng đánh dấu vùng lãnh thổ đang bị thâu tóm; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L10</summary>

```text
HÌNH L10 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chỉ trong vòng hơn 1 năm đầu tiên, liên minh Mapogo đã lần lượt đánh bại hàng loạt chủ nhân cũ và quét sạch hơn 40 đối thủ cạnh tranh để vẽ lại hoàn toàn bản đồ quyền lực.". Bố cục: nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari dàn đội hình vây quanh một vùng lãnh thổ rộng lớn trên bản đồ thảo nguyên, những đường ranh giới cũ bị gạch xóa và vẽ lại.
```
</details>

<details><summary>L100</summary>

```text
HÌNH L100 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cấu trúc hình vuông kỳ lạ ấy cho phép dây thanh quản chịu được áp suất luồng khí cực lớn từ phổi mà không bị rách, đồng thời dễ dàng rung chậm ở tần số siêu trầm chỉ từ 40 đến 200Hz.". Bố cục: Sơ đồ luồng khí mũi tên xanh đi qua dây thanh quản hình vuông tạo thành biểu đồ tần số trầm 40Hz đến 200Hz đầy nội lực; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L101</summary>

```text
HÌNH L101 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cộng thêm chiếc xương móng mềm dẻo có thể kéo dài khoang cộng hưởng giống như ống loa kèn đồng cỡ lớn, Sư Tử Châu Phi chẳng cần tốn nhiều sức vẫn phát đi bản tuyên ngôn chủ quyền vang dội khắp vùng.". Bố cục: Hình minh họa cổ họng chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng vẽ ẩn chiếc loa kèn đồng cổ điển khuếch đại sóng âm trầm lan ra không gian.
```
</details>

<details><summary>L102</summary>

```text
HÌNH L102 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nói một cách dễ hiểu, sư tử không hề la hét bằng sức trâu, mà nó có sẵn một dàn loa siêu trầm hàng hiệu được tiến hóa lắp miễn phí ngay trong cổ họng từ lúc chào đời!". Bố cục: Tranh minh họa dí dỏm kiểu sổ tay: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đeo cặp kính râm nhỏ đứng cạnh biểu tượng loa subwoofer cổ điển rung nhẹ bụi cỏ xung quanh.
```
</details>

<details><summary>L103</summary>

```text
HÌNH L103 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và điều thú vị là tiếng gầm ấy không chỉ để dọa đối thủ: mỗi chú sư tử sở hữu một chất giọng trầm bổng riêng biệt giống như vân tay, giúp các thành viên trong bầy nhận ra nhau ngay giữa đêm tối mịt mùng.". Bố cục: Ba bóng sư tử ở ba góc thảo nguyên tối phát ra ba đường sóng âm hình dạng khác nhau để định vị đồng đội; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L104</summary>

```text
HÌNH L104 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Rời khỏi cổ họng xuống đến phần cổ và vai, chúng ta chạm mặt với biểu tượng nổi tiếng nhất của loài Sư Tử Châu Phi — chiếc bờm kiêu hãnh từng khiến bao thế hệ nhà sinh học phải đau đầu tranh cãi.". Bố cục: Cận cảnh chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng quay nghiêng khoe bộ bờm dày màu nâu đen óng ánh, từng sợi lông vẽ bằng nét mực nâu cổ điển tỉ mỉ.
```
</details>

<details><summary>L105</summary>

```text
HÌNH L105 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Suốt hơn một thế kỷ kể từ thời Charles Darwin, ai cũng tin rằng bờm sư tử chỉ có tác dụng làm chiếc áo giáp giảm chấn thương khi các con đực cắn vào cổ nhau trong những trận đấu giành lãnh thổ.". Bố cục: Bức vẽ kiểu ghi chép cổ điển mô tả hai chú sư tử đực giao chiến bảo vệ vùng cổ dưới bộ bờm rậm như tấm khiên; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L106</summary>

```text
HÌNH L106 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng công trình thực nghiệm lừng danh đăng trên tạp chí Science năm 2002 của Peyton West và Craig Packer lại hé lộ một bí mật táo bạo hơn nhiều!". Bố cục: Trang bìa nhật ký khoa học Science năm 2002 đặt cạnh mô hình sư tử giả có bờm thay đổi màu sắc của hai nhà nghiên cứu; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L107</summary>

```text
HÌNH L107 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hai nhà khoa học đã chơi một nước cờ cực kỳ sáng tạo ngay giữa vườn quốc gia Serengeti: họ dựng những con sư tử nhồi bông kích thước thật với bốn kiểu bờm khác nhau — dài, ngắn, vàng nhạt và đen sẫm — rồi phát tiếng gọi để quan sát phản ứng của sư tử hoang dã.". Bố cục: nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari ngồi trên xe địa hình safari quan sát từ xa bốn mô hình sư tử giả bờm dài ngắn vàng đen đặt giữa bãi cỏ Serengeti.
```
</details>

<details><summary>L108</summary>

```text
HÌNH L108 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Kết quả làm chấn động giới động vật học: gần 90% các nàng sư tử cái bước thẳng về phía mô hình bờm đen sẫm, còn những con sư tử đực lạ mặt lại dè chừng né xa mô hình bờm đen nhất!". Bố cục: nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari bước thẳng đầy thu hút về phía mô hình bờm đen, trong khi một chú sư tử đực lạ mặt rụt bước tránh xa phía bên kia.
```
</details>

<details><summary>L109</summary>

```text
HÌNH L109 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Phân tích dữ liệu thực địa kéo dài nhiều thập kỷ xác nhận sư tử bờm đen thường có nồng độ testosterone cao hơn, sức hồi phục vết thương nhanh hơn, ít bị thương nặng hơn và con cái của chúng sống sót cao hơn rõ rệt.". Bố cục: Bảng chỉ số sinh học so sánh bờm đen vượt trội ở ba tiêu chí: nội tiết tố nam, khả năng lành vết thương và tỷ lệ sống của đàn con; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L11</summary>

```text
HÌNH L11 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Diện tích vương quốc mà 6 anh em kiểm soát vào thời kỳ đỉnh cao lên tới 70.000 ha, rộng gấp nhiều lần lãnh thổ trung bình của một liên minh sư tử thông thường trên lục địa đen.". Bố cục: Biểu đồ so sánh diện tích lãnh thổ: ô nhỏ của liên minh thông thường cạnh mảng bản đồ khổng lồ màu vàng cam của đế chế Mapogo; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L110</summary>

```text
HÌNH L110 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vậy tại sao không phải chú sư tử đực nào cũng tiến hóa để sở hữu một chiếc bờm đen rậm rạp từ đầu đến chân cho oai phong và dễ có bạn đời?". Bố cục: Hình ảnh chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đứng dưới mặt trời thiêu đốt giữa trưa châu Phi, dấu chấm hỏi lớn đặt cạnh vệt hơi nóng bốc lên từ bộ bờm đen.
```
</details>

<details><summary>L111</summary>

```text
HÌNH L111 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bằng camera tầm nhiệt hồng ngoại chụp trực tiếp trên thảo nguyên, West và Packer đã phát hiện ra cái giá sinh học cực kỳ tàn nhẫn ẩn sau vẻ đẹp quyền lực kia.". Bố cục: Ảnh mô phỏng camera hồng ngoại vẽ theo phong cách sổ tay khoa học: bộ bờm đen của sư tử phát sáng màu đỏ cam rực vì hấp thụ nhiệt cực mạnh; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L112</summary>

```text
HÌNH L112 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Màu đen hấp thụ bức xạ mặt trời khủng khiếp, biến bộ bờm dày thành một chiếc áo khoác lông cừu mặc giữa trưa nắng 40°C, làm thân nhiệt sư tử đực bờm đen tăng cao hơn rõ rệt so với đồng loại bờm vàng.". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng nằm thở dốc dưới bóng râm cây keo cạnh biểu đồ nhiệt kế vọt đỏ, mồ hôi tưởng tượng nhỏ giọt hài hước.
```
</details>

<details><summary>L113</summary>

```text
HÌNH L113 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi cơ thể liên tục bị quá nhiệt, tinh hoàn sư tử đực sẽ sản sinh tỷ lệ tinh trùng dị dạng cao hơn, khả năng săn mồi ban ngày sụt giảm và chúng phải tiêu tốn nhiều nước hơn để làm mát.". Bố cục: Sơ đồ cán cân tiến hóa đặt giữa: một bên là sức hấp dẫn và uy quyền của bờm đen, bên kia là áp lực nhiệt và suy giảm sinh sản; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L114</summary>

```text
HÌNH L114 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đó chính là nguyên lý chấp nhận khuyết tật nổi tiếng trong tiến hóa: một chú sư tử bờm đen đang ngầm tuyên bố với cả thảo nguyên rằng mình khỏe tới mức mang theo cái lò sưởi trên cổ suốt mùa hè vẫn đủ sức đánh bại mọi đối thủ!". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng bờm đen khổng lồ mỉm cười tự tin dưới nắng chói chang như đang khoe chiếc áo choàng hoàng gia siêu nóng, bên cạnh là chú bờm vàng tròn mắt kinh ngạc.
```
</details>

<details><summary>L115</summary>

```text
HÌNH L115 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cũng vì luật cân bằng nhiệt độ ấy mà những chú sư tử sống ở vùng khí hậu cực nóng như Tsavo ở Kenya thường có bờm rất ngắn, thậm chí gần như trụi bờm hoàn toàn để tránh sốc nhiệt!". Bố cục: Bản đồ so sánh hai môi trường: sư tử vùng cao nguyên mát mẻ Ngorongoro bờm rậm rạp bên trái đối lập với cặp sư tử đực không bờm vùng Tsavo thân hình rắn rỏi bí ẩn dưới ánh trăng đêm, nét vẽ sổ tay thực địa safari không bờm vùng đất nóng Kenya bên phải.
```
</details>

<details><summary>L116</summary>

```text
HÌNH L116 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hừm, mặc bộ áo lông dày cộp này dưới trời nắng như đổ lửa mà vẫn phải giữ mặt lạnh cho oai thì cũng mệt lắm chứ đùa à! Thôi cho tôi xin phép đi ngủ đủ 20 tiếng một ngày để hồi pin nhé!". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng ngáp một cái thật to rồi nằm lăn kềnh bốn chân lên trời dưới tán cây keo đầy thư thái.
```
</details>

<details><summary>L117</summary>

```text
HÌNH L117 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và câu nói đùa vừa rồi lại là một sự thật khoa học trăm phần trăm: Sư Tử Châu Phi nổi tiếng là một trong những nhà vô địch ngủ nướng bậc nhất giới động vật có vú, dành từ 18 đến 20 tiếng mỗi ngày để nghỉ ngơi!". Bố cục: Đồng hồ tròn hai mươi bốn giờ minh họa mảng xanh dương lớn chiếm mười tám đến hai mươi tiếng ngủ nghỉ của sư tử, chỉ còn vài tiếng săn mồi và tuần tra; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L118</summary>

```text
HÌNH L118 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chúng không hề lười biếng đâu: vì sở hữu khối cơ bắp khổng lồ đốt cực nhiều năng lượng nhưng lại có rất ít tuyến mồ hôi, ngủ dưới bóng râm ban ngày là chiến lược tiết kiệm calo thiên tài để dồn sức bùng nổ vào ban đêm.". Bố cục: Sơ đồ năng lượng cơ thể chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng: cột pin đầy ắp khi nghỉ dưới bóng râm chuẩn bị cho cú bứt tốc ban đêm.
```
</details>

<details><summary>L119</summary>

```text
HÌNH L119 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Một khi đôi mắt vàng ấy bật chế độ săn mồi, toàn bộ cỗ máy giải phẫu của Sư Tử Châu Phi lập tức lộ nguyên hình đáng sợ.". Bố cục: Cận cảnh đôi mắt màu hổ phách sắc lẹm của nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari phóng to giữa bóng tối thảo nguyên, ánh nhìn khóa chặt mục tiêu.
```
</details>

<details><summary>L12</summary>

```text
HÌNH L12 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tám bầy sư tử cái hùng mạnh với hàng chục thợ săn thiện nghệ lần lượt quy phục dưới quyền bảo hộ của 6 anh em, biến Mapogo thành một đế chế thực sự không có đối thủ xứng tầm.". Bố cục: nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari nhiều nàng sư tử cái dẫn đầu các bầy đàn quy tụ quanh ngọn đồi đá nơi nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari đứng gác đầy uy nghi.
```
</details>

<details><summary>L120</summary>

```text
HÌNH L120 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong hàm răng của chúng có bốn chiếc răng nanh cong sắc dài từ bảy đến 8cm, đủ sức xuyên qua lớp da dày của ngựa vằn và kẹp chặt khí quản con mồi lớn chỉ trong vài giây.". Bố cục: Bản vẽ giải phẫu hộp sọ sư tử tỉ mỉ chỉ rõ bộ răng nanh dài 7 đến 8cm và nhóm răng hàm cắt thịt sắc như kéo thép; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L121</summary>

```text
HÌNH L121 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Lực cắn của sư tử tuy không đứng đầu họ mèo như báo đốm nhưng vẫn đạt mức cực mạnh, kết hợp cùng bộ vuốt sắc bén dài gần 4cm có thể thu gọn vào bao da như lưỡi dao bấm để luôn giữ độ sắc hoàn hảo.". Bố cục: Hình phóng đại bàn chân trước vạm vỡ của sư tử với cơ chế khớp gân thu gọn và bung móng vuốt sắc lẹm; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L122</summary>

```text
HÌNH L122 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trên bề mặt chiếc lưỡi màu hồng của sư tử phủ đầy hàng trăm gai sừng cứng hướng ngược về phía sau gọi là nhú gai, sắc nhám như giấy ráp giúp chúng lột sạch từng thớ thịt bám trên xương và chải sạch ký sinh trùng trên lông.". Bố cục: Kính lúp soi cận cảnh các gai sừng nhỏ li ti mọc ngược trên chiếc lưỡi sư tử như bàn chải thép thu nhỏ; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L123</summary>

```text
HÌNH L123 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ở cự ly ngắn, một nàng sư tử cái có thể bứt tốc lên đến gần 80 km/h và tung cú nhảy xa vượt quá 10 mét, nhưng trái tim nhỏ so với thân hình khiến chúng chỉ duy trì tốc độ tối đa trong vài giây ngắn ngủi.". Bố cục: nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari phóng hết tốc lực trên đồng cỏ với vệt gió sắc nét, ghi chú tốc độ tối đa 80 km/h ở quãng ngắn; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L124</summary>

```text
HÌNH L124 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Một chi tiết tuyệt đẹp nữa nằm ở đôi mắt: phía sau võng mạc sư tử có lớp màng phản chiếu ánh sáng gọi là tapetum lucidum, giúp thị lực ban đêm của chúng nhạy gấp sáu lần mắt người chúng ta!". Bố cục: Sơ đồ tia sáng đi qua mắt sư tử phản chiếu ngược lại từ lớp màng tapetum lucidum khiến đôi mắt phát sáng xanh vàng trong đêm; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L125</summary>

```text
HÌNH L125 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sở hữu tiếng gầm 114 dB, thị lực xuyên đêm, móng vuốt dao bấm và cú bứt tốc như tên bắn — nhưng tất cả những siêu vũ khí ấy vẫn chưa phải lý do khiến Sư Tử Châu Phi thống trị thảo nguyên.". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng và nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari đứng cạnh nhau dưới ánh chiều vàng, xung quanh là bốn biểu tượng giải phẫu đã giải mã.
```
</details>

<details><summary>L126</summary>

```text
HÌNH L126 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vũ khí mạnh nhất thực sự của chúng nằm ở một điều mà không một loài mèo lớn nào khác trên Trái Đất làm được: đó là xã hội mẫu hệ gắn kết trọn đời và những màn hợp tác đỉnh cao trong Chương Năm!". Bố cục: Đàn sư tử cái sáu con bước đi sát cánh cùng nhau trên trảng cỏ Serengeti dưới bầu trời mây cao vút.
```
</details>

<details><summary>L127</summary>

```text
HÌNH L127 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong số gần 40 loài thuộc họ nhà Mèo trên khắp hành tinh — từ hổ Siberia uy nghi, báo đốm Nam Mỹ cho đến báo tuyết vùng Himalaya — gần như tất cả đều chọn lối sống ẩn dật một mình.". Bố cục: Tranh so sánh chia đôi: phía trái là hổ, báo hoa mai và báo tuyết mỗi con đi một hướng riêng biệt, phía phải là đại gia đình Sư Tử Châu Phi quây quần bên nhau.
```
</details>

<details><summary>L128</summary>

```text
HÌNH L128 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Duy nhất chỉ có Sư Tử Châu Phi phá vỡ truyền thống hàng triệu năm ấy để xây dựng nên những đại gia đình đông đúc gọi là bầy đàn, thường gồm từ 10 đến 15 thành viên và đôi khi lên tới 30 con!". Bố cục: Toàn cảnh đại gia đình sư tử mười lăm thành viên nghỉ ngơi rải rác quanh một mỏm đá kopje dưới tán cây keo rộng lớn.
```
</details>

<details><summary>L129</summary>

```text
HÌNH L129 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tại sao sư tử lại cần sống bầy trong khi hổ sống một mình vẫn săn mồi cực kỳ thành công? Suốt nhiều thập kỷ, giới khoa học từng cho rằng lý do đơn giản là để dễ săn những con mồi khổng lồ như trâu rừng.". Bố cục: Sơ đồ đặt câu hỏi lớn phía trên hình ảnh ba nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari vây quanh một con trâu rừng vạm vỡ trên thảo nguyên.
```
</details>

<details><summary>L13</summary>

```text
HÌNH L13 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu ví thảo nguyên Sabi Sand lúc bấy giờ như một khu phố cổ yên bình thì sự xuất hiện của liên minh Mapogo giống hệt việc sáu võ sĩ hạng nặng cùng thuê chung một con hẻm rồi đổi luôn luật giao thông.". Bố cục: Tranh biếm họa nhẹ nhàng kiểu sổ tay: nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari đứng khoanh tay nghiêm nghị bên tấm biển gỗ thảo nguyên vẽ hình dấu chân sư tử, còn vài chú linh cẩu len lén đi vòng xa.
```
</details>

<details><summary>L130</summary>

```text
HÌNH L130 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng những phân tích thực địa dài hơi của giáo sư Craig Packer lại cho thấy săn mồi chỉ là một phần nhỏ, còn động lực sống còn thực sự lại nằm ở hai chữ: giữ đất và giữ con!". Bố cục: nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari chỉ vào hai nhánh chính trên bảng sơ đồ sổ tay thực địa: giữ nguồn nước tốt nhất và bảo vệ đàn con khỏi kẻ xâm nhập.
```
</details>

<details><summary>L131</summary>

```text
HÌNH L131 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Giữa vùng thảo nguyên mênh mông đầy biến động, những khu vực hội tụ đủ nguồn nước, bóng râm và điểm giao nhau của sông suối là bất động sản vàng mà bầy nào cũng muốn tranh giành.". Bố cục: Bản đồ sinh thái tô màu xanh ngọc ở vùng hợp lưu sông suối có cây keo và mỏm đá kopje, nơi các bầy sư tử tập trung sinh sống; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L132</summary>

```text
HÌNH L132 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Một nàng sư tử đơn độc không bao giờ giữ nổi mảnh đất vàng ấy trước một nhóm ba hay bốn nàng sư tử khác, và càng không thể một mình chống chọi đám sư tử đực ngoại lai hay bầy linh cẩu đông đảo.". Bố cục: Bốn nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari đứng sát cánh đẩy lùi một nhóm linh cẩu đốm đang tiến sát vùng ven sông.
```
</details>

<details><summary>L133</summary>

```text
HÌNH L133 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vì vậy, trái tim vĩnh cửu của mọi bầy Sư Tử Châu Phi không phải những ông vua bờm đen oai vệ mà chính là hội chị em sư tử cái có chung huyết thống từ bà, mẹ, dì cho đến con gái và cháu gái.". Bố cục: Sơ đồ gia phả mẫu hệ hình vòng tròn vàng gắn kết nhiều thế hệ nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari và chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari ở trung tâm vương quốc.
```
</details>

<details><summary>L134</summary>

```text
HÌNH L134 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các ông vua sư tử đực có thể đến rồi đi sau vài 3 năm ngắn ngủi, nhưng hội chị em sư tử cái có thể gắn bó với nhau và truyền lại vùng lãnh thổ qua hàng chục năm liền không đổi chủ.". Bố cục: Hình minh họa biểu tượng dòng chảy thời gian: những bóng sư tử đực phía trên thay đổi liên tục, còn nền móng gia đình nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari bên dưới vẫn vững bền.
```
</details>

<details><summary>L135</summary>

```text
HÌNH L135 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mỗi buổi chiều trước khi đi săn, chúng thực hiện nghi thức chào hỏi cực kỳ thân mật là cọ mạnh trán và má vào nhau kèm tiếng rên trầm khe khẽ để chia sẻ mùi hương chung của cả gia tộc.". Bố cục: Hai nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari nhắm mắt âu yếm cọ đầu vào nhau đầy tình cảm dưới ánh nắng chiều vàng ấm áp.
```
</details>

<details><summary>L136</summary>

```text
HÌNH L136 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và nhắc tới bầy sư tử, chắc hẳn bạn từng nghe câu chuyện trào phúng quen thuộc rằng sư tử cái đi làm còng lưng còn mấy ông sư tử đực chỉ biết nằm phơi bụng chờ ăn sẵn đúng không?". Bố cục: Tranh biếm họa duyên dáng: nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari đeo túi đi săn về mồ hôi nhễ nhại còn chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng nằm gối đầu trên phiến đá quạt mát ngáp dài.
```
</details>

<details><summary>L137</summary>

```text
HÌNH L137 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan vội oan ức cho các ông vua thảo nguyên nhé! Thực tế khoa học chứng minh sư tử cái đúng là đảm nhiệm từ 85-90% các chuyến săn mồi hằng ngày, nhưng sư tử đực hoàn toàn không hề ăn bám đâu!". Bố cục: Biểu đồ phân công lao động rõ nét: bên trái nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari săn 85-90% mồi thường ngày, bên phải chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đảm nhận tuần tra biên giới và hạ mồi khổng lồ.
```
</details>

<details><summary>L138</summary>

```text
HÌNH L138 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Này các cậu phóng viên ghi rõ vào sổ nhé: mấy anh chàng bờm đen kia đừng hòng bị chê là lười! Đêm qua không có anh ấy ra mặt đuổi cổ đám linh cẩu và cản liên minh hàng xóm thì cả đàn con nhà này đã gặp đại họa rồi!". Bố cục: nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari đầu đàn chống chân trước đầy uy nghiêm chỉ về phía chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đang đứng gác trên đỉnh đồi xa.
```
</details>

<details><summary>L139</summary>

```text
HÌNH L139 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đúng như lời nữ thủ lĩnh vừa nói, nhiệm vụ sống còn của sư tử đực là tuần tra hàng chục cây số đường biên giới mỗi đêm, đánh dấu lãnh thổ bằng tiếng gầm và nước tiểu, đồng thời sẵn sàng liều mạng quyết đấu với mọi kẻ xâm lược.". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng bước đi hiên ngang dọc ranh giới thảo nguyên trong ánh trăng mờ, phía xa là đường vạch chủ quyền phát sáng vàng nhẹ.
```
</details>

<details><summary>L14</summary>

```text
HÌNH L14 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mỗi đêm buông xuống, thay vì chỉ một giọng trầm đơn lẻ, cả 6 anh em cùng cất tiếng gầm đồng thanh tạo nên một bức tường âm thanh rung chuyển mặt đất khiến mọi kẻ xâm nhập phải quay đầu ngay lập tức.". Bố cục: nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari ngửa cổ gầm vang dưới bầu trời đầy sao, các vòng sóng âm lớn màu vàng đồng lan tỏa khắp đồng cỏ Sabi Sand.
```
</details>

<details><summary>L140</summary>

```text
HÌNH L140 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa dừng lại ở đó, khi mục tiêu là những quái thú siêu nặng như trâu rừng châu Phi trưởng thành nặng gần một tấn hay hươu cao cổ cao năm mét, chính sức nặng cơ bắp của sư tử đực mới là đòn kết liễu quyết định!". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng phối hợp cùng hai nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari ghìm chặt một chú trâu rừng khổng lồ giữa làn bụi đất tung mù.
```
</details>

<details><summary>L141</summary>

```text
HÌNH L141 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hơn nữa, nghiên cứu gắn vòng cổ vệ tinh tại Nam Phi còn phát hiện sư tử đực hoàn toàn tự săn mồi cực giỏi trong các bụi rậm rạp, nơi chiếc bờm nặng không cản trở nhiều bằng đồng cỏ trống trải — chỉ là chúng làm điều đó kín đáo vào ban đêm nên máy quay du khách ít thấy mà thôi!". Bố cục: Bản đồ tín hiệu chấm sáng GPS đêm cho thấy chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng âm thầm phục kích con mồi trong vùng bụi cây rậm rạp kín đáo.
```
</details>

<details><summary>L142</summary>

```text
HÌNH L142 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sư tử vốn là loài săn mồi trên mặt đất nặng nề đến mức hầu hết mọi người đều đinh ninh chúng không hề biết leo trèo như báo hoa mai.". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đứng dưới gốc cây sung cổ thụ ngoái cổ nhìn lên tán lá cao vút với vẻ suy tư thú vị.
```
</details>

<details><summary>L143</summary>

```text
HÌNH L143 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng nếu bạn đặt chân tới vùng Ishasha thuộc vườn quốc gia Queen Elizabeth ở Uganda hay khu vực hồ Manyara ở Tanzania, bạn sẽ phải dụi mắt ba lần trước một cảnh tượng tưởng chừng phi lý!". Bố cục: Bản đồ vùng Đông Phi đánh dấu nổi bật hai tọa độ đặc biệt là Ishasha Uganda và hồ Manyara Tanzania; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L144</summary>

```text
HÌNH L144 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trên những cành cây sung cổ thụ và cây keo cao cách mặt đất từ bốn đến sáu mét, cả một bầy Sư Tử Châu Phi nặng hàng trăm cân đang vắt vẻo buông thõng bốn chân ngủ trưa ngon lành như những chú mèo khổng lồ!". Bố cục: Cảnh minh họa tuyệt đẹp kiểu sổ tay safari: ba bốn chú nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari và chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng nằm vắt vẻo thư thái trên tán cành to của cây sung cổ thụ, bốn chân buông thõng đung đưa.
```
</details>

<details><summary>L145</summary>

```text
HÌNH L145 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các nhà sinh thái học đã tìm ra hai lời giải thích vô cùng hợp lý cho biệt tài lạ đời này: thứ nhất, ở những vùng đầm lầy nóng ẩm đó, mặt đất đầy ruồi tsetse hút nước màu cực kỳ khó chịu nên leo lên cao giúp sư tử thoát khỏi đám côn trùng phiền toái.". Bố cục: Hình phóng đại những con ruồi tsetse vo ve sát mặt cỏ bên dưới, còn trên cành cao nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari nằm hưởng làn gió mát trong lành có mũi tên gió xanh dịu.
```
</details>

<details><summary>L146</summary>

```text
HÌNH L146 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thứ hai, tán cây cao đón gió mát hơn mặt đất vài độ C, đồng thời biến thành đài quan sát lý tưởng giúp cả bầy dễ dàng nhìn thấy đàn linh dương Uganda đang gặm cỏ từ xa hàng cây số!". Bố cục: Góc nhìn từ tán cây nhìn xuống toàn cảnh đồng cỏ rộng lớn với đàn linh dương nhỏ xíu đi qua bên dưới; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L147</summary>

```text
HÌNH L147 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đáng kinh ngạc hơn nữa là tập tính trèo cây ấy không hề được mã hóa cứng trong gen, mà nó là một nét văn hóa địa phương được mẹ truyền cho con qua từng thế hệ bằng cách quan sát và bắt chước!". Bố cục: nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari leo lên thân cây nghiêng ngoái đầu chờ chú chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari nhỏ bé đang hì hục bám móng tập trèo theo phía sau.
```
</details>

<details><summary>L148</summary>

```text
HÌNH L148 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bầy đàn đoàn kết, phân công chặt chẽ và thậm chí biết sáng tạo cả văn hóa thích nghi môi trường — nhưng màn trình diễn đỉnh cao nhất của Sư Tử Châu Phi vẫn chỉ thực sự bắt đầu khi mặt trời khuất bóng.". Bố cục: Mặt trời đỏ lặn dần sau rặng cây keo, cả bầy sư tử từ trên cành cây và bãi đá lần lượt đứng dậy duỗi lưng chuẩn bị cho đêm săn.
```
</details>

<details><summary>L149</summary>

```text
HÌNH L149 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy mở Chương Sáu để khám phá bí mật săn đêm không trăng do giới khoa học chứng minh và những trận huyết chiến không khoan nhượng với các đối thủ sừng sỏ nhất lục địa đen!". Bố cục: nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari xoay trang sổ tay chuyển sang nền mực chàm đêm tối có vẽ vầng trăng khuyết và bóng sư tử đang rình mồi.
```
</details>

<details><summary>L15</summary>

```text
HÌNH L15 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ta đã theo dõi thảo nguyên này suốt bốn chục mùa khô rồi, chưa từng thấy một nhóm anh em nào lại biết cách bọc hậu và phối hợp ăn ý như một đội quân thực thụ đến thế đâu!". Bố cục: nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari già dặn ngồi cạnh bếp lửa trại, tay cầm cuốn sổ da cũ kể lại truyền thuyết Mapogo với ánh mắt đầy hồi tưởng.
```
</details>

<details><summary>L150</summary>

```text
HÌNH L150 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu bạn đang đi cắm trại giữa thảo nguyên Đông Phi và nhìn lên bầu trời đêm thấy vầng trăng tròn vành vạnh sáng rực như chiếc đèn pha, hãy thở phào nhẹ nhõm một chút.". Bố cục: Cắm trại safari nhỏ dưới bầu trời trăng tròn sáng tỏ giữa thảo nguyên yên bình, ánh sáng bạc phủ khắp bãi cỏ; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L151</summary>

```text
HÌNH L151 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngược lại, đêm nguy hiểm nhất khi đối mặt với Sư Tử Châu Phi lại chính là những đêm không trăng tối đen như mực — khi bàn tay đưa ra trước mặt cũng chẳng nhìn rõ năm ngón!". Bố cục: Khung cảnh thảo nguyên tối sẫm đêm không trăng, duy nhất hai cặp mắt vàng phát sáng sắc lẹm của nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari hiện lên từ bụi cỏ.
```
</details>

<details><summary>L152</summary>

```text
HÌNH L152 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sự thật rợn người này đã được chứng minh bằng dữ liệu thực địa khổng lồ trong công trình năm 2011 trên tạp chí PLoS ONE của giáo sư Craig Packer và các cộng sự tại Tanzania.". Bố cục: Cuốn nhật ký nghiên cứu PLoS ONE năm 2011 đặt cạnh lịch chu kỳ mặt trăng và đồ thị tần suất đi săn của sư tử; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L153</summary>

```text
HÌNH L153 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Phân tích hàng trăm cuộc đi săn của đàn sư tử Serengeti suốt nhiều năm kết hợp hồ sơ các vụ sư tử tấn công tại vùng nông thôn Tanzania, nhóm nghiên cứu phát hiện độ đầy của mặt trăng ảnh hưởng trực tiếp tới cái bụng của Vua Thảo Nguyên!". Bố cục: Biểu đồ đường đối nghịch rõ nét: khi độ sáng mặt trăng tăng lên đỉnh, tỷ lệ săn thành công của sư tử tụt dốc mạnh; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L154</summary>

```text
HÌNH L154 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong những đêm trăng tròn sáng rõ, linh dương đầu bò, ngựa vằn và trâu rừng có thể phát hiện bóng sư tử tiếp cận từ xa để kịp thời bỏ chạy, khiến nhiều đàn sư tử rơi vào cảnh nhịn đói suốt nhiều đêm liền.". Bố cục: Đàn ngựa vằn cảnh giác quay đầu chạy vọt đi dưới ánh trăng tròn sáng rực, để lại nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari đứng nhìn đầy tiếc nuối trong bụi cỏ.
```
</details>

<details><summary>L155</summary>

```text
HÌNH L155 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngược lại, vào những đêm không trăng tối mịt, thị lực ban đêm nhạy gấp sáu lần của sư tử biến bóng tối thành tấm áo tàng hình tuyệt đối, giúp chúng dễ dàng áp sát sát rạt con mồi trước khi tung đòn quyết định!". Bố cục: nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari bò thấp sát mặt đất như bóng ma trong đêm tối, tiến sát chỉ còn cách con mồi vài mét mà đối thủ hoàn toàn không hay biết.
```
</details>

<details><summary>L156</summary>

```text
HÌNH L156 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí công trình của Packer còn phát hiện một quy luật khiến người dân địa phương giật mình: các vụ sư tử tấn công con người tại Tanzania tăng vọt đúng vào giai đoạn vài ngày ngay sau đêm trăng tròn!". Bố cục: Lịch trăng vẽ tay chỉ rõ giai đoạn trăng khuyết đầu tháng sau đêm rằm: ánh trăng mọc muộn tạo khoảng tối đầu đêm khiến sư tử đói lao đi săn sớm; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L157</summary>

```text
HÌNH L157 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Lý do cực kỳ logic về mặt sinh học: sau nhiều đêm trăng sáng không bắt nổi con mồi hoang dã nên bụng đói cồn cào, đúng lúc trăng bắt đầu mọc muộn để lại vài tiếng đầu tối đen khi người dân vẫn còn đi lại ngoài trời, sư tử lập tức chớp thời cơ!". Bố cục: Sơ đồ giải thích chuỗi nguyên nhân rõ ràng: trăng sáng gây đói kéo dài cộng với khoảng tối đầu đêm dẫn đến rủi ro xung đột tăng vọt; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L158</summary>

```text
HÌNH L158 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi bước vào một cuộc săn tập thể điển hình, hội chị em sư tử cái không hề lao bừa vào con mồi mà triển khai một đội hình chiến thuật tinh vi như bàn cờ thế giới tự nhiên.". Bố cục: Bản đồ chiến thuật nhìn từ trên cao vẽ kiểu sổ tay thực địa với các mũi tên vàng mô phỏng đội hình săn cánh cung của bầy sư tử cái; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L159</summary>

```text
HÌNH L159 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thường thì hai đến ba nàng sư tử nhanh nhẹn nhất sẽ âm thầm vòng rộng sang hai bên tạo thành hai gọng kìm bên cánh, tận dụng chiều gió để mùi cơ thể không bay về phía đàn linh dương.". Bố cục: Hai nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari tách ra hai cánh trái phải cúi rạp thân người luồn qua đám cỏ cao ngược chiều gió.
```
</details>

<details><summary>L16</summary>

```text
HÌNH L16 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng lịch sử của mọi đế chế vĩ đại, từ loài người cho tới loài Sư Tử Châu Phi, đều ẩn chứa một quy luật tàn nhẫn rằng kẻ thù nguy hiểm nhất đôi khi lại sinh ra từ chính bên trong nội bộ.". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đứng một mình trên tảng đá chia đôi ánh sáng và bóng tối, báo hiệu rạn nứt sắp xảy ra trong vương quốc.
```
</details>

<details><summary>L160</summary>

```text
HÌNH L160 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong khi đó, những nàng sư tử to khỏe và giàu kinh nghiệm nhất ẩn mình bất động ở trung tâm giống như một bức tường mai phục kiên nhẫn chờ hiệu lệnh.". Bố cục: Một nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari vạm vỡ nép sát sau ụ mối ở vị trí trung tâm, cơ chân sau căng cứng như dây cung đã kéo hết cỡ.
```
</details>

<details><summary>L161</summary>

```text
HÌNH L161 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đúng khoảnh khắc cánh trái bất ngờ lộ diện khiến con mồi hoảng loạn quay đầu chạy ngược lại, chúng tự đâm thẳng vào vòng tay đã giăng sẵn của đội mai phục giữa trung tâm!". Bố cục: Cảnh bứt tốc kịch tính: cánh trái dồn chú ngựa vằn chạy thẳng vào tầm vồ của nhóm nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari ẩn nấp ở chính giữa bụi cỏ.
```
</details>

<details><summary>L162</summary>

```text
HÌNH L162 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ phối hợp nhịp nhàng như vậy, tỷ lệ săn thành công của sư tử nhảy vọt từ mức chỉ khoảng 17-19% khi đi một mình lên khoảng 30% khi săn theo nhóm!". Bố cục: Biểu đồ hai cột so sánh hiệu suất đi săn: đơn lẻ dưới 20% bên trái và săn nhóm bầy đàn nhảy vọt lên khoảng 30% bên phải; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L163</summary>

```text
HÌNH L163 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Dù vậy, con số 30% ấy cũng nói lên một sự thật phũ phàng: cứ 10 lần dốc sức lao đi săn thì đến bảy lần Vua Thảo Nguyên phải ngậm ngùi trắng tay quay về!". Bố cục: nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari ngồi thở dốc giữa đồng cỏ nhìn theo đám bụi mù của đàn linh dương vừa chạy thoát, vẻ mặt đầy kiên nhẫn.
```
</details>

<details><summary>L164</summary>

```text
HÌNH L164 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế giới hoang dã rõ ràng chẳng dễ sống như trong phim hoạt hình chút nào: không hề có chuyện chỉ cần gầm một tiếng là đồ ăn tự xếp hàng dâng tới tận miệng đâu!". Bố cục: Tranh vui kiểu sổ tay: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng ngồi gãi đầu bên chiếc đĩa gỗ trống không trong khi xa xa đàn linh dương vừa chạy vừa ngoái lại lè lưỡi trêu chọc.
```
</details>

<details><summary>L165</summary>

```text
HÌNH L165 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không chỉ chật vật kiếm ăn, Sư Tử Châu Phi còn phải thường xuyên đối mặt với những kẻ thù truyền kiếp đủ sức lấy mạng cả vị vua nặng hai tạ chỉ sau một sai lầm nhỏ.". Bố cục: Bức tranh ghép bốn đối thủ sừng sỏ nhất của sư tử vẽ bằng nét mực sắc: trâu rừng, linh cẩu đốm, cá sấu sông Nile và voi châu Phi; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L166</summary>

```text
HÌNH L166 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đối thủ nguy hiểm hàng đầu chính là trâu rừng châu Phi — những cỗ xe tăng nặng 700-800kg với cặp sừng cứng như thép đúc tạo thành chiếc mũ bảo hiểm kiên cố trên đỉnh trán.". Bố cục: Cận cảnh chú trâu rừng châu Phi vạm vỡ cúi thấp cặp sừng đồ sộ, bụi đất tung lên từ bốn vó nặng nề đầy uy hiếp; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L167</summary>

```text
HÌNH L167 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Một chú trâu rừng bị cô lập có thể trở thành bữa tiệc thịnh soạn nuôi sống cả bầy sư tử suốt ba ngày, nhưng nếu cả đàn trâu quay lại phản công giải cứu đồng loại thì cục diện đảo ngược trong chớp mắt!". Bố cục: Đàn trâu rừng hàng chục con xếp thành hàng rào sừng đồng loạt lao tới phản công, buộc chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng và nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari phải vội vã nhảy lên thân cây tránh đòn.
```
</details>

<details><summary>L168</summary>

```text
HÌNH L168 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Kẻ thù truyền kiếp thứ hai nổi tiếng khắp màn ảnh là linh cẩu đốm — nhưng bạn hãy chuẩn bị tinh thần nghe một cú lật kèo khoa học đảo ngược hoàn toàn bộ phim Vua Sư Tử tuổi thơ!". Bố cục: Cảnh đối đầu căng thẳng giữa nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari và một bầy linh cẩu đốm trong ánh trăng xanh lạnh giữa thảo nguyên.
```
</details>

<details><summary>L169</summary>

```text
HÌNH L169 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Suốt hàng chục năm, ai cũng tưởng linh cẩu chỉ là lũ hèn nhát chuyên ăn xác thối và rình cướp mồi của sư tử, nhưng thực tế nghiên cứu tại Serengeti và Ngorongoro lại chứng minh điều hoàn toàn ngược lại!". Bố cục: Sơ đồ cán cân sự thật: linh cẩu đốm tự săn tới hơn 70% thức ăn của chúng và thường xuyên bị sư tử đánh hơi chạy tới cướp trắng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L17</summary>

```text
HÌNH L17 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Suốt 6 năm liền từ 2006 đến 2012, vùng đất rộng 70.000 ha kia dần trở nên quá rộng lớn để cả 6 anh em có thể đi tuần cùng nhau.". Bố cục: Đồng hồ cát và bản đồ Sabi Sand tách làm hai nửa Tây và Đông với dấu chấm vị trí các anh em ngày càng xa nhau; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L170</summary>

```text
HÌNH L170 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Linh cẩu đốm là những thợ săn đường dài siêu hạng với lực cắn nghiền nát cả xương ống, tự săn phần lớn khẩu phần của mình — và chính sư tử mới là bên thường xuyên chạy tới cướp thịt từ miệng linh cẩu nhiều hơn!". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng oai vệ gầm vang xua đuổi nhóm linh cẩu đốm để chiếm lấy con mồi mà đàn linh cẩu vừa mất công hạ gục.
```
</details>

<details><summary>L171</summary>

```text
HÌNH L171 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tuy nhiên, cuộc chiến giữa sư tử và linh cẩu thực chất là cuộc chiến quân số sòng phẳng: khi số lượng linh cẩu áp đảo gấp bốn lần trở lên, chúng lập tức hợp vây đòi lại con mồi, trừ khi một chú sư tử đực trưởng thành xuất hiện!". Bố cục: Nhóm tám con linh cẩu đốm bao vây hai nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari, nhưng tất cả lập tức dừng khựng lại khi bóng dáng khổng lồ của chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng tiến tới từ phía sau.
```
</details>

<details><summary>L172</summary>

```text
HÌNH L172 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các nhà khoa học thậm chí ghi nhận sư tử đực mang mối thâm thù bản năng cực lớn với linh cẩu đầu đàn và sẵn sàng lao tới tiêu diệt chúng không phải để ăn thịt mà đơn thuần để loại trừ đối thủ cạnh tranh trong lãnh thổ.". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng ánh mắt rực lửa đuổi gắt theo con linh cẩu cái đầu đàn băng qua trảng cỏ đêm; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L173</summary>

```text
HÌNH L173 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bên bờ sông thì lại là vương quốc của cá sấu sông Nile dài năm mét: trên cạn sư tử có thể dằn mặt cá sấu, nhưng chỉ cần sơ sẩy bước xuống mép nước sâu một bước là cú xoay tử thần có thể kéo cả con sư tử trưởng thành xuống đáy!". Bố cục: nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari cúi uống nước ven bờ sông đục ngầu, ngay sát mặt nước nổi lên đôi mắt và sống lưng gai góc của cá sấu sông Nile rình rập.
```
</details>

<details><summary>L174</summary>

```text
HÌNH L174 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Còn trước những gã khổng lồ thực sự như voi châu Phi trưởng thành nặng sáu tấn hay hà mã hung dữ nặng ba tấn, ngay cả những liên minh sư tử hùng mạnh nhất cũng biết điều nhường đường từ xa.". Bố cục: nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari chủ động bước tránh sang một bên khi một chú voi đực châu Phi vĩ đại giương rộng đôi tai đi ngang qua lối mòn.
```
</details>

<details><summary>L175</summary>

```text
HÌNH L175 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí ngay cả một sinh vật bé xíu như nhím châu Phi với bộ lông gai sắc nhọn dài 30cm cũng có thể khiến một chú sư tử trẻ thiếu kinh nghiệm bị nhiễm trùng nặng nếu quá liều lĩnh vồ vào mặt!". Bố cục: Chú sư tử trẻ tò mò giật nảy mình lùi lại khi con nhím châu Phi xù bung bộ lông gai trắng đen sắc như giáo mác; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L176</summary>

```text
HÌNH L176 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Qua hàng triệu năm, Sư Tử Châu Phi đã vượt qua mọi đối thủ tự nhiên trên thảo nguyên — từ trâu rừng, linh cẩu cho đến cá sấu khổng lồ.". Bố cục: Bóng chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đứng sừng sững giữa vòng tròn biểu tượng các loài thú lớn châu Phi như vị thủ lĩnh bất khuất.
```
</details>

<details><summary>L177</summary>

```text
HÌNH L177 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng khi bước sang kỷ nguyên hiện đại và chạm mặt một loài linh trưởng hai chân biết chế tạo đường sắt, súng trường và cả lòng trắc ẩn sâu sắc, số phận của Vua Thảo Nguyên rẽ sang những ngã rẽ kịch tính chưa từng có!". Bố cục: Dấu chân chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng in sát cạnh dấu giày bốt của nhà thám hiểm trên nền đất đỏ châu Phi.
```
</details>

<details><summary>L178</summary>

```text
HÌNH L178 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy mở Chương Bảy để lắng nghe ba câu chuyện có thật từng làm chấn động cả thế giới về mối duyên kỳ lạ giữa Sư Tử Châu Phi và con người: cặp bóng ma Tsavo, chú sư tử Christian và bi kịch Cecil!". Bố cục: nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari mở chiếc rương tư liệu cổ có ba tấm ảnh hồ sơ nhuốm màu thời gian ghi tên Tsavo, Christian và Cecil.
```
</details>

<details><summary>L179</summary>

```text
HÌNH L179 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tháng 3 năm 1898, giữa vùng đất khô nóng khắc nghiệt gần con sông Tsavo thuộc Kenya ngày nay, hàng ngàn công nhân đang gấp rút dựng một cây cầu sắt cho tuyến đường sắt nối Uganda ra bờ biển.". Bố cục: Cảnh công trường đường sắt cổ năm 1898 bên dòng sông Tsavo với những túp lều vải trắng dưới ánh trăng mờ ảo; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L18</summary>

```text
HÌNH L18 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mr T và người em thân thiết Kinky Tail quyết định tách sang cai quản phần phía Đông rộng lớn, trong khi Makulu cùng ba anh em còn lại giữ chặt địa bàn cốt lõi ở phía Tây giàu con mồi.". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Mr T và Kinky Tail quay lưng bước về phía mặt trời mọc bên phải, tách khỏi nhóm bốn anh em đứng phía bên trái.
```
</details>

<details><summary>L180</summary>

```text
HÌNH L180 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đột nhiên, một nỗi kinh hoàng không tên bao trùm toàn bộ công trường: cứ mỗi khi đêm không trăng buông xuống, hai bóng thú khổng lồ lặng lẽ luồn qua hàng rào gai cao dày để lôi công nhân biến mất vào màn đêm!". Bố cục: cặp sư tử đực không bờm vùng Tsavo thân hình rắn rỏi bí ẩn dưới ánh trăng đêm, nét vẽ sổ tay thực địa safari hai chú sư tử đực không bờm trườn êm ru qua rặng gai boma trong đêm tối mịt mùng gần khu lều trại.
```
</details>

<details><summary>L181</summary>

```text
HÌNH L181 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Suốt 9 tháng trời đằng đẵng, cặp sư tử đực không bờm kỳ lạ ấy đã gieo rắc nỗi sợ hãi tới mức hàng trăm công nhân bỏ chạy tán loạn, khiến cả công trình đường sắt chiến lược phải đình trệ hoàn toàn.". Bố cục: Hàng loạt công nhân vội vã thu dọn hành lý lên toa tàu hơi nước rời khỏi công trường Tsavo giữa làn khói trắng mù mịt; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L182</summary>

```text
HÌNH L182 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trung tá John Henry Patterson — vị kỹ sư trưởng người Ireland trực tiếp chỉ huy công trình — đã mất hàng tháng trời đặt bẫy, thức trắng đêm trên giàn gỗ cao mới lần lượt hạ được cả hai con vào tháng 12 năm 1898.". Bố cục: Hình minh họa cổ điển kiểu nhật ký thế kỷ mười chín: kỹ sư Patterson cầm đèn bão quan sát dấu chân lớn in quanh lều trại; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L183</summary>

```text
HÌNH L183 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong cuốn hồi ký nổi tiếng sau đó, ông ước tính cặp Bóng Ma Tsavo đã sát hại tới hơn 135 người — một con số kinh hoàng sau này được Hollywood chuyển thể thành bộ phim nổi tiếng Bóng Ma Trong Bóng Tối.". Bố cục: Cuốn sách hồi ký cũ bìa da ghi dòng chữ lịch sử đặt cạnh con số ước tính cũ 135 người đang chờ khoa học kiểm chứng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L184</summary>

```text
HÌNH L184 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng hơn một thế kỷ sau, vào năm 2009, hai nhà khoa học Justin Yeakel và Bruce Patterson đã làm một cuộc điều tra pháp y sinh học đột phá đăng trên tạp chí PNAS!". Bố cục: Phòng thí nghiệm bảo tàng Field Chicago với nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari và nhà khoa học đang cẩn thận phân tích mẫu lông và xương sọ của cặp sư tử Tsavo.
```
</details>

<details><summary>L185</summary>

```text
HÌNH L185 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Họ lấy mẫu lông và collagen trong xương từ tiêu bản gốc của cặp sư tử Tsavo lưu giữ tại Bảo tàng Field ở Chicago để phân tích tỷ lệ đồng vị bền của carbon và nitơ — giống như đọc lại thực đơn nhật ký mấy tháng cuối đời của chúng!". Bố cục: Sơ đồ máy quang phổ đồng vị carbon và nitơ giải mã thành phần thức ăn lưu giữ trong từng sợi lông của cặp cặp sư tử đực không bờm vùng Tsavo thân hình rắn rỏi bí ẩn dưới ánh trăng đêm, nét vẽ sổ tay thực địa safari; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L186</summary>

```text
HÌNH L186 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Kết quả khoa học gây bất ngờ lớn: số nạn nhân thực sự mà cặp sư tử Tsavo đã ăn vào khoảng 35 người — chỉ bằng khoảng một phần tư lời đồn trăm năm, trong đó một con ăn phần lớn hơn hẳn con còn lại!". Bố cục: Biểu đồ so sánh con số truyền thuyết 135 bên trái và kết quả pháp y đồng vị 35 người chính xác hơn nhiều bên phải; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L187</summary>

```text
HÌNH L187 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và điều quan trọng hơn cả con số là lời giải cho bí ẩn hàng thế kỷ: tại sao hai chú sư tử hoang dã lại bỏ qua thú rừng để mạo hiểm săn con người suốt 9 tháng trời?". Bố cục: Bản vẽ hộp sọ gốc của con sư tử Tsavo thứ nhất có kính lúp phóng to phần hàm dưới bên phải đang bị gãy răng nanh và ổ áp-xe sâu; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L188</summary>

```text
HÌNH L188 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi soi kỹ hộp sọ của con sư tử đầu đàn, các nhà khoa học rùng mình phát hiện chiếc răng nanh dưới bên phải của nó bị gãy sát gốc cùng một ổ áp-xe xương hàm sưng tấy cực kỳ đau đớn!". Bố cục: Minh họa vết tổn thương nặng trên xương hàm khiến chú cặp sư tử đực không bờm vùng Tsavo thân hình rắn rỏi bí ẩn dưới ánh trăng đêm, nét vẽ sổ tay thực địa safari không thể ngoạm cổ ngựa vằn hay trâu rừng giãy giụa mạnh.
```
</details>

<details><summary>L189</summary>

```text
HÌNH L189 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cùng đúng năm 1898 ấy, đại dịch tả trâu bò rinderpest quét qua Đông Phi đã xóa sổ hàng triệu con trâu và linh dương, đẩy cặp sư tử bị đau răng cùng đường phải chọn con mồi yếu mềm nhất gần nguồn nước là con người!". Bố cục: Bức tranh kết hợp ba mảnh ghép sự thật: dịch bệnh cạn kiệt con mồi, răng hàm áp-xe đau đớn và tuyến đường sắt đi ngang lãnh thổ Tsavo; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L19</summary>

```text
HÌNH L19 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sự chia tách tưởng chừng hợp lý về mặt quản lý lãnh thổ ấy lại vô tình mở ra một kẽ hở chết người mà những thế lực trẻ tuổi ở phương Nam đã âm thầm chờ đợi suốt nhiều năm trời.". Bố cục: Sơ đồ chiến thuật vẽ hai nhóm Mapogo bị kéo giãn hai đầu, trong khi năm mũi tên xanh sẫm của liên minh mới áp sát từ phía Nam; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L190</summary>

```text
HÌNH L190 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu Tsavo là bóng tối đầy bi kịch giữa người và sư tử, thì câu chuyện có thật thứ hai cách đó 70 năm lại mở ra một điều kỳ diệu ấm áp khiến hàng trăm triệu người trên thế giới phải rơi nước mắt.". Bố cục: Trang sổ tay chuyển sang tông màu vàng mật ong ấm áp với hình ảnh chú chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari dễ thương ngồi bên khung cửa sổ phố London năm 1969.
```
</details>

<details><summary>L191</summary>

```text
HÌNH L191 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vào năm 1969, tại trung tâm thương mại xa hoa bậc nhất London là Harrods, nước Anh khi ấy vẫn chưa ban hành luật cấm bán thú hoang.". Bố cục: Mặt tiền trung tâm thương mại Harrods cổ kính tại London năm 1969 với người qua lại mặc áo choàng thu đông; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L192</summary>

```text
HÌNH L192 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tình cờ dạo qua khu trưng bày, hai chàng trai trẻ người Úc là John Rendall và Anthony Bourke sững sờ nhìn thấy một chú sư tử con bé nhỏ đang bị nhốt trong chiếc lồng chật hẹp.". Bố cục: Hai chàng trai trẻ mặc áo khoác cổ điển đứng trước gian hàng thú cưng cổ kính London, ánh mắt đầy thương cảm nhìn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari nhỏ bé trong lồng.
```
</details>

<details><summary>L193</summary>

```text
HÌNH L193 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Động lòng trắc ẩn, họ quyết định mua chú bé về chăm sóc, đặt tên là Christian và nuôi ngay trong căn hộ nhỏ phía trên một cửa hàng nội thất cổ trên đường King's Road giữa lòng thủ đô London!". Bố cục: chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari Christian vui vẻ nô đùa giữa những chiếc ghế gỗ cổ điển và thảm len ấm áp bên hai người bạn trẻ ở London.
```
</details>

<details><summary>L194</summary>

```text
HÌNH L194 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chú sư tử nhỏ lớn nhanh như thổi, hiền lành như một chú mèo khổng lồ, thậm chí còn được phép chạy chơi trên bãi cỏ khu vườn nhà thờ địa phương và đi dạo trên ghế sau chiếc xe mui trần giữa phố London!". Bố cục: Chú sư tử choai Christian thò đầu qua cửa sổ xe cổ đón gió phố London, người đi đường mỉm cười vẫy tay thích thú; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L195</summary>

```text
HÌNH L195 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng chỉ chưa đầy 1 năm sau, khi Christian đã nặng gần 80kg và chiếc lồng phố thị trở nên quá chật chội, John và Anthony hiểu rằng tình yêu thực sự không phải là giữ mãi chú bên mình mà là trả chú về với quê hương châu Phi.". Bố cục: Hai người bạn trẻ nhìn chú sư tử Christian đã cao lớn đứng bên khung cửa kính hướng mắt ra bầu trời rộng lớn; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L196</summary>

```text
HÌNH L196 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ sự kết nối của hai diễn viên bộ phim Born Free, họ đã đưa Christian bay sang khu bảo tồn Kora ở Kenya để nhờ nhà bảo tồn huyền thoại George Adamson giúp chú học lại kỹ năng sống hoang dã và hòa nhập vào một bầy sư tử tự do.". Bố cục: Máy bay cánh quạt cổ chở lồng Christian đáp xuống đường băng đất đỏ Kenya, nơi ông George Adamson râu bạc đứng đón giữa thảo nguyên; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L197</summary>

```text
HÌNH L197 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "1 năm sau ngày chia tay, vào năm 1971, John và Anthony quay lại Kenya để thăm cậu bé năm xưa — bất chấp lời cảnh báo rằng Christian nay đã trở thành thủ lĩnh một bầy sư tử hoang dã và có thể đã hoàn toàn quên họ.". Bố cục: Hai chàng trai trẻ hồi hộp đứng trên bãi đá đất đỏ Kora gọi vang tên Christian về phía ngọn đồi xa dưới ánh nắng vàng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L198</summary>

```text
HÌNH L198 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Từ trên sườn đồi cao, một chú sư tử đực trưởng thành bờm vàng óng tiến xuống từng bước thận trọng, dừng lại vài giây đánh hơi... rồi bất ngờ lao vọt tới, nhưng thay vì tấn công, Christian nhẹ nhàng ôm chầm lấy cổ hai người bạn cũ và dụi đầu hệt như chú mèo con năm nào!". Bố cục: Khoảnh khắc xúc động nổi tiếng lịch sử: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Christian đứng bằng hai chân sau vòng hai bàn chân trước mềm mại ôm chặt vai hai chàng trai trong niềm vỡ òa.
```
</details>

<details><summary>L199</summary>

```text
HÌNH L199 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí Christian còn dẫn cả hai cô bạn sư tử cái trong bầy mới của mình tới giới thiệu với hai người bạn cũ — một thước phim tư liệu quý giá chứng minh trí nhớ xã hội và tình cảm bền sâu đáng kinh ngạc của loài Sư Tử Châu Phi!". Bố cục: Christian điềm tĩnh đứng giữa hai người bạn loài người và hai nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari tò mò bước tới làm quen dưới bầu trời Kenya trong xanh.
```
</details>

<details><summary>L20</summary>

```text
HÌNH L20 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tháng 6 năm 2010, một liên minh mới gồm năm sư tử đực sung sức mang tên Majingilane đã vượt biên giới tiến thẳng vào lãnh thổ phía Đông chỉ có hai anh em trấn giữ.". Bố cục: Năm bóng sư tử đực trẻ khỏe Majingilane lặng lẽ băng qua dòng suối cạn trong ánh trăng mờ để áp sát bờ Đông Sabi Sand; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L200</summary>

```text
HÌNH L200 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng chỉ hơn bốn thập kỷ sau khoảnh khắc đẹp như cổ tích ấy, một vụ việc đau lòng vào tháng 7 năm 2015 lại một lần nữa khiến cả hành tinh phải bàng hoàng thức tỉnh.". Bố cục: Chân dung uy nghiêm đầy trầm tư của chú sư tử bờm đen huyền thoại Cecil tại vườn quốc gia Hwange Zimbabwe; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L201</summary>

```text
HÌNH L201 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tại vườn quốc gia Hwange ở Zimbabwe có một vị vua nổi tiếng khắp thế giới mang tên Cecil: 13 tuổi, sở hữu bộ bờm đen nhánh tuyệt đẹp và đeo vòng cổ định vị GPS thuộc dự án nghiên cứu lâu đời của Đại học Oxford.". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Cecil bờm đen sẫm đeo chiếc vòng cổ nghiên cứu nhỏ bước đi hiền hòa trên con đường đất vườn quốc gia Hwange.
```
</details>

<details><summary>L202</summary>

```text
HÌNH L202 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cecil vốn rất thân thiện với các xe nghiên cứu và là trụ cột cùng người anh em Jericho bảo vệ hàng chục sư tử cái cùng đàn con nhỏ của chúng khỏi các liên minh bên ngoài.". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Cecil và Jericho nằm cạnh nhau canh chừng đàn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari nhỏ chơi đùa phía sau dưới ánh nắng chiều Zimbabwe.
```
</details>

<details><summary>L203</summary>

```text
HÌNH L203 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vào một đêm tháng 7 năm 2015, Cecil bị một nhóm thợ săn chiến lợi phẩm dùng mồi nhử dụ bước ra khỏi ranh giới an toàn của vườn quốc gia rồi bị bắn trọng thương bằng cung tên trước khi bị kết liễu sau nhiều giờ đau đớn.". Bố cục: Ranh giới vườn quốc gia Hwange vẽ đường nét đứt trên bản đồ tối màu với chấm sáng GPS của Cecil bị kéo ra ngoài vùng bảo vệ; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L204</summary>

```text
HÌNH L204 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cái chết oan uổng của Cecil ngay lập tức châm ngòi cho làn sóng phẫn nộ chưa từng có trên toàn cầu, thúc đẩy hàng loạt hãng hàng không lớn cấm vận chuyển chiến lợi phẩm săn bắn và khiến nhiều quốc gia siết chặt luật nhập khẩu liên quan tới sư tử!". Bố cục: Biểu tượng lá chắn bảo tồn màu xanh rực lên quanh hình bóng chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng kèm các mũi tên thay đổi chính sách bảo vệ động vật hoang dã trên thế giới.
```
</details>

<details><summary>L205</summary>

```text
HÌNH L205 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và điều khiến các nhà sinh học rơi nước mắt xúc động nhất sau bi kịch ấy chính là chú sư tử Jericho — người đồng đội không hề có cùng huyết thống với Cecil nhưng đã ở lại chiến đấu bảo vệ trọn vẹn đàn con nhỏ của người bạn đã khuất!". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Jericho đứng vững vàng che chở phía trước đàn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari nhỏ của Cecil dưới bầu trời hoàng hôn ấm áp đầy nhân văn.
```
</details>

<details><summary>L206</summary>

```text
HÌNH L206 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ba câu chuyện có thật — Tsavo của sự đau đớn, Christian của tình bạn vượt giống loài và Cecil của lời cảnh tỉnh nhân loại — đều cùng chỉ về một câu hỏi lớn nhất của thế kỷ 20 mốt.". Bố cục: Ba tấm thẻ hồ sơ Tsavo, Christian và Cecil xếp cạnh nhau trên bàn sổ tay của nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari, cùng hướng mũi tên về một dấu hỏi lớn phía trước.
```
</details>

<details><summary>L207</summary>

```text
HÌNH L207 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Liệu trong tương lai vài chục năm nữa, con cháu chúng ta có còn được nghe thấy tiếng gầm 114 dB vang vọng giữa thảo nguyên châu Phi nữa hay không? Hãy cùng bước vào Chương Tám — chương cuối cùng nhưng chứa đựng tia hy vọng rực sáng nhất!". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng nhìn ra đường chân trời thảo nguyên rạng sáng với những tia nắng hy vọng đầu tiên bắt đầu ló rạng.
```
</details>

<details><summary>L208</summary>

```text
HÌNH L208 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu bạn nhìn lên tấm bản đồ phân bố của Sư Tử Châu Phi ngày hôm nay và so sánh với đúng một thế kỷ trước, một cảm giác xót xa sẽ ập tới ngay lập tức.". Bố cục: Bản đồ châu Phi đặt song song: bên trái một trăm năm trước phủ đầy sắc vàng đồng rực rỡ, bên phải ngày nay chỉ còn những đốm màu nhỏ bé rải rác; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L209</summary>

```text
HÌNH L209 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Theo đánh giá mới nhất của Sách Đỏ Liên minh Bảo tồn Thiên nhiên Quốc tế IUCN năm 2024, loài Sư Tử Châu Phi đang nằm trong diện Sắp Nguy Cấp ở mức báo động đỏ!". Bố cục: Bảng thông số Sách Đỏ IUCN năm 2024 hiển thị biểu tượng cảnh báo Vulnerable màu cam đỏ đặt cạnh chân dung chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L21</summary>

```text
HÌNH L21 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong trận huyết chiến kinh hoàng đêm hôm đó, Kinky Tail rơi vào thế 2 đánh 5 không cân sức, nhưng vẫn chiến đấu ngoan cường đến hơi thở cuối cùng để bảo vệ vương quốc mình dày công dựng nên.". Bố cục: Cảnh minh họa kịch tính mang màu nước đỏ cam hoàng hôn: hai bóng sư tử đứng tựa lưng nhau đối mặt vòng vây năm đối thủ giữa bụi đất mịt mù; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L210</summary>

```text
HÌNH L210 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Từ con số ước tính khoảng 200.000 cá thể từng kiêu hãnh đi lại khắp lục địa đen vào thế kỷ trước, ngày nay toàn bộ quần thể sư tử hoang dã chỉ còn vỏn vẹn khoảng 20.000 đến 25.000 con!". Bố cục: Biểu đồ cột sụt giảm mạnh từ mốc 200.000 cá thể xưa xuống còn 20.000 đến 25.000 cá thể ngày nay vẽ sắc nét trên trang sổ tay; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L211</summary>

```text
HÌNH L211 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chúng đã hoàn toàn biến mất khỏi hơn 90% vùng phân bố lịch sử của mình — trong đó nhánh sư tử Tây Phi còn rơi vào tình trạng Cực Kỳ Nguy Cấp khi chỉ còn vài trăm cá thể trưởng thành sót lại ngoài tự nhiên.". Bố cục: Bản đồ Tây Phi phóng đại với chỉ vài chấm nhỏ mong manh còn sót lại biểu thị nhánh Panthera leo leo cực kỳ nguy cấp; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L212</summary>

```text
HÌNH L212 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nguyên nhân của cuộc suy giảm khốc liệt ấy không chỉ đến từ săn trộm hay buôn bán xương thú trái phép, mà gốc rễ lớn nhất lại nằm ở sự thu hẹp môi trường sống và xung đột sinh kế hằng ngày giữa người dân với sư tử.". Bố cục: Sơ đồ vòng xoáy xung đột: đất nông nghiệp mở rộng lấn sát thảo nguyên khiến con mồi tự nhiên cạn dần và sư tử buộc phải tiến gần chuồng gia súc; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L213</summary>

```text
HÌNH L213 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi các trang trại chăn nuôi bò cừu trải rộng sát ranh giới vườn quốc gia, sư tử đói đôi khi mò vào tấn công gia súc vào ban đêm — và người chăn nuôi để bảo vệ tài sản nuôi sống cả gia đình buộc phải dùng giáo hoặc bả độc trả đũa.". Bố cục: Cảnh đêm căng thẳng bên hàng rào gỗ chuồng bò gần thảo nguyên Kenya, phía xa lấp ló bóng dáng chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đang rình rập.
```
</details>

<details><summary>L214</summary>

```text
HÌNH L214 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bài toán nan giải ấy từng khiến biết bao chuyên gia bảo tồn quốc tế phải bó tay suốt hàng chục năm trời — cho đến khi một lời giải thiên tài lại đến từ một cậu bé chăn bò 11 tuổi người Maasai tại Kenya!". Bố cục: cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari cậu bé người Maasai mười một tuổi trong chiếc áo choàng sọc đỏ đứng giữa thảo nguyên Kitengela với đôi mắt sáng thông minh.
```
</details>

<details><summary>L215</summary>

```text
HÌNH L215 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cậu bé ấy tên là Richard Turere, sống ngay rìa phía Nam vườn quốc gia Nairobi tại vùng Kitengela, nơi từ năm 9 tuổi cậu đã đảm nhận trọng trách mỗi ngày chăn dắt và canh giữ đàn bò quý giá của cha mình.". Bố cục: cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari dẫn đàn bò gặm cỏ trên thảo nguyên vàng, phía xa hiện rõ ranh giới tự nhiên của vườn quốc gia Nairobi.
```
</details>

<details><summary>L216</summary>

```text
HÌNH L216 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Suốt nhiều tháng trời, những chú Sư Tử Châu Phi từ trong vườn quốc gia liên tục lẻn vào chuồng lúc nửa đêm cắn chết từng con bò — tài sản lớn nhất của cả gia đình Richard — khiến cậu bé vô cùng đau lòng và mất ngủ.". Bố cục: cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari ngồi buồn bã bên chiếc hàng rào gỗ chuồng bò sau một đêm bị sư tử đột kích, quyết tâm tìm ra cách bảo vệ đàn bò.
```
</details>

<details><summary>L217</summary>

```text
HÌNH L217 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thay vì cầm giáo đi giết sư tử, Richard bắt đầu quan sát thật kỹ tập tính của chúng bằng con mắt tinh tường của một nhà khoa học bẩm sinh.". Bố cục: cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari lặng lẽ quan sát qua khe hàng rào vào ban đêm, ghi nhớ từng chuyển động của chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng trong bóng tối.
```
</details>

<details><summary>L218</summary>

```text
HÌNH L218 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cậu thử đốt lửa trại quanh chuồng nhưng lửa lại vô tình soi sáng giúp sư tử nhìn rõ đàn bò hơn; cậu dựng bù nhìn rơm nhưng sư tử quá thông minh, chỉ sau đúng hai đêm chúng nhận ra bù nhìn chẳng nhúc nhích nên cứ thế nhảy thẳng qua!". Bố cục: Tranh minh họa hai lần thử nghiệm thất bại hài hước: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng bình thản đi lướt qua con bù nhìn rơm đứng im bất động cạnh chuồng bò.
```
</details>

<details><summary>L219</summary>

```text
HÌNH L219 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Rồi một đêm đi tuần cầm chiếc đèn pin nhỏ trên tay, Richard bỗng phát hiện một chi tiết vàng 10: mỗi khi ánh sáng đèn pin đung đưa di chuyển qua lại, lũ sư tử lập tức khựng lại và lặng lẽ bỏ đi vì tưởng có người đang thức canh gác!". Bố cục: cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari cầm đèn pin quét tia sáng qua lại dọc hàng rào, khiến bóng chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng bên ngoài giật mình quay đầu rút lui vào bụi cỏ.
```
</details>

<details><summary>L22</summary>

```text
HÌNH L22 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mr T may mắn thoát khỏi vòng vây với chi chít vết thương và chạy xuyên màn đêm về phía Tây tìm lại các anh em cũ, nhưng trớ trêu thay những năm tháng xa cách đã làm rạn nứt niềm tin thuở nào.". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Mr T khập khiễng băng qua đồng cỏ đêm với bộ bờm xơ xác, hướng về ngọn đồi đá nơi bốn anh em cũ đang đứng nhìn từ xa.
```
</details>

<details><summary>L220</summary>

```text
HÌNH L220 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Một ý tưởng thiên tài lóe sáng trong đầu cậu bé 11 tuổi chưa từng qua một trường lớp kỹ thuật điện nào: nếu không thể thức cả đêm cầm đèn đi tuần, tại sao không chế ra một hàng đèn tự biết nhấp nháy luân phiên như có người đang đi quanh chuồng?!". Bố cục: Bóng đèn ý tưởng sáng rực phía trên đầu cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari đang hào hứng vẽ sơ đồ mạch điện đơn giản lên nền đất đỏ.
```
</details>

<details><summary>L221</summary>

```text
HÌNH L221 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Richard tận dụng bình ắc quy xe hơi cũ, một tấm pin năng lượng mặt trời nhỏ, bộ ngắt mạch đèn xi-nhan tháo từ chiếc xe máy hỏng cùng hàng loạt bóng đèn LED tái chế để tự tay đấu nối quanh hàng rào chuồng bò.". Bố cục: Bản vẽ kỹ thuật sổ tay mộc mạc nhưng cực kỳ rõ ràng của hệ thống Lion Lights: tấm pin mặt trời nối ắc quy, bộ chớp xi-nhan và vòng đèn LED quanh chuồng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L222</summary>

```text
HÌNH L222 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mỗi khi màn đêm buông xuống, dãy bóng đèn LED hướng ra ngoài thảo nguyên lập tức chớp tắt nối tiếp nhau theo vòng tròn, đánh lừa hoàn toàn thị giác của lũ sư tử rằng con người đang cầm đuốc đi tuần không ngừng nghỉ suốt đêm!". Bố cục: Chuồng bò nhà cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari rực sáng chuỗi đèn LED nhấp nháy nối đuôi nhau giữa đêm tối, khiến chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đứng từ xa ngơ ngác rồi bình yên bỏ đi.
```
</details>

<details><summary>L223</summary>

```text
HÌNH L223 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Điều kỳ diệu xảy ra ngay lập tức: kể từ đêm đầu tiên bật hệ thống đèn mang tên Lion Lights ấy lên, gia đình Richard không còn mất thêm một con bò nào nữa — và cả bầy Sư Tử Châu Phi ngoài kia cũng hoàn toàn an toàn, chẳng hề bị thương lấy một sợi lông!". Bố cục: Cảnh bình minh yên bình: đàn bò khỏe mạnh bước ra khỏi chuồng bên cạnh cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari cười rạng rỡ, còn xa xa chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng cùng đàn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari thong thả bước về thảo nguyên.
```
</details>

<details><summary>L224</summary>

```text
HÌNH L224 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tin vui chấn động từ Kenya: phát minh Lion Lights của cậu bé Richard Turere không chỉ đưa em bước lên sân khấu TED toàn cầu năm 2013, giành học bổng danh giá mà còn được nhân rộng tới hàng ngàn trang trại khắp châu Phi để người và sư tử cùng chung sống hòa bình!". Bố cục: cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari tự tin đứng trên sân khấu thuyết trình TED năm 2013 giới thiệu mô hình chiếc đèn chớp Lion Lights trước hàng ngàn tràng pháo tay.
```
</details>

<details><summary>L225</summary>

```text
HÌNH L225 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Câu chuyện của Richard Turere dạy cho chúng ta một chân lý tuyệt đẹp: bảo tồn Sư Tử Châu Phi không phải là cuộc chiến chọn người hay chọn thú, mà là dùng trí tuệ và lòng thấu hiểu để hai loài cùng có chỗ đứng dưới bầu trời chung.". Bố cục: cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari đứng cạnh nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari nhìn ra vùng thảo nguyên xanh rộng mở nơi ánh đèn nhỏ bảo vệ hòa bình cho cả hai phía.
```
</details>

<details><summary>L226</summary>

```text
HÌNH L226 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhìn lại toàn bộ hành trình dài chúng ta vừa đi qua hôm nay, từ liên minh 6 anh em Mapogo lẫy lừng ở Sabi Sand cho đến tổ tiên Sư Tử Hang và Sư Tử Mỹ thời băng hà nửa triệu năm trước.". Bố cục: Bức tranh ghép tổng kết phần đầu cuốn sổ tài liệu: liên minh nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari, Sư Tử Hang tiền sử và chú chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari lốm đốm trong hang đá kopje.
```
</details>

<details><summary>L227</summary>

```text
HÌNH L227 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Từ vòng đời khốc liệt nơi 80% sư tử con không kịp trưởng thành, tiếng gầm 114 dB từ dây thanh quản vuông, cái giá nhiệt độ của chiếc bờm đen cho đến xã hội mẫu hệ gắn kết trọn đời và nghệ thuật săn đêm không trăng.". Bố cục: Bức tranh ghép tổng kết phần hai: sơ đồ dây thanh quản, bộ bờm đen Science 2002, sư tử trèo cây Ishasha và màn săn đêm không trăng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L228</summary>

```text
HÌNH L228 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và cuối cùng là những mảnh ghép lịch sử đầy cảm xúc giữa sư tử và loài người: cặp bóng ma Tsavo năm 1898, cái ôm đoàn tụ bất hủ của Christian, hồi chuông cảnh tỉnh từ Cecil và ánh sáng hy vọng Lion Lights của cậu bé người Maasai.". Bố cục: Bức tranh ghép tổng kết phần ba: tiêu bản Tsavo, cái ôm đoàn tụ Christian, chân dung Cecil và ánh đèn Lion Lights của cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari.
```
</details>

<details><summary>L229</summary>

```text
HÌNH L229 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sư Tử Châu Phi chưa bao giờ chỉ là một hình ảnh đẹp trên bìa sách hay một biệt danh Vua Muôn Loài nói cho oai — chúng là nhịp đập sống động nhất của cả hệ sinh thái thảo nguyên châu Phi suốt nửa triệu năm qua.". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng, nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari và đàn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari đứng hiên ngang trên mỏm đá cao đón mặt trời rực rỡ chiếu sáng toàn bộ thảo nguyên Serengeti.
```
</details>

<details><summary>L23</summary>

```text
HÌNH L23 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không lâu sau, khi liên minh đối thủ tiến sâu vào vùng lõi, Makulu cùng Pretty Boy dù tuổi đã cao vẫn đứng lên bảo vệ phần đất cuối cùng trong khi đế chế lừng lẫy năm xưa dần đi tới hồi kết.". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Makulu già dặn với những vết sẹo thời gian đứng hiên ngang trên mỏm đá trước cơn bão cát thảo nguyên sắp ập đến.
```
</details>

<details><summary>L230</summary>

```text
HÌNH L230 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chừng nào tiếng gầm siêu trầm ấy còn vang lên dưới bầu trời sao châu Phi và chừng nào những ánh đèn trí tuệ như của Richard Turere còn tiếp tục thắp sáng, vương miện của Vua Thảo Nguyên chắc chắn sẽ còn tỏa sáng cho muôn đời sau!". Bố cục: Toàn cảnh hùng vĩ dưới bầu trời đêm đầy sao chuyển sang bình minh vàng rực, bóng chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng ngẩng cao đầu đầy kiêu hãnh.
```
</details>

<details><summary>L231</summary>

```text
HÌNH L231 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cảm ơn bạn rất nhiều vì đã đồng hành trọn vẹn cùng chúng mình trong tập Phim Tài Liệu Toàn Tập đầu tiên về Sư Tử Châu Phi hôm nay!". Bố cục: nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari mỉm cười khép lại cuốn sổ tay thực địa dày dặn mang bìa hình Sư Tử Châu Phi trên bàn gỗ cổ điển.
```
</details>

<details><summary>L232</summary>

```text
HÌNH L232 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong toàn bộ những câu chuyện có thật vừa rồi — từ liên minh Mapogo, cặp bóng ma Tsavo, cái ôm của Christian cho đến cậu bé Richard Turere — khoảnh khắc nào khiến bạn ấn tượng sâu sắc nhất? Hãy để lại bình luận bên dưới để cùng trò chuyện nhé!". Bố cục: Bốn thẻ minh họa nhỏ Mapogo, Tsavo, Christian và Lion Lights xếp hình cánh quạt mời khán giả bình chọn; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L233</summary>

```text
HÌNH L233 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và đừng quên nhấn đăng ký kênh cùng bình luận tên loài động vật mà bạn muốn chúng mình thực hiện tiếp trong Phim Tài Liệu Toàn Tập số hai — hẹn gặp lại bạn trong hành trình kỳ thú tiếp theo!". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng vẫy nhẹ bàn chân thân thiện cạnh biểu tượng cuốn sách tài liệu số hai đang hé mở đầy bí ẩn cho tập kế tiếp.
```
</details>

<details><summary>L24</summary>

```text
HÌNH L24 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vào năm 2012, khi người anh cả Makulu biến mất lặng lẽ vào sâu trong thảo nguyên ở độ tuổi gần 15 năm — một kỷ lục cực hiếm đối với sư tử đực hoang dã — huyền thoại Mapogo chính thức khép lại.". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng Makulu bước chậm rãi về phía đường chân trời vàng dịu trong ánh nắng cuối ngày, để lại dấu chân sâu trên nền đất đỏ.
```
</details>

<details><summary>L25</summary>

```text
HÌNH L25 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các nhà làm phim tài liệu và giới sinh học đã dành hàng chục năm nghiên cứu câu chuyện có thật này vì nó phơi bày trọn vẹn bản chất của loài Sư Tử Châu Phi: kiêu hãnh, trung thành, đầy tham vọng nhưng cũng cực kỳ mong manh trước thời gian.". Bố cục: nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari đóng nhẹ cuốn sổ ghi chép mang tên Mapogo, đặt cạnh chiếc máy quay phim tài liệu cổ điển giữa thảo nguyên.
```
</details>

<details><summary>L26</summary>

```text
HÌNH L26 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng câu chuyện về 6 anh em Mapogo mới chỉ là một lát cắt nhỏ trong lịch sử hào hùng kéo dài hàng trăm ngàn năm của loài mèo vĩ đại nhất trên mặt đất này.". Bố cục: Dòng thời gian lịch sử cổ đại vẽ kiểu cuốn sách mở ra từ thời băng hà đến thảo nguyên châu Phi hiện đại; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L27</summary>

```text
HÌNH L27 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Để hiểu trọn vẹn vì sao một loài mèo lại bỏ lối sống đơn độc của cả họ nhà mèo để dựng nên những đế chế liên minh như Mapogo, chúng ta cần quay ngược đồng hồ về nửa triệu năm trước.". Bố cục: Đồng hồ quả lắc cổ điển quay ngược kim giữa hai bức tranh: bên phải là chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng hiện đại, bên trái là bóng dáng sư tử hang khổng lồ thời tiền sử.
```
</details>

<details><summary>L28</summary>

```text
HÌNH L28 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chào mừng bạn đến với tập phim tài liệu toàn tập đầu tiên của kênh: hành trình đi trọn cuộc đời, khoa học giải phẫu và những huyền thoại có thật nhất về Vua Thảo Nguyên — Sư Tử Châu Phi!". Bố cục: Bức tranh toàn cảnh sổ tay thực địa hoành tráng: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng, nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari và chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari đứng trên mỏm đá Pride Rock đón ánh mặt trời tỏa rạng trên toàn cõi thảo nguyên.
```
</details>

<details><summary>L29</summary>

```text
HÌNH L29 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và bí mật đầu tiên sắp mở ra ngay lát nữa đây sẽ khiến bạn phải bất ngờ: tổ tiên của Sư Tử Châu Phi từng không hề sống riêng ở châu Phi nóng bỏng, mà từng bước đi giữa tuyết trắng của kỷ băng hà!". Bố cục: Bóng hình sư tử cổ đại khổng lồ bước qua cánh đồng tuyết trắng dưới ánh cực quang xanh lam mờ ảo; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L30</summary>

```text
HÌNH L30 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy mở trang hồ sơ cổ sinh học để khám phá thời kỳ hoàng kim khi họ hàng nhà sư tử từng làm bá chủ gần như toàn bộ địa cầu.". Bố cục: nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari giở sang trang tiếp theo của cuốn sổ tay thực địa có hình bản đồ cổ đại và hóa thạch hộp sọ sư tử.
```
</details>

<details><summary>L31</summary>

```text
HÌNH L31 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu bạn nghĩ Sư Tử Châu Phi chỉ gắn liền với những trảng cỏ cháy nắng và cây keo tán rộng ở châu Phi, thì hồ sơ di truyền hiện đại sẽ làm đảo lộn hoàn toàn hình dung đó.". Bố cục: Bản đồ thế giới cổ đại vẽ màu nước nâu vàng cho thấy vùng phân bố khổng lồ của họ sư tử trải từ châu Phi, châu Âu, châu Á đến tận Bắc Mỹ; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L32</summary>

```text
HÌNH L32 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong suốt kỷ nguyên Pleistocene hàng trăm ngàn năm trước, sư tử từng là loài động vật có vú ăn thịt phân bố rộng nhất trên hành tinh, chỉ đứng sau duy nhất loài người chúng ta.". Bố cục: Hình minh họa so sánh dấu chân sư tử và dấu chân người cổ đại in song song trên khắp bốn lục địa; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L33</summary>

```text
HÌNH L33 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Công trình giải mã bộ gen toàn diện đăng trên tạp chí khoa học Viện Hàn lâm Hoa Kỳ năm 2020 do nhóm của Marc de Manuel thực hiện đã vẽ lại chính xác cây phả hệ thất lạc này.". Bố cục: Cuốn sổ khoa học PNAS mở trang cây tiến hóa phát sinh loài vẽ bằng mực nâu sẫm có đánh dấu mốc thời gian; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L34</summary>

```text
HÌNH L34 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Theo dữ liệu ADN cổ đại trích xuất từ các mẫu xương hóa thạch, tổ tiên chung của sư tử hiện đại và loài Sư Tử Hang Á-Âu đã tách nhánh vào khoảng 500.000 năm trước.". Bố cục: Sơ đồ nhánh tiến hóa tách đôi rõ nét: một nhánh hướng sang chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng hiện đại, nhánh kia hướng sang chú Sư Tử Hang Á-Âu to lớn không bờm.
```
</details>

<details><summary>L35</summary>

```text
HÌNH L35 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sư Tử Hang Á-Âu, mang tên khoa học Panthera spelaea, không hề có chiếc bờm rậm như người anh em châu Phi mà sở hữu bộ lông dày màu xám vàng để chống chọi cái lạnh cắt da của kỷ băng hà.". Bố cục: Minh họa Sư Tử Hang Á-Âu Panthera spelaea cơ bắp vạm vỡ đi trên đồng rêu tuyết lạnh giá, phía sau là vách hang đá có tranh vẽ cổ; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L36</summary>

```text
HÌNH L36 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chúng to lớn hơn sư tử hiện đại khoảng 10 đến 15 phần trăm và thường xuyên đụng độ trực tiếp với gấu hang khổng lồ, voi ma mút non cùng những bộ lạc thợ săn người cổ đại.". Bố cục: Cảnh so sánh kích thước: Sư Tử Hang Á-Âu đứng oai vệ cạnh người anh em hiện đại, phía xa mờ ảo bóng voi ma mút giữa màn tuyết; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L37</summary>

```text
HÌNH L37 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trên vách hang đá Chauvet tại nước Pháp hơn 30.000 năm tuổi, tổ tiên loài người từng vẽ lại hàng chục chú sư tử hang đang dàn đội hình đi săn sát cạnh nhau cực kỳ sống động.". Bố cục: Tranh vẽ vách hang đá màu đất son đỏ và than đen mô tả đàn sư tử hang đang cúi thấp người lao về phía trước, tay nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari cầm đèn soi chiêm ngưỡng.
```
</details>

<details><summary>L38</summary>

```text
HÌNH L38 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Những bức họa cổ đó chứng minh một chi tiết đáng kinh ngạc: dường như tập tính săn mồi theo nhóm của dòng họ sư tử đã bắt đầu hình thành từ rất sớm giữa miền giá lạnh châu Âu.". Bố cục: Đàn sư tử hang năm con phối hợp vây bắt đàn bò rừng cổ đại giữa thung lũng tuyết trắng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L39</summary>

```text
HÌNH L39 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng nhánh sư tử cổ đại kỳ vĩ nhất lại băng qua cầu đất liền Bering nối liền nước Nga và Alaska để đặt chân lên châu Mỹ vào khoảng hơn 300.000 năm trước.". Bố cục: Bản đồ cầu đất liền Bering màu xanh băng tuyết với đường mũi tên đỏ dẫn đàn sư tử cổ vượt từ Siberia sang lục địa Bắc Mỹ; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L40</summary>

```text
HÌNH L40 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tại vùng đất mới giàu con mồi ấy, chúng tiến hóa thành loài Sư Tử Mỹ Panthera atrox — một trong những cỗ máy đi săn họ mèo lớn nhất từng tồn tại trong lịch sử Trái Đất.". Bố cục: Minh họa Sư Tử Mỹ Panthera atrox khổng lồ với đôi chân dài rắn chắc và hộp sọ đồ sộ hơn hẳn sư tử hiện đại; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L41</summary>

```text
HÌNH L41 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Một con Sư Tử Mỹ đực trưởng thành có thể dài hơn 3,5m tính cả đuôi và nặng vượt mốc 350kg, thậm chí những cá thể ngoại cỡ ước tính chạm ngưỡng hơn 400kg.". Bố cục: Biểu đồ so sánh cân nặng trực quan giữa chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng châu Phi 190kg và người anh em khổng lồ Panthera atrox 350kg trở lên; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L42</summary>

```text
HÌNH L42 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tại hố nhựa đường La Brea ở Los Angeles ngày nay, các nhà cổ sinh vật học đã khai quật được hài cốt của gần 100 cá thể Sư Tử Mỹ từng mắc bẫy khi lao xuống tranh xác voi ma mút.". Bố cục: Mặt cắt địa tầng hố nhựa đường La Brea vẽ kiểu sổ tay bảo tàng với hộp sọ Sư Tử Mỹ và đội khảo cổ đang cẩn thận quét bụi; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L43</summary>

```text
HÌNH L43 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu Sư Tử Hang và Sư Tử Mỹ còn sống đến ngày nay thì câu hỏi muôn thuở trên mạng xã hội rằng hổ hay sư tử mạnh hơn chắc chắn đã có kết quả trong vòng ba giây mà chẳng cần tranh cãi nữa!". Bố cục: Tranh vui kiểu sổ tay: chú hổ nhỏ hơn ngước nhìn kinh ngạc lên bóng dáng khổng lồ của Sư Tử Mỹ thời tiền sử đang ngồi ngáp dài; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L44</summary>

```text
HÌNH L44 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đáng tiếc là vào cuối kỷ băng hà khoảng 12.000 năm trước, khi khí hậu ấm lên đột ngột và các loài thú ăn cỏ khổng lồ biến mất hàng loạt, cả Sư Tử Hang lẫn Sư Tử Mỹ đều tuyệt chủng hoàn toàn.". Bố cục: Cảnh đồng cỏ băng hà tan chảy dần thành rừng rậm, bóng dáng hai loài sư tử cổ mờ dần như nét phấn trên trang giấy cũ; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L45</summary>

```text
HÌNH L45 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Toàn bộ di sản của đế chế họ sư tử từ đó thu gọn lại trong một loài duy nhất còn sống sót cho tới ngày nay: Panthera leo, tổ tiên trực tiếp của những chú Sư Tử Châu Phi mà chúng ta quen thuộc.". Bố cục: Hình ảnh chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đứng sáng rực giữa trang sổ tay, xung quanh là vòng tròn mờ các họ hàng cổ đại đã đi vào dĩ vãng.
```
</details>

<details><summary>L46</summary>

```text
HÌNH L46 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng suốt hàng thập kỷ, sách giáo khoa cũ từng chia sư tử thành tới tám hay 12 phân loài khác nhau theo từng quốc gia như sư tử Transvaal, sư tử Katanga hay sư tử Đông Phi.". Bố cục: Chồng thẻ phân loại cũ rích mang nhiều nhãn tên khác nhau nằm rải rác trên bàn làm việc của nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari, bị gạch chéo nhẹ để cập nhật mới.
```
</details>

<details><summary>L47</summary>

```text
HÌNH L47 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mãi đến năm 2017, sau khi phân tích kỹ lưỡng di truyền học, Tổ chức Bảo tồn Thiên nhiên Quốc tế IUCN đã chính thức gộp toàn bộ sư tử hiện đại thành đúng hai phân loài chuẩn.". Bố cục: Sơ đồ phân loại chuẩn của IUCN chia sạch sẽ thành đúng hai nhánh lớn đặt cạnh bản đồ châu Phi và Ấn Độ; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L48</summary>

```text
HÌNH L48 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhánh thứ nhất mang tên Panthera leo melanochaita, cư trú chủ yếu ở vùng Đông Phi và Nam Phi — nơi sinh sống của những bầy sư tử thảo nguyên Serengeti, Kruger và liên minh Mapogo nổi tiếng.". Bố cục: Bản đồ nửa Đông và Nam châu Phi tô màu vàng cam rực rỡ với hình minh họa chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng bờm dày oai vệ đứng giữa thảo nguyên Serengeti.
```
</details>

<details><summary>L49</summary>

```text
HÌNH L49 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhánh thứ hai mang tên Panthera leo leo, phân bố ở vùng Tây Phi, Trung Phi, Bắc Phi trước đây và cả quần thể sư tử châu Á cuối cùng đang ẩn náu trong khu rừng Gir ở Ấn Độ.". Bố cục: Bản đồ vùng Tây Phi nối dài sang Ấn Độ tô màu đất nung với hình minh họa chú sư tử Ấn Độ bờm thưa hơn và có nếp da đặc trưng dọc bụng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L50</summary>

```text
HÌNH L50 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Điều gây bất ngờ cực lớn cho giới khoa học là sư tử Tây Phi về mặt di truyền lại gần gũi với sư tử Ấn Độ hơn là với chính đồng loại sống ở Đông Phi hay Nam Phi!". Bố cục: Biểu đồ sợi ADN nối chặt sư tử Tây Phi và sư tử Ấn Độ thành một cặp gần gũi, tách biệt rõ ràng với cụm Đông và Nam Phi; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L51</summary>

```text
HÌNH L51 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cũng thuộc nhánh phía Bắc này từng có một huyền thoại tuyệt đẹp mang tên Sư Tử Barbary vùng dãy núi Atlas Bắc Phi, nổi danh khắp lịch sử La Mã cổ đại nhờ chiếc bờm đen rậm phủ kín tận phần bụng.". Bố cục: Bức họa cổ điển vẽ chú Sư Tử Barbary hùng vĩ đứng trên triền đá núi tuyết Atlas với bộ bờm đen đồ sộ kéo dài qua ngực xuống bụng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L52</summary>

```text
HÌNH L52 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đáng buồn là do nạn săn bắn quá mức và mất môi trường sống, cá thể Sư Tử Barbary hoang dã cuối cùng được ghi nhận đã bị bắn hạ tại Maroc vào những năm đầu thế kỷ 20, chỉ còn sót lại vài dòng hậu duệ lai trong các vườn thú.". Bố cục: Hình ảnh chú Sư Tử Barbary đứng dưới ánh chiều tà trên đỉnh núi Atlas, khung cảnh nhuốm sắc nâu trầm đầy tiếc nuối; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L53</summary>

```text
HÌNH L53 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cập nhật bản tin cổ sinh học: hiện tại trong rừng Gir bang Gujarat Ấn Độ, quần thể sư tử châu Á nhờ nỗ lực bảo vệ kiên trì suốt hơn một thế kỷ đã phục hồi từ vài chục cá thể lên hơn 670 con!". Bố cục: nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari cầm micro cổ điển đứng cạnh bảng thống kê đường cong màu xanh lá đi lên mạnh mẽ tại khu rừng khô Gir Ấn Độ.
```
</details>

<details><summary>L54</summary>

```text
HÌNH L54 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Dù thuộc nhánh nào, Sư Tử Châu Phi vẫn là đỉnh cao của hàng triệu năm tiến hóa họ mèo: kích thước đồ sộ, cơ bắp nén chặt như lò xo thép và một bộ não xã hội phức tạp hiếm có.". Bố cục: Tranh giải phẫu nghệ thuật phác họa khung cơ bắp rắn chắc và ánh mắt thông minh của chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng giữa trang sổ tay thực địa.
```
</details>

<details><summary>L55</summary>

```text
HÌNH L55 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Một chú Sư Tử Châu Phi đực trưởng thành trung bình nặng khoảng 190kg, còn những cá thể khổng lồ ở miền Nam châu Phi có thể chạm ngưỡng hơn 270kg.". Bố cục: Thước đo khối lượng minh họa chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng nặng trung bình 190kg và cá thể ngoại cỡ chạm mốc 270kg; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L56</summary>

```text
HÌNH L56 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong khi đó, sư tử cái nhẹ hơn đáng kể, nặng trung bình khoảng 100 20 đến 150kg, đổi lại chúng sở hữu thân hình dẻo dai và tốc độ xoay trở tuyệt hảo.". Bố cục: nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari trong tư thế phóng vút qua bụi cỏ vàng, nét vẽ cơ bắp thanh thoát mềm mại cùng chỉ số cân nặng 120 đến 150kg.
```
</details>

<details><summary>L57</summary>

```text
HÌNH L57 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sư tử cũng là loài mèo duy nhất trên Trái Đất có sự khác biệt ngoại hình rõ rệt giữa con đực và con cái — giới sinh học gọi đó là hiện tượng dị hình giới tính nổi bật nhất họ Mèo.". Bố cục: Bức vẽ đặt cạnh nhau chân dung chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng với bộ bờm đồ sộ và nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari không bờm sắc sảo để làm nổi bật sự đối lập tự nhiên.
```
</details>

<details><summary>L58</summary>

```text
HÌNH L58 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ vậy mà ngay từ khoảng cách hàng trăm mét giữa đồng cỏ mênh mông, bất kỳ sinh vật nào cũng nhận ra ngay đâu là chiến binh canh giữ biên giới và đâu là sát thủ săn mồi chính của cả bầy.". Bố cục: Toàn cảnh thảo nguyên rộng lớn: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng nằm gác trên gò đất cao còn nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari âm thầm tiến sát bụi cỏ phía xa.
```
</details>

<details><summary>L59</summary>

```text
HÌNH L59 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng trước khi trở thành những vị vua bất khả xâm phạm nặng hai tạ ấy, mọi chú Sư Tử Châu Phi đều phải bắt đầu từ một sinh linh bé xíu mù lòa nặng chưa đầy hai cân.". Bố cục: Hình ảnh chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari bé bỏng nhắm tịt mắt nằm cuộn tròn gọn lỏn trong lòng bàn tay phác họa kích thước trên trang sổ tay.
```
</details>

<details><summary>L60</summary>

```text
HÌNH L60 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và con đường từ hang đá sơ sinh đến ngày khoác lên mình chiếc bờm trưởng thành lại là hành trình khốc liệt bậc nhất tự nhiên — nơi 80% sư tử con sẽ không bao giờ kịp lớn!". Bố cục: chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari nhỏ bé đứng trước con đường thảo nguyên dài hun hút với những bóng mây trầm mặc phía chân trời.
```
</details>

<details><summary>L61</summary>

```text
HÌNH L61 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy cùng bước vào Chương Ba để chứng kiến tận mắt vòng đời sinh tử của một chú Sư Tử Châu Phi từ ngày đầu mở mắt cho đến những năm tháng lưu vong khắc nghiệt.". Bố cục: nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari mở sang chương mới của cuốn sổ tay có bản vẽ vòng tròn cuộc đời sư tử từ lúc sơ sinh đến lúc trưởng thành.
```
</details>

<details><summary>L62</summary>

```text
HÌNH L62 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sau 110 ngày mang thai, khi cảm nhận cơn chuyển dạ sắp tới, nàng Sư Tử Cái Châu Phi sẽ lặng lẽ tách khỏi đại gia đình để tìm một nơi ẩn náu bí mật nhất trên thảo nguyên.". Bố cục: nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari mang bầu lặng lẽ bước vào một khe hang đá kopje khuất sau rặng cây bụi rậm rạp dưới ánh sáng bình minh dịu nhẹ.
```
</details>

<details><summary>L63</summary>

```text
HÌNH L63 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đó thường là những khe đá chồng lên nhau gọi là kopje hoặc một bụi lau sậy rậm kín gió, nơi linh cẩu và kền kền khó lòng đánh hơi thấy những sinh linh non nớt sắp chào đời.". Bố cục: Cảnh hang đá kopje ấm cúng phủ bóng cây keo, bên trong có vài bóng chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari bé xíu nằm nép sát vào thân mẹ.
```
</details>

<details><summary>L64</summary>

```text
HÌNH L64 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mỗi lứa sinh thường có từ một đến bốn chú sư tử con, mỗi bé chỉ nặng chừng một cân rưỡi, mắt nhắm nghiền hoàn toàn và khoác bộ lông lốm đốm những chấm tròn màu nâu như ngụy trang trong bóng râm.". Bố cục: Cận cảnh chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari sơ sinh lông vàng chấm tròn nâu đáng yêu nằm ngủ say sưa, đôi tai cụp nhỏ xíu vẽ tỉ mỉ theo nét mực nâu ấm.
```
</details>

<details><summary>L65</summary>

```text
HÌNH L65 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong suốt 10 ngày đầu tiên, các bé hoàn toàn bất lực và sống dựa hoàn toàn vào sữa mẹ, cho đến khi đôi mắt xanh xám dần mở ra và đôi chân nhỏ bắt đầu chập chững bước những bước đầu tiên.". Bố cục: chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari mở to đôi mắt tròn xoe ngơ ngác tập đi từng bước run rẩy trên phiến đá phẳng dưới ánh nhìn dịu dàng của nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari.
```
</details>

<details><summary>L66</summary>

```text
HÌNH L66 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đáng kinh ngạc ở chỗ người mẹ không hề ở cố định một chỗ: cứ vài ngày một lần, nàng lại cẩn thận ngậm từng đứa con vào gáy để chuyển sang hang mới nhằm xóa sạch dấu vết mùi hương khỏi kẻ săn mồi.". Bố cục: nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari nhẹ nhàng ngậm gáy chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari nhỏ bé đang ngoan ngoãn co bốn chân, băng qua bãi cỏ cao dưới ánh nắng sớm.
```
</details>

<details><summary>L67</summary>

```text
HÌNH L67 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Phải đợi đến khi đàn con cứng cáp ở tuần thứ sáu đến tuần thứ tám, sư tử mẹ mới chính thức đưa các con quay trở lại ra mắt toàn bộ bầy đàn.". Bố cục: nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari dẫn đàn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari nhỏ từ khe đá bước ra đồng cỏ rộng, nơi các cô dì sư tử cái khác đang tiến lại đón chào.
```
</details>

<details><summary>L68</summary>

```text
HÌNH L68 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoảnh khắc ấy mở ra một trong những cảnh tượng ấm áp nhất của thế giới hoang dã: bởi sư tử cái trong cùng một bầy thường sinh con gần như cùng một thời điểm, chúng lập nên một nhà trẻ khổng lồ ngoài trời.". Bố cục: Nhóm ba nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari nằm quây thành vòng tròn giữa trảng cỏ, bao bọc bảy tám chú chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari đang nô đùa và bú sữa chung vô cùng đầm ấm.
```
</details>

<details><summary>L69</summary>

```text
HÌNH L69 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mọi bà mẹ đều sẵn sàng cho con của chị em mình bú sữa chung, trông chừng lũ nhỏ khi các thành viên khác đi săn, tạo nên hệ thống nuôi con tập thể bền chặt hiếm thấy trong giới thú ăn thịt.". Bố cục: chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari hai chú sư tử con nằm gối đầu lên chân nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari không phải mẹ ruột, xung quanh có các bạn nhỏ khác đang vờn đuôi nhau.
```
</details>

<details><summary>L70</summary>

```text
HÌNH L70 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và bạn biết món đồ chơi yêu thích nhất của những chú sư tử con 8 tuần tuổi là gì không? Chính là cái chùm lông ở đầu đuôi của mấy ông bố sư tử đực to xác đang cố gắng đánh một giấc trưa ngon lành!". Bố cục: chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari tinh nghịch chồm lên vồ lấy chùm đuôi của chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng, khiến ông bố to lớn giật mình mở một bên mắt với vẻ bất lực hài hước.
```
</details>

<details><summary>L71</summary>

```text
HÌNH L71 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mấy trò cắn tai, rình mò rồi nhảy bổ vào lưng nhau trông thì vô hại và đáng yêu hết sức, nhưng thực chất đó là những bài học đầu tiên về kỹ thuật giữ thăng bằng, bám cổ con mồi và phối hợp nhóm.". Bố cục: Hai chú chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari lăn tròn trên bãi cát vàng vờn bắt nhau đầy hào hứng, kèm mũi tên chú thích nhỏ chỉ động tác tập vồ của thợ săn tương lai.
```
</details>

<details><summary>L72</summary>

```text
HÌNH L72 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Này đứng yên nào, tớ đang tập làm thợ săn số một của thảo nguyên đấy! Đợi vài mùa mưa nữa xem, chiếc đuôi của bố cũng không thoát nổi cú vồ thần sầu này đâu!". Bố cục: chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari giương cặp móng nhỏ xíu tự hào đứng trên hòn đá thấp, mắt sáng lấp lánh đầy mơ mộng ngây thơ.
```
</details>

<details><summary>L73</summary>

```text
HÌNH L73 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng tuổi thơ thần tiên giữa nhà trẻ thảo nguyên ấy lại mong manh hơn bất cứ ai có thể tưởng tượng, bởi thống kê thực địa cho thấy gần 80% sư tử con sẽ không qua nổi tuổi 2 năm.". Bố cục: Biểu đồ mười hình bóng sư tử con trên trang sổ tay, trong đó tám hình mờ dần màu xám và chỉ còn hai hình rực rỡ màu vàng đồng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L74</summary>

```text
HÌNH L74 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Kẻ thù đầu tiên là nạn đói mỗi mùa khô kéo dài, khi các đàn linh dương đầu bò di cư xa hàng trăm cây số và trên bàn tiệc bầy đàn, sư tử đực trưởng thành luôn ăn trước còn sư tử con thường chỉ được ăn phần cuối cùng.". Bố cục: Bữa ăn căng thẳng giữa mùa khô nứt nẻ: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng gầm nhẹ giữ phần thịt lớn, còn đàn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari nhỏ bé chỉ biết rụt rè đứng nhìn từ xa.
```
</details>

<details><summary>L75</summary>

```text
HÌNH L75 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngoài ra, linh cẩu đốm, báo hoa mai, trăn đá và cả những đàn trâu rừng hung dữ luôn rình rập bất kỳ giây phút lơ là nào khi các bà mẹ buộc phải rời hang đi săn xa.". Bố cục: Hình minh họa góc tối đầy hiểm nguy: bóng linh cẩu đốm và trâu rừng lấp ló sau lùm cây rậm gần nơi đàn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari đang trú ẩn.
```
</details>

<details><summary>L76</summary>

```text
HÌNH L76 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng thảm kịch tàn khốc nhất trong cuộc đời một chú Sư Tử Châu Phi non lại không đến từ linh cẩu hay cơn đói, mà đến từ chính đồng loại của chúng khi quyền lực bầy đàn đổi chủ.". Bố cục: Hai bóng sư tử đực ngoại lai khổng lồ tiến vào lãnh thổ trong ánh chiều đỏ rực, phía sau là bóng sư tử chủ bầy cũ đang tháo chạy; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L77</summary>

```text
HÌNH L77 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong công trình kinh điển năm 1983, hai nhà sinh học Craig Packer và Anne Pusey đã giải mã hiện tượng gây chấn động mang tên giết con non khi lật đổ bầy đàn.". Bố cục: Trang sách khoa học The American Naturalist năm 1983 mở ra với biểu đồ chu kỳ sinh sản của sư tử cái sau khi thay chủ bầy; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L78</summary>

```text
HÌNH L78 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bởi một liên minh sư tử đực mới chiếm được bầy trung bình chỉ giữ được ngai vàng khoảng hai đến 3 năm trước khi bị kẻ trẻ hơn đánh bại, nên mỗi tháng trôi qua với chúng đều là cuộc chạy đua với thời gian.". Bố cục: Đồng hồ cát đo nhiệm kỳ hai đến ba năm ngắn ngủi của một vị vua sư tử đực đặt cạnh vương miện vẽ nét mực cổ điển; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L79</summary>

```text
HÌNH L79 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu để sư tử cái tiếp tục nuôi đàn con nhỏ của vị vua cũ suốt gần 2 năm, những kẻ thắng trận sẽ mất sạch cơ hội truyền lại dòng gen của chính mình.". Bố cục: Sơ đồ thời gian sinh học: nuôi con cũ mất 18 đến 24 tháng đối lập với chu kỳ động dục lại chỉ sau vài tuần; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L80</summary>

```text
HÌNH L80 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Do đó, những kẻ xâm nhập mới sẽ tìm cách loại bỏ toàn bộ đàn con dưới 9 tháng tuổi để kích thích các bà mẹ nhanh chóng bước vào chu kỳ sinh sản mới chỉ sau vài tuần lễ.". Bố cục: nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari giận dữ gầm gừ chắn ngang trước mặt đàn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari nhỏ bé để liều mình bảo vệ con khỏi bóng tối của kẻ ngoại lai đang tiến gần.
```
</details>

<details><summary>L81</summary>

```text
HÌNH L81 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng các bà mẹ sư tử cái không hề cam chịu thụ động: chúng thường liên kết quyết liệt để bảo vệ con, thậm chí sẵn sàng dẫn đàn con lớn trốn biệt khỏi bầy hoặc dùng chiến thuật giao phối giả để đánh lừa kẻ chiếm đóng.". Bố cục: Ba nàng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari sát cánh tạo thành lá chắn thép bảo vệ đàn chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari đang rút nhanh vào rặng cây rậm phía sau.
```
</details>

<details><summary>L82</summary>

```text
HÌNH L82 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Những chú sư tử con nào may mắn sống sót qua tất cả cơn giông tố ấy đến năm 2 tuổi sẽ bước vào bước ngoặt chia ly đau lòng nhất của cuộc đời.". Bố cục: Hai chú sư tử choai hai tuổi đứng ở ngã ba đường thảo nguyên: con cái quay về phía gia đình, con đực nhìn ra chân trời xa xăm.
```
</details>

<details><summary>L83</summary>

```text
HÌNH L83 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các cô con gái hầu hết sẽ được giữ lại ở cùng mẹ, dì và chị em để kế thừa lãnh thổ suốt đời, trở thành trái tim vững chãi của bầy đàn qua nhiều thế hệ.". Bố cục: nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari trưởng thành âu yếm cọ đầu vào cô con gái trẻ tuổi bên cạnh đàn chị em đông đúc trên bãi cỏ vàng.
```
</details>

<details><summary>L84</summary>

```text
HÌNH L84 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngược lại, những chàng trai trẻ mới lớn vừa nhú chút lông bờm quanh cổ sẽ bị chính cha chú trong bầy gầm gừ xua đuổi không thương tiếc khỏi quê hương!". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng oai nghiêm gầm đuổi hai chú sư tử đực trẻ mới nhú bờm bước ra khỏi ranh giới bụi cỏ của bầy cũ.
```
</details>

<details><summary>L85</summary>

```text
HÌNH L85 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Quy luật nghe có vẻ phũ phàng ấy thực chất là cơ chế thiên tài của tự nhiên nhằm ngăn chặn giao phối cận huyết và giữ cho dòng nước màu Sư Tử Châu Phi luôn khỏe mạnh qua hàng ngàn thế hệ.". Bố cục: Sơ đồ di truyền mũi tên xanh cho thấy sư tử đực trẻ di chuyển sang các bầy xa để trao đổi gen đa dạng; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L86</summary>

```text
HÌNH L86 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Từ khoảnh khắc rời khỏi vòng tay mẹ, những chàng trai trẻ chính thức bước vào kiếp sống lang bạt đầy sóng gió mà các nhà sinh học gọi là giai đoạn du mục — hay nomad.". Bố cục: Hai chú sư tử đực trẻ bờm lơ thơ bước đi cô độc qua vùng đồng cỏ khô cằn rộng lớn dưới bầu trời xám bạc.
```
</details>

<details><summary>L87</summary>

```text
HÌNH L87 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không có bầy đàn hỗ trợ săn mồi, không có vùng đất an toàn để ngủ yên, chúng buộc phải lần mò trên những hành lang hẹp giữa biên giới của các lãnh chúa trưởng thành hung dữ.". Bố cục: Bản đồ các vùng lãnh thổ kín mít của bầy lớn, với đường nét đứt ngoằn ngoèo nhỏ xíu là lối đi lén lút của nhóm du mục nomad; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L88</summary>

```text
HÌNH L88 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Họ phải học cách tự săn những con mồi nhỏ lẻ, thậm chí cướp thịt từ linh cẩu hoặc báo săn, và sống trong cảnh nơm nớp lo sợ bị các ông vua địa phương phát hiện đánh đuổi.". Bố cục: Hai chàng sư tử du mục trẻ gầy gò thận trọng đi ven lòng suối cạn, tai vểnh lên nghe ngóng từng tiếng động nhỏ.
```
</details>

<details><summary>L89</summary>

```text
HÌNH L89 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chính trong những năm tháng gian khổ nhất ấy, tình huynh đệ sắt đá ra đời: những anh em ruột hoặc những kẻ lang thang cùng cảnh ngộ kết thành liên minh để nương tựa nhau sinh tồn.". Bố cục: Ba chú sư tử đực trẻ cọ đầu chào nhau thắm thiết dưới ánh hoàng hôn, kết nên một liên minh sinh tử mới.
```
</details>

<details><summary>L90</summary>

```text
HÌNH L90 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chúng cùng nhau tập luyện qua từng cuộc chạm trán, cơ bắp ngày càng vạm vỡ, tiếng gầm dần trầm xuống đầy nội lực và bộ bờm quanh cổ bắt đầu mọc dày rậm rạp khi chạm mốc bốn đến năm tuổi.". Bố cục: Trình tự bốn bước trưởng thành vẽ liền mạch: từ chú chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari lốm đốm, sư tử choai bờm thưa, chàng du mục rắn rỏi đến chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng bờm đen uy nghiêm.
```
</details>

<details><summary>L91</summary>

```text
HÌNH L91 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi hội đủ sức mạnh và sự ăn ý, liên minh du mục sẽ chọn thời cơ thách thức một ông vua đã già yếu để chiếm lấy bầy đàn đầu tiên — chính thức khép lại vòng lặp nghiệt ngã của quyền lực thảo nguyên.". Bố cục: Hai liên minh sư tử đực đối đầu trực diện trên triền đồi bụi mù trong ánh bình minh rực cháy; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L92</summary>

```text
HÌNH L92 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu một chú sư tử đực làm chủ bầy sống được đến 10 hay 12 tuổi ngoài tự nhiên đã là kỳ tích, trong khi sư tử cái nhờ được bầy đàn che chở có thể thọ tới 15 hay 10 sáu tuổi.". Bố cục: Biểu đồ cột tuổi thọ ngoài tự nhiên so sánh sư tử đực 10 đến 12 năm và sư tử cái 15 đến 16 năm; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L93</summary>

```text
HÌNH L93 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đằng sau hình ảnh oai vệ ấy là cả một cỗ máy sinh học tinh vi được tự nhiên chế tạo suốt nửa triệu năm để sinh tồn giữa vùng đất khắc nghiệt nhất châu Phi.". Bố cục: Phác thảo cơ thể chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng với các điểm đánh dấu giải phẫu cổ họng, bộ bờm, hàm răng và bàn chân cơ bắp.
```
</details>

<details><summary>L94</summary>

```text
HÌNH L94 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy bước vào Chương Bốn để mổ xẻ toàn bộ kho siêu vũ khí của Sư Tử Châu Phi: từ bí mật dây thanh quản vuông tạo ra tiếng gầm chấn động 8km, cho đến cái bẫy nhiệt chết người của bộ bờm đen!". Bố cục: nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari mở bản vẽ giải phẫu chi tiết đặt cạnh kính lúp đồng và máy đo âm thanh cổ điển.
```
</details>

<details><summary>L95</summary>

```text
HÌNH L95 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu có một âm thanh đủ sức khiến sống lưng của cả con người hiện đại cũng phải lạnh toát giữa màn đêm yên tĩnh, thì đó chính là tiếng gầm rền vang của Sư Tử Châu Phi.". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng ngửa cổ gầm hết cỡ trên mỏm đá đêm, các vòng sóng âm sắc nét màu vàng lửa lan rộng ra khắp khung tranh.
```
</details>

<details><summary>L96</summary>

```text
HÌNH L96 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Âm lượng tiếng gầm ở cự ly gần có thể đạt tới 114 dB — tương đương tiếng một chiếc máy cưa xích gào rú ngay sát tai — và truyền đi xa tới 8km giữa đồng cỏ phẳng lặng!". Bố cục: Sơ đồ đo cường độ âm thanh so sánh tiếng gầm sư tử 114 dB với máy cưa xích và đường sóng âm vươn xa 8km trên thảo nguyên; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L97</summary>

```text
HÌNH L97 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng bạn có bao giờ tự hỏi: tại sao mèo nhà, báo săn hay báo sư tử dù có phổi khỏe đến mấy cũng chỉ kêu meo meo hoặc rít lên, còn sư tử lại tạo ra được âm trầm rung chuyển mặt đất như vậy không?". Bố cục: Tranh so sánh trực quan mèo nhà kêu meo meo nhẹ nhàng cạnh chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng phát ra làn sóng âm trầm dày đặc uy lực.
```
</details>

<details><summary>L98</summary>

```text
HÌNH L98 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Câu trả lời đã được nhóm nhà khoa học Sarah Klemuk, Tobias Riede và Ingo Titze công bố năm 2011 trên tạp chí PLoS ONE sau khi giải phẫu chi tiết thanh quản của sư tử và hổ.". Bố cục: Trang hồ sơ nghiên cứu PLoS ONE năm 2011 với bản vẽ giải phẫu cắt lớp cổ họng và thanh quản sư tử tỉ mỉ như tranh y khoa cổ; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>L99</summary>

```text
HÌNH L99 (16:9 ngang, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong khi hầu hết các loài động vật có vú sở hữu dây thanh quản dạng hình tam giác mỏng dễ rung ở tần số cao, thì dây thanh quản của sư tử lại mang hình vuông phẳng và cực kỳ dày đầy mỡ đàn hồi!". Bố cục: Hình phóng đại so sánh mặt cắt dây thanh quản hình tam giác của thú thường bên trái và dây thanh quản hình vuông phẳng dày của sư tử bên phải; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>S01</summary>

```text
HÌNH S01 (DỌC 9:16, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Bạn có biết tại sao sư tử đực bờm càng đen sẫm lại càng được sư tử cái mê mẩn, nhưng chính chiếc bờm ấy lại là bản án mùa hè khủng khiếp nhất?!". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng đứng kiêu hãnh giữa nắng gắt thảo nguyên với bộ bờm đen dày óng ánh, bên cạnh là ánh mắt ngưỡng mộ của nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari.
```
</details>

<details><summary>S02</summary>

```text
HÌNH S02 (DỌC 9:16, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Năm 2002, hai nhà khoa học Peyton West và Craig Packer đã đặt những con sư tử giả với màu bờm khác nhau ngay giữa vườn quốc gia Serengeti!". Bố cục: nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari đứng nấp sau bụi cỏ ghi chép khi nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari bước thẳng về phía mô hình sư tử bờm đen sẫm bỏ qua mô hình bờm vàng nhạt.
```
</details>

<details><summary>S03</summary>

```text
HÌNH S03 (DỌC 9:16, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Kết quả gây bất ngờ: bờm càng đen chứng tỏ nồng độ testosterone càng cao, sức chiến đấu càng khỏe và con cái sinh ra có tỷ lệ sống sót vượt trội!". Bố cục: Sơ đồ so sánh hai biểu tượng bờm vàng và bờm đen với cột chỉ số sức khỏe và tỷ lệ sống sót của đàn con tăng vọt bên bờm đen; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>S04</summary>

```text
HÌNH S04 (DỌC 9:16, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Nhưng cái giá phải trả cực kỳ đắt đỏ: màu đen hấp thụ nhiệt mặt trời như mặc áo phao mùa hè giữa chảo lửa châu Phi, làm thân nhiệt tăng vọt và giảm chất lượng tinh trùng!". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng nằm thở hổn hển dưới bóng cây keo với chiếc quạt lá nhỏ, cột nhiệt kế màu đỏ bên cạnh vọt lên sát đỉnh!
```
</details>

<details><summary>S05</summary>

```text
HÌNH S05 (DỌC 9:16, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Chưa hết đâu! Ngoài đời thực còn có liên minh 6 anh em sư tử Mapogo từng thống trị cả vùng Sabi Sand suốt 6 năm liền và đổi luật chơi của cả thảo nguyên!". Bố cục: nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari đứng trên mỏm đá cao dưới ánh hoàng hôn đỏ rực, sáu bóng hình uy nghiêm nhìn xuống vùng thảo nguyên rộng lớn.
```
</details>

<details><summary>S06</summary>

```text
HÌNH S06 (DỌC 9:16, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Chưa kể bí mật tiếng gầm 114 dB vang xa 8km, lý do chúng thích săn đêm không trăng, và phát minh đèn chớp cứu cả đàn bò của cậu bé 11 tuổi!". Bố cục: Bức tranh ghép mảnh sổ tay thực địa gồm sóng âm tiếng gầm 114 dB, mặt trăng khuyết tối và bóng đèn LED sáng rực của cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari; KHÔNG vẽ nhân vật sư tử chính ở khung này, chỉ vẽ đúng sơ đồ, bản đồ, đồ họa khoa học hoặc bối cảnh được mô tả.
```
</details>

<details><summary>S07</summary>

```text
HÌNH S07 (DỌC 9:16, Vintage African Safari Field-Journal & Golden Savanna Storybook Ink và nhân vật chú Sư Tử Châu Phi đực oai vệ bờm đen nâu ánh vàng đồng, biểu cảm hài hước và cuốn hút, nét vẽ sổ tay thực địa safari nền trắng tinh; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Nhưng liệu giữa thế giới hiện đại chỉ còn hơn 20.000 cá thể, Vua Thảo Nguyên có giữ được vương miện của mình? Hãy bấm vào video tài liệu toàn tập bên dưới để xem trọn hành trình!". Bố cục: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng cùng nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari và chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari đứng trên mỏm đá đón ánh bình minh vàng óng, mở ra trang sách tài liệu toàn tập.
```
</details>

<details><summary>_first_long</summary>

```text
Tạo hình ảnh (cảnh 1/233 của video YouTube về Sư Tử Châu Phi). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách tranh minh họa vẽ tay đặc trưng cho chủ đề, nét mực sắc nét, màu sắc tương phản cuốn hút, tối giản giàu tính biểu tượng khoa học; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú Sư Tử Châu Phi đực trưởng thành oai vệ với bộ bờm dày màu nâu đen ánh vàng đồng, khuôn mặt sắc sảo biểu cảm giàu cảm xúc, vẽ theo phong cách sổ tay thực địa safari nét mực nâu ấm màu nước vàng thảo nguyên trên nền trắng tinh. Nhân vật phụ cố định: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng; nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari; chú Sư Tử Con bé nhỏ lông vàng lốm đốm tròn nâu dễ thương, đôi mắt to tròn tò mò đầy sức sống, nét vẽ sổ tay thực địa safari; nhóm sáu anh em sư tử đực liên minh Mapogo vạm vỡ bờm sẫm với vết sẹo chiến đấu đầy uy quyền, nét vẽ sổ tay thực địa safari; cặp sư tử đực không bờm vùng Tsavo thân hình rắn rỏi bí ẩn dưới ánh trăng đêm, nét vẽ sổ tay thực địa safari; cậu bé người Maasai mười một tuổi mặc áo choàng sọc đỏ truyền thống cầm chiếc đèn LED nhấp nháy nối bình ắc quy, nụ cười thông minh, nét vẽ sổ tay thực địa safari; nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari. 
```
</details>

<details><summary>_first_shorts</summary>

```text
Tạo hình ảnh (cảnh 1/7 của video YouTube Shorts về Sư Tử Châu Phi). QUY CHUẨN CHUNG cho mọi cảnh: tỉ lệ DỌC 9:16; phong cách tranh minh họa vẽ tay đặc trưng cho chủ đề, nét mực sắc nét, màu sắc tương phản cuốn hút, tối giản giàu tính biểu tượng khoa học; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú Sư Tử Châu Phi đực trưởng thành oai vệ với bộ bờm dày màu nâu đen ánh vàng đồng, khuôn mặt sắc sảo biểu cảm giàu cảm xúc, vẽ theo phong cách sổ tay thực địa safari nét mực nâu ấm màu nước vàng thảo nguyên trên nền trắng tinh. Nhân vật phụ: chú Sư Tử Châu Phi đực trưởng thành bờm đen dày oai nghiêm ánh mắt sắc bén, nét vẽ sổ tay thực địa safari màu nước vàng đồng; nàng Sư Tử Cái Châu Phi đầu đàn thân hình thon gọn cơ bắp dẻo dai màu vàng cát, ánh mắt quyết đoán thông minh, nét vẽ sổ tay thực địa safari; nhà làm phim tài liệu thực địa mặc áo khoác kaki safari có túi hộp, đội mũ rộng vành và đeo ống nhòm đồng, tay cầm cuốn sổ ghi chép, nét vẽ sổ tay thực địa safari. 
```
</details>

## 7. SEO

- **title:** Sư Tử Châu Phi Toàn Tập: Từ Tiếng Gầm 114 dB Đến Liên Minh Mapogo Ngoài Đời Thực
- **hook_paragraph:** Phim tài liệu toàn tập về Sư Tử Châu Phi (Panthera leo): đi trọn hành trình từ lúc chào đời trong hang đá kopje, bí mật tiến hóa cùng sư tử hang tiền sử, cái giá đắt của chiếc bờm đen, chiến thuật săn đêm không trăng, cho đến những câu chuyện có thật chấn động ngoài đời như Liên minh 6 anh em Mapogo, cặp sư tử Tsavo 1898, chú sư tử Christian và phát minh Lion Lights của cậu bé 11 tuổi người Maasai.
- **question:** Trong toàn bộ những câu chuyện có thật về Sư Tử Châu Phi hôm nay — Liên minh Mapogo, cặp Tsavo 1898, chú sư tử Christian hay cậu bé Richard Turere — câu chuyện nào khiến bạn ấn tượng nhất? Và bạn muốn tập phim tài liệu toàn tập tiếp theo kể trọn đời loài vật nào?
- **next_teaser:** Phim Tài Liệu Toàn Tập #02 sẽ đưa bạn đến một đế chế hoang dã huyền thoại khác!
- **shorts_title:** Bờm Sư Tử Càng Đen Càng Mạnh... Nhưng Lại Gánh Một Cái Giá Cực Đắt?! 🦁🔥 #độngvật #sưtửchâuphi
- **shorts_desc:** Nghiên cứu trên tạp chí Science (West & Packer 2002) chứng minh sư tử bờm đen cực kỳ quyến rũ bạn đời nhưng lại chịu nóng khủng khiếp giữa thảo nguyên châu Phi! Xem bản phim tài liệu toàn tập để khám phá trọn đời Vua Thảo Nguyên và Liên minh Mapogo ngoài đời thực.
- **bullets:** Huyền thoại có thật ngoài đời: Liên minh 6 anh em Mapogo thống trị Sabi Sand (2006-2012) · Tiến hóa cổ đại: Sư tử hang Á-Âu Panthera spelaea và Sư tử Mỹ Panthera atrox · Vòng đời khốc liệt: 110 ngày thai kỳ, 80% sư tử con không qua tuổi trưởng thành và kiếp du mục nomad · Giải phẫu siêu vũ khí: Tiếng gầm 114 dB vang 8km từ dây thanh quản vuông và bí mật bờm đen (West & Packer 2002) · Chiến thuật săn đêm không trăng (Packer 2011) và những câu chuyện chấn động: Tsavo 1898, Christian, Cecil và Richard Turere
- **tags:** sư tử châu phi, su tu chau phi, phim tài liệu động vật, liên minh mapogo, sư tử tsavo 1898, chú sư tử christian, bờm đen sư tử, sư tử trèo cây ishasha, richard turere lion lights, thế giới động vật hoang dã, vẽ chuyện hoang dã, tập 61

## 8. Lệnh tái tạo tập này (theo thứ tự)

```bash
python src/episode/pipeline.py check  projects/tap-61-su-tu-chau-phi
python src/episode/pipeline.py tts    projects/tap-61-su-tu-chau-phi     # chạy nền; part đã có trong audio/vs/ được giữ
python src/episode/pipeline.py align  projects/tap-61-su-tu-chau-phi     # match >= 0.9 mỗi chương
python src/episode/pipeline.py spec   projects/tap-61-su-tu-chau-phi     # phải in 'spec OK'
python scripts/audit_beats.py projects/tap-61-su-tu-chau-phi              # Image reuse: {} ; mọi hold 3-15s
python src/episode/pipeline.py render projects/tap-61-su-tu-chau-phi --force
python scripts/beat_sheet.py projects/tap-61-su-tu-chau-phi               # xem renders/beat_audit/sceneXX.jpg
python scripts/hum_probe.py projects/tap-61-su-tu-chau-phi/audio/shorts.wav projects/tap-61-su-tu-chau-phi/renders/tap-61-su-tu-chau-phi_shorts.mp4
python src/episode/pipeline.py qa     projects/tap-61-su-tu-chau-phi
python src/episode/pipeline.py seo    projects/tap-61-su-tu-chau-phi
python src/episode/episode_doc.py     projects/tap-61-su-tu-chau-phi
```
