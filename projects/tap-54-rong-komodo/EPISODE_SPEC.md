# TẬP 54 — RỒNG KOMODO · TÀI LIỆU SẢN XUẤT ĐẦY ĐỦ (`tap-54-rong-komodo`)

> Tài liệu sinh tự động từ dữ liệu thật của tập bằng `python src/episode/episode_doc.py projects/tap-54-rong-komodo`.
> Dùng nó làm **khuôn mẫu đối chiếu** khi làm lại/làm tập mới: mỗi câu thoại ↔ 1 hình ↔ 1 prompt ↔ sticker chỉ đúng chi tiết.
> Quy trình chuẩn: `.agents/skills/core/episode-production/SKILL.md` · Hướng dẫn tổng: `docs/QUY_TRINH_SAN_XUAT_TAP_CHUAN.md`.

> **Format kể chuyện:** `F3` · **Persona giọng:** `phien_toa` (`docs/strategy/FORMAT_KE_CHUYEN.md`, `docs/HE_THONG_GIONG_DOC_DA_PHONG_CACH.md`).

## 1. Tổng quan & kết quả

| Mục | Giá trị |
|---|---|
| Con vật | Rồng Komodo |
| Tiêu đề YouTube | Rồng Komodo: Minh Oan Án Nước Dãi 30 Năm & Răng Bọc Sắt?! \| Tập 54 |
| Video dài | `renders/tap-54-rong-komodo_long.mp4` — 9:19.6 (559.6s) |
| Shorts | `renders/tap-54-rong-komodo_shorts.mp4` — 0:38.9 (38.9s) |
| Thumbnail | `renders/tap-54-rong-komodo_thumbnail.jpg` |
| Số hình | dài 59 beat / 45 ảnh riêng; Shorts 10 beat |
| Giọng | VoiceStudio OmniVoice, clone `assets/voice_refs/adam_funny_ep1.wav`, speed 1.05, steps 32, **tempo dài 1.12**, Shorts tempo tự tính (≥ 1.1) |
| Thời lượng tối thiểu video dài | 08:30.0 (TASTE-61) |

## 2. Nhân vật & quy chuẩn hình

Prompt mở đầu chat Gemini (quy chuẩn chung + nhân vật cố định) đã dùng thật:

```text
Tạo hình ảnh (cảnh 1/45 của video YouTube về Rồng Komodo). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng Tòa Án Cổ Điển (Volcanic Forensic Trial & Iron-Age Bestiary Ink): nét mực đen sắc bén kết hợp giấy da hồ sơ vụ án, băng cảnh báo hiện trường vàng-đen, mảng màu cam gỉ sắt núi lửa và xanh rêu đảo hoang Indonesia; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng. Nhân vật phụ cố định: ngài thẩm phán rùa biển già đeo kính tròn và tóc giả trắng cầm búa tòa án gỗ; chú nhân vật hoạt hình ngơ ngác đội nón bảo hộ soi kính lúp hỏi; cô trợ lý phòng xét nghiệm ADN cầm ống nghiệm phát sáng màu xanh; cụ già thám hiểm râu trắng cầm đèn pin soi ổ trứng trên đảo. 
```

Prompt các hình sau theo mẫu: `HÌNH Lxx (16:9 ngang, cùng quy chuẩn comic 2D whiteboard và cùng nhân vật …; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "<câu>". Bố cục: <TRÁI/GIỮA/PHẢI, ai làm gì, biểu cảm, đạo cụ hình ảnh hóa con số>`

## 3. Lời đọc đưa vào VoiceStudio (nguyên văn, có tag cảm xúc)

Tag chỉ dành cho giọng đọc, **không bao giờ hiện trên phụ đề** (pipeline tự bỏ). Số đọc bằng chữ, phụ đề hiện số qua `display_fix`.

### scene01 — KHỞI TỐ QUÁI THÚ NẶNG 90KG
*Thẻ chương:* KHỨU GIÁC ĐÁNH HƠI XA 11 KILÔMÉT

*Badge:* `VỤ ÁN ĐẢO RỒNG` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene01_p0.wav` (235 ký tự) · mood `tram_bi_an`

```text
Gõ búa khai mạc phiên tòa đặc biệt hôm nay tại hòn đảo núi lửa Indonesia đầy sương mù! [surprise-oh] Xin mời mọi người giữ trật tự trong phòng xử án khi nhân vật bị truy tố nặng nhất ngày hôm nay đang lừng lững bước lên vành móng ngựa!
```
**Part 1** → `audio/vs/scene01_p1.wav` (128 ký tự) · mood `tram_bi_an`

```text
Đây không phải tên trộm vặt ngoài chợ, cũng chẳng phải con thú cưng đi lạc, mà là loài thằn lằn lớn nhất còn sống trên Trái Đất!
```
**Part 2** → `audio/vs/scene01_p2.wav` (229 ký tự) · mood `nghiem_trang_gia`

```text
Kính thưa hội đồng xét xử, xin trân trọng điểm mặt Bị Cáo Rồng Đảo Hoang: chiều dài lên tới ba mét, cân nặng trung bình khoảng bảy mươi đến chín mươi ki-lô-gam, thậm chí cá thể khổng lồ kỷ lục đạt hơn một trăm năm mươi ki-lô-gam!
```
**Part 3** → `audio/vs/scene01_p3.wav` (172 ký tự) · mood `nghiem_trang_gia`

```text
Với chiếc lưỡi vàng chẻ đôi liên tục thò ra thụt vào như cái ăng-ten sinh học, bị cáo có thể đánh hơi thấy mùi thức ăn theo chiều gió từ khoảng cách xa tới mười một cây số!
```
**Part 4** → `audio/vs/scene01_p4.wav` (159 ký tự) · 🎭 cameo `tham_phan`

```text
Bị cáo Rồng Komodo, đứng nghiêm lên! Suốt ba mươi năm qua ngươi bị kết tội là kẻ ở bẩn nhất hành tinh dùng nước dãi đầy vi khuẩn hại mồi, ngươi nhận tội không?
```
**Part 5** → `audio/vs/scene01_p5.wav` (258 ký tự) · mood `hao_hung`

```text
[laughter] Khoan đã thưa ngài thẩm phán kính mến! Trước khi ký án phạt 'bệnh răng miệng nặng nhất thế giới' cho Bị Cáo Rồng Đảo Hoang, tôi xin phép đóng vai công tố viên kiêm kiểm sát điều tra để lật lại toàn bộ tập hồ sơ oan sai kéo dài suốt ba thập kỷ này!
```
**Part 6** → `audio/vs/scene01_p6.wav` (126 ký tự) · mood `hao_hung`

```text
Vì bằng chứng mới nhất trong phòng thí nghiệm sẽ khiến cả hội đồng xét xử phải giật mình đánh rơi chiếc búa tòa xuống bàn đấy!
```

### scene02 — 30 NĂM ĐỔ OAN CHO VI KHUẨN MIỆNG
*Thẻ chương:* PHÁT HIỆN TUYẾN NỌC ĐỘC NĂM 2009

*Badge:* `BẰNG CHỨNG #1` · *mood mặc định:* `nghiem_trang_gia`

**Part 0** → `audio/vs/scene02_p0.wav` (258 ký tự) · mood `nghiem_trang_gia`

```text
Mời cả tòa quan sát vật chứng số một từng xuất hiện nhan nhản trong suốt ba mươi năm sách vở khoa học cũ! Ngày xưa, các nhà thám hiểm thấy hễ con nai nào bị Bị Cáo Rồng Đảo Hoang cắn trúng một nhát rồi trốn thoát, vài ngày sau nó cũng ngã quỵ ngoài đầm nước.
```
**Part 1** → `audio/vs/scene02_p1.wav` (144 ký tự) · mood `nghiem_trang_gia`

```text
Thế là mọi người vội vàng kết luận chắc nịch: chắc chắn tại ông Rồng này lười đánh răng nên nước dãi chứa đầy vi khuẩn thối rữa gây nhiễm trùng!
```
**Part 2** → `audio/vs/scene02_p2.wav` (273 ký tự) · mood `don_dap`

```text
[surprise-wa] Cú bẻ lái lịch sử nổ ra vào năm hai ngàn không trăm lẻ chín! Giáo sư độc chất học Bra-y-ân Phờ-rai đã đưa đầu một chú rồng Komodo vào máy chụp cộng hưởng từ MRI hiện đại và lập tức phát hiện ra hai tuyến NỌC ĐỘC phức hợp cực kỳ tinh vi nằm ngay dưới hàm dưới!
```
**Part 3** → `audio/vs/scene02_p3.wav` (101 ký tự) · mood `don_dap`

```text
Thì ra miệng của Bị Cáo Rồng Đảo Hoang sạch sẽ chẳng kém gì các loài thú ăn thịt bình thường khác cả!
```
**Part 4** → `audio/vs/scene02_p4.wav` (118 ký tự) · 🎭 cameo `chu_ngo_ngac`

```text
Trời ơi, thế ra suốt ba mươi năm qua cả thế giới đều đổ oan cho anh Rồng tội lười đánh răng súc miệng hả công tố viên?
```
**Part 5** → `audio/vs/scene02_p5.wav` (205 ký tự) · mood `hao_hung`

```text
[laughter] Chính xác hoàn toàn luôn đấy nhân chứng ngơ ngác ơi! Con nai bị nhiễm trùng thực ra là vì khi bị hoảng loạn, nó chạy xuống vùng ao tù nước đọng đầy bùn phân trâu để làm mát vết thương đang chảy!
```
**Part 6** → `audio/vs/scene02_p6.wav` (245 ký tự) · mood `hao_hung`

```text
Còn vũ khí thực sự do Bị Cáo Rồng Đảo Hoang tiêm vào ngay lúc cắn là hỗn hợp nọc độc làm tụt huyết áp đột ngột và ngăn hoàn toàn quá trình đông máu, khiến con mồi choáng váng suy sụp nhanh chóng thay vì phải chờ vi khuẩn phát tác sau nhiều ngày!
```
**Part 7** → `audio/vs/scene02_p7.wav` (334 ký tự) · mood `don_dap`

```text
Hơn thế nữa, lực cắn của Bị Cáo Rồng Đảo Hoang thực ra khá nhẹ nếu đem so với Cá Sấu Nước Mặn ở Tập năm mươi hai, nhưng hộp sọ của nó được thiết kế tối ưu cho những cú giật kéo ngược ra sau! Cặp răng cưa kết hợp cùng động tác giật đầu mạnh tạo ra những vết rách sâu hoắm giúp nọc độc chảy ồ ạt vào mạch máu con mồi chỉ trong tích tắc!
```

### scene03 — VŨ KHÍ THÉP SẮC LẸM PHÁT HIỆN 2024
*Thẻ chương:* BỘ GIÁP XƯƠNG MẮC LƯỚI DƯỚI DA

*Badge:* `BẰNG CHỨNG #2` · *mood mặc định:* `hao_hung`

**Part 0** → `audio/vs/scene03_p0.wav` (263 ký tự) · mood `hao_hung`

```text
Mời hội đồng xét xử kiểm tra tiếp vật chứng số hai vừa được giới giải phẫu học công bố gây rúng động vào năm hai ngàn không trăm hai mươi tư! Hãy bảo Bị Cáo Rồng Đảo Hoang há to miệng ra để soi cận cảnh sáu mươi chiếc răng cưa cong vút sắc lẹm như dao bầu của nó!
```
**Part 1** → `audio/vs/scene03_p1.wav` (99 ký tự) · mood `hao_hung`

```text
Các bạn có thấy đường viền màu cam rực sáng lấp lánh chạy dọc theo đỉnh và cạnh răng cưa kia không?
```
**Part 2** → `audio/vs/scene03_p2.wav` (239 ký tự) · mood `don_dap`

```text
[surprise-oh] Không phải nó ăn nghệ hay uống trà sữa dính màu đâu nhé quý vị! Bằng kính hiển vi điện tử cực mạnh, các nhà khoa học phát hiện ra một lớp áo giáp bằng SẮT nguyên chất đậm đặc được tráng phủ lên ngay phần rìa cắt của men răng!
```
**Part 3** → `audio/vs/scene03_p3.wav` (160 ký tự) · mood `don_dap`

```text
Lớp sắt màu cam tự nhiên ấy gia cố cho những chiếc răng sắc như lưỡi cưa không bao giờ bị mài mòn hay sứt mẻ khi rạch qua lớp da dày của trâu rừng hay hươu nai!
```
**Part 4** → `audio/vs/scene03_p4.wav` (341 ký tự) · mood `nghiem_trang_gia`

```text
Không dừng lại ở hàm răng bọc sắt, dưới lớp da sần sùi của Bị Cáo Rồng Đảo Hoang còn được may kín hàng ngàn mảnh xương nhỏ li ti gọi là giáp xương dưới da đan chặt như áo giáp lưới thời trung cổ! Chính bộ áo giáp xích tự nhiên đó giúp các anh Rồng trưởng thành khi đụng độ nhau vẫn bình an vô sự trước những nhát táp trời giáng từ đồng loại.
```
**Part 5** → `audio/vs/scene03_p5.wav` (316 ký tự) · mood `don_dap`

```text
Hơn nữa, những chiếc răng sắc lẹm ấy còn hoạt động theo cơ chế thay thế vô hạn suốt cả cuộc đời! Mỗi chiếc răng cưa dài gần hai xăng-ti-mét thường xuyên bị sứt hoặc gãy khi giằng co với trâu rừng nặng nửa tấn, nhưng ngay bên dưới nướu luôn có sẵn hàng ngũ răng mới dự bị chồi lên lấp chỗ trống chỉ trong vài tuần lễ!
```
**Part 6** → `audio/vs/scene03_p6.wav` (283 ký tự) · mood `hao_hung`

```text
Chưa hết đâu hội đồng xét xử ơi: chiếc đuôi dài bằng nửa thân hình của Bị Cáo Rồng Đảo Hoang thực chất là một thanh roi thép khổng lồ! Chỉ một cú quất đuôi ngang hông có thể quật ngã cả một chú hươu trưởng thành trước khi hàm răng phủ sắt lao tới kết thúc cuộc truy đuổi chớp nhoáng!
```
**Part 7** → `audio/vs/scene03_p7.wav` (224 ký tự) · mood `nghiem_trang_gia`

```text
Các chuyên gia cổ sinh còn phát hiện cấu trúc men răng phủ sắt này rất giống với răng của một số loài khủng long ăn thịt thời xưa, biến Bị Cáo Rồng Đảo Hoang thành hóa thạch sống hiếm hoi còn lưu giữ công nghệ vũ khí cổ đại.
```
**Part 8** → `audio/vs/scene03_p8.wav` (235 ký tự) · mood `don_dap`

```text
Không dừng lại ở đó, chiếc lưỡi vàng chẻ đôi dài tới ba mươi xăng-ti-mét liên tục quét phân tử mùi trong không khí rồi đưa lên cơ quan giác quan trên vòm miệng, hoạt động hệt một chiếc la bàn lập thể chỉ rõ con mồi rẽ trái hay rẽ phải!
```

### scene04 — VỤ ÁN FLORA SINH SẢN VÔ TÍNH 2006
*Thẻ chương:* 100% TRỨNG NỞ RA CON ĐỰC

*Badge:* `BẰNG CHỨNG #3` · *mood mặc định:* `bi_hai`

**Part 0** → `audio/vs/scene04_p0.wav` (350 ký tự) · mood `tram_bi_an`

```text
Chuẩn bị tinh thần đón nghe vật chứng số ba kỳ bí nhất hồ sơ vụ án năm hai ngàn không trăm lẻ sáu tại vườn thú Chester nước Anh! Nàng rồng cái mang tên Flora sống cô đơn một mình trong chuồng kính suốt hai năm trời không hề tiếp xúc với bất kỳ con đực nào. Thế nhưng một buổi sáng đẹp trời, nhân viên sở thú bỗng tá hỏa phát hiện nàng ta đẻ ra hẳn...
```
**Part 1** → `audio/vs/scene04_p1.wav` (42 ký tự) · mood `tram_bi_an`

```text
hai mươi lăm quả trứng thụ tinh khỏe mạnh!
```
**Part 2** → `audio/vs/scene04_p2.wav` (126 ký tự) · 🎭 cameo `co_tro_ly`

```text
Khoan đã cô trợ lý phòng xét nghiệm ơi, chẳng lẽ có anh rồng hàng xóm nào đào đường hầm chui sang hẹn hò bí mật lúc nửa đêm à?
```
**Part 3** → `audio/vs/scene04_p3.wav` (211 ký tự) · mood `hao_hung`

```text
[laughter] Xét nghiệm ADN khẳng định một trăm phần trăm KHÔNG hề có anh rồng hàng xóm nào bén mảng tới hết! Đó là phép màu sinh học gọi là trinh sản — khả năng tự nhân bản trứng không cần tinh trùng của con đực!
```
**Part 4** → `audio/vs/scene04_p4.wav` (178 ký tự) · mood `hao_hung`

```text
Và điều thú vị hơn cả là do cấu trúc nhiễm sắc thể ngược hoàn toàn với loài người, toàn bộ đàn con sinh ra từ những quả trứng tự thụ tinh ấy đều là... CON ĐỰC một trăm phần trăm!
```
**Part 5** → `audio/vs/scene04_p5.wav` (226 ký tự) · mood `hao_hung`

```text
Nghĩa là nếu một cô rồng cái bị trôi dạt ra một hòn đảo hoang vắng tanh chỉ có một mình, cô ta chỉ cần tự đẻ ra một lứa con trai khỏe mạnh, đợi chúng lớn lên là có ngay cả một vương quốc rồng mới mà chẳng cần trông chờ vào ai!
```
**Part 6** → `audio/vs/scene04_p6.wav` (115 ký tự) · 🎭 cameo `ong_gia_ke`

```text
[sigh] Thử tưởng tượng cảnh mấy anh rồng đực trên đảo nghe tin này xong chắc buồn hiu vì mất giá trị quá trời luôn!
```
**Part 7** → `audio/vs/scene04_p7.wav` (284 ký tự) · mood `am_ap`

```text
Nhưng đừng vội nghĩ những bà mẹ Rồng Komodo này lạnh lùng vô cảm nhé hội đồng xét xử! Khi chuẩn bị đẻ trứng, cô rồng mẹ cực kỳ mưu trí đào tới vài chiếc hố giả xung quanh để đánh lừa kẻ săn trộm, rồi lặng lẽ nằm canh gác ngay trước cửa hang thật suốt nhiều tuần lễ không rời nửa bước!
```
**Part 8** → `audio/vs/scene04_p8.wav` (147 ký tự) · mood `am_ap`

```text
Chính nhờ bản năng bảo vệ con chu đáo như thế mà loài bò sát cổ đại này đã giữ vững ngai vàng nơi quần đảo khắc nghiệt qua bao biến cố thiên nhiên!
```
**Part 9** → `audio/vs/scene04_p9.wav` (202 ký tự) · mood `nghiem_trang_gia`

```text
Chưa dừng lại ở đó, mắt của Bị Cáo Rồng Đảo Hoang có khả năng nhìn cực kỳ sắc nét vào ban ngày tới khoảng cách ba trăm mét, dù thị lực ban đêm hơi kém một chút vì cấu tạo võng mạc chủ yếu là tế bào nón.
```
**Part 10** → `audio/vs/scene04_p10.wav` (166 ký tự) · mood `nghiem_trang_gia`

```text
Đổi lại, cặp tai của nó dù nghe hẹp hơn con người nhưng chiếc lưỡi vàng chẻ đôi lại bù đắp hoàn hảo bằng bản đồ mùi hương lập thể siêu đẳng trong không gian ba chiều!
```

### scene05 — CHẠY 20KM/H VÀ TRÈO CÂY KHI NHỎ
*Thẻ chương:* CHẾ ĐỘ TIÊU HÓA KỲ DỊ ĐẢO HOANG

*Badge:* `BẰNG CHỨNG #4` · *mood mặc định:* `don_dap`

**Part 0** → `audio/vs/scene05_p0.wav` (267 ký tự) · mood `don_dap`

```text
Nhìn dáng đi lắc lư chậm rãi trên bãi cát tưởng Bị Cáo Rồng Đảo Hoang lù đù lắm hả quý vị? Khi tăng tốc săn mồi cự ly ngắn, cỗ xe tăng nặng chín mươi ki-lô-gam này có thể lao vút đi với vận tốc hai mươi cây số một giờ — ngang tốc độ chạy bộ của một người bình thường!
```
**Part 1** → `audio/vs/scene05_p1.wav` (141 ký tự) · mood `don_dap`

```text
Thậm chí lúc mới nở còn nhỏ nhẹ, mấy chú rồng con còn khéo léo trèo tót lên ngọn cây cao để trốn... chính ông bố bà mẹ háu ăn ở dưới mặt đất!
```
**Part 2** → `audio/vs/scene05_p2.wav` (277 ký tự) · mood `hao_hung`

```text
Và đây là năng lực ăn uống gây choáng váng phòng xét nghiệm dinh dưỡng: nhờ khớp sọ dẻo dai giãn mở cực đại cùng chiếc dạ dày co giãn thần kỳ, Bị Cáo Rồng Đảo Hoang có thể chén sạch lượng thức ăn nặng bằng tám mươi phần trăm trọng lượng cơ thể mình chỉ trong đúng một bữa tiệc!
```
**Part 3** → `audio/vs/scene05_p3.wav` (241 ký tự) · mood `hao_hung`

```text
Tức là giống như một người nặng sáu mươi ki-lô-gam ngồi vào bàn ăn hết sạch bốn mươi tám ký thịt trong một buổi trưa vậy! Sau bữa no nê kỷ lục đó, ngài chỉ việc nằm phơi nắng tiêu hóa dần và sống khỏe cả tháng mà không cần ăn thêm miếng nào!
```
**Part 4** → `audio/vs/scene05_p4.wav` (288 ký tự) · mood `bi_hai`

```text
Thậm chí nếu lỡ ăn quá tham lam mà thấy kẻ săn mồi khác tiến lại gần khiến bụng nặng nề khó chạy thoát, Bị Cáo Rồng Đảo Hoang sẵn sàng kích hoạt nút... xả tải khẩn cấp ngay lập tức! Nó nôn phốc toàn bộ khối thức ăn vừa nuốt ra ngoài để nhẹ cân trở lại rồi co bốn chân chạy vọt đi như gió!
```
**Part 5** → `audio/vs/scene05_p5.wav` (346 ký tự) · mood `don_dap`

```text
Và bạn có thắc mắc vì sao những chú rồng ở đảo này lại có thể định cư khắp bốn năm hòn đảo núi lửa khác nhau của Indonesia không? Vì chúng là những tay bơi lội cừ khôi bất ngờ đấy! Dù dáng vẻ nặng nề như khủng long mini, Bị Cáo Rồng Đảo Hoang vẫn có thể bơi vượt eo biển sóng dữ hàng trăm mét từ đảo này sang đảo khác để tìm vùng đất săn mồi mới!
```
**Part 6** → `audio/vs/scene05_p6.wav` (306 ký tự) · mood `nghiem_trang_gia`

```text
Điểm kỳ dị cuối cùng trong hồ sơ giải phẫu sinh học: sau khi ăn xong cả bộ xương lợn rừng, dạ dày của rồng Komodo tiết axit mạnh phân giải hết thịt và xương, còn những thứ siêu khó tiêu như lông và sừng sẽ được nén thành một cục tròn gọi là viên dạ dày rồi khạc gọn gàng ra ngoài giống hệt loài cú mèo vậy!
```
**Part 7** → `audio/vs/scene05_p7.wav` (270 ký tự) · mood `am_ap`

```text
Ngoài ra, tuổi thọ của Bị Cáo Rồng Đảo Hoang ngoài tự nhiên có thể kéo dài từ ba mươi đến năm mươi năm! Do là loài bò sát máu lạnh, mỗi sáng ngài đều phải nằm phơi nắng trên triền đá núi lửa suốt nhiều giờ để nạp đủ nhiệt độ khởi động cơ bắp trước khi tuần tra lãnh thổ.
```
**Part 8** → `audio/vs/scene05_p8.wav` (225 ký tự) · mood `hao_hung`

```text
Thú vị nhất là khứu giác từ xa vượt trội: nhờ chiếc mũi kết hợp lưỡi chẻ đôi siêu nhạy, chỉ cần gió biển thổi qua là ngài đánh hơi ngay được mùi thịt tươi ở tận khoảng cách gần mười một cây số xuyên qua các hẻm núi đảo hoang!
```

### scene06 — ĐỔI VAI BÀO CHỮA & BÓNG ĐEN TẬP 55
*Thẻ chương:* BÓNG ĐEN HÓA THẠCH ĐẠI DƯƠNG TẬP 55

*Badge:* `PHÁN QUYẾT TÒA` · *mood mặc định:* `am_ap`

**Part 0** → `audio/vs/scene06_p0.wav` (203 ký tự) · mood `am_ap`

```text
Từ vị trí công tố viên, giờ tôi xin phép đổi sang mặc chiếc áo choàng luật sư bào chữa để tuyên bố kết luận cuối cùng: Bị Cáo Rồng Đảo Hoang hoàn toàn VÔ TỘI trong vụ án nước dãi bẩn kéo dài ba mươi năm!
```
**Part 1** → `audio/vs/scene06_p1.wav` (165 ký tự) · mood `am_ap`

```text
Nó là một bậc thầy tiến hóa sở hữu hàm răng bọc sắt, tuyến nọc độc tinh vi, bộ giáp xích tự nhiên và khả năng sinh tồn nơi đảo hoang khắc nghiệt suốt hàng triệu năm!
```
**Part 2** → `audio/vs/scene06_p2.wav` (222 ký tự) · mood `am_ap`

```text
Mời quý vị bình luận xem bằng chứng nào hôm nay thuyết phục bạn nhất: tuyến nọc độc năm hai ngàn không trăm lẻ chín, răng bọc sắt năm hai ngàn không trăm hai mươi tư, hay kỳ tích tự sinh con năm hai ngàn không trăm lẻ sáu?
```
**Part 3** → `audio/vs/scene06_p3.wav` (300 ký tự) · mood `tram_bi_an`

```text
Khoan đã, trước khi rời khỏi phòng xử án, phòng thí nghiệm pháp y cổ sinh vật học vừa gửi gấp một chiếc hóa thạch răng khổng lồ to bằng cả bàn tay người lớn! Bị cáo của tập năm mươi lăm là một BÓNG ĐEN TIỀN SỬ dài gần mười tám mét nặng tới năm mươi tấn từng tung hoành đại dương hàng triệu năm trước!
```
**Part 4** → `audio/vs/scene06_p4.wav` (318 ký tự) · mood `tram_bi_an`

```text
Thế nhưng nghiên cứu chấn động năm hai ngàn không trăm hai mươi ba lại chứng minh con quái thú máu lạnh tưởng như bất tử ấy thực ra lại có thân nhiệt ẤM hơn nước biển... và kẻ bị tình nghi góp phần đẩy nó vào chỗ tuyệt chủng ba triệu sáu trăm ngàn năm trước lại chính là tổ tiên của một kẻ săn mồi nhỏ bé hơn ngày nay!
```
**Part 5** → `audio/vs/scene06_p5.wav` (98 ký tự) · mood `tram_bi_an`

```text
Bạn đoán xem sát thủ đại dương cổ đại bí ẩn ấy là ai? Hãy viết tên dự đoán vào bình luận ngay nhé!
```

### Shorts → `audio/vs/shorts.wav`

```text
[surprise-oh] Suốt ba mươi năm qua, cả thế giới đều đổ oan cho Rồng Komodo tội ở bẩn dùng nước dãi đầy vi khuẩn để hạ gục con mồi! Nhưng phiên tòa khoa học mới nhất đã minh oan hoàn toàn cho loài thằn lằn lớn nhất hành tinh dài ba mét này! Năm hai ngàn không trăm lẻ chín, máy chụp MRI đã phanh phui thủ phạm thật sự nằm dưới hàm dưới của nó: hai tuyến NỌC ĐỘC tinh vi làm tụt huyết áp và chống đông máu cực mạnh! [laughter] Chưa hết, năm hai ngàn không trăm hai mươi tư các nhà khoa học còn phát hiện sáu mươi chiếc răng cưa của Rồng Komodo được tráng hẳn một lớp SẮT màu cam siêu cứng để không bao giờ bị cùn! Thậm chí cô rồng cái sống cô đơn một mình còn tự đẻ ra hai mươi lăm quả trứng nở thành đàn con đực mà chẳng cần gặp bạn đời nào hết! Đúng là quái thú tiến hóa đỉnh cao chứ chẳng hề ở bẩn chút nào đâu!
```

**Whisper prompt:** `Rồng Komodo, Varanus komodoensis, Bị Cáo Rồng Đảo Hoang, Bryan Fry, Flora, Chester, ba mét, chín mươi ki-lô-gam, mười một cây số, năm hai ngàn không trăm lẻ chín, năm hai ngàn không trăm hai mươi tư, Megalodon`

**display_fix (chữ đọc → chữ hiện trên phụ đề):**

| Lời đọc | Phụ đề |
|---|---|
| Tập năm mươi tư | Tập 54 |
| Tập năm mươi hai | Tập 52 |
| năm mươi hai | 52 |
| năm mươi lăm | 55 |
| ba mét | 3m |
| Ba mét | 3m |
| chín mươi ki-lô-gam | 90kg |
| bảy mươi đến chín mươi ki-lô-gam | 70-90kg |
| bảy mươi | 70 |
| sáu mươi ki-lô-gam | 60kg |
| bốn mươi tám ký | 48kg |
| bốn mươi tám | 48 |
| sáu mươi | 60 |
| một trăm năm mươi ki-lô-gam | 150kg |
| ba mươi năm | 30 năm |
| Ba mươi năm | 30 năm |
| năm hai ngàn không trăm lẻ chín | năm 2009 |
| hai ngàn không trăm lẻ chín | 2009 |
| năm hai ngàn không trăm hai mươi tư | năm 2024 |
| hai ngàn không trăm hai mươi tư | 2024 |
| năm hai ngàn không trăm hai mươi ba | năm 2023 |
| năm hai ngàn không trăm lẻ sáu | năm 2006 |
| hai ngàn không trăm lẻ sáu | 2006 |
| mười một cây số | 11km |
| mười một ki-lô-mét | 11km |
| tám mươi phần trăm | 80% |
| Tám mươi phần trăm | 80% |
| hai mươi cây số một giờ | 20km/h |
| hai mươi cây số | 20km/h |
| hai mươi mét | 20m |
| một trăm phần trăm | 100% |
| Một trăm phần trăm | 100% |
| hai mươi lăm quả trứng | 25 quả trứng |
| bảy mươi phần trăm | 70% |
| sáu mươi chiếc răng | 60 chiếc răng |
| ba triệu sáu trăm ngàn năm | 3,6 triệu năm |
| mười tám mét | 18m |
| năm mươi tấn | 50 tấn |
| hàng triệu năm | hàng triệu năm |
| triệu năm | triệu năm |
| ba trăm mét | 300m |
| ba chiều | 3D |
| bốn năm hòn đảo | 4-5 hòn đảo |
| bốn năm | 4-5 |
| hàng trăm mét | hàng trăm mét |
| hai năm | 2 năm |
| năm mươi năm | 50 năm |
| hai chục cân | 20kg |
| mười phút | 10 phút |
| bốn chân | 4 chân |
| hai mét | 2m |
| nửa tấn | nửa tấn |
| hai xăng-ti-mét | 2cm |
| Bra-y-ân Phờ-rai | Bryan Fry |
| ba mươi đến năm mươi năm | 30-50 năm |
| bảy trăm | 700 |
| sáu mươi ký | 60kg |
| ba mươi xăng-ti-mét | 30cm |

## 4. Phân cảnh video dài — từng beat

Cột *Lời thoại lúc hình hiện* lấy từ `audio/long_words_fixed.json` (đúng những chữ giọng đọc nói khi hình trên màn hình). Sticker: `giá trị · nhãn · bên/y · target[x,y]` (tỉ lệ 0..1 trên ảnh gốc, là điểm mũi tên chỉ vào).

### scene01 · KHỞI TỐ QUÁI THÚ NẶNG 90KG · 66.3s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:11.7 (11.7s) | L01 | Gõ búa khai mạc phiên tòa đặc biệt hôm nay tại hòn đảo núi lửa Indonesia đầy sương mù! Xin mời mọi người giữ trật tự trong phòng xử án khi nhân vật bị truy tố nặng nhất ngày hôm nay đang lừng lững bước lên vành móng ngựa! |  | Phòng xử án dã chiến dựng trên bãi cát đảo núi lửa sương mù Indonesia: ngài thẩm phán rùa biển già đeo kính tròn và tóc giả trắng cầm búa tòa án gỗ giơ cao chiếc búa gỗ gõ mạnh lên bàn cân công lý màu vàng đồng. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này. |
| b02 | 00:11.7–00:22.3 (10.6s) | L02 | Đây không phải tên trộm vặt ngoài chợ, cũng chẳng phải con thú cưng đi lạc, mà là loài thằn lằn lớn nhất còn sống trên Trái Đất! Kính thưa hội đồng xét xử, xin trân trọng điểm mặt Bị Cáo Rồng Đảo Hoang: chiều dài |  | Chia khung so sánh kích thước: TRÁI là chú thằn lằn nhỏ xíu trên lá cây bị gạch dấu X; PHẢI là bục vành móng ngựa khổng lồ chuẩn bị đón loài thằn lằn lớn nhất Trái Đất. |
| b03 | 00:22.3–00:29.1 (6.8s) | L03 | lên tới 3m, cân nặng trung bình khoảng 70-90kg, thậm chí cá thể khổng lồ kỷ lục đạt hơn 150kg! | **3M - 90KG** · thằn lằn lớn nhất · L/320 · [0.45, 0.5] | chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng lừng lững bước lên vành móng ngựa cạnh thước đo chiều dài 3m và bàn cân chỉ số 90kg đến kỷ lục 150kg. |
| b04 | 00:29.1–00:37.7 (8.6s) | L04 | Với chiếc lưỡi vàng chẻ đôi liên tục thò ra thụt vào như cái ăng-ten sinh học, bị cáo có thể đánh hơi thấy mùi thức ăn theo chiều gió từ khoảng cách xa tới 11km! Bị | **XA 11KM** · đánh hơi theo gió · R/330 · [0.65, 0.45] | Ở GIỮA chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng thè chiếc lưỡi vàng chẻ đôi rung rung như chiếc ăng-ten radar dò theo luồng sóng mùi hương màu cam bay dọc từ khoảng cách xa tới 11km. |
| b05 | 00:37.7–00:46.6 (8.9s) | L05 | cáo Rồng Komodo, đứng nghiêm lên! Suốt 30 năm qua ngươi bị kết tội là kẻ ở bẩn nhất hành tinh dùng nước dãi đầy vi khuẩn hại mồi, ngươi nhận tội không? |  | BÊN TRÁI ngài thẩm phán rùa biển già đeo kính tròn và tóc giả trắng cầm búa tòa án gỗ chỉ búa tòa án vào tờ lệnh truy tố viết 30 năm tội ở bẩn; BÊN PHẢI chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng giơ tay chắp trước ngực lắc đầu oan ức. |
| b06 | 00:46.6–00:56.2 (9.6s) | L06 | Khoan đã thưa ngài thẩm phán kính mến! Trước khi ký án phạt 'bệnh răng miệng nặng nhất thế giới' cho Bị Cáo Rồng Đảo Hoang, tôi xin phép đóng vai công tố viên kiêm kiểm sát điều tra để lật lại |  | Ở GIỮA công tố viên hoạt hình đeo kính chạy tới giơ cao tập hồ sơ pháp y niêm phong vàng-đen chặn tay thẩm phán chuẩn bị đóng dấu án phạt. |
| b07 | 00:56.2–01:06.3 (10.0s) | L06 | toàn bộ tập hồ sơ oan sai kéo dài suốt ba thập kỷ này! Vì bằng chứng mới nhất trong phòng thí nghiệm sẽ khiến cả hội đồng xét xử phải giật mình đánh rơi chiếc búa tòa xuống bàn đấy! |  | Ở GIỮA công tố viên hoạt hình đeo kính chạy tới giơ cao tập hồ sơ pháp y niêm phong vàng-đen chặn tay thẩm phán chuẩn bị đóng dấu án phạt. |

### scene02 · 30 NĂM ĐỔ OAN CHO VI KHUẨN MIỆNG · 83.4s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:05.1 (5.1s) | L07 | Mời cả tòa quan sát vật chứng số một từng xuất hiện nhan nhản trong suốt 30 năm sách vở khoa học cũ! |  | Vật chứng số một đặt trên bàn tòa: cuốn sách khoa học cũ bám bụi thời gian suốt 30 năm vẽ hình minh họa vi khuẩn màu xanh nhạt bao quanh miệng một con thằn lằn. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này. |
| b02 | 00:05.1–00:12.7 (7.6s) | L08 | Ngày xưa, các nhà thám hiểm thấy hễ con nai nào bị Bị Cáo Rồng Đảo Hoang cắn trúng một nhát rồi trốn thoát, vài ngày sau nó cũng ngã quỵ ngoài đầm nước. Thế |  | Cảnh tái hiện giả thuyết cũ: bên TRÁI là chú nai hoạt hình bị trầy nhẹ chân rồi chạy đi; bên PHẢI hình ảnh phóng đại bàn chải đánh răng khổng lồ gạch chéo đỏ kiểu ở bẩn. |
| b03 | 00:12.7–00:20.7 (8.0s) | L08 | là mọi người vội vàng kết luận chắc nịch: chắc chắn tại ông Rồng này lười đánh răng nên nước dãi chứa đầy vi khuẩn thối rữa gây nhiễm trùng! Cú bẻ lái lịch sử nổ |  | Cảnh tái hiện giả thuyết cũ: bên TRÁI là chú nai hoạt hình bị trầy nhẹ chân rồi chạy đi; bên PHẢI hình ảnh phóng đại bàn chải đánh răng khổng lồ gạch chéo đỏ kiểu ở bẩn. |
| b04 | 00:20.7–00:28.6 (7.9s) | L09 | ra vào năm 2009! Giáo sư độc chất học Bryan Fry đã đưa đầu một chú rồng Komodo vào máy chụp cộng hưởng từ MRI hiện đại và lập tức phát | **NĂM 2009** · chụp MRI thấy nọc độc · L/330 · [0.5, 0.48] | Cú bẻ lái năm 2009: trong bệnh viện công nghệ cao, giáo sư Bryan Fry đưa đầu mô hình chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng vào máy chụp cộng hưởng từ MRI màu xanh cyan. |
| b05 | 00:28.6–00:36.9 (8.3s) | L10 | hiện ra hai tuyến NỌC ĐỘC phức hợp cực kỳ tinh vi nằm ngay dưới hàm dưới! Thì ra miệng của Bị Cáo Rồng Đảo Hoang sạch sẽ chẳng kém gì các loài thú ăn thịt bình thường khác cả! |  | Ảnh chụp MRI cắt lớp hộp sọ ở GIỮA làm lộ rõ hai túi tuyến NỌC ĐỘC phát sáng màu xanh lục bảo nằm gọn dưới xương hàm dưới của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng. |
| b06 | 00:36.9–00:47.7 (10.8s) | L11 | Trời ơi, thế ra suốt 30 năm qua cả thế giới đều đổ oan cho anh Rồng tội lười đánh răng súc miệng hả công tố viên? Chính xác hoàn toàn luôn đấy nhân chứng ngơ ngác ơi! |  | BÊN TRÁI là chú nhân vật hoạt hình ngơ ngác đội nón bảo hộ soi kính lúp hỏi giơ bàn chải đánh răng to tướng ngỡ ngàng; BÊN PHẢI là chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng nhăn răng cười hớn hở vì được minh oan sạch miệng. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này. |
| b07 | 00:47.7–00:55.0 (7.3s) | L12 | Con nai bị nhiễm trùng thực ra là vì khi bị hoảng loạn, nó chạy xuống vùng ao tù nước đọng đầy bùn phân trâu để làm mát vết thương đang chảy! |  | Giải thích khoa học hiện trường: TRÁI chú nai đứng ngâm chân vào vũng nước bùn tù đọng có vi khuẩn ao; PHẢI sơ đồ nọc độc của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng làm kim đồng hồ huyết áp tụt dốc mạnh. |
| b08 | 00:55.0–01:08.0 (13.0s) | L13 | Còn vũ khí thực sự do Bị Cáo Rồng Đảo Hoang tiêm vào ngay lúc cắn là hỗn hợp nọc độc làm tụt huyết áp đột ngột và ngăn hoàn toàn quá trình đông máu, khiến con mồi choáng váng suy sụp nhanh chóng thay vì phải chờ vi khuẩn phát tác sau nhiều ngày! |  | Biểu đồ đồng hồ huyết áp tụt mạnh cùng các biểu tượng giọt nọc chống đông màu xanh lục bảo chảy ra từ hàm dưới chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng. |
| b09 | 01:08.0–01:15.4 (7.4s) | L14 | Hơn thế nữa, lực cắn của Bị Cáo Rồng Đảo Hoang thực ra khá nhẹ nếu đem so với Cá Sấu Nước Mặn ở Tập 52, nhưng hộp sọ của nó được thiết kế tối ưu |  | So sánh lực giật hộp sọ: cặp hàm chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng kéo ngược ra sau kết hợp hàm răng cưa giúp nọc độc thấm nhanh qua vết rách. |
| b10 | 01:15.4–01:23.4 (8.0s) | L14 | cho những cú giật kéo ngược ra sau! Cặp răng cưa kết hợp cùng động tác giật đầu mạnh tạo ra những vết rách sâu hoắm giúp nọc độc chảy ồ ạt vào mạch máu con mồi chỉ trong tích tắc! |  | So sánh lực giật hộp sọ: cặp hàm chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng kéo ngược ra sau kết hợp hàm răng cưa giúp nọc độc thấm nhanh qua vết rách. |

### scene03 · VŨ KHÍ THÉP SẮC LẸM PHÁT HIỆN 2024 · 105.6s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:14.0 (14.0s) | L15 | Mời hội đồng xét xử kiểm tra tiếp vật chứng số hai vừa được giới giải phẫu học công bố gây rúng động vào năm 2024! Hãy bảo Bị Cáo Rồng Đảo Hoang há to miệng ra để soi cận cảnh 60 chiếc răng cưa cong vút sắc lẹm như dao bầu của nó! | **SẮT 2024** · tráng lớp sắt giữ bén · L/330 · [0.5, 0.48]<br>**60 RĂNG** · răng thay liên tục · R/330 · [0.52, 0.5] | Vật chứng số hai năm 2024: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng há to miệng khoe hàng 60 chiếc răng cưa cong vút xếp đều như hàng lưỡi dao rọc giấy sắc bén. |
| b02 | 00:14.0–00:20.2 (6.2s) | L16 | Các bạn có thấy đường viền màu cam rực sáng lấp lánh chạy dọc theo đỉnh và cạnh răng cưa kia không? |  | Phóng đại một chiếc răng cưa của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng ở GIỮA khung: đường viền bên ngoài rực sáng màu cam rỉ sắt óng ánh bên cạnh thỏi nam châm thí nghiệm. |
| b03 | 00:20.2–00:30.7 (10.5s) | L17 | Không phải nó ăn nghệ hay uống trà sữa dính màu đâu nhé quý vị! Bằng kính hiển vi điện tử cực mạnh, các nhà khoa học phát hiện ra một lớp áo giáp bằng SẮT nguyên chất đậm đặc được tráng phủ lên ngay phần rìa cắt của men răng! |  | Cảnh hài hước ở TRÁI là ly trà sữa màu cam và củ nghệ tươi bị gạch chéo đỏ X; ở PHẢI là ống kính hiển vi điện tử soi thấy các hạt tinh thể SẮT bám chặt cạnh răng. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này. |
| b04 | 00:30.7–00:38.4 (7.7s) | L18 | Lớp sắt màu cam tự nhiên ấy gia cố cho những chiếc răng sắc như lưỡi cưa không bao giờ bị mài mòn hay sứt mẻ khi rạch qua lớp da dày của trâu rừng hay hươu nai! |  | Thí nghiệm so sánh độ bền: lưỡi dao thông thường mẻ cạnh trên da trâu rừng, còn răng bọc sắt cam của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng vẫn sắc bén nguyên vẹn. |
| b05 | 00:38.4–00:46.0 (7.6s) | L19 | Không dừng lại ở hàm răng bọc sắt, dưới lớp da sần sùi của Bị Cáo Rồng Đảo Hoang còn được may kín hàng ngàn mảnh xương nhỏ li ti gọi là giáp xương dưới da |  | Sơ đồ giải phẫu lớp da của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng: dưới lớp vảy sần là hàng ngàn mảnh xương đan xen thành tấm áo giáp xích lưới trung cổ màu vàng đồng lấp lánh. |
| b06 | 00:46.0–00:54.2 (8.2s) | L19 | đan chặt như áo giáp lưới thời trung cổ! Chính bộ áo giáp xích tự nhiên đó giúp các anh Rồng trưởng thành khi đụng độ nhau vẫn bình an vô sự trước những nhát táp trời giáng từ đồng loại. |  | Sơ đồ giải phẫu lớp da của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng: dưới lớp vảy sần là hàng ngàn mảnh xương đan xen thành tấm áo giáp xích lưới trung cổ màu vàng đồng lấp lánh. |
| b07 | 00:54.2–01:01.3 (7.1s) | L20 | Hơn nữa, những chiếc răng sắc lẹm ấy còn hoạt động theo cơ chế thay thế vô hạn suốt cả cuộc đời! Mỗi chiếc răng cưa dài gần 2cm thường | **DÀI 2CM** · răng mới thay liên tục · L/330 · [0.5, 0.5] | Mặt cắt nướu răng của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng: mỗi chiếc răng cưa 2cm có sẵn hàng ngũ răng mới dự bị chồi lên từ bên dưới thay thế chỉ trong vài tuần. |
| b08 | 01:01.3–01:09.1 (7.8s) | L20 | xuyên bị sứt hoặc gãy khi giằng co với trâu rừng nặng nửa tấn, nhưng ngay bên dưới nướu luôn có sẵn hàng ngũ răng mới dự bị chồi lên lấp chỗ trống chỉ trong vài tuần lễ! |  | Mặt cắt nướu răng của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng: mỗi chiếc răng cưa 2cm có sẵn hàng ngũ răng mới dự bị chồi lên từ bên dưới thay thế chỉ trong vài tuần. |
| b09 | 01:09.1–01:16.5 (7.3s) | L21 | Chưa hết đâu hội đồng xét xử ơi: chiếc đuôi dài bằng nửa thân hình của Bị Cáo Rồng Đảo Hoang thực chất là một thanh roi thép khổng lồ! |  | chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng vung chiếc đuôi thép khổng lồ dài bằng nửa thân quất ngang làm chú hươu hoạt hình trượt chân ngã lăn giữa bãi cát. |
| b10 | 01:16.5–01:24.1 (7.6s) | L21 | Chỉ một cú quất đuôi ngang hông có thể quật ngã cả một chú hươu trưởng thành trước khi hàm răng phủ sắt lao tới kết thúc cuộc truy đuổi chớp nhoáng! |  | chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng vung chiếc đuôi thép khổng lồ dài bằng nửa thân quất ngang làm chú hươu hoạt hình trượt chân ngã lăn giữa bãi cát. |
| b11 | 01:24.1–01:35.9 (11.8s) | L22 | Các chuyên gia cổ sinh còn phát hiện cấu trúc men răng phủ sắt này rất giống với răng của một số loài khủng long ăn thịt thời xưa, biến Bị Cáo Rồng Đảo Hoang thành hóa thạch sống hiếm hoi còn lưu giữ công nghệ vũ khí cổ đại. Không dừng lại ở đó, |  | Hóa thạch khủng long ăn thịt đứng song hành cùng chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng để đối chiếu lớp viền men răng phủ sắt cam qua hàng triệu năm. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này. |
| b12 | 01:35.9–01:45.6 (9.7s) | L23 | chiếc lưỡi vàng chẻ đôi dài tới 30cm liên tục quét phân tử mùi trong không khí rồi đưa lên cơ quan giác quan trên vòm miệng, hoạt động hệt một chiếc la bàn lập thể chỉ rõ con mồi rẽ trái hay rẽ phải! |  | Sơ đồ la bàn hai kênh màu cam: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng thè chiếc lưỡi chẻ đôi chỉ hướng rẽ trái và rẽ phải chính xác trên không trung. |

### scene04 · VỤ ÁN FLORA SINH SẢN VÔ TÍNH 2006 · 103.6s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:12.3 (12.3s) | L24 | Chuẩn bị tinh thần đón nghe vật chứng số ba kỳ bí nhất hồ sơ vụ án năm 2006 tại vườn thú Chester nước Anh! Nàng rồng cái mang tên Flora sống cô đơn một mình trong chuồng kính suốt 2 năm trời không hề tiếp xúc với bất kỳ con đực nào. |  | Hồ sơ bí ẩn năm 2006 tại sở thú Chester nước Anh: cô rồng cái chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng đội vương miện công chúa ngồi một mình đọc sách suốt 2 năm trong ngôi nhà kính yên tĩnh. |
| b02 | 00:12.3–00:19.6 (7.3s) | L25 | Thế nhưng một buổi sáng đẹp trời, nhân viên sở thú bỗng tá hỏa phát hiện nàng ta đẻ ra hẳn... 25 quả trứng thụ tinh khỏe mạnh! | **25 TRỨNG** · tự đẻ không cần chồng · R/340 · [0.55, 0.58] | Nhân viên sở thú mặc đồng phục xanh rơi cả xô thức ăn xuống sàn khi nhìn thấy trong ổ của cô rồng cô đơn xuất hiện hẳn 25 quả trứng trắng tròn. |
| b03 | 00:19.6–00:28.0 (8.4s) | L26 | Khoan đã cô trợ lý phòng xét nghiệm ơi, chẳng lẽ có anh rồng hàng xóm nào đào đường hầm chui sang hẹn hò bí mật lúc nửa đêm à? Xét nghiệm ADN khẳng |  | BÊN TRÁI là cô trợ lý phòng xét nghiệm ADN cầm ống nghiệm phát sáng màu xanh giơ ảnh chụp ADN; BÊN PHẢI là hình tưởng tượng hài hước một anh rồng đội mũ trộm đào đường hầm nhưng bị gạch chéo đỏ X. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này. |
| b04 | 00:28.0–00:37.2 (9.2s) | L27 | định 100% KHÔNG hề có anh rồng hàng xóm nào bén mảng tới hết! Đó là phép màu sinh học gọi là trinh sản — khả năng tự nhân bản trứng không cần tinh trùng của con đực! | **100% ĐỰC** · trinh sản nở toàn đực · L/330 · [0.55, 0.5] | Phòng thí nghiệm di truyền hài hước: chiếc máy xét nghiệm ADN hiện kết quả 100% tự nhân bản không cần tinh trùng, và tất cả 25 chú rồng con nở ra đều đội mũ con trai màu xanh dương. |
| b05 | 00:37.2–00:46.6 (9.5s) | L27 | Và điều thú vị hơn cả là do cấu trúc nhiễm sắc thể ngược hoàn toàn với loài người, toàn bộ đàn con sinh ra từ những quả trứng tự thụ tinh ấy đều là... CON ĐỰC 100%! |  | Phòng thí nghiệm di truyền hài hước: chiếc máy xét nghiệm ADN hiện kết quả 100% tự nhân bản không cần tinh trùng, và tất cả 25 chú rồng con nở ra đều đội mũ con trai màu xanh dương. |
| b06 | 00:46.6–00:59.3 (12.7s) | L28 | Nghĩa là nếu một cô rồng cái bị trôi dạt ra một hòn đảo hoang vắng tanh chỉ có một mình, cô ta chỉ cần tự đẻ ra một lứa con trai khỏe mạnh, đợi chúng lớn lên là có ngay cả một vương quốc rồng mới mà chẳng cần trông chờ vào ai! |  | Cô rồng chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng đội vương miện công chúa đứng trên hòn đảo hoang dựng nên cả vương quốc rồng con khỏe mạnh không cần ai giúp. |
| b07 | 00:59.3–01:05.0 (5.7s) | L29 | Thử tưởng tượng cảnh mấy anh rồng đực trên đảo nghe tin này xong chắc buồn hiu vì mất giá trị quá trời luôn! |  | BÊN TRÁI là cụ già thám hiểm râu trắng cầm đèn pin soi ổ trứng trên đảo cười hóm hỉnh; BÊN PHẢI hai anh rồng đực ngồi thẫn thờ trên mỏm đá nhìn tấm biển mất giá trị vì chị em tự đẻ được. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này. |
| b08 | 01:05.0–01:18.9 (13.9s) | L30 | Nhưng đừng vội nghĩ những bà mẹ Rồng Komodo này lạnh lùng vô cảm nhé hội đồng xét xử! Khi chuẩn bị đẻ trứng, cô rồng mẹ cực kỳ mưu trí đào tới vài chiếc hố giả xung quanh để đánh lừa kẻ săn trộm, rồi lặng lẽ nằm canh gác ngay trước cửa hang thật suốt nhiều tuần lễ không rời nửa bước! |  | Cô rồng mẹ chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng thông minh đào sẵn nhiều hố cát giả xung quanh để đánh lạc hướng chú sóc hoạt hình tinh nghịch trứng trong khi canh giữ cửa hang thật. |
| b09 | 01:18.9–01:26.2 (7.3s) | L31 | Chính nhờ bản năng bảo vệ con chu đáo như thế mà loài bò sát cổ đại này đã giữ vững ngai vàng nơi quần đảo khắc nghiệt qua bao biến cố thiên nhiên! |  | Hình ảnh ấm áp của cô rồng mẹ chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng đứng canh trước cửa hang cát bảo vệ ổ trứng suốt nhiều tuần. |
| b10 | 01:26.2–01:34.6 (8.4s) | L32 | Chưa dừng lại ở đó, mắt của Bị Cáo Rồng Đảo Hoang có khả năng nhìn cực kỳ sắc nét vào ban ngày tới khoảng cách 300m, dù thị lực ban đêm hơi kém một chút vì cấu tạo võng mạc chủ yếu | **TẦM 300M** · nhìn rõ ban ngày · R/330 · [0.6, 0.45] | Mắt kính phóng đại ngày đêm trên nền hồ sơ: ban ngày chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng nhìn rõ tới 300m, kết hợp đôi tai và lưỡi chẻ đôi lập thể. |
| b11 | 01:34.6–01:43.6 (9.0s) | L32 | là tế bào nón. Đổi lại, cặp tai của nó dù nghe hẹp hơn con người nhưng chiếc lưỡi vàng chẻ đôi lại bù đắp hoàn hảo bằng bản đồ mùi hương lập thể siêu đẳng trong không gian 3D! |  | Mắt kính phóng đại ngày đêm trên nền hồ sơ: ban ngày chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng nhìn rõ tới 300m, kết hợp đôi tai và lưỡi chẻ đôi lập thể. |

### scene05 · CHẠY 20KM/H VÀ TRÈO CÂY KHI NHỎ · 116.4s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:12.5 (12.5s) | L33 | Nhìn dáng đi lắc lư chậm rãi trên bãi cát tưởng Bị Cáo Rồng Đảo Hoang lù đù lắm hả quý vị? Khi tăng tốc săn mồi cự ly ngắn, cỗ xe tăng nặng 90kg này có thể lao vút đi với vận tốc 20km/h — ngang tốc độ chạy bộ của một người bình thường! | **20 KM/H** · bứt tốc ngang người · L/330 · [0.5, 0.48] | Trên bãi cát đảo núi lửa: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng đeo giày chạy bộ thể thao bứt tốc vọt lên phía trước khiến đồng hồ bắn tốc độ bên cạnh báo 20km/h. |
| b02 | 00:12.5–00:21.0 (8.5s) | L34 | Thậm chí lúc mới nở còn nhỏ nhẹ, mấy chú rồng con còn khéo léo trèo tót lên ngọn cây cao để trốn... chính ông bố bà mẹ háu ăn ở dưới mặt đất! Và đây là năng lực ăn uống |  | Cảnh hài hước trên ngọn cây: đàn rồng Komodo con đeo ba lô bé tí leo tót lên cành cây cao tít để trốn anh rồng bố bụng đói đứng nhìn dưới gốc cây. |
| b03 | 00:21.0–00:30.2 (9.2s) | L34 | gây choáng váng phòng xét nghiệm dinh dưỡng: nhờ khớp sọ dẻo dai giãn mở cực đại cùng chiếc dạ dày co giãn thần kỳ, Bị Cáo Rồng Đảo Hoang có thể chén sạch lượng thức ăn nặng |  | Cảnh hài hước trên ngọn cây: đàn rồng Komodo con đeo ba lô bé tí leo tót lên cành cây cao tít để trốn anh rồng bố bụng đói đứng nhìn dưới gốc cây. |
| b04 | 00:30.2–00:33.9 (3.6s) | L35 | bằng 80% trọng lượng cơ thể mình chỉ trong đúng một bữa tiệc! | **ĂN 80%** · bằng 80% cơ thể · R/340 · [0.5, 0.52] | Bàn cân tiêu hóa kỳ dị ở GIỮA: chiếc dạ dày co giãn thần kỳ của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng chứa gọn phần thức ăn lớn bằng 80% cơ thể giống người ăn hết 48kg trong một bữa rồi nằm phơi nắng cả tháng. |
| b05 | 00:33.9–00:46.6 (12.8s) | L36 | Tức là giống như một người nặng 60kg ngồi vào bàn ăn hết sạch 48kg thịt trong một buổi trưa vậy! Sau bữa no nê kỷ lục đó, ngài chỉ việc nằm phơi nắng tiêu hóa dần và sống khỏe cả tháng mà không cần ăn thêm miếng nào! |  | So sánh hài hước: một chú nhân vật hoạt hình 60kg ngồi trước núi thịt 48kg khổng lồ to ngang người thật rồi lăn ra ngủ kỹ tiêu hóa. |
| b06 | 00:46.6–01:00.7 (14.1s) | L37 | Thậm chí nếu lỡ ăn quá tham lam mà thấy kẻ săn mồi khác tiến lại gần khiến bụng nặng nề khó chạy thoát, Bị Cáo Rồng Đảo Hoang sẵn sàng kích hoạt nút... xả tải khẩn cấp ngay lập tức! Nó nôn phốc toàn bộ khối thức ăn vừa nuốt ra ngoài để nhẹ cân trở lại rồi co 4 chân chạy vọt đi như gió! |  | Cảnh hài hước: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng vội vã bấm nút xả tải khẩn cấp trên bụng để nhẹ cân lại rồi co 4 chân chạy vọt đi như gió trước đối thủ. |
| b07 | 01:00.7–01:08.6 (7.9s) | L38 | Và bạn có thắc mắc vì sao những chú rồng ở đảo này lại có thể định cư khắp 4-5 hòn đảo núi lửa khác nhau của Indonesia không? Vì chúng là những tay bơi lội cừ khôi |  | Bản đồ quần đảo Indonesia: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng đeo kính bơi rẽ sóng nước xoáy bơi khỏe khoắn từ đảo núi lửa này sang đảo núi lửa kia. |
| b08 | 01:08.6–01:16.9 (8.3s) | L38 | bất ngờ đấy! Dù dáng vẻ nặng nề như khủng long mini, Bị Cáo Rồng Đảo Hoang vẫn có thể bơi vượt eo biển sóng dữ hàng trăm mét từ đảo này sang đảo khác để tìm vùng đất săn mồi mới! |  | Bản đồ quần đảo Indonesia: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng đeo kính bơi rẽ sóng nước xoáy bơi khỏe khoắn từ đảo núi lửa này sang đảo núi lửa kia. |
| b09 | 01:16.9–01:23.7 (6.8s) | L39 | Điểm kỳ dị cuối cùng trong hồ sơ giải phẫu sinh học: sau khi ăn xong cả bộ xương lợn rừng, dạ dày của rồng Komodo tiết axit mạnh phân giải hết |  | Phòng xét nghiệm dạ dày: chiếc dạ dày phát sáng của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng nén phần lông và sừng khó tiêu thành một viên tròn gọn gàng như chú cú mèo. |
| b10 | 01:23.7–01:31.2 (7.4s) | L39 | thịt và xương, còn những thứ siêu khó tiêu như lông và sừng sẽ được nén thành một cục tròn gọi là viên dạ dày rồi khạc gọn gàng ra ngoài giống hệt loài cú mèo vậy! |  | Phòng xét nghiệm dạ dày: chiếc dạ dày phát sáng của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng nén phần lông và sừng khó tiêu thành một viên tròn gọn gàng như chú cú mèo. |
| b11 | 01:31.2–01:44.5 (13.3s) | L40 | Ngoài ra, tuổi thọ của Bị Cáo Rồng Đảo Hoang ngoài tự nhiên có thể kéo dài từ 30-50 năm! Do là loài bò sát máu lạnh, mỗi sáng ngài đều phải nằm phơi nắng trên triền đá núi lửa suốt nhiều giờ để nạp đủ nhiệt độ khởi động cơ bắp trước khi tuần tra lãnh thổ. | **30-50 NĂM** · tuổi thọ tự nhiên · L/330 · [0.5, 0.5] | Tấm lịch mừng 30-50 năm: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng đeo kính râm nằm phơi nắng trên tảng đá núi lửa ấm áp để nạp pin sưởi nóng cơ bắp. |
| b12 | 01:44.5–01:56.4 (11.9s) | L41 | Thú vị nhất là khứu giác từ xa vượt trội: nhờ chiếc mũi kết hợp lưỡi chẻ đôi siêu nhạy, chỉ cần gió biển thổi qua là ngài đánh hơi ngay được mùi thịt tươi ở tận khoảng cách gần 11km xuyên qua các hẻm núi đảo hoang! |  | Luồng gió biển thổi qua hẻm núi đưa mùi hương cam rực tới mũi của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng ở khoảng cách xa tới 11km. |

### scene06 · ĐỔI VAI BÀO CHỮA & BÓNG ĐEN TẬP 55 · 64.1s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:10.1 (10.1s) | L42 | Từ vị trí công tố viên, giờ tôi xin phép đổi sang mặc chiếc áo choàng luật sư bào chữa để tuyên bố kết luận cuối cùng: Bị Cáo Rồng Đảo Hoang hoàn toàn VÔ TỘI trong vụ án nước dãi bẩn kéo dài 30 năm! |  | Khoảnh khắc minh oan trước tòa: luật sư bào chữa giơ chiếc dấu mộc xanh lá 'VÔ TỘI' đóng rầm lên cuốn hồ sơ vụ án 30 năm của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng đang mỉm cười rạng rỡ. |
| b02 | 00:10.1–00:19.3 (9.2s) | L43 | Nó là một bậc thầy tiến hóa sở hữu hàm răng bọc sắt, tuyến nọc độc tinh vi, bộ giáp xích tự nhiên và khả năng sinh tồn nơi đảo hoang khắc nghiệt suốt hàng triệu năm! Mời quý vị |  | Bức chân dung tôn vinh chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng tỏa hào quang giữa bốn huy hiệu biểu tượng: tuyến nọc độc, răng tráng sắt màu cam, áo giáp xích và 25 quả trứng kỳ tích. |
| b03 | 00:19.3–00:29.0 (9.7s) | L43 | bình luận xem bằng chứng nào hôm nay thuyết phục bạn nhất: tuyến nọc độc năm 2009, răng bọc sắt năm 2024, hay kỳ tích tự sinh con năm 2006? |  | Bức chân dung tôn vinh chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng tỏa hào quang giữa bốn huy hiệu biểu tượng: tuyến nọc độc, răng tráng sắt màu cam, áo giáp xích và 25 quả trứng kỳ tích. |
| b04 | 00:29.0–00:35.8 (6.7s) | L44 | Khoan đã, trước khi rời khỏi phòng xử án, phòng thí nghiệm pháp y cổ sinh vật học vừa gửi gấp một chiếc hóa thạch răng khổng lồ to bằng cả bàn |  | Cảnh teaser Tập 55 cực kỳ bí ẩn: trên bàn thí nghiệm hóa thạch hiện lên chiếc RĂNG CÁ MẬP HÓA THẠCH khổng lồ to bằng cả bàn tay người, phía sau là BÓNG ĐEN dài 18m nặng 50 tấn lướt giữa biển cổ đại kèm dấu hỏi chấm vàng. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này. |
| b05 | 00:35.8–00:43.8 (8.0s) | L44 | tay người lớn! Bị cáo của tập 55 là một BÓNG ĐEN TIỀN SỬ dài gần 18m nặng tới 50 tấn từng tung hoành đại dương hàng triệu năm trước! |  | Cảnh teaser Tập 55 cực kỳ bí ẩn: trên bàn thí nghiệm hóa thạch hiện lên chiếc RĂNG CÁ MẬP HÓA THẠCH khổng lồ to bằng cả bàn tay người, phía sau là BÓNG ĐEN dài 18m nặng 50 tấn lướt giữa biển cổ đại kèm dấu hỏi chấm vàng. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này. |
| b06 | 00:43.8–00:53.7 (9.9s) | L45 | Thế nhưng nghiên cứu chấn động năm 2023 lại chứng minh con quái thú máu lạnh tưởng như bất tử ấy thực ra lại có thân nhiệt ẤM hơn nước biển... và kẻ bị tình nghi góp phần đẩy |  | Cảnh teaser Tập 55: bên trong BÓNG ĐEN KHỔNG LỒ 18m hiện lên chiếc nhiệt kế nóng màu đỏ chứng minh thân nhiệt ẤM hơn nước biển, đối diện một bóng đen cá mập nhỏ hơn bí ẩn 3,6 triệu năm trước kèm dấu hỏi lớn. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này. |
| b07 | 00:53.7–01:04.1 (10.4s) | L45 | nó vào chỗ tuyệt chủng 3,6 triệu năm trước lại chính là tổ tiên của một kẻ săn mồi nhỏ bé hơn ngày nay! Bạn đoán xem sát thủ đại dương cổ đại bí ẩn ấy là ai? Hãy viết tên dự đoán vào bình luận ngay nhé! |  | Cảnh teaser Tập 55: bên trong BÓNG ĐEN KHỔNG LỒ 18m hiện lên chiếc nhiệt kế nóng màu đỏ chứng minh thân nhiệt ẤM hơn nước biển, đối diện một bóng đen cá mập nhỏ hơn bí ẩn 3,6 triệu năm trước kèm dấu hỏi lớn. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này. |

## 5. Phân cảnh Shorts — từng beat

Banner: **OAN ÁN NƯỚC DÃI 30 NĂM / NỌC ĐỘC VÀ RĂNG BỌC SẮT?!** · giọng 37.4s + đệm 1.5s

| Beat | Bắt đầu | Ảnh | Lời thoại | Sticker |
|---|---|---|---|---|
| s01 | 00:00.0 | S01 | Suốt 30 năm qua, cả thế giới đều đổ oan cho Rồng Komodo tội ở bẩn | **30 NĂM OAN** · giả thuyết sai lầm · L/580 · [0.5, 0.5] |
| s02 | 00:03.9 | S01b | dùng nước dãi đầy vi khuẩn để hạ gục con mồi! Nhưng phiên tòa khoa học mới nhất đã minh oan hoàn toàn |  |
| s03 | 00:08.3 | S02 | cho loài thằn lằn lớn nhất hành tinh dài 3m này! Năm 2009, | **DÀI 3 MÉT** · thằn lằn lớn nhất · R/580 · [0.5, 0.5] |
| s04 | 00:12.3 | S03 | máy chụp MRI đã phanh phui thủ phạm thật sự nằm dưới hàm dưới của nó: hai tuyến NỌC ĐỘC tinh vi làm tụt huyết | **NỌC 2009** · tuyến nọc thật sự · L/600 · [0.5, 0.5] |
| s05 | 00:17.8 | S04 | áp và chống đông máu cực mạnh! Chưa |  |
| s06 | 00:19.5 | S05 | hết, năm 2024 các nhà khoa học còn phát hiện 60 chiếc | **RĂNG SẮT** · 60 răng cưa tráng sắt · R/600 · [0.5, 0.52] |
| s07 | 00:23.7 | S05b | răng cưa của Rồng Komodo được tráng hẳn một lớp SẮT màu cam siêu cứng để không bao giờ bị cùn! |  |
| s08 | 00:28.1 | S06 | Thậm chí cô rồng cái sống cô đơn một mình còn tự đẻ ra 25 quả | **25 TRỨNG** · tự sinh không cần đực · L/620 · [0.5, 0.55] |
| s09 | 00:31.5 | S07 | trứng nở thành đàn con đực mà chẳng cần gặp bạn đời nào hết! |  |
| s10 | 00:34.1 | S08 | Đúng là quái thú tiến hóa đỉnh cao chứ chẳng hề ở bẩn chút nào đâu! |  |

## 6. Prompt Gemini đầy đủ (nguyên văn đã gửi)

<details><summary>L01</summary>

```text
HÌNH L01 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Gõ búa khai mạc phiên tòa đặc biệt hôm nay tại hòn đảo núi lửa Indonesia đầy sương mù! Xin mời mọi người giữ trật tự trong phòng xử án khi nhân vật bị truy tố nặng nhất ngày hôm nay đang lừng lững bước lên vành móng ngựa!". Bố cục: Phòng xử án dã chiến dựng trên bãi cát đảo núi lửa sương mù Indonesia: ngài thẩm phán rùa biển già đeo kính tròn và tóc giả trắng cầm búa tòa án gỗ giơ cao chiếc búa gỗ gõ mạnh lên bàn cân công lý màu vàng đồng. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này.
```
</details>

<details><summary>L02</summary>

```text
HÌNH L02 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đây không phải tên trộm vặt ngoài chợ, cũng chẳng phải con thú cưng đi lạc, mà là loài thằn lằn lớn nhất còn sống trên Trái Đất! Kính thưa hội đồng xét xử, xin trân trọng điểm mặt Bị Cáo Rồng Đảo Hoang: chiều dài lên tới". Bố cục: Chia khung so sánh kích thước: TRÁI là chú thằn lằn nhỏ xíu trên lá cây bị gạch dấu X; PHẢI là bục vành móng ngựa khổng lồ chuẩn bị đón loài thằn lằn lớn nhất Trái Đất.
```
</details>

<details><summary>L03</summary>

```text
HÌNH L03 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "3m, cân nặng trung bình khoảng 70-90kg, thậm chí cá thể khổng lồ kỷ lục đạt hơn 150kg!". Bố cục: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng lừng lững bước lên vành móng ngựa cạnh thước đo chiều dài 3m và bàn cân chỉ số 90kg đến kỷ lục 150kg.
```
</details>

<details><summary>L04</summary>

```text
HÌNH L04 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Với chiếc lưỡi vàng chẻ đôi liên tục thò ra thụt vào như cái ăng-ten sinh học, bị cáo có thể đánh hơi thấy mùi thức ăn theo chiều gió từ khoảng cách xa tới 11km! Bị cáo". Bố cục: Ở GIỮA chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng thè chiếc lưỡi vàng chẻ đôi rung rung như chiếc ăng-ten radar dò theo luồng sóng mùi hương màu cam bay dọc từ khoảng cách xa tới 11km.
```
</details>

<details><summary>L05</summary>

```text
HÌNH L05 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Rồng Komodo, đứng nghiêm lên! Suốt 30 năm qua ngươi bị kết tội là kẻ ở bẩn nhất hành tinh dùng nước dãi đầy vi khuẩn hại mồi, ngươi nhận tội không?". Bố cục: BÊN TRÁI ngài thẩm phán rùa biển già đeo kính tròn và tóc giả trắng cầm búa tòa án gỗ chỉ búa tòa án vào tờ lệnh truy tố viết 30 năm tội ở bẩn; BÊN PHẢI chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng giơ tay chắp trước ngực lắc đầu oan ức.
```
</details>

<details><summary>L06</summary>

```text
HÌNH L06 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã thưa ngài thẩm phán kính mến! Trước khi ký án phạt 'bệnh răng miệng nặng nhất thế giới' cho Bị Cáo Rồng Đảo Hoang, tôi xin phép đóng vai công tố viên kiêm kiểm sát điều tra để lật lại toàn bộ tập hồ sơ oan sai kéo dài suốt ba thập kỷ này! Vì bằng chứng mới nhất trong phòng thí nghiệm sẽ khiến cả hội đồng xét xử phải giật mình đánh rơi chiếc búa tòa xuống bàn đấy!". Bố cục: Ở GIỮA công tố viên hoạt hình đeo kính chạy tới giơ cao tập hồ sơ pháp y niêm phong vàng-đen chặn tay thẩm phán chuẩn bị đóng dấu án phạt.
```
</details>

<details><summary>L07</summary>

```text
HÌNH L07 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mời cả tòa quan sát vật chứng số một từng xuất hiện nhan nhản trong suốt 30 năm sách vở khoa học cũ!". Bố cục: Vật chứng số một đặt trên bàn tòa: cuốn sách khoa học cũ bám bụi thời gian suốt 30 năm vẽ hình minh họa vi khuẩn màu xanh nhạt bao quanh miệng một con thằn lằn. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này.
```
</details>

<details><summary>L08</summary>

```text
HÌNH L08 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngày xưa, các nhà thám hiểm thấy hễ con nai nào bị Bị Cáo Rồng Đảo Hoang cắn trúng một nhát rồi trốn thoát, vài ngày sau nó cũng ngã quỵ ngoài đầm nước. Thế là mọi người vội vàng kết luận chắc nịch: chắc chắn tại ông Rồng này lười đánh răng nên nước dãi chứa đầy vi khuẩn thối rữa gây nhiễm trùng! Cú bẻ lái lịch sử nổ ra vào". Bố cục: Cảnh tái hiện giả thuyết cũ: bên TRÁI là chú nai hoạt hình bị trầy nhẹ chân rồi chạy đi; bên PHẢI hình ảnh phóng đại bàn chải đánh răng khổng lồ gạch chéo đỏ kiểu ở bẩn.
```
</details>

<details><summary>L09</summary>

```text
HÌNH L09 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "năm 2009! Giáo sư độc chất học Bryan Fry đã đưa đầu một chú rồng Komodo vào máy chụp cộng hưởng từ MRI hiện đại và lập tức phát hiện ra". Bố cục: Cú bẻ lái năm 2009: trong bệnh viện công nghệ cao, giáo sư Bryan Fry đưa đầu mô hình chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng vào máy chụp cộng hưởng từ MRI màu xanh cyan.
```
</details>

<details><summary>L10</summary>

```text
HÌNH L10 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "hai tuyến NỌC ĐỘC phức hợp cực kỳ tinh vi nằm ngay dưới hàm dưới! Thì ra miệng của Bị Cáo Rồng Đảo Hoang sạch sẽ chẳng kém gì các loài thú ăn thịt bình thường khác cả!". Bố cục: Ảnh chụp MRI cắt lớp hộp sọ ở GIỮA làm lộ rõ hai túi tuyến NỌC ĐỘC phát sáng màu xanh lục bảo nằm gọn dưới xương hàm dưới của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng.
```
</details>

<details><summary>L11</summary>

```text
HÌNH L11 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trời ơi, thế ra suốt 30 năm qua cả thế giới đều đổ oan cho anh Rồng tội lười đánh răng súc miệng hả công tố viên? Chính xác hoàn toàn luôn đấy nhân chứng ngơ ngác ơi!". Bố cục: BÊN TRÁI là chú nhân vật hoạt hình ngơ ngác đội nón bảo hộ soi kính lúp hỏi giơ bàn chải đánh răng to tướng ngỡ ngàng; BÊN PHẢI là chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng nhăn răng cười hớn hở vì được minh oan sạch miệng. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này.
```
</details>

<details><summary>L12</summary>

```text
HÌNH L12 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Con nai bị nhiễm trùng thực ra là vì khi bị hoảng loạn, nó chạy xuống vùng ao tù nước đọng đầy bùn phân trâu để làm mát vết thương đang chảy!". Bố cục: Giải thích khoa học hiện trường: TRÁI chú nai đứng ngâm chân vào vũng nước bùn tù đọng có vi khuẩn ao; PHẢI sơ đồ nọc độc của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng làm kim đồng hồ huyết áp tụt dốc mạnh.
```
</details>

<details><summary>L13</summary>

```text
HÌNH L13 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Còn vũ khí thực sự do Bị Cáo Rồng Đảo Hoang tiêm vào ngay lúc cắn là hỗn hợp nọc độc làm tụt huyết áp đột ngột và ngăn hoàn toàn quá trình đông nước màu, khiến con mồi choáng váng suy sụp nhanh chóng thay vì phải chờ vi khuẩn phát tác sau nhiều ngày!". Bố cục: Biểu đồ đồng hồ huyết áp tụt mạnh cùng các biểu tượng giọt nọc chống đông màu xanh lục bảo chảy ra từ hàm dưới chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng.
```
</details>

<details><summary>L14</summary>

```text
HÌNH L14 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hơn thế nữa, lực cắn của Bị Cáo Rồng Đảo Hoang thực ra khá nhẹ nếu đem so với Cá Sấu Nước Mặn ở Tập 52, nhưng hộp sọ của nó được thiết kế tối ưu cho những cú giật kéo ngược ra sau! Cặp răng cưa kết hợp cùng động tác giật đầu mạnh tạo ra những vết rách sâu hoắm giúp nọc độc chảy ồ ạt vào mạch nước màu con mồi chỉ trong tích tắc!". Bố cục: So sánh lực giật hộp sọ: cặp hàm chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng kéo ngược ra sau kết hợp hàm răng cưa giúp nọc độc thấm nhanh qua vết rách.
```
</details>

<details><summary>L15</summary>

```text
HÌNH L15 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mời hội đồng xét xử kiểm tra tiếp vật chứng số hai vừa được giới giải phẫu học công bố gây rúng động vào năm 2024! Hãy bảo Bị Cáo Rồng Đảo Hoang há to miệng ra để soi cận cảnh 60 chiếc răng cưa cong vút sắc lẹm như dao bầu của nó!". Bố cục: Vật chứng số hai năm 2024: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng há to miệng khoe hàng 60 chiếc răng cưa cong vút xếp đều như hàng lưỡi dao rọc giấy sắc bén.
```
</details>

<details><summary>L16</summary>

```text
HÌNH L16 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các bạn có thấy đường viền màu cam rực sáng lấp lánh chạy dọc theo đỉnh và cạnh răng cưa kia không?". Bố cục: Phóng đại một chiếc răng cưa của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng ở GIỮA khung: đường viền bên ngoài rực sáng màu cam rỉ sắt óng ánh bên cạnh thỏi nam châm thí nghiệm.
```
</details>

<details><summary>L17</summary>

```text
HÌNH L17 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không phải nó ăn nghệ hay uống trà sữa dính màu đâu nhé quý vị! Bằng kính hiển vi điện tử cực mạnh, các nhà khoa học phát hiện ra một lớp áo giáp bằng SẮT nguyên chất đậm đặc được tráng phủ lên ngay phần rìa cắt của men răng!". Bố cục: Cảnh hài hước ở TRÁI là ly trà sữa màu cam và củ nghệ tươi bị gạch chéo đỏ X; ở PHẢI là ống kính hiển vi điện tử soi thấy các hạt tinh thể SẮT bám chặt cạnh răng. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này.
```
</details>

<details><summary>L18</summary>

```text
HÌNH L18 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Lớp sắt màu cam tự nhiên ấy gia cố cho những chiếc răng sắc như lưỡi cưa không bao giờ bị mài mòn hay sứt mẻ khi rạch qua lớp da dày của trâu rừng hay hươu nai!". Bố cục: Thí nghiệm so sánh độ bền: lưỡi dao thông thường mẻ cạnh trên da trâu rừng, còn răng bọc sắt cam của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng vẫn sắc bén nguyên vẹn.
```
</details>

<details><summary>L19</summary>

```text
HÌNH L19 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không dừng lại ở hàm răng bọc sắt, dưới lớp da sần sùi của Bị Cáo Rồng Đảo Hoang còn được may kín hàng ngàn mảnh xương nhỏ li ti gọi là giáp xương dưới da đan chặt như áo giáp lưới thời trung cổ! Chính bộ áo giáp xích tự nhiên đó giúp các anh Rồng trưởng thành khi đụng độ nhau vẫn bình an vô sự trước những nhát táp trời giáng từ đồng loại.". Bố cục: Sơ đồ giải phẫu lớp da của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng: dưới lớp vảy sần là hàng ngàn mảnh xương đan xen thành tấm áo giáp xích lưới trung cổ màu vàng đồng lấp lánh.
```
</details>

<details><summary>L20</summary>

```text
HÌNH L20 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hơn nữa, những chiếc răng sắc lẹm ấy còn hoạt động theo cơ chế thay thế vô hạn suốt cả cuộc đời! Mỗi chiếc răng cưa dài gần 2cm thường xuyên bị sứt hoặc gãy khi giằng co với trâu rừng nặng nửa tấn, nhưng ngay bên dưới nướu luôn có sẵn hàng ngũ răng mới dự bị chồi lên lấp chỗ trống chỉ trong vài tuần lễ!". Bố cục: Mặt cắt nướu răng của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng: mỗi chiếc răng cưa 2cm có sẵn hàng ngũ răng mới dự bị chồi lên từ bên dưới thay thế chỉ trong vài tuần.
```
</details>

<details><summary>L21</summary>

```text
HÌNH L21 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa hết đâu hội đồng xét xử ơi: chiếc đuôi dài bằng nửa thân hình của Bị Cáo Rồng Đảo Hoang thực chất là một thanh roi thép khổng lồ! Chỉ một cú quất đuôi ngang hông có thể quật ngã cả một chú hươu trưởng thành trước khi hàm răng phủ sắt lao tới kết thúc cuộc truy đuổi chớp nhoáng!". Bố cục: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng vung chiếc đuôi thép khổng lồ dài bằng nửa thân quất ngang làm chú hươu hoạt hình trượt chân ngã lăn giữa bãi cát.
```
</details>

<details><summary>L22</summary>

```text
HÌNH L22 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các chuyên gia cổ sinh còn phát hiện cấu trúc men răng phủ sắt này rất giống với răng của một số loài khủng long ăn thịt thời xưa, biến Bị Cáo Rồng Đảo Hoang thành hóa thạch sống hiếm hoi còn lưu giữ công nghệ vũ khí cổ đại. Không dừng lại ở đó,". Bố cục: Hóa thạch khủng long ăn thịt đứng song hành cùng chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng để đối chiếu lớp viền men răng phủ sắt cam qua hàng triệu năm. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này.
```
</details>

<details><summary>L23</summary>

```text
HÌNH L23 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "chiếc lưỡi vàng chẻ đôi dài tới 30cm liên tục quét phân tử mùi trong không khí rồi đưa lên cơ quan giác quan trên vòm miệng, hoạt động hệt một chiếc la bàn lập thể chỉ rõ con mồi rẽ trái hay rẽ phải!". Bố cục: Sơ đồ la bàn hai kênh màu cam: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng thè chiếc lưỡi chẻ đôi chỉ hướng rẽ trái và rẽ phải chính xác trên không trung.
```
</details>

<details><summary>L24</summary>

```text
HÌNH L24 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chuẩn bị tinh thần đón nghe vật chứng số ba kỳ bí nhất hồ sơ vụ án năm 2006 tại vườn thú Chester nước Anh! Nàng rồng cái mang tên Flora sống cô đơn một mình trong chuồng kính suốt 2 năm trời không hề tiếp xúc với bất kỳ con đực nào.". Bố cục: Hồ sơ bí ẩn năm 2006 tại sở thú Chester nước Anh: cô rồng cái chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng đội vương miện công chúa ngồi một mình đọc sách suốt 2 năm trong ngôi nhà kính yên tĩnh.
```
</details>

<details><summary>L25</summary>

```text
HÌNH L25 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng một buổi sáng đẹp trời, nhân viên sở thú bỗng tá hỏa phát hiện nàng ta đẻ ra hẳn... 25 quả trứng thụ tinh khỏe mạnh!". Bố cục: Nhân viên sở thú mặc đồng phục xanh rơi cả xô thức ăn xuống sàn khi nhìn thấy trong ổ của cô rồng cô đơn xuất hiện hẳn 25 quả trứng trắng tròn.
```
</details>

<details><summary>L26</summary>

```text
HÌNH L26 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã cô trợ lý phòng xét nghiệm ơi, chẳng lẽ có anh rồng hàng xóm nào đào đường hầm chui sang hẹn hò bí mật lúc nửa đêm à? Xét nghiệm ADN khẳng định". Bố cục: BÊN TRÁI là cô trợ lý phòng xét nghiệm ADN cầm ống nghiệm phát sáng màu xanh giơ ảnh chụp ADN; BÊN PHẢI là hình tưởng tượng hài hước một anh rồng đội mũ trộm đào đường hầm nhưng bị gạch chéo đỏ X. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này.
```
</details>

<details><summary>L27</summary>

```text
HÌNH L27 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "100% KHÔNG hề có anh rồng hàng xóm nào bén mảng tới hết! Đó là phép màu sinh học gọi là trinh sản — khả năng tự nhân bản trứng không cần tinh trùng của con đực! Và điều thú vị hơn cả là do cấu trúc nhiễm sắc thể ngược hoàn toàn với loài người, toàn bộ đàn con sinh ra từ những quả trứng tự thụ tinh ấy đều là... CON ĐỰC 100%!". Bố cục: Phòng thí nghiệm di truyền hài hước: chiếc máy xét nghiệm ADN hiện kết quả 100% tự nhân bản không cần tinh trùng, và tất cả 25 chú rồng con nở ra đều đội mũ con trai màu xanh dương.
```
</details>

<details><summary>L28</summary>

```text
HÌNH L28 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nghĩa là nếu một cô rồng cái bị trôi dạt ra một hòn đảo hoang vắng tanh chỉ có một mình, cô ta chỉ cần tự đẻ ra một lứa con trai khỏe mạnh, đợi chúng lớn lên là có ngay cả một vương quốc rồng mới mà chẳng cần trông chờ vào ai!". Bố cục: Cô rồng chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng đội vương miện công chúa đứng trên hòn đảo hoang dựng nên cả vương quốc rồng con khỏe mạnh không cần ai giúp.
```
</details>

<details><summary>L29</summary>

```text
HÌNH L29 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thử tưởng tượng cảnh mấy anh rồng đực trên đảo nghe tin này xong chắc buồn hiu vì mất giá trị quá trời luôn!". Bố cục: BÊN TRÁI là cụ già thám hiểm râu trắng cầm đèn pin soi ổ trứng trên đảo cười hóm hỉnh; BÊN PHẢI hai anh rồng đực ngồi thẫn thờ trên mỏm đá nhìn tấm biển mất giá trị vì chị em tự đẻ được. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này.
```
</details>

<details><summary>L30</summary>

```text
HÌNH L30 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng đừng vội nghĩ những bà mẹ Rồng Komodo này lạnh lùng vô cảm nhé hội đồng xét xử! Khi chuẩn bị đẻ trứng, cô rồng mẹ cực kỳ mưu trí đào tới vài chiếc hố giả xung quanh để đánh lừa kẻ săn trộm, rồi lặng lẽ nằm canh gác ngay trước cửa hang thật suốt nhiều tuần lễ không rời nửa bước!". Bố cục: Cô rồng mẹ chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng thông minh đào sẵn nhiều hố cát giả xung quanh để đánh lạc hướng chú sóc hoạt hình tinh nghịch trứng trong khi canh giữ cửa hang thật.
```
</details>

<details><summary>L31</summary>

```text
HÌNH L31 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chính nhờ bản năng bảo vệ con chu đáo như thế mà loài bò sát cổ đại này đã giữ vững ngai vàng nơi quần đảo khắc nghiệt qua bao biến cố thiên nhiên!". Bố cục: Hình ảnh ấm áp của cô rồng mẹ chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng đứng canh trước cửa hang cát bảo vệ ổ trứng suốt nhiều tuần.
```
</details>

<details><summary>L32</summary>

```text
HÌNH L32 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa dừng lại ở đó, mắt của Bị Cáo Rồng Đảo Hoang có khả năng nhìn cực kỳ sắc nét vào ban ngày tới khoảng cách 300m, dù thị lực ban đêm hơi kém một chút vì cấu tạo võng mạc chủ yếu là tế bào nón. Đổi lại, cặp tai của nó dù nghe hẹp hơn con người nhưng chiếc lưỡi vàng chẻ đôi lại bù đắp hoàn hảo bằng bản đồ mùi hương lập thể siêu đẳng trong không gian 3D!". Bố cục: Mắt kính phóng đại ngày đêm trên nền hồ sơ: ban ngày chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng nhìn rõ tới 300m, kết hợp đôi tai và lưỡi chẻ đôi lập thể.
```
</details>

<details><summary>L33</summary>

```text
HÌNH L33 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhìn dáng đi lắc lư chậm rãi trên bãi cát tưởng Bị Cáo Rồng Đảo Hoang lù đù lắm hả quý vị? Khi tăng tốc săn mồi cự ly ngắn, cỗ xe tăng nặng 90kg này có thể lao vút đi với vận tốc 20km/h — ngang tốc độ chạy bộ của một người bình thường!". Bố cục: Trên bãi cát đảo núi lửa: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng đeo giày chạy bộ thể thao bứt tốc vọt lên phía trước khiến đồng hồ bắn tốc độ bên cạnh báo 20km/h.
```
</details>

<details><summary>L34</summary>

```text
HÌNH L34 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí lúc mới nở còn nhỏ nhẹ, mấy chú rồng con còn khéo léo trèo tót lên ngọn cây cao để trốn... chính ông bố bà mẹ háu ăn ở dưới mặt đất! Và đây là năng lực ăn uống gây choáng váng phòng xét nghiệm dinh dưỡng: nhờ khớp sọ dẻo dai giãn mở cực đại cùng chiếc dạ dày co giãn thần kỳ, Bị Cáo Rồng Đảo Hoang có thể chén sạch lượng thức ăn nặng bằng". Bố cục: Cảnh hài hước trên ngọn cây: đàn rồng Komodo con đeo ba lô bé tí leo tót lên cành cây cao tít để trốn anh rồng bố bụng đói đứng nhìn dưới gốc cây.
```
</details>

<details><summary>L35</summary>

```text
HÌNH L35 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "80% trọng lượng cơ thể mình chỉ trong đúng một bữa tiệc!". Bố cục: Bàn cân tiêu hóa kỳ dị ở GIỮA: chiếc dạ dày co giãn thần kỳ của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng chứa gọn phần thức ăn lớn bằng 80% cơ thể giống người ăn hết 48kg trong một bữa rồi nằm phơi nắng cả tháng.
```
</details>

<details><summary>L36</summary>

```text
HÌNH L36 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tức là giống như một người nặng 60kg ngồi vào bàn ăn hết sạch 48kg thịt trong một buổi trưa vậy! Sau bữa no nê kỷ lục đó, ngài chỉ việc nằm phơi nắng tiêu hóa dần và sống khỏe cả tháng mà không cần ăn thêm miếng nào!". Bố cục: So sánh hài hước: một chú nhân vật hoạt hình 60kg ngồi trước núi thịt 48kg khổng lồ to ngang người thật rồi lăn ra ngủ kỹ tiêu hóa.
```
</details>

<details><summary>L37</summary>

```text
HÌNH L37 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí nếu lỡ ăn quá tham lam mà thấy kẻ săn mồi khác tiến lại gần khiến bụng nặng nề khó chạy thoát, Bị Cáo Rồng Đảo Hoang sẵn sàng kích hoạt nút... xả tải khẩn cấp ngay lập tức! Nó nôn phốc toàn bộ khối thức ăn vừa nuốt ra ngoài để nhẹ cân trở lại rồi co 4 chân chạy vọt đi như gió!". Bố cục: Cảnh hài hước: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng vội vã bấm nút xả tải khẩn cấp trên bụng để nhẹ cân lại rồi co 4 chân chạy vọt đi như gió trước đối thủ.
```
</details>

<details><summary>L38</summary>

```text
HÌNH L38 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và bạn có thắc mắc vì sao những chú rồng ở đảo này lại có thể định cư khắp 4-5 hòn đảo núi lửa khác nhau của Indonesia không? Vì chúng là những tay bơi lội cừ khôi bất ngờ đấy! Dù dáng vẻ nặng nề như khủng long mini, Bị Cáo Rồng Đảo Hoang vẫn có thể bơi vượt eo biển sóng dữ hàng trăm mét từ đảo này sang đảo khác để tìm vùng đất săn mồi mới!". Bố cục: Bản đồ quần đảo Indonesia: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng đeo kính bơi rẽ sóng nước xoáy bơi khỏe khoắn từ đảo núi lửa này sang đảo núi lửa kia.
```
</details>

<details><summary>L39</summary>

```text
HÌNH L39 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Điểm kỳ dị cuối cùng trong hồ sơ giải phẫu sinh học: sau khi ăn xong cả bộ xương lợn rừng, dạ dày của rồng Komodo tiết axit mạnh phân giải hết thịt và xương, còn những thứ siêu khó tiêu như lông và sừng sẽ được nén thành một cục tròn gọi là viên dạ dày rồi khạc gọn gàng ra ngoài giống hệt loài cú mèo vậy!". Bố cục: Phòng xét nghiệm dạ dày: chiếc dạ dày phát sáng của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng nén phần lông và sừng khó tiêu thành một viên tròn gọn gàng như chú cú mèo.
```
</details>

<details><summary>L40</summary>

```text
HÌNH L40 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngoài ra, tuổi thọ của Bị Cáo Rồng Đảo Hoang ngoài tự nhiên có thể kéo dài từ 30-50 năm! Do là loài bò sát nước màu lạnh, mỗi sáng ngài đều phải nằm phơi nắng trên triền đá núi lửa suốt nhiều giờ để nạp đủ nhiệt độ khởi động cơ bắp trước khi tuần tra lãnh thổ.". Bố cục: Tấm lịch mừng 30-50 năm: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng đeo kính râm nằm phơi nắng trên tảng đá núi lửa ấm áp để nạp pin sưởi nóng cơ bắp.
```
</details>

<details><summary>L41</summary>

```text
HÌNH L41 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thú vị nhất là khứu giác từ xa vượt trội: nhờ chiếc mũi kết hợp lưỡi chẻ đôi siêu nhạy, chỉ cần gió biển thổi qua là ngài đánh hơi ngay được mùi thịt tươi ở tận khoảng cách gần 11km xuyên qua các hẻm núi đảo hoang!". Bố cục: Luồng gió biển thổi qua hẻm núi đưa mùi hương cam rực tới mũi của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng ở khoảng cách xa tới 11km.
```
</details>

<details><summary>L42</summary>

```text
HÌNH L42 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Từ vị trí công tố viên, giờ tôi xin phép đổi sang mặc chiếc áo choàng luật sư bào chữa để tuyên bố kết luận cuối cùng: Bị Cáo Rồng Đảo Hoang hoàn toàn VÔ TỘI trong vụ án nước dãi bẩn kéo dài 30 năm!". Bố cục: Khoảnh khắc minh oan trước tòa: luật sư bào chữa giơ chiếc dấu mộc xanh lá 'VÔ TỘI' đóng rầm lên cuốn hồ sơ vụ án 30 năm của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng đang mỉm cười rạng rỡ.
```
</details>

<details><summary>L43</summary>

```text
HÌNH L43 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nó là một bậc thầy tiến hóa sở hữu hàm răng bọc sắt, tuyến nọc độc tinh vi, bộ giáp xích tự nhiên và khả năng sinh tồn nơi đảo hoang khắc nghiệt suốt hàng triệu năm! Mời quý vị bình luận xem bằng chứng nào hôm nay thuyết phục bạn nhất: tuyến nọc độc năm 2009, răng bọc sắt năm 2024, hay kỳ tích tự sinh con năm 2006?". Bố cục: Bức chân dung tôn vinh chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng tỏa hào quang giữa bốn huy hiệu biểu tượng: tuyến nọc độc, răng tráng sắt màu cam, áo giáp xích và 25 quả trứng kỳ tích.
```
</details>

<details><summary>L44</summary>

```text
HÌNH L44 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã, trước khi rời khỏi phòng xử án, phòng thí nghiệm pháp y cổ sinh vật học vừa gửi gấp một chiếc hóa thạch răng khổng lồ to bằng cả bàn tay người lớn! Bị cáo của tập 55 là một BÓNG ĐEN TIỀN SỬ dài gần 18m nặng tới 50 tấn từng tung hoành đại dương hàng triệu năm trước!". Bố cục: Cảnh teaser Tập 55 cực kỳ bí ẩn: trên bàn thí nghiệm hóa thạch hiện lên chiếc RĂNG CÁ MẬP HÓA THẠCH khổng lồ to bằng cả bàn tay người, phía sau là BÓNG ĐEN dài 18m nặng 50 tấn lướt giữa biển cổ đại kèm dấu hỏi chấm vàng. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này.
```
</details>

<details><summary>L45</summary>

```text
HÌNH L45 (16:9 ngang, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng nghiên cứu chấn động năm 2023 lại chứng minh con quái thú nước màu lạnh tưởng như bất tử ấy thực ra lại có thân nhiệt ẤM hơn nước biển... và kẻ bị tình nghi góp phần đẩy nó vào chỗ tuyệt chủng 3,6 triệu năm trước lại chính là tổ tiên của một kẻ săn mồi nhỏ bé hơn ngày nay! Bạn đoán xem sát thủ đại dương cổ đại bí ẩn ấy là ai? Hãy viết tên dự đoán vào bình luận ngay nhé!". Bố cục: Cảnh teaser Tập 55: bên trong BÓNG ĐEN KHỔNG LỒ 18m hiện lên chiếc nhiệt kế nóng màu đỏ chứng minh thân nhiệt ẤM hơn nước biển, đối diện một bóng đen cá mập nhỏ hơn bí ẩn 3,6 triệu năm trước kèm dấu hỏi lớn. KHÔNG có chú rồng Komodo đeo cà vạt đỏ trong cảnh này.
```
</details>

<details><summary>S01</summary>

```text
HÌNH S01 (DỌC 9:16, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Suốt 30 năm qua, cả thế giới đều đổ oan cho Rồng Komodo tội ở bẩn dùng nước dãi đầy vi khuẩn để hạ gục con mồi! Nhưng phiên tòa khoa học mới nhất đã minh oan hoàn toàn cho". Bố cục: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng đứng trước vành móng ngựa tòa án, cạnh bên là cuộn hồ sơ 30 năm ghi chữ gạch chéo đỏ X xóa bỏ tội danh ở bẩn.
```
</details>

<details><summary>S02</summary>

```text
HÌNH S02 (DỌC 9:16, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "loài thằn lằn lớn nhất hành tinh dài 3m này! Năm 2009,". Bố cục: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng bước lên cân đo chiều dài 3m đứng sừng sững trên bãi cát đảo núi lửa Indonesia.
```
</details>

<details><summary>S03</summary>

```text
HÌNH S03 (DỌC 9:16, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "máy chụp MRI đã phanh phui thủ phạm thật sự nằm dưới hàm dưới của nó: hai tuyến NỌC ĐỘC tinh vi làm tụt huyết áp và". Bố cục: Hình chụp X-quang MRI hàm dưới của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng phát sáng hai túi tuyến NỌC ĐỘC màu xanh lục bảo rực rỡ.
```
</details>

<details><summary>S04</summary>

```text
HÌNH S04 (DỌC 9:16, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "chống đông nước màu cực mạnh! Chưa hết,". Bố cục: Biểu đồ tụt huyết áp và nước màu không đông cảnh báo đỏ rực bên dưới màn hình X-quang của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng.
```
</details>

<details><summary>S05</summary>

```text
HÌNH S05 (DỌC 9:16, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "năm 2024 các nhà khoa học còn phát hiện 60 chiếc răng cưa của Rồng Komodo được tráng hẳn một lớp SẮT màu cam siêu cứng để không bao giờ bị cùn!". Bố cục: Phóng đại 60 chiếc răng cưa của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng được phủ một lớp SẮT màu cam lấp lánh như lưỡi cưa thép.
```
</details>

<details><summary>S06</summary>

```text
HÌNH S06 (DỌC 9:16, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Thậm chí cô rồng cái sống cô đơn một mình còn tự đẻ ra 25 quả trứng". Bố cục: Cô rồng chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng tự hào ngồi cạnh ổ 25 quả trứng trắng tinh không cần bạn đời.
```
</details>

<details><summary>S07</summary>

```text
HÌNH S07 (DỌC 9:16, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "nở thành đàn con đực mà chẳng cần gặp bạn đời nào hết!". Bố cục: 25 chú rồng con đội mũ con trai màu xanh dương chui ra từ vỏ trứng trắng trước nụ cười rạng rỡ của chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng.
```
</details>

<details><summary>S08</summary>

```text
HÌNH S08 (DỌC 9:16, phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng (Volcanic Forensic Trial) và nhân vật chú rồng Komodo hoạt hình đeo cà vạt đỏ của bị cáo; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Đúng là quái thú tiến hóa đỉnh cao chứ chẳng hề ở bẩn chút nào đâu!". Bố cục: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng đeo kính râm đóng dấu 'VÔ TỘI' màu xanh lá tự hào trên bục tòa án, khép lại câu chuyện.
```
</details>

<details><summary>_first_long</summary>

```text
Tạo hình ảnh (cảnh 1/45 của video YouTube về Rồng Komodo). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng Tòa Án Cổ Điển (Volcanic Forensic Trial & Iron-Age Bestiary Ink): nét mực đen sắc bén kết hợp giấy da hồ sơ vụ án, băng cảnh báo hiện trường vàng-đen, mảng màu cam gỉ sắt núi lửa và xanh rêu đảo hoang Indonesia; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng. Nhân vật phụ cố định: ngài thẩm phán rùa biển già đeo kính tròn và tóc giả trắng cầm búa tòa án gỗ; chú nhân vật hoạt hình ngơ ngác đội nón bảo hộ soi kính lúp hỏi; cô trợ lý phòng xét nghiệm ADN cầm ống nghiệm phát sáng màu xanh; cụ già thám hiểm râu trắng cầm đèn pin soi ổ trứng trên đảo. 
```
</details>

<details><summary>_first_shorts</summary>

```text
Tạo hình ảnh (cảnh 1/8 của video YouTube Shorts về Rồng Komodo). QUY CHUẨN CHUNG cho mọi cảnh: tỉ lệ DỌC 9:16; phong cách Hồ Sơ Pháp Y Đảo Núi Lửa & Cáo Trạng Tòa Án Cổ Điển (Volcanic Forensic Trial & Iron-Age Bestiary Ink): nét mực đen sắc bén kết hợp giấy da hồ sơ vụ án, băng cảnh báo hiện trường vàng-đen, mảng màu cam gỉ sắt núi lửa và xanh rêu đảo hoang Indonesia; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú rồng Komodo hoạt hình to khỏe màu nâu xám cổ điển, đeo chiếc cà vạt đỏ nhỏ của bị cáo và tấm bảng hồ sơ vụ án treo ở cổ, hàm răng cưa ánh cam đặc trưng. Nhân vật phụ: ngài thẩm phán rùa biển già đeo kính tròn và tóc giả trắng cầm búa tòa án gỗ; chú nhân vật hoạt hình ngơ ngác đội nón bảo hộ soi kính lúp hỏi; cô trợ lý phòng xét nghiệm ADN cầm ống nghiệm phát sáng màu xanh; cụ già thám hiểm râu trắng cầm đèn pin soi ổ trứng trên đảo. 
```
</details>

## 7. SEO

- **title:** Rồng Komodo: Minh Oan Án Nước Dãi 30 Năm & Răng Bọc Sắt?! | Tập 54
- **hook_paragraph:** Suốt 30 năm sách vở đổ tội cho Rồng Komodo giết mồi bằng 'nước dãi bẩn đầy vi khuẩn', nhưng chụp MRI năm 2009 đã minh oan hoàn toàn: thủ phạm thật là tuyến NỌC ĐỘC! Năm 2024 còn phát hiện răng Rồng Komodo tráng lớp SẮT màu cam siêu sắc, và con cái tự đẻ con mà không cần con đực!
- **question:** Bằng chứng nào về Rồng Komodo khiến bạn bất ngờ nhất: minh oan nước dãi bằng tuyến nọc độc, răng tráng sắt màu cam hay tự đẻ con không cần con đực? Bạn đoán bóng đen hóa thạch 18m Tập 55 là ai?
- **next_teaser:** Tập 55: Thí nghiệm pháp y hóa thạch giải mã cái chết của sát thủ đại dương 18m — ai là nghi phạm đẩy nó vào tuyệt chủng?
- **shorts_title:** Đổ oan 30 năm nước dãi bẩn — thủ phạm thật là nọc độc & răng sắt?! 🦎⚖️ #độngvật #rồngkomodo
- **shorts_desc:** Rồng Komodo không giết mồi bằng vi khuẩn bẩn mà sở hữu tuyến nọc độc thật, bộ răng bọc lớp sắt màu cam sắc lẹm và khả năng tự sinh con không cần bạn đời!
- **bullets:** Phát hiện của Bryan Fry (2009): tuyến nọc độc làm tụt huyết áp và chống đông máu, bác bỏ giả thuyết vi khuẩn · Phát hiện năm 2024 (Nature Ecology & Evolution): 60 chiếc răng cưa phủ lớp sắt màu cam sắc bén · Vụ án Flora tại sở thú Chester (2006): trinh sản tự đẻ 25 trứng nở ra 100% con đực · Đánh hơi xác thối từ 11km bằng lưỡi chẻ đôi, ăn 80% trọng lượng cơ thể trong 1 bữa
- **tags:** rồng komodo, rong komodo, komodo dragon, nọc độc rồng komodo, răng rồng komodo, thằn lằn khổng lồ, vẽ chuyện hoang dã, thế giới động vật, khoa học động vật, tập 54

## 8. Lệnh tái tạo tập này (theo thứ tự)

```bash
python src/episode/pipeline.py check  projects/tap-54-rong-komodo
python src/episode/pipeline.py tts    projects/tap-54-rong-komodo     # chạy nền; part đã có trong audio/vs/ được giữ
python src/episode/pipeline.py align  projects/tap-54-rong-komodo     # match >= 0.9 mỗi chương
python src/episode/pipeline.py spec   projects/tap-54-rong-komodo     # phải in 'spec OK'
python scripts/audit_beats.py projects/tap-54-rong-komodo              # Image reuse: {} ; mọi hold 3-15s
python src/episode/pipeline.py render projects/tap-54-rong-komodo --force
python scripts/beat_sheet.py projects/tap-54-rong-komodo               # xem renders/beat_audit/sceneXX.jpg
python scripts/hum_probe.py projects/tap-54-rong-komodo/audio/shorts.wav projects/tap-54-rong-komodo/renders/tap-54-rong-komodo_shorts.mp4
python src/episode/pipeline.py qa     projects/tap-54-rong-komodo
python src/episode/pipeline.py seo    projects/tap-54-rong-komodo
python src/episode/episode_doc.py     projects/tap-54-rong-komodo
```
