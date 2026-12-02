# TẬP 56 — TÊ TÊ · TÀI LIỆU SẢN XUẤT ĐẦY ĐỦ (`tap-56-te-te`)

> Tài liệu sinh tự động từ dữ liệu thật của tập bằng `python src/episode/episode_doc.py projects/tap-56-te-te`.
> Dùng nó làm **khuôn mẫu đối chiếu** khi làm lại/làm tập mới: mỗi câu thoại ↔ 1 hình ↔ 1 prompt ↔ sticker chỉ đúng chi tiết.
> Quy trình chuẩn: `.agents/skills/core/episode-production/SKILL.md` · Hướng dẫn tổng: `docs/QUY_TRINH_SAN_XUAT_TAP_CHUAN.md`.

> **Format kể chuyện:** `F4` · **Persona giọng:** `phong_vien_24h` (`docs/strategy/FORMAT_KE_CHUYEN.md`, `docs/HE_THONG_GIONG_DOC_DA_PHONG_CACH.md`).

## 1. Tổng quan & kết quả

| Mục | Giá trị |
|---|---|
| Con vật | Tê Tê |
| Tiêu đề YouTube | Tê Tê: Vảy Triệu Đô Thực Chất Là... Móng Tay?! \| Tập 56 |
| Video dài | `renders/tap-56-te-te_long.mp4` — 9:04.1 (544.1s) |
| Shorts | `renders/tap-56-te-te_shorts.mp4` — 0:42.1 (42.1s) |
| Thumbnail | `renders/tap-56-te-te_thumbnail.jpg` |
| Số hình | dài 51 beat / 44 ảnh riêng; Shorts 10 beat |
| Giọng | VoiceStudio OmniVoice, clone `assets/voice_refs/adam_funny_ep1.wav`, speed 1.05, steps 32, **tempo dài 1.12**, Shorts tempo tự tính (≥ 1.1) |
| Thời lượng tối thiểu video dài | 08:30.0 (TASTE-61) |

## 2. Nhân vật & quy chuẩn hình

Prompt mở đầu chat Gemini (quy chuẩn chung + nhân vật cố định) đã dùng thật:

```text
Tạo hình ảnh (cảnh 1/44 của video YouTube về Tê Tê). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Bản Tin Hiện Trường Đêm Rừng Cúc Phương & Kính Hồng Ngoại 24h (Nocturnal Wildlife 24h Field Report & Keratin Armor Ink): nét vẽ minh họa báo chí điều tra sắc bén kết hợp tông xanh rêu đêm rừng Cúc Phương, ánh đèn pin hổ phách, ống kính máy quay 24h và hiển thị kính hồng ngoại xanh lá; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng. Nhân vật phụ cố định: anh phóng viên hiện trường đội nón tai bèo đeo ba lô cầm micro và máy quay đêm 24h; bé con hoạt hình đội mũ thám hiểm cầm ống nhòm tròn mắt tò mò; chú nhân vật hoạt hình ngơ ngác đội đèn pin soi kính lúp lên tổ kiến hỏi; cô trợ lý phòng xét nghiệm hóa sinh mặc áo blouse cầm giũa móng tay và bảng phân tích keratin; cụ già kiểm lâm râu trắng đội mũ bảo hộ rừng xanh kể chuyện bảo tồn. 
```

Prompt các hình sau theo mẫu: `HÌNH Lxx (16:9 ngang, cùng quy chuẩn comic 2D whiteboard và cùng nhân vật …; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "<câu>". Bố cục: <TRÁI/GIỮA/PHẢI, ai làm gì, biểu cảm, đạo cụ hình ảnh hóa con số>`

## 3. Lời đọc đưa vào VoiceStudio (nguyên văn, có tag cảm xúc)

Tag chỉ dành cho giọng đọc, **không bao giờ hiện trên phụ đề** (pipeline tự bỏ). Số đọc bằng chữ, phụ đề hiện số qua `display_fix`.

### scene01 — BẮT GẶP ĐẶC VỤ GIÁP VẢY
*Thẻ chương:* LOÀI THÚ BỊ BUÔN LẬU SỐ 1 HÀNH TINH

*Badge:* `TIN KHẨN 0 GIỜ` · *mood mặc định:* `don_dap`

**Part 0** → `audio/vs/scene01_p0.wav` (261 ký tự) · mood `don_dap`

```text
Chào mừng quý vị đến với bản tin điều tra đặc biệt hai mươi bốn giờ từ Vườn Quốc gia Cúc Phương lúc không giờ đêm! Hôm nay tổ phóng viên hiện trường chúng tôi mang theo đèn pin hồng ngoại để bám theo một nhân vật cực kỳ kín tiếng chỉ hoạt động khi mặt trời lặn!
```
**Part 1** → `audio/vs/scene01_p1.wav` (212 ký tự) · mood `hao_hung`

```text
[surprise-oh] Nhìn qua màn hình máy quay ban đêm kìa quý vị: đó là một sinh vật mặc bộ áo giáp vảy xếp chồng lên nhau lấp lánh như... một trái thông biết đi bằng hai chân sau giống hệt khủng long bạo chúa tí hon!
```
**Part 2** → `audio/vs/scene01_p2.wav` (163 ký tự) · mood `hao_hung`

```text
Xin trân trọng giới thiệu nhân vật chính của chiến dịch truyền hình trực tiếp hôm nay: Tê Tê, hay còn được tổ phóng viên chúng tôi đặt mật danh là Đặc Vụ Giáp Vảy!
```
**Part 3** → `audio/vs/scene01_p3.wav` (271 ký tự) · mood `nghiem_trang_gia`

```text
Nếu nhìn lướt qua, nhiều người cứ tưởng Đặc Vụ Giáp Vảy là họ hàng gần của loài bò sát như thằn lằn hay cá sấu! Thế nhưng hồ sơ phân loại khoa học lại gây ngã ngửa: nó là ĐỘNG VẬT CÓ VÚ chính hiệu và là loài thú duy nhất trên Trái Đất khoác áo giáp vảy phủ kín toàn thân!
```
**Part 4** → `audio/vs/scene01_p4.wav` (262 ký tự) · mood `hao_hung`

```text
Trên thế giới hiện có tám loài tê tê sinh sống rải rác ở châu Á và châu Phi, trong đó ngay tại Việt Nam của chúng ta có tới hai loài quý hiếm là tê tê Java và tê tê vàng! Bộ áo giáp vảy màu nâu vàng kia nặng tới khoảng hai mươi phần trăm tổng trọng lượng cơ thể!
```
**Part 5** → `audio/vs/scene01_p5.wav` (138 ký tự) · 🎭 cameo `be_con`

```text
Anh phóng viên ơi, sao chú tê tê kia cứ chắp hai tay trước ngực bước bằng hai chân sau nhìn như con khủng long mi-ni ngộ nghĩnh thế kia ạ?
```
**Part 6** → `audio/vs/scene01_p6.wav` (222 ký tự) · mood `bi_hai`

```text
[laughter] Bé con tinh mắt ghê! Khi đi tuần tra ban đêm, Đặc Vụ Giáp Vảy giữ chiếc đuôi mập mạp dài phía sau làm đối trọng thăng bằng, còn hai tay trước co gọn lên ngực để bảo vệ bộ móng vuốt đào đất siêu bén không bị cùn!
```
**Part 7** → `audio/vs/scene01_p7.wav` (209 ký tự) · mood `tram_bi_an`

```text
Nhưng xót xa thay, đằng sau vẻ ngoài hiền khô lù đù đáng yêu ấy lại là một bi kịch chấn động toàn cầu: Đặc Vụ Giáp Vảy đang giữ kỷ lục buồn là loài thú hoang dã bị săn bắt và buôn lậu nhiều nhất trên thế giới!
```
**Part 8** → `audio/vs/scene01_p8.wav` (211 ký tự) · mood `hao_hung`

```text
Hơn thế nữa, khả năng đào hầm của Đặc Vụ Giáp Vảy ấn tượng tới mức chúng có thể kiến tạo những đường hầm sâu nhiều mét dưới lòng đất rừng chỉ trong một đêm để làm phòng ngủ an toàn tránh nắng và kẻ thù ban ngày!
```

### scene02 — THỰC ĐƠN 70 TRIỆU CÔN TRÙNG
*Thẻ chương:* KHÔNG RĂNG NHƯNG NUỐT 200.000 KIẾN/ĐÊM

*Badge:* `TIN ĐÊM 02 GIỜ` · *mood mặc định:* `hao_hung`

**Part 0** → `audio/vs/scene02_p0.wav` (228 ký tự) · mood `don_dap`

```text
Đồng hồ điểm hai giờ sáng tại hiện trường rừng Cúc Phương, mời quý vị theo dõi Đặc Vụ Giáp Vảy bước vào bữa tiệc đêm khổng lồ! Đầu tiên, nó dùng cặp móng vuốt trước cứng như xà beng đào tung một ụ mối kiên cố chỉ trong vài nhát!
```
**Part 1** → `audio/vs/scene02_p1.wav` (154 ký tự) · mood `hao_hung`

```text
Khi khoang tổ mối vừa nứt toác, hàng vạn con kiến và mối nhốn nháo tràn ra, cũng là lúc siêu vũ khí giải phẫu học kỳ dị bậc nhất hành tinh được kích hoạt!
```
**Part 2** → `audio/vs/scene02_p2.wav` (222 ký tự) · mood `don_dap`

```text
[surprise-wa] Hãy nhìn chiếc LƯỠI của Đặc Vụ Giáp Vảy phóng ra từ chiếc miệng nhỏ xíu không một chiếc răng nào: nó dài tới bốn mươi xăng-ti-mét — thậm chí ở nhiều loài tê tê còn dài hơn cả chiều dài thân mình cộng với đầu!
```
**Part 3** → `audio/vs/scene02_p3.wav` (213 ký tự) · mood `tram_bi_an`

```text
Khoan đã! Cả ống kính quay phim gần như nín thở khi soi bản vẽ X-quang: vì quá dài nên gốc lưỡi của tê tê KHÔNG nằm trong miệng đâu mà chạy xuyên qua khoang ngực, cắm sâu tận xuống gần vùng XƯƠNG ỨC và XƯƠNG CHẬU!
```
**Part 4** → `audio/vs/scene02_p4.wav` (285 ký tự) · mood `hao_hung`

```text
Bọc đầy chất nhầy dính như keo, chiếc lưỡi dẻo quẹo đó thò thụt liên tục với tốc độ tia chớp, quét sạch tới hai trăm ngàn con kiến và mối trong một đêm duy nhất! Tính cả một năm, mỗi chú Đặc Vụ Giáp Vảy đóng vai công nhân diệt sâu bọ cần mẫn nuốt trọn tới bảy mươi triệu con côn trùng!
```
**Part 5** → `audio/vs/scene02_p5.wav` (159 ký tự) · 🎭 cameo `chu_ngo_ngac`

```text
Ủa anh phóng viên ơi, nếu trong miệng không có răng mà cứ nuốt chửng kiến sống thế, mấy con kiến kia chui vào kẽ vảy cắn đau hoặc bò vào tai vào mũi thì sao ạ?
```
**Part 6** → `audio/vs/scene02_p6.wav` (283 ký tự) · mood `bi_hai`

```text
[laughter] Câu hỏi cực kỳ sắc sảo từ khán giả luôn! Trước khi chọc mũi vào tổ kiến hung hãn, Đặc Vụ Giáp Vảy kích hoạt chế độ đóng cửa pháo đài tự động: đôi mí mắt dày như da thuộc kéo sập xuống, còn các vòng cơ đặc biệt ở lỗ tai và lỗ mũi LẬP TỨC khép chặt kín mít như van tàu ngầm!
```
**Part 7** → `audio/vs/scene02_p7.wav` (184 ký tự) · mood `bi_hai`

```text
Còn nếu vài chú kiến lỡ chui lọt xuống khe vảy thì sao? Nó chỉ cần ép sát các lớp vảy cứng khít lại kẹp bẹp lũ kiến lì lợm hoặc rung nhẹ lớp giáp vảy là rũ sạch bong không sót con nào!
```
**Part 8** → `audio/vs/scene02_p8.wav` (205 ký tự) · mood `nghiem_trang_gia`

```text
Và bí mật nhai thức ăn không cần răng nằm ngay ở dạ dày: Đặc Vụ Giáp Vảy chủ động nuốt thêm những viên sỏi nhỏ vào bụng để cùng lớp gai sừng cứng trong dạ dày xay nát lũ côn trùng thành sinh tố dinh dưỡng!
```

### scene03 — QUẢ BÓNG GIÁP THÉP & BOM MÙI
*Thẻ chương:* CHIẾN GIÁP CẠO MỎNG ĐẾN SƯ TỬ PHẢI BÓ TAY

*Badge:* `CẢNH BÁO 06 GIỜ` · *mood mặc định:* `don_dap`

**Part 0** → `audio/vs/scene03_p0.wav` (163 ký tự) · mood `don_dap`

```text
Sáu giờ sáng chuẩn bị rút quân về hang ngủ thì bất ngờ báo động hiện trường reo lên: một kẻ săn mồi to lớn đang rình mò tiếp cận Đặc Vụ Giáp Vảy giữa khu rừng tối!
```
**Part 1** → `audio/vs/scene03_p1.wav` (188 ký tự) · mood `hao_hung`

```text
Không chạy trốn cũng chẳng gầm gừ hù dọa, Đặc Vụ Giáp Vảy lập tức thu đầu, cuộn tròn đuôi ôm lấy bụng và khóa chặt cơ thể thành một QUẢ BÓNG BỌC THÉP kín bưng không lộ bất kỳ điểm yếu nào!
```
**Part 2** → `audio/vs/scene03_p2.wav` (203 ký tự) · mood `don_dap`

```text
[surprise-oh] Tin nổi không quý vị: quả bóng vảy xếp lớp đan xen đó cứng tới mức ngay cả sư tử hay báo hoa mai châu Phi dùng hết sức cắn ngập răng cũng trượt lăn lông lốc chứ không thể mở nổi một khe hở!
```
**Part 3** → `audio/vs/scene03_p3.wav` (182 ký tự) · mood `hao_hung`

```text
Chưa hết đâu nhé, ai dại dột thò chân hay mõm chạm vào mép quả bóng đang co giật kia sẽ lập tức lĩnh đủ! Toàn bộ mép dưới của những chiếc vảy tê tê được mài sắc bén như lưỡi dao cạo!
```
**Part 4** → `audio/vs/scene03_p4.wav` (234 ký tự) · mood `don_dap`

```text
Khi gặp nguy hiểm, Đặc Vụ Giáp Vảy đột ngột xoay nhẹ cơ bắp khiến hàng trăm lưỡi dao sừng sắc lẹm cùng lúc khứa mạnh vào mũi hoặc bàn chân kẻ tấn công, biến phòng thủ thụ động thành đòn phản công khiến đối thủ chảy máu mặt mà bỏ chạy!
```
**Part 5** → `audio/vs/scene03_p5.wav` (261 ký tự) · mood `bi_hai`

```text
Ngoài lớp áo giáp cơ học đáng sợ, ngài còn giấu thêm một tuyệt chiêu sinh học mùi vị cực gắt nữa: giống hệt loài chồn hôi, dưới gốc đuôi của Đặc Vụ Giáp Vảy có hai tuyến tiết ra loại chất lỏng bốc mùi nồng nặc kinh khủng để xua đuổi những kẻ săn mồi quá lì lợm!
```
**Part 6** → `audio/vs/scene03_p6.wav` (250 ký tự) · mood `tram_bi_an`

```text
Thậm chí nhờ khứu giác nhạy bén gấp nhiều lần thị giác yếu ớt, loài thú đêm này còn đánh dấu bản đồ lãnh thổ bằng nước tiểu và mùi hương đặc trưng trên thân cây, biến cả khu rừng đêm thành mạng lưới liên lạc ngầm không cần phát ra một tiếng động nào!
```
**Part 7** → `audio/vs/scene03_p7.wav` (189 ký tự) · mood `tram_bi_an`

```text
Ấy thế mà trớ trêu thay: chiêu cuộn tròn bất khả chiến bại trước nanh vuốt sư tử suốt hàng triệu năm qua... lại hóa thành điểm yếu chết người khi đối mặt với những kẻ săn trộm mang bao tải!
```

### scene04 — VẢY TRIỆU ĐÔ CHỈ LÀ... MÓNG TAY!
*Thẻ chương:* SỰ THẬT KHOA HỌC ĐÁNH SẬP TIN ĐỒN

*Badge:* `PHÓNG SỰ 12 GIỜ` · *mood mặc định:* `nghiem_trang_gia`

**Part 0** → `audio/vs/scene04_p0.wav` (174 ký tự) · mood `nghiem_trang_gia`

```text
Mười hai giờ trưa, bản tin chuyển sang phòng xét nghiệm hóa sinh để điều tra câu hỏi nhức nhối nhất khiến hàng trăm ngàn cá thể Đặc Vụ Giáp Vảy phải bỏ mạng oan uổng mỗi năm!
```
**Part 1** → `audio/vs/scene04_p1.wav` (255 ký tự) · mood `tram_bi_an`

```text
Trên thị trường chợ đen, người ta thổi phồng bộ vảy tê tê như một thứ 'thần dược' chữa bách bệnh giá lên tới hàng chục triệu đồng một ký! Vì lòng tham vô đáy đó mà những kẻ săn trộm chỉ việc nhặt nguyên quả bóng tê tê đang cuộn tròn bỏ vào bao tải đi bán!
```
**Part 2** → `audio/vs/scene04_p2.wav` (88 ký tự) · 🎭 cameo `co_tro_ly`

```text
Cô trợ lý ơi, kết quả phân tích phổ phân tử của mẫu vảy tê tê trên bàn cân đã có chưa ạ?
```
**Part 3** → `audio/vs/scene04_p3.wav` (227 ký tự) · mood `bi_hai`

```text
[laughter] Có ngay rồi anh phóng viên ơi — đọc xong mà vừa buồn cười vừa xót xa! Một trăm phần trăm bộ vảy đắt đỏ kia cấu tạo hoàn toàn từ chất đạm KERATIN... y hệt thành phần cấu tạo nên TÓC và MÓNG TAY của con người chúng ta!
```
**Part 4** → `audio/vs/scene04_p4.wav` (262 ký tự) · mood `bi_hai`

```text
Quý vị không nghe nhầm đâu: không hề có một nguyên tố ma thuật hay hoạt chất chữa ung thư nào ẩn trong lớp vảy đó cả! Bỏ hàng chục triệu đồng ra mua vảy tê tê về sắc uống về mặt khoa học chẳng khác gì bạn đang đi... nhai lại phần MÓNG TAY vừa cắt của chính mình!
```
**Part 5** → `audio/vs/scene04_p5.wav` (245 ký tự) · mood `nghiem_trang_gia`

```text
Hơn thế nữa, y học hiện đại và hàng loạt hiệp hội y học cổ truyền chân chính trên thế giới đã chính thức gạch bỏ vảy tê tê khỏi danh mục dược liệu, đồng thời cảnh báo nguy cơ lây nhiễm mầm bệnh nguy hiểm khi tiêu thụ động vật hoang dã trái phép!
```
**Part 6** → `audio/vs/scene04_p6.wav` (249 ký tự) · mood `hao_hung`

```text
Nếu so với những liều thuốc giả mạo vô giá trị kia, giá trị thật sự của Đặc Vụ Giáp Vảy khi sống ngoài rừng xanh còn to lớn gấp ngàn lần: mỗi con ăn sạch bảy mươi triệu con mối mỗi năm, giúp bảo vệ miễn phí cả cánh rừng già khỏi nạn mối mọt tàn phá!
```
**Part 7** → `audio/vs/scene04_p7.wav` (123 ký tự) · mood `am_ap`

```text
Chưa kể việc đào hang sâu giúp Đặc Vụ Giáp Vảy trở thành đội ngũ máy xới đất tự nhiên đưa oxy xuống tận tầng rễ cây cổ thụ!
```
**Part 8** → `audio/vs/scene04_p8.wav` (220 ký tự) · mood `am_ap`

```text
Các chiến dịch giải cứu và tuyên truyền bảo tồn tại Việt Nam cùng quốc tế hiện đang kêu gọi chấm dứt hoàn toàn việc tiêu thụ sản phẩm từ tê tê để trả lại bầu trời bình yên cho những sinh vật hiền lành nhất cánh rừng đêm!
```

### scene05 — TRUNG TÂM CỨU HỘ CÚC PHƯƠNG
*Thẻ chương:* LÚC MỚI SINH VẢY MỀM NHƯ CAO SU

*Badge:* `GÓC ẤM ÁP 18 GIỜ` · *mood mặc định:* `am_ap`

**Part 0** → `audio/vs/scene05_p0.wav` (193 ký tự) · mood `am_ap`

```text
Mười tám giờ chiều buông xuống trên trạm cứu hộ động vật quý hiếm tại Vườn Quốc gia Cúc Phương, cũng là lúc bản tin ghi lại khoảnh khắc ngọt ngào nhất trong hành trình hai mươi bốn giờ hôm nay!
```
**Part 1** → `audio/vs/scene05_p1.wav` (231 ký tự) · mood `am_ap`

```text
Khi vừa mới chào đời, bé Đặc Vụ Giáp Vảy trông cực kỳ mong manh với đôi mắt chưa mở và bộ vảy còn mềm oặt trắng hồng như cao su non để không làm đau mẹ! Chỉ sau vài ngày tiếp xúc không khí, lớp vảy mềm ấy mới dần hóa sừng cứng cáp!
```
**Part 2** → `audio/vs/scene05_p2.wav` (255 ký tự) · mood `am_ap`

```text
Nhìn lên phần gốc đuôi của tê tê mẹ kìa quý vị ơi: bé tê tê con bám chặt hai chân trước lên gốc đuôi rộng bản của mẹ để đi 'chuyến xe buýt miễn phí' xuyên rừng ban đêm! Nếu gặp nguy hiểm, mẹ lập tức cuộn tròn ôm gọn đứa con nhỏ vào chính giữa lõi an toàn!
```
**Part 3** → `audio/vs/scene05_p3.wav` (101 ký tự) · 🎭 cameo `ong_gia_ke`

```text
Này phóng viên ơi, sao ở Việt Nam mình bảo vệ tê tê vất vả thế, bộ loài này sinh sản chậm lắm à cháu?
```
**Part 4** → `audio/vs/scene05_p4.wav` (178 ký tự) · mood `bi_hai`

```text
[sigh] Dạ đúng rồi cụ ơi! Mỗi năm một cô tê tê mẹ thường chỉ sinh đúng một bé con duy nhất sau khoảng vài tháng mang thai, nuôi con bú tận bốn tháng trời mới bắt đầu tập ăn kiến!
```
**Part 5** → `audio/vs/scene05_p5.wav` (256 ký tự) · mood `tram_bi_an`

```text
Chính vì tốc độ đẻ chậm rì mà nuôi dưỡng vô cùng vất vả như thế nên chỉ một đợt săn trộm đi qua cũng khiến quần thể tê tê mất nhiều chục năm mới hồi phục nổi! Đặc biệt tê tê rất nhạy cảm với stress nên nuôi nhốt trong điều kiện kém thường rất khó sống sót!
```
**Part 6** → `audio/vs/scene05_p6.wav` (250 ký tự) · mood `hao_hung`

```text
Thật đáng tự hào khi ngay tại Việt Nam, đội ngũ kiểm lâm và các bác sĩ thú y tại Trung tâm Bảo tồn Động vật Hoang dã ở Cúc Phương đã ngày đêm chăm sóc, điều trị thương tích và tái thả thành công hàng trăm cá thể tê tê trở lại rừng tự nhiên xanh thẳm!
```
**Part 7** → `audio/vs/scene05_p7.wav` (130 ký tự) · mood `am_ap`

```text
Chính ánh đèn pin nhỏ bé của những con người thầm lặng ấy đang giữ lại nhịp thở cho Đặc Vụ Giáp Vảy trên chính quê hương Việt Nam!
```
**Part 8** → `audio/vs/scene05_p8.wav` (175 ký tự) · mood `hao_hung`

```text
Mỗi chú tê tê khỏe mạnh khi được trả về rừng già Cúc Phương đều được gắn chíp theo dõi khoa học nhẹ tênh nhằm bảo đảm chúng hòa nhập an toàn với ngôi nhà thiên nhiên rộng lớn!
```

### scene06 — KẾT THÚC 24H & BÓNG ĐEN ĐẠI DƯƠNG TẬP 57
*Thẻ chương:* HUNG THẦN ĐẠI DƯƠNG PHẢI CHẠY TRỐN

*Badge:* `BÌNH MINH 24 GIỜ` · *mood mặc định:* `am_ap`

**Part 0** → `audio/vs/scene06_p0.wav` (347 ký tự) · mood `am_ap`

```text
Ánh bình minh khép lại bản tin hai mươi bốn giờ tại Vườn Quốc gia Cúc Phương khi Đặc Vụ Giáp Vảy chui gọn vào hang ngủ sau một đêm dọn sạch hai trăm ngàn con mối! Câu chuyện của loài thú khoác giáp móng tay dạy ta hiểu rằng: thiên nhiên không tạo ra 'thần dược' để con người tàn sát, mà tạo ra những mắt xích kỳ diệu giữ cân bằng cho cả cánh rừng!
```
**Part 1** → `audio/vs/scene06_p1.wav` (236 ký tự) · mood `am_ap`

```text
Nếu gặp bài đăng rao bán động vật hoang dã trái phép trên mạng xã hội, bạn sẵn sàng bấm báo cáo hay gọi đường dây nóng bảo vệ thiên nhiên chứ? Hãy chia sẻ suy nghĩ của bạn ở phần bình luận để lan tỏa thông điệp bảo tồn tại Việt Nam nhé!
```
**Part 2** → `audio/vs/scene06_p2.wav` (332 ký tự) · mood `tram_bi_an`

```text
[surprise-oh] KHOAN ĐÃ! Cáp tín hiệu truyền hình thể thao ngoài khơi vừa cắt ngang sóng trường quay để chuẩn bị tường thuật trận cầu sinh tử Tập năm mươi bảy! Dưới làn nước xanh thẫm ngoài đảo Farallon và bờ biển Nam Phi đang nổi lên một BÓNG ĐEN SÁT THỦ ĐẠI DƯƠNG nổi tiếng đáng sợ nhất màn ảnh với hai hàng răng tam giác khổng lồ!
```
**Part 3** → `audio/vs/scene06_p3.wav` (258 ký tự) · mood `tram_bi_an`

```text
Thế nhưng cú sốc lịch sử từng ghi nhận bằng thiết bị định vị năm hai ngàn không trăm lẻ chín cho thấy hung thần nặng hàng tấn này đã lập tức BỎ CHẠY BIỆT TĂM nhiều tháng trời... chỉ vì thoáng thấy đôi vây lưng đen trắng khổng lồ của đội quân Tập ba mươi lăm!
```
**Part 4** → `audio/vs/scene06_p4.wav` (177 ký tự) · mood `tram_bi_an`

```text
Thậm chí ở Nam Phi còn có cặp sát thủ tinh ranh biết lật ngửa nó để moi đúng lá gan giàu năng lượng! Bạn đoán xem bị cáo vây tam giác Tập năm mươi bảy là ai? Bình luận ngay nhé!
```

### Shorts → `audio/vs/shorts.wav`

```text
[surprise-oh] Chiếc vảy từng bị săn lùng làm thần dược giá hàng chục triệu đồng một ký... hóa ra lại giống hệt MÓNG TAY của chính bạn! Kẻ đang giữ kỷ lục bị buôn lậu nhiều nhất hành tinh ấy chính là Tê Tê — loài thú có vú duy nhất mặc áo giáp vảy phủ kín người! Điều điên rồ là dù không có một chiếc răng nào, Tê Tê vẫn nuốt tới bảy mươi triệu con kiến mối mỗi năm nhờ chiếc lưỡi dài bốn mươi xăng-ti-mét có gốc cắm sâu tận... xương chậu! [laughter] Khi gặp sư tử đói, nó chỉ cần cuộn tròn thành quả bóng giáp thép bén như dao cạo khiến chúa sơn lâm phải gãy nanh bỏ cuộc! Còn xét nghiệm khoa học xác nhận bộ vảy đắt đỏ kia cấu tạo một trăm phần trăm từ chất sừng keratin y hệt móng tay và tóc người — chẳng hề có phép màu thần dược nào cả đâu! Hãy chung tay nói không với buôn bán tê tê để bảo vệ báu vật rừng xanh Việt Nam nhé!
```

**Whisper prompt:** `Tê Tê, Đặc Vụ Giáp Vảy, Cúc Phương, Manis javanica, keratin, móng tay, xương chậu, 40cm, 70 triệu, 200 ngàn, 20 phần trăm, sư tử`

**display_fix (chữ đọc → chữ hiện trên phụ đề):**

| Lời đọc | Phụ đề |
|---|---|
| Tập năm mươi sáu | Tập 56 |
| Tập năm mươi bảy | Tập 57 |
| năm mươi bảy | 57 |
| năm mươi sáu | 56 |
| hai mươi bốn giờ | 24 giờ |
| Hai mươi bốn giờ | 24 giờ |
| 0 giờ | 0 giờ |
| không giờ | 0 giờ |
| hai mươi phần trăm | 20% |
| bốn mươi xăng-ti-mét | 40cm |
| bảy mươi triệu | 70 triệu |
| hai trăm ngàn | 200.000 |
| hai trăm năm mươi ngàn | 250.000 |
| tám loài | 8 loài |
| hai loài | 2 loài |
| một năm | 1 năm |
| một con | 1 con |
| chín mươi lăm | 95 |
| ba trăm | 300 |
| một ngàn | 1.000 |
| hai ngàn | 2.000 |
| năm ki-lô-mét | 5km |
| ba mươi lăm | 35 |
| Tập ba mươi lăm | Tập 35 |
| hàng chục triệu | hàng chục triệu |
| hàng triệu năm | hàng triệu năm |
| không một | không 1 |
| Mười hai giờ | 12 giờ |
| mười hai giờ | 12 giờ |
| hàng trăm ngàn | hàng trăm ngàn |
| Một trăm phần trăm | 100% |
| một trăm phần trăm | 100% |
| Mười tám giờ | 18 giờ |
| mười tám giờ | 18 giờ |
| Mỗi năm một | Mỗi năm 1 |
| năm hai ngàn không trăm lẻ chín | năm 2009 |
| hai ngàn không trăm lẻ chín | 2009 |
| Tám loài | 8 loài |
| Bảy mươi triệu | 70 triệu |

## 4. Phân cảnh video dài — từng beat

Cột *Lời thoại lúc hình hiện* lấy từ `audio/long_words_fixed.json` (đúng những chữ giọng đọc nói khi hình trên màn hình). Sticker: `giá trị · nhãn · bên/y · target[x,y]` (tỉ lệ 0..1 trên ảnh gốc, là điểm mũi tên chỉ vào).

### scene01 · BẮT GẶP ĐẶC VỤ GIÁP VẢY · 98.0s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:12.5 (12.5s) | L01 | Chào mừng quý vị đến với bản tin điều tra đặc biệt 24 giờ từ Vườn Quốc gia Cúc Phương lúc 0 giờ đêm! Hôm nay tổ phóng viên hiện trường chúng tôi mang theo đèn pin hồng ngoại để bám theo một nhân vật cực kỳ kín tiếng chỉ hoạt động khi mặt trời lặn! | **LIVE 00:00** · bản tin đêm Cúc Phương · L/320 · [0.45, 0.5] | Khung cảnh bản tin đêm 0 giờ tại cổng Vườn Quốc gia Cúc Phương Việt Nam: anh phóng viên hiện trường đội nón tai bèo đeo ba lô cầm micro và máy quay đêm 24h cầm micro phỏng vấn cạnh đèn pin hồng ngoại và camera phát sáng xanh ngọc. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này. |
| b02 | 00:12.5–00:23.0 (10.5s) | L02 | Nhìn qua màn hình máy quay ban đêm kìa quý vị: đó là một sinh vật mặc bộ áo giáp vảy xếp chồng lên nhau lấp lánh như... một trái thông biết đi bằng hai chân sau giống hệt khủng long bạo chúa tí hon! |  | Qua khung kính ngắm hồng ngoại xanh lục: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng xuất hiện với dáng đi bằng hai chân sau lắc lư giống hệt một chú khủng long bạo chúa tí hon đáng yêu. |
| b03 | 00:23.0–00:31.9 (8.9s) | L03 | Xin trân trọng giới thiệu nhân vật chính của chiến dịch truyền hình trực tiếp hôm nay: Tê Tê, hay còn được tổ phóng viên chúng tôi đặt mật danh là Đặc Vụ Giáp Vảy! |  | chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng đứng thẳng oai vệ trên thảm lá rừng giữa ánh đèn rọi sân khấu, giơ ngón tay chào máy quay 24h. |
| b04 | 00:31.9–00:44.5 (12.6s) | L04 | Nếu nhìn lướt qua, nhiều người cứ tưởng Đặc Vụ Giáp Vảy là họ hàng gần của loài bò sát như thằn lằn hay cá sấu! Thế nhưng hồ sơ phân loại khoa học lại gây ngã ngửa: nó là ĐỘNG VẬT CÓ VÚ chính hiệu và là loài thú duy nhất trên Trái Đất khoác áo giáp vảy phủ kín toàn thân! |  | Bảng phân loại sinh học so sánh: thằn lằn và cá sấu bị gạch X đỏ, khẳng định chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng thuộc lớp ĐỘNG VẬT CÓ VÚ duy nhất mặc áo giáp vảy. |
| b05 | 00:44.5–00:58.3 (13.8s) | L05 | Trên thế giới hiện có 8 loài tê tê sinh sống rải rác ở châu Á và châu Phi, trong đó ngay tại Việt Nam của chúng ta có tới 2 loài quý hiếm là tê tê Java và tê tê vàng! Bộ áo giáp vảy màu nâu vàng kia nặng tới khoảng 20% tổng trọng lượng cơ thể! | **GIÁP 20%** · 8 loài tê tê thế giới · R/330 · [0.62, 0.5] | Bản đồ phân bố 8 loài tê tê châu Á - châu Phi làm nổi bật 2 loài quý ở Việt Nam kèm cân đo bộ giáp nặng 20% cơ thể chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng. |
| b06 | 00:58.3–01:05.5 (7.2s) | L06 | Anh phóng viên ơi, sao chú tê tê kia cứ chắp hai tay trước ngực bước bằng hai chân sau nhìn như con khủng long mi-ni ngộ nghĩnh thế kia ạ? |  | BÊN TRÁI bé con hoạt hình đội mũ thám hiểm cầm ống nhòm tròn mắt tò mò tò mò chỉ tay; BÊN PHẢI chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng bước bằng hai chân sau tay chắp trước ngực như chú khủng long mi-ni ngộ nghĩnh. |
| b07 | 01:05.5–01:16.5 (10.9s) | L07 | Bé con tinh mắt ghê! Khi đi tuần tra ban đêm, Đặc Vụ Giáp Vảy giữ chiếc đuôi mập mạp dài phía sau làm đối trọng thăng bằng, còn hai tay trước co gọn lên ngực để bảo vệ bộ móng vuốt đào đất siêu bén không bị cùn! |  | Sơ đồ trọng tâm cơ thể của chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng: chiếc đuôi dày nâng đối trọng giữ cân bằng trong khi hai chân trước co lên giữ bộ móng đào bới sắc bén. |
| b08 | 01:16.5–01:26.8 (10.3s) | L08 | Nhưng xót xa thay, đằng sau vẻ ngoài hiền khô lù đù đáng yêu ấy lại là một bi kịch chấn động toàn cầu: Đặc Vụ Giáp Vảy đang giữ kỷ lục buồn là loài thú hoang dã bị săn bắt và buôn lậu nhiều nhất trên thế giới! |  | Cảnh xót xa trong ánh đèn pin buồn: hình bóng chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng đứng cạnh biểu đồ cảnh báo đỏ loài thú bị buôn lậu số 1 hành tinh. |
| b09 | 01:26.8–01:38.0 (11.1s) | L08 | Hơn thế nữa, khả năng đào hầm của Đặc Vụ Giáp Vảy ấn tượng tới mức chúng có thể kiến tạo những đường hầm sâu nhiều mét dưới lòng đất rừng chỉ trong một đêm để làm phòng ngủ an toàn tránh nắng và kẻ thù ban ngày! |  | Cảnh xót xa trong ánh đèn pin buồn: hình bóng chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng đứng cạnh biểu đồ cảnh báo đỏ loài thú bị buôn lậu số 1 hành tinh. |

### scene02 · THỰC ĐƠN 70 TRIỆU CÔN TRÙNG · 97.0s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:11.0 (11.0s) | L09 | Đồng hồ điểm hai giờ sáng tại hiện trường rừng Cúc Phương, mời quý vị theo dõi Đặc Vụ Giáp Vảy bước vào bữa tiệc đêm khổng lồ! Đầu tiên, nó dùng cặp móng vuốt trước cứng như xà beng đào tung một ụ mối kiên cố chỉ trong vài nhát! |  | Đồng hồ chỉ 2 giờ sáng: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng vung cặp móng vuốt trước sắc như xà beng đào tung ụ đất tổ mối khổng lồ trong ánh đèn pin hổ phách. |
| b02 | 00:11.0–00:20.0 (9.0s) | L10 | Khi khoang tổ mối vừa nứt toác, hàng vạn con kiến và mối nhốn nháo tràn ra, cũng là lúc siêu vũ khí giải phẫu học kỳ dị bậc nhất hành tinh được kích hoạt! |  | Khoang tổ mối nứt toác phun ra hàng vạn chú kiến mối hoạt hình tí hon nhốn nháo tràn lên mặt đất trước ống kính camera đêm. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này. |
| b03 | 00:20.0–00:29.8 (9.8s) | L11 | Hãy nhìn chiếc LƯỠI của Đặc Vụ Giáp Vảy phóng ra từ chiếc miệng nhỏ xíu không 1 chiếc răng nào: nó dài tới 40cm — thậm chí ở nhiều loài tê tê còn dài hơn cả chiều dài thân mình cộng với đầu! | **LƯỠI 40CM** · dài hơn cả thân mình · L/330 · [0.55, 0.5] | Cận cảnh chiếc LƯỠI dính dài tới 40cm của chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng phóng vọt ra khỏi khuôn miệng hoàn toàn KHÔNG có răng như dây thun siêu dài. |
| b04 | 00:29.8–00:40.3 (10.5s) | L12 | Khoan đã! Cả ống kính quay phim gần như nín thở khi soi bản vẽ X-quang: vì quá dài nên gốc lưỡi của tê tê KHÔNG nằm trong miệng đâu mà chạy xuyên qua khoang ngực, cắm sâu tận xuống gần vùng XƯƠNG ỨC và XƯƠNG CHẬU! |  | Hình chụp X-quang giải phẫu trong suốt của chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng: đường ống gốc lưỡi chạy ngược xuyên qua khoang ngực xuống neo tận gần xương ức và xương chậu. |
| b05 | 00:40.3–00:47.5 (7.2s) | L13 | Bọc đầy chất nhầy dính như keo, chiếc lưỡi dẻo quẹo đó thò thụt liên tục với tốc độ tia chớp, quét sạch tới 200.000 con kiến | **70 TRIỆU** · kiến mối ăn mỗi năm · R/340 · [0.65, 0.52] | Thống kê bữa tiệc khổng lồ của chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng: chiếc lưỡi nhầy thò thụt cuốn sạch đĩa 200.000 kiến mối mỗi đêm và 70 triệu con mỗi năm. |
| b06 | 00:47.5–00:55.4 (7.9s) | L13 | và mối trong một đêm duy nhất! Tính cả 1 năm, mỗi chú Đặc Vụ Giáp Vảy đóng vai công nhân diệt sâu bọ cần mẫn nuốt trọn tới 70 triệu con côn trùng! |  | Thống kê bữa tiệc khổng lồ của chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng: chiếc lưỡi nhầy thò thụt cuốn sạch đĩa 200.000 kiến mối mỗi đêm và 70 triệu con mỗi năm. |
| b07 | 00:55.4–01:04.6 (9.2s) | L14 | Ủa anh phóng viên ơi, nếu trong miệng không có răng mà cứ nuốt chửng kiến sống thế, mấy con kiến kia chui vào kẽ vảy cắn đau hoặc bò vào tai vào mũi thì sao ạ? |  | BÊN TRÁI chú nhân vật hoạt hình ngơ ngác đội đèn pin soi kính lúp lên tổ kiến hỏi soi kính lúp lên bầy kiến bò; BÊN PHẢI mô hình cái đầu chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng giơ dấu hỏi chấm khi bầy kiến tiến sát mắt tai mũi. |
| b08 | 01:04.6–01:18.2 (13.7s) | L15 | Câu hỏi cực kỳ sắc sảo từ khán giả luôn! Trước khi chọc mũi vào tổ kiến hung hãn, Đặc Vụ Giáp Vảy kích hoạt chế độ đóng cửa pháo đài tự động: đôi mí mắt dày như da thuộc kéo sập xuống, còn các vòng cơ đặc biệt ở lỗ tai và lỗ mũi LẬP TỨC khép chặt kín mít như van tàu ngầm! |  | Chế độ khóa van sinh học của chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng: đôi mí mắt dày như da sập xuống và hai van cơ ở lỗ tai lỗ mũi khép chặt kín mít chặn đứng kiến bò. |
| b09 | 01:18.2–01:27.4 (9.1s) | L16 | Còn nếu vài chú kiến lỡ chui lọt xuống khe vảy thì sao? Nó chỉ cần ép sát các lớp vảy cứng khít lại kẹp bẹp lũ kiến lì lợm hoặc rung nhẹ lớp giáp vảy là rũ sạch bong không sót con nào! |  | chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng ép sát từng lớp vảy cứng khít lại rồi lắc nhẹ người đánh bật mấy chú kiến lì lợm bay văng xuống đất. |
| b10 | 01:27.4–01:37.0 (9.6s) | L17 | Và bí mật nhai thức ăn không cần răng nằm ngay ở dạ dày: Đặc Vụ Giáp Vảy chủ động nuốt thêm những viên sỏi nhỏ vào bụng để cùng lớp gai sừng cứng trong dạ dày xay nát lũ côn trùng thành sinh tố dinh dưỡng! |  | Phim X-quang dạ dày nghiền cơ học của chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng: bên trong bụng có lớp gai sừng cứng cùng những viên sỏi nhỏ đang nghiền nát xác côn trùng. |

### scene03 · QUẢ BÓNG GIÁP THÉP & BOM MÙI · 82.8s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:07.9 (7.9s) | L18 | Sáu giờ sáng chuẩn bị rút quân về hang ngủ thì bất ngờ báo động hiện trường reo lên: một kẻ săn mồi to lớn đang rình mò tiếp cận Đặc Vụ Giáp Vảy giữa khu rừng tối! |  | Báo động 6 giờ sáng: bóng đen một chú sư tử hoặc báo rừng to lớn rình mò áp sát phía sau chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng dưới rặng cây tối. |
| b02 | 00:07.9–00:18.4 (10.5s) | L19 | Không chạy trốn cũng chẳng gầm gừ hù dọa, Đặc Vụ Giáp Vảy lập tức thu đầu, cuộn tròn đuôi ôm lấy bụng và khóa chặt cơ thể thành một QUẢ BÓNG BỌC THÉP kín bưng không lộ bất kỳ điểm yếu nào! |  | chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng lập tức thu đầu rụt đuôi cuộn tròn thành một QUẢ BÓNG GIÁP THÉP kín bưng hoàn hảo nằm giữa đất rừng. |
| b03 | 00:18.4–00:27.6 (9.2s) | L20 | Tin nổi không quý vị: quả bóng vảy xếp lớp đan xen đó cứng tới mức ngay cả sư tử hay báo hoa mai châu Phi dùng hết sức cắn ngập răng cũng trượt lăn lông lốc chứ không thể mở nổi một khe hở! |  | Cảnh hài hước: chú sư tử hoạt hình hả miệng cắn thử quả bóng giáp chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng nhưng hàm răng bị trượt văng ra lắc đầu chào thua. |
| b04 | 00:27.6–00:37.1 (9.5s) | L21 | Chưa hết đâu nhé, ai dại dột thò chân hay mõm chạm vào mép quả bóng đang co giật kia sẽ lập tức lĩnh đủ! Toàn bộ mép dưới của những chiếc vảy tê tê được mài sắc bén như lưỡi dao cạo! |  | Phóng đại kính lúp vào mép dưới từng chiếc vảy của chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng: các cạnh vảy sắc lẹm lóe tia sáng thép hệt hàng trăm lưỡi dao cạo. |
| b05 | 00:37.1–00:48.3 (11.2s) | L22 | Khi gặp nguy hiểm, Đặc Vụ Giáp Vảy đột ngột xoay nhẹ cơ bắp khiến hàng trăm lưỡi dao sừng sắc lẹm cùng lúc khứa mạnh vào mũi hoặc bàn chân kẻ tấn công, biến phòng thủ thụ động thành đòn phản công khiến đối thủ chảy máu mặt mà bỏ chạy! |  | chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng xoay nhẹ cơ bắp khiến cạnh vảy sắc khứa thẳng vào chiếc mũi của kẻ săn mồi làm gã to xác giật lùi hốt hoảng bỏ chạy. |
| b06 | 00:48.3–01:01.1 (12.8s) | L23 | Ngoài lớp áo giáp cơ học đáng sợ, ngài còn giấu thêm một tuyệt chiêu sinh học mùi vị cực gắt nữa: giống hệt loài chồn hôi, dưới gốc đuôi của Đặc Vụ Giáp Vảy có hai tuyến tiết ra loại chất lỏng bốc mùi nồng nặc kinh khủng để xua đuổi những kẻ săn mồi quá lì lợm! |  | Cảnh hài hước: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng giơ bảng cảnh báo khí độc xanh lá xịt luồng mùi hôi dưới gốc đuôi khiến kẻ rượt đuổi bịt mũi chạy thục mạng. |
| b07 | 01:01.1–01:13.3 (12.2s) | L24 | Thậm chí nhờ khứu giác nhạy bén gấp nhiều lần thị giác yếu ớt, loài thú đêm này còn đánh dấu bản đồ lãnh thổ bằng nước tiểu và mùi hương đặc trưng trên thân cây, biến cả khu rừng đêm thành mạng lưới liên lạc ngầm không cần phát ra một tiếng động nào! |  | chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng dùng chiếc mũi nhạy bén đánh dấu bản đồ hương thơm dọc gốc cây rừng đêm tạo mạng liên lạc thầm lặng. |
| b08 | 01:13.3–01:22.8 (9.4s) | L25 | Ấy thế mà trớ trêu thay: chiêu cuộn tròn bất khả chiến bại trước nanh vuốt sư tử suốt hàng triệu năm qua... lại hóa thành điểm yếu chết người khi đối mặt với những kẻ săn trộm mang bao tải! |  | Sự tương phản đau lòng: quả bóng cuộn tròn thắng được sư tử nhưng lại nằm gọn lỏn trước chiếc bao tải tối màu của kẻ săn trộm. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này. |

### scene04 · VẢY TRIỆU ĐÔ CHỈ LÀ... MÓNG TAY! · 91.0s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:08.4 (8.4s) | L26 | 12 giờ trưa, bản tin chuyển sang phòng xét nghiệm hóa sinh để điều tra câu hỏi nhức nhối nhất khiến hàng trăm ngàn cá thể Đặc Vụ Giáp Vảy phải bỏ mạng oan uổng mỗi năm! |  | Bản tin 12 giờ trưa tại phòng xét nghiệm hóa sinh: hai đĩa cân lớn đặt chiếc vảy tê tê cạnh ống nghiệm phân tích phân tử. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này. |
| b02 | 00:08.4–00:20.9 (12.5s) | L27 | Trên thị trường chợ đen, người ta thổi phồng bộ vảy tê tê như một thứ 'thần dược' chữa bách bệnh giá lên tới hàng chục triệu đồng một ký! Vì lòng tham vô đáy đó mà những kẻ săn trộm chỉ việc nhặt nguyên quả bóng tê tê đang cuộn tròn bỏ vào bao tải đi bán! |  | Tin đồn chợ đen bị phóng đại thành bảng giá ảo hàng chục triệu đồng với chữ 'thần dược' giả bị kính lúp phóng viên gạch chéo đỏ X. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này. |
| b03 | 00:20.9–00:25.4 (4.5s) | L28 | Cô trợ lý ơi, kết quả phân tích phổ phân tử của mẫu vảy tê tê trên bàn cân đã có chưa ạ? |  | BÊN TRÁI là anh phóng viên hiện trường đội nón tai bèo đeo ba lô cầm micro và máy quay đêm 24h đặt câu hỏi; BÊN PHẢI là cô trợ lý phòng xét nghiệm hóa sinh mặc áo blouse cầm giũa móng tay và bảng phân tích keratin mặc blouse giơ kết quả máy quang phổ phân tử sáng rực. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này. |
| b04 | 00:25.4–00:36.7 (11.2s) | L29 | Có ngay rồi anh phóng viên ơi — đọc xong mà vừa buồn cười vừa xót xa! 100% bộ vảy đắt đỏ kia cấu tạo hoàn toàn từ chất đạm KERATIN... y hệt thành phần cấu tạo nên TÓC và MÓNG TAY của con người chúng ta! | **100% SỪNG** · y hệt móng tay người · L/330 · [0.5, 0.5] | Cú bẻ lái khoa học hài hước ở GIỮA: kết quả cho thấy vảy của chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng cấu tạo 100% từ chất KERATIN giống hệt sợi tóc và MÓNG TAY người! |
| b05 | 00:36.7–00:49.4 (12.8s) | L30 | Quý vị không nghe nhầm đâu: không hề có một nguyên tố ma thuật hay hoạt chất chữa ung thư nào ẩn trong lớp vảy đó cả! Bỏ hàng chục triệu đồng ra mua vảy tê tê về sắc uống về mặt khoa học chẳng khác gì bạn đang đi... nhai lại phần MÓNG TAY vừa cắt của chính mình! |  | So sánh hài hước trên bàn cân: TRÁI là đĩa vảy tê tê giá đắt bị gạch X; PHẢI là chiếc kềm bấm móng tay và ngón tay người cười ngặt nghẽo. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này. |
| b06 | 00:49.4–01:01.0 (11.6s) | L31 | Hơn thế nữa, y học hiện đại và hàng loạt hiệp hội y học cổ truyền chân chính trên thế giới đã chính thức gạch bỏ vảy tê tê khỏi danh mục dược liệu, đồng thời cảnh báo nguy cơ lây nhiễm mầm bệnh nguy hiểm khi tiêu thụ động vật hoang dã trái phép! |  | Cuốn sách y học chính thống gạch bỏ hình vảy sừng và đóng mộc đỏ cảnh báo mầm bệnh từ buôn bán động vật hoang dã. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này. |
| b07 | 01:01.0–01:14.2 (13.2s) | L32 | Nếu so với những liều thuốc giả mạo vô giá trị kia, giá trị thật sự của Đặc Vụ Giáp Vảy khi sống ngoài rừng xanh còn to lớn gấp ngàn lần: mỗi con ăn sạch 70 triệu con mối mỗi năm, giúp bảo vệ miễn phí cả cánh rừng già khỏi nạn mối mọt tàn phá! |  | chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng miệt mài diệt sạch 70 triệu con mối giúp bảo vệ tán rừng xanh tốt khỏe mạnh gấp ngàn lần giá trị giả tạo. |
| b08 | 01:14.2–01:22.3 (8.1s) | L33 | Chưa kể việc đào hang sâu giúp Đặc Vụ Giáp Vảy trở thành đội ngũ máy xới đất tự nhiên đưa oxy xuống tận tầng rễ cây cổ thụ! Các chiến dịch giải cứu và tuyên truyền bảo |  | chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng đội mũ công nhân đào đất tơi xốp đưa oxy xuống tầng rễ làm hàng cây rừng nở hoa xanh mướt. |
| b09 | 01:22.3–01:31.0 (8.7s) | L33 | tồn tại Việt Nam cùng quốc tế hiện đang kêu gọi chấm dứt hoàn toàn việc tiêu thụ sản phẩm từ tê tê để trả lại bầu trời bình yên cho những sinh vật hiền lành nhất cánh rừng đêm! |  | chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng đội mũ công nhân đào đất tơi xốp đưa oxy xuống tầng rễ làm hàng cây rừng nở hoa xanh mướt. |

### scene05 · TRUNG TÂM CỨU HỘ CÚC PHƯƠNG · 89.0s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:09.8 (9.8s) | L34 | 18 giờ chiều buông xuống trên trạm cứu hộ động vật quý hiếm tại Vườn Quốc gia Cúc Phương, cũng là lúc bản tin ghi lại khoảnh khắc ngọt ngào nhất trong hành trình 24 giờ hôm nay! |  | Hoàng hôn 18 giờ ấm áp tại Trạm Cứu hộ Động vật Hoang dã Vườn Quốc gia Cúc Phương Việt Nam tràn ngập màu xanh bình yên. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này. |
| b02 | 00:09.8–00:21.0 (11.3s) | L35 | Khi vừa mới chào đời, bé Đặc Vụ Giáp Vảy trông cực kỳ mong manh với đôi mắt chưa mở và bộ vảy còn mềm oặt trắng hồng như cao su non để không làm đau mẹ! Chỉ sau vài ngày tiếp xúc không khí, lớp vảy mềm ấy mới dần hóa sừng cứng cáp! |  | Bé chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng sơ sinh bé tí teo nằm ngoan ngoãn với bộ vảy trắng hồng mềm mịn như cao su non trước khi cứng cáp dần. |
| b03 | 00:21.0–00:33.3 (12.3s) | L36 | Nhìn lên phần gốc đuôi của tê tê mẹ kìa quý vị ơi: bé tê tê con bám chặt hai chân trước lên gốc đuôi rộng bản của mẹ để đi 'chuyến xe buýt miễn phí' xuyên rừng ban đêm! Nếu gặp nguy hiểm, mẹ lập tức cuộn tròn ôm gọn đứa con nhỏ vào chính giữa lõi an toàn! |  | Khoảnh khắc cực dễ thương: chú tê tê con bám chặt hai tay nhỏ lên gốc đuôi rộng của tê tê mẹ chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng đi chuyến xe buýt đêm xuyên rừng. |
| b04 | 00:33.3–00:47.3 (14.0s) | L37 | Này phóng viên ơi, sao ở Việt Nam mình bảo vệ tê tê vất vả thế, bộ loài này sinh sản chậm lắm à cháu? Dạ đúng rồi cụ ơi! Mỗi năm 1 cô tê tê mẹ thường chỉ sinh đúng một bé con duy nhất sau khoảng vài tháng mang thai, nuôi con bú tận bốn tháng trời mới bắt đầu tập ăn kiến! | **1 CON/NĂM** · sinh sản cực kỳ chậm · R/330 · [0.65, 0.5] | BÊN TRÁI là cụ già kiểm lâm râu trắng đội mũ bảo hộ rừng xanh kể chuyện bảo tồn đội mũ kiểm lâm ân cần hỏi; BÊN PHẢI là lịch năm chỉ có đúng 1 bông hoa tượng trưng 1 năm đẻ 1 con. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này. |
| b05 | 00:47.3–00:59.8 (12.5s) | L38 | Chính vì tốc độ đẻ chậm rì mà nuôi dưỡng vô cùng vất vả như thế nên chỉ một đợt săn trộm đi qua cũng khiến quần thể tê tê mất nhiều chục năm mới hồi phục nổi! Đặc biệt tê tê rất nhạy cảm với stress nên nuôi nhốt trong điều kiện kém thường rất khó sống sót! |  | Đồng hồ cát biểu thị mấy chục năm dài đằng đẵng mới phục hồi nổi quần thể chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng nếu bị suy giảm vì stress nuôi nhốt. |
| b06 | 00:59.8–01:13.0 (13.2s) | L39 | Thật đáng tự hào khi ngay tại Việt Nam, đội ngũ kiểm lâm và các bác sĩ thú y tại Trung tâm Bảo tồn Động vật Hoang dã ở Cúc Phương đã ngày đêm chăm sóc, điều trị thương tích và tái thả thành công hàng trăm cá thể tê tê trở lại rừng tự nhiên xanh thẳm! |  | Các bác sĩ thú y và kiểm lâm Cúc Phương Việt Nam mở lồng cứu hộ thả nhiều chú chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng khỏe mạnh tung tăng trở về rừng xanh. |
| b07 | 01:13.0–01:20.6 (7.6s) | L40 | Chính ánh đèn pin nhỏ bé của những con người thầm lặng ấy đang giữ lại nhịp thở cho Đặc Vụ Giáp Vảy trên chính quê hương Việt Nam! Mỗi chú tê |  | Ánh đèn pin ấm áp của người giữ rừng soi đường cho chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng bước đi bình yên giữa đại ngàn Cúc Phương. |
| b08 | 01:20.6–01:29.0 (8.4s) | L40 | tê khỏe mạnh khi được trả về rừng già Cúc Phương đều được gắn chíp theo dõi khoa học nhẹ tênh nhằm bảo đảm chúng hòa nhập an toàn với ngôi nhà thiên nhiên rộng lớn! |  | Ánh đèn pin ấm áp của người giữ rừng soi đường cho chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng bước đi bình yên giữa đại ngàn Cúc Phương. |

### scene06 · KẾT THÚC 24H & BÓNG ĐEN ĐẠI DƯƠNG TẬP 57 · 66.2s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:08.0 (8.0s) | L41 | Ánh bình minh khép lại bản tin 24 giờ tại Vườn Quốc gia Cúc Phương khi Đặc Vụ Giáp Vảy chui gọn vào hang ngủ sau một đêm dọn sạch 200.000 con mối! |  | Ánh bình minh 24 giờ rực sáng cánh rừng Cúc Phương khi chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng vẫy tay chào máy quay trước khi chui gọn vào hang nghỉ ngơi. |
| b02 | 00:08.0–00:16.8 (8.8s) | L41 | Câu chuyện của loài thú khoác giáp móng tay dạy ta hiểu rằng: thiên nhiên không tạo ra 'thần dược' để con người tàn sát, mà tạo ra những mắt xích kỳ diệu giữ cân bằng cho cả cánh rừng! |  | Ánh bình minh 24 giờ rực sáng cánh rừng Cúc Phương khi chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng vẫy tay chào máy quay trước khi chui gọn vào hang nghỉ ngơi. |
| b03 | 00:16.8–00:28.9 (12.1s) | L42 | Nếu gặp bài đăng rao bán động vật hoang dã trái phép trên mạng xã hội, bạn sẵn sàng bấm báo cáo hay gọi đường dây nóng bảo vệ thiên nhiên chứ? Hãy chia sẻ suy nghĩ của bạn ở phần bình luận để lan tỏa thông điệp bảo tồn tại Việt Nam nhé! |  | Biểu tượng bàn tay bảo vệ rừng xanh và điện thoại bấm báo cáo bảo vệ động vật hoang dã Việt Nam phát sáng rực rỡ. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này. |
| b04 | 00:28.9–00:36.7 (7.8s) | L43 | KHOAN ĐÃ! Cáp tín hiệu truyền hình thể thao ngoài khơi vừa cắt ngang sóng trường quay để chuẩn bị tường thuật trận cầu sinh tử Tập 57! Dưới làn nước xanh thẫm ngoài |  | Cảnh teaser Tập 57 cực kỳ bí ẩn: ngoài khơi đảo Farallon và biển Nam Phi tối sầm nổi lên BÓNG ĐEN SÁT THỦ ĐẠI DƯƠNG khổng lồ với vây lưng tam giác sắc bén kèm dấu hỏi chấm vàng. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này. |
| b05 | 00:36.7–00:44.9 (8.2s) | L43 | đảo Farallon và bờ biển Nam Phi đang nổi lên một BÓNG ĐEN SÁT THỦ ĐẠI DƯƠNG nổi tiếng đáng sợ nhất màn ảnh với hai hàng răng tam giác khổng lồ! |  | Cảnh teaser Tập 57 cực kỳ bí ẩn: ngoài khơi đảo Farallon và biển Nam Phi tối sầm nổi lên BÓNG ĐEN SÁT THỦ ĐẠI DƯƠNG khổng lồ với vây lưng tam giác sắc bén kèm dấu hỏi chấm vàng. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này. |
| b06 | 00:44.9–00:55.2 (10.3s) | L44 | Thế nhưng cú sốc lịch sử từng ghi nhận bằng thiết bị định vị năm 2009 cho thấy hung thần nặng hàng tấn này đã lập tức BỎ CHẠY BIỆT TĂM nhiều tháng trời... chỉ vì thoáng thấy đôi vây lưng |  | Cảnh teaser Tập 57: BÓNG ĐEN SÁT THỦ VÂY TAM GIÁC hoảng hốt bỏ chạy biệt tăm ngay khi thấy hai bóng đen trắng Tập 35 và thiết bị định vị lật ngửa kèm dấu hỏi lớn. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này. |
| b07 | 00:55.2–01:06.2 (10.9s) | L44 | đen trắng khổng lồ của đội quân Tập 35! Thậm chí ở Nam Phi còn có cặp sát thủ tinh ranh biết lật ngửa nó để moi đúng lá gan giàu năng lượng! Bạn đoán xem bị cáo vây tam giác Tập 57 là ai? Bình luận ngay nhé! |  | Cảnh teaser Tập 57: BÓNG ĐEN SÁT THỦ VÂY TAM GIÁC hoảng hốt bỏ chạy biệt tăm ngay khi thấy hai bóng đen trắng Tập 35 và thiết bị định vị lật ngửa kèm dấu hỏi lớn. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này. |

## 5. Phân cảnh Shorts — từng beat

Banner: **VẢY TRIỆU ĐÔ GIỐNG HỆT / MÓNG TAY BẠN?!** · giọng 40.6s + đệm 1.5s

| Beat | Bắt đầu | Ảnh | Lời thoại | Sticker |
|---|---|---|---|---|
| s01 | 00:00.0 | S01 | Chiếc vảy từng bị săn lùng làm thần dược giá hàng chục triệu đồng một ký... |  |
| s02 | 00:03.9 | S02 | hóa ra lại giống hệt MÓNG TAY của chính bạn! | **KERATIN** · giống hệt móng tay bạn · L/580 · [0.5, 0.5] |
| s03 | 00:06.3 | S03 | Kẻ đang giữ kỷ lục bị buôn lậu nhiều nhất hành tinh ấy chính là Tê Tê — loài thú có vú duy nhất mặc áo giáp vảy phủ kín người! |  |
| s04 | 00:12.7 | S04 | Điều điên rồ là dù không có một chiếc răng nào, Tê Tê vẫn nuốt tới 70 triệu | **LƯỠI 40CM** · ăn 70 triệu côn trùng · R/600 · [0.5, 0.5] |
| s05 | 00:16.6 | S04b | con kiến mối mỗi năm nhờ chiếc lưỡi dài 40cm có gốc cắm sâu tận... xương chậu! |  |
| s06 | 00:20.9 | S05 | Khi gặp sư tử đói, nó chỉ cần cuộn tròn |  |
| s07 | 00:24.1 | S05b | thành quả bóng giáp thép bén như dao cạo khiến chúa sơn lâm phải gãy nanh bỏ cuộc! |  |
| s08 | 00:28.0 | S06 | Còn xét nghiệm khoa học xác nhận bộ vảy đắt đỏ kia cấu tạo 100% từ chất |  |
| s09 | 00:31.9 | S06b | sừng keratin y hệt móng tay và tóc người — chẳng hề có phép màu thần dược nào cả đâu! |  |
| s10 | 00:36.5 | S07 | Hãy chung tay nói không với buôn bán tê tê để bảo vệ báu vật rừng xanh Việt Nam nhé! |  |

## 6. Prompt Gemini đầy đủ (nguyên văn đã gửi)

<details><summary>L01</summary>

```text
HÌNH L01 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chào mừng quý vị đến với bản tin điều tra đặc biệt 24 giờ từ Vườn Quốc gia Cúc Phương lúc 0 giờ đêm! Hôm nay tổ phóng viên hiện trường chúng tôi mang theo đèn pin hồng ngoại để bám theo một nhân vật cực kỳ kín tiếng chỉ hoạt động khi mặt trời lặn!". Bố cục: Khung cảnh bản tin đêm 0 giờ tại cổng Vườn Quốc gia Cúc Phương Việt Nam: anh phóng viên hiện trường đội nón tai bèo đeo ba lô cầm micro và máy quay đêm 24h cầm micro phỏng vấn cạnh đèn pin hồng ngoại và camera phát sáng xanh ngọc. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này.
```
</details>

<details><summary>L02</summary>

```text
HÌNH L02 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhìn qua màn hình máy quay ban đêm kìa quý vị: đó là một sinh vật mặc bộ áo giáp vảy xếp chồng lên nhau lấp lánh như... một trái thông biết đi bằng hai chân sau giống hệt khủng long bạo chúa tí hon!". Bố cục: Qua khung kính ngắm hồng ngoại xanh lục: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng xuất hiện với dáng đi bằng hai chân sau lắc lư giống hệt một chú khủng long bạo chúa tí hon đáng yêu.
```
</details>

<details><summary>L03</summary>

```text
HÌNH L03 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Xin trân trọng giới thiệu nhân vật chính của chiến dịch truyền hình trực tiếp hôm nay: Tê Tê, hay còn được tổ phóng viên chúng tôi đặt mật danh là Đặc Vụ Giáp Vảy!". Bố cục: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng đứng thẳng oai vệ trên thảm lá rừng giữa ánh đèn rọi sân khấu, giơ ngón tay chào máy quay 24h.
```
</details>

<details><summary>L04</summary>

```text
HÌNH L04 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu nhìn lướt qua, nhiều người cứ tưởng Đặc Vụ Giáp Vảy là họ hàng gần của loài bò sát như thằn lằn hay cá sấu! Thế nhưng hồ sơ phân loại khoa học lại gây ngã ngửa: nó là ĐỘNG VẬT CÓ VÚ chính hiệu và là loài thú duy nhất trên Trái Đất khoác áo giáp vảy phủ kín toàn thân!". Bố cục: Bảng phân loại sinh học so sánh: thằn lằn và cá sấu bị gạch X đỏ, khẳng định chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng thuộc lớp ĐỘNG VẬT CÓ VÚ duy nhất mặc áo giáp vảy.
```
</details>

<details><summary>L05</summary>

```text
HÌNH L05 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trên thế giới hiện có 8 loài tê tê sinh sống rải rác ở châu Á và châu Phi, trong đó ngay tại Việt Nam của chúng ta có tới 2 loài quý hiếm là tê tê Java và tê tê vàng! Bộ áo giáp vảy màu nâu vàng kia nặng tới khoảng 20% tổng trọng lượng cơ thể!". Bố cục: Bản đồ phân bố 8 loài tê tê châu Á - châu Phi làm nổi bật 2 loài quý ở Việt Nam kèm cân đo bộ giáp nặng 20% cơ thể chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng.
```
</details>

<details><summary>L06</summary>

```text
HÌNH L06 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Anh phóng viên ơi, sao chú tê tê kia cứ chắp hai tay trước ngực bước bằng hai chân sau nhìn như con khủng long mi-ni ngộ nghĩnh thế kia ạ?". Bố cục: BÊN TRÁI bé con hoạt hình đội mũ thám hiểm cầm ống nhòm tròn mắt tò mò tò mò chỉ tay; BÊN PHẢI chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng bước bằng hai chân sau tay chắp trước ngực như chú khủng long mi-ni ngộ nghĩnh.
```
</details>

<details><summary>L07</summary>

```text
HÌNH L07 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bé con tinh mắt ghê! Khi đi tuần tra ban đêm, Đặc Vụ Giáp Vảy giữ chiếc đuôi mập mạp dài phía sau làm đối trọng thăng bằng, còn hai tay trước co gọn lên ngực để bảo vệ bộ móng vuốt đào đất siêu bén không bị cùn!". Bố cục: Sơ đồ trọng tâm cơ thể của chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng: chiếc đuôi dày nâng đối trọng giữ cân bằng trong khi hai chân trước co lên giữ bộ móng đào bới sắc bén.
```
</details>

<details><summary>L08</summary>

```text
HÌNH L08 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng xót xa thay, đằng sau vẻ ngoài hiền khô lù đù đáng yêu ấy lại là một bi kịch chấn động toàn cầu: Đặc Vụ Giáp Vảy đang giữ kỷ lục buồn là loài thú hoang dã bị săn bắt và buôn lậu nhiều nhất trên thế giới! Hơn thế nữa, khả năng đào hầm của Đặc Vụ Giáp Vảy ấn tượng tới mức chúng có thể kiến tạo những đường hầm sâu nhiều mét dưới lòng đất rừng chỉ trong một đêm để làm phòng ngủ an toàn tránh nắng và kẻ thù ban ngày!". Bố cục: Cảnh xót xa trong ánh đèn pin buồn: hình bóng chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng đứng cạnh biểu đồ cảnh báo đỏ loài thú bị buôn lậu số 1 hành tinh.
```
</details>

<details><summary>L09</summary>

```text
HÌNH L09 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đồng hồ điểm hai giờ sáng tại hiện trường rừng Cúc Phương, mời quý vị theo dõi Đặc Vụ Giáp Vảy bước vào bữa tiệc đêm khổng lồ! Đầu tiên, nó dùng cặp móng vuốt trước cứng như xà beng đào tung một ụ mối kiên cố chỉ trong vài nhát!". Bố cục: Đồng hồ chỉ 2 giờ sáng: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng vung cặp móng vuốt trước sắc như xà beng đào tung ụ đất tổ mối khổng lồ trong ánh đèn pin hổ phách.
```
</details>

<details><summary>L10</summary>

```text
HÌNH L10 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi khoang tổ mối vừa nứt toác, hàng vạn con kiến và mối nhốn nháo tràn ra, cũng là lúc siêu vũ khí giải phẫu học kỳ dị bậc nhất hành tinh được kích hoạt!". Bố cục: Khoang tổ mối nứt toác phun ra hàng vạn chú kiến mối hoạt hình tí hon nhốn nháo tràn lên mặt đất trước ống kính camera đêm. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này.
```
</details>

<details><summary>L11</summary>

```text
HÌNH L11 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy nhìn chiếc LƯỠI của Đặc Vụ Giáp Vảy phóng ra từ chiếc miệng nhỏ xíu không 1 chiếc răng nào: nó dài tới 40cm — thậm chí ở nhiều loài tê tê còn dài hơn cả chiều dài thân mình cộng với đầu!". Bố cục: Cận cảnh chiếc LƯỠI dính dài tới 40cm của chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng phóng vọt ra khỏi khuôn miệng hoàn toàn KHÔNG có răng như dây thun siêu dài.
```
</details>

<details><summary>L12</summary>

```text
HÌNH L12 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã! Cả ống kính quay phim gần như nín thở khi soi bản vẽ X-quang: vì quá dài nên gốc lưỡi của tê tê KHÔNG nằm trong miệng đâu mà chạy xuyên qua khoang ngực, cắm sâu tận xuống gần vùng XƯƠNG ỨC và XƯƠNG CHẬU!". Bố cục: Hình chụp X-quang giải phẫu trong suốt của chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng: đường ống gốc lưỡi chạy ngược xuyên qua khoang ngực xuống neo tận gần xương ức và xương chậu.
```
</details>

<details><summary>L13</summary>

```text
HÌNH L13 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bọc đầy chất nhầy dính như keo, chiếc lưỡi dẻo quẹo đó thò thụt liên tục với tốc độ tia chớp, quét sạch tới 200.000 con kiến và mối trong một đêm duy nhất! Tính cả 1 năm, mỗi chú Đặc Vụ Giáp Vảy đóng vai công nhân diệt sâu bọ cần mẫn nuốt trọn tới 70 triệu con côn trùng!". Bố cục: Thống kê bữa tiệc khổng lồ của chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng: chiếc lưỡi nhầy thò thụt cuốn sạch đĩa 200.000 kiến mối mỗi đêm và 70 triệu con mỗi năm.
```
</details>

<details><summary>L14</summary>

```text
HÌNH L14 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ủa anh phóng viên ơi, nếu trong miệng không có răng mà cứ nuốt chửng kiến sống thế, mấy con kiến kia chui vào kẽ vảy cắn đau hoặc bò vào tai vào mũi thì sao ạ?". Bố cục: BÊN TRÁI chú nhân vật hoạt hình ngơ ngác đội đèn pin soi kính lúp lên tổ kiến hỏi soi kính lúp lên bầy kiến bò; BÊN PHẢI mô hình cái đầu chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng giơ dấu hỏi chấm khi bầy kiến tiến sát mắt tai mũi.
```
</details>

<details><summary>L15</summary>

```text
HÌNH L15 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Câu hỏi cực kỳ sắc sảo từ khán giả luôn! Trước khi chọc mũi vào tổ kiến hung hãn, Đặc Vụ Giáp Vảy kích hoạt chế độ đóng cửa pháo đài tự động: đôi mí mắt dày như da thuộc kéo sập xuống, còn các vòng cơ đặc biệt ở lỗ tai và lỗ mũi LẬP TỨC khép chặt kín mít như van tàu ngầm!". Bố cục: Chế độ khóa van sinh học của chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng: đôi mí mắt dày như da sập xuống và hai van cơ ở lỗ tai lỗ mũi khép chặt kín mít chặn đứng kiến bò.
```
</details>

<details><summary>L16</summary>

```text
HÌNH L16 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Còn nếu vài chú kiến lỡ chui lọt xuống khe vảy thì sao? Nó chỉ cần ép sát các lớp vảy cứng khít lại kẹp bẹp lũ kiến lì lợm hoặc rung nhẹ lớp giáp vảy là rũ sạch bong không sót con nào!". Bố cục: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng ép sát từng lớp vảy cứng khít lại rồi lắc nhẹ người đánh bật mấy chú kiến lì lợm bay văng xuống đất.
```
</details>

<details><summary>L17</summary>

```text
HÌNH L17 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và bí mật nhai thức ăn không cần răng nằm ngay ở dạ dày: Đặc Vụ Giáp Vảy chủ động nuốt thêm những viên sỏi nhỏ vào bụng để cùng lớp gai sừng cứng trong dạ dày xay nát lũ côn trùng thành sinh tố dinh dưỡng!". Bố cục: Phim X-quang dạ dày nghiền cơ học của chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng: bên trong bụng có lớp gai sừng cứng cùng những viên sỏi nhỏ đang nghiền nát xác côn trùng.
```
</details>

<details><summary>L18</summary>

```text
HÌNH L18 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sáu giờ sáng chuẩn bị rút quân về hang ngủ thì bất ngờ báo động hiện trường reo lên: một kẻ săn mồi to lớn đang rình mò tiếp cận Đặc Vụ Giáp Vảy giữa khu rừng tối!". Bố cục: Báo động 6 giờ sáng: bóng đen một chú sư tử hoặc báo rừng to lớn rình mò áp sát phía sau chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng dưới rặng cây tối.
```
</details>

<details><summary>L19</summary>

```text
HÌNH L19 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không chạy trốn cũng chẳng gầm gừ hù dọa, Đặc Vụ Giáp Vảy lập tức thu đầu, cuộn tròn đuôi ôm lấy bụng và khóa chặt cơ thể thành một QUẢ BÓNG BỌC THÉP kín bưng không lộ bất kỳ điểm yếu nào!". Bố cục: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng lập tức thu đầu rụt đuôi cuộn tròn thành một QUẢ BÓNG GIÁP THÉP kín bưng hoàn hảo nằm giữa đất rừng.
```
</details>

<details><summary>L20</summary>

```text
HÌNH L20 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tin nổi không quý vị: quả bóng vảy xếp lớp đan xen đó cứng tới mức ngay cả sư tử hay báo hoa mai châu Phi dùng hết sức cắn ngập răng cũng trượt lăn lông lốc chứ không thể mở nổi một khe hở!". Bố cục: Cảnh hài hước: chú sư tử hoạt hình hả miệng cắn thử quả bóng giáp chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng nhưng hàm răng bị trượt văng ra lắc đầu chào thua.
```
</details>

<details><summary>L21</summary>

```text
HÌNH L21 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa hết đâu nhé, ai dại dột thò chân hay mõm chạm vào mép quả bóng đang co giật kia sẽ lập tức lĩnh đủ! Toàn bộ mép dưới của những chiếc vảy tê tê được mài sắc bén như lưỡi dao cạo!". Bố cục: Phóng đại kính lúp vào mép dưới từng chiếc vảy của chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng: các cạnh vảy sắc lẹm lóe tia sáng thép hệt hàng trăm lưỡi dao cạo.
```
</details>

<details><summary>L22</summary>

```text
HÌNH L22 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi gặp nguy hiểm, Đặc Vụ Giáp Vảy đột ngột xoay nhẹ cơ bắp khiến hàng trăm lưỡi dao sừng sắc lẹm cùng lúc khứa mạnh vào mũi hoặc bàn chân kẻ tấn công, biến phòng thủ thụ động thành đòn phản công khiến đối thủ chảy nước màu mặt mà bỏ chạy!". Bố cục: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng xoay nhẹ cơ bắp khiến cạnh vảy sắc khứa thẳng vào chiếc mũi của kẻ săn mồi làm gã to xác giật lùi hốt hoảng bỏ chạy.
```
</details>

<details><summary>L23</summary>

```text
HÌNH L23 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngoài lớp áo giáp cơ học đáng sợ, ngài còn giấu thêm một tuyệt chiêu sinh học mùi vị cực gắt nữa: giống hệt loài chồn hôi, dưới gốc đuôi của Đặc Vụ Giáp Vảy có hai tuyến tiết ra loại chất lỏng bốc mùi nồng nặc kinh khủng để xua đuổi những kẻ săn mồi quá lì lợm!". Bố cục: Cảnh hài hước: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng giơ bảng cảnh báo khí độc xanh lá xịt luồng mùi hôi dưới gốc đuôi khiến kẻ rượt đuổi bịt mũi chạy thục mạng.
```
</details>

<details><summary>L24</summary>

```text
HÌNH L24 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí nhờ khứu giác nhạy bén gấp nhiều lần thị giác yếu ớt, loài thú đêm này còn đánh dấu bản đồ lãnh thổ bằng nước tiểu và mùi hương đặc trưng trên thân cây, biến cả khu rừng đêm thành mạng lưới liên lạc ngầm không cần phát ra một tiếng động nào!". Bố cục: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng dùng chiếc mũi nhạy bén đánh dấu bản đồ hương thơm dọc gốc cây rừng đêm tạo mạng liên lạc thầm lặng.
```
</details>

<details><summary>L25</summary>

```text
HÌNH L25 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ấy thế mà trớ trêu thay: chiêu cuộn tròn bất khả chiến bại trước nanh vuốt sư tử suốt hàng triệu năm qua... lại hóa thành điểm yếu chết người khi đối mặt với những kẻ săn trộm mang bao tải!". Bố cục: Sự tương phản đau lòng: quả bóng cuộn tròn thắng được sư tử nhưng lại nằm gọn lỏn trước chiếc bao tải tối màu của kẻ săn trộm. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này.
```
</details>

<details><summary>L26</summary>

```text
HÌNH L26 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "12 giờ trưa, bản tin chuyển sang phòng xét nghiệm hóa sinh để điều tra câu hỏi nhức nhối nhất khiến hàng trăm ngàn cá thể Đặc Vụ Giáp Vảy phải bỏ mạng oan uổng mỗi năm!". Bố cục: Bản tin 12 giờ trưa tại phòng xét nghiệm hóa sinh: hai đĩa cân lớn đặt chiếc vảy tê tê cạnh ống nghiệm phân tích phân tử. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này.
```
</details>

<details><summary>L27</summary>

```text
HÌNH L27 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trên thị trường chợ đen, người ta thổi phồng bộ vảy tê tê như một thứ 'thần dược' chữa bách bệnh giá lên tới hàng chục triệu đồng một ký! Vì lòng tham vô đáy đó mà những kẻ săn trộm chỉ việc nhặt nguyên quả bóng tê tê đang cuộn tròn bỏ vào bao tải đi bán!". Bố cục: Tin đồn chợ đen bị phóng đại thành bảng giá ảo hàng chục triệu đồng với chữ 'thần dược' giả bị kính lúp phóng viên gạch chéo đỏ X. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này.
```
</details>

<details><summary>L28</summary>

```text
HÌNH L28 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cô trợ lý ơi, kết quả phân tích phổ phân tử của mẫu vảy tê tê trên bàn cân đã có chưa ạ?". Bố cục: BÊN TRÁI là anh phóng viên hiện trường đội nón tai bèo đeo ba lô cầm micro và máy quay đêm 24h đặt câu hỏi; BÊN PHẢI là cô trợ lý phòng xét nghiệm hóa sinh mặc áo blouse cầm giũa móng tay và bảng phân tích keratin mặc blouse giơ kết quả máy quang phổ phân tử sáng rực. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này.
```
</details>

<details><summary>L29</summary>

```text
HÌNH L29 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Có ngay rồi anh phóng viên ơi — đọc xong mà vừa buồn cười vừa xót xa! 100% bộ vảy đắt đỏ kia cấu tạo hoàn toàn từ chất đạm KERATIN... y hệt thành phần cấu tạo nên TÓC và MÓNG TAY của con người chúng ta!". Bố cục: Cú bẻ lái khoa học hài hước ở GIỮA: kết quả cho thấy vảy của chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng cấu tạo 100% từ chất KERATIN giống hệt sợi tóc và MÓNG TAY người!
```
</details>

<details><summary>L30</summary>

```text
HÌNH L30 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Quý vị không nghe nhầm đâu: không hề có một nguyên tố ma thuật hay hoạt chất chữa ung thư nào ẩn trong lớp vảy đó cả! Bỏ hàng chục triệu đồng ra mua vảy tê tê về sắc uống về mặt khoa học chẳng khác gì bạn đang đi... nhai lại phần MÓNG TAY vừa cắt của chính mình!". Bố cục: So sánh hài hước trên bàn cân: TRÁI là đĩa vảy tê tê giá đắt bị gạch X; PHẢI là chiếc kềm bấm móng tay và ngón tay người cười ngặt nghẽo. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này.
```
</details>

<details><summary>L31</summary>

```text
HÌNH L31 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hơn thế nữa, y học hiện đại và hàng loạt hiệp hội y học cổ truyền chân chính trên thế giới đã chính thức gạch bỏ vảy tê tê khỏi danh mục dược liệu, đồng thời cảnh báo nguy cơ lây nhiễm mầm bệnh nguy hiểm khi tiêu thụ động vật hoang dã trái phép!". Bố cục: Cuốn sách y học chính thống gạch bỏ hình vảy sừng và đóng mộc đỏ cảnh báo mầm bệnh từ buôn bán động vật hoang dã. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này.
```
</details>

<details><summary>L32</summary>

```text
HÌNH L32 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu so với những liều thuốc giả mạo vô giá trị kia, giá trị thật sự của Đặc Vụ Giáp Vảy khi sống ngoài rừng xanh còn to lớn gấp ngàn lần: mỗi con ăn sạch 70 triệu con mối mỗi năm, giúp bảo vệ miễn phí cả cánh rừng già khỏi nạn mối mọt tàn phá!". Bố cục: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng miệt mài diệt sạch 70 triệu con mối giúp bảo vệ tán rừng xanh tốt khỏe mạnh gấp ngàn lần giá trị giả tạo.
```
</details>

<details><summary>L33</summary>

```text
HÌNH L33 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa kể việc đào hang sâu giúp Đặc Vụ Giáp Vảy trở thành đội ngũ máy xới đất tự nhiên đưa oxy xuống tận tầng rễ cây cổ thụ! Các chiến dịch giải cứu và tuyên truyền bảo tồn tại Việt Nam cùng quốc tế hiện đang kêu gọi chấm dứt hoàn toàn việc tiêu thụ sản phẩm từ tê tê để trả lại bầu trời bình yên cho những sinh vật hiền lành nhất cánh rừng đêm!". Bố cục: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng đội mũ công nhân đào đất tơi xốp đưa oxy xuống tầng rễ làm hàng cây rừng nở hoa xanh mướt.
```
</details>

<details><summary>L34</summary>

```text
HÌNH L34 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "18 giờ chiều buông xuống trên trạm cứu hộ động vật quý hiếm tại Vườn Quốc gia Cúc Phương, cũng là lúc bản tin ghi lại khoảnh khắc ngọt ngào nhất trong hành trình 24 giờ hôm nay!". Bố cục: Hoàng hôn 18 giờ ấm áp tại Trạm Cứu hộ Động vật Hoang dã Vườn Quốc gia Cúc Phương Việt Nam tràn ngập màu xanh bình yên. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này.
```
</details>

<details><summary>L35</summary>

```text
HÌNH L35 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi vừa mới chào đời, bé Đặc Vụ Giáp Vảy trông cực kỳ mong manh với đôi mắt chưa mở và bộ vảy còn mềm oặt trắng hồng như cao su non để không làm đau mẹ! Chỉ sau vài ngày tiếp xúc không khí, lớp vảy mềm ấy mới dần hóa sừng cứng cáp!". Bố cục: Bé chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng sơ sinh bé tí teo nằm ngoan ngoãn với bộ vảy trắng hồng mềm mịn như cao su non trước khi cứng cáp dần.
```
</details>

<details><summary>L36</summary>

```text
HÌNH L36 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhìn lên phần gốc đuôi của tê tê mẹ kìa quý vị ơi: bé tê tê con bám chặt hai chân trước lên gốc đuôi rộng bản của mẹ để đi 'chuyến xe buýt miễn phí' xuyên rừng ban đêm! Nếu gặp nguy hiểm, mẹ lập tức cuộn tròn ôm gọn đứa con nhỏ vào chính giữa lõi an toàn!". Bố cục: Khoảnh khắc cực dễ thương: chú tê tê con bám chặt hai tay nhỏ lên gốc đuôi rộng của tê tê mẹ chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng đi chuyến xe buýt đêm xuyên rừng.
```
</details>

<details><summary>L37</summary>

```text
HÌNH L37 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Này phóng viên ơi, sao ở Việt Nam mình bảo vệ tê tê vất vả thế, bộ loài này sinh sản chậm lắm à cháu? Dạ đúng rồi cụ ơi! Mỗi năm 1 cô tê tê mẹ thường chỉ sinh đúng một bé con duy nhất sau khoảng vài tháng mang thai, nuôi con bú tận bốn tháng trời mới bắt đầu tập ăn kiến!". Bố cục: BÊN TRÁI là cụ già kiểm lâm râu trắng đội mũ bảo hộ rừng xanh kể chuyện bảo tồn đội mũ kiểm lâm ân cần hỏi; BÊN PHẢI là lịch năm chỉ có đúng 1 bông hoa tượng trưng 1 năm đẻ 1 con. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này.
```
</details>

<details><summary>L38</summary>

```text
HÌNH L38 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chính vì tốc độ đẻ chậm rì mà nuôi dưỡng vô cùng vất vả như thế nên chỉ một đợt săn trộm đi qua cũng khiến quần thể tê tê mất nhiều chục năm mới hồi phục nổi! Đặc biệt tê tê rất nhạy cảm với stress nên nuôi nhốt trong điều kiện kém thường rất khó sống sót!". Bố cục: Đồng hồ cát biểu thị mấy chục năm dài đằng đẵng mới phục hồi nổi quần thể chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng nếu bị suy giảm vì stress nuôi nhốt.
```
</details>

<details><summary>L39</summary>

```text
HÌNH L39 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thật đáng tự hào khi ngay tại Việt Nam, đội ngũ kiểm lâm và các bác sĩ thú y tại Trung tâm Bảo tồn Động vật Hoang dã ở Cúc Phương đã ngày đêm chăm sóc, điều trị thương tích và tái thả thành công hàng trăm cá thể tê tê trở lại rừng tự nhiên xanh thẳm!". Bố cục: Các bác sĩ thú y và kiểm lâm Cúc Phương Việt Nam mở lồng cứu hộ thả nhiều chú chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng khỏe mạnh tung tăng trở về rừng xanh.
```
</details>

<details><summary>L40</summary>

```text
HÌNH L40 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chính ánh đèn pin nhỏ bé của những con người thầm lặng ấy đang giữ lại nhịp thở cho Đặc Vụ Giáp Vảy trên chính quê hương Việt Nam! Mỗi chú tê tê khỏe mạnh khi được trả về rừng già Cúc Phương đều được gắn chíp theo dõi khoa học nhẹ tênh nhằm bảo đảm chúng hòa nhập an toàn với ngôi nhà thiên nhiên rộng lớn!". Bố cục: Ánh đèn pin ấm áp của người giữ rừng soi đường cho chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng bước đi bình yên giữa đại ngàn Cúc Phương.
```
</details>

<details><summary>L41</summary>

```text
HÌNH L41 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ánh bình minh khép lại bản tin 24 giờ tại Vườn Quốc gia Cúc Phương khi Đặc Vụ Giáp Vảy chui gọn vào hang ngủ sau một đêm dọn sạch 200.000 con mối! Câu chuyện của loài thú khoác giáp móng tay dạy ta hiểu rằng: thiên nhiên không tạo ra 'thần dược' để con người tàn sát, mà tạo ra những mắt xích kỳ diệu giữ cân bằng cho cả cánh rừng!". Bố cục: Ánh bình minh 24 giờ rực sáng cánh rừng Cúc Phương khi chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng vẫy tay chào máy quay trước khi chui gọn vào hang nghỉ ngơi.
```
</details>

<details><summary>L42</summary>

```text
HÌNH L42 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu gặp bài đăng rao bán động vật hoang dã trái phép trên mạng xã hội, bạn sẵn sàng bấm báo cáo hay gọi đường dây nóng bảo vệ thiên nhiên chứ? Hãy chia sẻ suy nghĩ của bạn ở phần bình luận để lan tỏa thông điệp bảo tồn tại Việt Nam nhé!". Bố cục: Biểu tượng bàn tay bảo vệ rừng xanh và điện thoại bấm báo cáo bảo vệ động vật hoang dã Việt Nam phát sáng rực rỡ. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này.
```
</details>

<details><summary>L43</summary>

```text
HÌNH L43 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "KHOAN ĐÃ! Cáp tín hiệu truyền hình thể thao ngoài khơi vừa cắt ngang sóng trường quay để chuẩn bị tường thuật trận cầu sinh tử Tập 57! Dưới làn nước xanh thẫm ngoài đảo Farallon và bờ biển Nam Phi đang nổi lên một BÓNG ĐEN SÁT THỦ ĐẠI DƯƠNG nổi tiếng đáng sợ nhất màn ảnh với hai hàng răng tam giác khổng lồ!". Bố cục: Cảnh teaser Tập 57 cực kỳ bí ẩn: ngoài khơi đảo Farallon và biển Nam Phi tối sầm nổi lên BÓNG ĐEN SÁT THỦ ĐẠI DƯƠNG khổng lồ với vây lưng tam giác sắc bén kèm dấu hỏi chấm vàng. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này.
```
</details>

<details><summary>L44</summary>

```text
HÌNH L44 (16:9 ngang, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng cú sốc lịch sử từng ghi nhận bằng thiết bị định vị năm 2009 cho thấy hung thần nặng hàng tấn này đã lập tức BỎ CHẠY BIỆT TĂM nhiều tháng trời... chỉ vì thoáng thấy đôi vây lưng đen trắng khổng lồ của đội quân Tập 35! Thậm chí ở Nam Phi còn có cặp sát thủ tinh ranh biết lật ngửa nó để moi đúng lá gan giàu năng lượng! Bạn đoán xem bị cáo vây tam giác Tập 57 là ai? Bình luận ngay nhé!". Bố cục: Cảnh teaser Tập 57: BÓNG ĐEN SÁT THỦ VÂY TAM GIÁC hoảng hốt bỏ chạy biệt tăm ngay khi thấy hai bóng đen trắng Tập 35 và thiết bị định vị lật ngửa kèm dấu hỏi lớn. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này.
```
</details>

<details><summary>S01</summary>

```text
HÌNH S01 (DỌC 9:16, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Chiếc vảy từng bị săn lùng làm thần dược giá hàng chục triệu đồng một ký...". Bố cục: Bóng đèn phòng xét nghiệm chiếu thẳng vào tấm vảy tê tê bị gắn nhãn thần dược triệu đô nhưng bị gạch X đỏ. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này.
```
</details>

<details><summary>S02</summary>

```text
HÌNH S02 (DỌC 9:16, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "hóa ra lại giống hệt MÓNG TAY của chính bạn!". Bố cục: So sánh hài hước: bộ vảy đắt đỏ đặt cân thăng bằng ngang ngửa với đúng chiếc MÓNG TAY người và cây giũa móng tay!
```
</details>

<details><summary>S03</summary>

```text
HÌNH S03 (DỌC 9:16, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Kẻ đang giữ kỷ lục bị buôn lậu nhiều nhất hành tinh ấy chính là Tê Tê — loài thú có vú duy nhất mặc áo giáp vảy phủ kín người!". Bố cục: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng đứng oai vệ bằng hai chân sau khoe toàn thân phủ kín bộ áo giáp vảy xếp lớp lấp lánh dưới ánh đèn pin rừng đêm.
```
</details>

<details><summary>S04</summary>

```text
HÌNH S04 (DỌC 9:16, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Điều điên rồ là dù không có một chiếc răng nào, Tê Tê vẫn nuốt tới 70 triệu con kiến mối mỗi năm nhờ chiếc lưỡi dài 40cm có gốc cắm sâu tận... xương chậu!". Bố cục: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng há miệng không một chiếc răng, phóng chiếc lưỡi dính dài tới 40cm xuyên xuống gần xương chậu như tia chớp.
```
</details>

<details><summary>S05</summary>

```text
HÌNH S05 (DỌC 9:16, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Khi gặp sư tử đói, nó chỉ cần cuộn tròn thành quả bóng giáp thép bén như dao cạo khiến chúa sơn lâm phải gãy nanh bỏ cuộc!". Bố cục: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng cuộn tròn thành quả bóng bọc thép sắc như dao cạo khiến chú sư tử há hốc mồm gãy răng bỏ cuộc.
```
</details>

<details><summary>S06</summary>

```text
HÌNH S06 (DỌC 9:16, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Còn xét nghiệm khoa học xác nhận bộ vảy đắt đỏ kia cấu tạo 100% từ chất sừng keratin y hệt móng tay và tóc người — chẳng hề có phép màu thần dược nào cả đâu!". Bố cục: Máy quang phổ khoa học hiện biểu đồ chứng minh vảy tê tê là 100% chất sừng keratin y hệt móng tay và tóc người. KHÔNG có chú tê tê mặc gile phóng viên trong cảnh này.
```
</details>

<details><summary>S07</summary>

```text
HÌNH S07 (DỌC 9:16, phong cách Bản Tin Đêm Hiện Trường 24h & Kính Hồng Ngoại Cúc Phương (Nocturnal 24h Report) và nhân vật chú tê tê mặc gile phóng viên rừng và đèn pin vàng trên trán; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Hãy chung tay nói không với buôn bán tê tê để bảo vệ báu vật rừng xanh Việt Nam nhé!". Bố cục: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng vẫy tay mỉm cười an toàn giữa cánh rừng Cúc Phương Việt Nam xanh tốt dưới ánh nắng mai, khép lại câu chuyện.
```
</details>

<details><summary>_first_long</summary>

```text
Tạo hình ảnh (cảnh 1/44 của video YouTube về Tê Tê). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Bản Tin Hiện Trường Đêm Rừng Cúc Phương & Kính Hồng Ngoại 24h (Nocturnal Wildlife 24h Field Report & Keratin Armor Ink): nét vẽ minh họa báo chí điều tra sắc bén kết hợp tông xanh rêu đêm rừng Cúc Phương, ánh đèn pin hổ phách, ống kính máy quay 24h và hiển thị kính hồng ngoại xanh lá; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng. Nhân vật phụ cố định: anh phóng viên hiện trường đội nón tai bèo đeo ba lô cầm micro và máy quay đêm 24h; bé con hoạt hình đội mũ thám hiểm cầm ống nhòm tròn mắt tò mò; chú nhân vật hoạt hình ngơ ngác đội đèn pin soi kính lúp lên tổ kiến hỏi; cô trợ lý phòng xét nghiệm hóa sinh mặc áo blouse cầm giũa móng tay và bảng phân tích keratin; cụ già kiểm lâm râu trắng đội mũ bảo hộ rừng xanh kể chuyện bảo tồn. 
```
</details>

<details><summary>_first_shorts</summary>

```text
Tạo hình ảnh (cảnh 1/7 của video YouTube Shorts về Tê Tê). QUY CHUẨN CHUNG cho mọi cảnh: tỉ lệ DỌC 9:16; phong cách Bản Tin Hiện Trường Đêm Rừng Cúc Phương & Kính Hồng Ngoại 24h (Nocturnal Wildlife 24h Field Report & Keratin Armor Ink): nét vẽ minh họa báo chí điều tra sắc bén kết hợp tông xanh rêu đêm rừng Cúc Phương, ánh đèn pin hổ phách, ống kính máy quay 24h và hiển thị kính hồng ngoại xanh lá; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú tê tê hoạt hình dễ thương mặc áo gile phóng viên rừng xanh và đeo chiếc đèn pin vàng nhỏ trên trán, lớp giáp vảy nâu bóng xếp lớp khít nhau, chiếc đuôi dày cân bằng. Nhân vật phụ: anh phóng viên hiện trường đội nón tai bèo đeo ba lô cầm micro và máy quay đêm 24h; bé con hoạt hình đội mũ thám hiểm cầm ống nhòm tròn mắt tò mò; chú nhân vật hoạt hình ngơ ngác đội đèn pin soi kính lúp lên tổ kiến hỏi; cô trợ lý phòng xét nghiệm hóa sinh mặc áo blouse cầm giũa móng tay và bảng phân tích keratin; cụ già kiểm lâm râu trắng đội mũ bảo hộ rừng xanh kể chuyện bảo tồn. 
```
</details>

## 7. SEO

- **title:** Tê Tê: Vảy Triệu Đô Thực Chất Là... Móng Tay?! | Tập 56
- **hook_paragraph:** Theo chân phóng viên hiện trường 24h tại Vườn Quốc gia Cúc Phương (Việt Nam) giải mã Tê Tê — loài thú bị buôn lậu nhiều nhất hành tinh: ăn 70 triệu côn trùng mỗi năm bằng chiếc lưỡi dài 40cm cắm tận xương chậu, cuộn tròn khiến sư tử cắn không thủng, nhưng sự thật khoa học khiến tin đồn 'thần dược' sụp đổ hoàn toàn!
- **question:** Bạn có bất ngờ khi biết vảy tê tê thực chất là chất keratin y hệt móng tay người không? Và bạn đoán bóng đen sát thủ đại dương từng bỏ chạy mất dép khi gặp Cá Voi Sát Thủ ở Tập 57 là ai?
- **next_teaser:** Tập 57: Bình luận trực tiếp trận đấu đại dương vì sao hung thần vây tam giác nổi tiếng nhất biển cả lại bỏ chạy biệt tăm nhiều tháng khi thấy đôi vây đen trắng Tập 35!
- **shorts_title:** Vảy 'thần dược' triệu đô thật ra giống hệt MÓNG TAY bạn?! 😱 #độngvật #têtê
- **shorts_desc:** Tê Tê nuốt 70 triệu côn trùng mỗi năm bằng chiếc lưỡi 40cm cắm tận xương chậu và cuộn tròn sư tử cắn không thủng — nhưng bộ vảy bị săn lùng thực chất là 100% keratin như móng tay người!
- **bullets:** Loài thú có vú duy nhất mặc áo giáp vảy keratin chiếm 20% trọng lượng cơ thể · Lưỡi dài 40cm xuyên qua khoang ngực cắm gần xương ức/xương chậu, ăn 200.000 kiến mối/đêm · Cách Tê Tê đóng van tai mũi mí mắt chặn đứng kiến cắn và cuộn tròn sắc như dao cạo · Phân tích hóa sinh: vảy Tê Tê = 100% keratin giống hệt móng tay & tóc người, không có thần dược
- **tags:** tê tê, con tê tê, te te, tê tê ăn gì, vảy tê tê, bảo vệ tê tê cúc phương, động vật quý hiếm việt nam, vẽ chuyện hoang dã, thế giới động vật, tập 56

## 8. Lệnh tái tạo tập này (theo thứ tự)

```bash
python src/episode/pipeline.py check  projects/tap-56-te-te
python src/episode/pipeline.py tts    projects/tap-56-te-te     # chạy nền; part đã có trong audio/vs/ được giữ
python src/episode/pipeline.py align  projects/tap-56-te-te     # match >= 0.9 mỗi chương
python src/episode/pipeline.py spec   projects/tap-56-te-te     # phải in 'spec OK'
python scripts/audit_beats.py projects/tap-56-te-te              # Image reuse: {} ; mọi hold 3-15s
python src/episode/pipeline.py render projects/tap-56-te-te --force
python scripts/beat_sheet.py projects/tap-56-te-te               # xem renders/beat_audit/sceneXX.jpg
python scripts/hum_probe.py projects/tap-56-te-te/audio/shorts.wav projects/tap-56-te-te/renders/tap-56-te-te_shorts.mp4
python src/episode/pipeline.py qa     projects/tap-56-te-te
python src/episode/pipeline.py seo    projects/tap-56-te-te
python src/episode/episode_doc.py     projects/tap-56-te-te
```
