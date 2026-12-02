# TẬP 60 — LINH CẨU ĐỐM · TÀI LIỆU SẢN XUẤT ĐẦY ĐỦ (`tap-60-linh-cau-dom`)

> Tài liệu sinh tự động từ dữ liệu thật của tập bằng `python src/episode/episode_doc.py projects/tap-60-linh-cau-dom`.
> Dùng nó làm **khuôn mẫu đối chiếu** khi làm lại/làm tập mới: mỗi câu thoại ↔ 1 hình ↔ 1 prompt ↔ sticker chỉ đúng chi tiết.
> Quy trình chuẩn: `.agents/skills/core/episode-production/SKILL.md` · Hướng dẫn tổng: `docs/QUY_TRINH_SAN_XUAT_TAP_CHUAN.md`.

> **Format kể chuyện:** `F6` · **Persona giọng:** `ong_trum` (`docs/strategy/FORMAT_KE_CHUYEN.md`, `docs/HE_THONG_GIONG_DOC_DA_PHONG_CACH.md`).

## 1. Tổng quan & kết quả

| Mục | Giá trị |
|---|---|
| Con vật | Linh Cẩu Đốm |
| Tiêu đề YouTube | Linh Cẩu Đốm: Đế Chế Nữ Quyền & Con Đực Thấp Hơn Con Non?! \| Tập 60 |
| Video dài | `renders/tap-60-linh-cau-dom_long.mp4` — 8:53.9 (533.9s) |
| Shorts | `renders/tap-60-linh-cau-dom_shorts.mp4` — 0:40.7 (40.7s) |
| Thumbnail | `renders/tap-60-linh-cau-dom_thumbnail.jpg` |
| Số hình | dài 51 beat / 48 ảnh riêng; Shorts 11 beat |
| Giọng | VoiceStudio OmniVoice, clone `assets/voice_refs/adam_funny_ep1.wav`, speed 1.05, steps 32, **tempo dài 1.12**, Shorts tempo tự tính (≥ 0.96) |
| Thời lượng tối thiểu video dài | 08:30.0 (TASTE-61) |

## 2. Nhân vật & quy chuẩn hình

Prompt mở đầu chat Gemini (quy chuẩn chung + nhân vật cố định) đã dùng thật:

```text
Tạo hình ảnh (cảnh 1/48 của video YouTube về Linh Cẩu Đốm). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Đế Chế Nữ Quyền Đồng Cỏ Châu Phi & Bảng Sơ Đồ Gia Tộc Hoàng Kim (Savannah Matriarchy Crest & Bone-Crusher Ink): nét vẽ châm biếm vương giả sắc bén phối tông vàng đất đồng cỏ châu Phi, đỏ nhung hoàng gia, vương miện mẫu hệ và sơ đồ thứ bậc gia tộc; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia. Nhân vật phụ cố định: cô trợ lý gia tộc cầm bảng sơ đồ kim tự tháp quyền lực và máy tính bảng; cụ già râu trắng cầm quyển sách tranh hoạt hình sư tử cổ điển tò mò; chú nhân vật hoạt hình ngơ ngác đeo kính lúp nhìn viên phấn trắng thắc mắc. 
```

Prompt các hình sau theo mẫu: `HÌNH Lxx (16:9 ngang, cùng quy chuẩn comic 2D whiteboard và cùng nhân vật …; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "<câu>". Bố cục: <TRÁI/GIỮA/PHẢI, ai làm gì, biểu cảm, đạo cụ hình ảnh hóa con số>`

## 3. Lời đọc đưa vào VoiceStudio (nguyên văn, có tag cảm xúc)

Tag chỉ dành cho giọng đọc, **không bao giờ hiện trên phụ đề** (pipeline tự bỏ). Số đọc bằng chữ, phụ đề hiện số qua `display_fix`.

### scene01 — ĐẾ CHẾ BÀ TRÙM ĐỒNG CỎ CHÂU PHI
*Thẻ chương:* CON ĐỰC TRƯỞNG THÀNH THẤP HƠN CON NON

*Badge:* `LUẬT ĐẾ CHẾ #1` · *mood mặc định:* `nghiem_trang_gia`

**Part 0** → `audio/vs/scene01_p0.wav` (245 ký tự) · mood `nghiem_trang_gia`

```text
Chào mừng quý vị bước vào kỳ án khép lại chùm mười tập tuyệt mật: Đế Chế Nữ Quyền quyền lực nhất đồng cỏ châu Phi! Quên hình ảnh mấy con vật gầy gò lén lút ăn thừa trong phim hoạt hình ngày xưa đi, bởi hôm nay ngai vàng thuộc về Bà Trùm thực sự!
```
**Part 1** → `audio/vs/scene01_p1.wav` (177 ký tự) · mood `hao_hung`

```text
[surprise-oh] Xin trân trọng kính cẩn cúi đầu trước nữ hoàng gia tộc: Linh Cẩu Đốm — hay trong thế giới ngầm đồng cỏ savanna phải gọi trang trọng bằng mật danh: Bà Trùm Đồng Cỏ!
```
**Part 2** → `audio/vs/scene01_p2.wav` (248 ký tự) · mood `don_dap`

```text
Ở đế chế của Bà Trùm Đồng Cỏ, mọi quy tắc gia trưởng thông thường đều bị lật ngược hoàn toàn một cách triệt để nhất vương quốc thú ăn thịt! Mỗi đàn linh cẩu đốm có thể quy tụ tới gần tám mươi thành viên hoạt động chặt chẽ như một tập đoàn gia đình!
```
**Part 3** → `audio/vs/scene01_p3.wav` (206 ký tự) · mood `hao_hung`

```text
Và luật sắt số một của tập đoàn này mới gây sốc tận óc: BẤT KỲ CON CÁI NÀO — kể cả cô ả xếp hạng bét nhất trong hàng ngũ phái nữ — đều mặc nhiên ngồi ở chiếu trên so với con đực khỏe mạnh đẹp trai nhất đàn!
```
**Part 4** → `audio/vs/scene01_p4.wav` (111 ký tự) · 🎭 cameo `co_tro_ly`

```text
Cô trợ lý ơi, thế còn mấy chú linh cẩu đực trưởng thành to lớn có được tôn trọng hơn lũ con nít mới đẻ không ạ?
```
**Part 5** → `audio/vs/scene01_p5.wav` (290 ký tự) · mood `bi_hai`

```text
[laughter] Dạ thưa ngài, hoàn toàn KHÔNG luôn ạ! Khi lớn khoảng hai đến ba năm, con đực phải xách ba lô rời bầy mẹ đi xin gia nhập bầy mới! Và ở gia tộc mới, anh đực trưởng thành ấy bị đẩy xuống ĐÁY BẢNG XẾP HẠNG — tức là thấp kém hơn cả một chú nhóc con non mới tập đi của gia tộc chủ nhà!
```
**Part 6** → `audio/vs/scene01_p6.wav` (188 ký tự) · mood `don_dap`

```text
Thậm chí thứ hạng xã hội của con non được thừa kế thẳng từ vị thế bà mẹ: con gái của Nữ Hoàng vừa sinh ra đã nghiễm nhiên đứng trên đầu toàn bộ các anh đực lớn tuổi hơn mình hàng chục lần!
```
**Part 7** → `audio/vs/scene01_p7.wav` (208 ký tự) · mood `hao_hung`

```text
Hơn thế nữa, nếu xếp hai giới lên bàn cân, Bà Trùm Đồng Cỏ cái trưởng thành nặng tới khoảng sáu mươi lăm đến tám mươi ki-lô-gam — to con, vai rộng và hung hãn vượt trội hoàn toàn so với cánh mày râu cùng đàn!
```
**Part 8** → `audio/vs/scene01_p8.wav` (176 ký tự) · mood `hao_hung`

```text
Chế độ xã hội mẫu hệ chia tách rồi tái hợp của Bà Trùm Đồng Cỏ thông minh tới mức các thành viên tách nhóm nhỏ đi tuần tra rồi tụ hợp lại bảo vệ ranh giới lãnh thổ cực kỳ ăn ý!
```

### scene02 — HORMONE BÀO THAI & KỲ ÁN GIẢI PHẪU
*Thẻ chương:* CẤU TẠO ĐỘC NHẤT ĐỂ KIỂM SOÁT HOÀN TOÀN

*Badge:* `BÍ MẬT NỘI TIẾT` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene02_p0.wav` (167 ký tự) · mood `tram_bi_an`

```text
Bây giờ mời cả hội đồng giở trang hồ sơ tối mật số hai để lý giải: điều gì đã rèn giũa nên những bà trùm đồng cỏ cứng rắn và quyền uy bậc nhất thế giới động vật có vú?
```
**Part 1** → `audio/vs/scene02_p1.wav` (269 ký tự) · mood `nghiem_trang_gia`

```text
Nghiên cứu nội tiết học cho thấy ngay từ khi còn nằm trong bụng mẹ, các bào thai linh cẩu cái đã được tắm trong nồng độ nội tiết tố nam mạnh mẽ vượt trội! Liều hormone đặc biệt đó thúc đẩy cơ bắp ngực vai phát triển vạm vỡ và tính cách quyết đoán ngay từ thuở lọt lòng!
```
**Part 2** → `audio/vs/scene02_p2.wav` (237 ký tự) · mood `tram_bi_an`

```text
Điều gây ngã ngửa nhất cho hàng thế hệ nhà sinh học suốt nhiều thế kỷ chính là cấu trúc cơ quan sinh dục ngoài kỳ lạ bậc nhất tự nhiên của cô nàng Bà Trùm Đồng Cỏ: thoạt nhìn bên ngoài, bộ phận đó kéo dài giống hệt hình dạng của con đực!
```
**Part 3** → `audio/vs/scene02_p3.wav` (207 ký tự) · mood `bi_hai`

```text
Thậm chí trong suốt hàng trăm năm xưa, ngay cả các học giả nổi tiếng cũng từng nhìn nhầm tưởng nhầm loài linh cẩu đốm có hai giới lẫn lộn vì không phân biệt nổi đâu là anh đực đâu là chị cái bằng mắt thường!
```
**Part 4** → `audio/vs/scene02_p4.wav` (288 ký tự) · mood `hao_hung`

```text
Cấu tạo đặc biệt ấy đóng vai trò hai trong một cực kỳ lợi hại: vừa dùng trong nghi thức chào hỏi kiểm tra thứ bậc cực kỳ khắt khe mỗi khi thành viên gặp lại nhau, vừa giúp cô nàng kiểm soát tuyệt đối quyền lựa chọn bạn đời — KHÔNG một anh đực nào có thể ép buộc nếu nữ hoàng không đồng ý!
```
**Part 5** → `audio/vs/scene02_p5.wav` (273 ký tự) · mood `am_ap`

```text
Tuy nhiên, cái giá phải trả cho quyền lực tuyệt đối ấy vô cùng khắc nghiệt khi lâm bồn: tỷ lệ rủi ro ở lần sinh đầu tiên của linh cẩu mẹ khá cao, bù lại sữa của Bà Trùm Đồng Cỏ thuộc hàng giàu đạm và chất béo bậc nhất trong bộ thú ăn thịt để nuôi lũ con lớn nhanh như thổi!
```
**Part 6** → `audio/vs/scene02_p6.wav` (136 ký tự) · mood `am_ap`

```text
Vì thế mỗi chú con non lớn lên trong hang cộng đồng được bảo vệ và chăm bẵm kỹ lưỡng hàng năm trời mới có đủ bản lĩnh thống trị đồng cỏ!
```
**Part 7** → `audio/vs/scene02_p7.wav` (208 ký tự) · mood `am_ap`

```text
Đáng khâm phục hơn cả là giai đoạn chăm con kéo dài tới mười hai đến mười tám tháng trời: mỗi chú con non chỉ cần cai sữa muộn để học đủ kỹ năng săn mồi và ghi nhớ vị thế gia tộc trước khi bước ra trường đời!
```
**Part 8** → `audio/vs/scene02_p8.wav` (193 ký tự) · mood `hao_hung`

```text
Các bà mẹ hoàng tộc còn truyền lại cho con gái quyền ưu tiên khi cùng xúm lại bên con mồi lớn — giúp thế hệ tiểu thư linh cẩu giữ vững vị thế thượng đẳng ngay từ lúc chập chững bước ra đồng cỏ!
```

### scene03 — TỰ ĐI SĂN 80% & MÀN ĐÒI NỢ SƯ TỬ
*Thẻ chương:* SƯ TỬ MỚI LÀ KẺ HAY CƯỚP MỒI CỦA LINH CẨU?!

*Badge:* `MINH OAN SĂN MỒI` · *mood mặc định:* `don_dap`

**Part 0** → `audio/vs/scene03_p0.wav` (155 ký tự) · 🎭 cameo `ong_gia_ke`

```text
Này Bà Trùm ơi, trên phim hoạt hình Vua Sư Tử ông thấy bầy linh cẩu toàn rình rập lượm đồ ăn thừa thiu thối với chầu chực cướp mồi của sư tử thôi mà cháu?!
```
**Part 1** → `audio/vs/scene03_p1.wav` (184 ký tự) · mood `bi_hai`

```text
[laughter] Cụ ơi, đó là vụ vu oan thế kỷ do phim hoạt hình nhào nặn đấy ạ! Thực địa khoa học suốt hàng chục năm tại đồng cỏ châu Phi đã lật ngược hoàn toàn sổ sách cho Bà Trùm Đồng Cỏ!
```
**Part 2** → `audio/vs/scene03_p2.wav` (196 ký tự) · mood `don_dap`

```text
[surprise-wa] Thống kê chuẩn xác chứng minh: khoảng sáu mươi đến tám mươi phần trăm toàn bộ thức ăn của bầy Bà Trùm Đồng Cỏ là DO CHÍNH BẦY TỰ TỔ CHỨC ĐI SĂN TƯƠI SỐNG chứ chẳng hề chờ đợi ai hết!
```
**Part 3** → `audio/vs/scene03_p3.wav` (260 ký tự) · mood `hao_hung`

```text
Đừng coi thường vóc dáng vai cao mông dốc trông hơi lù đù kia nhé: đôi tim phổi ngoại cỡ cho phép Bà Trùm Đồng Cỏ chạy rượt đuổi liên tục ở tốc độ sáu mươi ki-lô-mét mỗi giờ trên quãng đường dài nhiều cây số cho đến khi linh dương đầu bò hay ngựa vằn kiệt sức!
```
**Part 4** → `audio/vs/scene03_p4.wav` (194 ký tự) · mood `tram_bi_an`

```text
Và cú sốc lật mặt thật sự mới nằm ở mối quan hệ giữa sư tử và linh cẩu: ban ngày người ta hay thấy bầy sư tử đông đúc xua đuổi linh cẩu khỏi xác mồi, rồi đinh ninh linh cẩu đi ăn trộm của sư tử!
```
**Part 5** → `audio/vs/scene03_p5.wav` (229 ký tự) · mood `don_dap`

```text
Sự thật lúc đêm xuống khi ít máy quay theo dõi mới gây ngã ngửa: trong nhiều trường hợp, CHÍNH BẦY LINH CẨU ĐỐM là người vất vả săn hạ con mồi trước, rồi mấy anh chị sư tử to xác nghe tiếng hú liền chạy tới cướp trắng giữa đường!
```
**Part 6** → `audio/vs/scene03_p6.wav` (219 ký tự) · mood `hao_hung`

```text
Tất nhiên khi đủ quân số áp đảo bốn năm chọi một, chị em Bà Trùm Đồng Cỏ hoàn toàn đủ gan vây quanh gầm gừ đòi lại công bằng trước cả sư tử cái — một cuộc giằng co quyền lực không phân thắng bại suốt hàng triệu năm qua!
```
**Part 7** → `audio/vs/scene03_p7.wav` (193 ký tự) · mood `nghiem_trang_gia`

```text
Chưa kể trong những cuộc đụng độ với đàn chó hoang châu Phi hay báo đốm đơn lẻ, chỉ một cái nhăn nheo mép của Bà Trùm Đồng Cỏ cũng đủ khiến đối thủ vội vã nhường bàn tiệc để bảo toàn tính mạng!
```
**Part 8** → `audio/vs/scene03_p8.wav` (181 ký tự) · mood `don_dap`

```text
Hơn thế nữa, khả năng săn mồi ban đêm bằng đôi mắt tinh tường và sức bền tim mạch đáng kinh ngạc cho phép bầy Bà Trùm Đồng Cỏ rượt đuổi liên tục nhiều ki-lô-mét mà không hề hụt hơi!
```

### scene04 — ĂN SẠCH CẢ XƯƠNG TRẮNG GIÀU CANXI
*Thẻ chương:* PHÂN MÀU TRẮNG NHƯ PHẤN BẢNG?!

*Badge:* `HÀM NGHIỀN XƯƠNG` · *mood mặc định:* `hao_hung`

**Part 0** → `audio/vs/scene04_p0.wav` (174 ký tự) · mood `hao_hung`

```text
Mở kho vũ khí dưới hầm đế chế để chiêm ngưỡng cỗ máy nghiền phế liệu hạng nặng khiến sư tử cũng phải chào thua của Bà Trùm Đồng Cỏ: BỘ HÀM NGHIỀN XƯƠNG MỘT NGÀN MỘT TRĂM PSI!
```
**Part 1** → `audio/vs/scene04_p1.wav` (294 ký tự) · mood `don_dap`

```text
Trong khi sư tử và báo chỉ rỉa thịt nạc rồi bỏ lại bộ xương ống cứng như đá cho kiến ăn, thì bàn tiệc của Bà Trùm Đồng Cỏ mới thực sự bắt đầu ở giai đoạn đó! Chiếc hộp sọ hình vòm đặc biệt kết hợp cặp răng hàm to dày như búa tạ dễ dàng cắn vỡ đôi xương đùi của một con hươu cao cổ trưởng thành!
```
**Part 2** → `audio/vs/scene04_p2.wav` (252 ký tự) · mood `nghiem_trang_gia`

```text
Không dừng lại ở hàm răng búa tạ, axit trong dạ dày của Bà Trùm Đồng Cỏ mạnh khủng khiếp tới mức tiêu hóa trọn vẹn toàn bộ khoáng chất trong xương cốt lẫn tủy béo bên trong — kể cả các vi khuẩn gây bệnh chết người từ xác thối cũng bị tiêu diệt sạch sẽ!
```
**Part 3** → `audio/vs/scene04_p3.wav` (126 ký tự) · 🎭 cameo `chu_ngo_ngac`

```text
Ủa bà trùm ơi, vậy nếu ăn sạch cả một rổ xương ống cứng nhắc như thế thì lúc đi vệ sinh đầu ra trông nó ra hình thù gì vậy ạ?!
```
**Part 4** → `audio/vs/scene04_p4.wav` (260 ký tự) · mood `bi_hai`

```text
[laughter] Câu hỏi vừa táo bạo vừa chuẩn khoa học luôn anh bạn ngơ ngác ơi! Chính vì hấp thụ lượng lớn canxi từ xương động vật không tiêu hóa hết ở dạng bột trắng, nên sản phẩm đầu ra của Bà Trùm Đồng Cỏ có màu TRẮNG TINH như những viên phấn viết bảng vậy đấy!
```
**Part 5** → `audio/vs/scene04_p5.wav` (252 ký tự) · mood `am_ap`

```text
Còn những thứ siêu cứng đầu như búi lông hay móng guốc thì sao? Dạ dày của ngài cuộn gọn thành cục rồi khạc ra ngoài nhẹ nhàng, biến Bà Trùm Đồng Cỏ thành đội ngũ công nhân dọn dẹp vệ sinh dịch tễ số một giữ cho cả đồng cỏ châu Phi sạch bóng bệnh dịch!
```
**Part 6** → `audio/vs/scene04_p6.wav` (193 ký tự) · mood `tram_bi_an`

```text
Thậm chí về mặt phân loại tiến hóa, nhiều người cứ tưởng linh cẩu là họ hàng nhà chó sói — nhưng kỳ thực tổ tiên của nó lại gần gũi với họ cầy hương và cầy mangut thuộc nhánh giống mèo hơn đấy!
```
**Part 7** → `audio/vs/scene04_p7.wav` (197 ký tự) · mood `don_dap`

```text
Thậm chí chỉ trong vòng hai mươi lăm phút ngắn ngủi, một đàn linh cẩu đốm trưởng thành có thể giải quyết sạch sẽ cả xác một con ngựa vằn nặng hàng tạ mà chẳng để sót lại khúc xương nào cho kền kền!
```
**Part 8** → `audio/vs/scene04_p8.wav` (169 ký tự) · mood `nghiem_trang_gia`

```text
Bộ răng tiền hàm lớn hình chóp nón của Bà Trùm Đồng Cỏ được bảo vệ bởi cấu trúc men răng xoắn đặc biệt giúp phân tán lực nén cực mạnh tránh bị nứt mẻ khi cắn xương cứng!
```

### scene05 — GIẢI MÃ TIẾNG CƯỜI KHÚC KHÍCH 2010
*Thẻ chương:* KHÔNG CƯỜI VUI MÀ ĐANG CĂNG THẲNG

*Badge:* `MẬT MÃ ÂM THANH` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene05_p0.wav` (166 ký tự) · mood `tram_bi_an`

```text
Đã bao giờ bạn nghe thấy tiếng cười khanh khách rợn gáy của Bà Trùm Đồng Cỏ vang vọng giữa đêm châu Phi rồi tự hỏi: bộ lũ này đang kể chuyện hài trêu chọc con mồi à?!
```
**Part 1** → `audio/vs/scene05_p1.wav` (170 ký tự) · mood `nghiem_trang_gia`

```text
[surprise-oh] Bản phân tích âm học năm hai ngàn không trăm mười đã giải mã sạch sẽ mật mã bí ẩn đó: tiếng 'cười khúc khích' kia HOÀN TOÀN KHÔNG PHẢI tiếng cười vui sướng!
```
**Part 2** → `audio/vs/scene05_p2.wav` (217 ký tự) · mood `don_dap`

```text
Cao độ và nhịp ngắt quãng trong chuỗi âm thanh ấy mã hóa chính xác tuổi tác, vị thế trong gia tộc... và mức độ CĂNG THẲNG hoặc BỰC BỘI của cá thể đang phát ra tiếng kêu khi bị tranh giành miếng ăn hay gặp kẻ thù mạnh!
```
**Part 3** → `audio/vs/scene05_p3.wav` (186 ký tự) · mood `bi_hai`

```text
Giống như một thông điệp báo động khẩn cấp giữa đám đông hỗn loạn vậy: anh nào thấp cổ bé họng bị chen lấn mất phần thịt liền ré lên tiếng cười cao vút để cầu viện hoặc xin nhường đường!
```
**Part 4** → `audio/vs/scene05_p4.wav` (256 ký tự) · mood `hao_hung`

```text
Ngoài tiếng 'cười căng thẳng', gia tộc Bà Trùm Đồng Cỏ còn sở hữu cả bộ từ điển với hơn chục loại âm thanh giao tiếp phức tạp — đặc biệt là tiếng hú 'whoop' trầm bổng vang xa tới tận năm ki-lô-mét xuyên đêm tối để gọi bầy tập hợp bảo vệ biên giới lãnh thổ!
```
**Part 5** → `audio/vs/scene05_p5.wav` (225 ký tự) · mood `hao_hung`

```text
Về trí thông minh xã hội, các thí nghiệm giải câu đố hợp tác còn chứng minh Bà Trùm Đồng Cỏ biết phối hợp kéo dây đôi cùng lúc giỏi ngang ngửa thậm chí nhỉnh hơn cả nhiều loài linh trưởng trong việc giải quyết vấn đề tập thể!
```
**Part 6** → `audio/vs/scene05_p6.wav` (166 ký tự) · mood `am_ap`

```text
Thế nên thay vì cười cợt cái biệt danh 'kẻ cười đêm', các nhà khoa học ngày nay dành sự tôn trọng tối đa cho bộ não đầy toan tính chiến lược của gia tộc nữ quyền này!
```
**Part 7** → `audio/vs/scene05_p7.wav` (182 ký tự) · mood `tram_bi_an`

```text
Và ngay cả chiếc mũi siêu thính hay đôi tai tròn to như cái đĩa thu âm trên đầu ngài cũng là công cụ dò tìm âm thanh săn mồi hoàn hảo xuyên qua màn đêm tối thẫm của savanna châu Phi!
```
**Part 8** → `audio/vs/scene05_p8.wav` (183 ký tự) · mood `don_dap`

```text
Nhờ mạng lưới tình báo âm thanh nhạy bén suốt năm ki-lô-mét đó, hiếm có cuộc đột kích nào của sư tử hay đối thủ lạ mặt lọt qua được hàng rào cảnh giới của đại gia tộc Bà Trùm Đồng Cỏ!
```

### scene06 — CHÀO KẾT BÀ TRÙM & ĐẤU TRƯỜNG TẬP 61
*Thẻ chương:* ĐẠI HỘI SINH TỒN TẬP 61 CHỜ ĐÓN

*Badge:* `BẾ MẠC CHÙM TẬP` · *mood mặc định:* `am_ap`

**Part 0** → `audio/vs/scene06_p0.wav` (315 ký tự) · mood `am_ap`

```text
Khép lại Tập sáu mươi và trọn vẹn hành trình mười tuyệt phẩm từ Tập năm mươi mốt tới Tập sáu mươi! Bà Trùm Đồng Cỏ Linh Cẩu Đốm xứng đáng được minh oan hoàn toàn: từ nữ hoàng mẫu hệ công bằng nghiêm khắc, thợ săn tốc độ sáu mươi cây số giờ cho tới hàm nghiền xương một ngàn một trăm PSI và bộ não tập thể siêu việt!
```
**Part 1** → `audio/vs/scene06_p1.wav` (262 ký tự) · mood `am_ap`

```text
Trong suốt mười tập vừa qua từ Rắn Hổ Mang Chúa, Cá Sấu Nước Mặn, Cá Voi Xanh, Rồng Komodo, Megalodon, Tê Tê, Cá Mập Trắng, Đại Bàng Harpy, Tắc Kè Hoa cho tới Linh Cẩu Đốm hôm nay — bạn ấn tượng với chiến binh nào nhất? Hãy bình luận ngay ở dưới để bỏ phiếu nhé!
```
**Part 2** → `audio/vs/scene06_p2.wav` (211 ký tự) · mood `hao_hung`

```text
[surprise-oh] KHOAN ĐÃ! Cánh cổng đấu trường khổng lồ của Tập sáu mươi mốt sắp sửa mở toang để đón ĐẠI HỘI SINH TỒN TỐI THƯỢNG — nơi mười quán quân khét tiếng nhất bước vào vòng chung kết loại trực tiếp sinh tử!
```
**Part 3** → `audio/vs/scene06_p3.wav` (218 ký tự) · mood `hao_hung`

```text
Nếu nhốt những quái kiệt đỉnh cao nhất mọi môi trường vào cùng một đấu trường giả định, ai sẽ trụ lại cuối cùng trên đỉnh vương miện tiến hóa? Đừng quên nhấn theo dõi để đón chờ ĐẠI HỘI SINH TỒN ở Tập sáu mươi mốt nhé!
```

### Shorts → `audio/vs/shorts.wav`

```text
[surprise-oh] Có một xã hội động vật kỳ lạ tới mức con đực trưởng thành oai vệ lại có địa vị... thấp kém hơn cả một đứa trẻ con non mới đẻ! Chào mừng đến với đế chế nữ quyền của Linh Cẩu Đốm trên đồng cỏ châu Phi! Ở đây, mọi con cái đều to lớn và nắm trọn quyền lực tối thượng — ngay cả cô nàng xếp bét trong bầy vẫn đứng trên con đực mạnh nhất đàn! [laughter] Khi con đực trưởng thành chuyển sang bầy mới, anh ta lập tức bị đẩy xuống cuối bảng xếp hạng, phải xếp hàng ăn sau cả lũ con non của gia tộc chủ nhà! Và quên định kiến chỉ ăn xác thối đi nhé: thực tế bầy Linh Cẩu Đốm tự đi săn tới sáu mươi đến tám mươi phần trăm thức ăn ở tốc độ sáu mươi ki-lô-mét mỗi giờ, còn hàm răng một ngàn một trăm PSI nghiền nát cả xương trắng canxi luôn đấy!
```

**Whisper prompt:** `Linh Cẩu Đốm, Bà Trùm Đồng Cỏ, nữ quyền, Crocuta crocuta, 1100 PSI, 60 phần trăm, 80 phần trăm, 60km/h, canxi, giả dương vật, Đại Hội Sinh Tồn`

**display_fix (chữ đọc → chữ hiện trên phụ đề):**

| Lời đọc | Phụ đề |
|---|---|
| Tập sáu mươi | Tập 60 |
| Tập sáu mươi mốt | Tập 61 |
| sáu mươi mốt | 61 |
| sáu mươi | 60 |
| năm mươi | 50 |
| sáu mươi phần trăm | 60% |
| bảy mươi phần trăm | 70% |
| tám mươi phần trăm | 80% |
| sáu mươi ki-lô-mét mỗi giờ | 60km/h |
| một ngàn một trăm PSI | 1.100 PSI |
| mười phần trăm | 10% |
| ba con | 3 con |
| tám mươi con | 80 con |
| một trăm | 100 |
| hai con | 2 con |
| bốn con | 4 con |
| một hai | 1-2 |
| mười con | 10 |
| năm hai ngàn không trăm mười | năm 2010 |
| hai ngàn không trăm mười | 2010 |
| hai đến ba năm | 2-3 năm |
| năm ki-lô-mét | 5km |
| sáu mươi lăm | 65 |
| tám mươi | 80 |
| bốn mươi lăm | 45 |
| hàng triệu năm | hàng triệu năm |
| trăm năm | trăm năm |
| KHÔNG một | KHÔNG 1 |
| bốn năm | 4-5 |
| MỘT NGÀN MỘT TRĂM PSI | 1.100 PSI |
| tám mươi ki-lô-gam | 80kg |
| sáu mươi lăm đến tám mươi ki-lô-gam | 65-80kg |
| mười hai đến mười tám tháng | 12-18 tháng |
| hai mươi lăm phút | 25 phút |

## 4. Phân cảnh video dài — từng beat

Cột *Lời thoại lúc hình hiện* lấy từ `audio/long_words_fixed.json` (đúng những chữ giọng đọc nói khi hình trên màn hình). Sticker: `giá trị · nhãn · bên/y · target[x,y]` (tỉ lệ 0..1 trên ảnh gốc, là điểm mũi tên chỉ vào).

### scene01 · ĐẾ CHẾ BÀ TRÙM ĐỒNG CỎ CHÂU PHI · 92.6s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:11.5 (11.5s) | L01 | Chào mừng quý vị bước vào kỳ án khép lại chùm mười tập tuyệt mật: Đế Chế Nữ Quyền quyền lực nhất đồng cỏ châu Phi! Quên hình ảnh mấy con vật gầy gò lén lút ăn thừa trong phim hoạt hình ngày xưa đi, bởi hôm nay ngai vàng thuộc về Bà Trùm thực sự! |  | Khán phòng ngai vàng đồng cỏ châu Phi: rèm nhung đỏ hoàng gia mở ra phô diễn chiếc ngai vàng rực rỡ trên thảm cỏ savanna. KHÔNG có cô linh cẩu đốm đội vương miện vàng trong cảnh này. |
| b02 | 00:11.5–00:21.1 (9.6s) | L02 | Xin trân trọng kính cẩn cúi đầu trước nữ hoàng gia tộc: Linh Cẩu Đốm — hay trong thế giới ngầm đồng cỏ savanna phải gọi trang trọng bằng mật danh: Bà Trùm Đồng Cỏ! |  | cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia vạm vỡ bước lên ngai vàng đội vương miện hoàng gia oai phong giữa vòng tràng pháo tay của đồng cỏ châu Phi. |
| b03 | 00:21.1–00:32.9 (11.7s) | L03 | Ở đế chế của Bà Trùm Đồng Cỏ, mọi quy tắc gia trưởng thông thường đều bị lật ngược hoàn toàn một cách triệt để nhất vương quốc thú ăn thịt! Mỗi đàn linh cẩu đốm có thể quy tụ tới gần 80 thành viên hoạt động chặt chẽ như một tập đoàn gia đình! | **ĐÀN 80 CON** · tập đoàn nữ quyền lớn · L/320 · [0.45, 0.5] | Tòa nhà trụ sở tập đoàn gia tộc khổng lồ có tới 80 thành viên linh cẩu đốm đứng xếp hàng trật tự dưới quyền điều hành của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia. |
| b04 | 00:32.9–00:43.6 (10.8s) | L04 | Và luật sắt số một của tập đoàn này mới gây sốc tận óc: BẤT KỲ CON CÁI NÀO — kể cả cô ả xếp hạng bét nhất trong hàng ngũ phái nữ — đều mặc nhiên ngồi ở chiếu trên so với con đực khỏe mạnh đẹp trai nhất đàn! |  | Bảng kim tự tháp quyền lực: ngay cả cô linh cẩu cái đứng cuối bậc nữ vẫn ngồi ghế VIP bên trên anh chàng linh cẩu đực cơ bắp đứng ở bậc dưới. |
| b05 | 00:43.6–00:49.3 (5.7s) | L05 | Cô trợ lý ơi, thế còn mấy chú linh cẩu đực trưởng thành to lớn có được tôn trọng hơn lũ con nít mới đẻ không ạ? |  | BÊN TRÁI cô trợ lý gia tộc cầm bảng sơ đồ kim tự tháp quyền lực và máy tính bảng chỉ bảng xếp hạng thắc mắc; BÊN PHẢI hình ảnh anh linh cẩu đực to lớn ngó nhìn nhóm con non bé xíu. KHÔNG có cô linh cẩu đốm đội vương miện vàng trong cảnh này. |
| b06 | 00:49.3–01:03.4 (14.1s) | L06 | Dạ thưa ngài, hoàn toàn KHÔNG luôn ạ! Khi lớn khoảng 2-3 năm, con đực phải xách ba lô rời bầy mẹ đi xin gia nhập bầy mới! Và ở gia tộc mới, anh đực trưởng thành ấy bị đẩy xuống ĐÁY BẢNG XẾP HẠNG — tức là thấp kém hơn cả một chú nhóc con non mới tập đi của gia tộc chủ nhà! |  | Cảnh hài hước: anh linh cẩu đực trưởng thành đeo ba lô đi xin gia nhập bầy mới liền bị đẩy xuống cuối hàng nhường chỗ cho chú nhóc con non mới tập đi. |
| b07 | 01:03.4–01:12.4 (9.0s) | L07 | Thậm chí thứ hạng xã hội của con non được thừa kế thẳng từ vị thế bà mẹ: con gái của Nữ Hoàng vừa sinh ra đã nghiễm nhiên đứng trên đầu toàn bộ các anh đực lớn tuổi hơn mình hàng chục lần! |  | Bé linh cẩu non con của Nữ Hoàng đội vương miện tí hon ngồi kiêu hãnh trên vai cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia cao hơn cả các chú đực trưởng thành. |
| b08 | 01:12.4–01:23.3 (10.9s) | L08 | Hơn thế nữa, nếu xếp hai giới lên bàn cân, Bà Trùm Đồng Cỏ cái trưởng thành nặng tới khoảng 65-80kg — to con, vai rộng và hung hãn vượt trội hoàn toàn so với cánh mày râu cùng đàn! | **CÁI 80KG** · to khỏe hơn con đực · R/330 · [0.6, 0.5] | Trên bàn cân quyền lực: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia nặng 65-80kg vai vạm vỡ cao lớn vượt trội hẳn so với bạn đực đứng bên cạnh. |
| b09 | 01:23.3–01:32.6 (9.3s) | L09 | Chế độ xã hội mẫu hệ chia tách rồi tái hợp của Bà Trùm Đồng Cỏ thông minh tới mức các thành viên tách nhóm nhỏ đi tuần tra rồi tụ hợp lại bảo vệ ranh giới lãnh thổ cực kỳ ăn ý! |  | Sơ đồ mạng lưới tách nhóm và hợp đàn bảo vệ biên giới savanna cực kỳ ăn ý của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia. |

### scene02 · HORMONE BÀO THAI & KỲ ÁN GIẢI PHẪU · 98.7s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:08.4 (8.4s) | L10 | Bây giờ mời cả hội đồng giở trang hồ sơ tối mật số hai để lý giải: điều gì đã rèn giũa nên những bà trùm đồng cỏ cứng rắn và quyền uy bậc nhất thế giới động vật có vú? |  | Hồ sơ tối mật sinh học mở ra trên bàn đá hoàng gia giải thích nguồn gốc bản lĩnh nữ vương của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia. |
| b02 | 00:08.4–00:21.1 (12.7s) | L11 | Nghiên cứu nội tiết học cho thấy ngay từ khi còn nằm trong bụng mẹ, các bào thai linh cẩu cái đã được tắm trong nồng độ nội tiết tố nam mạnh mẽ vượt trội! Liều hormone đặc biệt đó thúc đẩy cơ bắp ngực vai phát triển vạm vỡ và tính cách quyết đoán ngay từ thuở lọt lòng! |  | Phòng xét nghiệm hormone: biểu đồ nội tiết tố tăng vọt rực rỡ tạo nên cơ bắp vai vạm vỡ và khí chất quyết đoán của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia. |
| b03 | 00:21.1–00:32.7 (11.6s) | L12 | Điều gây ngã ngửa nhất cho hàng thế hệ nhà sinh học suốt nhiều thế kỷ chính là cấu trúc cơ quan sinh dục ngoài kỳ lạ bậc nhất tự nhiên của cô nàng Bà Trùm Đồng Cỏ: thoạt nhìn bên ngoài, bộ phận đó kéo dài giống hệt hình dạng của con đực! |  | Bản vẽ giải phẫu sinh học lịch sử khiến các bác sĩ thú y thời xưa bối rối cầm kính lúp gãi đầu so sánh hai giới giống hệt nhau. KHÔNG có cô linh cẩu đốm đội vương miện vàng trong cảnh này. |
| b04 | 00:32.7–00:43.0 (10.2s) | L13 | Thậm chí trong suốt hàng trăm năm xưa, ngay cả các học giả nổi tiếng cũng từng nhìn nhầm tưởng nhầm loài linh cẩu đốm có hai giới lẫn lộn vì không phân biệt nổi đâu là anh đực đâu là chị cái bằng mắt thường! |  | Cuốn sách cổ đóng dấu chấm hỏi khi hàng thế hệ học giả nhìn hai cá thể linh cẩu đốm y hệt nhau không phân biệt nổi bằng mắt thường. KHÔNG có cô linh cẩu đốm đội vương miện vàng trong cảnh này. |
| b05 | 00:43.0–00:50.2 (7.2s) | L14 | Cấu tạo đặc biệt ấy đóng vai trò hai trong một cực kỳ lợi hại: vừa dùng trong nghi thức chào hỏi kiểm tra thứ bậc cực kỳ khắt khe mỗi khi thành |  | Nghi lễ chào hỏi nghiêm trang của bầy linh cẩu: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia nắm trọn quyền lựa chọn bạn đời giơ thẻ veto từ chối thẳng thừng nếu không ưng ý. |
| b06 | 00:50.2–00:58.0 (7.8s) | L14 | viên gặp lại nhau, vừa giúp cô nàng kiểm soát tuyệt đối quyền lựa chọn bạn đời — KHÔNG 1 anh đực nào có thể ép buộc nếu nữ hoàng không đồng ý! |  | Nghi lễ chào hỏi nghiêm trang của bầy linh cẩu: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia nắm trọn quyền lựa chọn bạn đời giơ thẻ veto từ chối thẳng thừng nếu không ưng ý. |
| b07 | 00:58.0–01:11.4 (13.3s) | L15 | Tuy nhiên, cái giá phải trả cho quyền lực tuyệt đối ấy vô cùng khắc nghiệt khi lâm bồn: tỷ lệ rủi ro ở lần sinh đầu tiên của linh cẩu mẹ khá cao, bù lại sữa của Bà Trùm Đồng Cỏ thuộc hàng giàu đạm và chất béo bậc nhất trong bộ thú ăn thịt để nuôi lũ con lớn nhanh như thổi! |  | Góc ấm áp bên hang mẹ con: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia cho hai chú con non bú dòng sữa béo ngậy giàu đạm dinh dưỡng giúp con non lớn nhanh như thổi. |
| b08 | 01:11.4–01:18.2 (6.8s) | L16 | Vì thế mỗi chú con non lớn lên trong hang cộng đồng được bảo vệ và chăm bẵm kỹ lưỡng hàng năm trời mới có đủ bản lĩnh thống trị đồng cỏ! |  | Đàn con non linh cẩu đốm vui chơi an toàn trước cửa hang cộng đồng được cả gia tộc cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia che chở bảo vệ. |
| b09 | 01:18.2–01:28.3 (10.2s) | L17 | Đáng khâm phục hơn cả là giai đoạn chăm con kéo dài tới 12-18 tháng trời: mỗi chú con non chỉ cần cai sữa muộn để học đủ kỹ năng săn mồi và ghi nhớ vị thế gia tộc trước khi bước ra trường đời! |  | cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia mẹ chăm sóc con non tận 12-18 tháng dạy bài học sinh tồn và giữ vị thế trong đàn. |
| b10 | 01:28.3–01:38.7 (10.3s) | L18 | Các bà mẹ hoàng tộc còn truyền lại cho con gái quyền ưu tiên khi cùng xúm lại bên con mồi lớn — giúp thế hệ tiểu thư linh cẩu giữ vững vị thế thượng đẳng ngay từ lúc chập chững bước ra đồng cỏ! |  | cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia mẹ trao vương miện ưu tiên bên bàn tiệc cho con gái nhỏ trước ánh mắt kính nể của cả đàn. |

### scene03 · TỰ ĐI SĂN 80% & MÀN ĐÒI NỢ SƯ TỬ · 90.0s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:08.7 (8.7s) | L19 | Này Bà Trùm ơi, trên phim hoạt hình Vua Sư Tử ông thấy bầy linh cẩu toàn rình rập lượm đồ ăn thừa thiu thối với chầu chực cướp mồi của sư tử thôi mà cháu?! |  | BÊN TRÁI cụ già râu trắng cầm quyển sách tranh hoạt hình sư tử cổ điển tò mò cầm quyển truyện tranh cũ vẽ bầy linh cẩu gầy ốm rình sau lưng sư tử; BÊN PHẢI bảng minh oan tỏa sáng. |
| b02 | 00:08.7–00:17.7 (9.0s) | L20 | Cụ ơi, đó là vụ vu oan thế kỷ do phim hoạt hình nhào nặn đấy ạ! Thực địa khoa học suốt hàng chục năm tại đồng cỏ châu Phi đã lật ngược hoàn toàn sổ sách cho Bà Trùm Đồng Cỏ! |  | cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia đóng dấu mộc đỏ 'VU OAN' thẳng lên cuốn kịch bản phim hoạt hình cũ giữa đồng cỏ savanna. |
| b03 | 00:17.7–00:26.5 (8.9s) | L21 | Thống kê chuẩn xác chứng minh: khoảng 60 đến 80% toàn bộ thức ăn của bầy Bà Trùm Đồng Cỏ là DO CHÍNH BẦY TỰ TỔ CHỨC ĐI SĂN TƯƠI SỐNG chứ chẳng hề chờ đợi ai hết! | **TỰ SĂN 80%** · lật ngược án ăn thừa · L/330 · [0.5, 0.5] | Biểu đồ bánh thực địa rực sáng cho thấy bầy cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia tự tổ chức đi săn tươi sống tới 60-80% toàn bộ thực đơn hàng ngày. |
| b04 | 00:26.5–00:40.4 (13.8s) | L22 | Đừng coi thường vóc dáng vai cao mông dốc trông hơi lù đù kia nhé: đôi tim phổi ngoại cỡ cho phép Bà Trùm Đồng Cỏ chạy rượt đuổi liên tục ở tốc độ 60km/h trên quãng đường dài nhiều cây số cho đến khi linh dương đầu bò hay ngựa vằn kiệt sức! | **60 KM/H** · sức bền vượt đường dài · R/330 · [0.6, 0.5] | cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia bung sức bền đôi tim phổi ngoại cỡ chạy nước rút dài hơi đạt 60km/h rượt đuổi theo đàn linh dương đầu bò. |
| b05 | 00:40.4–00:49.8 (9.4s) | L23 | Và cú sốc lật mặt thật sự mới nằm ở mối quan hệ giữa sư tử và linh cẩu: ban ngày người ta hay thấy bầy sư tử đông đúc xua đuổi linh cẩu khỏi xác mồi, rồi đinh ninh linh cẩu đi ăn trộm của sư tử! |  | Bức ảnh ban ngày dễ gây hiểu lầm: bầy sư tử đứng bên con mồi còn bầy linh cẩu đứng ngoài khiến người xem đoán sai. |
| b06 | 00:49.8–01:00.7 (10.9s) | L24 | Sự thật lúc đêm xuống khi ít máy quay theo dõi mới gây ngã ngửa: trong nhiều trường hợp, CHÍNH BẦY LINH CẨU ĐỐM là người vất vả săn hạ con mồi trước, rồi mấy anh chị sư tử to xác nghe tiếng hú liền chạy tới cướp trắng giữa đường! |  | Camera ban đêm phanh phui cảnh bầy cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia tự tay hạ mồi xong xuôi thì anh sư tử to xác chạy tới tranh giành trắng trợn. |
| b07 | 01:00.7–01:12.3 (11.6s) | L25 | Tất nhiên khi đủ quân số áp đảo 4-5 chọi một, chị em Bà Trùm Đồng Cỏ hoàn toàn đủ gan vây quanh gầm gừ đòi lại công bằng trước cả sư tử cái — một cuộc giằng co quyền lực không phân thắng bại suốt hàng triệu năm qua! |  | Đội hình bốn năm chị em cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia sát cánh gầm gừ đòi lại công bằng trước sư tử cái tạo thế giằng co ngang ngửa. |
| b08 | 01:12.3–01:21.4 (9.1s) | L26 | Chưa kể trong những cuộc đụng độ với đàn chó hoang châu Phi hay báo đốm đơn lẻ, chỉ một cái nhăn nheo mép của Bà Trùm Đồng Cỏ cũng đủ khiến đối thủ vội vã nhường bàn tiệc để bảo toàn tính mạng! |  | cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia chỉ nhăn mép một cái đã khiến chú báo đốm và bầy chó hoang vội vã lùi bước nhường đường. |
| b09 | 01:21.4–01:30.0 (8.6s) | L27 | Hơn thế nữa, khả năng săn mồi ban đêm bằng đôi mắt tinh tường và sức bền tim mạch đáng kinh ngạc cho phép bầy Bà Trùm Đồng Cỏ rượt đuổi liên tục nhiều ki-lô-mét mà không hề hụt hơi! |  | Đôi mắt sáng rực trong đêm của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia dẫn đầu cuộc truy đuổi dẻo dai dưới ánh trăng châu Phi. |

### scene04 · ĂN SẠCH CẢ XƯƠNG TRẮNG GIÀU CANXI · 93.9s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:09.5 (9.5s) | L28 | Mở kho vũ khí dưới hầm đế chế để chiêm ngưỡng cỗ máy nghiền phế liệu hạng nặng khiến sư tử cũng phải chào thua của Bà Trùm Đồng Cỏ: BỘ HÀM NGHIỀN XƯƠNG 1.100 PSI! | **1.100 PSI** · hàm nghiền xương thép · L/320 · [0.5, 0.5] | Kho vũ khí hầm đế chế: hộp sọ hình vòm đặc biệt và cặp răng hàm búa tạ của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia phát sáng áp suất 1.100 PSI. |
| b02 | 00:09.5–00:23.2 (13.7s) | L29 | Trong khi sư tử và báo chỉ rỉa thịt nạc rồi bỏ lại bộ xương ống cứng như đá cho kiến ăn, thì bàn tiệc của Bà Trùm Đồng Cỏ mới thực sự bắt đầu ở giai đoạn đó! Chiếc hộp sọ hình vòm đặc biệt kết hợp cặp răng hàm to dày như búa tạ dễ dàng cắn vỡ đôi xương đùi của một con hươu cao cổ trưởng thành! |  | TRÁI sư tử chê khúc xương ống cứng bỏ đi; PHẢI cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia cắn vỡ đôi khúc xương đùi hươu cao cổ ngon lành rôm rốp. |
| b03 | 00:23.2–00:34.9 (11.7s) | L30 | Không dừng lại ở hàm răng búa tạ, axit trong dạ dày của Bà Trùm Đồng Cỏ mạnh khủng khiếp tới mức tiêu hóa trọn vẹn toàn bộ khoáng chất trong xương cốt lẫn tủy béo bên trong — kể cả các vi khuẩn gây bệnh chết người từ xác thối cũng bị tiêu diệt sạch sẽ! |  | Phim X-quang dạ dày axit siêu mạnh của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia phân giải sạch sẽ xương cốt thành khoáng chất và tiêu diệt vi khuẩn gây bệnh. |
| b04 | 00:34.9–00:41.9 (7.0s) | L31 | Ủa bà trùm ơi, vậy nếu ăn sạch cả một rổ xương ống cứng nhắc như thế thì lúc đi vệ sinh đầu ra trông nó ra hình thù gì vậy ạ?! |  | BÊN TRÁI là chú nhân vật hoạt hình ngơ ngác đeo kính lúp nhìn viên phấn trắng thắc mắc giơ ngón tay gãi đầu thắc mắc tò mò; BÊN PHẢI là dấu chấm hỏi lớn đặt cạnh khúc xương trắng. KHÔNG có cô linh cẩu đốm đội vương miện vàng trong cảnh này. |
| b05 | 00:41.9–00:54.7 (12.9s) | L32 | Câu hỏi vừa táo bạo vừa chuẩn khoa học luôn anh bạn ngơ ngác ơi! Chính vì hấp thụ lượng lớn canxi từ xương động vật không tiêu hóa hết ở dạng bột trắng, nên sản phẩm đầu ra của Bà Trùm Đồng Cỏ có màu TRẮNG TINH như những viên phấn viết bảng vậy đấy! |  | Cảnh hài hước: bên cạnh hộp phấn viết bảng trắng tinh là mô hình minh họa viên canxi trắng muốt từ chế độ ăn xương của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia. |
| b06 | 00:54.7–01:07.0 (12.3s) | L33 | Còn những thứ siêu cứng đầu như búi lông hay móng guốc thì sao? Dạ dày của ngài cuộn gọn thành cục rồi khạc ra ngoài nhẹ nhàng, biến Bà Trùm Đồng Cỏ thành đội ngũ công nhân dọn dẹp vệ sinh dịch tễ số một giữ cho cả đồng cỏ châu Phi sạch bóng bệnh dịch! |  | cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia đeo tạp dề đội mũ công nhân vệ sinh đồng cỏ dọn sạch sẽ mọi tàn dư bệnh dịch giữ savanna xanh sạch đẹp. |
| b07 | 01:07.0–01:16.5 (9.5s) | L34 | Thậm chí về mặt phân loại tiến hóa, nhiều người cứ tưởng linh cẩu là họ hàng nhà chó sói — nhưng kỳ thực tổ tiên của nó lại gần gũi với họ cầy hương và cầy mangut thuộc nhánh giống mèo hơn đấy! |  | Cây gia phả tiến hóa thú vị: gạch dấu X nối tới chó sói, vẽ đường nối cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia gần hơn với họ cầy hương và nhánh mèo. |
| b08 | 01:16.5–01:25.9 (9.4s) | L35 | Thậm chí chỉ trong vòng 25 phút ngắn ngủi, một đàn linh cẩu đốm trưởng thành có thể giải quyết sạch sẽ cả xác một con ngựa vằn nặng hàng tạ mà chẳng để sót lại khúc xương nào cho kền kền! |  | Đồng hồ đếm đúng 25 phút cả đàn cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia dọn sạch đĩa xương lớn không sót một mẩu vụn nào. |
| b09 | 01:25.9–01:33.9 (7.9s) | L36 | Bộ răng tiền hàm lớn hình chóp nón của Bà Trùm Đồng Cỏ được bảo vệ bởi cấu trúc men răng xoắn đặc biệt giúp phân tán lực nén cực mạnh tránh bị nứt mẻ khi cắn xương cứng! |  | Sơ đồ cắt lớp chiếc răng tiền hàm xoắn chịu lực 1.100 PSI không nứt mẻ của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia. |

### scene05 · GIẢI MÃ TIẾNG CƯỜI KHÚC KHÍCH 2010 · 87.3s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:08.3 (8.3s) | L37 | Đã bao giờ bạn nghe thấy tiếng cười khanh khách rợn gáy của Bà Trùm Đồng Cỏ vang vọng giữa đêm châu Phi rồi tự hỏi: bộ lũ này đang kể chuyện hài trêu chọc con mồi à?! |  | Dưới ánh trăng đồng cỏ châu Phi: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia cất tiếng cười khúc khích vang vọng bên bảng dấu hỏi nốt nhạc bí ẩn. |
| b02 | 00:08.3–00:16.3 (8.0s) | L38 | Bản phân tích âm học năm 2010 đã giải mã sạch sẽ mật mã bí ẩn đó: tiếng 'cười khúc khích' kia HOÀN TOÀN KHÔNG PHẢI tiếng cười vui sướng! | **SÓNG ÂM** · nghiên cứu năm 2010 · R/330 · [0.58, 0.5] | Máy phân tích sóng âm thanh năm 2010 đóng dấu X lên mặt cười vui vẻ, hé lộ sự thật khoa học bất ngờ. KHÔNG có cô linh cẩu đốm đội vương miện vàng trong cảnh này. |
| b03 | 00:16.3–00:26.6 (10.3s) | L39 | Cao độ và nhịp ngắt quãng trong chuỗi âm thanh ấy mã hóa chính xác tuổi tác, vị thế trong gia tộc... và mức độ CĂNG THẲNG hoặc BỰC BỘI của cá thể đang phát ra tiếng kêu khi bị tranh giành miếng ăn hay gặp kẻ thù mạnh! |  | Bảng phổ âm thanh hiện rõ 3 thông số ẩn trong tiếng gọi của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia: tuổi tác, vị thế gia tộc và mức độ căng thẳng. |
| b04 | 00:26.6–00:35.9 (9.3s) | L40 | Giống như một thông điệp báo động khẩn cấp giữa đám đông hỗn loạn vậy: anh nào thấp cổ bé họng bị chen lấn mất phần thịt liền ré lên tiếng cười cao vút để cầu viện hoặc xin nhường đường! |  | Chú linh cẩu cấp dưới bị chen lấn mất miếng thịt liền ré lên tiếng cười cao vút gọi cứu viện giữa đàn. |
| b05 | 00:35.9–00:49.3 (13.4s) | L41 | Ngoài tiếng 'cười căng thẳng', gia tộc Bà Trùm Đồng Cỏ còn sở hữu cả bộ từ điển với hơn chục loại âm thanh giao tiếp phức tạp — đặc biệt là tiếng hú 'whoop' trầm bổng vang xa tới tận 5km xuyên đêm tối để gọi bầy tập hợp bảo vệ biên giới lãnh thổ! | **VANG 5KM** · tiếng hú gọi bầy đêm · L/340 · [0.48, 0.5] | Bản đồ đồng cỏ 5km: tiếng hú 'whoop' trầm bổng của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia lan truyền qua màn đêm gọi cả đàn tập hợp bảo vệ biên giới. |
| b06 | 00:49.3–01:01.4 (12.1s) | L42 | Về trí thông minh xã hội, các thí nghiệm giải câu đố hợp tác còn chứng minh Bà Trùm Đồng Cỏ biết phối hợp kéo dây đôi cùng lúc giỏi ngang ngửa thậm chí nhỉnh hơn cả nhiều loài linh trưởng trong việc giải quyết vấn đề tập thể! |  | Thí nghiệm hợp tác thông minh: hai cô cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia đồng loạt kéo hai đầu sợi dây cùng lúc để mở hộp phần thưởng một cách xuất sắc. |
| b07 | 01:01.4–01:09.5 (8.1s) | L43 | Thế nên thay vì cười cợt cái biệt danh 'kẻ cười đêm', các nhà khoa học ngày nay dành sự tôn trọng tối đa cho bộ não đầy toan tính chiến lược của gia tộc nữ quyền này! |  | Bác sĩ sinh học giơ ngón cái tán thưởng bộ não chiến lược đầy bản lĩnh của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia và gia tộc. |
| b08 | 01:09.5–01:17.8 (8.3s) | L44 | Và ngay cả chiếc mũi siêu thính hay đôi tai tròn to như cái đĩa thu âm trên đầu ngài cũng là công cụ dò tìm âm thanh săn mồi hoàn hảo xuyên qua màn đêm tối thẫm của savanna |  | Đôi tai tròn như đĩa radar và chiếc mũi nhạy bén của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia dò sóng âm giữa đồng cỏ ban đêm. |
| b09 | 01:17.8–01:27.3 (9.5s) | L44 | châu Phi! Nhờ mạng lưới tình báo âm thanh nhạy bén suốt 5km đó, hiếm có cuộc đột kích nào của sư tử hay đối thủ lạ mặt lọt qua được hàng rào cảnh giới của đại gia tộc Bà Trùm Đồng Cỏ! |  | Đôi tai tròn như đĩa radar và chiếc mũi nhạy bén của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia dò sóng âm giữa đồng cỏ ban đêm. |

### scene06 · CHÀO KẾT BÀ TRÙM & ĐẤU TRƯỜNG TẬP 61 · 51.2s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:07.0 (7.0s) | L45 | Khép lại Tập 60 và trọn vẹn hành trình mười tuyệt phẩm từ Tập 50 mốt tới Tập 60! Bà Trùm Đồng Cỏ Linh Cẩu Đốm xứng đáng được minh |  | Bức tranh tập hợp trọn bộ siêu sao Tập 51 đến 60 đứng quanh cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia tỏa hào quang khép lại chùm tập tuyệt đẹp. |
| b02 | 00:07.0–00:15.4 (8.4s) | L45 | oan hoàn toàn: từ nữ hoàng mẫu hệ công bằng nghiêm khắc, thợ săn tốc độ 60 cây số giờ cho tới hàm nghiền xương 1.100 PSI và bộ não tập thể siêu việt! |  | Bức tranh tập hợp trọn bộ siêu sao Tập 51 đến 60 đứng quanh cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia tỏa hào quang khép lại chùm tập tuyệt đẹp. |
| b03 | 00:15.4–00:28.7 (13.3s) | L46 | Trong suốt mười tập vừa qua từ Rắn Hổ Mang Chúa, Cá Sấu Nước Mặn, Cá Voi Xanh, Rồng Komodo, Megalodon, Tê Tê, Cá Mập Trắng, Đại Bàng Harpy, Tắc Kè Hoa cho tới Linh Cẩu Đốm hôm nay — bạn ấn tượng với chiến binh nào nhất? Hãy bình luận ngay ở dưới để bỏ phiếu nhé! |  | Bảng bình chọn 10 quán quân từ Tập 51 tới Tập 60 mời khán giả thả phiếu bầu bên dưới phần bình luận. |
| b04 | 00:28.7–00:39.6 (10.9s) | L47 | KHOAN ĐÃ! Cánh cổng đấu trường khổng lồ của Tập 61 sắp sửa mở toang để đón ĐẠI HỘI SINH TỒN TỐI THƯỢNG — nơi mười quán quân khét tiếng nhất bước vào vòng chung kết loại trực tiếp sinh tử! |  | Cảnh teaser Tập 61 cực kỳ hoành tráng: cánh cổng đấu trường khổng lồ vàng rực mở toang với 10 bóng đen quán quân huyền thoại chuẩn bị bước vào ĐẠI HỘI SINH TỒN kèm dấu hỏi chấm vàng. KHÔNG có cô linh cẩu đốm đội vương miện vàng trong cảnh này. |
| b05 | 00:39.6–00:51.2 (11.7s) | L48 | Nếu nhốt những quái kiệt đỉnh cao nhất mọi môi trường vào cùng một đấu trường giả định, ai sẽ trụ lại cuối cùng trên đỉnh vương miện tiến hóa? Đừng quên nhấn theo dõi để đón chờ ĐẠI HỘI SINH TỒN ở Tập 61 nhé! |  | Chiếc cúp vương miện ĐẠI HỘI SINH TỒN TỐI THƯỢNG Tập 61 tỏa hào quang giữa vòng 10 bóng đen đối đầu nảy lửa kèm dấu hỏi lớn. KHÔNG có cô linh cẩu đốm đội vương miện vàng trong cảnh này. |

## 5. Phân cảnh Shorts — từng beat

Banner: **BÀ TRÙM ĐỒNG CỎ: / CON ĐỰC XẾP DƯỚI CON NON?!** · giọng 39.1s + đệm 1.5s

| Beat | Bắt đầu | Ảnh | Lời thoại | Sticker |
|---|---|---|---|---|
| s01 | 00:00.0 | S01 | Có một xã hội động vật kỳ lạ tới mức con đực trưởng thành |  |
| s02 | 00:03.2 | S01b | oai vệ lại có địa vị... thấp kém hơn cả một đứa trẻ con non mới đẻ! |  |
| s03 | 00:07.0 | S02 | Chào mừng đến với đế chế nữ quyền của Linh Cẩu Đốm trên đồng cỏ châu Phi! |  |
| s04 | 00:10.8 | S03 | Ở đây, mọi con cái đều to lớn và nắm trọn quyền lực tối thượng — |  |
| s05 | 00:14.7 | S03b | ngay cả cô nàng xếp bét trong bầy vẫn đứng trên con đực mạnh nhất đàn! |  |
| s06 | 00:18.6 | S04 | Khi con đực trưởng thành chuyển sang bầy mới, anh ta lập tức bị đẩy |  |
| s07 | 00:22.3 | S04b | xuống cuối bảng xếp hạng, phải xếp hàng ăn sau cả lũ con non của gia tộc chủ nhà! |  |
| s08 | 00:26.7 | S05 | Và quên định kiến chỉ ăn xác thối đi nhé: thực tế bầy Linh Cẩu Đốm | **TỰ SĂN 80%** · chạy 60km/h săn mồi · R/600 · [0.5, 0.5] |
| s09 | 00:30.4 | S05b | tự đi săn tới 60 đến 80% thức ăn ở tốc độ 60km/h, |  |
| s10 | 00:34.6 | S06 | còn hàm răng 1.100 PSI nghiền nát | **1.100 PSI** · nghiền nát xương trắng · L/620 · [0.5, 0.5] |
| s11 | 00:37.3 | S07 | cả xương trắng canxi luôn đấy! |  |

## 6. Prompt Gemini đầy đủ (nguyên văn đã gửi)

<details><summary>L01</summary>

```text
HÌNH L01 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chào mừng quý vị bước vào kỳ án khép lại chùm mười tập tuyệt mật: Đế Chế Nữ Quyền quyền lực nhất đồng cỏ châu Phi! Quên hình ảnh mấy con vật gầy gò lén lút ăn thừa trong phim hoạt hình ngày xưa đi, bởi hôm nay ngai vàng thuộc về Bà Trùm thực sự!". Bố cục: Khán phòng ngai vàng đồng cỏ châu Phi: rèm nhung đỏ hoàng gia mở ra phô diễn chiếc ngai vàng rực rỡ trên thảm cỏ savanna. KHÔNG có cô linh cẩu đốm đội vương miện vàng trong cảnh này.
```
</details>

<details><summary>L02</summary>

```text
HÌNH L02 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Xin trân trọng kính cẩn cúi đầu trước nữ hoàng gia tộc: Linh Cẩu Đốm — hay trong thế giới ngầm đồng cỏ savanna phải gọi trang trọng bằng mật danh: Bà Trùm Đồng Cỏ!". Bố cục: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia vạm vỡ bước lên ngai vàng đội vương miện hoàng gia oai phong giữa vòng tràng pháo tay của đồng cỏ châu Phi.
```
</details>

<details><summary>L03</summary>

```text
HÌNH L03 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ở đế chế của Bà Trùm Đồng Cỏ, mọi quy tắc gia trưởng thông thường đều bị lật ngược hoàn toàn một cách triệt để nhất vương quốc thú ăn thịt! Mỗi đàn linh cẩu đốm có thể quy tụ tới gần 80 thành viên hoạt động chặt chẽ như một tập đoàn gia đình!". Bố cục: Tòa nhà trụ sở tập đoàn gia tộc khổng lồ có tới 80 thành viên linh cẩu đốm đứng xếp hàng trật tự dưới quyền điều hành của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia.
```
</details>

<details><summary>L04</summary>

```text
HÌNH L04 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và luật sắt số một của tập đoàn này mới gây sốc tận óc: BẤT KỲ CON CÁI NÀO — kể cả cô ả xếp hạng bét nhất trong hàng ngũ phái nữ — đều mặc nhiên ngồi ở chiếu trên so với con đực khỏe mạnh đẹp trai nhất đàn!". Bố cục: Bảng kim tự tháp quyền lực: ngay cả cô linh cẩu cái đứng cuối bậc nữ vẫn ngồi ghế VIP bên trên anh chàng linh cẩu đực cơ bắp đứng ở bậc dưới.
```
</details>

<details><summary>L05</summary>

```text
HÌNH L05 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cô trợ lý ơi, thế còn mấy chú linh cẩu đực trưởng thành to lớn có được tôn trọng hơn lũ con nít mới đẻ không ạ?". Bố cục: BÊN TRÁI cô trợ lý gia tộc cầm bảng sơ đồ kim tự tháp quyền lực và máy tính bảng chỉ bảng xếp hạng thắc mắc; BÊN PHẢI hình ảnh anh linh cẩu đực to lớn ngó nhìn nhóm con non bé xíu. KHÔNG có cô linh cẩu đốm đội vương miện vàng trong cảnh này.
```
</details>

<details><summary>L06</summary>

```text
HÌNH L06 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Dạ thưa ngài, hoàn toàn KHÔNG luôn ạ! Khi lớn khoảng 2-3 năm, con đực phải xách ba lô rời bầy mẹ đi xin gia nhập bầy mới! Và ở gia tộc mới, anh đực trưởng thành ấy bị đẩy xuống ĐÁY BẢNG XẾP HẠNG — tức là thấp kém hơn cả một chú nhóc con non mới tập đi của gia tộc chủ nhà!". Bố cục: Cảnh hài hước: anh linh cẩu đực trưởng thành đeo ba lô đi xin gia nhập bầy mới liền bị đẩy xuống cuối hàng nhường chỗ cho chú nhóc con non mới tập đi.
```
</details>

<details><summary>L07</summary>

```text
HÌNH L07 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí thứ hạng xã hội của con non được thừa kế thẳng từ vị thế bà mẹ: con gái của Nữ Hoàng vừa sinh ra đã nghiễm nhiên đứng trên đầu toàn bộ các anh đực lớn tuổi hơn mình hàng chục lần!". Bố cục: Bé linh cẩu non con của Nữ Hoàng đội vương miện tí hon ngồi kiêu hãnh trên vai cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia cao hơn cả các chú đực trưởng thành.
```
</details>

<details><summary>L08</summary>

```text
HÌNH L08 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hơn thế nữa, nếu xếp hai giới lên bàn cân, Bà Trùm Đồng Cỏ cái trưởng thành nặng tới khoảng 65-80kg — to con, vai rộng và hung hãn vượt trội hoàn toàn so với cánh mày râu cùng đàn!". Bố cục: Trên bàn cân quyền lực: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia nặng 65-80kg vai vạm vỡ cao lớn vượt trội hẳn so với bạn đực đứng bên cạnh.
```
</details>

<details><summary>L09</summary>

```text
HÌNH L09 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chế độ xã hội mẫu hệ chia tách rồi tái hợp của Bà Trùm Đồng Cỏ thông minh tới mức các thành viên tách nhóm nhỏ đi tuần tra rồi tụ hợp lại bảo vệ ranh giới lãnh thổ cực kỳ ăn ý!". Bố cục: Sơ đồ mạng lưới tách nhóm và hợp đàn bảo vệ biên giới savanna cực kỳ ăn ý của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia.
```
</details>

<details><summary>L10</summary>

```text
HÌNH L10 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bây giờ mời cả hội đồng giở trang hồ sơ tối mật số hai để lý giải: điều gì đã rèn giũa nên những bà trùm đồng cỏ cứng rắn và quyền uy bậc nhất thế giới động vật có vú?". Bố cục: Hồ sơ tối mật sinh học mở ra trên bàn đá hoàng gia giải thích nguồn gốc bản lĩnh nữ vương của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia.
```
</details>

<details><summary>L11</summary>

```text
HÌNH L11 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nghiên cứu nội tiết học cho thấy ngay từ khi còn nằm trong bụng mẹ, các bào thai linh cẩu cái đã được tắm trong nồng độ nội tiết tố nam mạnh mẽ vượt trội! Liều hormone đặc biệt đó thúc đẩy cơ bắp ngực vai phát triển vạm vỡ và tính cách quyết đoán ngay từ thuở lọt lòng!". Bố cục: Phòng xét nghiệm hormone: biểu đồ nội tiết tố tăng vọt rực rỡ tạo nên cơ bắp vai vạm vỡ và khí chất quyết đoán của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia.
```
</details>

<details><summary>L12</summary>

```text
HÌNH L12 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Điều gây ngã ngửa nhất cho hàng thế hệ nhà sinh học suốt nhiều thế kỷ chính là cấu trúc cơ quan sinh dục ngoài kỳ lạ bậc nhất tự nhiên của cô nàng Bà Trùm Đồng Cỏ: thoạt nhìn bên ngoài, bộ phận đó kéo dài giống hệt hình dạng của con đực!". Bố cục: Bản vẽ giải phẫu sinh học lịch sử khiến các bác sĩ thú y thời xưa bối rối cầm kính lúp gãi đầu so sánh hai giới giống hệt nhau. KHÔNG có cô linh cẩu đốm đội vương miện vàng trong cảnh này.
```
</details>

<details><summary>L13</summary>

```text
HÌNH L13 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí trong suốt hàng trăm năm xưa, ngay cả các học giả nổi tiếng cũng từng nhìn nhầm tưởng nhầm loài linh cẩu đốm có hai giới lẫn lộn vì không phân biệt nổi đâu là anh đực đâu là chị cái bằng mắt thường!". Bố cục: Cuốn sách cổ đóng dấu chấm hỏi khi hàng thế hệ học giả nhìn hai cá thể linh cẩu đốm y hệt nhau không phân biệt nổi bằng mắt thường. KHÔNG có cô linh cẩu đốm đội vương miện vàng trong cảnh này.
```
</details>

<details><summary>L14</summary>

```text
HÌNH L14 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cấu tạo đặc biệt ấy đóng vai trò hai trong một cực kỳ lợi hại: vừa dùng trong nghi thức chào hỏi kiểm tra thứ bậc cực kỳ khắt khe mỗi khi thành viên gặp lại nhau, vừa giúp cô nàng kiểm soát tuyệt đối quyền lựa chọn bạn đời — KHÔNG 1 anh đực nào có thể ép buộc nếu nữ hoàng không đồng ý!". Bố cục: Nghi lễ chào hỏi nghiêm trang của bầy linh cẩu: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia nắm trọn quyền lựa chọn bạn đời giơ thẻ veto từ chối thẳng thừng nếu không ưng ý.
```
</details>

<details><summary>L15</summary>

```text
HÌNH L15 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tuy nhiên, cái giá phải trả cho quyền lực tuyệt đối ấy vô cùng khắc nghiệt khi lâm bồn: tỷ lệ rủi ro ở lần sinh đầu tiên của linh cẩu mẹ khá cao, bù lại sữa của Bà Trùm Đồng Cỏ thuộc hàng giàu đạm và chất béo bậc nhất trong bộ thú ăn thịt để nuôi lũ con lớn nhanh như thổi!". Bố cục: Góc ấm áp bên hang mẹ con: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia cho hai chú con non bú dòng sữa béo ngậy giàu đạm dinh dưỡng giúp con non lớn nhanh như thổi.
```
</details>

<details><summary>L16</summary>

```text
HÌNH L16 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vì thế mỗi chú con non lớn lên trong hang cộng đồng được bảo vệ và chăm bẵm kỹ lưỡng hàng năm trời mới có đủ bản lĩnh thống trị đồng cỏ!". Bố cục: Đàn con non linh cẩu đốm vui chơi an toàn trước cửa hang cộng đồng được cả gia tộc cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia che chở bảo vệ.
```
</details>

<details><summary>L17</summary>

```text
HÌNH L17 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đáng khâm phục hơn cả là giai đoạn chăm con kéo dài tới 12-18 tháng trời: mỗi chú con non chỉ cần cai sữa muộn để học đủ kỹ năng săn mồi và ghi nhớ vị thế gia tộc trước khi bước ra trường đời!". Bố cục: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia mẹ chăm sóc con non tận 12-18 tháng dạy bài học sinh tồn và giữ vị thế trong đàn.
```
</details>

<details><summary>L18</summary>

```text
HÌNH L18 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các bà mẹ hoàng tộc còn truyền lại cho con gái quyền ưu tiên khi cùng xúm lại bên con mồi lớn — giúp thế hệ tiểu thư linh cẩu giữ vững vị thế thượng đẳng ngay từ lúc chập chững bước ra đồng cỏ!". Bố cục: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia mẹ trao vương miện ưu tiên bên bàn tiệc cho con gái nhỏ trước ánh mắt kính nể của cả đàn.
```
</details>

<details><summary>L19</summary>

```text
HÌNH L19 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Này Bà Trùm ơi, trên phim hoạt hình Vua Sư Tử ông thấy bầy linh cẩu toàn rình rập lượm đồ ăn thừa thiu thối với chầu chực cướp mồi của sư tử thôi mà cháu?!". Bố cục: BÊN TRÁI cụ già râu trắng cầm quyển sách tranh hoạt hình sư tử cổ điển tò mò cầm quyển truyện tranh cũ vẽ bầy linh cẩu gầy ốm rình sau lưng sư tử; BÊN PHẢI bảng minh oan tỏa sáng.
```
</details>

<details><summary>L20</summary>

```text
HÌNH L20 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cụ ơi, đó là vụ vu oan thế kỷ do phim hoạt hình nhào nặn đấy ạ! Thực địa khoa học suốt hàng chục năm tại đồng cỏ châu Phi đã lật ngược hoàn toàn sổ sách cho Bà Trùm Đồng Cỏ!". Bố cục: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia đóng dấu mộc đỏ 'VU OAN' thẳng lên cuốn kịch bản phim hoạt hình cũ giữa đồng cỏ savanna.
```
</details>

<details><summary>L21</summary>

```text
HÌNH L21 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thống kê chuẩn xác chứng minh: khoảng 60 đến 80% toàn bộ thức ăn của bầy Bà Trùm Đồng Cỏ là DO CHÍNH BẦY TỰ TỔ CHỨC ĐI SĂN TƯƠI SỐNG chứ chẳng hề chờ đợi ai hết!". Bố cục: Biểu đồ bánh thực địa rực sáng cho thấy bầy cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia tự tổ chức đi săn tươi sống tới 60-80% toàn bộ thực đơn hàng ngày.
```
</details>

<details><summary>L22</summary>

```text
HÌNH L22 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đừng coi thường vóc dáng vai cao mông dốc trông hơi lù đù kia nhé: đôi tim phổi ngoại cỡ cho phép Bà Trùm Đồng Cỏ chạy rượt đuổi liên tục ở tốc độ 60km/h trên quãng đường dài nhiều cây số cho đến khi linh dương đầu bò hay ngựa vằn kiệt sức!". Bố cục: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia bung sức bền đôi tim phổi ngoại cỡ chạy nước rút dài hơi đạt 60km/h rượt đuổi theo đàn linh dương đầu bò.
```
</details>

<details><summary>L23</summary>

```text
HÌNH L23 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và cú sốc lật mặt thật sự mới nằm ở mối quan hệ giữa sư tử và linh cẩu: ban ngày người ta hay thấy bầy sư tử đông đúc xua đuổi linh cẩu khỏi xác mồi, rồi đinh ninh linh cẩu đi ăn trộm của sư tử!". Bố cục: Bức ảnh ban ngày dễ gây hiểu lầm: bầy sư tử đứng bên con mồi còn bầy linh cẩu đứng ngoài khiến người xem đoán sai.
```
</details>

<details><summary>L24</summary>

```text
HÌNH L24 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sự thật lúc đêm xuống khi ít máy quay theo dõi mới gây ngã ngửa: trong nhiều trường hợp, CHÍNH BẦY LINH CẨU ĐỐM là người vất vả săn hạ con mồi trước, rồi mấy anh chị sư tử to xác nghe tiếng hú liền chạy tới cướp trắng giữa đường!". Bố cục: Camera ban đêm phanh phui cảnh bầy cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia tự tay hạ mồi xong xuôi thì anh sư tử to xác chạy tới tranh giành trắng trợn.
```
</details>

<details><summary>L25</summary>

```text
HÌNH L25 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tất nhiên khi đủ quân số áp đảo 4-5 chọi một, chị em Bà Trùm Đồng Cỏ hoàn toàn đủ gan vây quanh gầm gừ đòi lại công bằng trước cả sư tử cái — một cuộc giằng co quyền lực không phân thắng bại suốt hàng triệu năm qua!". Bố cục: Đội hình bốn năm chị em cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia sát cánh gầm gừ đòi lại công bằng trước sư tử cái tạo thế giằng co ngang ngửa.
```
</details>

<details><summary>L26</summary>

```text
HÌNH L26 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa kể trong những cuộc đụng độ với đàn chó hoang châu Phi hay báo đốm đơn lẻ, chỉ một cái nhăn nheo mép của Bà Trùm Đồng Cỏ cũng đủ khiến đối thủ vội vã nhường bàn tiệc để bảo toàn tính mạng!". Bố cục: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia chỉ nhăn mép một cái đã khiến chú báo đốm và bầy chó hoang vội vã lùi bước nhường đường.
```
</details>

<details><summary>L27</summary>

```text
HÌNH L27 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hơn thế nữa, khả năng săn mồi ban đêm bằng đôi mắt tinh tường và sức bền tim mạch đáng kinh ngạc cho phép bầy Bà Trùm Đồng Cỏ rượt đuổi liên tục nhiều ki-lô-mét mà không hề hụt hơi!". Bố cục: Đôi mắt sáng rực trong đêm của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia dẫn đầu cuộc truy đuổi dẻo dai dưới ánh trăng châu Phi.
```
</details>

<details><summary>L28</summary>

```text
HÌNH L28 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mở kho vũ khí dưới hầm đế chế để chiêm ngưỡng cỗ máy nghiền phế liệu hạng nặng khiến sư tử cũng phải chào thua của Bà Trùm Đồng Cỏ: BỘ HÀM NGHIỀN XƯƠNG 1.100 PSI!". Bố cục: Kho vũ khí hầm đế chế: hộp sọ hình vòm đặc biệt và cặp răng hàm búa tạ của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia phát sáng áp suất 1.100 PSI.
```
</details>

<details><summary>L29</summary>

```text
HÌNH L29 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong khi sư tử và báo chỉ rỉa thịt nạc rồi bỏ lại bộ xương ống cứng như đá cho kiến ăn, thì bàn tiệc của Bà Trùm Đồng Cỏ mới thực sự bắt đầu ở giai đoạn đó! Chiếc hộp sọ hình vòm đặc biệt kết hợp cặp răng hàm to dày như búa tạ dễ dàng cắn vỡ đôi xương đùi của một con hươu cao cổ trưởng thành!". Bố cục: TRÁI sư tử chê khúc xương ống cứng bỏ đi; PHẢI cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia cắn vỡ đôi khúc xương đùi hươu cao cổ ngon lành rôm rốp.
```
</details>

<details><summary>L30</summary>

```text
HÌNH L30 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không dừng lại ở hàm răng búa tạ, axit trong dạ dày của Bà Trùm Đồng Cỏ mạnh khủng khiếp tới mức tiêu hóa trọn vẹn toàn bộ khoáng chất trong xương cốt lẫn tủy béo bên trong — kể cả các vi khuẩn gây bệnh chết người từ xác thối cũng bị tiêu diệt sạch sẽ!". Bố cục: Phim X-quang dạ dày axit siêu mạnh của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia phân giải sạch sẽ xương cốt thành khoáng chất và tiêu diệt vi khuẩn gây bệnh.
```
</details>

<details><summary>L31</summary>

```text
HÌNH L31 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ủa bà trùm ơi, vậy nếu ăn sạch cả một rổ xương ống cứng nhắc như thế thì lúc đi vệ sinh đầu ra trông nó ra hình thù gì vậy ạ?!". Bố cục: BÊN TRÁI là chú nhân vật hoạt hình ngơ ngác đeo kính lúp nhìn viên phấn trắng thắc mắc giơ ngón tay gãi đầu thắc mắc tò mò; BÊN PHẢI là dấu chấm hỏi lớn đặt cạnh khúc xương trắng. KHÔNG có cô linh cẩu đốm đội vương miện vàng trong cảnh này.
```
</details>

<details><summary>L32</summary>

```text
HÌNH L32 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Câu hỏi vừa táo bạo vừa chuẩn khoa học luôn anh bạn ngơ ngác ơi! Chính vì hấp thụ lượng lớn canxi từ xương động vật không tiêu hóa hết ở dạng bột trắng, nên sản phẩm đầu ra của Bà Trùm Đồng Cỏ có màu TRẮNG TINH như những viên phấn viết bảng vậy đấy!". Bố cục: Cảnh hài hước: bên cạnh hộp phấn viết bảng trắng tinh là mô hình minh họa viên canxi trắng muốt từ chế độ ăn xương của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia.
```
</details>

<details><summary>L33</summary>

```text
HÌNH L33 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Còn những thứ siêu cứng đầu như búi lông hay móng guốc thì sao? Dạ dày của ngài cuộn gọn thành cục rồi khạc ra ngoài nhẹ nhàng, biến Bà Trùm Đồng Cỏ thành đội ngũ công nhân dọn dẹp vệ sinh dịch tễ số một giữ cho cả đồng cỏ châu Phi sạch bóng bệnh dịch!". Bố cục: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia đeo tạp dề đội mũ công nhân vệ sinh đồng cỏ dọn sạch sẽ mọi tàn dư bệnh dịch giữ savanna xanh sạch đẹp.
```
</details>

<details><summary>L34</summary>

```text
HÌNH L34 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí về mặt phân loại tiến hóa, nhiều người cứ tưởng linh cẩu là họ hàng nhà chó sói — nhưng kỳ thực tổ tiên của nó lại gần gũi với họ cầy hương và cầy mangut thuộc nhánh giống mèo hơn đấy!". Bố cục: Cây gia phả tiến hóa thú vị: gạch dấu X nối tới chó sói, vẽ đường nối cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia gần hơn với họ cầy hương và nhánh mèo.
```
</details>

<details><summary>L35</summary>

```text
HÌNH L35 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí chỉ trong vòng 25 phút ngắn ngủi, một đàn linh cẩu đốm trưởng thành có thể giải quyết sạch sẽ cả xác một con ngựa vằn nặng hàng tạ mà chẳng để sót lại khúc xương nào cho kền kền!". Bố cục: Đồng hồ đếm đúng 25 phút cả đàn cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia dọn sạch đĩa xương lớn không sót một mẩu vụn nào.
```
</details>

<details><summary>L36</summary>

```text
HÌNH L36 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bộ răng tiền hàm lớn hình chóp nón của Bà Trùm Đồng Cỏ được bảo vệ bởi cấu trúc men răng xoắn đặc biệt giúp phân tán lực nén cực mạnh tránh bị nứt mẻ khi cắn xương cứng!". Bố cục: Sơ đồ cắt lớp chiếc răng tiền hàm xoắn chịu lực 1.100 PSI không nứt mẻ của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia.
```
</details>

<details><summary>L37</summary>

```text
HÌNH L37 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đã bao giờ bạn nghe thấy tiếng cười khanh khách rợn gáy của Bà Trùm Đồng Cỏ vang vọng giữa đêm châu Phi rồi tự hỏi: bộ lũ này đang kể chuyện hài trêu chọc con mồi à?!". Bố cục: Dưới ánh trăng đồng cỏ châu Phi: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia cất tiếng cười khúc khích vang vọng bên bảng dấu hỏi nốt nhạc bí ẩn.
```
</details>

<details><summary>L38</summary>

```text
HÌNH L38 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bản phân tích âm học năm 2010 đã giải mã sạch sẽ mật mã bí ẩn đó: tiếng 'cười khúc khích' kia HOÀN TOÀN KHÔNG PHẢI tiếng cười vui sướng!". Bố cục: Máy phân tích sóng âm thanh năm 2010 đóng dấu X lên mặt cười vui vẻ, hé lộ sự thật khoa học bất ngờ. KHÔNG có cô linh cẩu đốm đội vương miện vàng trong cảnh này.
```
</details>

<details><summary>L39</summary>

```text
HÌNH L39 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cao độ và nhịp ngắt quãng trong chuỗi âm thanh ấy mã hóa chính xác tuổi tác, vị thế trong gia tộc... và mức độ CĂNG THẲNG hoặc BỰC BỘI của cá thể đang phát ra tiếng kêu khi bị tranh giành miếng ăn hay gặp kẻ thù mạnh!". Bố cục: Bảng phổ âm thanh hiện rõ 3 thông số ẩn trong tiếng gọi của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia: tuổi tác, vị thế gia tộc và mức độ căng thẳng.
```
</details>

<details><summary>L40</summary>

```text
HÌNH L40 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Giống như một thông điệp báo động khẩn cấp giữa đám đông hỗn loạn vậy: anh nào thấp cổ bé họng bị chen lấn mất phần thịt liền ré lên tiếng cười cao vút để cầu viện hoặc xin nhường đường!". Bố cục: Chú linh cẩu cấp dưới bị chen lấn mất miếng thịt liền ré lên tiếng cười cao vút gọi cứu viện giữa đàn.
```
</details>

<details><summary>L41</summary>

```text
HÌNH L41 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngoài tiếng 'cười căng thẳng', gia tộc Bà Trùm Đồng Cỏ còn sở hữu cả bộ từ điển với hơn chục loại âm thanh giao tiếp phức tạp — đặc biệt là tiếng hú 'whoop' trầm bổng vang xa tới tận 5km xuyên đêm tối để gọi bầy tập hợp bảo vệ biên giới lãnh thổ!". Bố cục: Bản đồ đồng cỏ 5km: tiếng hú 'whoop' trầm bổng của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia lan truyền qua màn đêm gọi cả đàn tập hợp bảo vệ biên giới.
```
</details>

<details><summary>L42</summary>

```text
HÌNH L42 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Về trí thông minh xã hội, các thí nghiệm giải câu đố hợp tác còn chứng minh Bà Trùm Đồng Cỏ biết phối hợp kéo dây đôi cùng lúc giỏi ngang ngửa thậm chí nhỉnh hơn cả nhiều loài linh trưởng trong việc giải quyết vấn đề tập thể!". Bố cục: Thí nghiệm hợp tác thông minh: hai cô cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia đồng loạt kéo hai đầu sợi dây cùng lúc để mở hộp phần thưởng một cách xuất sắc.
```
</details>

<details><summary>L43</summary>

```text
HÌNH L43 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nên thay vì cười cợt cái biệt danh 'kẻ cười đêm', các nhà khoa học ngày nay dành sự tôn trọng tối đa cho bộ não đầy toan tính chiến lược của gia tộc nữ quyền này!". Bố cục: Bác sĩ sinh học giơ ngón cái tán thưởng bộ não chiến lược đầy bản lĩnh của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia và gia tộc.
```
</details>

<details><summary>L44</summary>

```text
HÌNH L44 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và ngay cả chiếc mũi siêu thính hay đôi tai tròn to như cái đĩa thu âm trên đầu ngài cũng là công cụ dò tìm âm thanh săn mồi hoàn hảo xuyên qua màn đêm tối thẫm của savanna châu Phi! Nhờ mạng lưới tình báo âm thanh nhạy bén suốt 5km đó, hiếm có cuộc đột kích nào của sư tử hay đối thủ lạ mặt lọt qua được hàng rào cảnh giới của đại gia tộc Bà Trùm Đồng Cỏ!". Bố cục: Đôi tai tròn như đĩa radar và chiếc mũi nhạy bén của cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia dò sóng âm giữa đồng cỏ ban đêm.
```
</details>

<details><summary>L45</summary>

```text
HÌNH L45 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khép lại Tập 60 và trọn vẹn hành trình mười tuyệt phẩm từ Tập 50 mốt tới Tập 60! Bà Trùm Đồng Cỏ Linh Cẩu Đốm xứng đáng được minh oan hoàn toàn: từ nữ hoàng mẫu hệ công bằng nghiêm khắc, thợ săn tốc độ 60 cây số giờ cho tới hàm nghiền xương 1.100 PSI và bộ não tập thể siêu việt!". Bố cục: Bức tranh tập hợp trọn bộ siêu sao Tập 51 đến 60 đứng quanh cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia tỏa hào quang khép lại chùm tập tuyệt đẹp.
```
</details>

<details><summary>L46</summary>

```text
HÌNH L46 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong suốt mười tập vừa qua từ Rắn Hổ Mang Chúa, Cá Sấu Nước Mặn, Cá Voi Xanh, Rồng Komodo, Megalodon, Tê Tê, Cá Mập Trắng, Đại Bàng Harpy, Tắc Kè Hoa cho tới Linh Cẩu Đốm hôm nay — bạn ấn tượng với chiến binh nào nhất? Hãy bình luận ngay ở dưới để bỏ phiếu nhé!". Bố cục: Bảng bình chọn 10 quán quân từ Tập 51 tới Tập 60 mời khán giả thả phiếu bầu bên dưới phần bình luận.
```
</details>

<details><summary>L47</summary>

```text
HÌNH L47 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "KHOAN ĐÃ! Cánh cổng đấu trường khổng lồ của Tập 61 sắp sửa mở toang để đón ĐẠI HỘI SINH TỒN TỐI THƯỢNG — nơi mười quán quân khét tiếng nhất bước vào vòng chung kết loại trực tiếp sinh tử!". Bố cục: Cảnh teaser Tập 61 cực kỳ hoành tráng: cánh cổng đấu trường khổng lồ vàng rực mở toang với 10 bóng đen quán quân huyền thoại chuẩn bị bước vào ĐẠI HỘI SINH TỒN kèm dấu hỏi chấm vàng. KHÔNG có cô linh cẩu đốm đội vương miện vàng trong cảnh này.
```
</details>

<details><summary>L48</summary>

```text
HÌNH L48 (16:9 ngang, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu nhốt những quái kiệt đỉnh cao nhất mọi môi trường vào cùng một đấu trường giả định, ai sẽ trụ lại cuối cùng trên đỉnh vương miện tiến hóa? Đừng quên nhấn theo dõi để đón chờ ĐẠI HỘI SINH TỒN ở Tập 61 nhé!". Bố cục: Chiếc cúp vương miện ĐẠI HỘI SINH TỒN TỐI THƯỢNG Tập 61 tỏa hào quang giữa vòng 10 bóng đen đối đầu nảy lửa kèm dấu hỏi lớn. KHÔNG có cô linh cẩu đốm đội vương miện vàng trong cảnh này.
```
</details>

<details><summary>S01</summary>

```text
HÌNH S01 (DỌC 9:16, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Có một xã hội động vật kỳ lạ tới mức con đực trưởng thành oai vệ lại có địa vị... thấp kém hơn cả một đứa trẻ con non mới đẻ!". Bố cục: Kim tự tháp quyền lực đảo ngược: anh linh cẩu đực to lớn vã mồ hôi xếp tuốt ở bậc dưới cùng thua cả chú nhóc con non đội vương miện nhỏ.
```
</details>

<details><summary>S02</summary>

```text
HÌNH S02 (DỌC 9:16, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Chào mừng đến với đế chế nữ quyền của Linh Cẩu Đốm trên đồng cỏ châu Phi!". Bố cục: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia đội vương miện vàng ngồi hiên ngang trên ngai vàng đồng cỏ châu Phi giữa bầy gia tộc đông đúc.
```
</details>

<details><summary>S03</summary>

```text
HÌNH S03 (DỌC 9:16, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Ở đây, mọi con cái đều to lớn và nắm trọn quyền lực tối thượng — ngay cả cô nàng xếp bét trong bầy vẫn đứng trên con đực mạnh nhất đàn!". Bố cục: Ngay cả cô linh cẩu cái đứng cuối bậc nữ vẫn ngồi ghế cao hơn hẳn anh đực khỏe nhất bầy bên cạnh.
```
</details>

<details><summary>S04</summary>

```text
HÌNH S04 (DỌC 9:16, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Khi con đực trưởng thành chuyển sang bầy mới, anh ta lập tức bị đẩy xuống cuối bảng xếp hạng, phải xếp hàng ăn sau cả lũ con non của gia tộc chủ nhà!". Bố cục: Anh đực trưởng thành đeo ba lô đi xin gia nhập bầy mới bị đẩy ngay xuống cuối hàng ăn sau cả nhóc con non chủ nhà.
```
</details>

<details><summary>S05</summary>

```text
HÌNH S05 (DỌC 9:16, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Và quên định kiến chỉ ăn xác thối đi nhé: thực tế bầy Linh Cẩu Đốm tự đi săn tới 60 đến 80% thức ăn ở tốc độ 60km/h,". Bố cục: Đội quân cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia lao đi săn tươi sống ở tốc độ 60km/h chiếm 60-80% thực đơn đồng cỏ, xé bỏ nhãn ăn xác thối.
```
</details>

<details><summary>S06</summary>

```text
HÌNH S06 (DỌC 9:16, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "còn hàm răng 1.100 PSI nghiền nát cả". Bố cục: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia nhe hàm răng lực cắn 1.100 PSI nghiền vỡ đôi khúc xương ống cứng rồi nở nụ cười vương giả.
```
</details>

<details><summary>S07</summary>

```text
HÌNH S07 (DỌC 9:16, phong cách Đế Chế Nữ Quyền Đồng Cỏ & Vương Miện Mẫu Hệ (Savannah Matriarchy Crest) và nhân vật cô linh cẩu đốm cái đội vương miện vàng nhỏ; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "xương trắng canxi luôn đấy!". Bố cục: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia vẫy tay đầy uy quyền trên ngai vàng đồng cỏ savanna, khép lại câu chuyện.
```
</details>

<details><summary>_first_long</summary>

```text
Tạo hình ảnh (cảnh 1/48 của video YouTube về Linh Cẩu Đốm). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Đế Chế Nữ Quyền Đồng Cỏ Châu Phi & Bảng Sơ Đồ Gia Tộc Hoàng Kim (Savannah Matriarchy Crest & Bone-Crusher Ink): nét vẽ châm biếm vương giả sắc bén phối tông vàng đất đồng cỏ châu Phi, đỏ nhung hoàng gia, vương miện mẫu hệ và sơ đồ thứ bậc gia tộc; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia. Nhân vật phụ cố định: cô trợ lý gia tộc cầm bảng sơ đồ kim tự tháp quyền lực và máy tính bảng; cụ già râu trắng cầm quyển sách tranh hoạt hình sư tử cổ điển tò mò; chú nhân vật hoạt hình ngơ ngác đeo kính lúp nhìn viên phấn trắng thắc mắc. 
```
</details>

<details><summary>_first_shorts</summary>

```text
Tạo hình ảnh (cảnh 1/7 của video YouTube Shorts về Linh Cẩu Đốm). QUY CHUẨN CHUNG cho mọi cảnh: tỉ lệ DỌC 9:16; phong cách Đế Chế Nữ Quyền Đồng Cỏ Châu Phi & Bảng Sơ Đồ Gia Tộc Hoàng Kim (Savannah Matriarchy Crest & Bone-Crusher Ink): nét vẽ châm biếm vương giả sắc bén phối tông vàng đất đồng cỏ châu Phi, đỏ nhung hoàng gia, vương miện mẫu hệ và sơ đồ thứ bậc gia tộc; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: cô linh cẩu đốm cái hoạt hình oai vệ dáng vạm vỡ vai cao lông đốm nâu vàng đặc trưng, đội chiếc vương miện mẫu hệ vàng nhỏ lệch cá tính và vòng cổ ngọc trai đỏ hoàng gia. Nhân vật phụ: cô trợ lý gia tộc cầm bảng sơ đồ kim tự tháp quyền lực và máy tính bảng; cụ già râu trắng cầm quyển sách tranh hoạt hình sư tử cổ điển tò mò; chú nhân vật hoạt hình ngơ ngác đeo kính lúp nhìn viên phấn trắng thắc mắc. 
```
</details>

## 7. SEO

- **title:** Linh Cẩu Đốm: Đế Chế Nữ Quyền & Con Đực Thấp Hơn Con Non?! | Tập 60
- **hook_paragraph:** Khép lại series Tập 51-60 với Đế Chế Nữ Quyền Linh Cẩu Đốm tại châu Phi: giải mã vì sao con cái cầm quyền tối thượng khiến con đực trưởng thành xếp dưới cả con non, minh oan định kiến 'chỉ ăn xác thối' khi tự săn 60-80% bữa ăn ở tốc độ 60km/h, lực cắn 1.100 PSI nghiền nát cả xương và sự thật sau tiếng cười đêm!
- **question:** Suốt 10 tập từ Tập 51 đến Tập 60 (Rắn Hổ Mang Chúa, Cá Sấu, Cá Voi Xanh, Komodo, Megalodon, Tê Tê, Cá Mập Trắng, Đại Bàng Harpy, Tắc Kè Hoa, Linh Cẩu Đốm), loài nào khiến bạn bất ngờ nhất cho vòng chung kết Đại Hội Sinh Tồn Tập 61?
- **next_teaser:** Tập 61: ĐẠI HỘI SINH TỒN — Mười quán quân khét tiếng nhất bước vào đấu trường giả lập phân định vị vua sinh tồn toàn diện nhất hành tinh!
- **shorts_title:** Trong bầy này, con đực trưởng thành còn thua cả... con non?! 👑😂 #độngvật #linhcẩu
- **shorts_desc:** Đế chế nữ quyền Linh Cẩu Đốm: con cái cầm quyền tuyệt đối, con đực trưởng thành xếp dưới cả con non, tự săn 60-80% thức ăn ở 60km/h và hàm nghiền xương 1.100 PSI!
- **bullets:** Luật nữ quyền tuyệt đối: con cái nặng hơn (65-80kg), con đực nhập bầy mới xếp dưới cả con non · Minh oan hoạt hình: tự đi săn 60-80% thức ăn (60km/h), thường bị sư tử cướp ngược con mồi · Hàm nghiền xương 1.100 PSI & dạ dày axit tiêu hóa hết xương tạo ra phân trắng giàu canxi · Phân tích âm thanh 2010: tiếng 'cười' là tín hiệu căng thẳng, tuổi tác & thứ bậc
- **tags:** linh cẩu đốm, linh cau dom, linh cẩu, sư tử vs linh cẩu, nữ quyền linh cẩu, thế giới động vật, vẽ chuyện hoang dã, tập 60

## 8. Lệnh tái tạo tập này (theo thứ tự)

```bash
python src/episode/pipeline.py check  projects/tap-60-linh-cau-dom
python src/episode/pipeline.py tts    projects/tap-60-linh-cau-dom     # chạy nền; part đã có trong audio/vs/ được giữ
python src/episode/pipeline.py align  projects/tap-60-linh-cau-dom     # match >= 0.9 mỗi chương
python src/episode/pipeline.py spec   projects/tap-60-linh-cau-dom     # phải in 'spec OK'
python scripts/audit_beats.py projects/tap-60-linh-cau-dom              # Image reuse: {} ; mọi hold 3-15s
python src/episode/pipeline.py render projects/tap-60-linh-cau-dom --force
python scripts/beat_sheet.py projects/tap-60-linh-cau-dom               # xem renders/beat_audit/sceneXX.jpg
python scripts/hum_probe.py projects/tap-60-linh-cau-dom/audio/shorts.wav projects/tap-60-linh-cau-dom/renders/tap-60-linh-cau-dom_shorts.mp4
python src/episode/pipeline.py qa     projects/tap-60-linh-cau-dom
python src/episode/pipeline.py seo    projects/tap-60-linh-cau-dom
python src/episode/episode_doc.py     projects/tap-60-linh-cau-dom
```
