# TẬP 53 — CÁ VOI XANH · TÀI LIỆU SẢN XUẤT ĐẦY ĐỦ (`tap-53-ca-voi-xanh`)

> Tài liệu sinh tự động từ dữ liệu thật của tập bằng `python src/episode/episode_doc.py projects/tap-53-ca-voi-xanh`.
> Dùng nó làm **khuôn mẫu đối chiếu** khi làm lại/làm tập mới: mỗi câu thoại ↔ 1 hình ↔ 1 prompt ↔ sticker chỉ đúng chi tiết.
> Quy trình chuẩn: `.agents/skills/core/episode-production/SKILL.md` · Hướng dẫn tổng: `docs/QUY_TRINH_SAN_XUAT_TAP_CHUAN.md`.

> **Format kể chuyện:** `F1` · **Persona giọng:** `bac_si` (`docs/strategy/FORMAT_KE_CHUYEN.md`, `docs/HE_THONG_GIONG_DOC_DA_PHONG_CACH.md`).

## 1. Tổng quan & kết quả

| Mục | Giá trị |
|---|---|
| Con vật | Cá Voi Xanh |
| Tiêu đề YouTube | Cá Voi Xanh: Trái Tim 180kg Nhưng Chỉ Đập 2 Lần Mỗi Phút?! \| Tập 53 |
| Video dài | `renders/tap-53-ca-voi-xanh_long.mp4` — 8:48.4 (528.4s) |
| Shorts | `renders/tap-53-ca-voi-xanh_shorts.mp4` — 0:42.4 (42.4s) |
| Thumbnail | `renders/tap-53-ca-voi-xanh_thumbnail.jpg` |
| Số hình | dài 56 beat / 49 ảnh riêng; Shorts 12 beat |
| Giọng | VoiceStudio OmniVoice, clone `assets/voice_refs/adam_funny_ep1.wav`, speed 1.05, steps 32, **tempo dài 1.12**, Shorts tempo tự tính (≥ 1.1) |
| Thời lượng tối thiểu video dài | 08:30.0 (TASTE-61) |

## 2. Nhân vật & quy chuẩn hình

Prompt mở đầu chat Gemini (quy chuẩn chung + nhân vật cố định) đã dùng thật:

```text
Tạo hình ảnh (cảnh 1/49 của video YouTube về Cá Voi Xanh). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Phim Chụp X-Quang Y Khoa Đại Dương & Hồ Sơ Bệnh Án Biển Sâu (Oceanic Clinical X-Ray & Marine Anatomy Illustration): nét mực đen sắc nét kết hợp phim chụp X-quang xanh cyan phát sáng, đường nhịp tim ECG xanh ngọc và mảng màu xanh biển thẫm tinh tế; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây. Nhân vật phụ cố định: cô y tá trợ lý hoạt hình cầm ống nghe y tế ngoại cỡ và bảng kẹp X-quang xanh; bé con hoạt hình đội nón thám hiểm cầm sách hỏi ngơ ngác; chú nhân vật hoạt hình ngơ ngác gãi đầu mặc áo blouse nhỏ tò mò; cụ già thủy thủ râu trắng mặc áo mưa vàng đội mũ thủy thủ kể chuyện. 
```

Prompt các hình sau theo mẫu: `HÌNH Lxx (16:9 ngang, cùng quy chuẩn comic 2D whiteboard và cùng nhân vật …; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "<câu>". Bố cục: <TRÁI/GIỮA/PHẢI, ai làm gì, biểu cảm, đạo cụ hình ảnh hóa con số>`

## 3. Lời đọc đưa vào VoiceStudio (nguyên văn, có tag cảm xúc)

Tag chỉ dành cho giọng đọc, **không bao giờ hiện trên phụ đề** (pipeline tự bỏ). Số đọc bằng chữ, phụ đề hiện số qua `display_fix`.

### scene01 — KHÁM SINH VẬT LỚN NHẤT LỊCH SỬ
*Thẻ chương:* CHIẾC LƯỠI NẶNG BẰNG CẢ CON VOI

*Badge:* `HỒ SƠ BỆNH ÁN` · *mood mặc định:* `nghiem_trang_gia`

**Part 0** → `audio/vs/scene01_p0.wav` (240 ký tự) · mood `nghiem_trang_gia`

```text
Chào mừng các đồng nghiệp đến với ca khám bệnh ngoại cỡ nhất trong sự nghiệp y khoa của tôi! Hôm nay phòng khám của chúng ta không tiếp đón bệnh nhân nhỏ bé nằm vừa trên giường bệnh nữa, mà phải thuê hẳn một vịnh biển sâu làm phòng cấp cứu!
```
**Part 1** → `audio/vs/scene01_p1.wav` (180 ký tự) · mood `nghiem_trang_gia`

```text
[surprise-oh] Xin trân trọng giới thiệu bệnh nhân số năm mươi ba: dài ba mươi mét và nặng tới một trăm năm mươi tấn — lớn hơn tất cả mọi loài khủng long từng bước đi trên Trái Đất!
```
**Part 2** → `audio/vs/scene01_p2.wav` (332 ký tự) · mood `hao_hung`

```text
Trong y bạ đại dương, chúng tôi gọi ngài là Gã Khổng Lồ Trầm Lặng, còn thế giới biết đến với tên Cá Voi Xanh! Hãy xem qua vài con số khám tổng quát khiến bác sĩ trưởng khoa như tôi cũng phải tháo kính lau mồ hôi: chỉ riêng chiếc lưỡi mềm mại trong miệng bệnh nhân đã nặng ngang một con voi châu Phi trưởng thành khoảng hai tấn rưỡi!
```
**Part 3** → `audio/vs/scene01_p3.wav` (123 ký tự) · 🎭 cameo `co_tro_ly`

```text
Báo cáo bác sĩ ơi, bệnh nhân vừa há miệng cho chúng ta chụp ảnh họng... mà hình như chứa lọt nguyên một đội bóng đá luôn ạ!
```
**Part 4** → `audio/vs/scene01_p4.wav` (352 ký tự) · mood `tram_bi_an`

```text
[laughter] Đúng đấy cô trợ lý, mở đèn nội soi thật sáng vào nào! Miệng của Gã Khổng Lồ Trầm Lặng khi căng phồng lên như quả bóng bay khổng lồ có thể chứa hàng chục tấn nước biển cùng lúc! Khi mở rộng hết cỡ, phần túi họng xếp nếp dưới cằm nó dãn rộng ra như một chiếc dù khổng lồ chứa lượng nước tương đương với thể tích của toàn bộ cơ thể nó cộng lại!
```
**Part 5** → `audio/vs/scene01_p5.wav` (205 ký tự) · mood `tram_bi_an`

```text
Nhưng khoan vội kết luận đây là một con quái vật khỏe mạnh bình thường. Khi gắn cảm biến y tế lên lồng ngực bệnh nhân, tôi phát hiện ba chỉ số sinh tồn vô lý đến mức... tưởng như sách giáo khoa bị in nhầm!
```
**Part 6** → `audio/vs/scene01_p6.wav` (209 ký tự) · mood `tram_bi_an`

```text
Ngay cả tuổi thọ tối đa của bệnh nhân này cũng khiến giới y khoa nể phục: các vòng sáp trong ống tai tiết lộ cá voi xanh có thể sống tới hơn chín mươi tuổi, bơi ngang dọc suốt gần một thế kỷ qua mọi đại dương!
```

### scene02 — KIỂM TRA TIM VÀ LỜI ĐỒN ĐỘNG MẠCH
*Thẻ chương:* BÓC PHỐT TRUYỀN THUYẾT TIM TO BẰNG Ô TÔ

*Badge:* `ĐO ĐIỆN TÂM ĐỒ` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene02_p0.wav` (255 ký tự) · mood `tram_bi_an`

```text
Mời cả phòng khám nhìn thẳng lên màn hình điện tâm đồ ngay bây giờ! Vào năm hai ngàn không trăm mười chín, nhóm nghiên cứu dẫn đầu bởi giáo sư Gôn-bô-ghen đã lần đầu tiên gắn thành công giác hút đo nhịp tim lên một chú cá voi xanh hoang dã giữa biển khơi.
```
**Part 1** → `audio/vs/scene02_p1.wav` (126 ký tự) · mood `tram_bi_an`

```text
Khi bệnh nhân bắt đầu lặn sâu xuống đáy biển tối thẫm để tìm thức ăn, đường biểu đồ ECG làm tất cả bác sĩ suýt ngừng thở theo!
```
**Part 2** → `audio/vs/scene02_p2.wav` (250 ký tự) · mood `hao_hung`

```text
[surprise-wa] Nhịp tim của sinh vật một trăm năm mươi tấn ấy bỗng tụt dốc không phanh xuống còn bốn đến tám nhịp mỗi phút, thậm chí ở đáy sâu kỷ lục chỉ còn đập đúng hai lần mỗi phút! Ba mươi giây đồng hồ trôi qua mới nghe thấy một tiếng thình thịch!
```
**Part 3** → `audio/vs/scene02_p3.wav` (208 ký tự) · mood `hao_hung`

```text
Đừng hoảng loạn nhấn máy sốc tim nhé đồng nghiệp: đó là chế độ tiết kiệm pin sinh học siêu đỉnh để giữ oxy trong vòng ba mươi phút lặn sâu, trước khi tim vọt lên ba mươi bảy nhịp mỗi phút lúc nổi lên hít thở!
```
**Part 4** → `audio/vs/scene02_p4.wav` (148 ký tự) · 🎭 cameo `be_con`

```text
Bác sĩ ơi, cháu đọc sách thấy bảo tim cá voi xanh to bằng chiếc xe ô tô, còn con người có thể bơi lọt thỏm qua động mạch chủ của nó có đúng không ạ?
```
**Part 5** → `audio/vs/scene02_p5.wav` (248 ký tự) · mood `nghiem_trang_gia`

```text
[laughter] Cảm ơn cháu đã hỏi trúng một huyền thoại truyền miệng suốt hàng chục năm nay! Vào năm hai ngàn không trăm mười bốn, khi các nhà khoa học bảo quản trái tim thật của một chú cá voi xanh, kết quả khám nghiệm đã bóc phốt sạch sẽ lời đồn kia!
```
**Part 6** → `audio/vs/scene02_p6.wav` (190 ký tự) · mood `nghiem_trang_gia`

```text
Trái tim thật nặng một trăm tám mươi ki-lô-gam, kích thước khoảng một phẩy năm mét mỗi chiều — tức là cỡ một chiếc xe golf nhỏ hoặc bàn ăn gia đình, chứ không to bằng chiếc ô tô bốn chỗ đâu!
```
**Part 7** → `audio/vs/scene02_p7.wav` (196 ký tự) · mood `nghiem_trang_gia`

```text
Còn đường kính động mạch chủ thực tế đo được là hai mươi ba xăng-ti-mét — rộng ngang chiếc đĩa ăn cơm, bạn thò đầu hay thò cánh tay vào thử thì được chứ tuyệt đối không ai bơi lọt qua nổi đâu nhé!
```

### scene03 — THỰC ĐƠN 4 TẤN NHUYỄN THỂ MỖI NGÀY
*Thẻ chương:* TẤM LỌC SỪNG THAY CHO HÀM RĂNG

*Badge:* `NỘI SOI DẠ DÀY` · *mood mặc định:* `bi_hai`

**Part 0** → `audio/vs/scene03_p0.wav` (342 ký tự) · mood `bi_hai`

```text
Chuyển sang hạng mục khám tiêu hóa, đây mới là phần khiến tôi bất lực nhất với Gã Khổng Lồ Trầm Lặng! Thân hình dài ba mươi mét, nặng một trăm năm mươi tấn, tưởng đâu mỗi bữa ngài phải nhai nuốt vài con cá mập hay cá ngừ khổng lồ cho bõ công mang thân xác vĩ đại. [sigh] Nhưng khi luồn ống nội soi vào dạ dày bệnh nhân, kết quả lại toàn là...
```
**Part 1** → `audio/vs/scene03_p1.wav` (65 ký tự) · mood `bi_hai`

```text
những con tép biển tí hon bé bằng đốt ngón tay gọi là nhuyễn thể!
```
**Part 2** → `audio/vs/scene03_p2.wav` (230 ký tự) · mood `don_dap`

```text
Trời đất ơi, bệnh nhân nặng nhất Trái Đất nhưng lại hoàn toàn KHÔNG có lấy một chiếc răng nào trong miệng! Thay vào đó, vòm miệng trên của nó gắn hàng trăm tấm sừng lược dày đặc màu nâu vàng giống hệt chiếc lược chải tóc khổng lồ!
```
**Part 3** → `audio/vs/scene03_p3.wav` (187 ký tự) · mood `don_dap`

```text
Mỗi cú há miệng táp nước, cái cổ họng xếp nếp đàn hồi phình ra như chiếc túi khổng lồ, rồi cái lưỡi hai tấn rưỡi ép sạch nước biển ra ngoài qua kẽ lược, giữ lại nguyên cả một mẻ tép biển!
```
**Part 4** → `audio/vs/scene03_p4.wav` (178 ký tự) · mood `hao_hung`

```text
Trong mùa cao điểm kiếm ăn, một chú cá voi xanh phải xơi tới bốn tấn nhuyễn thể mỗi ngày — tương đương khoảng bốn mươi triệu con tép tí hon chui vào bụng chỉ trong một ngày trời!
```
**Part 5** → `audio/vs/scene03_p5.wav` (215 ký tự) · mood `hao_hung`

```text
Nghe thì giống ăn cơm từng hạt vậy, nhưng thực chất mỗi cú đớp nước một ngụm gọn ơ của ngài có thể thu về hàng trăm ký tép biển giàu năng lượng, biến thức ăn nhỏ bé nhất đại dương thành khối cơ bắp lớn nhất lịch sử!
```
**Part 6** → `audio/vs/scene03_p6.wav` (156 ký tự) · 🎭 cameo `chu_ngo_ngac`

```text
Ủa bác sĩ ơi, thế tại sao cái con to đùng dài ba mươi mét này không ăn cá thu, cá ngừ hay hải cẩu cho nhanh no mà cứ phải đi lọc từng con tép nhỏ xíu thế ạ?
```
**Part 7** → `audio/vs/scene03_p7.wav` (311 ký tự) · mood `nghiem_trang_gia`

```text
[laughter] Câu hỏi cực kỳ thông minh đấy anh bạn tò mò! Khi khám nghiệm đường thực quản của Gã Khổng Lồ Trầm Lặng, tôi phát hiện một bí mật giải phẫu hết sức ngộ nghĩnh: cổ họng của nó tuy nối với chiếc miệng khổng lồ nhưng thực chất đường kính thực quản lại... hẹp bất ngờ chỉ to hơn quả bưởi một chút mà thôi!
```
**Part 8** → `audio/vs/scene03_p8.wav` (346 ký tự) · mood `nghiem_trang_gia`

```text
Nghĩa là ngay cả khi muốn nuốt chửng một con cá lớn hay một thợ lặn xấu số nào đó, cổ họng của cá voi xanh cũng hoàn toàn không thể nuốt trôi nổi! Thiết kế cổ họng nhỏ kết hợp với tấm lọc lược sừng là chìa khóa giúp nó ăn thẳng vào tầng sinh vật đông đúc và dồi dào bậc nhất đại dương mà chẳng cần mất sức rượt đuổi bất kỳ con mồi nhanh nhẹn nào!
```

### scene04 — MÁY PHÁT SÓNG ÂM 188 DECIBEL
*Thẻ chương:* CÁ VOI CON BÚ 380 LÍT SỮA MỖI NGÀY

*Badge:* `ĐO THÍNH LỰC` · *mood mặc định:* `hao_hung`

**Part 0** → `audio/vs/scene04_p0.wav` (219 ký tự) · mood `don_dap`

```text
Cẩn thận bịt tai lại nhé các đồng nghiệp khi chúng ta bước vào phòng đo thính lực! Gã Khổng Lồ Trầm Lặng không chỉ là loài to xác nhất mà còn sở hữu giọng hát trầm rung chuyển đáy biển thuộc hàng lớn nhất giới sinh vật!
```
**Part 1** → `audio/vs/scene04_p1.wav` (151 ký tự) · mood `don_dap`

```text
Tiếng gọi bầy đàn tần số cực thấp của cá voi xanh đạt cường độ tới một trăm tám mươi tám đê-xi-ben — lớn hơn cả động cơ máy bay phản lực đang cất cánh!
```
**Part 2** → `audio/vs/scene04_p2.wav` (204 ký tự) · mood `hao_hung`

```text
[surprise-oh] Nhờ sóng âm tần số thấp truyền cực tốt trong nước biển lạnh, hai con cá voi xanh cách nhau xa tới tám trăm cây số vẫn nghe rõ mồn một tiếng trò chuyện của nhau giữa lòng đại dương mênh mông!
```
**Part 3** → `audio/vs/scene04_p3.wav` (263 ký tự) · mood `hao_hung`

```text
Thậm chí ở khoa nhi bên cạnh, chú cá voi con mới chào đời đã nặng tới hai tấn rưỡi và dài bảy mét — lớn bằng một con hà mã trưởng thành — và mỗi ngày bé con bú gần ba trăm tám mươi lít sữa béo đặc sệt để tăng tới chín mươi ki-lô-gam cân nặng mỗi hai mươi bốn giờ!
```
**Part 4** → `audio/vs/scene04_p4.wav` (288 ký tự) · mood `don_dap`

```text
Tại sao sữa của cá voi xanh mẹ lại làm con tăng cân nhanh chóng mặt như thổi bong bóng vậy? Khi phân tích mẫu sữa trong phòng thí nghiệm, cả khoa nhi phải tròn mắt kinh ngạc: sữa cá voi xanh có độ đặc quánh như kem đánh răng hoặc phô mai lỏng, chứa tới gần năm mươi phần trăm là chất béo!
```
**Part 5** → `audio/vs/scene04_p5.wav` (191 ký tự) · mood `don_dap`

```text
Điều này giúp dòng sữa không bị tan loãng trong nước biển mặn khi cá voi con bú dưới nước, đồng thời nhanh chóng đắp cho bé con lớp mỡ dày giữ ấm trước khi di cư tới những vùng biển lạnh giá!
```
**Part 6** → `audio/vs/scene04_p6.wav` (139 ký tự) · 🎭 cameo `ong_gia_ke`

```text
Này bác sĩ ơi, hồi xưa ông đi biển thấy cột nước nó phun lên cao bằng cả tòa nhà ba tầng, có phải nó phun nước biển từ trong phổi ra không?
```
**Part 7** → `audio/vs/scene04_p7.wav` (237 ký tự) · mood `nghiem_trang_gia`

```text
[laughter] Cụ già hỏi đúng lỗi hiểu lầm kinh điển trên phim hoạt hình luôn đấy ạ! Cột hơi trắng xóa cao gần chín mét phun thẳng lên bầu trời từ đỉnh đầu Gã Khổng Lồ Trầm Lặng hoàn toàn KHÔNG phải nước biển lấy từ dạ dày hay phổi đâu nhé!
```
**Part 8** → `audio/vs/scene04_p8.wav` (352 ký tự) · mood `nghiem_trang_gia`

```text
Đó thực chất chỉ là hơi thở nóng ẩm đầy áp suất thoát ra từ hai lỗ mũi trên đỉnh đầu gặp không khí lạnh ngoài biển nên ngưng tụ thành cột sương trắng giống hệt hơi thở của chúng ta vào sáng mùa đông giá rét! Đôi phổi khổng lồ của nó cho phép thay mới gần chín mươi phần trăm lượng khí trong một hơi thở, gấp bốn đến năm lần hiệu suất lá phổi con người!
```

### scene05 — CUỘC CHẠM TRÁN VỚI 75 CÁ VOI SÁT THỦ
*Thẻ chương:* VÌ SAO KHÔNG THỂ LẶN SÂU MÃI MÃI

*Badge:* `BỆNH ÁN NGUY HIỂM` · *mood mặc định:* `don_dap`

**Part 0** → `audio/vs/scene05_p0.wav` (326 ký tự) · mood `tram_bi_an`

```text
Khán giả trên kênh từng thắc mắc trong hồ sơ cấp cứu: to lớn gấp hàng chục lần như vậy tại sao Gã Khổng Lồ Trầm Lặng thỉnh thoảng vẫn bị bầy Cá Voi Sát Thủ từ Tập ba mươi lăm rượt đuổi nhiều giờ liền mà không lặn xuống đáy vực trốn cho xong? Là bác sĩ theo dõi sinh lý hô hấp, tôi xin giải thích ngay cho các đồng nghiệp hiểu!
```
**Part 1** → `audio/vs/scene05_p1.wav` (309 ký tự) · mood `don_dap`

```text
Cá voi xanh tuy khổng lồ nhưng lại là động vật thở bằng phổi như chúng ta! Chỉ cần không khí hết dần sau khoảng hai mươi đến ba mươi phút, nó bắt buộc phải trồi lên mặt nước để lấy oxy — và bầy sát thủ thông minh kia biết thừa quy luật đó nên luôn bơi vây kín bên trên suốt ba giờ đồng hồ ép đối thủ kiệt sức!
```
**Part 2** → `audio/vs/scene05_p2.wav` (217 ký tự) · mood `don_dap`

```text
Tuy nhiên, trong thế giới tự nhiên, chỉ những cá thể non yếu hoặc bị bầy đàn cực lớn tới bảy mươi lăm con quây kín mới lâm nguy, chứ một chú cá voi trưởng thành khỏe mạnh vẫn là tượng đài sừng sững ít kẻ dám đụng vào.
```
**Part 3** → `audio/vs/scene05_p3.wav` (271 ký tự) · mood `hao_hung`

```text
Thêm một bí mật thể lực cực đỉnh ở khoa tim mạch đại dương: mặc dù nặng tới một trăm năm mươi tấn tương đương hai mươi lăm con voi châu Phi gộp lại, Gã Khổng Lồ Trầm Lặng lại có thể bứt tốc đạt vận tốc gần năm mươi cây số một giờ trong những chặng ngắn khi gặp nguy hiểm!
```
**Part 4** → `audio/vs/scene05_p4.wav` (186 ký tự) · mood `hao_hung`

```text
Và điều đáng nể hơn cả là khả năng nhịn ăn siêu phàm suốt bốn đến sáu tháng trời mỗi mùa đông khi bơi hàng ngàn cây số từ vùng cực giàu tép biển về vùng biển nhiệt đới ấm áp để sinh con!
```
**Part 5** → `audio/vs/scene05_p5.wav` (169 ký tự) · mood `bi_hai`

```text
Suốt nửa năm di cư sinh sản ở vùng nước ấm nghèo thức ăn đó, cá voi xanh mẹ sống hoàn toàn bằng lượng mỡ dự trữ khổng lồ tích tụ dưới lớp da dày tới ba mươi xăng-ti-mét!
```
**Part 6** → `audio/vs/scene05_p6.wav` (244 ký tự) · mood `bi_hai`

```text
Trong khi bản thân không ăn lấy một con tép nào, bà mẹ vĩ đại ấy vẫn bơm đều đặn gần bốn trăm lít sữa siêu béo mỗi ngày để nuôi con lớn như thổi, chấp nhận sụt mất hàng chục tấn trọng lượng cơ thể trước khi dẫn con quay trở về vùng cực kiếm ăn!
```

### scene06 — BÀI HỌC BẢO VỆ ĐẠI DƯƠNG & TẬP 54
*Thẻ chương:* BÓNG ĐEN BÍ ẨN NƯỚC DÃI ĐỘC TẬP 54

*Badge:* `KẾT LUẬN Y KHOA` · *mood mặc định:* `am_ap`

**Part 0** → `audio/vs/scene06_p0.wav` (381 ký tự) · mood `am_ap`

```text
Bệnh án số năm mươi ba xin khép lại với một kết luận vừa diệu kỳ vừa đáng suy ngẫm: trái tim một trăm tám mươi ki-lô-gam đập chỉ hai lần mỗi phút khi lặn sâu, ăn bốn tấn tép nhỏ bằng tấm lọc lược sừng, và hát vang tám trăm cây số — Gã Khổng Lồ Trầm Lặng là kiệt tác sống của đại dương cần được chúng ta chung tay giữ gìn vùng biển xanh sạch khỏi tiếng ồn tàu thủy và rác thải nhựa!
```
**Part 1** → `audio/vs/scene06_p1.wav` (201 ký tự) · mood `am_ap`

```text
Trong ba phát hiện y khoa hôm nay — tim hai nhịp một phút, bóc phốt động mạch hai mươi ba xăng-ti-mét hay ăn bốn tấn tép nhỏ — điều gì làm bạn kinh ngạc nhất? Hãy chia sẻ ở phần bình luận bên dưới nhé!
```
**Part 2** → `audio/vs/scene06_p2.wav` (275 ký tự) · mood `tram_bi_an`

```text
Khoan đã! Vừa có giấy triệu tập gửi khẩn cấp từ tòa án hòn đảo núi lửa nhiệt đới cho phiên tòa Tập năm mươi tư! Bị cáo mang chiếc BÓNG ĐEN dài ba mét giống một con rồng cổ đại đang bị kết tội oan suốt ba mươi năm qua rằng vết cắn của nó chỉ gây nhiễm trùng bằng nước dãi bẩn!
```
**Part 3** → `audio/vs/scene06_p3.wav` (321 ký tự) · mood `tram_bi_an`

```text
Nhưng bằng chứng mới nhất năm hai ngàn không trăm lẻ chín lại phanh phui một sự thật rùng mình: bên dưới hàm răng phủ lớp sắt màu cam sắc lẹm ấy ẩn giấu tuyến NỌC ĐỘC thực thụ — thậm chí con cái còn có khả năng sinh con mà chẳng cần bạn đời! Bạn đoán xem bóng đen 'rồng sống' bị đổ oan ba thập kỷ ấy là loài sinh vật nào?
```
**Part 4** → `audio/vs/scene06_p4.wav` (65 ký tự) · mood `tram_bi_an`

```text
Hãy ghi tên dự đoán vào phần bình luận chờ phiên tòa tập sau nhé!
```

### Shorts → `audio/vs/shorts.wav`

```text
[surprise-oh] Tin nổi không: sinh vật lớn nhất lịch sử Trái Đất dài ba mươi mét nặng một trăm năm mươi tấn lại sở hữu một trái tim nặng tới một trăm tám mươi ki-lô-gam — nhưng có lúc chỉ đập hai lần mỗi phút! Bệnh nhân khổng lồ này chính là Cá Voi Xanh! Khi lặn sâu săn mồi dưới đáy biển tối, nhịp tim của nó tự động tụt xuống chỉ còn hai nhịp mỗi phút để tiết kiệm oxy, cứ ba mươi giây mới đập một tiếng thình thịch! [laughter] Thú vị hơn nữa, nhiều người hay đồn tim cá voi to bằng ô tô và người bơi lọt động mạch — nhưng khám nghiệm thực tế chỉ to bằng chiếc xe golf, còn động mạch rộng hai mươi ba xăng-ti-mét chỉ vừa chiếc đĩa ăn cơm! Và gã khổng lồ một trăm năm mươi tấn này không hề có răng, sống hoàn toàn bằng cách lọc bốn tấn tép biển tí hon mỗi ngày qua tấm lược sừng khổng lồ!
```

**Whisper prompt:** `Cá Voi Xanh, Balaenoptera musculus, Gã Khổng Lồ Trầm Lặng, Goldbogen, ECG, một trăm tám mươi ki-lô-gam, hai lần mỗi phút, nhuyễn thể, một trăm năm mươi tấn, Rồng Komodo`

**display_fix (chữ đọc → chữ hiện trên phụ đề):**

| Lời đọc | Phụ đề |
|---|---|
| Tập năm mươi ba | Tập 53 |
| năm mươi ba | 53 |
| năm mươi tư | 54 |
| Tập ba mươi lăm | Tập 35 |
| ba mươi lăm | 35 |
| một trăm năm mươi tấn | 150 tấn |
| Một trăm năm mươi tấn | 150 tấn |
| ba mươi mét | 30m |
| Ba mươi mét | 30m |
| một trăm tám mươi ki-lô-gam | 180kg |
| Một trăm tám mươi ki-lô-gam | 180kg |
| hai lần mỗi phút | 2 nhịp/phút |
| hai nhịp mỗi phút | 2 nhịp/phút |
| bốn đến tám nhịp mỗi phút | 4-8 nhịp/phút |
| ba mươi bảy nhịp mỗi phút | 37 nhịp/phút |
| bảy mươi nhịp mỗi phút | 70 nhịp/phút |
| Ba mươi giây | 30 giây |
| ba mươi giây | 30 giây |
| hai mươi ba xăng-ti-mét | 23cm |
| một phẩy năm mét | 1,5m |
| bốn tấn | 4 tấn |
| Bốn tấn | 4 tấn |
| bốn mươi triệu con | 40 triệu con |
| tám trăm ki-lô-mét | 800km |
| tám trăm cây số | 800km |
| một trăm tám mươi tám đê-xi-ben | 188 dB |
| ba trăm tám mươi lít | 380 lít |
| chín mươi ki-lô-gam | 90kg |
| hai tấn rưỡi | 2,5 tấn |
| bảy mét | 7m |
| hai mươi đến ba mươi phút | 20-30 phút |
| ba mươi phút | 30 phút |
| ba mươi năm | 30 năm |
| ba giờ | 3 giờ |
| hai mươi bốn giờ | 24 giờ |
| bảy mươi lăm con | 75 con |
| hai ngàn không trăm mười chín | 2019 |
| năm hai ngàn không trăm mười chín | năm 2019 |
| hai ngàn không trăm mười bốn | 2014 |
| năm hai ngàn không trăm mười bốn | năm 2014 |
| năm hai ngàn không trăm lẻ chín | năm 2009 |
| năm mươi | 50 |
| năm mươi phần trăm | 50% |
| chín mươi phần trăm | 90% |
| chín mươi tuổi | 90 tuổi |
| chín mét | 9m |
| ba mươi xăng-ti-mét | 30cm |
| năm mươi cây số | 50km/h |
| bốn đến sáu tháng | 4-6 tháng |
| bốn trăm lít | 400 lít |
| hai mươi lăm con voi | 25 con voi |
| bốn đến năm lần | 4-5 lần |
| hai trăm | 200 |
| ba trăm | 300 |
| một trăm | 100 |
| Gôn-bô-ghen | Goldbogen |

## 4. Phân cảnh video dài — từng beat

Cột *Lời thoại lúc hình hiện* lấy từ `audio/long_words_fixed.json` (đúng những chữ giọng đọc nói khi hình trên màn hình). Sticker: `giá trị · nhãn · bên/y · target[x,y]` (tỉ lệ 0..1 trên ảnh gốc, là điểm mũi tên chỉ vào).

### scene01 · KHÁM SINH VẬT LỚN NHẤT LỊCH SỬ · 80.8s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:11.3 (11.3s) | L01 | Chào mừng các đồng nghiệp đến với ca khám bệnh ngoại cỡ nhất trong sự nghiệp y khoa của tôi! Hôm nay phòng khám của chúng ta không tiếp đón bệnh nhân nhỏ bé nằm vừa trên giường bệnh nữa, mà phải thuê hẳn một vịnh biển sâu làm phòng cấp cứu! |  | Phòng khám ngoại cỡ trên mặt vịnh biển xanh: bác sĩ hoạt hình mặc áo blouse trắng đứng trên chiếc phao cầm ống nghe khổng lồ tiếp đón bảng hồ sơ X-quang lớn. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này. |
| b02 | 00:11.3–00:19.7 (8.4s) | L02 | Xin trân trọng giới thiệu bệnh nhân số 53: dài 30m và nặng tới 150 tấn — lớn hơn tất cả mọi loài khủng long từng bước đi trên Trái Đất! | **30M - 150T** · lớn hơn mọi khủng long · L/320 · [0.38, 0.5] | So sánh kích thước choáng ngợp: TRÁI là chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây dài 30m nặng 150 tấn nằm cạnh thước đo xanh cyan; PHẢI là mô hình khủng long cổ dài hóa thạch nhỏ hơn đặt bên cạnh. |
| b03 | 00:19.7–00:31.5 (11.8s) | L03 | Trong y bạ đại dương, chúng tôi gọi ngài là Gã Khổng Lồ Trầm Lặng, còn thế giới biết đến với tên Cá Voi Xanh! Hãy xem qua vài con số khám tổng quát khiến bác sĩ trưởng khoa như tôi cũng phải tháo kính lau mồ hôi: |  | BÊN TRÁI bác sĩ trưởng khoa tháo kính lau mồ hôi trước bảng thông số; BÊN PHẢI là khung X-quang miệng cá voi chuẩn bị mở. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này. |
| b04 | 00:31.5–00:37.2 (5.7s) | L04 | chỉ riêng chiếc lưỡi mềm mại trong miệng bệnh nhân đã nặng ngang một con voi châu Phi trưởng thành khoảng 2,5 tấn! | **2,5 TẤN** · lưỡi nặng bằng con voi · R/350 · [0.65, 0.55] | Trên bàn cân y khoa ở GIỮA: chiếc lưỡi khổng lồ của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây đặt cân thăng bằng ngang ngửa với một chú voi châu Phi nặng 2,5 tấn. |
| b05 | 00:37.2–00:44.1 (6.9s) | L05 | Báo cáo bác sĩ ơi, bệnh nhân vừa há miệng cho chúng ta chụp ảnh họng... mà hình như chứa lọt nguyên một đội bóng đá luôn ạ! |  | BÊN TRÁI là cô y tá trợ lý hoạt hình cầm ống nghe y tế ngoại cỡ và bảng kẹp X-quang xanh soi đèn pin; BÊN PHẢI mô hình miệng cá voi khổng lồ mở rộng chứa vừa một đội bóng đá tí hon 11 cầu thủ hoạt hình đứng vẫy tay bên trong. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này. |
| b06 | 00:44.1–00:52.7 (8.6s) | L06 | Đúng đấy cô trợ lý, mở đèn nội soi thật sáng vào nào! Miệng của Gã Khổng Lồ Trầm Lặng khi căng phồng lên như quả bóng bay khổng lồ có thể chứa hàng chục tấn nước biển cùng lúc! |  | Miệng của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây căng phồng nếp gấp cổ họng xuống dưới như quả bóng bay nước biển khổng lồ trong khi bác sĩ bật đèn nội soi sáng rực. |
| b07 | 00:52.7–01:04.0 (11.3s) | L07 | Khi mở rộng hết cỡ, phần túi họng xếp nếp dưới cằm nó dãn rộng ra như một chiếc dù khổng lồ chứa lượng nước tương đương với thể tích của toàn bộ cơ thể nó cộng lại! Nhưng khoan vội kết luận đây là một con quái vật khỏe mạnh bình thường. |  | Bản đồ X-quang cổ họng chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây phồng to như chiếc dù khổng lồ chứa lượng nước biển tương đương cả thể tích cơ thể nó. |
| b08 | 01:04.0–01:10.7 (6.7s) | L08 | Khi gắn cảm biến y tế lên lồng ngực bệnh nhân, tôi phát hiện ba chỉ số sinh tồn vô lý đến mức... tưởng như sách giáo khoa bị in nhầm! |  | Bác sĩ dán ba cảm biến xanh cyan lên ngực chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây, màn hình hiển thị 3 chỉ số sinh tồn chớp đỏ kỳ lạ cùng sách giáo khoa mở tung. |
| b09 | 01:10.7–01:20.8 (10.1s) | L09 | Ngay cả tuổi thọ tối đa của bệnh nhân này cũng khiến giới y khoa nể phục: các vòng sáp trong ống tai tiết lộ cá voi xanh có thể sống tới hơn 90 tuổi, bơi ngang dọc suốt gần một thế kỷ qua mọi đại dương! | **90 TUỔI** · tuổi thọ gần 1 thế kỷ · L/330 · [0.5, 0.5] | Bác sĩ soi kính lúp vào vòng sáp trong ống tai của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây hiện biểu tượng bánh sinh nhật 90 tuổi bơi xuyên suốt gần một thế kỷ. |

### scene02 · KIỂM TRA TIM VÀ LỜI ĐỒN ĐỘNG MẠCH · 80.8s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:12.7 (12.7s) | L10 | Mời cả phòng khám nhìn thẳng lên màn hình điện tâm đồ ngay bây giờ! Vào năm 2019, nhóm nghiên cứu dẫn đầu bởi giáo sư Goldbogen đã lần đầu tiên gắn thành công giác hút đo nhịp tim lên một chú cá voi xanh hoang dã giữa biển khơi. |  | Màn hình điện tâm đồ ECG y khoa cỡ lớn ở GIỮA khung: nhóm nghiên cứu giáo sư Goldbogen năm 2019 gắn giác hút đo nhịp tim lên lưng cá voi ngoài biển. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này. |
| b02 | 00:12.7–00:20.3 (7.6s) | L11 | Khi bệnh nhân bắt đầu lặn sâu xuống đáy biển tối thẫm để tìm thức ăn, đường biểu đồ ECG làm tất cả bác sĩ suýt ngừng thở theo! |  | chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây lặn sâu xuống tầng nước tối thẫm tìm thức ăn, tấm phim X-quang lồng ngực phát sáng cyan khiến các bác sĩ nín thở theo dõi. |
| b03 | 00:20.3–00:32.3 (12.0s) | L12 | Nhịp tim của sinh vật 150 tấn ấy bỗng tụt dốc không phanh xuống còn 4-8 nhịp/phút, thậm chí ở đáy sâu kỷ lục chỉ còn đập đúng 2 nhịp/phút! 30 giây đồng hồ trôi qua mới nghe thấy một tiếng thình thịch! | **2 NHỊP/P** · tiết kiệm khi lặn sâu · R/330 · [0.55, 0.5] | Cận cảnh màn hình ECG phát sáng: đường nhịp tim tụt từ 4-8 nhịp/phút xuống đáy kỷ lục chỉ còn 2 nhịp/phút cứ 30 giây nháy 1 tiếng. |
| b04 | 00:32.3–00:43.3 (11.0s) | L13 | Đừng hoảng loạn nhấn máy sốc tim nhé đồng nghiệp: đó là chế độ tiết kiệm pin sinh học siêu đỉnh để giữ oxy trong vòng 30 phút lặn sâu, trước khi tim vọt lên 37 nhịp/phút lúc nổi lên hít thở! | **37 NHỊP/P** · nhịp tim lúc trồi thở · L/350 · [0.65, 0.45] | Bác sĩ giơ tay ngăn cô y tá cầm máy sốc tim, chỉ sang biểu đồ chế độ tiết kiệm pin 30 phút lặn sâu và cảnh chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây trồi lên mặt nước thở làm nhịp tim vọt lên 37 nhịp/phút. |
| b05 | 00:43.3–00:55.2 (11.9s) | L14 | Bác sĩ ơi, cháu đọc sách thấy bảo tim cá voi xanh to bằng chiếc xe ô tô, còn con người có thể bơi lọt thỏm qua động mạch chủ của nó có đúng không ạ? Cảm ơn cháu đã hỏi trúng một huyền thoại truyền miệng suốt hàng chục năm nay! |  | BÊN TRÁI là bé con hoạt hình đội nón thám hiểm cầm sách hỏi ngơ ngác giơ cuốn sách cũ vẽ người thợ lặn bơi vào ống động mạch to như đường hầm xe hơi ở BÊN PHẢI có dấu chấm hỏi lớn. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này. |
| b06 | 00:55.2–01:03.4 (8.2s) | L15 | Vào năm 2014, khi các nhà khoa học bảo quản trái tim thật của một chú cá voi xanh, kết quả khám nghiệm đã bóc phốt sạch sẽ lời đồn kia! Trái tim thật |  | Trong phòng giải phẫu bảo quản năm 2014: các nhà khoa học bật đèn soi khám nghiệm mô hình trái tim thật to lớn, bóc phốt lời đồn cũ. |
| b07 | 01:03.4–01:13.5 (10.1s) | L16 | nặng 180kg, kích thước khoảng 1,5m mỗi chiều — tức là cỡ một chiếc xe golf nhỏ hoặc bàn ăn gia đình, chứ không to bằng chiếc ô tô bốn chỗ đâu! Còn đường kính động mạch chủ thực tế đo | **TIM 180KG** · cỡ chiếc xe golf · L/320 · [0.35, 0.52] | So sánh kích thước thật ở GIỮA: đặt mô hình trái tim 180kg cao 1,5m bên cạnh chiếc xe golf 4 bánh cỡ bằng đúng nó, nhỏ hơn chiếc xe ô tô bị gạch dấu X đỏ. |
| b08 | 01:13.5–01:20.8 (7.3s) | L17 | được là 23cm — rộng ngang chiếc đĩa ăn cơm, bạn thò đầu hay thò cánh tay vào thử thì được chứ tuyệt đối không ai bơi lọt qua nổi đâu nhé! | **RỘNG 23CM** · bằng chiếc đĩa ăn cơm · R/360 · [0.65, 0.52] | Ở GIỮA đặt lát cắt ống động mạch chủ 23cm cạnh một chiếc đĩa ăn cơm vừa khít, chứng minh chỉ thò được đầu hoặc tay chứ không thể bơi lọt. |

### scene03 · THỰC ĐƠN 4 TẤN NHUYỄN THỂ MỖI NGÀY · 100.7s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:07.6 (7.6s) | L18 | Chuyển sang hạng mục khám tiêu hóa, đây mới là phần khiến tôi bất lực nhất với Gã Khổng Lồ Trầm Lặng! Thân hình dài 30m, nặng 150 tấn, |  | Trong phòng nội soi tiêu hóa: bác sĩ lắc đầu bất lực bên cạnh bảng hồ sơ ghi 30m dài và 150 tấn của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây. |
| b02 | 00:07.6–00:21.2 (13.7s) | L19 | tưởng đâu mỗi bữa ngài phải nhai nuốt vài con cá mập hay cá ngừ khổng lồ cho bõ công mang thân xác vĩ đại. Nhưng khi luồn ống nội soi vào dạ dày bệnh nhân, kết quả lại toàn là... những con tép biển tí hon bé bằng đốt ngón tay gọi là nhuyễn thể! Trời đất |  | BÊN TRÁI là suy nghĩ tưởng tượng hài hước vẽ cá voi ăn cá mập cá ngừ lớn; BÊN PHẢI ống nội soi soi thẳng vào dạ dày toàn các chấm đỏ tí hon bằng đốt ngón tay. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này. |
| b03 | 00:21.2–00:31.4 (10.1s) | L20 | ơi, bệnh nhân nặng nhất Trái Đất nhưng lại hoàn toàn KHÔNG có lấy một chiếc răng nào trong miệng! Thay vào đó, vòm miệng trên của nó gắn hàng trăm tấm sừng lược dày đặc màu nâu vàng giống hệt chiếc lược chải tóc khổng lồ! |  | Miệng chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây há rộng cho bác sĩ kiểm tra cho thấy hoàn toàn KHÔNG có răng, chỉ có hàng trăm tấm sừng lược màu nâu vàng giống những chiếc lược chải tóc khổng lồ. |
| b04 | 00:31.4–00:43.6 (12.3s) | L21 | Mỗi cú há miệng táp nước, cái cổ họng xếp nếp đàn hồi phình ra như chiếc túi khổng lồ, rồi cái lưỡi 2,5 tấn ép sạch nước biển ra ngoài qua kẽ lược, giữ lại nguyên cả một mẻ tép biển! Trong mùa cao điểm kiếm ăn, một chú cá voi xanh phải xơi |  | Cổ họng xếp nếp đàn hồi của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây phình ra như chiếc túi khổng lồ rồi cái lưỡi 2,5 tấn ép sạch nước biển qua kẽ lược giữ lại mẻ tép biển. |
| b05 | 00:43.6–00:49.8 (6.2s) | L22 | tới 4 tấn nhuyễn thể mỗi ngày — tương đương khoảng 40 triệu con tép tí hon chui vào bụng chỉ trong một ngày trời! | **4 TẤN/NGÀY** · 40 triệu con tép biển · L/330 · [0.35, 0.5] | Trên bàn cân y khoa: BÊN TRÁI chất đống núi 4 tấn tép nhuyễn thể màu cam rực tương đương 40 triệu con; BÊN PHẢI chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây 150 tấn thưởng thức ngon lành. |
| b06 | 00:49.8–01:01.3 (11.4s) | L23 | Nghe thì giống ăn cơm từng hạt vậy, nhưng thực chất mỗi cú đớp nước một ngụm gọn ơ của ngài có thể thu về hàng trăm ký tép biển giàu năng lượng, biến thức ăn nhỏ bé nhất đại dương thành khối cơ bắp lớn nhất lịch sử! |  | chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây đớp gọn một ngụm nước lớn thu về cả đống tép biển đỏ rực biến thành nguồn năng lượng xanh sáng lấp lánh chạy vào bắp thịt khổng lồ. |
| b07 | 01:01.3–01:13.2 (11.9s) | L24 | Ủa bác sĩ ơi, thế tại sao cái con to đùng dài 30m này không ăn cá thu, cá ngừ hay hải cẩu cho nhanh no mà cứ phải đi lọc từng con tép nhỏ xíu thế ạ? Câu hỏi cực kỳ thông minh đấy anh bạn tò mò! |  | BÊN TRÁI chú nhân vật hoạt hình ngơ ngác gãi đầu mặc áo blouse nhỏ tò mò gãi đầu thắc mắc chỉ vào đĩa cá thu cá ngừ to lớn; BÊN PHẢI khung X-quang cổ họng bí ẩn có dấu chấm hỏi xanh. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này. |
| b08 | 01:13.2–01:22.0 (8.9s) | L25 | Khi khám nghiệm đường thực quản của Gã Khổng Lồ Trầm Lặng, tôi phát hiện một bí mật giải phẫu hết sức ngộ nghĩnh: cổ họng của nó tuy nối với chiếc miệng khổng lồ nhưng thực chất đường kính thực quản lại... |  | Sơ đồ cắt lớp thực quản X-quang ở GIỮA: cổ họng chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây đặt cạnh một quả bưởi xanh vừa khít, không thể nuốt lọt cá lớn hay thợ lặn. |
| b09 | 01:22.0–01:31.8 (9.7s) | L25 | hẹp bất ngờ chỉ to hơn quả bưởi một chút mà thôi! Nghĩa là ngay cả khi muốn nuốt chửng một con cá lớn hay một thợ lặn xấu số nào đó, cổ họng của cá voi xanh cũng hoàn toàn không thể nuốt trôi nổi! |  | Sơ đồ cắt lớp thực quản X-quang ở GIỮA: cổ họng chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây đặt cạnh một quả bưởi xanh vừa khít, không thể nuốt lọt cá lớn hay thợ lặn. |
| b10 | 01:31.8–01:40.7 (9.0s) | L26 | Thiết kế cổ họng nhỏ kết hợp với tấm lọc lược sừng là chìa khóa giúp nó ăn thẳng vào tầng sinh vật đông đúc và dồi dào bậc nhất đại dương mà chẳng cần mất sức rượt đuổi bất kỳ con mồi nhanh nhẹn nào! |  | chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây lướt nhẹ thong dong qua đám mây tép biển dày đặc nhất đại dương mà chẳng cần phải tốn sức rượt đuổi bất kỳ con mồi nhanh nhẹn nào. |

### scene04 · MÁY PHÁT SÓNG ÂM 188 DECIBEL · 99.6s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:10.6 (10.6s) | L27 | Cẩn thận bịt tai lại nhé các đồng nghiệp khi chúng ta bước vào phòng đo thính lực! Gã Khổng Lồ Trầm Lặng không chỉ là loài to xác nhất mà còn sở hữu giọng hát trầm rung chuyển đáy biển thuộc hàng lớn nhất giới sinh vật! |  | Trong phòng đo thính lực: bác sĩ đeo bịt tai chống ồn thật dày đứng nhìn chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây phát sóng âm xanh cyan rung chuyển nước biển với bảng đo 188 dB lớn hơn máy bay phản lực. |
| b02 | 00:10.6–00:18.4 (7.8s) | L28 | Tiếng gọi bầy đàn tần số cực thấp của cá voi xanh đạt cường độ tới 188 dB — lớn hơn cả động cơ máy bay phản lực đang cất cánh! | **188 DB** · hơn máy bay phản lực · R/330 · [0.65, 0.45] | Trong phòng đo thính lực: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây phát sóng âm xanh cyan đạt mức 188 dB (lớn hơn máy bay phản lực) rung chuyển đáy biển. |
| b03 | 00:18.4–00:28.2 (9.7s) | L29 | Nhờ sóng âm tần số thấp truyền cực tốt trong nước biển lạnh, hai con cá voi xanh cách nhau xa tới 800km vẫn nghe rõ mồn một tiếng trò chuyện của nhau giữa lòng đại dương mênh mông! | **XA 800KM** · trò chuyện xuyên biển · L/330 · [0.5, 0.48] | Bản đồ đại dương xanh ngọc: hai chú cá voi xanh cách nhau xa tới 800km kết nối với nhau bằng các vòng sóng âm thanh cyan phát sáng dưới đáy biển. |
| b04 | 00:28.2–00:41.9 (13.7s) | L30 | Thậm chí ở khoa nhi bên cạnh, chú cá voi con mới chào đời đã nặng tới 2,5 tấn và dài 7m — lớn bằng một con hà mã trưởng thành — và mỗi ngày bé con bú gần 380 lít sữa béo đặc sệt để tăng tới 90kg cân nặng mỗi 24 giờ! | **380 LÍT** · tăng 90kg mỗi ngày · R/340 · [0.68, 0.55] | Khoa nhi đại dương dễ thương: chú cá voi xanh con sơ sinh dài 7m nặng 2,5 tấn (bằng hà mã) đang bú dòng sữa cạnh bình đo 380 lít và cân tăng 90kg trong 24 giờ. |
| b05 | 00:41.9–00:55.5 (13.6s) | L31 | Tại sao sữa của cá voi xanh mẹ lại làm con tăng cân nhanh chóng mặt như thổi bong bóng vậy? Khi phân tích mẫu sữa trong phòng thí nghiệm, cả khoa nhi phải tròn mắt kinh ngạc: sữa cá voi xanh có độ đặc quánh như kem đánh răng hoặc phô mai lỏng, chứa tới gần 50% là chất béo! | **50% BÉO** · sữa đặc như phô mai · L/340 · [0.5, 0.52] | Phòng thí nghiệm nhi khoa: ống nghiệm đựng sữa của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây đặc sánh như kem phô mai chứa 50% chất béo không bị hòa tan trong nước biển mặn. |
| b06 | 00:55.5–01:04.7 (9.1s) | L32 | Điều này giúp dòng sữa không bị tan loãng trong nước biển mặn khi cá voi con bú dưới nước, đồng thời nhanh chóng đắp cho bé con lớp mỡ dày giữ ấm trước khi di cư tới những vùng biển lạnh giá! |  | Những giọt sữa đặc sệt giàu năng lượng tách biệt rõ nét dưới nước biển giúp bé con chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây dễ dàng hấp thu. |
| b07 | 01:04.7–01:12.5 (7.8s) | L33 | Này bác sĩ ơi, hồi xưa ông đi biển thấy cột nước nó phun lên cao bằng cả tòa nhà ba tầng, có phải nó phun nước biển từ trong phổi ra không? |  | BÊN TRÁI là cụ già thủy thủ râu trắng mặc áo mưa vàng đội mũ thủy thủ kể chuyện đội mũ thủy thủ chỉ tay lên cột hơi trắng cao bằng tòa nhà 3 tầng phun trên đầu cá voi ở BÊN PHẢI. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này. |
| b08 | 01:12.5–01:15.6 (3.2s) | L34 | Cụ già hỏi đúng lỗi hiểu lầm kinh điển trên phim hoạt hình luôn đấy ạ! |  | Cụ già thủy thủ cụ già thủy thủ râu trắng mặc áo mưa vàng đội mũ thủy thủ kể chuyện cười gật gù trước màn hình X-quang giải thích đó không phải vòi phun nước biển mà là hơi nóng ngưng tụ. |
| b09 | 01:15.6–01:23.8 (8.1s) | L35 | Cột hơi trắng xóa cao gần 9m phun thẳng lên bầu trời từ đỉnh đầu Gã Khổng Lồ Trầm Lặng hoàn toàn KHÔNG phải nước biển lấy từ dạ dày hay phổi đâu nhé! Đó thực | **CAO 9M** · hơi ngưng tụ nóng ẩm · R/320 · [0.65, 0.4] | Cột hơi sương trắng nóng ẩm cao 9m phun thẳng từ hai lỗ mũi trên đỉnh đầu chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây ngưng tụ trong gió biển lạnh giống hơi thở mùa đông. |
| b10 | 01:23.8–01:32.4 (8.6s) | L35 | chất chỉ là hơi thở nóng ẩm đầy áp suất thoát ra từ hai lỗ mũi trên đỉnh đầu gặp không khí lạnh ngoài biển nên ngưng tụ thành cột sương trắng giống hệt hơi thở của chúng ta vào sáng mùa đông |  | Cột hơi sương trắng nóng ẩm cao 9m phun thẳng từ hai lỗ mũi trên đỉnh đầu chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây ngưng tụ trong gió biển lạnh giống hơi thở mùa đông. |
| b11 | 01:32.4–01:39.6 (7.2s) | L36 | giá rét! Đôi phổi khổng lồ của nó cho phép thay mới gần 90% lượng khí trong một hơi thở, gấp 4-5 lần hiệu suất lá phổi con người! | **90% KHÍ** · đổi khí gấp 5 lần · L/350 · [0.5, 0.52] | Sơ đồ hai lá phổi X-quang khổng lồ của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây thay mới gần 90% không khí trong một hơi thở gấp 4-5 lần lá phổi người. |

### scene05 · CUỘC CHẠM TRÁN VỚI 75 CÁ VOI SÁT THỦ · 85.2s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:07.7 (7.7s) | L37 | Khán giả trên kênh từng thắc mắc trong hồ sơ cấp cứu: to lớn gấp hàng chục lần như vậy tại sao Gã Khổng Lồ Trầm Lặng thỉnh thoảng vẫn bị bầy Cá Voi Sát |  | Hồ sơ cấp cứu trên biển: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây bơi giữa mặt biển trong khi xung quanh có bầy cá voi sát thủ Tập 35 bơi vòng vây theo dõi với bảng dấu hỏi chấm y khoa. |
| b02 | 00:07.7–00:16.0 (8.3s) | L37 | Thủ từ Tập 35 rượt đuổi nhiều giờ liền mà không lặn xuống đáy vực trốn cho xong? Là bác sĩ theo dõi sinh lý hô hấp, tôi xin giải thích ngay cho các đồng nghiệp hiểu! |  | Hồ sơ cấp cứu trên biển: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây bơi giữa mặt biển trong khi xung quanh có bầy cá voi sát thủ Tập 35 bơi vòng vây theo dõi với bảng dấu hỏi chấm y khoa. |
| b03 | 00:16.0–00:22.9 (6.9s) | L38 | Cá voi xanh tuy khổng lồ nhưng lại là động vật thở bằng phổi như chúng ta! Chỉ cần không khí hết dần sau khoảng 20-30 phút, nó bắt |  | Sơ đồ sinh lý hô hấp ở GIỮA: lá phổi X-quang của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây đếm ngược đồng hồ 20-30 phút khiến nó phải trồi lên mặt nước thở oxy trong khi bầy sát thủ vây kín phía trên suốt 3 giờ. |
| b04 | 00:22.9–00:30.4 (7.5s) | L38 | buộc phải trồi lên mặt nước để lấy oxy — và bầy sát thủ thông minh kia biết thừa quy luật đó nên luôn bơi vây kín bên trên suốt 3 giờ đồng hồ ép đối thủ kiệt sức! |  | Sơ đồ sinh lý hô hấp ở GIỮA: lá phổi X-quang của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây đếm ngược đồng hồ 20-30 phút khiến nó phải trồi lên mặt nước thở oxy trong khi bầy sát thủ vây kín phía trên suốt 3 giờ. |
| b05 | 00:30.4–00:40.7 (10.3s) | L39 | Tuy nhiên, trong thế giới tự nhiên, chỉ những cá thể non yếu hoặc bị bầy đàn cực lớn tới 75 con quây kín mới lâm nguy, chứ một chú cá voi trưởng thành khỏe mạnh vẫn là tượng đài sừng sững ít kẻ dám đụng vào. | **75 SÁT THỦ** · vây kín suốt 3 giờ · R/340 · [0.65, 0.52] | Cảnh đối đầu kịch tính ngoài khơi: vòng tròn tới 75 con cá voi sát thủ tí hon vây quanh con non, đối lập với tượng đài chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây trưởng thành sừng sững hiên ngang. |
| b06 | 00:40.7–00:47.6 (6.9s) | L40 | Thêm một bí mật thể lực cực đỉnh ở khoa tim mạch đại dương: mặc dù nặng tới 150 tấn tương đương 25 con voi châu | **50 KM/H** · bứt tốc đại dương · L/330 · [0.45, 0.5] | Đường đua đại dương X-quang: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây 150 tấn nặng bằng 25 con voi bứt tốc lướt sóng đạt tốc độ 50km/h với đồng hồ đo tốc độ sáng xanh rực rỡ. |
| b07 | 00:47.6–00:55.1 (7.4s) | L40 | Phi gộp lại, Gã Khổng Lồ Trầm Lặng lại có thể bứt tốc đạt vận tốc gần 50km/h một giờ trong những chặng ngắn khi gặp nguy hiểm! |  | Đường đua đại dương X-quang: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây 150 tấn nặng bằng 25 con voi bứt tốc lướt sóng đạt tốc độ 50km/h với đồng hồ đo tốc độ sáng xanh rực rỡ. |
| b08 | 00:55.1–01:05.0 (10.0s) | L41 | Và điều đáng nể hơn cả là khả năng nhịn ăn siêu phàm suốt 4-6 tháng trời mỗi mùa đông khi bơi hàng ngàn cây số từ vùng cực giàu tép biển về vùng biển nhiệt đới ấm áp để sinh con! |  | Bản đồ di cư hải trình: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây bơi hàng ngàn cây số từ biển băng vùng cực tới xích đạo nhiệt đới ấm áp suốt 4-6 tháng mà không ăn. |
| b09 | 01:05.0–01:13.4 (8.4s) | L42 | Suốt nửa năm di cư sinh sản ở vùng nước ấm nghèo thức ăn đó, cá voi xanh mẹ sống hoàn toàn bằng lượng mỡ dự trữ khổng lồ tích tụ dưới lớp da dày tới 30cm! | **MỠ 30CM** · bơm 400 lít sữa/ngày · R/350 · [0.55, 0.55] | Sơ đồ X-quang lớp mỡ dày 30cm trên lưng chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây mẹ cung cấp năng lượng bơm đều đặn 400 lít sữa mỗi ngày nuôi bé con lớn như thổi. |
| b10 | 01:13.4–01:25.2 (11.8s) | L43 | Trong khi bản thân không ăn lấy một con tép nào, bà mẹ vĩ đại ấy vẫn bơm đều đặn gần 400 lít sữa siêu béo mỗi ngày để nuôi con lớn như thổi, chấp nhận sụt mất hàng chục tấn trọng lượng cơ thể trước khi dẫn con quay trở về vùng cực kiếm ăn! |  | Bác sĩ theo dõi nhiệt kế năng lượng của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây mẹ truyền thẳng sang bé con dù bản thân không ăn lấy một con tép nào. |

### scene06 · BÀI HỌC BẢO VỆ ĐẠI DƯƠNG & TẬP 54 · 61.0s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:08.0 (8.0s) | L44 | Bệnh án số 53 xin khép lại với một kết luận vừa diệu kỳ vừa đáng suy ngẫm: trái tim 180kg đập chỉ 2 nhịp/phút khi lặn sâu, ăn |  | Tổng kết hồ sơ y khoa: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây bơi thanh bình trong đại dương xanh sạch bên cạnh tấm phim X-quang 180kg và biểu đồ 4 tấn tép biển. |
| b02 | 00:08.0–00:16.5 (8.5s) | L44 | 4 tấn tép nhỏ bằng tấm lọc lược sừng, và hát vang 800km — Gã Khổng Lồ Trầm Lặng là kiệt tác sống của đại dương cần được chúng ta chung tay giữ gìn vùng biển xanh sạch |  | Tổng kết hồ sơ y khoa: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây bơi thanh bình trong đại dương xanh sạch bên cạnh tấm phim X-quang 180kg và biểu đồ 4 tấn tép biển. |
| b03 | 00:16.5–00:18.6 (2.2s) | L45 | khỏi tiếng ồn tàu thủy và rác thải nhựa! |  | Thông điệp bảo vệ đại dương ấm áp: chiếc tàu thủy đi đường vòng tránh tiếng ồn giúp chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây bơi tự do dưới biển xanh trong lành. |
| b04 | 00:18.6–00:28.4 (9.8s) | L46 | Trong ba phát hiện y khoa hôm nay — tim hai nhịp một phút, bóc phốt động mạch 23cm hay ăn 4 tấn tép nhỏ — điều gì làm bạn kinh ngạc nhất? Hãy chia sẻ ở phần bình luận bên dưới nhé! |  | Bảng tổng kết ba kỷ lục y khoa nổi bật phát sáng xung quanh hình tượng chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây oai vệ giữa biển khơi. |
| b05 | 00:28.4–00:41.9 (13.5s) | L47 | Khoan đã! Vừa có giấy triệu tập gửi khẩn cấp từ tòa án hòn đảo núi lửa nhiệt đới cho phiên tòa Tập 54! Bị cáo mang chiếc BÓNG ĐEN dài ba mét giống một con rồng cổ đại đang bị kết tội oan suốt 30 năm qua rằng vết cắn của nó chỉ gây nhiễm trùng bằng nước dãi bẩn! |  | Cảnh teaser Tập 54 cực kỳ bí ẩn: giữa hòn đảo núi lửa sương mù xuất hiện BÓNG ĐEN KHỔNG LỒ dài 3m giống một con rồng cổ đại thè lưỡi chẻ đôi kèm dấu hỏi chấm vàng. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này. |
| b06 | 00:41.9–00:49.5 (7.6s) | L48 | Nhưng bằng chứng mới nhất năm 2009 lại phanh phui một sự thật rùng mình: bên dưới hàm răng phủ lớp sắt màu cam sắc lẹm ấy ẩn giấu tuyến |  | Cảnh teaser Tập 54: cận cảnh BÓNG ĐEN HÀM RỒNG nhe bộ răng phủ lớp màu cam sắt bên cạnh chiếc cân công lý tòa án kèm dấu hỏi lớn. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này. |
| b07 | 00:49.5–00:57.6 (8.1s) | L48 | NỌC ĐỘC thực thụ — thậm chí con cái còn có khả năng sinh con mà chẳng cần bạn đời! Bạn đoán xem bóng đen 'rồng sống' bị đổ oan ba thập kỷ ấy là loài sinh vật nào? |  | Cảnh teaser Tập 54: cận cảnh BÓNG ĐEN HÀM RỒNG nhe bộ răng phủ lớp màu cam sắt bên cạnh chiếc cân công lý tòa án kèm dấu hỏi lớn. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này. |
| b08 | 00:57.6–01:01.0 (3.4s) | L49 | Hãy ghi tên dự đoán vào phần bình luận chờ phiên tòa tập sau nhé! |  | Bảng dấu hỏi vàng lấp lánh bên trên hòn đảo núi lửa sương mù bí ẩn Tập 54 mời người xem bình luận. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này. |

## 5. Phân cảnh Shorts — từng beat

Banner: **TIM NẶNG 180KG / ĐẬP CHỈ 2 NHỊP/PHÚT?!** · giọng 40.9s + đệm 1.5s

| Beat | Bắt đầu | Ảnh | Lời thoại | Sticker |
|---|---|---|---|---|
| s01 | 00:00.0 | S01 | Tin nổi không: sinh vật lớn nhất lịch sử Trái Đất dài 30m nặng 150 tấn | **TIM 180KG** · lớn nhất Trái Đất · L/580 · [0.5, 0.48] |
| s02 | 00:05.1 | S01b | lại sở hữu một trái tim nặng tới 180kg — nhưng có lúc chỉ đập 2 nhịp/phút! |  |
| s03 | 00:10.3 | S02 | Bệnh nhân khổng lồ này chính là Cá Voi Xanh! Khi lặn sâu | **2 NHỊP/P** · lặn sâu tiết kiệm oxy · R/600 · [0.52, 0.52] |
| s04 | 00:13.8 | S02b | săn mồi dưới đáy biển tối, nhịp tim của nó tự động tụt xuống chỉ còn 2 nhịp/phút |  |
| s05 | 00:17.7 | S03 | để tiết kiệm oxy, |  |
| s06 | 00:19.0 | S04 | cứ 30 giây mới đập một tiếng thình thịch! |  |
| s07 | 00:21.7 | S05 | Thú vị hơn nữa, nhiều người hay đồn tim cá voi to bằng ô |  |
| s08 | 00:25.1 | S05b | tô và người bơi lọt động mạch — nhưng khám nghiệm thực tế chỉ to bằng chiếc xe |  |
| s09 | 00:29.2 | S06 | golf, còn động mạch rộng 23cm | **RỘNG 23CM** · bằng đĩa ăn cơm · L/620 · [0.5, 0.5] |
| s10 | 00:31.2 | S07 | chỉ vừa chiếc đĩa ăn cơm! |  |
| s11 | 00:33.0 | S08 | Và gã khổng lồ 150 tấn này không hề có răng, |  |
| s12 | 00:36.2 | S09 | sống hoàn toàn bằng cách lọc 4 tấn tép biển tí hon mỗi ngày qua tấm lược sừng khổng lồ! | **4 TẤN TÉP** · ăn qua tấm lược sừng · R/620 · [0.5, 0.52] |

## 6. Prompt Gemini đầy đủ (nguyên văn đã gửi)

<details><summary>L01</summary>

```text
HÌNH L01 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chào mừng các đồng nghiệp đến với ca khám bệnh ngoại cỡ nhất trong sự nghiệp y khoa của tôi! Hôm nay phòng khám của chúng ta không tiếp đón bệnh nhân nhỏ bé nằm vừa trên giường bệnh nữa, mà phải thuê hẳn một vịnh biển sâu làm phòng cấp cứu!". Bố cục: Phòng khám ngoại cỡ trên mặt vịnh biển xanh: bác sĩ hoạt hình mặc áo blouse trắng đứng trên chiếc phao cầm ống nghe khổng lồ tiếp đón bảng hồ sơ X-quang lớn. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này.
```
</details>

<details><summary>L02</summary>

```text
HÌNH L02 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Xin trân trọng giới thiệu bệnh nhân số 53: dài 30m và nặng tới 150 tấn — lớn hơn tất cả mọi loài khủng long từng bước đi trên Trái Đất!". Bố cục: So sánh kích thước choáng ngợp: TRÁI là chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây dài 30m nặng 150 tấn nằm cạnh thước đo xanh cyan; PHẢI là mô hình khủng long cổ dài hóa thạch nhỏ hơn đặt bên cạnh.
```
</details>

<details><summary>L03</summary>

```text
HÌNH L03 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong y bạ đại dương, chúng tôi gọi ngài là Gã Khổng Lồ Trầm Lặng, còn thế giới biết đến với tên Cá Voi Xanh! Hãy xem qua vài con số khám tổng quát khiến bác sĩ trưởng khoa như tôi cũng phải tháo kính lau mồ hôi:". Bố cục: BÊN TRÁI bác sĩ trưởng khoa tháo kính lau mồ hôi trước bảng thông số; BÊN PHẢI là khung X-quang miệng cá voi chuẩn bị mở. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này.
```
</details>

<details><summary>L04</summary>

```text
HÌNH L04 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "chỉ riêng chiếc lưỡi mềm mại trong miệng bệnh nhân đã nặng ngang một con voi châu Phi trưởng thành khoảng 2,5 tấn!". Bố cục: Trên bàn cân y khoa ở GIỮA: chiếc lưỡi khổng lồ của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây đặt cân thăng bằng ngang ngửa với một chú voi châu Phi nặng 2,5 tấn.
```
</details>

<details><summary>L05</summary>

```text
HÌNH L05 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Báo cáo bác sĩ ơi, bệnh nhân vừa há miệng cho chúng ta chụp ảnh họng... mà hình như chứa lọt nguyên một đội bóng đá luôn ạ!". Bố cục: BÊN TRÁI là cô y tá trợ lý hoạt hình cầm ống nghe y tế ngoại cỡ và bảng kẹp X-quang xanh soi đèn pin; BÊN PHẢI mô hình miệng cá voi khổng lồ mở rộng chứa vừa một đội bóng đá tí hon 11 cầu thủ hoạt hình đứng vẫy tay bên trong. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này.
```
</details>

<details><summary>L06</summary>

```text
HÌNH L06 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đúng đấy cô trợ lý, mở đèn nội soi thật sáng vào nào! Miệng của Gã Khổng Lồ Trầm Lặng khi căng phồng lên như quả bóng bay khổng lồ có thể chứa hàng chục tấn nước biển cùng lúc!". Bố cục: Miệng của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây căng phồng nếp gấp cổ họng xuống dưới như quả bóng bay nước biển khổng lồ trong khi bác sĩ bật đèn nội soi sáng rực.
```
</details>

<details><summary>L07</summary>

```text
HÌNH L07 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi mở rộng hết cỡ, phần túi họng xếp nếp dưới cằm nó dãn rộng ra như một chiếc dù khổng lồ chứa lượng nước tương đương với thể tích của toàn bộ cơ thể nó cộng lại! Nhưng khoan vội kết luận đây là một con quái vật khỏe mạnh bình thường.". Bố cục: Bản đồ X-quang cổ họng chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây phồng to như chiếc dù khổng lồ chứa lượng nước biển tương đương cả thể tích cơ thể nó.
```
</details>

<details><summary>L08</summary>

```text
HÌNH L08 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi gắn cảm biến y tế lên lồng ngực bệnh nhân, tôi phát hiện ba chỉ số sinh tồn vô lý đến mức... tưởng như sách giáo khoa bị in nhầm!". Bố cục: Bác sĩ dán ba cảm biến xanh cyan lên ngực chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây, màn hình hiển thị 3 chỉ số sinh tồn chớp đỏ kỳ lạ cùng sách giáo khoa mở tung.
```
</details>

<details><summary>L09</summary>

```text
HÌNH L09 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngay cả tuổi thọ tối đa của bệnh nhân này cũng khiến giới y khoa nể phục: các vòng sáp trong ống tai tiết lộ cá voi xanh có thể sống tới hơn 90 tuổi, bơi ngang dọc suốt gần một thế kỷ qua mọi đại dương!". Bố cục: Bác sĩ soi kính lúp vào vòng sáp trong ống tai của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây hiện biểu tượng bánh sinh nhật 90 tuổi bơi xuyên suốt gần một thế kỷ.
```
</details>

<details><summary>L10</summary>

```text
HÌNH L10 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mời cả phòng khám nhìn thẳng lên màn hình điện tâm đồ ngay bây giờ! Vào năm 2019, nhóm nghiên cứu dẫn đầu bởi giáo sư Goldbogen đã lần đầu tiên gắn thành công giác hút đo nhịp tim lên một chú cá voi xanh hoang dã giữa biển khơi.". Bố cục: Màn hình điện tâm đồ ECG y khoa cỡ lớn ở GIỮA khung: nhóm nghiên cứu giáo sư Goldbogen năm 2019 gắn giác hút đo nhịp tim lên lưng cá voi ngoài biển. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này.
```
</details>

<details><summary>L11</summary>

```text
HÌNH L11 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi bệnh nhân bắt đầu lặn sâu xuống đáy biển tối thẫm để tìm thức ăn, đường biểu đồ ECG làm tất cả bác sĩ suýt ngừng thở theo!". Bố cục: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây lặn sâu xuống tầng nước tối thẫm tìm thức ăn, tấm phim X-quang lồng ngực phát sáng cyan khiến các bác sĩ nín thở theo dõi.
```
</details>

<details><summary>L12</summary>

```text
HÌNH L12 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhịp tim của sinh vật 150 tấn ấy bỗng tụt dốc không phanh xuống còn 4-8 nhịp/phút, thậm chí ở đáy sâu kỷ lục chỉ còn đập đúng 2 nhịp/phút! 30 giây đồng hồ trôi qua mới nghe thấy một tiếng thình thịch!". Bố cục: Cận cảnh màn hình ECG phát sáng: đường nhịp tim tụt từ 4-8 nhịp/phút xuống đáy kỷ lục chỉ còn 2 nhịp/phút cứ 30 giây nháy 1 tiếng.
```
</details>

<details><summary>L13</summary>

```text
HÌNH L13 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đừng hoảng loạn nhấn máy sốc tim nhé đồng nghiệp: đó là chế độ tiết kiệm pin sinh học siêu đỉnh để giữ oxy trong vòng 30 phút lặn sâu, trước khi tim vọt lên 37 nhịp/phút lúc nổi lên hít thở!". Bố cục: Bác sĩ giơ tay ngăn cô y tá cầm máy sốc tim, chỉ sang biểu đồ chế độ tiết kiệm pin 30 phút lặn sâu và cảnh chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây trồi lên mặt nước thở làm nhịp tim vọt lên 37 nhịp/phút.
```
</details>

<details><summary>L14</summary>

```text
HÌNH L14 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bác sĩ ơi, cháu đọc sách thấy bảo tim cá voi xanh to bằng chiếc xe ô tô, còn con người có thể bơi lọt thỏm qua động mạch chủ của nó có đúng không ạ? Cảm ơn cháu đã hỏi trúng một huyền thoại truyền miệng suốt hàng chục năm nay!". Bố cục: BÊN TRÁI là bé con hoạt hình đội nón thám hiểm cầm sách hỏi ngơ ngác giơ cuốn sách cũ vẽ người thợ lặn bơi vào ống động mạch to như đường hầm xe hơi ở BÊN PHẢI có dấu chấm hỏi lớn. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này.
```
</details>

<details><summary>L15</summary>

```text
HÌNH L15 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vào năm 2014, khi các nhà khoa học bảo quản trái tim thật của một chú cá voi xanh, kết quả khám nghiệm đã bóc phốt sạch sẽ lời đồn kia! Trái tim thật nặng". Bố cục: Trong phòng giải phẫu bảo quản năm 2014: các nhà khoa học bật đèn soi khám nghiệm mô hình trái tim thật to lớn, bóc phốt lời đồn cũ.
```
</details>

<details><summary>L16</summary>

```text
HÌNH L16 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "180kg, kích thước khoảng 1,5m mỗi chiều — tức là cỡ một chiếc xe golf nhỏ hoặc bàn ăn gia đình, chứ không to bằng chiếc ô tô bốn chỗ đâu! Còn đường kính động mạch chủ thực tế đo được là". Bố cục: So sánh kích thước thật ở GIỮA: đặt mô hình trái tim 180kg cao 1,5m bên cạnh chiếc xe golf 4 bánh cỡ bằng đúng nó, nhỏ hơn chiếc xe ô tô bị gạch dấu X đỏ.
```
</details>

<details><summary>L17</summary>

```text
HÌNH L17 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "23cm — rộng ngang chiếc đĩa ăn cơm, bạn thò đầu hay thò cánh tay vào thử thì được chứ tuyệt đối không ai bơi lọt qua nổi đâu nhé!". Bố cục: Ở GIỮA đặt lát cắt ống động mạch chủ 23cm cạnh một chiếc đĩa ăn cơm vừa khít, chứng minh chỉ thò được đầu hoặc tay chứ không thể bơi lọt.
```
</details>

<details><summary>L18</summary>

```text
HÌNH L18 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chuyển sang hạng mục khám tiêu hóa, đây mới là phần khiến tôi bất lực nhất với Gã Khổng Lồ Trầm Lặng! Thân hình dài 30m, nặng 150 tấn,". Bố cục: Trong phòng nội soi tiêu hóa: bác sĩ lắc đầu bất lực bên cạnh bảng hồ sơ ghi 30m dài và 150 tấn của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây.
```
</details>

<details><summary>L19</summary>

```text
HÌNH L19 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "tưởng đâu mỗi bữa ngài phải nhai nuốt vài con cá mập hay cá ngừ khổng lồ cho bõ công mang thân xác vĩ đại. Nhưng khi luồn ống nội soi vào dạ dày bệnh nhân, kết quả lại toàn là... những con tép biển tí hon bé bằng đốt ngón tay gọi là nhuyễn thể! Trời đất ơi,". Bố cục: BÊN TRÁI là suy nghĩ tưởng tượng hài hước vẽ cá voi ăn cá mập cá ngừ lớn; BÊN PHẢI ống nội soi soi thẳng vào dạ dày toàn các chấm đỏ tí hon bằng đốt ngón tay. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này.
```
</details>

<details><summary>L20</summary>

```text
HÌNH L20 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "bệnh nhân nặng nhất Trái Đất nhưng lại hoàn toàn KHÔNG có lấy một chiếc răng nào trong miệng! Thay vào đó, vòm miệng trên của nó gắn hàng trăm tấm sừng lược dày đặc màu nâu vàng giống hệt chiếc lược chải tóc khổng lồ!". Bố cục: Miệng chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây há rộng cho bác sĩ kiểm tra cho thấy hoàn toàn KHÔNG có răng, chỉ có hàng trăm tấm sừng lược màu nâu vàng giống những chiếc lược chải tóc khổng lồ.
```
</details>

<details><summary>L21</summary>

```text
HÌNH L21 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mỗi cú há miệng táp nước, cái cổ họng xếp nếp đàn hồi phình ra như chiếc túi khổng lồ, rồi cái lưỡi 2,5 tấn ép sạch nước biển ra ngoài qua kẽ lược, giữ lại nguyên cả một mẻ tép biển! Trong mùa cao điểm kiếm ăn, một chú cá voi xanh phải xơi tới". Bố cục: Cổ họng xếp nếp đàn hồi của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây phình ra như chiếc túi khổng lồ rồi cái lưỡi 2,5 tấn ép sạch nước biển qua kẽ lược giữ lại mẻ tép biển.
```
</details>

<details><summary>L22</summary>

```text
HÌNH L22 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "4 tấn nhuyễn thể mỗi ngày — tương đương khoảng 40 triệu con tép tí hon chui vào bụng chỉ trong một ngày trời!". Bố cục: Trên bàn cân y khoa: BÊN TRÁI chất đống núi 4 tấn tép nhuyễn thể màu cam rực tương đương 40 triệu con; BÊN PHẢI chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây 150 tấn thưởng thức ngon lành.
```
</details>

<details><summary>L23</summary>

```text
HÌNH L23 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nghe thì giống ăn cơm từng hạt vậy, nhưng thực chất mỗi cú đớp nước một ngụm gọn ơ của ngài có thể thu về hàng trăm ký tép biển giàu năng lượng, biến thức ăn nhỏ bé nhất đại dương thành khối cơ bắp lớn nhất lịch sử!". Bố cục: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây đớp gọn một ngụm nước lớn thu về cả đống tép biển đỏ rực biến thành nguồn năng lượng xanh sáng lấp lánh chạy vào bắp thịt khổng lồ.
```
</details>

<details><summary>L24</summary>

```text
HÌNH L24 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ủa bác sĩ ơi, thế tại sao cái con to đùng dài 30m này không ăn cá thu, cá ngừ hay hải cẩu cho nhanh no mà cứ phải đi lọc từng con tép nhỏ xíu thế ạ? Câu hỏi cực kỳ thông minh đấy anh bạn tò mò!". Bố cục: BÊN TRÁI chú nhân vật hoạt hình ngơ ngác gãi đầu mặc áo blouse nhỏ tò mò gãi đầu thắc mắc chỉ vào đĩa cá thu cá ngừ to lớn; BÊN PHẢI khung X-quang cổ họng bí ẩn có dấu chấm hỏi xanh. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này.
```
</details>

<details><summary>L25</summary>

```text
HÌNH L25 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi khám nghiệm đường thực quản của Gã Khổng Lồ Trầm Lặng, tôi phát hiện một bí mật giải phẫu hết sức ngộ nghĩnh: cổ họng của nó tuy nối với chiếc miệng khổng lồ nhưng thực chất đường kính thực quản lại... hẹp bất ngờ chỉ to hơn quả bưởi một chút mà thôi! Nghĩa là ngay cả khi muốn nuốt chửng một con cá lớn hay một thợ lặn xấu số nào đó, cổ họng của cá voi xanh cũng hoàn toàn không thể nuốt trôi nổi!". Bố cục: Sơ đồ cắt lớp thực quản X-quang ở GIỮA: cổ họng chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây đặt cạnh một quả bưởi xanh vừa khít, không thể nuốt lọt cá lớn hay thợ lặn.
```
</details>

<details><summary>L26</summary>

```text
HÌNH L26 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thiết kế cổ họng nhỏ kết hợp với tấm lọc lược sừng là chìa khóa giúp nó ăn thẳng vào tầng sinh vật đông đúc và dồi dào bậc nhất đại dương mà chẳng cần mất sức rượt đuổi bất kỳ con mồi nhanh nhẹn nào!". Bố cục: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây lướt nhẹ thong dong qua đám mây tép biển dày đặc nhất đại dương mà chẳng cần phải tốn sức rượt đuổi bất kỳ con mồi nhanh nhẹn nào.
```
</details>

<details><summary>L27</summary>

```text
HÌNH L27 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cẩn thận bịt tai lại nhé các đồng nghiệp khi chúng ta bước vào phòng đo thính lực! Gã Khổng Lồ Trầm Lặng không chỉ là loài to xác nhất mà còn sở hữu giọng hát trầm rung chuyển đáy biển thuộc hàng lớn nhất giới sinh vật!". Bố cục: Trong phòng đo thính lực: bác sĩ đeo bịt tai chống ồn thật dày đứng nhìn chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây phát sóng âm xanh cyan rung chuyển nước biển với bảng đo 188 dB lớn hơn máy bay phản lực.
```
</details>

<details><summary>L28</summary>

```text
HÌNH L28 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tiếng gọi bầy đàn tần số cực thấp của cá voi xanh đạt cường độ tới 188 dB — lớn hơn cả động cơ máy bay phản lực đang cất cánh!". Bố cục: Trong phòng đo thính lực: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây phát sóng âm xanh cyan đạt mức 188 dB (lớn hơn máy bay phản lực) rung chuyển đáy biển.
```
</details>

<details><summary>L29</summary>

```text
HÌNH L29 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ sóng âm tần số thấp truyền cực tốt trong nước biển lạnh, hai con cá voi xanh cách nhau xa tới 800km vẫn nghe rõ mồn một tiếng trò chuyện của nhau giữa lòng đại dương mênh mông!". Bố cục: Bản đồ đại dương xanh ngọc: hai chú cá voi xanh cách nhau xa tới 800km kết nối với nhau bằng các vòng sóng âm thanh cyan phát sáng dưới đáy biển.
```
</details>

<details><summary>L30</summary>

```text
HÌNH L30 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí ở khoa nhi bên cạnh, chú cá voi con mới chào đời đã nặng tới 2,5 tấn và dài 7m — lớn bằng một con hà mã trưởng thành — và mỗi ngày bé con bú gần 380 lít sữa béo đặc sệt để tăng tới 90kg cân nặng mỗi 24 giờ!". Bố cục: Khoa nhi đại dương dễ thương: chú cá voi xanh con sơ sinh dài 7m nặng 2,5 tấn (bằng hà mã) đang bú dòng sữa cạnh bình đo 380 lít và cân tăng 90kg trong 24 giờ.
```
</details>

<details><summary>L31</summary>

```text
HÌNH L31 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tại sao sữa của cá voi xanh mẹ lại làm con tăng cân nhanh chóng mặt như thổi bong bóng vậy? Khi phân tích mẫu sữa trong phòng thí nghiệm, cả khoa nhi phải tròn mắt kinh ngạc: sữa cá voi xanh có độ đặc quánh như kem đánh răng hoặc phô mai lỏng, chứa tới gần 50% là chất béo!". Bố cục: Phòng thí nghiệm nhi khoa: ống nghiệm đựng sữa của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây đặc sánh như kem phô mai chứa 50% chất béo không bị hòa tan trong nước biển mặn.
```
</details>

<details><summary>L32</summary>

```text
HÌNH L32 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Điều này giúp dòng sữa không bị tan loãng trong nước biển mặn khi cá voi con bú dưới nước, đồng thời nhanh chóng đắp cho bé con lớp mỡ dày giữ ấm trước khi di cư tới những vùng biển lạnh giá!". Bố cục: Những giọt sữa đặc sệt giàu năng lượng tách biệt rõ nét dưới nước biển giúp bé con chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây dễ dàng hấp thu.
```
</details>

<details><summary>L33</summary>

```text
HÌNH L33 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Này bác sĩ ơi, hồi xưa ông đi biển thấy cột nước nó phun lên cao bằng cả tòa nhà ba tầng, có phải nó phun nước biển từ trong phổi ra không?". Bố cục: BÊN TRÁI là cụ già thủy thủ râu trắng mặc áo mưa vàng đội mũ thủy thủ kể chuyện đội mũ thủy thủ chỉ tay lên cột hơi trắng cao bằng tòa nhà 3 tầng phun trên đầu cá voi ở BÊN PHẢI. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này.
```
</details>

<details><summary>L34</summary>

```text
HÌNH L34 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cụ già hỏi đúng lỗi hiểu lầm kinh điển trên phim hoạt hình luôn đấy ạ!". Bố cục: Cụ già thủy thủ cụ già thủy thủ râu trắng mặc áo mưa vàng đội mũ thủy thủ kể chuyện cười gật gù trước màn hình X-quang giải thích đó không phải vòi phun nước biển mà là hơi nóng ngưng tụ.
```
</details>

<details><summary>L35</summary>

```text
HÌNH L35 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cột hơi trắng xóa cao gần 9m phun thẳng lên bầu trời từ đỉnh đầu Gã Khổng Lồ Trầm Lặng hoàn toàn KHÔNG phải nước biển lấy từ dạ dày hay phổi đâu nhé! Đó thực chất chỉ là hơi thở nóng ẩm đầy áp suất thoát ra từ hai lỗ mũi trên đỉnh đầu gặp không khí lạnh ngoài biển nên ngưng tụ thành cột sương trắng giống hệt hơi thở của chúng ta vào sáng mùa đông giá rét!". Bố cục: Cột hơi sương trắng nóng ẩm cao 9m phun thẳng từ hai lỗ mũi trên đỉnh đầu chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây ngưng tụ trong gió biển lạnh giống hơi thở mùa đông.
```
</details>

<details><summary>L36</summary>

```text
HÌNH L36 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đôi phổi khổng lồ của nó cho phép thay mới gần 90% lượng khí trong một hơi thở, gấp 4-5 lần hiệu suất lá phổi con người!". Bố cục: Sơ đồ hai lá phổi X-quang khổng lồ của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây thay mới gần 90% không khí trong một hơi thở gấp 4-5 lần lá phổi người.
```
</details>

<details><summary>L37</summary>

```text
HÌNH L37 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khán giả trên kênh từng thắc mắc trong hồ sơ cấp cứu: to lớn gấp hàng chục lần như vậy tại sao Gã Khổng Lồ Trầm Lặng thỉnh thoảng vẫn bị bầy Cá Voi Sát Thủ từ Tập 35 rượt đuổi nhiều giờ liền mà không lặn xuống đáy vực trốn cho xong? Là bác sĩ theo dõi sinh lý hô hấp, tôi xin giải thích ngay cho các đồng nghiệp hiểu!". Bố cục: Hồ sơ cấp cứu trên biển: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây bơi giữa mặt biển trong khi xung quanh có bầy cá voi sát thủ Tập 35 bơi vòng vây theo dõi với bảng dấu hỏi chấm y khoa.
```
</details>

<details><summary>L38</summary>

```text
HÌNH L38 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cá voi xanh tuy khổng lồ nhưng lại là động vật thở bằng phổi như chúng ta! Chỉ cần không khí hết dần sau khoảng 20-30 phút, nó bắt buộc phải trồi lên mặt nước để lấy oxy — và bầy sát thủ thông minh kia biết thừa quy luật đó nên luôn bơi vây kín bên trên suốt 3 giờ đồng hồ ép đối thủ kiệt sức!". Bố cục: Sơ đồ sinh lý hô hấp ở GIỮA: lá phổi X-quang của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây đếm ngược đồng hồ 20-30 phút khiến nó phải trồi lên mặt nước thở oxy trong khi bầy sát thủ vây kín phía trên suốt 3 giờ.
```
</details>

<details><summary>L39</summary>

```text
HÌNH L39 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tuy nhiên, trong thế giới tự nhiên, chỉ những cá thể non yếu hoặc bị bầy đàn cực lớn tới 75 con quây kín mới lâm nguy, chứ một chú cá voi trưởng thành khỏe mạnh vẫn là tượng đài sừng sững ít kẻ dám đụng vào.". Bố cục: Cảnh đối đầu kịch tính ngoài khơi: vòng tròn tới 75 con cá voi sát thủ tí hon vây quanh con non, đối lập với tượng đài chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây trưởng thành sừng sững hiên ngang.
```
</details>

<details><summary>L40</summary>

```text
HÌNH L40 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thêm một bí mật thể lực cực đỉnh ở khoa tim mạch đại dương: mặc dù nặng tới 150 tấn tương đương 25 con voi châu Phi gộp lại, Gã Khổng Lồ Trầm Lặng lại có thể bứt tốc đạt vận tốc gần 50km/h một giờ trong những chặng ngắn khi gặp nguy hiểm!". Bố cục: Đường đua đại dương X-quang: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây 150 tấn nặng bằng 25 con voi bứt tốc lướt sóng đạt tốc độ 50km/h với đồng hồ đo tốc độ sáng xanh rực rỡ.
```
</details>

<details><summary>L41</summary>

```text
HÌNH L41 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và điều đáng nể hơn cả là khả năng nhịn ăn siêu phàm suốt 4-6 tháng trời mỗi mùa đông khi bơi hàng ngàn cây số từ vùng cực giàu tép biển về vùng biển nhiệt đới ấm áp để sinh con!". Bố cục: Bản đồ di cư hải trình: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây bơi hàng ngàn cây số từ biển băng vùng cực tới xích đạo nhiệt đới ấm áp suốt 4-6 tháng mà không ăn.
```
</details>

<details><summary>L42</summary>

```text
HÌNH L42 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Suốt nửa năm di cư sinh sản ở vùng nước ấm nghèo thức ăn đó, cá voi xanh mẹ sống hoàn toàn bằng lượng mỡ dự trữ khổng lồ tích tụ dưới lớp da dày tới 30cm!". Bố cục: Sơ đồ X-quang lớp mỡ dày 30cm trên lưng chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây mẹ cung cấp năng lượng bơm đều đặn 400 lít sữa mỗi ngày nuôi bé con lớn như thổi.
```
</details>

<details><summary>L43</summary>

```text
HÌNH L43 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong khi bản thân không ăn lấy một con tép nào, bà mẹ vĩ đại ấy vẫn bơm đều đặn gần 400 lít sữa siêu béo mỗi ngày để nuôi con lớn như thổi, chấp nhận sụt mất hàng chục tấn trọng lượng cơ thể trước khi dẫn con quay trở về vùng cực kiếm ăn!". Bố cục: Bác sĩ theo dõi nhiệt kế năng lượng của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây mẹ truyền thẳng sang bé con dù bản thân không ăn lấy một con tép nào.
```
</details>

<details><summary>L44</summary>

```text
HÌNH L44 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bệnh án số 53 xin khép lại với một kết luận vừa diệu kỳ vừa đáng suy ngẫm: trái tim 180kg đập chỉ 2 nhịp/phút khi lặn sâu, ăn 4 tấn tép nhỏ bằng tấm lọc lược sừng, và hát vang 800km — Gã Khổng Lồ Trầm Lặng là kiệt tác sống của đại dương cần được chúng ta chung tay giữ gìn vùng biển xanh sạch khỏi". Bố cục: Tổng kết hồ sơ y khoa: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây bơi thanh bình trong đại dương xanh sạch bên cạnh tấm phim X-quang 180kg và biểu đồ 4 tấn tép biển.
```
</details>

<details><summary>L45</summary>

```text
HÌNH L45 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "tiếng ồn tàu thủy và rác thải nhựa!". Bố cục: Thông điệp bảo vệ đại dương ấm áp: chiếc tàu thủy đi đường vòng tránh tiếng ồn giúp chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây bơi tự do dưới biển xanh trong lành.
```
</details>

<details><summary>L46</summary>

```text
HÌNH L46 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong ba phát hiện y khoa hôm nay — tim hai nhịp một phút, bóc phốt động mạch 23cm hay ăn 4 tấn tép nhỏ — điều gì làm bạn kinh ngạc nhất? Hãy chia sẻ ở phần bình luận bên dưới nhé!". Bố cục: Bảng tổng kết ba kỷ lục y khoa nổi bật phát sáng xung quanh hình tượng chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây oai vệ giữa biển khơi.
```
</details>

<details><summary>L47</summary>

```text
HÌNH L47 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã! Vừa có giấy triệu tập gửi khẩn cấp từ tòa án hòn đảo núi lửa nhiệt đới cho phiên tòa Tập 54! Bị cáo mang chiếc BÓNG ĐEN dài ba mét giống một con rồng cổ đại đang bị kết tội oan suốt 30 năm qua rằng vết cắn của nó chỉ gây nhiễm trùng bằng nước dãi bẩn!". Bố cục: Cảnh teaser Tập 54 cực kỳ bí ẩn: giữa hòn đảo núi lửa sương mù xuất hiện BÓNG ĐEN KHỔNG LỒ dài 3m giống một con rồng cổ đại thè lưỡi chẻ đôi kèm dấu hỏi chấm vàng. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này.
```
</details>

<details><summary>L48</summary>

```text
HÌNH L48 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng bằng chứng mới nhất năm 2009 lại phanh phui một sự thật rùng mình: bên dưới hàm răng phủ lớp sắt màu cam sắc lẹm ấy ẩn giấu tuyến NỌC ĐỘC thực thụ — thậm chí con cái còn có khả năng sinh con mà chẳng cần bạn đời! Bạn đoán xem bóng đen 'rồng sống' bị đổ oan ba thập kỷ ấy là loài sinh vật nào?". Bố cục: Cảnh teaser Tập 54: cận cảnh BÓNG ĐEN HÀM RỒNG nhe bộ răng phủ lớp màu cam sắt bên cạnh chiếc cân công lý tòa án kèm dấu hỏi lớn. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này.
```
</details>

<details><summary>L49</summary>

```text
HÌNH L49 (16:9 ngang, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy ghi tên dự đoán vào phần bình luận chờ phiên tòa tập sau nhé!". Bố cục: Bảng dấu hỏi vàng lấp lánh bên trên hòn đảo núi lửa sương mù bí ẩn Tập 54 mời người xem bình luận. KHÔNG có chú cá voi xanh đeo gương bác sĩ trong cảnh này.
```
</details>

<details><summary>S01</summary>

```text
HÌNH S01 (DỌC 9:16, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Tin nổi không: sinh vật lớn nhất lịch sử Trái Đất dài 30m nặng 150 tấn lại sở hữu một trái tim nặng tới 180kg — nhưng có lúc chỉ đập 2 nhịp/phút!". Bố cục: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây dài 30m nặng 150 tấn bơi ngang màn hình ECG, hiện ra phim X-quang trái tim nặng 180kg phát sáng xanh cyan.
```
</details>

<details><summary>S02</summary>

```text
HÌNH S02 (DỌC 9:16, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Bệnh nhân khổng lồ này chính là Cá Voi Xanh! Khi lặn sâu săn mồi dưới đáy biển tối, nhịp tim của nó tự động tụt xuống chỉ còn 2 nhịp/phút". Bố cục: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây lặn sâu xuống tầng biển tối thẫm khiến đường sóng tim ECG trên ngực chậm hẳn lại chỉ nháy đúng 2 nhịp/phút.
```
</details>

<details><summary>S03</summary>

```text
HÌNH S03 (DỌC 9:16, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "để tiết kiệm oxy, cứ". Bố cục: Đôi phổi phát sáng cyan của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây giữ trọn vẹn lượng oxy tinh khiết giữa đáy biển tối sâu thẳm.
```
</details>

<details><summary>S04</summary>

```text
HÌNH S04 (DỌC 9:16, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "30 giây mới đập một tiếng thình thịch!". Bố cục: Đồng hồ bấm giờ 30 giây đếm nhịp thình thịch thật chậm bên cạnh lá phổi xanh phát sáng của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây.
```
</details>

<details><summary>S05</summary>

```text
HÌNH S05 (DỌC 9:16, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Thú vị hơn nữa, nhiều người hay đồn tim cá voi to bằng ô tô và người bơi lọt động mạch — nhưng khám nghiệm thực tế chỉ to bằng chiếc xe golf,". Bố cục: Bác sĩ đặt mô hình trái tim 180kg lên cạnh chiếc xe golf 4 bánh có kích thước tương đồng hoàn toàn, gạch dấu X đỏ lên chiếc ô tô.
```
</details>

<details><summary>S06</summary>

```text
HÌNH S06 (DỌC 9:16, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "còn động mạch rộng 23cm". Bố cục: Lát cắt động mạch chủ đường kính 23cm vừa khít một chiếc đĩa ăn cơm trắng đặt trước mặt bác sĩ đang lắc đầu.
```
</details>

<details><summary>S07</summary>

```text
HÌNH S07 (DỌC 9:16, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "chỉ vừa chiếc đĩa ăn cơm!". Bố cục: Mặt cắt động mạch chủ của chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây nằm bên cạnh quả dưa nhỏ khẳng định con người không thể chui lọt vào trong.
```
</details>

<details><summary>S08</summary>

```text
HÌNH S08 (DỌC 9:16, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Và gã khổng lồ 150 tấn này không hề có răng,". Bố cục: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây há miệng hoàn toàn không có răng lộ tấm lược sừng vàng nâu dày đặc lọc nước biển.
```
</details>

<details><summary>S09</summary>

```text
HÌNH S09 (DỌC 9:16, phong cách Hồ Sơ X-Quang Y Khoa Đại Dương (Oceanic Clinical X-Ray) và nhân vật chú cá voi xanh khổng lồ đeo gương bác sĩ trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "sống hoàn toàn bằng cách lọc 4 tấn tép biển tí hon mỗi ngày qua tấm lược sừng khổng lồ!". Bố cục: Cân đo khổng lồ chứa đầy 4 tấn tép biển nhuyễn thể màu cam rực rỡ nuôi sống gã khổng lồ 150 tấn, khép lại câu chuyện.
```
</details>

<details><summary>_first_long</summary>

```text
Tạo hình ảnh (cảnh 1/49 của video YouTube về Cá Voi Xanh). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Phim Chụp X-Quang Y Khoa Đại Dương & Hồ Sơ Bệnh Án Biển Sâu (Oceanic Clinical X-Ray & Marine Anatomy Illustration): nét mực đen sắc nét kết hợp phim chụp X-quang xanh cyan phát sáng, đường nhịp tim ECG xanh ngọc và mảng màu xanh biển thẫm tinh tế; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây. Nhân vật phụ cố định: cô y tá trợ lý hoạt hình cầm ống nghe y tế ngoại cỡ và bảng kẹp X-quang xanh; bé con hoạt hình đội nón thám hiểm cầm sách hỏi ngơ ngác; chú nhân vật hoạt hình ngơ ngác gãi đầu mặc áo blouse nhỏ tò mò; cụ già thủy thủ râu trắng mặc áo mưa vàng đội mũ thủy thủ kể chuyện. 
```
</details>

<details><summary>_first_shorts</summary>

```text
Tạo hình ảnh (cảnh 1/9 của video YouTube Shorts về Cá Voi Xanh). QUY CHUẨN CHUNG cho mọi cảnh: tỉ lệ DỌC 9:16; phong cách Phim Chụp X-Quang Y Khoa Đại Dương & Hồ Sơ Bệnh Án Biển Sâu (Oceanic Clinical X-Ray & Marine Anatomy Illustration): nét mực đen sắc nét kết hợp phim chụp X-quang xanh cyan phát sáng, đường nhịp tim ECG xanh ngọc và mảng màu xanh biển thẫm tinh tế; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú cá voi xanh hoạt hình khổng lồ hiền lành màu xanh biển đậm, đeo băng đô bác sĩ có gương tròn phản quang trên trán và tấm thẻ y bạ nhỏ cài bên vây. Nhân vật phụ: cô y tá trợ lý hoạt hình cầm ống nghe y tế ngoại cỡ và bảng kẹp X-quang xanh; bé con hoạt hình đội nón thám hiểm cầm sách hỏi ngơ ngác; chú nhân vật hoạt hình ngơ ngác gãi đầu mặc áo blouse nhỏ tò mò; cụ già thủy thủ râu trắng mặc áo mưa vàng đội mũ thủy thủ kể chuyện. 
```
</details>

## 7. SEO

- **title:** Cá Voi Xanh: Trái Tim 180kg Nhưng Chỉ Đập 2 Lần Mỗi Phút?! | Tập 53
- **hook_paragraph:** Cá Voi Xanh dài 30m nặng 150 tấn nhưng bên trong lồng ngực là trái tim 180kg đập vỏn vẹn 2 lần/phút khi lặn sâu! Bác sĩ sẽ dùng X-quang giải mã vì sao gã khổng lồ không có răng lại sống bằng 4 tấn tép biển mỗi ngày và bóc phốt lời đồn người bơi lọt động mạch chủ!
- **question:** Sự thật nào về Cá Voi Xanh khiến bạn ngỡ ngàng nhất: tim đập 2 nhịp/phút khi lặn hay chuyện người KHÔNG thể bơi lọt động mạch chủ 23cm? Bạn đoán bóng đen Rồng cổ đại Tập 54 là ai?
- **next_teaser:** Tập 54: Phiên tòa minh oan vụ án nước dãi bẩn kéo dài 30 năm — thủ phạm thật là tuyến nọc độc và bộ răng bọc sắt!
- **shorts_title:** Trái tim 180kg nhưng có lúc chỉ đập 2 lần mỗi phút?! 🐋🩺 #độngvật #cávoixanh
- **shorts_desc:** Cá Voi Xanh nặng 150 tấn mang trái tim 180kg đập chỉ 2 nhịp/phút khi lặn sâu, không thể bơi lọt động mạch chủ 23cm và sống bằng 4 tấn tép biển tí hon mỗi ngày!
- **bullets:** Đo ECG trực tiếp (Goldbogen 2019): tim tụt xuống 2 nhịp/phút khi lặn sâu, tăng 37 nhịp/phút khi thở · Bóc phốt lời đồn: tim nặng 180kg cỡ xe golf (1,5m) và động mạch chủ rộng 23cm bằng đĩa ăn · Không có răng, ăn 4 tấn (~40 triệu con) nhuyễn thể mỗi ngày qua tấm lược sừng · Tiếng hát 188 dB truyền xa 800km, cá voi con bú 380 lít sữa tăng 90kg/ngày
- **tags:** cá voi xanh, ca voi xanh, blue whale, trái tim cá voi xanh, sinh vật lớn nhất thế giới, động vật biển, vẽ chuyện hoang dã, khoa học động vật, thế giới động vật, tập 53

## 8. Lệnh tái tạo tập này (theo thứ tự)

```bash
python src/episode/pipeline.py check  projects/tap-53-ca-voi-xanh
python src/episode/pipeline.py tts    projects/tap-53-ca-voi-xanh     # chạy nền; part đã có trong audio/vs/ được giữ
python src/episode/pipeline.py align  projects/tap-53-ca-voi-xanh     # match >= 0.9 mỗi chương
python src/episode/pipeline.py spec   projects/tap-53-ca-voi-xanh     # phải in 'spec OK'
python scripts/audit_beats.py projects/tap-53-ca-voi-xanh              # Image reuse: {} ; mọi hold 3-15s
python src/episode/pipeline.py render projects/tap-53-ca-voi-xanh --force
python scripts/beat_sheet.py projects/tap-53-ca-voi-xanh               # xem renders/beat_audit/sceneXX.jpg
python scripts/hum_probe.py projects/tap-53-ca-voi-xanh/audio/shorts.wav projects/tap-53-ca-voi-xanh/renders/tap-53-ca-voi-xanh_shorts.mp4
python src/episode/pipeline.py qa     projects/tap-53-ca-voi-xanh
python src/episode/pipeline.py seo    projects/tap-53-ca-voi-xanh
python src/episode/episode_doc.py     projects/tap-53-ca-voi-xanh
```
