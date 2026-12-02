# MEGA COMPILATION #06 — 10 HÀNH KHÁCH BÍ ẨN — CHUYẾN TÀU TỐC HÀNH XUYÊN ĐÊM · TÀI LIỆU SẢN XUẤT ĐẦY ĐỦ (`mega-06-chuyen-tau-toc-hanh-bi-an`)

> Tài liệu sinh tự động từ dữ liệu thật của tập bằng `python src/episode/episode_doc.py projects/mega-06-chuyen-tau-toc-hanh-bi-an`.
> Dùng nó làm **khuôn mẫu đối chiếu** khi làm lại/làm tập mới: mỗi câu thoại ↔ 1 hình ↔ 1 prompt ↔ sticker chỉ đúng chi tiết.
> Quy trình chuẩn: `.agents/skills/core/episode-production/SKILL.md` · Hướng dẫn tổng: `docs/QUY_TRINH_SAN_XUAT_TAP_CHUAN.md`.

> **Format kể chuyện:** `F_SPECIAL` · **Persona giọng:** `tham_tu_co_dien` (`docs/strategy/FORMAT_KE_CHUYEN.md`, `docs/HE_THONG_GIONG_DOC_DA_PHONG_CACH.md`).

## 1. Tổng quan & kết quả

| Mục | Giá trị |
|---|---|
| Con vật | 10 hành khách bí ẩn — Chuyến Tàu Tốc Hành Xuyên Đêm |
| Tiêu đề YouTube | 10 Sinh Vật Nguy Hiểm Nhất Hành Tinh Bị Nhốt Chung Trên Chuyến Tàu Lúc Nửa Đêm?! |
| Video dài | `renders/mega-06-chuyen-tau-toc-hanh-bi-an_long.mp4` — 62:17.5 (3737.5s) |
| Shorts | `renders/mega-06-chuyen-tau-toc-hanh-bi-an_shorts.mp4` — 0:54.4 (54.4s) |
| Thumbnail | `renders/mega-06-chuyen-tau-toc-hanh-bi-an_thumbnail.jpg` |
| Số hình | dài 524 beat / 524 ảnh riêng; Shorts 12 beat |
| Giọng | VoiceStudio OmniVoice, clone `assets/voice_refs/adam_funny_ep1.wav`, speed 1.05, steps 32, **tempo dài 1.1**, Shorts tempo tự tính (≥ 1.1) |
| Thời lượng tối thiểu video dài | 60:00.0 (TASTE-61) |

## 2. Nhân vật & quy chuẩn hình

Prompt mở đầu chat Gemini (quy chuẩn chung + nhân vật cố định) đã dùng thật:

```text
Tạo hình ảnh (cảnh 1/524 của video YouTube về 10 hành khách bí ẩn — Chuyến Tàu Tốc Hành Xuyên Đêm). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách tranh minh họa vẽ tay đặc trưng cho chủ đề, nét mực sắc nét, màu sắc tương phản cuốn hút, tối giản giàu tính biểu tượng khoa học; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: ngài Thám Tử Cổ Điển hoạt hình mặc áo choàng măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, hàng ria mép cong tỉa gọn tinh tế, tay cầm kính lúp viền đồng thau và tẩu gỗ cổ điển, ánh mắt sắc sảo như tia X. Nhân vật phụ cố định: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng; ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối. 
```

Prompt các hình sau theo mẫu: `HÌNH Lxx (16:9 ngang, cùng quy chuẩn comic 2D whiteboard và cùng nhân vật …; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "<câu>". Bố cục: <TRÁI/GIỮA/PHẢI, ai làm gì, biểu cảm, đạo cụ hình ảnh hóa con số>`

## 3. Lời đọc đưa vào VoiceStudio (nguyên văn, có tag cảm xúc)

Tag chỉ dành cho giọng đọc, **không bao giờ hiện trên phụ đề** (pipeline tự bỏ). Số đọc bằng chữ, phụ đề hiện số qua `display_fix`.

### scene01 — VỤ MẤT TÍCH VIÊN NGỌC TIẾN HÓA
*Thẻ chương:* BẢN ÁN MỞ MÀN TRONG BÓNG TỐI

*Badge:* `CHUYẾN TÀU ĐÊM` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene01_p0.wav` (541 ký tự) · mood `tram_bi_an`

```text
Nửa đêm. Cơn bão tuyết gầm rú trắng xóa qua bảy vùng khí hậu khắc nghiệt, nơi đoàn tàu hơi nước Hoang Dã Express đang xé màn đêm lao đi. Trên tấm vé đồng thau mạ vàng khắc nổi bốn chữ: Chuyến Tàu Xuyên Đêm. Một chuyến đi chỉ dành riêng cho mười hành khách nguy hiểm nhất hành tinh. Tôi là Thám Tử Cổ Điển, người đã giải mã hàng trăm vụ án hóc búa từ Luân Đôn sương mù tới những con tàu tốc hành vượt lục địa. Thế nhưng, khi nhìn qua danh sách mười vị khách đặt khoang tối nay, chính đôi tay cầm kính lúp của tôi cũng phải khựng lại đôi chút.
```
**Part 1** → `audio/vs/scene01_p1.wav` (236 ký tự) · mood `nghiem_trang_gia`

```text
Toàn bộ con tàu được chia làm mười toa biệt lập, mô phỏng đủ mọi môi trường từ đáy vực băng giá cho tới rừng mưa nhiệt đới oi bức. Và nằm trang trọng trong chiếc tủ kính chống đạn tại toa trung tâm là báu vật vô giá: Viên Ngọc Tiến Hóa.
```
**Part 2** → `audio/vs/scene01_p2.wav` (147 ký tự) · 🎭 cameo `co_tro_ly`

```text
Ngài thám tử ơi! Không ổn rồi! Tàu sắp chui vào đường hầm núi đá dài nhất hành trình, mà hệ thống đèn báo động toa trung tâm cứ chập chờn liên tục!
```
**Part 3** → `audio/vs/scene01_p3.wav` (516 ký tự) · mood `tram_bi_an`

```text
Bình tĩnh nào anh bạn cú mèo. Càng những lúc bóng tối chuẩn bị ập xuống, sự thật lại càng lộ rõ những vết nứt đầu tiên. Rầm! Còi tàu rền vang chói tai đúng khoảnh khắc đầu máy lao thẳng vào lòng đường hầm đen kịt không một tia sáng. Suốt ba mươi giây tối đen như mực, hành lang toa tàu vang lên những tiếng bước chân vội vã, tiếng vảy sừng va lách cách và tiếng gầm khe khẽ. Khi đoàn tàu thoát khỏi đường hầm và ánh đèn vàng rực bật sáng trở lại, tiếng hét thất thanh của trưởng tàu xé toạc bầu không khí sang trọng!
```
**Part 4** → `audio/vs/scene01_p4.wav` (139 ký tự) · 🎭 cameo `phat_thanh_vien`

```text
Báo động khẩn cấp! Tủ kính tại toa trung tâm đã bị phá vỡ! Viên Ngọc Tiến Hóa đã biến mất không dấu vết! Toàn bộ cửa toa lập tức khóa chặt!
```
**Part 5** → `audio/vs/scene01_p5.wav` (424 ký tự) · mood `bi_hai`

```text
[surprise-oh] Chà, một màn ảo thuật kinh điển ngay giữa không gian khép kín. Không ai có thể nhảy xuống đoàn tàu đang chạy hết tốc lực giữa bão tuyết cả. Thưa ngài thám tử, tất cả mười vị khách VIP đều khẳng định mình không rời khỏi toa suốt ba mươi giây mất điện! Họ đều đang la lối đòi xuống tàu! Không ai được phép rời đi khi vụ án chưa khép lại. Bởi vì kẻ trộm chắc chắn đang ngồi ngay giữa mười vị khách thượng lưu kia!
```
**Part 6** → `audio/vs/scene01_p6.wav` (686 ký tự) · mood `hao_hung`

```text
Hãy điểm mặt từng nghi phạm đang có mặt trên chuyến tàu định mệnh tối nay xem chúng ta đang đối đầu với những bộ óc quái kiệt nào! Nghi phạm số một tại Toa Khoang Vàng: Ngài Rắn Hổ Mang Chúa khoác áo nhung đỏ, kẻ có thể phát ra tiếng gầm trầm đục như thú dữ có vú! Nghi phạm số hai tại Toa Đầm Lầy: Gã Cá Sấu Nước Mặn mặc giáp thép, kẻ ngủ bằng một nửa bộ não nhưng vẫn mở trừng một mắt canh chừng cả đêm! Nghi phạm số ba tại Toa Đáy Vực: Quý ngài Cá Voi Xanh to lớn quá khổ, mang theo cả cuốn nhật ký stress lịch sử giấu kín bên trong ống tai! Nghi phạm số bốn tại Toa Lưu Huỳnh: Tên Rồng Komodo thắt cà vạt đỏ sậm, kẻ mặc sẵn áo giáp xích xương dưới da và chỉ ăn mười hai bữa mỗi năm!
```
**Part 7** → `audio/vs/scene01_p7.wav` (834 ký tự) · mood `don_dap`

```text
Nghi phạm số năm tại Toa Bảo Tàng: Bá chủ Cá Mập Megalodon, kẻ sống thọ tới một trăm năm và có hàm răng chuyên cắt nát xương cá voi! Nghi phạm số sáu tại Toa Phóng Viên: Đặc vụ Tê Tê rụt rè, kẻ giấu chiếc lưỡi dài tận xương ức và nuốt cả sỏi đá vào dạ dày để nghiền thức ăn! Nghi phạm số bảy tại Toa Đấu Trường: Võ sĩ Cá Mập Trắng đeo đai vô địch, kẻ dò tìm nhịp tim con mồi dưới cát bằng dòng điện yếu một phần tỷ vôn! Nghi phạm số tám tại Toa Đài Quan Sát: Phi công Đại Bàng Harpy, kẻ có khối cơ ngực chiếm tới ba mươi phần trăm trọng lượng để bay vọt thẳng đứng! Nghi phạm số chín tại Vườn Kính: Công tử Tắc Kè Hoa cà vạt đen, kẻ phát sáng huỳnh quang xanh lam kỳ dị khi rọi tia cực tím lên xương sọ! Và nghi phạm số mười tại Toa Thảo Nguyên: Bà trùm Linh Cẩu Đốm đội vương miện vàng, kẻ giải đố hợp tác còn nhanh hơn cả tinh tinh!
```
**Part 8** → `audio/vs/scene01_p8.wav` (378 ký tự) · mood `bi_hai`

```text
Trời đất ơi, nhốt chung mười quái kiệt này trên cùng một đoàn tàu chẳng khác nào châm ngòi cho một kho thuốc nổ di động! Ngược lại đấy anh bạn nhỏ ạ. Khi mười bộ óc dị thường bị khóa chung một chỗ, chính những phản xạ sinh học của chúng sẽ tự tố cáo chủ nhân! Tôi không cần dùng tới còng tay sắt hay tra khảo thô bạo. Tôi sẽ dùng khoa học giải phẫu để thẩm vấn từng toa tàu một!
```
**Part 9** → `audio/vs/scene01_p9.wav` (575 ký tự) · mood `tram_bi_an`

```text
Trước khi bước đi, tôi phát hiện thêm hai chi tiết kỳ lạ ngay trên mặt sàn gỗ gụ cạnh tủ kính: một sợi chỉ nhung đỏ và vài hạt sỏi nhỏ li ti! Không chỉ vậy, trên mép khung thông gió đồng thau phía trên đầu còn vương lại đúng một chiếc lông vũ màu xám tro! Ngoài ra, khi rọi ánh đèn dầu xuống bề mặt chiếc ổ khóa đồng thau nằm lăn lóc trên sàn, tôi thấy trên tay nắm vẫn còn vương một lớp bột trắng mờ như phấn! Và điều kỳ quặc nhất: chiếc đồng hồ treo tường ngay phía trên tủ kính lại dừng kim đúng khoảnh khắc mười hai giờ ba mươi giây, dù các toa khác vẫn chạy bình thường!
```
**Part 10** → `audio/vs/scene01_p10.wav` (156 ký tự) · 🎭 cameo `co_tro_ly`

```text
Ngài thám tử ơi, hay là trên tàu có bóng ma vô hình thật?! Chứ làm sao ai có thể bẻ khóa, đập kính rồi biến mất không một tiếng động giữa toa khóa kín được!
```
**Part 11** → `audio/vs/scene01_p11.wav` (650 ký tự) · mood `bi_hai`

```text
[laughter] Trên đời này không có bóng ma nào biết dùng ổ khóa cơ khí đâu anh bạn nhỏ ạ. Mọi màn ảo thuật đều có công cụ vật lý đứng đằng sau cả! Mảnh ghép manh mối đầu tiên đã vào túi áo. Quá nhiều nghi phạm có năng lực siêu phàm, nhưng sự thật bao giờ cũng chỉ có một! Quý vị hành khách thân mến, xin hãy thắt chặt dây an toàn và giữ nguyên vị trí. Đừng tin bất kỳ lời khai ngoại phạm nào ngay lúc này! Bởi vì sau cánh cửa gỗ gụ đầu tiên kia, nghi phạm số một đang chờ sẵn với một bí mật âm thanh mà ngay cả sách giáo khoa cũng ít khi nhắc tới! Nào, hãy cùng tôi bước vào Toa Số Một và bắt đầu cuộc thẩm vấn lịch sử trên chuyến tàu Hoang Dã Express!
```

### scene02 — TIẾNG GẦM KỲ LẠ & 4 LOÀI ẨN DANH
*Thẻ chương:* NGHI PHẠM SỐ 1: RẮN HỔ MANG CHÚA

*Badge:* `TOA SỐ 1` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene02_p0.wav` (532 ký tự) · mood `tram_bi_an`

```text
Cánh cửa toa số một vừa khép lại, một luồng âm thanh trầm đục rền vang khiến ly rượu vang trên bàn gỗ rung lên lách tách! Ngài Rắn Hổ Mang Chúa đang ngồi uy nghi trên chiếc ghế bành mạ vàng, cổ dựng cao sừng sững như một vị bá tước khó tính. Chào ngài bá tước rừng rậm. Trong ba mươi giây tàu tắt đèn vừa qua, hành khách ở toa bên cạnh nghe thấy một tiếng gầm trầm như chó ngao chứ không phải tiếng rít! Ngài đừng vội chối. Rắn thông thường không có dây thanh quản nên chỉ biết rít xì xì. Vậy tiếng gầm kỳ quái đó từ đâu mà chui ra?
```
**Part 1** → `audio/vs/scene02_p1.wav` (325 ký tự) · mood `bi_hai`

```text
[laughter] Thám tử quả nhiên tai thính đấy, nhưng tiếc là ngài lại nghi ngờ nhầm ngay vào đặc sản âm thanh độc quyền của dòng họ nhà tôi rồi! Hầu hết mọi người đều tưởng mọi loài rắn đều chỉ biết kêu xì xì đơn điệu. Nhưng nghiên cứu năm một ngàn chín trăm chín mươi mốt của Bruce Young đã chứng minh điều hoàn toàn ngược lại!
```
**Part 2** → `audio/vs/scene02_p2.wav` (555 ký tự) · mood `hao_hung`

```text
Khác hẳn họ hàng nhà rắn phát tiếng rít ở tần số cao chót vót, tiếng gầm gừ trứ danh của Rắn Hổ Mang Chúa lại nằm sâu ở dải tần dưới hai ngàn năm trăm héc! Khoan đã, không có dây thanh quản thì làm sao ngài tạo ra được âm trầm vang dội như tiếng gầm của thú dữ có vú được chứ? Rất đơn giản! Bên trong khí quản của nó có hàng loạt túi khí phụ cộng hưởng nối liền với phổi, hoạt động hệt như thùng đàn ghi-ta trầm tự nhiên! Mỗi khi luồng khí bị nén ép đi qua hệ thống túi khí ấy, nó tạo ra tiếng gầm trầm đục nghe chẳng khác nào tiếng chó gầm trong đêm tối!
```
**Part 3** → `audio/vs/scene02_p3.wav` (719 ký tự) · mood `nghiem_trang_gia`

```text
Vậy là ngài dùng tiếng gầm đó để hù dọa trưởng tàu trong bóng tối rồi lẻn ra ngoài phải không? Không đâu thám tử, tôi còn một bí mật lớn hơn nữa! Quý vị hành khách trên tàu đều tưởng trên đời chỉ có một loài Rắn Hổ Mang Chúa duy nhất. Thực chất tấm vé tàu của tôi đang giấu một bí mật phân loại học! Công trình phân tích gen năm hai ngàn không trăm hai mươi mốt của nhóm tác giả Das công bố rằng cái tên Rắn Hổ Mang Chúa thực ra là bốn loài tách biệt! Từ quần thể ở Ấn Độ, Đông Nam Á lục địa cho tới đảo Lu-dông hay vùng Xu-đa, chúng mang mã di truyền khác xa nhau tới mức không thể gộp chung! Nếu bắt tôi nhận tội thay cho cả ba anh em sinh đôi khác vùng địa lý trên thì e rằng bản án của ngài hơi thiếu công bằng đấy!
```
**Part 4** → `audio/vs/scene02_p4.wav` (288 ký tự) · mood `bi_hai`

```text
[surprise-oh] Chà chà, một cú lật bài bằng di truyền học khá ngoạn mục đấy. Nhưng ngài giải thích thế nào về chiếc tủ kính bị bẻ gãy và cái bụng phình to bất thường kia? Chẳng lẽ ngài đã nuốt chửng luôn cả hộp đựng Viên Ngọc Tiến Hóa to gấp ba lần đầu mình vào bụng rồi ngồi đây chối tội?
```
**Part 5** → `audio/vs/scene02_p5.wav` (550 ký tự) · mood `don_dap`

```text
Nếu tôi thật sự muốn nuốt cái hộp vuông vức đó, tôi cũng chẳng cần dùng tay hay búa đâu thám tử ạ. Cơ thể tôi sinh ra để làm chuyện bất khả thi! Khác với động vật có vú bị khóa chặt lồng ngực bởi xương ức cứng nhắc, loài rắn hoàn toàn không có xương ức ở phía trước bụng! Toàn bộ các xương sườn của nó nối vào cột sống bằng khớp cơ động tự do, giúp lồng ngực mở bung sang hai bên như cánh cửa xếp! Kèm theo đó, hai nửa xương hàm dưới không hề dính liền ở cằm mà nối bằng dây chằng đàn hồi cực dẻo, cho phép nuốt trọn vật to gấp ba lần đường kính đầu!
```
**Part 6** → `audio/vs/scene02_p6.wav` (563 ký tự) · mood `tram_bi_an`

```text
Chưa hết đâu, tôi còn để ý thêm một chi tiết rất lạ trên đôi mắt của ngài Rắn Hổ Mang Chúa! Khác với các loài rắn săn đêm có đồng tử xẻ dọc như mắt mèo, Hổ Mang Chúa sở hữu đồng tử tròn hoàn toàn và tầm nhìn ban ngày sắc nét đáng kinh ngạc! Nhờ thủy tinh thể lọc tia sáng chói và mật độ tế bào nón cao, nó có thể phát hiện chuyển động của một chú rắn nhỏ từ khoảng cách gần một trăm mét! Thế nhưng, điều đó lại vô tình chứng minh một điểm yếu chí mạng của ngài trong bóng tối đặc quánh của đường hầm tối nay: thị lực ban đêm của ngài kém hơn nhiều so với rắn đêm!
```
**Part 7** → `audio/vs/scene02_p7.wav` (535 ký tự) · mood `don_dap`

```text
Khoan đã bá tước! Ngài còn một chiêu trò nổi tiếng nữa khi bị dồn vào chân tường: khả năng nôn ngược bữa ăn và giả chết bất động suốt nhiều giờ! Ồ, thám tử biết cả chiêu đó sao? Khi bị kẻ thù to lớn bất ngờ tóm cổ, việc nôn bớt con mồi vừa nuốt giúp cơ thể nhẹ hẳn đi để vọt chạy nhanh gấp đôi! Còn khi hoàn toàn hết đường lui, một số cá thể thậm chí lật ngửa bụng nằm đơ cứng như khúc gỗ để đánh lừa kẻ săn mồi tưởng nhầm là xác chết thối! Nhưng tối nay tôi chẳng việc gì phải giả chết cả, bởi vì tôi có chứng cứ ngoại phạm sạch bóng!
```
**Part 8** → `audio/vs/scene02_p8.wav` (324 ký tự) · mood `tram_bi_an`

```text
Hơn nữa, hãy nhìn những mảnh pha lê vỡ tại hiện trường toa trung tâm. Vết cắt trên kính rất sắc gọn do lực đập từ bên ngoài, không hề có vết nước bọt hay dấu vảy trườn! Thêm một chi tiết nữa: loài rắn máu lạnh như ngài cực kỳ ghét khí lạnh bão tuyết luồn qua khe cửa toa trung tâm. Ngài chẳng dại gì mò ra ngoài lúc nửa đêm!
```
**Part 9** → `audio/vs/scene02_p9.wav` (146 ký tự) · 🎭 cameo `co_tro_ly`

```text
Vậy là ngài Rắn Hổ Mang Chúa vô tội sao thưa thám tử? Thế còn tên hàng xóm mặc giáp sắt ở Toa Số Hai thì sao, hắn cứ lườm tôi suốt từ nãy tới giờ!
```
**Part 10** → `audio/vs/scene02_p10.wav` (137 ký tự) · mood `hao_hung`

```text
Khoan kết luận vội. Trên chuyến tàu này, kẻ không biết ngủ yên mới là kẻ đáng ngờ nhất! Hãy sang Toa Đầm Lầy gặp gã Cá Sấu Nước Mặn ngay!
```
**Part 11** → `audio/vs/scene02_p11.wav` (143 ký tự) · mood `tram_bi_an`

```text
Quý vị hãy chuẩn bị tinh thần, bởi vị khách tiếp theo đang giữ một bí mật miễn dịch có thể khiến cả ngành y học hiện đại phải ngả mũ thán phục!
```
**Part 12** → `audio/vs/scene02_p12.wav` (147 ký tự) · mood `bi_hai`

```text
Và quan trọng hơn cả: gã này tuyên bố mình đang ngủ say suốt lúc tàu mất điện... trong khi một con mắt của gã vẫn mở trừng trừng nhìn thẳng ra cửa!
```

### scene03 — NGỦ NỬA NÃO & GIÁP MẶT TRỜI
*Thẻ chương:* NGHI PHẠM SỐ 2: CÁ SẤU NƯỚC MẶN

*Badge:* `TOA SỐ 2` · *mood mặc định:* `nghiem_trang_gia`

**Part 0** → `audio/vs/scene03_p0.wav` (479 ký tự) · mood `nghiem_trang_gia`

```text
Bước qua cánh cửa sắt nặng nề của Toa Số Hai, hơi ấm ẩm ướt của vùng đầm lầy nhiệt đới phả thẳng vào mặt chúng tôi. Nằm dài trên chiếc ghế da khâu tay là gã Cá Sấu Nước Mặn to lớn mặc áo giáp thép, cặp kính bảo hộ đồng thau gác trễ trên trán. Chào anh bạn thủy quân lục chiến. Có người làm chứng rằng đúng lúc mất điện, anh vẫn mở to mắt trái nhìn chằm chằm ra hành lang! Chứng cứ rành rành như thế, anh định giải thích thế nào về việc mình thức trắng đêm canh cửa toa trung tâm?
```
**Part 1** → `audio/vs/scene03_p1.wav` (286 ký tự) · mood `bi_hai`

```text
[laughter] Thám tử ơi là thám tử, ngài thông minh thế mà không biết chiêu ngủ nửa bộ não trứ danh của anh em nhà cá sấu chúng tôi sao? Nói thật nhé, lúc tàu chui vào đường hầm, một nửa não bên phải của tôi đang ngủ say giấc nồng, còn nửa não bên trái vẫn thức trực gác đề phòng kẻ gian!
```
**Part 2** → `audio/vs/scene03_p2.wav` (592 ký tự) · mood `hao_hung`

```text
Khoan đã, ngủ một nửa bộ não? Đó không phải lời nói dối bịa đặt đâu quý vị! Năm hai ngàn không trăm mười lăm, nhóm nghiên cứu của Kelly đã chứng minh sự thật này! Hiện tượng này được giới khoa học gọi là ngủ đơn bán cầu não. Khi nằm nghỉ ở vùng nước lạ hoặc gần mối nguy, cá sấu chỉ tắt một nửa bộ não! Con mắt nối với nửa não đang thức vẫn mở trừng trừng để theo dõi mọi chuyển động xung quanh, trong khi nửa não kia được nghỉ ngơi hồi phục hoàn toàn! Đó là lý do cả đêm tôi chẳng bước chân ra khỏi toa nửa bước, chỉ mở một mắt xem có tên trộm nào lảng vảng ngang cửa sổ nhà mình không thôi!
```
**Part 3** → `audio/vs/scene03_p3.wav` (274 ký tự) · mood `tram_bi_an`

```text
Lập luận khá vững đấy. Nhưng tôi lại thấy trên vạt áo giáp sau lưng anh có một vết trầy xước rất mới, lại còn ấm nóng bất thường nữa! À, mấy tấm vảy lưng cứng như thép này không chỉ dùng để đỡ đạn đâu thám tử. Đó chính là hệ thống pin năng lượng mặt trời cổ đại của tôi đấy!
```
**Part 4** → `audio/vs/scene03_p4.wav` (582 ký tự) · mood `hao_hung`

```text
Ngay từ năm một ngàn chín trăm bảy mươi chín, nhà nghiên cứu Seidel đã giải mã cấu trúc kỳ diệu của các tấm vảy xương lưng cá sấu gọi là osteoderms! Ẩn sâu bên dưới từng khối vảy sừng cứng như đá ở lưng cá sấu là một mạng lưới mạch máu dày đặc đan chéo nhau vô cùng tinh vi. Mỗi khi nằm phơi nắng trên bãi bùn hay dưới đèn sưởi toa tàu, các tấm vảy lưng này hấp thụ nhiệt cực nhanh rồi truyền thẳng qua dòng máu đi khắp cơ thể! Ngược lại khi trời quá nóng, chính mạng lưới mạch máu ấy lại tỏa nhiệt ra ngoài giúp cỗ máy bò sát không bị sốc nhiệt! Một bộ điều hòa hai chiều hoàn hảo!
```
**Part 5** → `audio/vs/scene03_p5.wav` (274 ký tự) · mood `nghiem_trang_gia`

```text
Chà, vừa là áo giáp chống va đập, vừa là tấm thu nhiệt mặt trời. Nhưng anh giải thích sao về vệt chất lỏng dính trên gờ cửa thép toa mình? Nếu có ẩu đả xảy ra trong đường hầm và anh bị thương, vết thương đó chắc hẳn đã nhiễm trùng nặng giữa cái đầm lầy bẩn thỉu này rồi chứ?
```
**Part 6** → `audio/vs/scene03_p6.wav` (316 ký tự) · mood `bi_hai`

```text
[laughter] Thưa ngài thám tử, vết đỏ kia là của anh bạn trưởng tàu vô tình làm rơi lọ si-rô dâu lúc chạy hớt hải thôi! Còn tôi mà bị xước da ấy à? Không bao giờ nhiễm trùng! Nước đầm lầy có bẩn tới mức nào, bọn tôi cắn nhau rách thịt mất cả chân tay dưới bùn lầy thì vết thương vẫn tự lành sạch sẽ không một giọt mủ!
```
**Part 7** → `audio/vs/scene03_p7.wav` (591 ký tự) · mood `hao_hung`

```text
Khoa học năm hai ngàn không trăm lẻ năm của Merchant đã làm cả thế giới choáng váng khi phân tích huyết thanh máu của Cá Sấu Nước Mặn! Bên trong máu cá sấu chứa một loại peptide kháng khuẩn đặc biệt được đặt tên là crocodilin, mạnh hơn gấp nhiều lần thuốc kháng sinh thông thường của con người! Thậm chí trong phòng thí nghiệm, huyết thanh của nó còn tiêu diệt được cả những chủng tụ cầu vàng kháng thuốc và ức chế virus gây suy giảm miễn dịch! Sống qua hai trăm triệu năm giữa những vùng nước tù đọng đầy mầm bệnh mà chẳng cần tới một viên thuốc kháng sinh nào, tất cả nhờ dòng máu thép ấy!
```
**Part 8** → `audio/vs/scene03_p8.wav` (522 ký tự) · mood `don_dap`

```text
Khoan đã anh bạn giáp thép! Tôi còn thấy trong góc bể nước toa hai có một cái van rất lạ nằm ngay sau cuống họng của anh! Đó là van vòm miệng thứ cấp đấy thám tử! Khi tôi há to hàm dưới nước để ngoạm mồi, chiếc van này đóng sập lại chặn đứng nước tràn vào phổi! Nhờ vậy tôi ngậm miệng dưới nước hàng giờ mà không hề sặc một giọt nào, đồng thời vẫn nghe rõ từng tiếng động nhỏ trên bờ! Ngoài ra, trong suốt cuộc đời kéo dài bảy mươi năm, cá sấu có thể mọc thay tới hơn ba ngàn chiếc răng mới mỗi khi răng cũ bị gãy hay mòn!
```
**Part 9** → `audio/vs/scene03_p9.wav` (550 ký tự) · mood `am_ap`

```text
Ấy thế mà gã chiến binh bọc thép lạnh lùng này lại có một khía cạnh dịu dàng ít ai ngờ tới mỗi khi nghe thấy tiếng kêu nhỏ xíu phát ra từ dưới lớp bùn ẩm! Ngay từ khi còn nằm bên trong vỏ trứng cứng vùi sâu dưới lớp đất cát, cá sấu con đã cất tiếng kêu chíp chíp rất vang để gọi mẹ! Nhờ thính giác siêu nhạy lọc đúng tần số tiếng con kêu, cá sấu mẹ lập tức dùng hàm răng sắt nhẹ nhàng đào đất và ngậm từng chú con nhỏ đưa xuống nước an toàn! Có lẽ đó là khoảnh khắc duy nhất mà bộ hàm khủng khiếp nhất hành tinh trở nên nhẹ nhàng như chiếc nôi em bé!
```
**Part 10** → `audio/vs/scene03_p10.wav` (301 ký tự) · mood `tram_bi_an`

```text
Một hệ miễn dịch và cơ khí đáng kinh ngạc thật. Và tôi cũng đã kiểm tra xong vết si-rô dâu trên khung cửa: hoàn toàn không phải máu, cũng chẳng liên quan tới vụ trộm. Anh được minh oan hoàn toàn, anh bạn giáp thép ạ. Tiếp tục ngủ nửa não của mình đi nhé, nhưng nhớ để mắt trái canh hành lang giúp tôi!
```
**Part 11** → `audio/vs/scene03_p11.wav` (135 ký tự) · 🎭 cameo `phat_thanh_vien`

```text
Thông báo từ buồng lái: Đoàn tàu sắp tiến vào khu vực cầu cạn băng giá! Quý khách tại Toa Số Ba vui lòng giữ chặt đồ đạc kẻo ngập nước!
```
**Part 12** → `audio/vs/scene03_p12.wav` (418 ký tự) · mood `tram_bi_an`

```text
Phía sau cánh cửa kính dày chịu lực kia là một bể thủy cung khổng lồ đặt gọn trên toa tàu đặc biệt: khoang của Quý Ngài Cá Voi Xanh. Ngài ấy to bằng cả toa tàu, nặng một trăm năm mươi tấn thì không thể chui qua cửa hành lang trộm ngọc được... Nhưng tại sao máy đo âm thanh lại báo động ngay ở toa này? Hãy bước vào Toa Đáy Vực ngay lập tức! Có một bản ghi âm lịch sử đang nằm gọn bên trong đôi tai của gã khổng lồ này!
```

### scene04 — CUỐN NHẬT KÝ SÁP TAI & BƠM OXY
*Thẻ chương:* NGHI PHẠM SỐ 3: CÁ VOI XANH

*Badge:* `TOA SỐ 3` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene04_p0.wav` (549 ký tự) · mood `tram_bi_an`

```text
Toa Số Ba mát lạnh như một lát cắt đại dương sâu thẳm. Toàn bộ khoang là một bể kính cường lực khổng lồ với ánh sáng xanh lam dịu mắt. Quý ngài Cá Voi Xanh khổng lồ nằm gọn bên trong, đường sóng điện tâm đồ phát sáng nhẹ dọc hai bên sườn như chiếc tàu ngầm quý tộc. Xin lỗi đã làm phiền giấc nghỉ của ngài, quý ngài khổng lồ. Tôi biết kích thước của ngài không thể nào lọt qua cánh cửa hành lang toa trung tâm được. Thế nhưng hệ thống ghi âm của trưởng tàu vừa báo rằng đúng lúc mất điện, có một tần số âm thanh cực lạ phát ra từ chính toa của ngài!
```
**Part 1** → `audio/vs/scene04_p1.wav` (320 ký tự) · mood `bi_hai`

```text
[laughter] Thám tử đừng nghi oan cho giọng hát trầm ấm của tôi chứ! Nhưng đúng là giọng hát của dòng họ nhà tôi đang thay đổi một cách bí ẩn thật đấy! Các nhà khoa học đại dương còn phát hiện một chuyện lạ lùng hơn nhiều: trong suốt nửa thế kỷ qua, giọng hát của cá voi xanh trên toàn thế giới đang ngày càng trầm xuống!
```
**Part 2** → `audio/vs/scene04_p2.wav` (494 ký tự) · mood `hao_hung`

```text
Chính xác! Nghiên cứu năm hai ngàn không trăm lẻ chín của McDonald công bố con số gây ngạc nhiên: tần số tiếng hát cá voi xanh đã giảm ba mươi mốt phần trăm từ thập niên một ngàn chín trăm sáu mươi! Tại sao giọng hát của chúng lại trầm xuống như vậy? Các nhà nghiên cứu đặt giả thuyết rằng vì số lượng cá thể phục hồi hoặc tiếng ồn tàu biển tăng cao nên chúng đổi tông để tránh nhiễu! Cứ mỗi thập kỷ trôi qua, bản giao hưởng vĩ đại nhất đại dương lại hạ xuống thêm vài nấc trầm buồn đầy suy tư!
```
**Part 3** → `audio/vs/scene04_p3.wav` (299 ký tự) · mood `tram_bi_an`

```text
Quả là một phát hiện thú vị. Nhưng điều khiến tôi tò mò hơn cả lại nằm sâu bên trong ống tai của ngài... một thứ giống như cuộn băng ghi âm bằng sáp! À, ngài thám tử tinh tường thật! Đó là nút sáp tai của cá voi tấm sừng hàm. Nó chính là cuốn nhật ký sinh học lưu giữ toàn bộ cuộc đời chúng tôi đấy!
```
**Part 4** → `audio/vs/scene04_p4.wav` (563 ký tự) · mood `hao_hung`

```text
Năm hai ngàn không trăm mười ba, Trumble cùng cộng sự đã công bố trên tạp chí danh tiếng về bí mật nút sáp tai của cá voi xanh! Mỗi năm trôi qua, tai cá voi lại tích tụ thêm một lớp sáp mới, xếp chồng lên nhau từng tầng y hệt vòng gỗ của một cái cây cổ thụ! Điều kỳ diệu là từng lớp sáp ấy khóa chặt lại toàn bộ nồng độ hormone căng thẳng cortisol, chất ô nhiễm thủy ngân và thuốc trừ sâu mà cá voi tiếp xúc trong năm đó! Nhờ cuốn băng ghi âm sáp tai này, khoa học đọc lại được lịch sử stress của đại dương từ thời kỳ săn bắt cá voi tàn khốc cho tới tận ngày nay!
```
**Part 5** → `audio/vs/scene04_p5.wav` (319 ký tự) · mood `bi_hai`

```text
[surprise-oh] Tức là nếu ngài cá voi này có căng thẳng hay lo âu vì trộm ngọc tối nay, mai này cái nút sáp tai kia cũng ghi lại bằng chứng rành rành luôn sao! Chính xác anh bạn cú mèo ạ! Nhưng tôi thì chẳng việc gì phải căng thẳng cả, vì tôi bận thực hiện một nhiệm vụ vĩ đại hơn nhiều cho cả đoàn tàu và hành tinh này!
```
**Part 6** → `audio/vs/scene04_p6.wav` (529 ký tự) · mood `am_ap`

```text
Ít ai biết rằng, một sinh vật nặng hàng trăm tấn như ngài lại đóng vai trò như một chiếc máy bơm oxy thầm lặng cho toàn bộ Trái Đất! Công trình năm hai ngàn không trăm mười của Roman và McCarthy gọi đó là hiện tượng Bơm Sinh Học Cá Voi! Khi lặn xuống tầng nước sâu tối tăm săn mồi rồi ngoi lên mặt nước thở, cá voi thải ra lượng phân lỏng cực kỳ giàu chất sắt và nitơ! Nguồn phân bón tự nhiên vô giá đó kích thích thực vật phù du sinh sôi nảy nở bùng nổ, hấp thụ khí các-bô-níc và tạo ra hàng trăm ngàn tấn oxy cho bầu khí quyển!
```
**Part 7** → `audio/vs/scene04_p7.wav` (583 ký tự) · mood `don_dap`

```text
Chưa dừng lại ở đó đâu thám tử! Ngài thử nhìn xem tại sao một khối cơ thể khổng lồ như tôi lại nhịn thở dưới đáy biển lâu tới vậy mà không bị chuột rút! Bí mật nằm ở loại đạm myoglobin dự trữ oxy trong cơ bắp của cá voi có nồng độ cao gấp mười lần so với cơ bắp con người! Lượng oxy dự trữ khổng lồ đó biến cơ bắp của tôi thành hàng trăm bình dưỡng khí dự phòng giúp tôi bơi băng qua hành trình di cư mười sáu ngàn cây số mỗi năm! Cộng thêm hàng trăm tấm sừng hàm cấu tạo từ chất keratin liên tục mọc dài như tấm rèm lọc mồi khổng lồ, tôi hoàn toàn tự cung tự cấp suốt chuyến đi dài!
```
**Part 8** → `audio/vs/scene04_p8.wav` (584 ký tự) · mood `tram_bi_an`

```text
Khoan đã quý ngài đại dương! Tôi còn thấy trên hồ sơ y tế của ngài ghi nhận một hiện tượng kỳ lạ khác về bộ khung xương khổng lồ dưới đáy biển! Khi một con cá voi xanh già yếu qua đời và chìm xuống đáy biển sâu hàng ngàn mét, cơ thể nó không hề biến mất vô nghĩa mà tạo thành một ốc đảo sự sống kéo dài cả thế kỷ! Giới khoa học gọi hiện tượng kỳ diệu ấy là Whale Fall — nơi hàng trăm loài sinh vật đáy biển sống sót qua nhiều thế hệ nhờ nguồn dinh dưỡng từ xác cá voi! Ngay cả trong lúc sống hay khi nằm lại dưới đáy vực, loài cá voi xanh vẫn nuôi sống cả một thế giới bao quanh mình!
```
**Part 9** → `audio/vs/scene04_p9.wav` (269 ký tự) · mood `tram_bi_an`

```text
Không chỉ hiền lành, ngài còn là ân nhân thầm lặng của bầu khí quyển. Và với bể kính khóa kín từ bên ngoài, ngài có chứng cứ ngoại phạm tuyệt đối! Nhưng khoan đã... vừa rồi trong lúc trò chuyện với ngài, tôi bỗng nghe thấy tiếng cãi vã ầm ĩ vọng tới từ phía Toa Số Bốn!
```
**Part 10** → `audio/vs/scene04_p10.wav` (149 ký tự) · 🎭 cameo `co_tro_ly`

```text
Chết rồi thám tử ơi! Mấy vị khách kia đang tụ tập ở Toa Ăn Uống và bắt đầu tố cáo lẫn nhau ầm trời rồi! Mau chạy sang đó can ngăn kẻo vỡ hết bát đĩa!
```
**Part 11** → `audio/vs/scene04_p11.wav` (292 ký tự) · mood `nghiem_trang_gia`

```text
Ngài Thám Tử còn nhắc thêm một chi tiết ít người để ý: nhịp tim của cá voi xanh khi lặn sâu có thể hạ xuống chỉ còn bốn đến tám nhịp mỗi phút! Cơ chế tiết kiệm oxy đỉnh cao này cho phép gã khổng lồ giữ bình tĩnh tuyệt đối giữa đại dương sâu thẳm suốt hàng chục phút mà không cần ngoi lên thở.
```
**Part 12** → `audio/vs/scene04_p12.wav` (142 ký tự) · mood `bi_hai`

```text
Nghe vậy, bác Trưởng Tàu Tê Giác liền đùa rằng giá như bác cũng giảm được nhịp tim xuống còn năm nhịp lúc kiểm tra vé thì đỡ hồi hộp biết bao!
```
**Part 13** → `audio/vs/scene04_p13.wav` (129 ký tự) · mood `don_dap`

```text
Tuyệt vời! Trong trinh thám cổ điển, không có lúc nào kẻ có tật giật mình dễ lộ sơ hở hơn là trong một bữa tối hỗn loạn! Đi thôi!
```

### scene05 — BỮA TỐI HỖN LOẠN & MƯỜI LỜI TỐ CÁO
*Thẻ chương:* KHUNG CẢNH TỐ CÁO NHAU CỰC HÀI

*Badge:* `TOA SỐ 4` · *mood mặc định:* `bi_hai`

**Part 0** → `audio/vs/scene05_p0.wav` (248 ký tự) · mood `bi_hai`

```text
Cánh cửa Toa Ăn Uống vừa bật mở, một cảnh tượng hỗn loạn chưa từng thấy bày ra ngay trước mắt ngài Thám Tử Cổ Điển! Thay vì thưởng thức món súp nóng hổi dưới ánh nến vàng, các hành khách VIP đang đứng bật cả dậy, chỉ trỏ tố cáo lẫn nhau không ngớt!
```
**Part 1** → `audio/vs/scene05_p1.wav` (146 ký tự) · 🎭 cameo `ba_trum`

```text
Trưởng tàu đâu rồi?! Tôi yêu cầu thiết lập ngay chế độ nữ quyền trên chuyến tàu này! Tên trộm chắc chắn là một gã đực yếu đuối nào đó đang run sợ!
```
**Part 2** → `audio/vs/scene05_p2.wav` (418 ký tự) · mood `bi_hai`

```text
[laughter] Bà trùm Linh Cẩu Đốm vừa dứt lời, cả bàn ăn bỗng im bặt rồi quay phắt sang nhìn... công tử Tắc Kè Hoa ngồi ở góc cửa sổ! Mỗi khi một ánh mắt nghi ngờ lia tới, lớp da của công tử Tắc Kè Hoa lại chớp nháy đổi màu loạn xạ từ xanh lam sang cam chói rồi đỏ rực như đèn tín hiệu giao thông! Tôi không có lấy! Tôi chỉ... tôi chỉ đang chỉnh màu cho hợp với rèm cửa thôi mà! Sao mọi người cứ nhìn tôi chằm chằm thế?!
```
**Part 3** → `audio/vs/scene05_p3.wav` (396 ký tự) · mood `don_dap`

```text
Khoan đã! Có kẻ đang cố tình lẩn trốn dưới gầm bàn ăn kia kìa! Bắt lấy quả bóng gai... à nhầm quả bóng vảy nâu đang lăn tròn kia lại! Hóa ra là Đặc vụ Tê Tê! Cứ mỗi lần nghe tiếng người hỏi cung dồn dập, anh chàng rụt rè này lại tự động cuộn tròn thành quả bóng giáp lăn dọc lối đi! Xin lỗi... tôi không cố ý va vào chân bàn đâu... tôi chỉ bị giật mình khi nghe tiếng gõ thìa của bà trùm thôi mà!
```
**Part 4** → `audio/vs/scene05_p4.wav` (373 ký tự) · mood `bi_hai`

```text
Đúng lúc đó, một tờ giấy ghi chú bị vo tròn bất ngờ bay vèo tới rơi trúng ngay chiếc tách trà của võ sĩ Cá Mập Trắng! Chỉ một câu đùa ác ý ghi trên giấy: Nghe đồn hai chị em Cá Voi Sát Thủ ở Mega bốn vừa mua vé lên tàu ở ga tiếp theo đấy! Cái gì?! Cho tôi đổi toa! Cho tôi xuống ga ngay lập tức! Tôi thà nhảy xuống đống tuyết kia còn hơn đi chung tàu với hai kẻ moi gan đó!
```
**Part 5** → `audio/vs/scene05_p5.wav` (521 ký tự) · mood `bi_hai`

```text
Chưa kịp dứt tiếng ồn ào, bên kia bàn ăn, ngài Rắn Hổ Mang Chúa và tên Rồng Komodo lại bắt đầu đấu khẩu nảy lửa về thực đơn tối nay! Này gã thằn lằn đeo cà vạt đỏ, món sườn cừu nóng hổi ngon thế mà ngươi không thèm đụng đũa là có ý khinh thường đầu bếp hoàng gia à?! Khinh thường cái đầu ngươi ấy! Ta chỉ là người biết tiết kiệm năng lượng, chứ đâu phải loại ăn cả đồng loại như ai kia! Cả hai bên chuẩn bị lao vào tranh luận xem ai mới là kẻ máu lạnh thông minh hơn thì một tiếng còi đồng thau vang dội cắt ngang tất cả!
```
**Part 6** → `audio/vs/scene05_p6.wav` (281 ký tự) · mood `nghiem_trang_gia`

```text
Đủ rồi! Toàn thể quý vị hãy ngồi xuống vị trí ngay lập tức! Nếu còn ai gây rối, tôi sẽ coi người đó là đồng phạm tiêu hủy hiện trường! Mọi người tưởng cãi cọ ầm ĩ là có thể che mắt được thám tử sao? Trái lại, trong lúc hỗn loạn vừa rồi, tôi đã nhìn thấy ba chi tiết cực kỳ đắt giá!
```
**Part 7** → `audio/vs/scene05_p7.wav` (446 ký tự) · mood `tram_bi_an`

```text
Thứ nhất: Tên Rồng Komodo ở đầu bàn kia suốt nãy giờ không hề động đũa tới miếng thịt bít-tết nào, chỉ thè lưỡi ngửi mùi lưu huỳnh từ ống thông gió! Thứ hai: Ngài Cá Mập Megalodon dù ngồi trong bể kính nối liền toa sau nhưng liên tục dùng cặp kính tím quan sát thái độ của từng người qua vách ngăn! Và thứ ba: Khi đèn vụt tắt, tại sao không một ai nghe thấy tiếng vỗ cánh của Phi công Đại Bàng Harpy hay tiếng bước chân nặng nề của loài nào khác?
```
**Part 8** → `audio/vs/scene05_p8.wav` (286 ký tự) · mood `bi_hai`

```text
[laughter] À, tôi biết tại sao tên Rồng Komodo không thèm đụng đũa rồi thám tử ạ! Chắc chắn là hắn đã lén ăn no nê ở toa hàng hóa trước khi tàu chạy! Quý bà đừng vội quy chụp. Sự thật là hệ thống trao đổi chất kỳ lạ của gã này khiến hắn có thể nhịn ăn cả tháng trời mà vẫn khỏe như vâm!
```
**Part 9** → `audio/vs/scene05_p9.wav` (293 ký tự) · mood `bi_hai`

```text
Vua Rồng vừa nghe tới chuyện nghi ngờ liền khịt mũi cười khẩy, rồi kể luôn bí quyết giữ nhiệt cực kỳ tiết kiệm năng lượng ngoài đảo núi lửa nắng gắt. Là động vật máu lạnh, ban ngày Rồng Komodo phơi nắng dưới tán cây thưa, còn đêm xuống chúng đào hang sâu tới hai mét dưới đất để giữ ấm cơ thể.
```
**Part 10** → `audio/vs/scene05_p10.wav` (311 ký tự) · mood `nghiem_trang_gia`

```text
Nhờ chiếc hang đất cách nhiệt tuyệt vời ấy, nhịp tim của chúng giảm chậm lại suốt đêm dài, giúp tiết kiệm lượng calo đáng kinh ngạc cho cả tuần lễ sau đó. Chưa dừng ở đó, khứu giác của Vua Rồng còn vận hành bằng chiếc lưỡi chẻ đôi liên tục thè ra thụt vào để bắt phân tử mùi từ xác động vật cách xa hàng cây số.
```
**Part 11** → `audio/vs/scene05_p11.wav` (163 ký tự) · mood `bi_hai`

```text
Ngài Hổ Mang Chúa ngồi bàn bên cạnh nghe xong liền gật gù công nhận đồng nghiệp bò sát có bộ radar mũi quá đỉnh, nhưng vẫn lẩm bẩm chê ông bạn ăn uống hơi bừa bãi.
```
**Part 12** → `audio/vs/scene05_p12.wav` (158 ký tự) · mood `tram_bi_an`

```text
Thám Tử Cáo Đỏ gõ nhẹ tẩu thuốc lên mép bàn, nhắc khéo rằng bất kỳ ai sở hữu khứu giác nhạy bén từ xa đều có thể đánh hơi được mùi kim loại quý trong két sắt.
```
**Part 13** → `audio/vs/scene05_p13.wav` (332 ký tự) · mood `nghiem_trang_gia`

```text
Không chỉ có chiếc mũi siêu hạng, rùa biển và cá sấu ngồi cùng bàn ăn cũng phải dè chừng tốc độ chạy nước rút ngắn của Rồng Komodo lên tới hai mươi cây số một giờ. Đáng nể hơn, Rồng Komodo có hệ thống miễn dịch cực kỳ bền bỉ, mang trong máu các phân tử kháng khuẩn tự nhiên giúp vết thương mau lành dù sống ở môi trường khắc nghiệt.
```
**Part 14** → `audio/vs/scene05_p14.wav` (151 ký tự) · mood `bi_hai`

```text
Nghe vậy, Vua Rồng lập tức vênh mặt tự hào rồi làm một ngụm súp nóng, nhưng lại suýt sặc vì chiếc mũ phớt của bác Trưởng Tàu vô tình rơi xuống mép bàn.
```
**Part 15** → `audio/vs/scene05_p15.wav` (162 ký tự) · mood `tram_bi_an`

```text
Thám Tử Cáo Đỏ mỉm cười ghi thêm một dòng vào sổ: sức khỏe dẻo dai như thép và khứu giác từ xa khiến Vua Rồng trở thành ứng viên sáng giá cho màn trộm đồ đêm nay!
```
**Part 16** → `audio/vs/scene05_p16.wav` (272 ký tự) · mood `tram_bi_an`

```text
Mời quý vị hành khách khác tiếp tục dùng súp tráng miệng. Riêng anh bạn Rồng Komodo, xin mời theo tôi sang Khoang Hơi Nóng Lưu Huỳnh! Những bí mật về chiếc áo giáp xích xương ẩn dưới lớp da sần sùi và thói quen ăn uống tiết kiệm đến khó tin sắp được phơi bày ngay sau đây!
```

### scene06 — GIÁP XÍCH XƯƠNG & THỰC ĐƠN 12 BỮA
*Thẻ chương:* NGHI PHẠM SỐ 4: RỒNG KOMODO

*Badge:* `TOA SỐ 5` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene06_p0.wav` (525 ký tự) · mood `tram_bi_an`

```text
Toa Số Năm nóng rực như một phòng xông hơi giữa vùng đảo núi lửa khô cằn, đối lập hoàn toàn với cơn bão tuyết đang gầm rú ngoài khung cửa sổ. Tên Rồng Komodo nới lỏng chiếc cà vạt đỏ sậm, thẻ số mười sáu lủng lẳng trước ngực, chậm rãi nhìn ngài Thám Tử Cổ Điển bước vào. Nào anh bạn thằn lằn khổng lồ. Trong Toa Ăn Uống vừa rồi, mọi người đều ăn ngấu nghiến, riêng anh không thèm chạm vào bất kỳ món nào! Có phải vì anh vừa nuốt xong một món đồ cứng bằng pha lê hoặc kim loại tại toa trung tâm nên mới no ngang như vậy không?
```
**Part 1** → `audio/vs/scene06_p1.wav` (296 ký tự) · mood `bi_hai`

```text
[laughter] Thám tử quá khen rồi! Thực ra chẳng cần ăn trộm viên ngọc gì cả, bình thường cả năm tôi cũng chỉ cần ăn vài bữa là đủ sống khỏe re rồi! Chính xác là công trình nghiên cứu kinh điển của nhà sinh vật học Walter Auffenberg năm một ngàn chín trăm tám mươi mốt đã ghi nhận điều khó tin này!
```
**Part 2** → `audio/vs/scene06_p2.wav` (418 ký tự) · mood `hao_hung`

```text
Nhờ tốc độ trao đổi chất cực thấp của loài bò sát biến nhiệt, một con Rồng Komodo trưởng thành chỉ cần ăn khoảng mười hai bữa lớn trong suốt một năm! Tức là trung bình cả tháng trời nó chỉ cần nạp năng lượng đúng một lần, sau đó nằm phơi nắng tiêu hóa từ từ mà chẳng hề sụt cân! So với các loài thú ăn thịt máu nóng phải săn mồi liên tục để giữ thân nhiệt, Komodo tiết kiệm được tới gần chín phần mười năng lượng sống!
```
**Part 3** → `audio/vs/scene06_p3.wav` (954 ký tự) · mood `nghiem_trang_gia`

```text
Nghe hợp lý đấy. Nhưng tôi còn phát hiện trên kính tủ đựng ngọc tại hiện trường có dấu vết trầy xước rất sâu, cứ như bị va đập bởi một bộ giáp kim loại cứng! Cốp! Cốp! Tiếng va chạm phát ra đanh gọn chẳng khác nào gõ vào tấm gỗ cứng hay bộ áo giáp xích của hiệp sĩ trung cổ! Quý vị hành khách đừng lầm tưởng lớp da sần sùi kia chỉ là vảy mềm thông thường. Năm hai ngàn không trăm mười chín, nhóm nghiên cứu của Maisano đã chụp cắt lớp vi tính và phát hiện ra một kỳ quan! Bên dưới lớp da của Rồng Komodo trưởng thành là hàng ngàn tấm xương nhỏ li ti gọi là osteoderms đan xen chặt chẽ như một bộ áo giáp xích tự nhiên! Các mảnh xương hình hoa thị và hình sao này bao phủ kín từ đỉnh đầu, cổ cho tới bốn chân, giúp nó chống lại những cú cắn xé chí mạng từ chính đồng loại của mình! Điều kỳ lạ là những con non mới nở hoàn toàn không có bộ giáp xích xương này; chúng chỉ mọc dần lên khi đạt độ tuổi trưởng thành để bước vào những cuộc tranh giành lãnh thổ!
```
**Part 4** → `audio/vs/scene06_p4.wav` (639 ký tự) · mood `bi_hai`

```text
[surprise-oh] Chà, không có giáp xương khi còn nhỏ thì mấy chú rồng con làm sao sống sót nổi trước chính những gã hàng xóm khổng lồ háu đói như anh? Ồ, câu hỏi hay đấy anh bạn trưởng tàu! Lũ nhóc đó không chỉ trèo lên ngọn cây cao trốn đâu, chúng còn dùng một chiêu ngụy trang có mùi hơi... khó ngửi một chút! Khi chưa kịp leo lên cây mà gặp đồng loại to lớn đi ngang qua, rồng Komodo con sẵn sàng lăn mình vào đống phân tươi để bôi kín khắp cơ thể! Mùi hôi thối nồng nặc đó khiến những gã rồng trưởng thành tưởng nhầm là đồ bỏ đi nên ngoảnh mặt bước qua không thèm ăn thịt! Một màn thoát chết tuy hơi mất vệ sinh nhưng hiệu quả tuyệt đối!
```
**Part 5** → `audio/vs/scene06_p5.wav` (513 ký tự) · mood `am_ap`

```text
Khoan đã! Tôi còn thấy trong góc phòng anh đặt một chiếc xô nhựa, vài đôi giày cũ và một quả bóng vải! Một gã sát thủ máu lạnh lại thích chơi đồ chơi sao?! À, các nhà khoa học hành vi động vật từng ghi nhận chúng tôi cực kỳ thích chơi đùa với vật thể lạ trong điều kiện nuôi nhốt, thậm chí còn nhận ra mặt từng người chăm sóc! Kèm theo đó, hai nhánh đầu lưỡi chẻ đôi của chúng tôi hoạt động như bộ cảm biến lập thể: nhánh trái và nhánh phải đo độ đậm nhạt mùi hương độc lập để biết chính xác hướng đi của con mồi!
```
**Part 6** → `audio/vs/scene06_p6.wav` (629 ký tự) · mood `tram_bi_an`

```text
[laughter] Đúng là nghệ thuật sinh tồn vừa thông minh vừa không ngại bẩn! Tuy nhiên, quay lại vụ án tối nay: anh có bộ giáp xích xương cứng thật, nhưng khi kiểm tra kỹ dấu vết cạnh tủ kính... Vết trầy trên bệ nhung lại nằm ở độ cao sát sàn và tạo thành những vết răng cưa hình tam giác cực kỳ sắc bén, hoàn toàn không khớp với dấu chân của anh! Thêm nữa, nhiệt độ lạnh buốt ở hành lang toa trung tâm khiến tốc độ di chuyển của loài bò sát nặng nề như anh giảm đi rõ rệt trong bóng tối. Vậy là hung thủ không phải ngài Rắn, không phải gã Cá Sấu, cũng chẳng phải anh bạn Komodo này. Vậy vết cắt hình tam giác sắc lẹm kia từ đâu ra?
```
**Part 7** → `audio/vs/scene06_p7.wav` (148 ký tự) · mood `hao_hung`

```text
Vết răng cưa hình tam giác dày cộp... chuyên dùng để cắt xuyên xương sườn cá voi cổ đại... Chẳng lẽ nào hung thủ là bóng ma từ kỷ nguyên hóa thạch?!
```
**Part 8** → `audio/vs/scene06_p8.wav` (305 ký tự) · mood `tram_bi_an`

```text
Trong ánh sáng mờ ảo của Khoang Hơi Nóng trên Chuyến Tàu Xuyên Đêm, Thám Tử Cáo Đỏ bất ngờ đặt lên bàn một mẫu men răng hóa thạch cổ đại có ánh xà cừ kỳ lạ. Các nhà cổ sinh vật học từng phân tích đồng vị oxy bên trong lớp men răng ấy để đo nhiệt độ cơ thể thực sự của siêu quái thú Megalodon thời tiền sử.
```
**Part 9** → `audio/vs/scene06_p9.wav` (297 ký tự) · mood `nghiem_trang_gia`

```text
Kết quả cho thấy chúng sở hữu khả năng giữ nhiệt cục bộ, giúp máu ở cơ bơi và não bộ luôn ấm hơn nước biển lạnh giá xung quanh tới bảy độ C. Nhờ cơ thể ấm áp ấy, gã khổng lồ dài bằng cả toa tàu có thể tăng tốc truy đuổi con mồi ở những vùng nước sâu lạnh lẽo mà loài cá máu lạnh khác phải bỏ cuộc.
```
**Part 10** → `audio/vs/scene06_p10.wav` (309 ký tự) · mood `bi_hai`

```text
Vị khách khổng lồ vừa nghe nhắc tới chuyện bơi nhanh liền vỗ ngực tự hào, làm nước trong bể kính sánh ra ướt cả vạt áo choàng của bác Trưởng Tàu Tê Giác. Thế nhưng gã to xác lại quên mất một điểm yếu chí mạng: kích thước đồ sộ khiến mỗi ngày hắn cần tiêu thụ hàng tấn thịt tươi để duy trì lò sưởi sinh học đó!
```
**Part 11** → `audio/vs/scene06_p11.wav` (167 ký tự) · mood `tram_bi_an`

```text
Phía sau cánh cửa đồng thau nặng nề của Toa Số Sáu, bá chủ đại dương cổ đại Cá Mập Megalodon đang chờ đợi với những bí mật rợn người ngay từ khi còn nằm trong bụng mẹ!
```

### scene07 — CUỘC CHIẾN TRONG BỤNG MẸ & SỐNG THỌ 100 NĂM
*Thẻ chương:* NGHI PHẠM SỐ 5: MEGALODON

*Badge:* `TOA SỐ 6` · *mood mặc định:* `nghiem_trang_gia`

**Part 0** → `audio/vs/scene07_p0.wav` (561 ký tự) · mood `nghiem_trang_gia`

```text
Ánh sáng tím huyền bí của Toa Bảo Tàng Hóa Thạch bao trùm lấy không gian ngay khi ngài Thám Tử Cổ Điển bước qua cánh cửa đồng thau. Bơi lượn chậm rãi sau lớp kính cường lực dày ba lớp là bá chủ đại dương cổ đại: Cá Mập Megalodon với cặp kính tím và mã vạch bảo tàng kẹp bên vây. Chào ngài bá chủ từ thế kỷ Mi-ô-xen. Tại hiện trường toa trung tâm, chúng tôi tìm thấy những vết cắt hình tam giác có răng cưa cực kỳ sắc bén! Không một con dao hay móng vuốt bình thường nào cắt gọn được khung gỗ gụ bọc đồng như thế. Phải chăng ngài đã thò hàm ra ngoài phá tủ kính?
```
**Part 1** → `audio/vs/scene07_p1.wav` (300 ký tự) · mood `bi_hai`

```text
[laughter] Thám tử ơi là thám tử, ngài nhìn kỹ lại hình dạng hàm răng của tôi đi rồi hãy kết tội! Răng của tôi không dùng để cạy tủ kính đâu! Cá mập thời nay có răng mảnh dẻ như lưỡi dao để xé thịt cá nhỏ. Còn răng hình tam giác cân đối và dày cui của tôi được tạo ra cho một mục đích hoàn toàn khác!
```
**Part 2** → `audio/vs/scene07_p2.wav` (602 ký tự) · mood `hao_hung`

```text
Chính xác! Nghiên cứu hình thái học năm hai ngàn không trăm hai mươi mốt của Perez cùng cộng sự đã giải mã thiết kế vũ khí tối thượng này! Lớp men răng siêu dày kết hợp cạnh răng cưa mịn như lưỡi cưa sắt cho phép Megalodon cắn xuyên qua cả những thanh xương sườn đặc cứng của cá voi cổ đại mà không bị mẻ! Cùng năm đó, việc tái dựng lại cột sống hóa thạch gồm bốn mươi sáu đốt sống dài tới mười một mét tìm thấy tại Bỉ đã gây chấn động giới cổ sinh học! Kích thước đốt sống đồ sộ ấy chứng minh rằng thân hình thật của nó không chỉ to ngang mà còn sở hữu hệ cơ đuôi khỏe gấp nhiều lần để vượt đại dương!
```
**Part 3** → `audio/vs/scene07_p3.wav` (290 ký tự) · mood `tram_bi_an`

```text
Sức mạnh hủy diệt từ hàm răng tới cột sống thật đáng nể. Thế nhưng, điều khiến tôi tò mò hơn cả lại là hồ sơ tuổi tác trên mã vạch bảo tàng của ngài! Thông thường những kẻ săn mồi khổng lồ sẽ sống rất ngắn vì tốn quá nhiều năng lượng. Ấy thế mà tuổi thọ của ngài lại vượt ngoài mọi dự đoán!
```
**Part 4** → `audio/vs/scene07_p4.wav` (449 ký tự) · mood `hao_hung`

```text
Năm hai ngàn không trăm hai mươi mốt, nhà cổ sinh vật học Kenshu Shimada công bố nghiên cứu chấn động về các vòng tăng trưởng trên đốt sống Megalodon! Giống như vòng gỗ thân cây, mỗi năm sống sót để lại một vòng sụn mới. Kết quả đếm vòng cho thấy Megalodon có tuổi thọ trung bình từ tám mươi tám đến một trăm năm! Nhưng bí mật rợn người nhất được phát hiện trong chính công trình ấy không nằm ở tuổi già... mà nằm ở giai đoạn ngài còn chưa chào đời!
```
**Part 5** → `audio/vs/scene07_p5.wav` (392 ký tự) · mood `nghiem_trang_gia`

```text
Khoa học gọi đó là hiện tượng oophagy — tức là cuộc chiến sinh tồn tàn khốc diễn ra ngay bên trong bụng mẹ! Con cá mập con nở sớm nhất trong tử cung sẽ lập tức ăn thịt toàn bộ các phôi thai và trứng chưa nở xung quanh để nạp năng lượng khổng lồ! Nhờ cuộc thanh trừng tàn nhẫn ấy ngay từ trong trứng nước, khi vừa lọt lòng mẹ, một chú Megalodon sơ sinh đã dài ngang một người trưởng thành rồi!
```
**Part 6** → `audio/vs/scene07_p6.wav` (451 ký tự) · mood `tram_bi_an`

```text
Chưa hết đâu, khi soi kỹ men răng của những chú cá mập non thời cổ đại, giới khoa học còn tìm thấy cả bản đồ những vườn ươm bí mật của ngài nữa! Tại những vùng vịnh nước nông ấm áp đó, hàng trăm con Megalodon non tập trung sinh sống an toàn suốt nhiều năm đầu đời trước khi bơi ra đại dương sâu thẳm! Thế nhưng khi khí hậu Trái Đất nguội lạnh đi, mực nước biển rút xuống làm mất sạch các vườn ươm nông ấm này, khiến thế hệ kế cận không còn nơi trú ẩn!
```
**Part 7** → `audio/vs/scene07_p7.wav` (328 ký tự) · mood `bi_hai`

```text
[surprise-oh] Trời đất ơi, mới chưa đẻ ra mà đã ăn hết anh chị em để lớn, lớn lên lại mất sạch vườn ươm tuổi thơ! Thảo nào nhìn mặt ngài ấy lúc nào cũng lạnh lùng bất cần như thế! Thế mới xứng danh kẻ đứng đầu chuỗi thức ăn suốt mười lăm triệu năm chứ anh bạn cú mèo! Nhưng thám tử này, tôi đâu có lý do gì để trộm viên ngọc đó!
```
**Part 8** → `audio/vs/scene07_p8.wav` (419 ký tự) · mood `tram_bi_an`

```text
Quả thật vậy. Lớp kính bể của ngài dày ba lớp và khóa chặt bằng chốt đồng thau từ bên ngoài suốt từ ga khởi hành tới giờ. Ngài hoàn toàn vô can! Khoan đã... nếu vết răng cưa tam giác không phải của Megalodon, vậy thì tại sao trên mặt sàn cạnh tủ kính lại có vài hạt cát nhỏ và vệt bụi đất khô? Hạt cát và sỏi nhỏ... Không lẽ nào lại liên quan tới anh chàng Đặc vụ Tê Tê đang thu mình cuộn tròn dưới gầm bàn ăn ban nãy?!
```
**Part 9** → `audio/vs/scene07_p9.wav` (288 ký tự) · mood `tram_bi_an`

```text
Bước vào vùng ánh sáng tím của Toa Số Sáu, Thám Tử Cáo Đỏ lại phát hiện một vệt bột trắng mịn bám trên tay nắm cửa dẫn ra hành lang tối. Trong thế giới thực, anh bạn Tê Tê hay đi dạo ban đêm không dùng tiếng gầm để đánh dấu lãnh thổ, mà dùng tuyến mùi đặc biệt tiết ra thứ dịch hăng nồng.
```
**Part 10** → `audio/vs/scene07_p10.wav` (157 ký tự) · mood `bi_hai`

```text
Thậm chí khi gặp kẻ săn mồi quá lì lợm không chịu bỏ đi, Tê Tê có thể phun thứ chất lỏng mùi hắc gần giống axit butyric từ tuyến hậu môn để xua đuổi đối thủ!
```
**Part 11** → `audio/vs/scene07_p11.wav` (300 ký tự) · mood `hao_hung`

```text
Ít ai ngờ hiệp sĩ mặc giáp vảy sừng nặng nề này lại biết bơi cực giỏi bằng cách chủ động hít đầy không khí vào dạ dày như một chiếc phao cứu sinh tự nhiên! Chính chiếc phao hơi trong bụng ấy giúp Tê Tê vượt qua những con sông rộng giữa rừng già mà không bị lớp áo giáp vảy keratin kéo chìm xuống đáy.
```
**Part 12** → `audio/vs/scene07_p12.wav` (310 ký tự) · mood `nghiem_trang_gia`

```text
Nhưng ngài Thám Tử chỉ ra ngay một chi tiết đáng ngờ: nếu Tê Tê hoạt động về đêm và leo trèo khéo như vậy, anh ta hoàn toàn có thể đi qua hành lang không một tiếng động! Thêm vào đó, chiếc lưỡi dài gần bằng cả thân mình của Tê Tê gắn sâu tận xương chậu, giúp nó thò sâu vào những khe hẹp mà không cần dùng tay!
```
**Part 13** → `audio/vs/scene07_p13.wav` (136 ký tự) · mood `bi_hai`

```text
Hiệp sĩ Tê Tê vội xua tay thanh minh rằng lưỡi mình chỉ dùng để bắt kiến ăn tối chứ tuyệt đối không biết móc khóa két sắt bằng lưỡi đâu!
```
**Part 14** → `audio/vs/scene07_p14.wav` (164 ký tự) · mood `don_dap`

```text
Đúng lúc đó, tiếng còi tàu rít lên chói tai khi đoàn tàu vượt qua vùng rừng đêm rậm rạp! Hãy vào Toa Phóng Viên Đêm thẩm vấn kẻ không có răng nhưng lại nuốt sỏi đá!
```

### scene08 — LƯỠI NEO XƯƠNG ỨC & SỎI NGHIỀN THỨC ĂN
*Thẻ chương:* NGHI PHẠM SỐ 6: TÊ TÊ

*Badge:* `TOA SỐ 7` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene08_p0.wav` (496 ký tự) · mood `tram_bi_an`

```text
Toa Số Bảy tối om và yên tĩnh lạ thường, chỉ có ánh đèn pin nhỏ xíu hắt ra từ góc ghế bọc nỉ xanh lá cây. Đặc vụ Tê Tê đội chiếc đèn pin mỏ trên trán, mặc áo gilet nhiều túi, khẽ giật mình khi thấy ngài Thám Tử Cổ Điển đẩy cửa bước vào. Xin đừng căng thẳng quá, anh bạn đặc vụ nhút nhát. Tôi chỉ tới để hỏi về vài hạt sỏi nhỏ rơi ra từ túi áo của anh ở Toa Trung Tâm thôi! Chẳng lẽ anh đã dùng sỏi đá để ném vỡ tủ kính pha lê lấy cắp Viên Ngọc Tiến Hóa, rồi tiện tay giấu luôn vào ba lô kiểm lâm?
```
**Part 1** → `audio/vs/scene08_p1.wav` (247 ký tự) · mood `bi_hai`

```text
Ôi không! Xin thám tử đừng hiểu lầm! Tôi mà ném sỏi đi thì tối nay lấy gì để... tiêu hóa bữa tối của mình đây chứ?! Tôi có hàm răng nào đâu mà nhai thức ăn! Mấy viên sỏi nhỏ trong túi áo đó là gia vị dự phòng cho cái dạ dày đặc biệt của tôi đấy ạ!
```
**Part 2** → `audio/vs/scene08_p2.wav` (565 ký tự) · mood `hao_hung`

```text
Khoan đã, nuốt sỏi để tiêu hóa thức ăn? Nghe tưởng chuyện đùa nhưng hoàn toàn là sự thật giải phẫu được Heath ghi nhận năm một ngàn chín trăm chín mươi hai! Vì tiến hóa bỏ đi toàn bộ răng hàm, Tê Tê phải nuốt thêm những viên sỏi nhỏ gọi là gastroliths vào bên trong dạ dày của mình! Lớp niêm mạc dạ dày của nó dày cộp như lớp sừng cứng, phủ đầy gai nhọn và co bóp cực mạnh kết hợp cùng đống sỏi đá kia để nghiền nát hàng ngàn xác kiến mối cứng! Nói một cách hình tượng thì Tê Tê mang hẳn một chiếc máy nghiền đá mini chạy bằng cơ bắp ngay bên trong ổ bụng của mình!
```
**Part 3** → `audio/vs/scene08_p3.wav` (270 ký tự) · mood `tram_bi_an`

```text
Thật là một chiếc mề gà tự nhiên tuyệt đỉnh! Nhưng còn một điều nữa làm tôi băn khoăn suốt nãy giờ: chiếc lưỡi siêu dài của anh được cất ở đâu? Theo logic giải phẫu thông thường, một chiếc lưỡi dài hàng chục phân phải gắn vào xương hàm hoặc xương móng ngay dưới cằm chứ?
```
**Part 4** → `audio/vs/scene08_p4.wav` (544 ký tự) · mood `hao_hung`

```text
Chính xác là công trình nghiên cứu năm một ngàn chín trăm chín mươi lăm của giáo sư Chan đã khiến giới giải phẫu học phải trầm trồ kinh ngạc! Lưỡi của Tê Tê hoàn toàn không neo vào xương hàm hay cổ họng! Nó chạy tuốt xuống bên dưới lồng ngực và neo chặt thẳng vào mỏm xương ức! Khi nghỉ ngơi, chiếc lưỡi khổng lồ ấy được cuộn gọn gàng vào một túi chứa đặc biệt nằm ngay trong khoang ngực gần xương chậu! Thiết kế táo bạo này giúp Tê Tê phóng lưỡi sâu vào những ngóc ngách tổ mối chật hẹp nhất mà chẳng làm cồng kềnh khuôn mặt nhỏ nhắn chút nào!
```
**Part 5** → `audio/vs/scene08_p5.wav` (314 ký tự) · mood `bi_hai`

```text
[surprise-oh] Chà, giấu cả cái lưỡi dài vào trong lồng ngực! Thế khi anh chàng đào bới trong hang mối đầy bụi đất và hàng ngàn con mối lính cắn xé, mắt với tai anh không bị sưng vù lên sao? Ồ không đâu bác trưởng tàu! Tạo hóa trang bị cho Tê Tê bộ kính bảo hộ và nút bịt tai tự động tích hợp sẵn ngay trên mặt rồi!
```
**Part 6** → `audio/vs/scene08_p6.wav` (419 ký tự) · mood `nghiem_trang_gia`

```text
Ngay trước khi thò mũi vào tổ kiến hay tổ mối hung dữ, Tê Tê có khả năng khép chặt cả hai lỗ mũi và đóng kín hai lỗ tai bằng cơ vòng chuyên dụng! Đồng thời đôi mí mắt dày bất thường đóng sập lại giúp ngăn chặn hoàn toàn axit kiến và những cú cắn điên cuồng từ đội quân mối lính bảo vệ tổ! Bịt tai, nhắm mắt, khóa mũi và thò lưỡi từ lồng ngực ra hút mồi — một đặc vụ hoạt động trong bóng tối hoàn hảo tới từng mi-li-mét!
```
**Part 7** → `audio/vs/scene08_p7.wav` (434 ký tự) · mood `don_dap`

```text
Chưa hết đâu nhé, khi di chuyển trên mặt đất, anh còn có dáng đi vô cùng kỳ lạ nữa: gập ngược bộ móng vuốt khổng lồ vào trong để đi bằng đốt ngón tay! Đúng thế ạ! Bộ móng đào đất dài ngang cả cẳng tay quý giá lắm, tôi phải đi bằng mu bàn chân kiểu võ sĩ quyền anh để khỏi làm mòn mũi khoan của mình! Thậm chí khi gặp dòng sông cản đường, tôi chỉ cần hít đầy không khí vào dạ dày làm phao nổi rồi bơi băng qua bờ bên kia dễ như ăn kẹo!
```
**Part 8** → `audio/vs/scene08_p8.wav` (304 ký tự) · mood `tram_bi_an`

```text
Khoan đã! Nếu anh là bậc thầy hoạt động trong bóng tối hoàn hảo như thế, chẳng phải khi đèn tàu tắt phụt ba mươi giây, anh là người duy nhất không bị mù đường sao?! Hơn nữa, tại sao trên tay áo gilet của anh lại có một mảnh vải nhung màu đỏ ruby... giống hệt tấm vải lót dưới bệ đựng Viên Ngọc Tiến Hóa?!
```
**Part 9** → `audio/vs/scene08_p9.wav` (304 ký tự) · mood `bi_hai`

```text
Á! Cái đó... cái đó là... tôi chỉ lỡ va vào rèm cửa lúc chạy đi trốn thôi mà! Tôi thề là tôi không hề đập vỡ tủ kính! Bình tĩnh nào anh bạn nhỏ. Sợi chỉ đỏ này đúng là từ bệ nhung, nhưng tôi nhận thấy trên đó không có mảnh kính vỡ nào cả. Tôi tạm ghi nhận tình tiết này và sẽ quay lại gặp anh ở toa cuối!
```
**Part 10** → `audio/vs/scene08_p10.wav` (310 ký tự) · mood `nghiem_trang_gia`

```text
Ngồi trong Toa Phóng Viên Đêm ngập tràn mùi gỗ thông, Thám Tử Cáo Đỏ lật giở hồ sơ hải dương học để đối chiếu lịch trình di chuyển của vị khách số tám. Vào mỗi mùa thu, Cá Mập Trắng thường tập trung quanh những hòn đảo có rừng tảo bẹ dày đặc, tận dụng bóng tối dưới đáy biển để tung cú đớp bất ngờ từ dưới lên.
```
**Part 11** → `audio/vs/scene08_p11.wav` (156 ký tự) · mood `tram_bi_an`

```text
Không chỉ là thợ săn đơn độc, sự hiện diện của Cá Mập Trắng còn giữ cân bằng cho cả hệ sinh thái biển bằng cách kiểm soát đàn hải cẩu không ăn cạn nguồn cá.
```
**Part 12** → `audio/vs/scene08_p12.wav` (154 ký tự) · mood `bi_hai`

```text
Ấy thế mà trên chuyến tàu này, tay võ sĩ đại dương lại tỏ ra cực kỳ sốt ruột vì khoang nước muối hơi chật và cứ nằng nặc đòi xuống trạm kế tiếp để đi săn.
```
**Part 13** → `audio/vs/scene08_p13.wav` (311 ký tự) · mood `tram_bi_an`

```text
Điều kỳ lạ là vết cắt hình tam giác trên tấm rèm nhung đỏ tại toa trung tâm lại có góc cạnh sắc lẹm giống hệt vết răng cưa của loài săn mồi biển cả. Nhưng ngài Thám Tử vẫn giữ vẻ điềm tĩnh lạ thường, bởi một tay đấm to lớn như Cá Mập Trắng liệu có thể chui lọt qua ô cửa nhỏ để lấy chiếc đồng hồ vàng hay không?
```
**Part 14** → `audio/vs/scene08_p14.wav` (151 ký tự) · mood `hao_hung`

```text
Sợi chỉ đỏ ở áo Tê Tê, cộng thêm vết cắt tam giác chưa rõ chủ nhân... Mảnh ghép đang dần hướng về gã võ sĩ cứ đòi xuống tàu ở Toa Số Tám: Cá Mập Trắng!
```

### scene09 — CẢM BIẾN ĐIỆN TỪ & QUÁN CÀ PHÊ GIỮA BIỂN
*Thẻ chương:* NGHI PHẠM SỐ 7: CÁ MẬP TRẮNG

*Badge:* `TOA SỐ 8` · *mood mặc định:* `don_dap`

**Part 0** → `audio/vs/scene09_p0.wav` (535 ký tự) · mood `don_dap`

```text
Cánh cửa đồng thau của Toa Số Tám vừa mở ra, không khí mát lạnh mang theo mùi muối biển phả ra từ bể đấu trường kính lớn. Võ sĩ Cá Mập Trắng quấn băng đô đỏ ngang trán, chiếc đai vô địch vàng lấp lánh quanh bụng, mắt liếc nhìn ngài Thám Tử Cổ Điển đầy vẻ cảnh giác. Chào nhà vô địch đại dương. Ban nãy ở Toa Ăn Uống, mới chỉ thấy tờ giấy nhắc tên Cá Voi Sát Thủ mà anh đã nhảy dựng lên đòi xuống tàu! Nhưng điều tôi thắc mắc hơn là: tại sao anh biết chắc có người đang tiến tới cửa toa mình ngay cả khi đèn hành lang còn chưa bật sáng?
```
**Part 1** → `audio/vs/scene09_p1.wav` (298 ký tự) · mood `bi_hai`

```text
[laughter] Ngài thám tử ơi, tôi chẳng cần mở đèn làm gì cho chói mắt! Trên mõm tôi lắp sẵn cả một dàn ra-đa điện từ nhạy hơn cả máy dò kim loại của cảnh sát đấy! Mọi người thường nghĩ cá mập chỉ biết đánh hơi mùi máu từ xa. Thực chất vũ khí săn mồi đáng sợ nhất của tôi lại là điện trường sinh học!
```
**Part 2** → `audio/vs/scene09_p2.wav` (687 ký tự) · mood `hao_hung`

```text
Khoa học gọi hệ thống chấm đen li ti chứa chất keo dẫn điện quanh mõm cá mập ấy là các ống Lorenzini! Ngay từ năm một ngàn chín trăm bảy mươi mốt, nhà khoa học Kalmijn đã thực hiện một thí nghiệm gây rúng động giới sinh vật học biển! Ông chôn giấu hoàn toàn những con cá bơn dưới lớp cát dày để chặn đứng tầm nhìn lẫn mùi hương, thậm chí bọc cả lớp màng cách ly hóa học! Ấy vậy mà cá mập vẫn lao thẳng xuống đớp chính xác vị trí con mồi chỉ nhờ cảm nhận điện trường cực nhỏ phát ra từ nhịp đập trái tim và cơ mang con cá ở ngưỡng một phần tỷ vôn! Nói cách khác, anh có thể nghe thấy từng nhịp tim đập thình thịch của bất kỳ kẻ nào đứng gần mình trong bóng tối mà chẳng cần nhìn thấy mặt!
```
**Part 3** → `audio/vs/scene09_p3.wav` (318 ký tự) · mood `tram_bi_an`

```text
Thật đáng gờm! Nhưng khoan đã... nếu hệ thống cảm biến của anh siêu nhạy như thế, vậy trong ba mươi giây mất điện, anh có nghe thấy nhịp tim của tên trộm chạy ngang toa mình không? Ơ... lúc đó tôi đang mải run rẩy lo sợ tàu chạy qua vùng biển có hai ả Cá Voi Sát Thủ nên tim tôi tự đập thình thịch át hết tín hiệu rồi!
```
**Part 4** → `audio/vs/scene09_p4.wav` (701 ký tự) · mood `nghiem_trang_gia`

```text
Hừm, lấy lý do tim đập nhanh để trốn tránh khai báo sao? Vậy còn chuyện hành trình bí mật hàng năm của anh giữa vùng biển hoang vắng thì sao? Năm hai ngàn không trăm mười, công trình theo dõi vệ tinh của Jorgensen đã vén màn một bí mật kỳ lạ mang tên Quán Cà Phê Cá Mập Trắng! Hàng trăm con Cá Mập Trắng bất ngờ rời bỏ vùng săn mồi béo bở ven bờ, bơi thẳng bốn ngàn cây số ra vùng hoang mạc đại dương chẳng có mấy thức ăn! Tại đó, chúng thực hiện những cú lặn sâu tới chín trăm mét xuống vùng nước lạnh tối om rồi lại ngoi lên theo chu kỳ suốt nhiều tháng liền! Giới khoa học tới nay vẫn tranh luận xem đó là chuyến đi săn mực khổng lồ tầng sâu hay một buổi hẹn hò ghép đôi bí mật giữa lòng đại dương!
```
**Part 5** → `audio/vs/scene09_p5.wav` (577 ký tự) · mood `don_dap`

```text
À, ra là đi hẹn hò bí mật ở quán cà phê giữa biển! Nhưng quay lại vụ án trên tàu: tại sao lúc anh bơi qua lại trong bể, tôi chẳng nghe thấy tiếng nước rẽ sóng ồn ào nào cả? Đó là nhờ bộ đồ bơi công nghệ cao tự nhiên của tôi đấy ngài thám tử: hàng triệu chiếc vảy răng siêu nhỏ gọi là dermal denticles! Bề mặt da cá mập không trơn nhẵn như cá thường mà phủ kín những rãnh siêu nhỏ giúp triệt tiêu dòng nước xoáy gây lực cản và tiếng ồn! Thậm chí các hãng đồ bơi Olympic và thiết kế vỏ tàu ngầm hiện đại của con người cũng phải sao chép cấu trúc vảy da cá mập để tăng tốc tối đa!
```
**Part 6** → `audio/vs/scene09_p6.wav` (434 ký tự) · mood `tram_bi_an`

```text
Chưa hết đâu, tôi còn nghe nói anh có cơ chế sưởi ấm riêng biệt cho đôi mắt và bộ não để nhìn rõ trong làn nước sâu lạnh giá chín trăm mét kia! Đúng thế! Mạng lưới trao đổi nhiệt chuyên dụng giữ cho võng mạc mắt và não bộ luôn ấm áp, giúp tôi phản xạ nhanh gấp nhiều lần trong nước lạnh! Và nếu lỡ có cắn nhầm vật lạ như tấm ván lướt sóng, chúng tôi thường chỉ dùng cú cắn thăm dò nhẹ nhàng chứ chẳng bao giờ tung lực săn mồi thật sự!
```
**Part 7** → `audio/vs/scene09_p7.wav` (361 ký tự) · mood `bi_hai`

```text
[laughter] Thám tử thấy chưa! Tôi vừa bơi êm, vừa có ra-đa điện từ, nhưng đáng tiếc là bể kính toa tám cũng có song sắt ngăn cách hoàn toàn với toa trung tâm! Đúng thế, anh có động cơ chạy trốn khỏi Cá Voi Sát Thủ thật, nhưng lại không có cơ hội rời khỏi bể nước. Tuy nhiên, lúc đèn tắt, hệ thống cảm biến điện của anh hẳn đã bắt được chuyển động trên trần toa!
```
**Part 8** → `audio/vs/scene09_p8.wav` (323 ký tự) · mood `hao_hung`

```text
Trong Toa Đấu Trường Kính ồn ào tiếng sóng, Thám Tử Cáo Đỏ lại chuyển hướng suy luận sang bầu trời cao nơi nữ phi công Đại Bàng Harpy đang chễm chệ trên xà gỗ. Trong tự nhiên, Đại Bàng Harpy thường tái sử dụng chiếc tổ khổng lồ trên ngọn cây cao suốt nhiều năm liền, liên tục gia cố bằng cành cây tươi để xua ký sinh trùng.
```
**Part 9** → `audio/vs/scene09_p9.wav` (152 ký tự) · mood `bi_hai`

```text
Đáng nói hơn, dù đã lớn gần bằng bố mẹ, chim non Harpy vẫn nổi tiếng là đứa con bám mẹ nhất nhì rừng rậm khi tiếp tục xin ăn thêm suốt hơn hai năm trời!
```
**Part 10** → `audio/vs/scene09_p10.wav` (149 ký tự) · mood `nghiem_trang_gia`

```text
Chính vì phải nuôi con lâu như vậy nên cặp bố mẹ Harpy chỉ đẻ một lứa duy nhất mỗi hai đến ba năm, dồn toàn bộ kỹ năng săn mồi tinh nhuệ cho hậu duệ.
```
**Part 11** → `audio/vs/scene09_p11.wav` (161 ký tự) · mood `tram_bi_an`

```text
Ngài Thám Tử mỉm cười ghi chú: một người mẹ kiên nhẫn và quan sát tinh tường từ trên cao chắc chắn đã nhìn thấy bóng dáng kẻ nào đó lướt qua nóc toa tàu đêm qua!
```
**Part 12** → `audio/vs/scene09_p12.wav` (246 ký tự) · mood `tram_bi_an`

```text
Trên trần toa trung tâm có cửa thông gió nhỏ vừa đúng sải cánh hoặc thân hình của những vị khách biết bay và biết leo trèo! Phi công Đại Bàng Harpy ở Toa Số Chín sắp phải đối mặt với bài thẩm vấn gắt gao nhất về chiếc lông vũ rơi tại hiện trường!
```

### scene10 — CƠ NGỰC 30% & THỊ LỰC GẤP 8 LẦN
*Thẻ chương:* NGHI PHẠM SỐ 8: ĐẠI BÀNG HARPY

*Badge:* `TOA SỐ 9` · *mood mặc định:* `hao_hung`

**Part 0** → `audio/vs/scene10_p0.wav` (508 ký tự) · mood `hao_hung`

```text
Toa Số Chín là đài quan sát mái vòm kính cao vút như một tán rừng mưa nhiệt đới thu nhỏ lơ lửng trên nóc đoàn tàu tốc hành. Trên thanh đồng thau cao sát vòm kính, Phi công Đại Bàng Harpy khoanh cánh đậu uy nghi, cặp kính bay đồng thau ánh lên vẻ kiêu hãnh. Chào ngài phi công bầu trời. Tôi vừa tìm thấy một chiếc lông vũ xám vướng ngay trên cửa thông gió trần toa trung tâm! Đừng nói với tôi là toa tàu chật hẹp nên ngài phi công không thể cất cánh bay thẳng đứng lên đường ống thông gió lúc tàu tắt đèn nhé!
```
**Part 1** → `audio/vs/scene10_p1.wav` (299 ký tự) · mood `bi_hai`

```text
[laughter] Thám tử tinh mắt đấy, chiếc lông vũ đó đúng là của tôi rụng ra... nhưng không phải tôi trộm ngọc! Đó là lông thay theo chu kỳ tự nhiên thôi mà! Với lại, ngài đừng đánh giá thấp khả năng bay thẳng đứng của tôi trong không gian chật hẹp nhé. Động cơ cất cánh của tôi cực kỳ khủng khiếp đấy!
```
**Part 2** → `audio/vs/scene10_p2.wav` (740 ký tự) · mood `hao_hung`

```text
Công trình nghiên cứu năm hai ngàn không trăm lẻ hai của Touchton chứng minh rằng cơ ngực của Đại Bàng Harpy chiếm tới ba mươi phần trăm toàn bộ trọng lượng cơ thể! Nhờ bộ cơ ngực siêu khỏe ấy, Harpy có thể tạo ra lực nâng tức thời để cất cánh thẳng đứng từ mặt đất bay vọt xuyên qua tán rừng rậm mà không cần đường băng chạy đà! Thú vị hơn nữa, nghiên cứu năm hai ngàn không trăm mười hai của Muñiz-López phát hiện chu kỳ thay lông của Harpy kéo dài gần hai năm liền! Lông cánh của chúng rụng từng cặp đối xứng rất chậm rãi suốt hai năm để giữ cân bằng khí động học tuyệt đối, không bao giờ mất khả năng săn mồi! Và sau khi ra ràng, chim non vẫn ở lại quanh tổ nhận thức ăn từ bố mẹ suốt hơn mười tháng trời ngay cả khi đã mọc đủ lông bay!
```
**Part 3** → `audio/vs/scene10_p3.wav` (461 ký tự) · mood `nghiem_trang_gia`

```text
Ngài bay giỏi như vậy, lại có đôi mắt nhìn xuyên kẽ lá... Vậy chắc chắn từ trên đài quan sát này, ngài đã nhìn thấy kẻ nào lẻn vào toa trung tâm lúc đèn sắp tắt! Quả thực đôi mắt của tôi giống như ống nhòm quân sự bậc nhất thế giới vậy thám tử ạ! Thị lực của đại bàng Harpy sắc bén gấp tám lần mắt người! Tôi có thể nhìn rõ từng cử động của một vật nhỏ chỉ hai xăng-ti-mét từ khoảng cách hai trăm mét! Nhưng lúc tàu chui vào đường hầm, trần toa tối đen như mực!
```
**Part 4** → `audio/vs/scene10_p4.wav` (585 ký tự) · mood `tram_bi_an`

```text
Chưa hết đâu, tôi còn thấy một chi tiết cực hay ở bộ móng vuốt của ngài: ngay cả khi ngủ say trên cành cây, ngón chân ngài vẫn không bao giờ buông lỏng! Đó là cơ chế gân khóa tự động đấy thám tử! Trọng lượng cơ thể đè xuống làm sợi gân kéo căng, tự động khóa chặt các ngón vuốt quanh cành cây suốt đêm! Nhờ vậy tôi có thể đứng ngủ thẳng giấc trên cành cây cao chót vót giữa cơn bão mà chẳng tốn một giọt sức lực nào để bám! Và về đời sống gia đình, cặp đôi đại bàng Harpy chúng tôi cực kỳ chung thủy một vợ một chồng suốt đời, cùng nhau tu sửa một chiếc tổ duy nhất suốt hàng chục năm!
```
**Part 5** → `audio/vs/scene10_p5.wav` (309 ký tự) · mood `bi_hai`

```text
[surprise-oh] Vậy thì ngài phi công hoàn toàn đứng yên tại chỗ suốt cơn mất điện sao? Thế còn chiếc lông vũ rơi trên cửa thông gió? Chiếc lông vũ đó đã rơi từ chiều lúc tôi kiểm tra hệ thống điều hòa không khí giúp trưởng tàu thôi! Nếu tôi bay trong ống thông gió chật hẹp đó thì cánh tôi kẹt cứng từ lâu rồi!
```
**Part 6** → `audio/vs/scene10_p6.wav` (309 ký tự) · mood `tram_bi_an`

```text
Vừa bước qua cửa toa, Thám Tử Cáo Đỏ nhận ra nhiệt độ trong Vườn Kính bỗng tăng nhẹ bởi công tử Tắc Kè Hoa vừa đổi màu da sang tông xanh ngọc mát mẻ. Các nghiên cứu sinh học hiện đại chỉ ra rằng ngoài khả năng ngụy trang, lớp da tắc kè hoa còn phản xạ mạnh tia cận hồng ngoại giúp giảm hấp thụ nhiệt mặt trời.
```
**Part 7** → `audio/vs/scene10_p7.wav` (296 ký tự) · mood `nghiem_trang_gia`

```text
Chưa hết, đôi mắt tháp pháo độc nhất vô nhị của chúng còn sử dụng thấu kính phân kỳ đặc biệt để đo chính xác khoảng cách tới con mồi chỉ bằng một mắt! Nhờ trí nhớ không gian sắc sảo, Tắc Kè Hoa nhớ chính xác từng nhánh cây và vị trí lá rậm trong khu vườn rộng lớn để di chuyển êm ru giữa màn đêm.
```
**Part 8** → `audio/vs/scene10_p8.wav` (159 ký tự) · mood `bi_hai`

```text
Thế nhưng công tử sành điệu vừa nghe bị nghi ngờ chui ống gió liền giãy nảy lên, khẳng định bộ vest lụa mới may của mình tuyệt đối không bao giờ chịu dính bụi!
```
**Part 9** → `audio/vs/scene10_p9.wav` (156 ký tự) · mood `tram_bi_an`

```text
Ngài Thám Tử bật đèn pin tia cực tím rọi lướt qua đôi găng tay của công tử, nhưng kỳ lạ thay lại chẳng tìm thấy bất kỳ dấu vết dầu mỡ nào của đường ống gió!
```
**Part 10** → `audio/vs/scene10_p10.wav` (313 ký tự) · mood `nghiem_trang_gia`

```text
Bù lại, ánh sáng tím lại làm lộ ra một đặc điểm sinh học cực kỳ thú vị: dưới tia cực tím, các hoa văn xương trên đầu tắc kè hoa phát sáng rực màu xanh lam huyền ảo. Các nhà khoa học tin rằng tín hiệu phát sáng bí mật này giúp chúng nhận diện đồng loại và đánh giá sức khỏe bạn đời giữa tán rừng nhiệt đới rậm rạp.
```
**Part 11** → `audio/vs/scene10_p11.wav` (154 ký tự) · mood `bi_hai`

```text
Công tử Tắc Kè Hoa khoái chí cười tít mắt, bảo rằng đây chính là trang sức dạ hội tự nhiên giúp anh ta tỏa sáng trong mọi bữa tiệc đêm không cần đèn chùm!
```
**Part 12** → `audio/vs/scene10_p12.wav` (157 ký tự) · mood `tram_bi_an`

```text
Thế nhưng nếu đôi tay công tử hoàn toàn sạch sẽ không dính bụi ống gió, vậy rốt cuộc ai mới là người đã leo lên trần toa tàu và để lại chiếc lông vũ xám kia?
```
**Part 13** → `audio/vs/scene10_p13.wav` (305 ký tự) · mood `hao_hung`

```text
Khoan đã! Thám Tử Cáo Đỏ chợt nhớ ra chiếc tổ khổng lồ của Đại Bàng Harpy rộng tới gần hai mét ngoài rừng Amazon thường được lót thêm lá xanh tươi mỗi tuần. Chính tập tính giữ vệ sinh tổ cực kỳ kỹ lưỡng ấy chứng tỏ nữ phi công Harpy rất ghét bụi bẩn và tuyệt đối không bao giờ chui vào ống gió đầy dầu mỡ!
```
**Part 14** → `audio/vs/scene10_p14.wav` (328 ký tự) · mood `tram_bi_an`

```text
Đúng là một chứng cứ vật lý thuyết phục! Sải cánh hai mét không thể xoay xở trong ống gió nhỏ được. Nhưng có một người bạn cùng ở khu rừng nhiệt đới lại chui vừa khít đấy! Bậc thầy leo trèo có đuôi làm chi thứ năm và đầu phát sáng tia cực tím... Hãy xem công tử Tắc Kè Hoa giải thích thế nào về những vết bám trên ống thông gió!
```

### scene11 — CHÂN KÌM 2-3 & PHÁT SÁNG TIA CỰC TÍM
*Thẻ chương:* NGHI PHẠM SỐ 9: TẮC KÈ HOA

*Badge:* `TOA SỐ 10` · *mood mặc định:* `bi_hai`

**Part 0** → `audio/vs/scene11_p0.wav` (576 ký tự) · mood `bi_hai`

```text
Toa Số Mười được trang trí như một nhà kính thực vật học Art Deco lộng lẫy với hàng trăm nhành cây xanh mướt và ánh đèn pha lê dịu nhẹ. Công tử Tắc Kè Hoa thắt cà vạt đen công sở ngay ngắn, đang cố nép mình vào tán lá xanh, hai mắt tháp pháo đảo tròn lo lắng nhìn cửa toa bật mở. Thôi nào công tử, đừng giả vờ làm chiếc lá nữa, chiếc cà vạt đen kia tố cáo cậu rồi! Tôi cần hỏi cậu về những vết trượt nhỏ trên ống thông gió đồng thau! Trần toa thông gió bằng đồng rất trơn và hẹp. Chỉ có một bậc thầy leo trèo kích thước gọn nhẹ như cậu mới bám dính lên đó được trong bóng tối!
```
**Part 1** → `audio/vs/scene11_p1.wav` (306 ký tự) · mood `bi_hai`

```text
Ái chà! Bị nhìn thấu rồi sao... à không! Ý tôi là... đúng là tôi leo trèo giỏi thật, nhưng tôi chỉ leo lên đó hít thở không khí cho đỡ ngột ngạt thôi mà! Ngài thám tử nhìn bàn tay tôi đi! Làm sao tôi cầm nổi hộp đựng Viên Ngọc Tiến Hóa nặng trịch khi mà tay chân tôi được thiết kế chỉ để kẹp chặt cành cây?
```
**Part 2** → `audio/vs/scene11_p2.wav` (430 ký tự) · mood `don_dap`

```text
Khoa học năm hai ngàn không trăm mười ba của Herrel mô tả bàn chân kìm đối xứng zygodactyl của tắc kè hoa như một kiệt tác cơ khí hoàn hảo! Ở hai chân trước, hai ngón hướng ra ngoài và ba ngón hướng vào trong; còn ở hai chân sau thì ngược lại, ba ngón ngoài kẹp hai ngón trong! Chưa hết, chiếc đuôi dài cuộn tròn còn đóng vai trò như chi thứ năm hoàn chỉnh có khả năng chịu trọn trọng lượng cơ thể khi vươn người qua khoảng trống!
```
**Part 3** → `audio/vs/scene11_p3.wav` (398 ký tự) · mood `tram_bi_an`

```text
Chân kìm khóa chặt, đuôi làm chi thứ năm... Nhưng có một bí mật về công tử Tắc Kè Hoa mà ngay cả trong bóng tối hoàn toàn cũng khiến hắn bị phát hiện! Quý vị hãy xem điều kỳ diệu gì xảy ra khi tôi chiếu tia cực tím lên đỉnh đầu công tử Tắc Kè Hoa nhé! Vụt! Toàn bộ các gờ xương trên sống mũi, đỉnh đầu và quanh hốc mắt của công tử Tắc Kè Hoa bỗng phát sáng huỳnh quang xanh lam rực rỡ như đèn neon!
```
**Part 4** → `audio/vs/scene11_p4.wav` (627 ký tự) · mood `hao_hung`

```text
Phát hiện gây chấn động năm hai ngàn không trăm mười tám của Prötzel trên tạp chí khoa học tự nhiên chứng minh gờ xương đầu tắc kè hoa phát huỳnh quang sinh học! Lớp vảy mỏng trong suốt phủ trên các u xương hộp sọ hoạt động như cửa sổ cho tia cực tím đi qua, kích thích xương phát ra ánh sáng xanh lam giao tiếp bí mật trong rừng! Chưa dừng lại ở đó, công tử Tắc Kè Hoa còn sở hữu thêm tầng tế bào sắc tố iridophore nằm sâu bên dưới da chuyên dùng để phản xạ lại tia hồng ngoại mặt trời! Và mỗi buổi sáng sớm lạnh giá trên tàu, cậu ta lại tự động chuyển da sang màu đen thẫm để hấp thụ tối đa hơi ấm trước khi bắt đầu ngày mới!
```
**Part 5** → `audio/vs/scene11_p5.wav` (359 ký tự) · mood `bi_hai`

```text
[laughter] Và đó cũng là lý do công tử Tắc Kè Hoa có chứng cứ ngoại phạm! Nếu cậu ta chui vào ống thông gió tối om, ánh sáng tia cực tím từ đèn khử trùng hành lang sẽ làm đầu cậu ta sáng rực như bóng đèn rồi! Thêm nữa, với thói quen ghi nhớ bản đồ vị trí từng cành cây quen thuộc, cậu ta chẳng bao giờ chịu rời khỏi vườn kính an toàn của mình lúc nửa đêm đâu!
```
**Part 6** → `audio/vs/scene11_p6.wav` (132 ký tự) · 🎭 cameo `co_tro_ly`

```text
Vậy là chín trên mười hành khách đều có lý do hợp lý rồi sao thám tử?! Chỉ còn duy nhất Bà Trùm Linh Cẩu Đốm ở Toa Số Mười Một thôi!
```
**Part 7** → `audio/vs/scene11_p7.wav` (291 ký tự) · mood `nghiem_trang_gia`

```text
Sau khi rời Vườn Kính, Thám Tử Cáo Đỏ bước vào Toa Thảo Nguyên nơi bà trùm Linh Cẩu Đốm đang ngồi ung dung nhâm nhi món sườn hầm xương cứng. Trong thế giới hoang dã, linh cẩu đốm nổi tiếng với sức bền chạy đường dài đáng nể, có thể duy trì tốc độ bốn mươi cây số một giờ suốt nhiều dặm liền.
```
**Part 8** → `audio/vs/scene11_p8.wav` (292 ký tự) · mood `tram_bi_an`

```text
Điểm kỳ dị hơn nữa nằm ở hệ tiêu hóa siêu hạng: chúng nghiền nát xương động vật giàu canxi rồi thải ra phân trắng tinh như phấn viết bảng! Không chỉ săn mồi giỏi, bầy linh cẩu còn tổ chức tuần tra ranh giới lãnh thổ rất bài bản và giao tiếp bằng hơn mười kiểu tiếng kêu khác nhau tùy thứ bậc.
```
**Part 9** → `audio/vs/scene11_p9.wav` (155 ký tự) · mood `bi_hai`

```text
Bà trùm cười khà khà khẳng định nếu mình muốn lấy chiếc đồng hồ vàng, bà sẽ đi thẳng vào cửa chính chứ chẳng thèm chui rúc ống thông gió làm gì cho bẩn áo!
```
**Part 10** → `audio/vs/scene11_p10.wav` (137 ký tự) · mood `tram_bi_an`

```text
Nghe câu nói ấy kết hợp với vệt phấn trắng kỳ lạ ở đầu toa sáu, ánh mắt của Thám Tử Cáo Đỏ chợt lóe sáng một tia suy đoán cực kỳ táo bạo!
```
**Part 11** → `audio/vs/scene11_p11.wav` (322 ký tự) · mood `nghiem_trang_gia`

```text
Xét về cấu trúc xã hội, bầy linh cẩu đốm tuân theo chế độ mẫu hệ tuyệt đối, nơi ngay cả con cái non tuổi nhất vẫn có địa vị cao hơn con đực trưởng thành. Điều đáng kinh ngạc là não bộ vùng thùy trán của linh cẩu đốm phát triển rất mạnh, giúp chúng giải quyết các bài toán hợp tác nhóm phức tạp ngang ngửa loài linh trưởng!
```
**Part 12** → `audio/vs/scene11_p12.wav` (158 ký tự) · mood `bi_hai`

```text
Thảo nào bà trùm trên tàu luôn giữ phong thái điềm tĩnh như đang điều hành cả một tập đoàn lớn, chẳng hề nao núng trước ánh mắt soi xét của thám tử lừng danh.
```
**Part 13** → `audio/vs/scene11_p13.wav` (163 ký tự) · mood `tram_bi_an`

```text
Nhưng chính trí thông minh vượt trội ấy lại là lý do khiến bà trùm có thể tính toán chuẩn xác từng phút một để phối hợp nhịp nhàng trong vụ mất tích bí ẩn đêm nay!
```
**Part 14** → `audio/vs/scene11_p14.wav` (457 ký tự) · mood `nghiem_trang_gia`

```text
Không chỉ có trí óc sắc bén, hàm răng và cơ nhai khổng lồ của Linh Cẩu Đốm tạo ra lực cắn ngang ngửa gấu nâu, nghiền vụn cả xương đùi linh dương cứng nhất. Ấy thế mà khi ở gần đàn con nhỏ, bà mẹ linh cẩu lại cực kỳ dịu dàng, chăm chút từng miếng ăn và bảo vệ con trước cả sư tử đầu đàn hung dữ! Chính sự kết hợp giữa bộ não thông minh, sức bền chạy đường dài và tinh thần đồng đội sắt đá khiến Linh Cẩu Đốm trở thành đối thủ khó lường nhất trên thảo nguyên.
```
**Part 15** → `audio/vs/scene11_p15.wav` (141 ký tự) · mood `nghiem_trang_gia`

```text
Đúng thế! Mà bà trùm này lại đang đòi lật đổ chính anh để nắm quyền kiểm soát đoàn tàu! Hãy sang Toa Thảo Nguyên gặp kẻ mưu trí nhất đêm nay!
```

### scene12 — TRÍ TUỆ GIẢI ĐỐ & CHỮ KÝ MÙI HƯƠNG
*Thẻ chương:* NGHI PHẠM SỐ 10: LINH CẨU ĐỐM

*Badge:* `TOA SỐ 11` · *mood mặc định:* `nghiem_trang_gia`

**Part 0** → `audio/vs/scene12_p0.wav` (626 ký tự) · mood `nghiem_trang_gia`

```text
Toa Số Mười Một được bài trí sang trọng bậc nhất trên chuyến tàu Hoang Dã Express, với rèm nhung vàng đồng, thảm da báo giả và ngai gỗ chạm khắc tinh xảo. Bà trùm Linh Cẩu Đốm đội chiếc vương miện vàng lệch nhẹ trên đầu, chuỗi ngọc trai trắng lấp lánh trước ngực, ánh mắt sắc sảo nhìn thẳng vào ngài Thám Tử Cổ Điển. Chào quý bà quyền lực của đồng cỏ. Có hai nhân chứng khai rằng trước khi tàu vào đường hầm, quý bà từng hỏi thăm rất kỹ về cơ chế khóa kép của tủ kính toa trung tâm! Đừng nói với tôi là quý bà hỏi cho vui. Một kẻ đứng đầu gia tộc tám mươi thành viên chẳng bao giờ làm việc gì mà không có tính toán chiến lược!
```
**Part 1** → `audio/vs/scene12_p1.wav` (321 ký tự) · mood `bi_hai`

```text
[laughter] Thám tử quả nhiên nhìn người rất chuẩn xác! Tôi có hỏi thăm cái khóa kép đó thật... bởi vì tôi thích những câu đố đòi hỏi sự hợp tác thông minh! Đừng đem mấy lời đồn ngu ngốc trong phim hoạt hình ra đánh giá trí tuệ của tôi nhé thám tử. Về khoản giải đố phối hợp đồng đội, cả khu rừng phải gọi tôi bằng sư phụ!
```
**Part 2** → `audio/vs/scene12_p2.wav` (633 ký tự) · mood `hao_hung`

```text
Không hề nói quá chút nào đâu quý vị hành khách! Năm hai ngàn không trăm lẻ chín, Christine Drea và Allisa Carter đã thực hiện một thí nghiệm chấn động! Các nhà khoa học thiết kế một bệ thức ăn treo cao đòi hỏi phải có hai cá thể kéo cùng lúc hai sợi dây mới mở được nắp hộp; nếu chỉ một con kéo thì thất bại hoàn toàn! Kết quả khiến cả giới nghiên cứu sửng sốt: các cặp Linh Cẩu Đốm giải thành công một trăm phần trăm thử thách, phối hợp ăn ý ngay từ lần đầu mà không cần huấn luyện trước! Thậm chí khi so sánh tốc độ xử lý vấn đề nhóm, Linh Cẩu Đốm còn giải quyết câu đố nhanh và hiệu quả hơn cả loài tinh tinh thông minh bậc nhất!
```
**Part 3** → `audio/vs/scene12_p3.wav` (229 ký tự) · mood `tram_bi_an`

```text
Một bộ óc tập thể siêu việt! Nhưng làm sao một loài thú ăn thịt đồng cỏ lại sở hữu khả năng tư duy chiến lược sắc bén tới nhường ấy? Câu trả lời nằm ngay bên trong cấu trúc vỏ não trước khổng lồ của dòng họ nhà tôi đấy thám tử ạ!
```
**Part 4** → `audio/vs/scene12_p4.wav` (469 ký tự) · mood `hao_hung`

```text
Nghiên cứu năm hai ngàn lẻ bảy của Kay Holekamp chỉ ra rằng Linh Cẩu Đốm có phần vỏ não trước phát triển vượt trội tỷ lệ thuận với độ phức tạp của xã hội đàn! Để sinh tồn trong một đế chế đông tới hàng chục cá thể, mỗi con linh cẩu phải ghi nhớ chính xác ai cao hơn ai, ai là đồng minh của ai và ai vừa nợ mình một ân huệ! Cứ mỗi lần giải quyết xung đột hay lập liên minh tranh giành quyền lực, não bộ của chúng lại được rèn luyện hệt như những chính trị gia lão luyện!
```
**Part 5** → `audio/vs/scene12_p5.wav` (597 ký tự) · mood `don_dap`

```text
Chưa hết đâu nhé, các nhà sinh vật học năm hai ngàn mười ba của Theis còn phát hiện thêm một bí mật khó tin về hệ thống liên lạc mùi hương của quý bà! Đúng thế! Mỗi gia tộc Linh Cẩu Đốm có một đội quân vi khuẩn lên men riêng biệt sống trong tuyến mùi, tạo ra chữ ký mùi hương độc quyền không thể làm giả! Nhờ vậy dù đi xa hàng chục cây số trong đêm tối, chỉ cần ngửi lướt qua dấu mùi trên ngọn cỏ là biết ngay đây là người nhà hay kẻ lạ đột nhập! Thêm vào đó, trái tim của loài linh cẩu nặng tới gần một phần trăm trọng lượng cơ thể, giúp chúng chạy đuổi mồi đường dài bền bỉ mà chẳng hề biết mệt!
```
**Part 6** → `audio/vs/scene12_p6.wav` (319 ký tự) · mood `bi_hai`

```text
[surprise-oh] Vậy thì chết chắc rồi thám tử ơi! Trí thông minh hơn cả tinh tinh, lại biết phối hợp mở khóa kép, vậy bà trùm này dư sức mở tủ kính toa trung tâm rồi! Khoan đã anh bạn trưởng tàu! Nếu tôi dùng trí thông minh của mình để mở tủ kính, tôi cần gì phải đập vỡ mặt kính pha lê làm rơi mảnh vụn đầy sàn nhà chứ?!
```
**Part 7** → `audio/vs/scene12_p7.wav` (305 ký tự) · mood `tram_bi_an`

```text
Rời Toa Thảo Nguyên của Chuyến Tàu Xuyên Đêm, ngài Thám Tử lật lại cuốn sổ da, rà soát từng chứng cứ vật lý tưởng chừng rời rạc từ đầu hành trình tới giờ. Một vết răng tam giác trên rèm nhung, một sợi chỉ đỏ vướng dưới đế giày, một chiếc lông vũ xám ở cửa gió trần, và vệt bột phấn trắng trên tay nắm cửa!
```
**Part 8** → `audio/vs/scene12_p8.wav` (299 ký tự) · mood `nghiem_trang_gia`

```text
Khi ghép bốn dữ kiện ấy theo đúng trình tự thời gian từ lúc đồng hồ điểm mười hai giờ đêm, một kịch bản tinh vi không ngờ bỗng hiện lên rõ mồn một. Hóa ra không một hành khách nào làm việc một mình, mà cả bốn dấu vết đều thuộc về những thời điểm khác nhau khi đoàn tàu vừa vượt qua đường hầm đá tối!
```
**Part 9** → `audio/vs/scene12_p9.wav` (148 ký tự) · mood `bi_hai`

```text
Bác Trưởng Tàu Tê Giác đứng bên cạnh nghe tới đây thì toát mồ hôi hột, vội lấy khăn chấm trán vì sợ chính mình cũng bị liệt vào danh sách đồng phạm!
```
**Part 10** → `audio/vs/scene12_p10.wav` (141 ký tự) · mood `tram_bi_an`

```text
Thám Tử Cáo Đỏ phì cười vỗ vai bác Trưởng Tàu, bảo bác hãy yên tâm cầm đèn lồng dẫn đường xuống kiểm tra ổ khóa két sắt ở tầng hầm phía dưới.
```
**Part 11** → `audio/vs/scene12_p11.wav` (321 ký tự) · mood `nghiem_trang_gia`

```text
Trên đường bước xuống cầu thang xoắn, ngài Thám Tử tổng kết lại một phát hiện thú vị: tất cả mười vị khách đều sở hữu cơ chế phòng vệ và săn mồi mang tính chuyên môn hóa cực cao. Từ nọc độc thần kinh của Hổ Mang Chúa, lớp giáp sừng của Tê Tê cho tới khả năng giữ nhiệt máu nóng của Cá Mập Trắng và Megalodon thời tiền sử.
```
**Part 12** → `audio/vs/scene12_p12.wav` (169 ký tự) · mood `bi_hai`

```text
Bác Trưởng Tàu Tê Giác nghe xong liền gật gù cảm thán rằng làm người giữ vé trên chuyến tàu toàn siêu sao thế giới tự nhiên đúng là áp lực ngang ngửa đi vào rừng Amazon!
```
**Part 13** → `audio/vs/scene12_p13.wav` (154 ký tự) · mood `tram_bi_an`

```text
Và cũng chính vì hiểu rõ bản tính từng loài, kẻ chủ mưu thực sự đã khéo léo mượn đặc điểm của nhiều hành khách để tạo ra màn đánh lạc hướng hoàn hảo nhất!
```
**Part 14** → `audio/vs/scene12_p14.wav` (271 ký tự) · mood `nghiem_trang_gia`

```text
Bà trùm nói hoàn toàn chính xác! Đây chính là điểm mấu chốt khiến vụ án tối nay trở nên kỳ lạ nhất trong sự nghiệp của tôi! Nhưng trước khi tập hợp tất cả mọi người, tôi cần xuống Toa Hầm Hàng Hóa phía dưới kiểm tra một bằng chứng cuối cùng để khóa chặt toàn bộ suy luận!
```

### scene13 — TÁI HIỆN 30 GIÂY TRONG ĐƯỜNG HẦM
*Thẻ chương:* BẰNG CHỨNG VẬT LÝ KHÔNG THỂ CHỐI CÃI

*Badge:* `TOA HẦM HÀNG` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene13_p0.wav` (382 ký tự) · mood `tram_bi_an`

```text
Toa Hầm Hàng Hóa nằm ngay bên dưới Toa Trung Tâm, chật kín những hòm gỗ đóng dấu hải quan, dây thừng và ánh đèn bão vàng vọt rung lắc. Ngài Thám Tử Cổ Điển đặt chiếc hộp đựng mẫu vật lên bàn gỗ, cẩn thận xếp cạnh nhau bốn manh mối thu được từ đầu đêm tới giờ. Nào anh bạn cú mèo trưởng tàu, anh có thấy điều kỳ lạ khi tôi đặt bốn vật chứng này nằm cạnh nhau dưới ánh kính lúp không?
```
**Part 1** → `audio/vs/scene13_p1.wav` (157 ký tự) · 🎭 cameo `co_tro_ly`

```text
Thú thật là tôi thấy rối như tơ vò rồi thám tử ạ! Người thì gầm tần số thấp, kẻ ngủ nửa não, người lại phát sáng tia cực tím... chẳng biết ai là thủ phạm cả!
```
**Part 2** → `audio/vs/scene13_p2.wav` (545 ký tự) · mood `nghiem_trang_gia`

```text
Hãy dùng vật lý học để tái hiện lại đúng ba mươi giây đèn tắt trong đường hầm vừa rồi. Bí mật nằm ở quy luật rơi của mảnh kính vỡ! Khi tôi soi kỹ mặt cắt của những mảnh pha lê rơi trên tấm thảm nhung đỏ, toàn bộ các mảnh kính lớn đều văng ra... phía bên ngoài hành lang! Khoan đã! Nếu một tên trộm đứng ngoài đập vỡ tủ kính để thò tay vào lấy ngọc, mảnh kính vỡ phải bắn vào bên trong bệ nhung chứ?! Đúng thế! Mảnh kính bắn ra ngoài chứng tỏ lực tác động xuất phát từ một chiếc búa hẹn giờ gắn sẵn bên trong hộp... hoặc từ một cú đánh lạc hướng!
```
**Part 3** → `audio/vs/scene13_p3.wav` (549 ký tự) · mood `don_dap`

```text
Hãy xâu chuỗi lại toàn bộ sự thật vừa được kiểm chứng qua mười toa tàu: Thứ nhất: Rắn Hổ Mang Chúa ghét khí lạnh, Cá Sấu ngủ nửa não canh cửa, Cá Voi Xanh và Megalodon bị khóa chặt sau ba lớp kính cường lực! Thứ hai: Rồng Komodo di chuyển chậm trong gió lạnh, Cá Mập Trắng bận hoảng loạn vì tin đồn Cá Voi Sát Thủ, còn Đại Bàng Harpy sải cánh hai mét không chui vừa ống thông gió! Thứ ba: Tắc Kè Hoa mà chui vào ống thông gió sẽ bị đèn UV hành lang chiếu sáng rực đầu như bóng đèn, còn Linh Cẩu Đốm thông minh chẳng bao giờ thèm đập vỡ kính thô bạo!
```
**Part 4** → `audio/vs/scene13_p4.wav` (168 ký tự) · mood `tram_bi_an`

```text
Vậy thì chỉ còn lại duy nhất một người trên chuyến tàu này có đủ cả ba điều kiện: đi lại hoàn hảo trong bóng tối, giữ sợi chỉ nhung đỏ và mang theo sỏi đá trong túi áo!
```
**Part 5** → `audio/vs/scene13_p5.wav` (114 ký tự) · 🎭 cameo `co_tro_ly`

```text
Đặc vụ Tê Tê! Chính anh ta đã lẻn vào toa trung tâm lúc đèn tắt phải không thám tử?! Mau còng tay anh ta lại ngay!
```
**Part 6** → `audio/vs/scene13_p6.wav` (322 ký tự) · mood `bi_hai`

```text
[laughter] Bình tĩnh nào anh bạn cú mèo! Nếu Đặc vụ Tê Tê là tên trộm thật, tại sao cậu ta lại ngây thơ để rơi sỏi đá và giữ nguyên sợi chỉ đỏ trên áo cho tôi bắt bài dễ dàng thế? Và điều quan trọng nhất: làm sao một sinh vật không có lấy một chiếc răng nào lại có thể bẻ gãy chiếc ổ khóa đồng thau trên tủ kính được chứ?!
```
**Part 7** → `audio/vs/scene13_p7.wav` (300 ký tự) · mood `tram_bi_an`

```text
Dưới ánh đèn dầu vàng vọt của Toa Hầm Hàng Hóa, Thám Tử Cáo Đỏ rắc một lớp bụi phấn mỏng lên ổ khóa đồng thau của chiếc két sắt bị mở tung. Kỳ lạ thay, ổ khóa hoàn toàn không hề có dấu hiệu cạy phá thô bạo, mà được mở êm ái bằng chính chiếc chìa khóa dự phòng cất trong phòng trực của bác Trưởng Tàu!
```
**Part 8** → `audio/vs/scene13_p8.wav` (315 ký tự) · mood `nghiem_trang_gia`

```text
Chưa hết, lớp bụi than từ đầu máy hơi nước đọng bên trong khay nhung chứng tỏ chiếc đồng hồ vàng đã được nhấc ra trước khi con tàu bước vào đường hầm thứ hai. Mọi mảnh ghép về đặc điểm sinh học của mười vị khách VIP giờ đây trở thành chiếc chìa khóa vàng giúp giải thích tại sao mỗi người lại xuất hiện đúng chỗ ấy.
```
**Part 9** → `audio/vs/scene13_p9.wav` (155 ký tự) · mood `bi_hai`

```text
Bác Trưởng Tàu Tê Giác lúc này mới ớ người nhận ra chiếc chìa khóa dự phòng trên thắt lưng mình thực ra là đồ giả bằng đồng sơn vàng đã bị tráo từ tối qua!
```
**Part 10** → `audio/vs/scene13_p10.wav` (134 ký tự) · mood `hao_hung`

```text
Thám Tử Cáo Đỏ mỉm cười đầy đắc thắng, cất kính lúp vào túi áo khoác dạ nâu và khẳng định màn kịch lớn nhất đêm nay đã tới hồi hạ màn!
```
**Part 11** → `audio/vs/scene13_p11.wav` (322 ký tự) · mood `tram_bi_an`

```text
Ngài Thám Tử chỉ tay lên chiếc đồng hồ treo tường bằng đồng trong khoang hầm: kim đồng hồ vẫn chạy đều tăm tắp, chứng tỏ hệ thống điện từ đầu máy không hề bị ngắt. Điều đó có nghĩa là vụ đánh tráo không hề xảy ra trong bóng tối hỗn loạn, mà diễn ra ngay trước mắt mọi người lúc đoàn tàu đang dừng lấy nước ở trạm giữa đèo!
```
**Part 12** → `audio/vs/scene13_p12.wav` (156 ký tự) · mood `bi_hai`

```text
Bác Trưởng Tàu Tê Giác vỗ trán cái bốp vì nhớ ra lúc tàu dừng lấy nước, bác có rời phòng trực đúng năm phút để đi pha một bình trà gừng nóng cho hành khách!
```
**Part 13** → `audio/vs/scene13_p13.wav` (148 ký tự) · mood `hao_hung`

```text
Mọi manh mối cuối cùng đã khớp nhau tới từng milimet! Giờ là lúc triệu tập tất cả mười vị khách VIP lên Toa Đầu Tàu để vạch trần chân tướng thật sự!
```
**Part 14** → `audio/vs/scene13_p14.wav` (460 ký tự) · mood `tram_bi_an`

```text
Trước khi rời khoang hầm, ngài Thám Tử còn cẩn thận nhặt lên một mảnh giấy ghi chú nhỏ viết bằng mực tàng hình chỉ hiện chữ khi hơ nhẹ gần ngọn đèn dầu. Trên mảnh giấy ghi vỏn vẹn một câu đố hóc búa: chỉ những sinh vật vượt qua bài kiểm tra tiến hóa khắc nghiệt nhất mới xứng đáng nhìn thấy ánh bình minh! Bác Trưởng Tàu Tê Giác đọc xong liền tròn mắt kinh ngạc: hóa ra toàn bộ vụ án đêm nay chính là bài sát hạch đặc biệt do chính ngài Thám Tử bí mật sắp đặt?
```
**Part 15** → `audio/vs/scene13_p15.wav` (225 ký tự) · mood `hao_hung`

```text
Đã tới lúc rồi! Hãy kéo cần gạt đồng thau truyền tin, tập hợp toàn bộ mười hành khách VIP lên Toa Đầu Tàu ngay lập tức! Màn phá án kinh điển nhất lịch sử Hoang Dã Express sắp chính thức bắt đầu trước khi đoàn tàu cập ga cuối!
```

### scene14 — VÉN MÀN BÍ ẨN & SỰ THẬT BẤT NGỜ
*Thẻ chương:* BÌNH MINH LÓ DẠNG — SỰ THẬT CHỈ CÓ MỘT

*Badge:* `TOA ĐẦU TÀU` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene14_p0.wav` (537 ký tự) · mood `tram_bi_an`

```text
Ánh bình minh vàng nhạt đầu tiên xuyên qua tầng mây tuyết, rọi sáng Toa Đầu Tàu rộng lớn nơi cả mười hành khách VIP đang tề tựu đông đủ. Không khí căng thẳng tới mức người ta có thể nghe rõ tiếng đồng hồ quả quýt tích tắc trên tay chú cú mèo trưởng tàu. Ngài Thám Tử Cổ Điển chậm rãi bước lên bục gỗ phía trước tấm bảng sơ đồ đoàn tàu, ánh mắt quét qua từng gương mặt của mười nghi phạm. Thưa quý vị hành khách, suốt đêm qua chúng ta đã đi qua mười một toa tàu, lật mở hàng chục bí mật sinh học kỳ diệu chưa từng được ghi trong hồ sơ cũ.
```
**Part 1** → `audio/vs/scene14_p1.wav` (573 ký tự) · mood `nghiem_trang_gia`

```text
Quý vị đều có những vũ khí tối thượng: từ tiếng gầm hai ngàn năm trăm héc của Rắn Hổ Mang Chúa, dòng máu diệt khuẩn của Cá Sấu Nước Mặn... Cho tới cuốn nhật ký sáp tai của Cá Voi Xanh, áo giáp xương của Rồng Komodo và tuổi thọ một trăm năm từ trong bụng mẹ của Megalodon! Cộng thêm cảm biến một phần tỷ vôn của Cá Mập Trắng, cơ ngực ba mươi phần trăm của Đại Bàng Harpy, ánh sáng cực tím của Tắc Kè Hoa và trí tuệ giải đố của Linh Cẩu Đốm! Thế nhưng... tất cả chín vị khách trên đều có chứng cứ ngoại phạm không thể chối cãi! Vậy thì Viên Ngọc Tiến Hóa thực sự đang ở đâu?!
```
**Part 2** → `audio/vs/scene14_p2.wav` (325 ký tự) · mood `don_dap`

```text
Mọi ánh mắt lập tức đổ dồn vào nhân vật im lặng và rụt rè nhất từ đầu chuyến đi tới giờ: Đặc vụ Tê Tê! Ôi không! Là chú Tê Tê sao?! Tôi biết ngay mà, anh ta có sợi chỉ nhung đỏ dính trên tay áo gilet và biết đi lại trong bóng tối! Khoan đã anh bạn trưởng tàu! Đừng kết tội oan cho người hùng thầm lặng của chuyến tàu đêm nay!
```
**Part 3** → `audio/vs/scene14_p3.wav` (362 ký tự) · mood `am_ap`

```text
[surprise-oh] Cái gì cơ?! Người hùng thầm lặng?! Thám tử nói vậy nghĩa là sao? Sợi chỉ nhung đỏ và mảnh kính vỡ kia thì sao ạ?! Hãy mở chiếc ba lô kiểm lâm của Đặc vụ Tê Tê ra cho toàn thể quý vị cùng chiêm ngưỡng ngay bây giờ! Lách cách! Bên trong chiếc ba lô là chiếc hộp nhung đỏ còn nguyên vẹn, và nằm lấp lánh bên trong chính là Viên Ngọc Tiến Hóa sáng rực!
```
**Part 4** → `audio/vs/scene14_p4.wav` (591 ký tự) · mood `tram_bi_an`

```text
Thưa quý vị, chính tôi đã bí mật nhờ Đặc vụ Tê Tê bảo vệ Viên Ngọc Tiến Hóa ngay trước khi tàu chui vào đường hầm! Khi phát hiện có kẻ gian định trà trộn lên tàu đánh cắp viên ngọc lúc mất điện, tôi cần một người bảo vệ đáng tin cậy nhất, khiêm nhường nhất và biết hoạt động trong bóng tối! Khi đèn tàu tắt phụt trong đường hầm, chiếc tủ kính giả đặt ở toa trung tâm đã tự kích hoạt cơ chế vỡ kính đánh lạc hướng... Còn đặc vụ Tê Tê thì lặng lẽ cuộn tròn ôm viên ngọc thật về toa an toàn! Sợi chỉ nhung đỏ trên tay áo cậu ta chính là dấu vết lúc nhận mật lệnh từ tay tôi trước giờ khởi hành!
```
**Part 5** → `audio/vs/scene14_p5.wav` (289 ký tự) · mood `bi_hai`

```text
[laughter] Trời đất ơi! Hóa ra suốt cả đêm nay chúng ta nghi ngờ lẫn nhau, cãi vã ầm ĩ ở Toa Ăn Uống, còn kẻ bị hiểu lầm nhút nhát nhất lại chính là người bảo vệ báu vật! Và xin lỗi anh bạn Tê Tê nhé! Từ giờ trở đi không ai được phép coi thường đặc vụ không răng biết nuốt sỏi này nữa đâu!
```
**Part 6** → `audio/vs/scene14_p6.wav` (703 ký tự) · mood `am_ap`

```text
Quý vị hành khách thân mến, đó cũng là thông điệp sâu sắc nhất mà Chuyến Tàu Tốc Hành Xuyên Đêm muốn gửi gắm trong tập đặc biệt hôm nay! Thực chất, Viên Ngọc Tiến Hóa không phải là một món đồ trang sức bằng pha lê nằm trong tủ kính. Nó chính là sự đa dạng kỳ diệu đang chảy trong huyết quản của mỗi loài vật! Từ tiếng gầm của Rắn Hổ Mang Chúa, giáp mặt trời của Cá Sấu, bài ca đại dương của Cá Voi Xanh cho tới chiếc lưỡi neo xương ức của Tê Tê... mỗi loài đều là một kiệt tác độc bản không thể thay thế! Và câu hỏi dành cho quý vị đang theo dõi trên màn hình: Trong mười vị khách đặc biệt trên chuyến tàu đêm nay, bạn ấn tượng với bí mật khoa học của loài vật nào nhất? Hãy bình luận ngay bên dưới nhé!
```
**Part 7** → `audio/vs/scene14_p7.wav` (332 ký tự) · mood `hao_hung`

```text
Khi ánh bình minh rực rỡ tràn qua khung cửa kính Toa Đầu Tàu, toàn bộ mười quái kiệt tự nhiên bỗng bật cười sảng khoái vì hiểu ra trò chơi thử thách trí tuệ suốt đêm qua. Từ cú đớp hàm năm tấn của Cá Sấu, màn đóng băng thân nhiệt của Rùa, đến khả năng đọc điện trường của Cá Mập, mỗi kỹ năng đều là kiệt tác tiến hóa hàng triệu năm.
```
**Part 8** → `audio/vs/scene14_p8.wav` (307 ký tự) · mood `nghiem_trang_gia`

```text
Chuyến tàu xuyên đêm không chỉ là một vụ án phá giải chiếc đồng hồ vàng, mà còn là hành trình chiêm ngưỡng trí tuệ sinh tồn kỳ diệu của thiên nhiên hoang dã. Mười vị khách dù đến từ đại dương sâu thẳm, rừng mưa rậm rạp hay thảo nguyên nắng cháy đều chứng minh sự cân bằng tuyệt mỹ của hệ sinh thái Trái Đất.
```
**Part 9** → `audio/vs/scene14_p9.wav` (273 ký tự) · mood `bi_hai`

```text
Bác Trưởng Tàu Tê Giác bấy giờ mới thở phào nhẹ nhõm, tự tay pha một ấm trà nóng mời cả hội đồng quái kiệt vừa nhâm nhi vừa kể chuyện phiếm. Còn ngài Cá Mập Trắng thì vẫn lẩm bẩm hỏi xem ga tới có bán hải sản tươi sống không khiến cả toa tàu lại được trận cười nghiêng ngả!
```
**Part 10** → `audio/vs/scene14_p10.wav` (302 ký tự) · mood `am_ap`

```text
Dưới ánh nắng ban mai ấm áp, mười quái kiệt cùng nhau nâng ly nước ép trái cây chúc mừng chuyến hành trình kỳ diệu trên Chuyến Tàu Xuyên Đêm đã về đích an toàn. Mỗi tập phim từ năm mươi mốt tới sáu mươi đều để lại một bài học quý giá về sự thích nghi tuyệt vời của muôn loài trước thiên nhiên rộng lớn.
```
**Part 11** → `audio/vs/scene14_p11.wav` (527 ký tự) · mood `tram_bi_an`

```text
Khoan đã... đoàn tàu Hoang Dã Express của chúng ta vẫn chưa dừng hẳn đâu! Tiếng còi tàu lại vừa hú vang phía trước đường chân trời mới! Mùa sau, từ Tập sáu mươi mốt trở đi, những vùng đất hoang dã bí ẩn hơn nữa đang chờ đón chúng ta với những quái kiệt chưa từng lộ diện! Hãy nhấn đăng ký kênh và bật chuông thông báo để không bỏ lỡ tấm vé bước lên chuyến hành trình tiếp theo cùng Vẽ Chuyện Hoang Dã! Còn bây giờ, bình minh đã lên... Vụ án Chuyến Tàu Xuyên Đêm chính thức khép lại! Xin chào và hẹn gặp lại quý vị ở ga kế tiếp!
```
**Part 12** → `audio/vs/scene14_p12.wav` (459 ký tự) · mood `tram_bi_an`

```text
Ấy khoan đã quý vị ơi! Trước khi đoàn tàu thực sự dừng bánh tại nhà ga cuối cùng, Thám Tử Cáo Đỏ vừa rút từ trong cặp da ra một tập hồ sơ đóng dấu mật màu đỏ thẫm! Trong tập hồ sơ hậu kỳ này là những phép so sánh đối chiếu cực kỳ thú vị giữa mười vị khách VIP mà ngay cả những nhà tự nhiên học kỳ cựu cũng phải bật ngửa! Hãy cùng điểm qua bảng xếp hạng những kỷ lục khó tin nhất của các hành khách trên chuyến tàu Hoang Dã Express ngay trước giờ xuống ga nhé!
```
**Part 13** → `audio/vs/scene14_p13.wav` (483 ký tự) · mood `hao_hung`

```text
Kỷ lục đầu tiên thuộc về sức bền và kích thước: nếu đặt Cá Voi Xanh nằm cạnh đoàn tàu mười toa của chúng ta, chiều dài của ngài ấy vẫn ngang ngửa một toa rưỡi! Trong khi đó, nếu xét về mật độ vũ khí trên từng xăng-ti-mét cơ thể, Hổ Mang Chúa chỉ nặng vài cân nhưng lượng nọc trong một cú cắn đủ hạ gục cả một con voi trưởng thành. Còn xét về độ lì lợm qua hàng triệu năm lịch sử, Cá Sấu Nước Mặn và Tê Tê gần như giữ nguyên thiết kế áo giáp hoàn hảo từ thời tiền sử tới tận ngày nay!
```
**Part 14** → `audio/vs/scene14_p14.wav` (447 ký tự) · mood `nghiem_trang_gia`

```text
Tiếp theo là bảng xếp hạng giác quan siêu phàm: Đại Bàng Harpy nhìn rõ mục tiêu nhỏ xíu từ khoảng cách hai trăm mét giữa tán rừng rậm rạp âm u. Không hề kém cạnh, Tắc Kè Hoa lại xoay hai mắt độc lập để quét trọn không gian ba trăm sáu mươi độ xung quanh mà chẳng cần nhúc nhích đầu dù chỉ một ly! Trong khi đó dưới làn nước tối đen, Cá Mập Trắng lại bỏ qua ánh sáng mà dùng hàng trăm lỗ cảm biến điện để nghe nhịp tim của con mồi ẩn mình dưới cát!
```
**Part 15** → `audio/vs/scene14_p15.wav` (476 ký tự) · mood `bi_hai`

```text
Và cuối cùng là giải thưởng phong cách ẩm thực kỳ dị nhất đoàn tàu: Rồng Komodo ăn một bữa no nê rồi nằm nghỉ cả tháng trời không cần đụng đũa thêm lần nào! Ngược lại hoàn toàn, bà trùm Linh Cẩu Đốm lại nhai rốp rốp cả xương ống cứng nhất như bánh quy giòn tan để không lãng phí bất kỳ chút canxi quý giá nào! Riêng bạo chúa cổ đại Megalodon thì ngậm ngùi nhận giải kẻ ăn nhiều nhất lịch sử đại dương khi mỗi ngày phải nạp khối lượng thức ăn nặng bằng cả một chiếc xe tải nhỏ!
```
**Part 16** → `audio/vs/scene14_p16.wav` (474 ký tự) · mood `am_ap`

```text
Mười loài vật, mười tuyệt kỹ tiến hóa khác biệt hoàn toàn, nhưng tất cả đều góp phần giữ nhịp đập sống động cho hành tinh xanh kỳ diệu của chúng ta! Đoàn tàu Hoang Dã Express đã chính thức kéo còi cập bến ga Bình Minh! Cảm ơn quý vị khán giả đã đồng hành trọn vẹn suốt hành trình dài hơn một tiếng đồng hồ! Đừng quên để lại bình luận cho kênh biết vị khách nào trên Chuyến Tàu Xuyên Đêm khiến bạn ấn tượng nhất nhé! Chúc quý vị một ngày thật nhiều năng lượng và hẹn gặp lại!
```
**Part 17** → `audio/vs/scene14_p17.wav` (462 ký tự) · mood `bi_hai`

```text
À suýt nữa thì quên mất một chi tiết thú vị cuối cùng: bác Trưởng Tàu Tê Giác vẫn đang đứng ở cửa toa phát phiếu bốc thăm trúng thưởng vé tàu mùa sau cho khán giả! Chỉ cần bình luận tên loài vật bạn thích nhất bên dưới, biết đâu chuyến tàu Hoang Dã Express tiếp theo sẽ ghé đón bạn tới vùng đất bí ẩn mới! Còn ngài Thám Tử Cáo Đỏ thì xin phép châm lại tẩu thuốc và khép cuốn sổ tay trinh thám lại tại đây! Hẹn gặp lại quý vị ở những hành trình rực rỡ phía trước!
```
**Part 18** → `audio/vs/scene14_p18.wav` (445 ký tự) · mood `tram_bi_an`

```text
Ấy khoan đã quý vị ơi! Khi đoàn tàu vừa lăn bánh rời ga Bình Minh, bác Trưởng Tàu Tê Giác lại hớt hải chạy tới gõ cửa khoang riêng của Thám Tử Cáo Đỏ! Hóa ra trên sân ga vừa nhận được một túi thư hỏi đáp nóng hổi từ khán giả gửi về hỏi những câu cực kỳ hóc búa liên quan tới mười vị khách VIP! Thám Tử Cáo Đỏ bật cười bảo rằng đã phá án xong xuôi thì ngại gì mà không giải mã nốt vài lầm tưởng kinh điển nhất của giới tự nhiên ngay trên toa tàu!
```
**Part 19** → `audio/vs/scene14_p19.wav` (600 ký tự) · mood `bi_hai`

```text
Câu hỏi đầu tiên hỏi rằng có thật Rắn Hổ Mang Chúa lúc nào cũng hung hăng rượt đuổi con người như trong phim hành động hay không? Thực tế hoàn toàn ngược lại nhé quý vị: dù sở hữu lượng nọc thần kinh đáng sợ, Hổ Mang Chúa cực kỳ nhút nhát và luôn ưu tiên lẩn tránh khi nghe tiếng bước chân người! Chỉ khi bị dồn vào đường cùng hoặc khi rắn mẹ đang canh giữ ổ trứng lá khô quý giá, nó mới buộc phải dựng cao cổ bành mang để cảnh báo đối phương! Thắc mắc thứ hai nhắm thẳng vào anh bạn Cá Sấu Nước Mặn: liệu loài bò sát khổng lồ này có thực sự khóc thương con mồi lúc đang ăn như truyền thuyết vẫn đồn?
```
**Part 20** → `audio/vs/scene14_p20.wav` (803 ký tự) · mood `nghiem_trang_gia`

```text
Các nhà sinh học giải thích rằng tuyến lệ của cá sấu tiết nước mắt để bôi trơn mắt và thải bớt muối dư thừa, hoàn toàn không liên quan tới cảm xúc buồn thương! Câu hỏi thứ ba gửi tới quý bà Cá Voi Xanh: tại sao một sinh vật nặng hàng trăm tấn lại chỉ ăn những chú nhuyễn thể bé xíu xiu bằng đầu ngón tay? Bí mật nằm ở hiệu suất năng lượng: đại dương có hàng tỷ tấn nhuyễn thể tập trung thành đàn dày đặc, giúp cá voi hớp một ngụm là thu được hàng triệu calo mà không tốn sức đuổi bắt! Thắc mắc thứ tư dành cho Vua Rồng Komodo: phải chăng vết cắn của nó nguy hiểm chỉ nhờ vi khuẩn bẩn trong khoang miệng chứ chẳng hề có tuyến nọc độc nào? Các nghiên cứu chụp cộng hưởng từ hiện đại đã xác nhận Rồng Komodo sở hữu tuyến nọc độc thực thụ ở hàm dưới giúp làm tụt huyết áp và ngăn đông máu con mồi cực nhanh!
```
**Part 21** → `audio/vs/scene14_p21.wav` (612 ký tự) · mood `hao_hung`

```text
Câu hỏi thứ năm hỏi về Cá Mập Trắng: có đúng là loài sát thủ đại dương này sẽ bị chết ngạt ngay lập tức nếu dừng bơi dù chỉ vài giây hay không? Sự thật là nhiều loài cá mập vẫn biết tận dụng dòng hải lưu ngầm giàu oxy để nằm nghỉ tại các hang đá dưới đáy biển mà không cần quạt mang liên tục! Còn đối với câu hỏi về cặp đôi rừng rậm Đại Bàng Harpy và Tắc Kè Hoa: cả hai có chung bí quyết gì để giữ thăng bằng hoàn hảo trên những cành cây đung đưa? Nếu Đại Bàng Harpy dùng chiếc đuôi dài làm bánh lái lượn lách giữa tán rừng rậm, thì Tắc Kè Hoa lại biến chiếc đuôi thành mỏ neo thứ năm bám chặt mọi nhành cây nhỏ!
```
**Part 22** → `audio/vs/scene14_p22.wav` (315 ký tự) · mood `am_ap`

```text
Bác Trưởng Tàu Tê Giác nghe xong liền vỗ tay rào rào, bảo rằng tập phụ lục giải đáp hôm nay đúng là món quà tri ân quá đỗi tuyệt vời cho những khán giả tò mò nhất! Chuyến tàu Hoang Dã Express giờ đây thực sự khuất bóng sau rặng núi xa, mang theo mọi ký ức đẹp đẽ của mùa phim thứ sáu để chuẩn bị cho hành trình mới!
```

### Shorts → `audio/vs/shorts.wav`

```text
Nửa đêm trên chuyến tàu Hoang Dã Express! Đèn vụt tắt trong đường hầm và Viên Ngọc Tiến Hóa bỗng dưng biến mất không dấu vết! Trên tàu nhốt chung mười hành khách nguy hiểm nhất hành tinh! Ngài Rắn Hổ Mang Chúa gầm gừ tần số thấp dưới hai ngàn năm trăm héc bằng túi khí phổi! Cá Sấu Nước Mặn nằm ngủ một nửa bộ não, mắt trái mở trừng trừng canh cửa với dòng máu kháng khuẩn siêu hạng! Cá Voi Xanh nặng trăm tấn giấu cuốn nhật ký stress lịch sử ngay trong nút sáp tai và bơm oxy nuôi cả đại dương! Rồng Komodo mặc sẵn áo giáp xích xương dưới da chỉ ăn mười hai bữa mỗi năm, còn Megalodon sống thọ tới một trăm năm từ cuộc chiến trong bụng mẹ! Cá Mập Trắng dò nhịp tim con mồi ở ngưỡng một phần tỷ vôn, Đại Bàng Harpy sở hữu cơ ngực ba mươi phần trăm bay thẳng đứng! Tắc Kè Hoa phát sáng huỳnh quang xanh lam dưới tia cực tím, Linh Cẩu Đốm giải đố đồng đội nhanh hơn cả tinh tinh, còn Tê Tê giấu lưỡi tận xương ức! Ai là kẻ đã đập vỡ tủ kính trong ba mươi giây bóng tối kinh hoàng đó?! Bấm ngay vào video dài để cùng Thám Tử Cổ Điển phá án trên chuyến tàu xuyên đêm này nhé!
```

**Whisper prompt:** `Chuyến Tàu Xuyên Đêm, Hoang Dã Express, Thám Tử Cổ Điển, Viên Ngọc Tiến Hóa, Rắn Hổ Mang Chúa, Cá Sấu Nước Mặn, Cá Voi Xanh, Rồng Komodo, Cá Mập Megalodon, Tê Tê, Cá Mập Trắng, Đại Bàng Harpy, Tắc Kè Hoa, Linh Cẩu Đốm, osteoderms, crocodilin, White Shark Café, Lorenzini, oophagy, gastroliths, zygodactyl, prehensile, cortisol, Poirot`

**display_fix (chữ đọc → chữ hiện trên phụ đề):**

| Lời đọc | Phụ đề |
|---|---|
| hai ngàn năm trăm héc | 2.500 Hz |
| hai ngàn năm trăm | 2.500 |
| ba mươi mốt phần trăm | 31% |
| ba mươi phần trăm | 30% |
| chín trăm mét | 900m |
| bốn ngàn cây số | 4.000km |
| bốn ngàn ki-lô-mét | 4.000km |
| tám mươi tám đến một trăm năm | 88-100 năm |
| tám mươi tám | 88 |
| một trăm năm | 100 năm |
| mười một mét | 11m |
| bốn mươi sáu đốt sống | 46 đốt sống |
| bốn mươi sáu | 46 |
| mười hai bữa | 12 bữa |
| năm hai ngàn không trăm hai mươi mốt | năm 2021 |
| năm hai ngàn không trăm mười chín | năm 2019 |
| năm hai ngàn không trăm mười tám | năm 2018 |
| năm hai ngàn không trăm mười lăm | năm 2015 |
| năm hai ngàn không trăm mười ba | năm 2013 |
| năm hai ngàn không trăm mười | năm 2010 |
| năm hai ngàn không trăm lẻ chín | năm 2009 |
| năm hai ngàn không trăm lẻ năm | năm 2005 |
| năm một ngàn chín trăm chín mươi mốt | năm 1991 |
| năm một ngàn chín trăm bảy mươi mốt | năm 1971 |
| thập niên một ngàn chín trăm sáu mươi | thập niên 1960 |
| thập niên một ngàn chín trăm ba mươi | thập niên 1930 |
| bốn loài | 4 loài |
| bảy vùng | 7 vùng |
| mười toa | 10 toa |
| mười hành khách | 10 hành khách |
| hai năm | 2 năm |
| mười tháng | 10 tháng |
| ba lần | 3 lần |
| hai ngón | 2 ngón |
| ba ngón | 3 ngón |
| năm phần | 5 phần |
| một trăm phần trăm | 100% |
| một nửa | 1/2 |
| một tỷ | 1 tỷ |
| một phần tỷ | 1 phần tỷ |
| một phần ba | 1/3 |
| một phần trăm | 1% |
| chín phần mười | 90% |
| tám lần | 8 lần |
| hai ngàn không trăm hai mươi mốt | 2021 |
| hai ngàn không trăm mười chín | 2019 |
| hai ngàn không trăm mười tám | 2018 |
| hai ngàn không trăm mười lăm | 2015 |
| hai ngàn không trăm mười ba | 2013 |
| hai ngàn không trăm mười hai | 2012 |
| hai ngàn không trăm mười | 2010 |
| hai ngàn không trăm lẻ chín | 2009 |
| hai ngàn không trăm lẻ năm | 2005 |
| hai ngàn không trăm lẻ hai | 2002 |
| hai ngàn lẻ bảy | 2007 |
| một ngàn chín trăm chín mươi lăm | 1995 |
| một ngàn chín trăm chín mươi hai | 1992 |
| một ngàn chín trăm chín mươi mốt | 1991 |
| một ngàn chín trăm tám mươi mốt | 1981 |
| một ngàn chín trăm bảy mươi chín | 1979 |
| một ngàn chín trăm bảy mươi mốt | 1971 |
| một ngàn chín trăm sáu mươi | 1960 |
| bốn mươi lăm | 45 |
| mười lần | 10 lần |
| ba ngàn | 3.000 |
| mười sáu ngàn cây số | 16.000km |
| chín mươi cân | 90kg |
| hai trăm mét | 200m |
| hai xăng-ti-mét | 2cm |
| hai mươi bốn tháng | 24 tháng |
| mười lăm triệu năm | 15 triệu năm |
| hai trăm triệu năm | 200 triệu năm |
| một trăm năm mươi tấn | 150 tấn |
| một trăm mét | 100m |
| năm mươi | 50 |
| không một | 0 |
| một tiếng | 1 tiếng |
| một con | 1 con |
| một lần | 1 lần |
| Không một con | 0 con |
| ngàn con | ngàn con |
| trăm con | trăm con |
| hàng trăm ngàn tấn | hàng trăm ngàn tấn |
| tám trăm | 800 |
| sáu mươi | 60 |
| bốn mươi | 40 |
| ba mươi | 30 |
| hai mươi | 20 |
| mười hai | 12 |
| mười một | 11 |
| Mười Một | 11 |
| mười | 10 |
| chín | 9 |
| tám | 8 |
| bảy | 7 |
| sáu | 6 |
| năm | 5 |
| bốn | 4 |
| ba | 3 |
| hai | 2 |

## 4. Phân cảnh video dài — từng beat

Cột *Lời thoại lúc hình hiện* lấy từ `audio/long_words_fixed.json` (đúng những chữ giọng đọc nói khi hình trên màn hình). Sticker: `giá trị · nhãn · bên/y · target[x,y]` (tỉ lệ 0..1 trên ảnh gốc, là điểm mũi tên chỉ vào).

### scene01 · VỤ MẤT TÍCH VIÊN NGỌC TIẾN HÓA · 257.3s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:07.3 (7.3s) | L01 | Nửa đêm. Cơn bão tuyết gầm rú trắng xóa qua 7 vùng khí hậu khắc nghiệt, nơi đoàn tàu hơi nước Hoang Dã Express đang xé màn đêm lao đi. |  | Đoàn tàu hơi nước cổ điển phong cách Art Deco thập niên 1930 rẽ tuyết lao đi trong đêm bão xanh thẫm, đèn pha vàng rực, khói trắng cuồn cuộn; KHÔNG có ngài Thám Tử trong cảnh này. |
| b02 | 00:07.3–00:14.0 (6.6s) | L02 | Trên tấm vé đồng thau mạ vàng khắc nổi 4 chữ: Chuyến Tàu Xuyên Đêm. Một chuyến đi chỉ dành riêng cho 10 hành khách nguy hiểm nhất hành tinh. |  | Cận cảnh tấm vé tàu cổ điển bằng giấy kem viền vàng Art Deco đục lỗ trang trọng nằm trên khay đồng thau sáng bóng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b03 | 00:14.0–00:20.0 (6.0s) | L03 | Tôi là Thám Tử Cổ Điển, người đã giải mã hàng trăm vụ án hóc búa từ Luân Đôn sương mù tới những con tàu tốc hành vượt lục |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đứng ở hành lang toa hạng nhất bọc gỗ gụ, tay khẽ vuốt hàng ria mép cong, ánh mắt sắc sảo nhìn qua khung kính mờ hơi nước. |
| b04 | 00:20.0–00:26.3 (6.3s) | L04 | địa. Thế nhưng, khi nhìn qua danh sách 10 vị khách đặt khoang tối nay, chính đôi tay cầm kính lúp của tôi cũng phải khựng lại đôi chút. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cầm tập hồ sơ bằng da đen soi dưới ánh đèn lồng đồng thau ấm áp, hàng lông mày hơi nhíu lại đầy suy tư. |
| b05 | 00:26.3–00:32.0 (5.7s) | L05 | Toàn bộ con tàu được chia làm 10 toa biệt lập, mô phỏng đủ mọi môi trường từ đáy vực băng giá cho tới rừng mưa nhiệt đới oi |  | Mặt cắt ngang đoàn tàu mười toa lộng lẫy như bảo tàng thu nhỏ với khung hình học Art Deco vàng ánh kim; KHÔNG có ngài Thám Tử trong cảnh này. |
| b06 | 00:32.0–00:37.4 (5.4s) | L06 | bức. Và nằm trang trọng trong chiếc tủ kính chống đạn tại toa trung tâm là báu vật vô giá: Viên Ngọc Tiến Hóa. |  | Chiếc lồng kính pha lê đặt trên bệ nhung đỏ ruby, bên trong là viên ngọc phát sáng rực rỡ tia sáng vàng kim; KHÔNG có ngài Thám Tử trong cảnh này. |
| b07 | 00:37.4–00:45.0 (7.5s) | L07 | Ngài thám tử ơi! Không ổn rồi! Tàu sắp chui vào đường hầm núi đá dài nhất hành trình, mà hệ thống đèn báo động toa trung tâm cứ chập chờn liên tục! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng hớt hải chạy dọc hành lang thảm đỏ, chiếc đồng hồ quả quýt vàng trên tay lắc lư dữ dội, vẻ mặt tái xanh; KHÔNG có ngài Thám Tử trong cảnh này. |
| b08 | 00:45.0–00:51.0 (6.0s) | L08 | Bình tĩnh nào anh bạn cú mèo. Càng những lúc bóng tối chuẩn bị ập xuống, sự thật lại càng lộ rõ những vết nứt đầu tiên. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối rút chiếc tẩu gỗ cổ điển gõ nhẹ vào thành đồng thau, nụ cười điềm tĩnh lạ thường hiện lên dưới vành mũ phớt. |
| b09 | 00:51.0–00:56.4 (5.4s) | L09 | Rầm! Còi tàu rền vang chói tai đúng khoảnh khắc đầu máy lao thẳng vào lòng đường hầm đen kịt 0 tia sáng. |  | Cả đoàn tàu chìm vào bóng tối đặc quánh của cửa hầm đá đồ sộ, chỉ còn vệt khói trắng và tia lửa bánh sắt lóe lên; KHÔNG có ngài Thám Tử trong cảnh này. |
| b10 | 00:56.4–01:03.5 (7.1s) | L10 | Suốt 30 giây tối đen như mực, hành lang toa tàu vang lên những tiếng bước chân vội vã, tiếng vảy sừng va lách cách và tiếng gầm khe khẽ. |  | Bóng tối bao trùm hành lang gỗ tối thẫm, những cặp mắt phát sáng mờ ảo ẩn hiện sau các cánh cửa khoang hé mở; KHÔNG có ngài Thám Tử trong cảnh này. |
| b11 | 01:03.5–01:10.1 (6.6s) | L11 | Khi đoàn tàu thoát khỏi đường hầm và ánh đèn vàng rực bật sáng trở lại, tiếng hét thất thanh của trưởng tàu xé toạc bầu không khí sang trọng! |  | Ánh đèn chùm pha lê bừng sáng trở lại rọi thẳng vào chiếc bệ nhung đỏ trống trơn, mảnh kính vỡ vương vãi trên sàn; KHÔNG có ngài Thám Tử trong cảnh này. |
| b12 | 01:10.1–01:17.1 (7.0s) | L12 | Báo động khẩn cấp! Tủ kính tại toa trung tâm đã bị phá vỡ! Viên Ngọc Tiến Hóa đã biến mất không dấu vết! Toàn bộ cửa toa lập tức khóa chặt! |  | Chiếc loa đồng thau cổ điển trên trần toa tàu rung lên bần bật, đèn báo động đỏ chớp nháy dọc hành lang; KHÔNG có ngài Thám Tử trong cảnh này. |
| b13 | 01:17.1–01:24.2 (7.1s) | L13 | Chà, một màn ảo thuật kinh điển ngay giữa không gian khép kín. Không ai có thể nhảy xuống đoàn tàu đang chạy hết tốc lực giữa bão tuyết cả. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bước tới bên chiếc bệ nhung trống rỗng, dùng kính lúp soi kỹ từng mảnh pha lê nhỏ li ti trên tấm thảm đỏ. |
| b14 | 01:24.2–01:31.6 (7.4s) | L14 | Thưa ngài thám tử, tất cả 10 vị khách VIP đều khẳng định mình không rời khỏi toa suốt 30 giây mất điện! Họ đều đang la lối đòi xuống tàu! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng vỗ cánh rối rít chỉ tay về phía tấm bảng sơ đồ mười toa tàu hơi nước Art Deco khung mạ vàng treo trên giá đồng thau, gắn mười thẻ hồ sơ hành khách và sợi chỉ đỏ nối manh mối (không có chữ, không có số) treo sơ đồ mười toa tàu; KHÔNG có ngài Thám T |
| b15 | 01:31.6–01:37.7 (6.1s) | L15 | Không ai được phép rời đi khi vụ án chưa khép lại. Bởi vì kẻ trộm chắc chắn đang ngồi ngay giữa 10 vị khách thượng lưu kia! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối xoay người nhìn dọc hành lang dài hun hút, ánh mắt quét qua mười cánh cửa gỗ sồi đóng kín. |
| b16 | 01:37.7–01:44.5 (6.8s) | L16 | Hãy điểm mặt từng nghi phạm đang có mặt trên chuyến tàu định mệnh tối nay xem chúng ta đang đối đầu với những bộ óc quái kiệt nào! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối giơ ngón tay trỏ gõ nhẹ lên bảng sơ đồ mười toa tàu hơi nước Art Deco khung mạ vàng treo trên giá đồng thau, gắn mười thẻ hồ sơ hành khách và sợi chỉ đỏ nối manh mối (không có chữ, không có số), từng hồ sơ chân dung mười hành khách lần lượt sáng lên. |
| b17 | 01:44.5–01:51.6 (7.1s) | L17 | Nghi phạm số một tại Toa Khoang Vàng: Ngài Rắn Hổ Mang Chúa khoác áo nhung đỏ, kẻ có thể phát ra tiếng gầm trầm đục như thú dữ có vú! |  | ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc ngồi vắt vẻo trên ghế bành bọc nhung đỏ, cổ dựng cao kiêu hãnh, ánh mắt sắc lẹm liếc qua kính lúp; KHÔNG có ngài Thám Tử trong cảnh này. |
| b18 | 01:51.6–01:58.2 (6.6s) | L18 | Nghi phạm số 2 tại Toa Đầm Lầy: Gã Cá Sấu Nước Mặn mặc giáp thép, kẻ ngủ bằng 1/2 bộ não nhưng vẫn mở trừng một mắt canh chừng |  | gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần nằm tựa lưng vào ghế da đinh tán, một mắt nhắm nghiền còn mắt kia mở to trừng trừng đầy cảnh giác; KHÔNG có ngài Thám Tử trong cảnh này. |
| b19 | 01:58.2–02:05.5 (7.3s) | L19 | cả đêm! Nghi phạm số 3 tại Toa Đáy Vực: Quý ngài Cá Voi Xanh to lớn quá khổ, mang theo cả cuốn nhật ký stress lịch sử giấu kín bên trong ống tai! |  | quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây chiếm trọn cả một toa bể kính khổng lồ, dải điện tâm đồ xanh lam nhấp nháy dọc sườn đầy bí ẩn; KHÔNG có ngài Thám Tử trong cảnh này. |
| b20 | 02:05.5–02:13.2 (7.7s) | L20 | Nghi phạm số 4 tại Toa Lưu Huỳnh: Tên Rồng Komodo thắt cà vạt đỏ sậm, kẻ mặc sẵn áo giáp xích xương dưới da và chỉ ăn 12 bữa mỗi 5! |  | tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh ngồi khoanh tay trên ghế bọc da, lưỡi vàng thè nhẹ dò xét không khí xung quanh đầy tính toán; KHÔNG có ngài Thám Tử trong cảnh này. |
| b21 | 02:13.2–02:19.7 (6.5s) | L21 | Nghi phạm số 5 tại Toa Bảo Tàng: Bá chủ Cá Mập Megalodon, kẻ sống thọ tới 100 5 và có hàm răng chuyên cắt nát xương cá voi! |  | bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực lừ đừ bơi sau lớp kính cường lực dày cộp của toa bể cổ đại, cặp kính tím lóe sáng lạnh lùng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b22 | 02:19.7–02:25.8 (6.1s) | L22 | Nghi phạm số 6 tại Toa Phóng Viên: Đặc vụ Tê Tê rụt rè, kẻ giấu chiếc lưỡi dài tận xương ức và nuốt cả sỏi đá vào dạ dày để nghiền thức ăn! |  | đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa thu mình ngồi sát góc ghế, hai tay ôm chặt chiếc ba lô kiểm lâm, đèn pin trên trán hắt sáng yếu ớt; KHÔNG có ngài Thám Tử trong cảnh này. |
| b23 | 02:25.8–02:32.1 (6.3s) | L23 | Nghi phạm số 7 tại Toa Đấu Trường: Võ sĩ Cá Mập Trắng đeo đai vô địch, kẻ dò tìm nhịp tim con mồi dưới cát bằng dòng điện yếu 1 phần tỷ |  | võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác đứng khoanh vây trước khung cửa kính, ánh mắt đảo liên hồi đầy vẻ lo âu cảnh giác; KHÔNG có ngài Thám Tử trong cảnh này. |
| b24 | 02:32.1–02:38.7 (6.6s) | L24 | vôn! Nghi phạm số 8 tại Toa Đài Quan Sát: Phi công Đại Bàng Harpy, kẻ có khối cơ ngực chiếm tới 30% trọng lượng để bay vọt thẳng đứng! |  | phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm đậu uy nghi trên giá đồng thau, đôi cánh xám khép gọn, kính phi công phản chiếu ánh đèn lồng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b25 | 02:38.7–02:45.1 (6.3s) | L25 | Nghi phạm số 9 tại Vườn Kính: Công tử Tắc Kè Hoa cà vạt đen, kẻ phát sáng huỳnh quang xanh lam kỳ dị khi rọi tia cực tím lên xương |  | công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu đảo hai mắt hai hướng ngược nhau, màu da chuyển liên tục từ xanh lam sang tím thẫm đầy hồi hộp; KHÔNG có ngài Thám Tử trong cảnh này. |
| b26 | 02:45.1–02:51.6 (6.5s) | L26 | sọ! Và nghi phạm số 10 tại Toa Thảo Nguyên: Bà trùm Linh Cẩu Đốm đội vương miện vàng, kẻ giải đố hợp tác còn nhanh hơn cả tinh tinh! |  | bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực ung dung vắt chân trên ghế nhung, chuỗi ngọc trai trắng lấp lánh dưới ánh đèn chùm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b27 | 02:51.6–02:56.9 (5.4s) | L27 | Trời đất ơi, nhốt chung 10 quái kiệt này trên cùng một đoàn tàu chẳng khác nào châm ngòi cho một kho thuốc nổ di động! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng ôm đầu ngồi thụp xuống bậc cầu thang gỗ, chiếc mũ kê-pi rơi lệch sang một bên đầy thảm hại; KHÔNG có ngài Thám Tử trong cảnh này. |
| b28 | 02:56.9–03:04.0 (7.1s) | L28 | Ngược lại đấy anh bạn nhỏ ạ. Khi 10 bộ óc dị thường bị khóa chung một chỗ, chính những phản xạ sinh học của chúng sẽ tự tố cáo chủ nhân! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mỉm cười đầy tự tin, nhặt một sợi chỉ đỏ dài trên bàn và ghim lên điểm đầu tiên của tấm bảng sơ đồ mười toa tàu hơi nước Art Deco khung mạ vàng treo trên giá đồng thau, gắn mười thẻ hồ sơ hành khách và sợi chỉ đỏ nối manh mối (không có chữ, không có số). |
| b29 | 03:04.0–03:10.0 (6.0s) | L29 | Tôi không cần dùng tới còng tay sắt hay tra khảo thô bạo. Tôi sẽ dùng khoa học giải phẫu để thẩm vấn từng toa tàu một! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đẩy gọng kính lúp lên sát mắt, ánh mắt bừng sáng nét hóm hỉnh sắc sảo của bậc thầy phá án. |
| b30 | 03:10.0–03:17.7 (7.7s) | L30 | Trước khi bước đi, tôi phát hiện thêm 2 chi tiết kỳ lạ ngay trên mặt sàn gỗ gụ cạnh tủ kính: một sợi chỉ nhung đỏ và vài hạt sỏi nhỏ li ti! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cúi thấp người dùng nhíp đồng thau gắp mẫu vật cho vào lọ thủy tinh nhỏ trong suốt. |
| b31 | 03:17.7–03:22.7 (5.0s) | L31 | Không chỉ vậy, trên mép khung thông gió đồng thau phía trên đầu còn vương lại đúng một chiếc lông vũ màu xám tro! |  | Cận cảnh chiếc lông vũ xám vắt vẻo trên khung lưới thông gió đồng thau trần toa tàu dưới ánh đèn vàng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b32 | 03:22.7–03:29.8 (7.1s) | L32 | Ngoài ra, khi rọi ánh đèn dầu xuống bề mặt chiếc ổ khóa đồng thau nằm lăn lóc trên sàn, tôi thấy trên tay nắm vẫn còn vương một lớp bột trắng mờ như |  | Kính lúp đồng thau soi cận cảnh chiếc ổ khóa đồng có vết bột trắng mịn bám trên phần thân kim loại; KHÔNG có ngài Thám Tử trong cảnh này. |
| b33 | 03:29.8–03:38.0 (8.2s) | L33 | phấn! Và điều kỳ quặc nhất: chiếc đồng hồ treo tường ngay phía trên tủ kính lại dừng kim đúng khoảnh khắc 12 giờ 30 giây, dù các toa khác vẫn chạy bình thường! |  | Chiếc đồng hồ cổ mặt số La Mã mạ vàng dừng kim đúng thời điểm mất điện giữa tiếng gió tuyết rít bên ngoài; KHÔNG có ngài Thám Tử trong cảnh này. |
| b34 | 03:38.0–03:46.4 (8.4s) | L34 | Ngài thám tử ơi, hay là trên tàu có bóng ma vô hình thật?! Chứ làm sao ai có thể bẻ khóa, đập kính rồi biến mất 0 tiếng động giữa toa khóa kín được! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng ôm chặt chiếc đèn lồng đồng thau run lập cập, hai tai cú dựng thẳng đứng vì hoảng sợ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b35 | 03:46.4–03:53.1 (6.7s) | L35 | Trên đời này không có bóng ma nào biết dùng ổ khóa cơ khí đâu anh bạn nhỏ ạ. Mọi màn ảo thuật đều có công cụ vật lý đứng đằng sau cả! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối khẽ bật cười vỗ nhẹ lên vai chú cú mèo trưởng tàu, ánh mắt đầy tự tin và điềm tĩnh. |
| b36 | 03:53.1–03:59.0 (5.9s) | L36 | Mảnh ghép manh mối đầu tiên đã vào túi áo. Quá nhiều nghi phạm có năng lực siêu phàm, nhưng sự thật bao giờ cũng chỉ có một! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cất cẩn thận chiếc lọ thủy tinh vào túi trong áo choàng dạ nâu, chỉnh lại mũ phớt ngay ngắn. |
| b37 | 03:59.0–04:04.9 (5.9s) | L37 | Quý vị hành khách thân mến, xin hãy thắt chặt dây an toàn và giữ nguyên vị trí. Đừng tin bất kỳ lời khai ngoại phạm nào ngay |  | Khung cảnh toàn đoàn tàu chạy xuyên đêm giữa vùng núi tuyết trắng xóa, ánh đèn vàng ấm áp hắt qua từng ô cửa sổ toa tàu; KHÔNG có ngài Thám Tử trong cảnh này. |
| b38 | 04:04.9–04:11.7 (6.8s) | L38 | lúc này! Bởi vì sau cánh cửa gỗ gụ đầu tiên kia, nghi phạm số một đang chờ sẵn với một bí mật âm thanh mà ngay cả sách giáo khoa cũng ít khi nhắc tới! |  | Cánh cửa gỗ sồi chạm khắc biểu tượng rắn hổ mang bằng đồng thau khẽ hé mở trong làn khói trắng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b39 | 04:11.7–04:17.3 (5.7s) | L39 | Nào, hãy cùng tôi bước vào Toa Số Một và bắt đầu cuộc thẩm vấn lịch sử trên chuyến tàu Hoang Dã Express! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đặt tay lên nắm đấm cửa bằng đồng thau sáng bóng, đẩy mạnh cánh cửa tiến vào toa thứ nhất. |

### scene02 · TIẾNG GẦM KỲ LẠ & 4 LOÀI ẨN DANH · 239.8s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:06.0 (6.0s) | L40 | Cánh cửa toa số một vừa khép lại, một luồng âm thanh trầm đục rền vang khiến ly rượu vang trên bàn gỗ rung lên lách tách! |  | Khoang tàu hạng nhất trang trí rèm nhung đỏ ruby, chiếc ly pha lê trên bàn gỗ rung nhẹ bởi sóng âm trầm lan tỏa; KHÔNG có ngài Thám Tử trong cảnh này. |
| b02 | 00:06.0–00:11.8 (5.8s) | L41 | Ngài Rắn Hổ Mang Chúa đang ngồi uy nghi trên chiếc ghế bành mạ vàng, cổ dựng cao sừng sững như một vị bá tước khó tính. |  | ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc ngồi vắt vẻo trên ghế nhung đỏ, vương miện vàng lấp lánh, ánh mắt lạnh lùng nhìn thẳng vào cửa toa; KHÔNG có ngài Thám Tử trong cảnh này. |
| b03 | 00:11.8–00:18.7 (6.9s) | L42 | Chào ngài bá tước rừng rậm. Trong 30 giây tàu tắt đèn vừa qua, hành khách ở toa bên cạnh nghe thấy 1 tiếng gầm trầm như chó ngao chứ không phải tiếng |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bước tới kéo ghế ngồi đối diện, nhẹ nhàng đặt chiếc đồng hồ quả quýt lên mặt bàn. |
| b04 | 00:18.7–00:25.9 (7.2s) | L43 | rít! Ngài đừng vội chối. Rắn thông thường không có dây thanh quản nên chỉ biết rít xì xì. Vậy tiếng gầm kỳ quái đó từ đâu mà chui ra? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối giơ kính lúp soi sát phần cổ họng của ngài rắn, nhướng mày chờ đợi câu trả lời. |
| b05 | 00:25.9–00:32.7 (6.8s) | L44 | Thám tử quả nhiên tai thính đấy, nhưng tiếc là ngài lại nghi ngờ nhầm ngay vào đặc sản âm thanh độc quyền của dòng họ nhà tôi rồi! |  | ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc khẽ bật cười khẩy, dùng đầu gậy gỗ chỉ nhẹ vào phần cổ bành rộng đầy kiêu hãnh; KHÔNG có ngài Thám Tử trong cảnh này. |
| b06 | 00:32.7–00:41.5 (8.8s) | L45 | Hầu hết mọi người đều tưởng mọi loài rắn đều chỉ biết kêu xì xì đơn điệu. Nhưng nghiên cứu 5 1991 của Bruce Young đã chứng minh điều hoàn toàn ngược lại! |  | Bức tranh sơ đồ âm học cổ điển thập niên 1930 so sánh sóng âm cao chót vót của rắn thường với sóng trầm rộng của hổ mang chúa; KHÔNG có ngài Thám Tử trong cảnh này. |
| b07 | 00:41.5–00:49.6 (8.1s) | L46 | Khác hẳn họ hàng nhà rắn phát tiếng rít ở tần số cao chót vót, tiếng gầm gừ trứ danh của Rắn Hổ Mang Chúa lại nằm sâu ở dải tần dưới 2.500 Hz! | **2.500 HZ** · tiếng gầm tần số thấp · L/340 · [0.48, 0.52] | Sơ đồ giải phẫu phần cổ và phổi của ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc phát sáng vàng kim, biểu đồ sóng âm chạy ngang dải tần thấp; KHÔNG có ngài Thám Tử trong cảnh này. |
| b08 | 00:49.6–00:55.8 (6.3s) | L47 | Khoan đã, không có dây thanh quản thì làm sao ngài tạo ra được âm trầm vang dội như tiếng gầm của thú dữ có vú được chứ? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nghiêng đầu đầy tò mò, tay ghi nhanh câu hỏi vào cuốn sổ tay bìa da nhỏ. |
| b09 | 00:55.8–01:03.4 (7.5s) | L48 | Rất đơn giản! Bên trong khí quản của nó có hàng loạt túi khí phụ cộng hưởng nối liền với phổi, hoạt động hệt như thùng đàn ghi-ta trầm tự nhiên! |  | Hình ảnh cắt lớp khí quản của ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc với các khoang túi khí phụ rung động cộng hưởng như hộp đàn gỗ cổ điển; KHÔNG có ngài Thám Tử trong cảnh này. |
| b10 | 01:03.4–01:10.4 (7.1s) | L49 | Mỗi khi luồng khí bị nén ép đi qua hệ thống túi khí ấy, nó tạo ra tiếng gầm trầm đục nghe chẳng khác nào tiếng chó gầm trong đêm tối! |  | ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc phồng nhẹ phần cổ dưới tạo thành âm vang trầm rung chuyển cả những ngọn nến trên bàn ăn; KHÔNG có ngài Thám Tử trong cảnh này. |
| b11 | 01:10.4–01:17.5 (7.1s) | L50 | Vậy là ngài dùng tiếng gầm đó để hù dọa trưởng tàu trong bóng tối rồi lẻn ra ngoài phải không? Không đâu thám tử, tôi còn một bí mật lớn hơn nữa! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối gõ nhẹ tẩu gỗ lên bàn, ánh mắt sắc bén xoáy sâu vào chiếc áo choàng nhung đỏ của nghi phạm. |
| b12 | 01:17.5–01:24.1 (6.6s) | L51 | Quý vị hành khách trên tàu đều tưởng trên đời chỉ có một loài Rắn Hổ Mang Chúa duy nhất. Thực chất tấm vé tàu của tôi đang giấu một bí mật phân loại học! |  | ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc rút từ túi áo nhung ra một tập bản đồ cổ châu Á có đóng bốn con dấu sáp đỏ khác nhau; KHÔNG có ngài Thám Tử trong cảnh này. |
| b13 | 01:24.1–01:30.6 (6.5s) | L52 | Công trình phân tích gen 5 2021 của nhóm tác giả Das công bố rằng cái tên Rắn Hổ Mang Chúa thực ra là 4 loài tách | **NĂM 2021** · tách 4 loài riêng · R/360 · [0.55, 0.48] | Bản đồ Đông Nam Á và Ấn Độ cổ điển chia làm bốn vùng màu Art Deco riêng biệt tương ứng bốn quần thể rắn độc lập; KHÔNG có ngài Thám Tử trong cảnh này. |
| b14 | 01:30.6–01:37.5 (7.0s) | L53 | biệt! Từ quần thể ở Ấn Độ, Đông Nam Á lục địa cho tới đảo Lu-dông hay vùng Xu-đa, chúng mang mã di truyền khác xa nhau tới mức không thể gộp chung! |  | Bốn mẫu DNA xoắn kép phát sáng bốn sắc màu vàng, đỏ, lục và lam đặt trong ống nghiệm thủy tinh viền đồng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b15 | 01:37.5–01:44.0 (6.4s) | L54 | Nếu bắt tôi nhận tội thay cho cả 3 anh em sinh đôi khác vùng địa lý trên thì e rằng bản án của ngài hơi thiếu công bằng đấy! |  | ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc khoanh đuôi bình thản nhấp một ngụm trà nóng từ tách sứ viền vàng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b16 | 01:44.0–01:51.9 (8.0s) | L55 | Chà chà, một cú lật bài bằng di truyền học khá ngoạn mục đấy. Nhưng ngài giải thích thế nào về chiếc tủ kính bị bẻ gãy và cái bụng phình to bất thường kia? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đứng dậy đi vòng quanh ghế, mắt liếc xuống phần thân giữa hơi phình lên của ngài rắn. |
| b17 | 01:51.9–01:57.7 (5.8s) | L56 | Chẳng lẽ ngài đã nuốt chửng luôn cả hộp đựng Viên Ngọc Tiến Hóa to gấp 3 lần đầu mình vào bụng rồi ngồi đây chối tội? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đưa kính lúp rà dọc thân chiếc áo choàng đỏ, vẻ mặt nửa đùa nửa thật đầy thách thức. |
| b18 | 01:57.7–02:04.5 (6.8s) | L57 | Nếu tôi thật sự muốn nuốt cái hộp vuông vức đó, tôi cũng chẳng cần dùng tay hay búa đâu thám tử ạ. Cơ thể tôi sinh ra để làm chuyện bất khả thi! |  | ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc bật cười lớn, khẽ vươn người để lộ khung xương sườn linh hoạt tuyệt đối dưới lớp vảy vàng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b19 | 02:04.5–02:10.0 (5.4s) | L58 | Khác với động vật có vú bị khóa chặt lồng ngực bởi xương ức cứng nhắc, loài rắn hoàn toàn không có xương ức ở phía trước bụng! |  | Bản vẽ X-quang đối chiếu lồng ngực khép kín của người với khung sườn mở tự do của ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc; KHÔNG có ngài Thám Tử trong cảnh này. |
| b20 | 02:10.0–02:15.6 (5.6s) | L59 | Toàn bộ các xương sườn của nó nối vào cột sống bằng khớp cơ động tự do, giúp lồng ngực mở bung sang 2 bên như cánh cửa xếp! |  | Khung xương sườn của ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc mở rộng ra hai bên một cách uyển chuyển, không gian bên trong giãn nở gấp ba lần; KHÔNG có ngài Thám Tử trong cảnh này. |
| b21 | 02:15.6–02:23.1 (7.6s) | L60 | Kèm theo đó, 2 nửa xương hàm dưới không hề dính liền ở cằm mà nối bằng dây chằng đàn hồi cực dẻo, cho phép nuốt trọn vật to gấp 3 lần đường kính đầu! | **GẤP 3 LẦN** · nuốt vật to hơn đầu · L/340 · [0.5, 0.5] | Cận cảnh hộp sọ ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc với dây chằng hàm dưới kéo giãn linh hoạt nuốt một chiếc hộp đồng lớn tưởng tượng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b22 | 02:23.1–02:28.0 (4.9s) | L61 | Chưa hết đâu, tôi còn để ý thêm một chi tiết rất lạ trên đôi mắt của ngài Rắn Hổ Mang Chúa! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối ghé sát kính lúp vào đôi mắt vàng sắc lạnh của ngài rắn, phát hiện con ngươi tròn xoe khác hẳn loài rắn lục. |
| b23 | 02:28.0–02:35.2 (7.2s) | L62 | Khác với các loài rắn săn đêm có đồng tử xẻ dọc như mắt mèo, Hổ Mang Chúa sở hữu đồng tử tròn hoàn toàn và tầm nhìn ban ngày sắc nét đáng kinh ngạc! |  | Đối chiếu đôi mắt đồng tử tròn ban ngày của ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc với đôi mắt đồng tử dọc ban đêm của rắn lục; KHÔNG có ngài Thám Tử trong cảnh này. |
| b24 | 02:35.2–02:42.0 (6.7s) | L63 | Nhờ thủy tinh thể lọc tia sáng chói và mật độ tế bào nón cao, nó có thể phát hiện chuyển động của một chú rắn nhỏ từ khoảng cách gần 100m! | **NHÌN 100M** · đồng tử tròn săn ngày · R/360 · [0.5, 0.48] | Tầm nhìn tia sáng vàng từ mắt ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc quét xuyên qua khu rừng tre xanh rậm rạp tới tận một trăm mét phía xa; KHÔNG có ngài Thám Tử trong cảnh này. |
| b25 | 02:42.0–02:50.1 (8.1s) | L64 | Thế nhưng, điều đó lại vô tình chứng minh một điểm yếu chí mạng của ngài trong bóng tối đặc quánh của đường hầm tối nay: thị lực ban đêm của ngài kém hơn nhiều so với rắn đêm! |  | Bóng tối đường hầm bao trùm khiến ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc nheo mắt dùng đèn lồng tìm đường, không nhìn rõ vật nhỏ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b26 | 02:50.1–02:57.2 (7.1s) | L65 | Khoan đã bá tước! Ngài còn một chiêu trò nổi tiếng nữa khi bị dồn vào chân tường: khả năng nôn ngược bữa ăn và giả chết bất động suốt nhiều giờ! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chỉ tay vào cuốn hồ sơ hành vi rắn hổ mang đặt trên bàn trà, nhướng mày đầy ẩn ý. |
| b27 | 02:57.2–03:03.5 (6.3s) | L66 | Ồ, thám tử biết cả chiêu đó sao? Khi bị kẻ thù to lớn bất ngờ tóm cổ, việc nôn bớt con mồi vừa nuốt giúp cơ thể nhẹ hẳn đi để vọt chạy nhanh gấp đôi! |  | Hình minh họa ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc lướt êm qua bụi tre xanh rậm rạp với tốc độ cao thoát khỏi kẻ thù trong rừng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b28 | 03:03.5–03:09.6 (6.1s) | L67 | Còn khi hoàn toàn hết đường lui, một số cá thể thậm chí lật ngửa bụng nằm đơ cứng như khúc gỗ để đánh lừa kẻ săn mồi tưởng nhầm là xác |  | ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc tinh nghịch nằm lật ngửa bụng trên thảm nhung đỏ thè nhẹ đầu lưỡi giả vờ ngất xỉu hài hước; KHÔNG có ngài Thám Tử trong cảnh này. |
| b29 | 03:09.6–03:14.6 (4.9s) | L68 | chết thối! Nhưng tối nay tôi chẳng việc gì phải giả chết cả, bởi vì tôi có chứng cứ ngoại phạm sạch bóng! |  | ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc ngồi thẳng dậy chỉnh lại chiếc vương miện vàng nhỏ trên đầu, ánh mắt kiêu hãnh nhìn thẳng vào kính lúp; KHÔNG có ngài Thám Tử trong cảnh này. |
| b30 | 03:14.6–03:22.4 (7.9s) | L69 | Hơn nữa, hãy nhìn những mảnh pha lê vỡ tại hiện trường toa trung tâm. Vết cắt trên kính rất sắc gọn do lực đập từ bên ngoài, không hề có vết nước bọt hay dấu vảy |  | Kính lúp phóng đại mảnh kính vỡ sắc cạnh nằm trên thảm, hoàn toàn khô ráo không một dấu vết trườn bò; KHÔNG có ngài Thám Tử trong cảnh này. |
| b31 | 03:22.4–03:30.4 (8.0s) | L70 | trườn! Thêm một chi tiết nữa: loài rắn máu lạnh như ngài cực kỳ ghét khí lạnh bão tuyết luồn qua khe cửa toa trung tâm. Ngài chẳng dại gì mò ra ngoài lúc nửa đêm! |  | ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc khẽ gật đầu đồng tình, kéo vạt áo choàng nhung đỏ che kín phần cổ trước làn gió lùa; KHÔNG có ngài Thám Tử trong cảnh này. |
| b32 | 03:30.4–03:37.9 (7.5s) | L71 | Vậy là ngài Rắn Hổ Mang Chúa vô tội sao thưa thám tử? Thế còn tên hàng xóm mặc giáp sắt ở Toa Số Hai thì sao, hắn cứ lườm tôi suốt từ nãy tới giờ! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng ló đầu qua khe cửa toa số một, run rẩy chỉ tay về phía toa kế tiếp. |
| b33 | 03:37.9–03:45.3 (7.4s) | L72 | Khoan kết luận vội. Trên chuyến tàu này, kẻ không biết ngủ yên mới là kẻ đáng ngờ nhất! Hãy sang Toa Đầm Lầy gặp gã Cá Sấu Nước Mặn ngay! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nhét tẩu vào túi áo dạ, bước dứt khoát ra hành lang tiến về phía Toa Số Hai. |
| b34 | 03:45.3–03:52.4 (7.1s) | L73 | Quý vị hãy chuẩn bị tinh thần, bởi vị khách tiếp theo đang giữ một bí mật miễn dịch có thể khiến cả ngành y học hiện đại phải ngả mũ thán phục! |  | Cánh cửa sắt đinh tán màu xanh rêu của Toa Số Hai hé mở trong làn hơi ẩm ấm nóng bốc lên nghi ngút; KHÔNG có ngài Thám Tử trong cảnh này. |
| b35 | 03:52.4–03:59.8 (7.4s) | L74 | Và quan trọng hơn cả: gã này tuyên bố mình đang ngủ say suốt lúc tàu mất điện... trong khi 1 con mắt của gã vẫn mở trừng trừng nhìn thẳng ra cửa! |  | Hình ảnh bóng tối mờ ảo trong toa số hai với một con mắt vàng rực của gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần mở to sáng quắc giữa đêm; KHÔNG có ngài Thám Tử trong cảnh này. |

### scene03 · NGỦ NỬA NÃO & GIÁP MẶT TRỜI · 261.5s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:05.3 (5.3s) | L75 | Bước qua cánh cửa sắt nặng nề của Toa Số Hai, hơi ấm ẩm ướt của vùng đầm lầy nhiệt đới phả thẳng vào mặt chúng tôi. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đẩy cửa bước vào toa tàu thiết kế như một khoang tàu ngầm bọc đồng thau xen kẽ đầm lầy nhân tạo. |
| b02 | 00:05.3–00:11.7 (6.4s) | L76 | Nằm dài trên chiếc ghế da khâu tay là gã Cá Sấu Nước Mặn to lớn mặc áo giáp thép, cặp kính bảo hộ đồng thau gác trễ trên trán. |  | gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần nằm vắt đuôi trên ghế dài, bộ giáp thép ánh lên dưới ngọn đèn lồng vàng, vẻ mặt bất cần đời; KHÔNG có ngài Thám Tử trong cảnh này. |
| b03 | 00:11.7–00:17.3 (5.6s) | L77 | Chào anh bạn thủy quân lục chiến. Có người làm chứng rằng đúng lúc mất điện, anh vẫn mở to mắt trái nhìn chằm chằm ra hành lang! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối rút kính lúp chỉ thẳng vào bên mắt trái đang mở sáng quắc của gã cá sấu. |
| b04 | 00:17.3–00:22.8 (5.5s) | L78 | Chứng cứ rành rành như thế, anh định giải thích thế nào về việc mình thức trắng đêm canh cửa toa trung tâm? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối khoanh tay đứng tựa khung cửa, ánh mắt lạnh lùng đầy uy lực. |
| b05 | 00:22.8–00:28.8 (6.0s) | L79 | Thám tử ơi là thám tử, ngài thông minh thế mà không biết chiêu ngủ nửa bộ não trứ danh của anh em nhà cá sấu chúng tôi sao? |  | gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần ngáp một cái rõ dài để lộ hàm răng trắng ởn, một bên mắt vẫn mở còn bên mắt kia nhắm tịt; KHÔNG có ngài Thám Tử trong cảnh này. |
| b06 | 00:28.8–00:36.2 (7.4s) | L80 | Nói thật nhé, lúc tàu chui vào đường hầm, 1/2 não bên phải của tôi đang ngủ say giấc nồng, còn nửa não bên trái vẫn thức trực gác đề phòng kẻ gian! |  | Hình minh họa mặt cắt bộ não gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần chia làm hai bán cầu: một bên tối sẫm có chữ Z ngủ say, một bên sáng rực thức tỉnh; KHÔNG có ngài Thám Tử trong cảnh này. |
| b07 | 00:36.2–00:44.6 (8.4s) | L81 | Khoan đã, ngủ 1/2 bộ não? Đó không phải lời nói dối bịa đặt đâu quý vị! Năm 2015, nhóm nghiên cứu của Kelly đã chứng minh sự thật này! | **NĂM 2015** · ngủ nửa bán cầu não · L/340 · [0.5, 0.45] | Tranh minh họa phòng thí nghiệm điện não đồ thập niên 1930 đo sóng não hai bán cầu của gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần phát sáng khác biệt; KHÔNG có ngài Thám Tử trong cảnh này. |
| b08 | 00:44.6–00:52.5 (7.9s) | L82 | Hiện tượng này được giới khoa học gọi là ngủ đơn bán cầu não. Khi nằm nghỉ ở vùng nước lạ hoặc gần mối nguy, cá sấu chỉ tắt 1/2 bộ não! | **1/2 NÃO** · 1 mắt mở canh gác đêm · R/360 · [0.52, 0.5] | gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần nằm nửa chìm trong nước ấm dưới ánh trăng, một bên mắt mở tròn phản chiếu ánh đèn đường tàu; KHÔNG có ngài Thám Tử trong cảnh này. |
| b09 | 00:52.5–00:59.6 (7.1s) | L83 | Con mắt nối với nửa não đang thức vẫn mở trừng trừng để theo dõi mọi chuyển động xung quanh, trong khi nửa não kia được nghỉ ngơi hồi phục hoàn toàn! |  | Sơ đồ dây thần kinh chéo nối từ mắt mở tới bán cầu não sáng đèn của gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần, ánh sáng vàng đồng Art Deco; KHÔNG có ngài Thám Tử trong cảnh này. |
| b10 | 00:59.6–01:06.9 (7.2s) | L84 | Đó là lý do cả đêm tôi chẳng bước chân ra khỏi toa nửa bước, chỉ mở một mắt xem có tên trộm nào lảng vảng ngang cửa sổ nhà mình không thôi! |  | gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần nháy nhẹ con mắt đang mở rồi vươn vai làm bộ giáp thép kêu lên ken két; KHÔNG có ngài Thám Tử trong cảnh này. |
| b11 | 01:06.9–01:13.6 (6.7s) | L85 | Lập luận khá vững đấy. Nhưng tôi lại thấy trên vạt áo giáp sau lưng anh có một vết trầy xước rất mới, lại còn ấm nóng bất thường nữa! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bước ra sau lưng ghế, dùng đầu tẩu gỗ chạm nhẹ vào những tấm vảy sần sùi dọc sống lưng cá sấu. |
| b12 | 01:13.6–01:20.3 (6.7s) | L86 | À, mấy tấm vảy lưng cứng như thép này không chỉ dùng để đỡ đạn đâu thám tử. Đó chính là hệ thống pin năng lượng mặt trời cổ đại của tôi đấy! |  | gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần vỗ bộp bộp vào hàng vảy lưng gồ ghề tạo ra tiếng vang đanh thép đầy tự hào; KHÔNG có ngài Thám Tử trong cảnh này. |
| b13 | 01:20.3–01:28.3 (8.1s) | L87 | Ngay từ 5 1979, nhà nghiên cứu Seidel đã giải mã cấu trúc kỳ diệu của các tấm vảy xương lưng cá sấu gọi là osteoderms! |  | Bản vẽ giải phẫu tấm vảy xương osteoderms của gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần dưới kính lúp đồng thau với mạng lưới mạch nước màu dày đặc; KHÔNG có ngài Thám Tử trong cảnh này. |
| b14 | 01:28.3–01:34.7 (6.4s) | L88 | Ẩn sâu bên dưới từng khối vảy sừng cứng như đá ở lưng cá sấu là một mạng lưới mạch máu dày đặc đan chéo nhau vô cùng tinh vi. |  | Mặt cắt phóng đại lớp vảy xương lưng gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần rực sáng những đường ống mạch nước màu đỏ tươi dẫn nhiệt vào cơ thể; KHÔNG có ngài Thám Tử trong cảnh này. |
| b15 | 01:34.7–01:41.9 (7.2s) | L89 | Mỗi khi nằm phơi nắng trên bãi bùn hay dưới đèn sưởi toa tàu, các tấm vảy lưng này hấp thụ nhiệt cực nhanh rồi truyền thẳng qua dòng máu đi khắp |  | Tia nắng vàng ấm áp chiếu thẳng xuống sống lưng gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần, chuyển thành dòng nhiệt lượng màu cam chảy dọc thân thể; KHÔNG có ngài Thám Tử trong cảnh này. |
| b16 | 01:41.9–01:50.8 (8.8s) | L90 | cơ thể! Ngược lại khi trời quá nóng, chính mạng lưới mạch máu ấy lại tỏa nhiệt ra ngoài giúp cỗ máy bò sát không bị sốc nhiệt! Một bộ điều hòa 2 chiều hoàn hảo! |  | gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần nhắm mắt tận hưởng làn hơi ấm dịu nhẹ trong khoang đầm lầy, mỉm cười khoan khoái; KHÔNG có ngài Thám Tử trong cảnh này. |
| b17 | 01:50.8–01:57.5 (6.7s) | L91 | Chà, vừa là áo giáp chống va đập, vừa là tấm thu nhiệt mặt trời. Nhưng anh giải thích sao về vệt chất lỏng dính trên gờ cửa thép toa mình? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cúi xuống soi kính lúp vào một giọt chất lỏng đỏ sẫm trên khung cửa sắt, vẻ mặt trở nên căng thẳng hơn bao giờ hết. |
| b18 | 01:57.5–02:03.5 (6.0s) | L92 | Nếu có ẩu đả xảy ra trong đường hầm và anh bị thương, vết thương đó chắc hẳn đã nhiễm trùng nặng giữa cái đầm lầy bẩn thỉu này rồi chứ? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối quay ngoắt lại nhìn chằm chằm vào hai cánh tay vạm vỡ của gã cá sấu tìm kiếm vết xước. |
| b19 | 02:03.5–02:11.5 (8.0s) | L93 | Thưa ngài thám tử, vết đỏ kia là của anh bạn trưởng tàu vô tình làm rơi lọ si-rô dâu lúc chạy hớt hải thôi! Còn tôi mà bị xước da ấy à? Không bao giờ nhiễm |  | gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần bật cười ha hả chỉ tay ra hành lang, nơi chú chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng đang lấp ló gãi đầu ngượng ngùng. |
| b20 | 02:11.5–02:18.6 (7.2s) | L94 | trùng! Nước đầm lầy có bẩn tới mức nào, bọn tôi cắn nhau rách thịt mất cả chân tay dưới bùn lầy thì vết thương vẫn tự lành sạch sẽ 0 giọt mủ! |  | gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần giơ cánh tay thép lành lặn bóng loáng, xung quanh là hàng loạt vi khuẩn hoạt hình sợ hãi bỏ chạy tán loạn; KHÔNG có ngài Thám Tử trong cảnh này. |
| b21 | 02:18.6–02:25.6 (7.0s) | L95 | Khoa học 5 2005 của Merchant đã làm cả thế giới choáng váng khi phân tích huyết thanh máu của Cá Sấu Nước Mặn! | **NĂM 2005** · huyết thanh diệt khuẩn · L/340 · [0.5, 0.48] | Hình minh họa phòng thí nghiệm thập niên 1930 với ống nghiệm chứa huyết thanh phát sáng xanh vàng của gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần tiêu diệt vi khuẩn; KHÔNG có ngài Thám Tử trong cảnh này. |
| b22 | 02:25.6–02:34.2 (8.5s) | L96 | Bên trong máu cá sấu chứa một loại peptide kháng khuẩn đặc biệt được đặt tên là crocodilin, mạnh hơn gấp nhiều lần thuốc kháng sinh thông thường của con người! |  | Các phân tử khiên vàng crocodilin bay ra từ giọt nước màu cá sấu đánh bật sạch tụ cầu vàng và mầm bệnh trên đĩa thí nghiệm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b23 | 02:34.2–02:41.9 (7.8s) | L97 | Thậm chí trong phòng thí nghiệm, huyết thanh của nó còn tiêu diệt được cả những chủng tụ cầu vàng kháng thuốc và ức chế virus gây suy giảm miễn dịch! |  | Đĩa petri thủy tinh trong suốt sạch bóng hoàn toàn dưới ánh đèn lúp của ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đầy kinh ngạc. |
| b24 | 02:41.9–02:49.6 (7.7s) | L98 | Sống qua 200 triệu 5 giữa những vùng nước tù đọng đầy mầm bệnh mà chẳng cần tới một viên thuốc kháng sinh nào, tất cả nhờ dòng máu thép ấy! |  | gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần đứng thẳng dậy vỗ ngực tự hào, ánh đèn Art Deco chiếu rọi bóng dáng uy nghi như chiến binh bất tử; KHÔNG có ngài Thám Tử trong cảnh này. |
| b25 | 02:49.6–02:55.4 (5.8s) | L99 | Khoan đã anh bạn giáp thép! Tôi còn thấy trong góc bể nước toa 2 có một cái van rất lạ nằm ngay sau cuống họng của anh! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối rọi đèn pin nhỏ vào lúc gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần há miệng ngáp dài, phát hiện một nắp thịt dày màu hồng đóng kín cuống họng. |
| b26 | 02:55.4–03:01.0 (5.5s) | L100 | Đó là van vòm miệng thứ cấp đấy thám tử! Khi tôi há to hàm dưới nước để ngoạm mồi, chiếc van này đóng sập lại chặn đứng nước tràn vào phổi! |  | Sơ đồ giải phẫu phần họng gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần với chiếc van vòm miệng đóng kín khít như cửa sập tàu ngầm ngăn nước tràn vào khí quản; KHÔNG có ngài Thám Tử trong cảnh này. |
| b27 | 03:01.0–03:06.8 (5.9s) | L101 | Nhờ vậy tôi ngậm miệng dưới nước hàng giờ mà không hề sặc một giọt nào, đồng thời vẫn nghe rõ từng tiếng động nhỏ trên bờ! |  | gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần ngâm nửa đầu dưới mặt nước bể đầm lầy, miệng vẫn há nhẹ tự tin tuyệt đối; KHÔNG có ngài Thám Tử trong cảnh này. |
| b28 | 03:06.8–03:13.7 (6.8s) | L102 | Ngoài ra, trong suốt cuộc đời kéo dài 7 mươi 5, cá sấu có thể mọc thay tới hơn 3.000 chiếc răng mới mỗi khi răng cũ bị gãy hay mòn! | **3.000 RĂNG** · thay răng suốt đời · R/360 · [0.5, 0.5] | Cận cảnh hàm răng gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần với chiếc răng mới mọc từ bên dưới đẩy chiếc răng cũ bật ra ngoài như dây chuyền nhà máy; KHÔNG có ngài Thám Tử trong cảnh này. |
| b29 | 03:13.7–03:21.2 (7.5s) | L103 | Ấy thế mà gã chiến binh bọc thép lạnh lùng này lại có một khía cạnh dịu dàng ít ai ngờ tới mỗi khi nghe thấy tiếng kêu nhỏ xíu phát ra từ dưới lớp bùn ẩm! |  | Ánh đèn vàng ấm áp chiếu xuống góc bể đầm lầy nhân tạo, nơi mô phỏng một ụ đất cát ấm áp bên bờ sông; KHÔNG có ngài Thám Tử trong cảnh này. |
| b30 | 03:21.2–03:27.4 (6.2s) | L104 | Ngay từ khi còn nằm bên trong vỏ trứng cứng vùi sâu dưới lớp đất cát, cá sấu con đã cất tiếng kêu chíp chíp rất vang để gọi mẹ! |  | Hình minh họa cắt lớp ụ đất có những quả trứng trắng tròn phát ra các vòng sóng âm nhỏ xinh xắn; KHÔNG có ngài Thám Tử trong cảnh này. |
| b31 | 03:27.4–03:34.6 (7.2s) | L105 | Nhờ thính giác siêu nhạy lọc đúng tần số tiếng con kêu, cá sấu mẹ lập tức dùng hàm răng sắt nhẹ nhàng đào đất và ngậm từng chú con nhỏ đưa xuống nước an |  | gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần mỉm cười dịu dàng nâng niu một chú cá sấu con bé xíu trên lòng bàn tay thép đầy ấm áp; KHÔNG có ngài Thám Tử trong cảnh này. |
| b32 | 03:34.6–03:40.2 (5.6s) | L106 | toàn! Có lẽ đó là khoảnh khắc duy nhất mà bộ hàm khủng khiếp nhất hành tinh trở nên nhẹ nhàng như chiếc nôi em bé! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối khẽ gật đầu mỉm cười cảm động trước bức ảnh tư liệu treo trên vách thép toa tàu. |
| b33 | 03:40.2–03:48.1 (7.9s) | L107 | Một hệ miễn dịch và cơ khí đáng kinh ngạc thật. Và tôi cũng đã kiểm tra xong vết si-rô dâu trên khung cửa: hoàn toàn không phải máu, cũng chẳng liên quan tới vụ trộm. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối dùng khăn tay trắng lau nhẹ giọt si-rô trên khung cửa rồi gật đầu mỉm cười với gã cá sấu. |
| b34 | 03:48.1–03:54.9 (6.8s) | L108 | Anh được minh oan hoàn toàn, anh bạn giáp thép ạ. Tiếp tục ngủ nửa não của mình đi nhé, nhưng nhớ để mắt trái canh hành lang giúp tôi! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chạm nhẹ vành mũ phớt chào tạm biệt, rồi quay người bước về phía Toa Số Ba. |
| b35 | 03:54.9–04:01.5 (6.6s) | L109 | Thông báo từ buồng lái: Đoàn tàu sắp tiến vào khu vực cầu cạn băng giá! Quý khách tại Toa Số Ba vui lòng giữ chặt đồ đạc kẻo ngập nước! |  | Chiếc loa đồng thau vang lên tiếng rè rè báo hiệu, đèn hành lang chuyển sang sắc xanh lam lạnh lẽo; KHÔNG có ngài Thám Tử trong cảnh này. |
| b36 | 04:01.5–04:07.8 (6.4s) | L110 | Phía sau cánh cửa kính dày chịu lực kia là một bể thủy cung khổng lồ đặt gọn trên toa tàu đặc biệt: khoang của Quý Ngài Cá Voi Xanh. |  | Cánh cửa toa kính cường lực khổng lồ hiện ra với ánh sáng xanh lam huyền ảo hắt ra từ mặt nước bên trong; KHÔNG có ngài Thám Tử trong cảnh này. |
| b37 | 04:07.8–04:15.6 (7.8s) | L111 | Ngài ấy to bằng cả toa tàu, nặng 150 tấn thì không thể chui qua cửa hành lang trộm ngọc được... Nhưng tại sao máy đo âm thanh lại báo động ngay ở toa này? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối áp sát tai lên mặt kính lạnh buốt của Toa Số Ba, đôi mắt nheo lại đầy nghi hoặc. |
| b38 | 04:15.6–04:21.5 (5.9s) | L112 | Hãy bước vào Toa Đáy Vực ngay lập tức! Có một bản ghi âm lịch sử đang nằm gọn bên trong đôi tai của gã khổng lồ này! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối kéo cần gạt đồng thau mở cửa bước vào khoang quan sát bên cạnh bể kính cá voi. |

### scene04 · CUỐN NHẬT KÝ SÁP TAI & BƠM OXY · 255.8s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:06.7 (6.7s) | L113 | Toa Số Ba mát lạnh như một lát cắt đại dương sâu thẳm. Toàn bộ khoang là một bể kính cường lực khổng lồ với ánh sáng xanh lam dịu mắt. |  | Toàn cảnh toa thủy cung Art Deco sang trọng với khung đồng thau lớn, bên trong quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây đang lơ lửng bình thản trong làn nước xanh thẫm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b02 | 00:06.7–00:13.1 (6.4s) | L114 | Quý ngài Cá Voi Xanh khổng lồ nằm gọn bên trong, đường sóng điện tâm đồ phát sáng nhẹ dọc 2 bên sườn như chiếc tàu ngầm quý tộc. |  | quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây mang gương soi y khoa trên trán và thẻ VIP bên vây, chậm rãi vẫy chiếc đuôi khổng lồ nhìn ra phía cửa kính; KHÔNG có ngài Thám Tử trong cảnh này. |
| b03 | 00:13.1–00:19.9 (6.8s) | L115 | Xin lỗi đã làm phiền giấc nghỉ của ngài, quý ngài khổng lồ. Tôi biết kích thước của ngài không thể nào lọt qua cánh cửa hành lang toa trung tâm được. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đứng trước lớp kính trong suốt, khẽ ngả mũ phớt chào đầy lịch lãm trước quý ông đại dương. |
| b04 | 00:19.9–00:27.2 (7.4s) | L116 | Thế nhưng hệ thống ghi âm của trưởng tàu vừa báo rằng đúng lúc mất điện, có một tần số âm thanh cực lạ phát ra từ chính toa của ngài! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối giơ máy đo tần số sóng âm bằng đồng thau hướng về phía mặt kính bể nước, kim đồng hồ rung bần bật. |
| b05 | 00:27.2–00:34.0 (6.8s) | L117 | Thám tử đừng nghi oan cho giọng hát trầm ấm của tôi chứ! Nhưng đúng là giọng hát của dòng họ nhà tôi đang thay đổi một cách bí ẩn thật đấy! |  | quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây khẽ mỉm cười hiền hậu, thổi lên một chuỗi bọt khí tròn lấp lánh hướng về phía micro thủy âm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b06 | 00:34.0–00:42.1 (8.2s) | L118 | Các nhà khoa học đại dương còn phát hiện một chuyện lạ lùng hơn nhiều: trong suốt nửa thế kỷ qua, giọng hát của cá voi xanh trên toàn thế giới đang ngày càng trầm xuống! |  | Bảng biểu đồ sóng âm đại dương thập niên 1960 so với hiện đại cho thấy đường tần số đi xuống rõ rệt; KHÔNG có ngài Thám Tử trong cảnh này. |
| b07 | 00:42.1–00:53.0 (10.8s) | L119 | Chính xác! Nghiên cứu 5 2009 của McDonald công bố con số gây ngạc nhiên: tần số tiếng hát cá voi xanh đã giảm 31% từ thập niên 1960! | **GIẢM 31%** · giọng trầm dần từ 1960 · L/340 · [0.5, 0.5] | Đồ thị âm thanh Art Deco mạ vàng minh họa tiếng hát quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây hạ thấp dần từ thập niên 1960 tới hiện đại; KHÔNG có ngài Thám Tử trong cảnh này. |
| b08 | 00:53.0–01:01.7 (8.7s) | L120 | Tại sao giọng hát của chúng lại trầm xuống như vậy? Các nhà nghiên cứu đặt giả thuyết rằng vì số lượng cá thể phục hồi hoặc tiếng ồn tàu biển tăng cao nên chúng đổi tông để tránh nhiễu! |  | Hình ảnh chiếc tàu thủy cổ đại đi ngang qua mặt biển tạo vòng sóng ồn, bên dưới quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây điều chỉnh tần số phát sóng trầm hơn; KHÔNG có ngài Thám Tử trong cảnh này. |
| b09 | 01:01.7–01:08.0 (6.3s) | L121 | Cứ mỗi thập kỷ trôi qua, bản giao hưởng vĩ đại nhất đại dương lại hạ xuống thêm vài nấc trầm buồn đầy suy tư! |  | quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây nhắm mắt cất lên những vòng sóng âm xanh lam sâu thẳm lan tỏa khắp mặt kính toa tàu; KHÔNG có ngài Thám Tử trong cảnh này. |
| b10 | 01:08.0–01:15.0 (6.9s) | L122 | Quả là một phát hiện thú vị. Nhưng điều khiến tôi tò mò hơn cả lại nằm sâu bên trong ống tai của ngài... một thứ giống như cuộn băng ghi âm bằng |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối soi kính lúp thẳng vào vùng tai ẩn sau mắt của ngài cá voi, đôi mắt lóe lên tia sáng thích thú. |
| b11 | 01:15.0–01:22.5 (7.6s) | L123 | sáp! À, ngài thám tử tinh tường thật! Đó là nút sáp tai của cá voi tấm sừng hàm. Nó chính là cuốn nhật ký sinh học lưu giữ toàn bộ cuộc đời chúng tôi đấy! |  | quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây nghiêng nhẹ đầu, chiếu một lát cắt X-quang cổ điển lên mặt kính để thám tử quan sát rõ cấu trúc bên trong; KHÔNG có ngài Thám Tử trong cảnh này. |
| b12 | 01:22.5–01:29.2 (6.6s) | L124 | Năm 2013, Trumble cùng cộng sự đã công bố trên tạp chí danh tiếng về bí mật nút sáp tai của cá voi xanh! | **NĂM 2013** · sáp tai ghi nhật ký · R/360 · [0.5, 0.48] | Cận cảnh nút sáp tai hình thuôn dài xếp nhiều lớp sáp sáng tối xen kẽ như vòng gỗ thân cây dưới kính lúp ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối. |
| b13 | 01:29.2–01:35.9 (6.8s) | L125 | Mỗi 5 trôi qua, tai cá voi lại tích tụ thêm một lớp sáp mới, xếp chồng lên nhau từng tầng y hệt vòng gỗ của một cái cây cổ thụ! |  | Sơ đồ mặt cắt phóng đại nút sáp tai gồm hàng chục vòng tròn đồng tâm đánh dấu từng năm tháng tuổi đời; KHÔNG có ngài Thám Tử trong cảnh này. |
| b14 | 01:35.9–01:44.2 (8.3s) | L126 | Điều kỳ diệu là từng lớp sáp ấy khóa chặt lại toàn bộ nồng độ hormone căng thẳng cortisol, chất ô nhiễm thủy ngân và thuốc trừ sâu mà cá voi tiếp xúc trong 5 đó! |  | Các phân tử hormone và chất hóa học màu hổ phách nằm kẹt gọn gàng bên trong từng lớp sáp tai phát sáng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b15 | 01:44.2–01:52.6 (8.4s) | L127 | Nhờ cuốn băng ghi âm sáp tai này, khoa học đọc lại được lịch sử stress của đại dương từ thời kỳ săn bắt cá voi tàn khốc cho tới tận ngày nay! |  | Một nhà khoa học cầm kính lúp đọc từng lớp sáp tai như đang lật từng trang sách lịch sử đại dương cổ xưa; KHÔNG có ngài Thám Tử trong cảnh này. |
| b16 | 01:52.6–01:59.4 (6.8s) | L128 | Tức là nếu ngài cá voi này có căng thẳng hay lo âu vì trộm ngọc tối nay, mai này cái nút sáp tai kia cũng ghi lại bằng chứng rành rành luôn sao! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng há hốc mồm ghé sát mặt vào bể kính nhìn chăm chăm vào đầu ngài cá voi; KHÔNG có ngài Thám Tử trong cảnh này. |
| b17 | 01:59.4–02:07.2 (7.8s) | L129 | Chính xác anh bạn cú mèo ạ! Nhưng tôi thì chẳng việc gì phải căng thẳng cả, vì tôi bận thực hiện một nhiệm vụ vĩ đại hơn nhiều cho cả đoàn tàu và hành tinh này! |  | quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây mỉm cười hiền từ, vẫy nhẹ chiếc vây khổng lồ làm làn nước gợn sóng lấp lánh; KHÔNG có ngài Thám Tử trong cảnh này. |
| b18 | 02:07.2–02:13.6 (6.4s) | L130 | Ít ai biết rằng, một sinh vật nặng hàng trăm tấn như ngài lại đóng vai trò như một chiếc máy bơm oxy thầm lặng cho toàn bộ Trái Đất! |  | Toàn cảnh đại dương xanh thẳm với ánh nắng mặt trời rọi xuống đàn sinh vật phù du li ti phát sáng lấp lánh; KHÔNG có ngài Thám Tử trong cảnh này. |
| b19 | 02:13.6–02:18.5 (4.9s) | L131 | Công trình 5 2010 của Roman và McCarthy gọi đó là hiện tượng Bơm Sinh Học Cá Voi! | **NĂM 2010** · bơm sinh học đại dương · L/340 · [0.52, 0.5] | Sơ đồ Bơm Sinh Học: quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây lặn sâu ăn mồi rồi trồi lên mặt nước thải ra luồng dưỡng chất nuôi tảo biển xanh rì; KHÔNG có ngài Thám Tử trong cảnh này. |
| b20 | 02:18.5–02:24.4 (5.9s) | L132 | Khi lặn xuống tầng nước sâu tối tăm săn mồi rồi ngoi lên mặt nước thở, cá voi thải ra lượng phân lỏng cực kỳ giàu chất sắt và nitơ! |  | Những đám mây dưỡng chất màu ngọc bích lan tỏa trên tầng mặt biển đầy ánh nắng, thu hút hàng tỷ vi tảo; KHÔNG có ngài Thám Tử trong cảnh này. |
| b21 | 02:24.4–02:33.0 (8.7s) | L133 | Nguồn phân bón tự nhiên vô giá đó kích thích thực vật phù du sinh sôi nảy nở bùng nổ, hấp thụ khí các-bô-níc và tạo ra hàng trăm ngàn tấn oxy cho bầu khí quyển! | **OXY BIỂN** · nuôi phù du tạo oxy · R/360 · [0.48, 0.48] | Thực vật phù du xanh tươi tỏa ra hàng loạt bong bóng oxy tinh khiết bay lên bầu trời xanh ngắt; KHÔNG có ngài Thám Tử trong cảnh này. |
| b22 | 02:33.0–02:40.2 (7.2s) | L134 | Chưa dừng lại ở đó đâu thám tử! Ngài thử nhìn xem tại sao một khối cơ thể khổng lồ như tôi lại nhịn thở dưới đáy biển lâu tới vậy mà không bị chuột rút! |  | quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây xoay nhẹ sườn để lộ ánh sáng X-quang đỏ thẫm rực rỡ dọc theo những bó cơ bắp vĩ đại; KHÔNG có ngài Thám Tử trong cảnh này. |
| b23 | 02:40.2–02:45.7 (5.5s) | L135 | Bí mật nằm ở loại đạm myoglobin dự trữ oxy trong cơ bắp của cá voi có nồng độ cao gấp 10 lần so với cơ bắp con người! | **GẤP 10 LẦN** · oxy dự trữ trong cơ · L/340 · [0.5, 0.5] | Cận cảnh thớ cơ quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây chứa hàng triệu phân tử myoglobin phát sáng màu đỏ ngọc tích trữ oxy; KHÔNG có ngài Thám Tử trong cảnh này. |
| b24 | 02:45.7–02:52.3 (6.7s) | L136 | Lượng oxy dự trữ khổng lồ đó biến cơ bắp của tôi thành hàng trăm bình dưỡng khí dự phòng giúp tôi bơi băng qua hành trình di cư 16.000km | **16.000KM** · hải trình xuyên biển · R/360 · [0.5, 0.5] | Bản đồ hải trình cổ điển vẽ đường di cư dài mười sáu ngàn cây số của quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây từ vùng cực tới xích đạo; KHÔNG có ngài Thám Tử trong cảnh này. |
| b25 | 02:52.3–03:00.1 (7.8s) | L137 | mỗi 5! Cộng thêm hàng trăm tấm sừng hàm cấu tạo từ chất keratin liên tục mọc dài như tấm rèm lọc mồi khổng lồ, tôi hoàn toàn tự cung tự cấp suốt chuyến đi dài! |  | Cận cảnh hàng tấm sừng hàm keratin của quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây xếp thẳng tắp như chiếc lược vàng khổng lồ lọc dòng nước biển; KHÔNG có ngài Thám Tử trong cảnh này. |
| b26 | 03:00.1–03:06.9 (6.8s) | L138 | Khoan đã quý ngài đại dương! Tôi còn thấy trên hồ sơ y tế của ngài ghi nhận một hiện tượng kỳ lạ khác về bộ khung xương khổng lồ dưới đáy biển! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối lật sang trang cuối hồ sơ bệnh án của ngài cá voi, chỉ kính lúp vào bản vẽ bộ xương màu xanh phát quang. |
| b27 | 03:06.9–03:15.1 (8.2s) | L139 | Khi 1 con cá voi xanh già yếu qua đời và chìm xuống đáy biển sâu hàng ngàn mét, cơ thể nó không hề biến mất vô nghĩa mà tạo thành một ốc đảo sự sống kéo dài cả thế kỷ! |  | Bộ xương khổng lồ của cá voi nằm yên bình dưới đáy đại dương tối thẫm, phát sáng rực rỡ hệ sinh thái sinh vật biển sâu xung quanh; KHÔNG có ngài Thám Tử trong cảnh này. |
| b28 | 03:15.1–03:22.5 (7.4s) | L140 | Giới khoa học gọi hiện tượng kỳ diệu ấy là Whale Fall — nơi hàng trăm loài sinh vật đáy biển sống sót qua nhiều thế hệ nhờ nguồn dinh dưỡng từ xác cá voi! |  | Hàng chục loài cua, giun biển và cá đáy sâu tụ tập quanh khung xương cá voi tạo thành khu vườn đại dương rực rỡ sắc màu; KHÔNG có ngài Thám Tử trong cảnh này. |
| b29 | 03:22.5–03:28.3 (5.8s) | L141 | Ngay cả trong lúc sống hay khi nằm lại dưới đáy vực, loài cá voi xanh vẫn nuôi sống cả một thế giới bao quanh mình! |  | quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây nhắm mắt mỉm cười thanh thản trong làn nước xanh thẫm ấm áp, ánh đèn chùm hắt xuống lấp lánh; KHÔNG có ngài Thám Tử trong cảnh này. |
| b30 | 03:28.3–03:35.0 (6.7s) | L142 | Không chỉ hiền lành, ngài còn là ân nhân thầm lặng của bầu khí quyển. Và với bể kính khóa kín từ bên ngoài, ngài có chứng cứ ngoại phạm tuyệt |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối ghi chép nhanh vào sổ tay rồi gạch chéo nhẹ nhàng bên cạnh hồ sơ của ngài Cá Voi Xanh trên bảng sơ đồ mười toa tàu hơi nước Art Deco khung mạ vàng treo trên giá đồng thau, gắn mười thẻ hồ sơ hành khách và sợi chỉ đỏ nối manh mối (không có chữ, không có số). |
| b31 | 03:35.0–03:41.4 (6.4s) | L143 | đối! Nhưng khoan đã... vừa rồi trong lúc trò chuyện với ngài, tôi bỗng nghe thấy tiếng cãi vã ầm ĩ vọng tới từ phía Toa Số Bốn! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chợt khựng lại, xoay đầu lắng nghe những tiếng la hét và tiếng đĩa sứ rơi loảng xoảng phía cuối hành lang. |
| b32 | 03:41.4–03:49.0 (7.6s) | L144 | Chết rồi thám tử ơi! Mấy vị khách kia đang tụ tập ở Toa Ăn Uống và bắt đầu tố cáo lẫn nhau ầm trời rồi! Mau chạy sang đó can ngăn kẻo vỡ hết bát đĩa! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng vỗ cánh bay loạn xạ dọc hành lang thảm đỏ, tay giữ chặt chiếc mũ kê-pi trên đầu; KHÔNG có ngài Thám Tử trong cảnh này. |
| b33 | 03:49.0–03:55.8 (6.8s) | L145 | Ngài Thám Tử còn nhắc thêm một chi tiết ít người để ý: nhịp tim của cá voi xanh khi lặn sâu có thể hạ xuống chỉ còn 4 đến 8 nhịp mỗi phút! |  | Biểu đồ nhịp tim Art Deco vàng kim đập chậm rãi bên cạnh hình ảnh quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây lặn sâu trong làn nước xanh thẫm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b34 | 03:55.8–04:02.6 (6.8s) | L146 | Cơ chế tiết kiệm oxy đỉnh cao này cho phép gã khổng lồ giữ bình tĩnh tuyệt đối giữa đại dương sâu thẳm suốt hàng chục phút mà không cần ngoi lên thở. |  | quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây nhắm mắt thư thái trong khoang nước kính, bong bóng khí nhỏ xíu bay lên chậm rãi dưới ánh đèn vàng. |
| b35 | 04:02.6–04:09.6 (7.0s) | L147 | Nghe vậy, bác Trưởng Tàu Tê Giác liền đùa rằng giá như bác cũng giảm được nhịp tim xuống còn 5 nhịp lúc kiểm tra vé thì đỡ hồi hộp biết bao! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng ôm ngực thở phào cười tít mắt, làm chiếc cúc áo đồng thau lấp lánh dưới ánh đèn toa tàu. |
| b36 | 04:09.6–04:15.8 (6.2s) | L148 | Tuyệt vời! Trong trinh thám cổ điển, không có lúc nào kẻ có tật giật mình dễ lộ sơ hở hơn là trong một bữa tối hỗn loạn! Đi thôi! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đẩy gọng kính lúp, sải bước dài lao thẳng về phía cánh cửa mạ vàng của Toa Ăn Uống! |

### scene05 · BỮA TỐI HỖN LOẠN & MƯỜI LỜI TỐ CÁO · 239.6s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:05.9 (5.9s) | L149 | Cánh cửa Toa Ăn Uống vừa bật mở, một cảnh tượng hỗn loạn chưa từng thấy bày ra ngay trước mắt ngài Thám Tử Cổ Điển! |  | Toàn cảnh Toa Ăn Uống sang trọng thập niên 1930 với đèn chùm pha lê, bàn trải khăn trắng, các loài vật đang tranh cãi ầm ĩ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b02 | 00:05.9–00:12.3 (6.4s) | L150 | Thay vì thưởng thức món súp nóng hổi dưới ánh nến vàng, các hành khách VIP đang đứng bật cả dậy, chỉ trỏ tố cáo lẫn nhau không ngớt! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đứng ngay ngưỡng cửa, một tay giữ vành mũ phớt, ánh mắt nửa ngạc nhiên nửa thích thú quan sát đám đông. |
| b03 | 00:12.3–00:20.6 (8.3s) | L151 | Trưởng tàu đâu rồi?! Tôi yêu cầu thiết lập ngay chế độ nữ quyền trên chuyến tàu này! Tên trộm chắc chắn là một gã đực yếu đuối nào đó đang run sợ! |  | bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực đứng hẳn lên chiếc ghế nhung, vương miện vàng lệch sang một bên, tay gõ thìa bạc xuống bàn đầy uy quyền; KHÔNG có ngài Thám Tử trong cảnh này. |
| b04 | 00:20.6–00:27.4 (6.8s) | L152 | Bà trùm Linh Cẩu Đốm vừa dứt lời, cả bàn ăn bỗng im bặt rồi quay phắt sang nhìn... công tử Tắc Kè Hoa ngồi ở góc cửa |  | Tất cả các con vật cùng quay đầu nhìn chằm chằm về phía góc bàn, nơi công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu đang ngồi cứng đờ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b05 | 00:27.4–00:34.7 (7.3s) | L153 | sổ! Mỗi khi một ánh mắt nghi ngờ lia tới, lớp da của công tử Tắc Kè Hoa lại chớp nháy đổi màu loạn xạ từ xanh lam sang cam chói rồi đỏ rực như đèn tín hiệu giao thông! |  | công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu toát mồ hôi hột, hai mắt tháp pháo xoay vòng vòng hai hướng khác nhau, da phát sáng bảy sắc cầu vồng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b06 | 00:34.7–00:40.7 (6.0s) | L154 | Tôi không có lấy! Tôi chỉ... tôi chỉ đang chỉnh màu cho hợp với rèm cửa thôi mà! Sao mọi người cứ nhìn tôi chằm chằm thế?! |  | công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu giơ hai bàn tay kìm lên phân trần đầy oan ức, chiếc cà vạt đen công sở xộc xệch sang một bên; KHÔNG có ngài Thám Tử trong cảnh này. |
| b07 | 00:40.7–00:47.2 (6.5s) | L155 | Khoan đã! Có kẻ đang cố tình lẩn trốn dưới gầm bàn ăn kia kìa! Bắt lấy quả bóng gai... à nhầm quả bóng vảy nâu đang lăn tròn kia lại! |  | võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác chỉ vây xuống gầm bàn trải khăn trắng, nơi một khối cầu tròn xoe đang lăn lóc qua lại giữa các chân ghế; KHÔNG có ngài Thám Tử trong cảnh này. |
| b08 | 00:47.2–00:53.8 (6.5s) | L156 | Hóa ra là Đặc vụ Tê Tê! Cứ mỗi lần nghe tiếng người hỏi cung dồn dập, anh chàng rụt rè này lại tự động cuộn tròn thành quả bóng giáp lăn dọc lối đi! |  | đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa cuộn tròn kín mít thành quả bóng vảy nâu bóng loáng lăn lông lốc trên sàn thảm đỏ né tránh ánh nhìn; KHÔNG có ngài Thám Tử trong cảnh này. |
| b09 | 00:53.8–00:58.9 (5.1s) | L157 | Xin lỗi... tôi không cố ý va vào chân bàn đâu... tôi chỉ bị giật mình khi nghe tiếng gõ thìa của bà trùm thôi mà! |  | đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa thò nhẹ cái đầu đội đèn pin mỏ ra khỏi lớp vảy, ánh mắt rụt rè liếc nhìn mọi người rồi lại rụt vào; KHÔNG có ngài Thám Tử trong cảnh này. |
| b10 | 00:58.9–01:03.8 (5.0s) | L158 | Đúng lúc đó, một tờ giấy ghi chú bị vo tròn bất ngờ bay vèo tới rơi trúng ngay chiếc tách trà của võ sĩ Cá Mập |  | võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác giật bắn người nhìn tờ giấy rơi vào tách trà, vây ngực ôm chặt chiếc đai vô địch vàng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b11 | 01:03.8–01:10.0 (6.2s) | L159 | Trắng! Chỉ một câu đùa ác ý ghi trên giấy: Nghe đồn 2 chị em Cá Voi Sát Thủ ở Mega 4 vừa mua vé lên tàu ở ga tiếp theo đấy! |  | Cận cảnh mảnh giấy nhắn có vẽ bóng hai chú cá voi sát thủ hài hước, khiến võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác mắt trợn tròn kinh hãi; KHÔNG có ngài Thám Tử trong cảnh này. |
| b12 | 01:10.0–01:16.7 (6.6s) | L160 | Cái gì?! Cho tôi đổi toa! Cho tôi xuống ga ngay lập tức! Tôi thà nhảy xuống đống tuyết kia còn hơn đi chung tàu với 2 kẻ moi gan đó! |  | võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác nhảy dựng lên ôm vội chiếc va-li da đòi lao ra cửa toa, khiến bàn ăn nghiêng ngả chao đảo; KHÔNG có ngài Thám Tử trong cảnh này. |
| b13 | 01:16.7–01:23.6 (6.9s) | L161 | Chưa kịp dứt tiếng ồn ào, bên kia bàn ăn, ngài Rắn Hổ Mang Chúa và tên Rồng Komodo lại bắt đầu đấu khẩu nảy lửa về thực đơn tối nay! |  | ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc dựng cổ lườm tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh đang ngồi khoanh tay cạnh đĩa bít-tết, không khí căng như dây đàn; KHÔNG có ngài Th |
| b14 | 01:23.6–01:29.0 (5.5s) | L162 | Này gã thằn lằn đeo cà vạt đỏ, món sườn cừu nóng hổi ngon thế mà ngươi không thèm đụng đũa là có ý khinh thường đầu bếp hoàng gia à?! |  | ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc giơ chiếc gậy vàng chỉ vào chiếc đĩa sứ trắng tinh còn nguyên vẹn trước mặt tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh; KHÔNG có ngài Thám  |
| b15 | 01:29.0–01:34.6 (5.6s) | L163 | Khinh thường cái đầu ngươi ấy! Ta chỉ là người biết tiết kiệm năng lượng, chứ đâu phải loại ăn cả đồng loại như ai kia! |  | tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh nhếch mép đáp trả đầy châm biếm, chiếc thẻ số 16 trước ngực lắc nhẹ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b16 | 01:34.6–01:41.6 (6.9s) | L164 | Cả 2 bên chuẩn bị lao vào tranh luận xem ai mới là kẻ máu lạnh thông minh hơn thì 1 tiếng còi đồng thau vang dội cắt ngang tất cả! |  | Tiếng sóng âm vàng rực phát ra từ chiếc còi đồng thau khiến mọi hành khách lập tức đứng sững lại; KHÔNG có ngài Thám Tử trong cảnh này. |
| b17 | 01:41.6–01:48.0 (6.4s) | L165 | Đủ rồi! Toàn thể quý vị hãy ngồi xuống vị trí ngay lập tức! Nếu còn ai gây rối, tôi sẽ coi người đó là đồng phạm tiêu hủy hiện trường! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối rút chiếc còi đồng thau thổi một hồi dài đanh thép, âm thanh vang dội khiến cả toa ăn uống lập tức nín lặng. |
| b18 | 01:48.0–01:54.7 (6.7s) | L166 | Mọi người tưởng cãi cọ ầm ĩ là có thể che mắt được thám tử sao? Trái lại, trong lúc hỗn loạn vừa rồi, tôi đã nhìn thấy 3 chi tiết cực kỳ đắt giá! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chậm rãi đi dọc lối đi giữa hai dãy bàn, gõ nhẹ đầu tẩu gỗ lên mép bàn trải khăn trắng. |
| b19 | 01:54.7–02:01.7 (7.0s) | L167 | Thứ nhất: Tên Rồng Komodo ở đầu bàn kia suốt nãy giờ không hề động đũa tới miếng thịt bít-tết nào, chỉ thè lưỡi ngửi mùi lưu huỳnh từ ống |  | tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh thắt cà vạt đỏ sậm ngồi khoanh tay bình thản ở đầu bàn, đĩa thức ăn trước mặt vẫn còn nguyên vẹn; KHÔNG có ngài Thám Tử trong cảnh này. |
| b20 | 02:01.7–02:09.0 (7.4s) | L168 | thông gió! Thứ 2: Ngài Cá Mập Megalodon dù ngồi trong bể kính nối liền toa sau nhưng liên tục dùng cặp kính tím quan sát thái độ của từng người qua vách |  | bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực lơ lửng sau khung cửa kính tròn cuối toa ăn uống, ánh sáng tím từ cặp kính quét qua bàn ăn; KHÔNG có ngài Thám Tử trong cảnh này. |
| b21 | 02:09.0–02:16.4 (7.4s) | L169 | ngăn! Và thứ 3: Khi đèn vụt tắt, tại sao 0 ai nghe thấy tiếng vỗ cánh của Phi công Đại Bàng Harpy hay tiếng bước chân nặng nề của loài nào khác? |  | phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm đậu trên thanh đồng thau gần trần toa, mũ phi công kéo sụp xuống, ánh mắt sắc lạnh nhìn xuống bàn ăn; KHÔNG có ngài Thám Tử trong cảnh này. |
| b22 | 02:16.4–02:23.4 (7.0s) | L170 | À, tôi biết tại sao tên Rồng Komodo không thèm đụng đũa rồi thám tử ạ! Chắc chắn là hắn đã lén ăn no nê ở toa hàng hóa trước khi tàu chạy! |  | bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực nhếch mép cười khẩy chỉ thẳng ngón tay về phía tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh đang đeo thẻ số 16 trước ngực; KHÔNG có ngài Thám Tử trong |
| b23 | 02:23.4–02:30.3 (6.8s) | L171 | Quý bà đừng vội quy chụp. Sự thật là hệ thống trao đổi chất kỳ lạ của gã này khiến hắn có thể nhịn ăn cả tháng trời mà vẫn khỏe như vâm! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối quay sang nhìn thẳng vào tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh, ra hiệu mời gã rời khỏi bàn ăn để bước sang Toa Số Năm thẩm vấn riêng. |
| b24 | 02:30.3–02:37.2 (6.9s) | L172 | Vua Rồng vừa nghe tới chuyện nghi ngờ liền khịt mũi cười khẩy, rồi kể luôn bí quyết giữ nhiệt cực kỳ tiết kiệm năng lượng ngoài đảo núi lửa nắng gắt. |  | tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh khoanh tay trước ngực, hơi ưỡn chiếc áo vest da nâu với nụ cười nhếch mép đầy tự tin. |
| b25 | 02:37.2–02:44.8 (7.6s) | L173 | Là động vật máu lạnh, ban ngày Rồng Komodo phơi nắng dưới tán cây thưa, còn đêm xuống chúng đào hang sâu tới 2 mét dưới đất để giữ ấm cơ thể. |  | Mặt cắt ngang một chiếc hang đất sâu dưới rễ cây nhiệt đới nơi chú Rồng cuộn tròn ngủ ấm áp; KHÔNG có ngài Thám Tử trong cảnh này. |
| b26 | 02:44.8–02:51.9 (7.1s) | L174 | Nhờ chiếc hang đất cách nhiệt tuyệt vời ấy, nhịp tim của chúng giảm chậm lại suốt đêm dài, giúp tiết kiệm lượng calo đáng kinh ngạc cho cả tuần lễ sau đó. |  | Sơ đồ nhiệt kế màu cam ấm áp bên trong lòng hang đối lập với bầu trời đêm xanh thẫm bên ngoài; KHÔNG có ngài Thám Tử trong cảnh này. |
| b27 | 02:51.9–02:59.4 (7.5s) | L175 | Chưa dừng ở đó, khứu giác của Vua Rồng còn vận hành bằng chiếc lưỡi chẻ đôi liên tục thè ra thụt vào để bắt phân tử mùi từ xác động vật cách xa hàng cây số. |  | Cận cảnh chiếc lưỡi vàng dài chẻ đôi chạm nhẹ vào cơ quan Jacobson trên vòm miệng để phân tích hướng gió; KHÔNG có ngài Thám Tử trong cảnh này. |
| b28 | 02:59.4–03:07.5 (8.1s) | L176 | Ngài Hổ Mang Chúa ngồi bàn bên cạnh nghe xong liền gật gù công nhận đồng nghiệp bò sát có bộ radar mũi quá đỉnh, nhưng vẫn lẩm bẩm chê ông bạn ăn uống hơi bừa bãi. |  | ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc nhướng mày nâng tách trà đen, liếc sang tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh với vẻ mặt vừa nể phục vừa hơi e dè. |
| b29 | 03:07.5–03:15.3 (7.8s) | L177 | Thám Tử Cáo Đỏ gõ nhẹ tẩu thuốc lên mép bàn, nhắc khéo rằng bất kỳ ai sở hữu khứu giác nhạy bén từ xa đều có thể đánh hơi được mùi kim loại quý trong két sắt. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nheo mắt nhìn xoáy vào tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh, tay gõ nhịp nhẹ trên mặt bàn gỗ sồi bóng loáng. |
| b30 | 03:15.3–03:23.3 (8.0s) | L178 | Không chỉ có chiếc mũi siêu hạng, rùa biển và cá sấu ngồi cùng bàn ăn cũng phải dè chừng tốc độ chạy nước rút ngắn của Rồng Komodo lên tới 20 cây số một giờ. |  | Hình minh họa Rồng Komodo lao nhanh trên bãi cát vàng đảo núi lửa với bụi đất tung mù mịt; KHÔNG có ngài Thám Tử trong cảnh này. |
| b31 | 03:23.3–03:30.8 (7.5s) | L179 | Đáng nể hơn, Rồng Komodo có hệ thống miễn dịch cực kỳ bền bỉ, mang trong máu các phân tử kháng khuẩn tự nhiên giúp vết thương mau lành dù sống ở môi trường khắc nghiệt. |  | Sơ đồ kính hiển vi Art Deco mô phỏng các tế bào miễn dịch ánh vàng bảo vệ cơ thể bò sát khổng lồ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b32 | 03:30.8–03:38.3 (7.5s) | L180 | Nghe vậy, Vua Rồng lập tức vênh mặt tự hào rồi làm một ngụm súp nóng, nhưng lại suýt sặc vì chiếc mũ phớt của bác Trưởng Tàu vô tình rơi xuống mép bàn. |  | tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh giật mình suýt đánh rơi thìa súp bạc khi chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng lúng túng nhặt chiếc mũ vừa trượt tay. |
| b33 | 03:38.3–03:46.3 (8.0s) | L181 | Thám Tử Cáo Đỏ mỉm cười ghi thêm một dòng vào sổ: sức khỏe dẻo dai như thép và khứu giác từ xa khiến Vua Rồng trở thành ứng viên sáng giá cho màn trộm đồ đêm nay! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối khép cuốn sổ tay bọc da nâu, đứng bật dậy chỉnh lại cổ áo vest kẻ sọc tinh tế. |
| b34 | 03:46.3–03:52.9 (6.6s) | L182 | Mời quý vị hành khách khác tiếp tục dùng súp tráng miệng. Riêng anh bạn Rồng Komodo, xin mời theo tôi sang Khoang Hơi Nóng Lưu Huỳnh! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối khẽ cúi người mở cánh cửa nối sang Toa Số Năm, nơi làn hơi nóng khô hắt ra rực rỡ sắc cam vàng. |
| b35 | 03:52.9–03:59.6 (6.8s) | L183 | Những bí mật về chiếc áo giáp xích xương ẩn dưới lớp da sần sùi và thói quen ăn uống tiết kiệm đến khó tin sắp được phơi bày ngay sau đây! |  | Cánh cửa Toa Số Năm khép lại, bên trong khung cảnh vùng đảo núi lửa khô nóng thu nhỏ hiện ra mờ ảo dưới ánh đèn vàng; KHÔNG có ngài Thám Tử trong cảnh này. |

### scene06 · GIÁP XÍCH XƯƠNG & THỰC ĐƠN 12 BỮA · 252.5s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:06.8 (6.8s) | L184 | Toa Số Năm nóng rực như một phòng xông hơi giữa vùng đảo núi lửa khô cằn, đối lập hoàn toàn với cơn bão tuyết đang gầm rú ngoài khung cửa sổ. |  | Khoang tàu thiết kế mô phỏng đảo đá núi lửa với đèn sưởi màu hổ phách ấm áp, tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh nằm dài trên tảng đá nhân tạo; KHÔNG có ngài Thám Tử trong cảnh này. |
| b02 | 00:06.8–00:12.7 (5.9s) | L185 | Tên Rồng Komodo nới lỏng chiếc cà vạt đỏ sậm, thẻ số 10 6 lủng lẳng trước ngực, chậm rãi nhìn ngài Thám Tử Cổ Điển bước vào. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối rút chiếc khăn tay lau nhẹ mồ hôi trên trán, kéo ghế ngồi xuống đối diện nghi phạm số bốn. |
| b03 | 00:12.7–00:19.2 (6.6s) | L186 | Nào anh bạn thằn lằn khổng lồ. Trong Toa Ăn Uống vừa rồi, mọi người đều ăn ngấu nghiến, riêng anh không thèm chạm vào bất kỳ món |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối gõ nhẹ kính lúp lên mặt bàn đá, ánh mắt dò xét chuyển động chậm rãi của chiếc lưỡi vàng. |
| b04 | 00:19.2–00:26.1 (6.8s) | L187 | nào! Có phải vì anh vừa nuốt xong một món đồ cứng bằng pha lê hoặc kim loại tại toa trung tâm nên mới no ngang như vậy không? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nghiêng người về phía trước, giọng nói trầm thấp đầy chất vấn. |
| b05 | 00:26.1–00:33.6 (7.5s) | L188 | Thám tử quá khen rồi! Thực ra chẳng cần ăn trộm viên ngọc gì cả, bình thường cả 5 tôi cũng chỉ cần ăn vài bữa là đủ sống khỏe re rồi! |  | tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh khẽ nhếch mép cười, vỗ nhẹ vào cái bụng phẳng lì đầy tự tin; KHÔNG có ngài Thám Tử trong cảnh này. |
| b06 | 00:33.6–00:40.2 (6.7s) | L189 | Chính xác là công trình nghiên cứu kinh điển của nhà sinh vật học Walter Auffenberg 5 1981 đã ghi nhận điều khó tin này! |  | Cuốn sổ ghi chép thực địa cổ điển bìa da nâu mở ra bản đồ đảo Komodo cùng biểu đồ bữa ăn thưa thớt theo năm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b07 | 00:40.2–00:48.2 (8.0s) | L190 | Nhờ tốc độ trao đổi chất cực thấp của loài bò sát biến nhiệt, 1 con Rồng Komodo trưởng thành chỉ cần ăn khoảng 12 bữa lớn trong suốt một 5! | **12 BỮA/NĂM** · siêu tiết kiệm calo · L/340 · [0.5, 0.48] | Lịch năm gồm mười hai trang tháng hiện lên, mỗi tháng chỉ đánh dấu đúng một biểu tượng bữa ăn cho tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh; KHÔNG có ngài Thám Tử trong cảnh này. |
| b08 | 00:48.2–00:54.8 (6.6s) | L191 | Tức là trung bình cả tháng trời nó chỉ cần nạp năng lượng đúng 1 lần, sau đó nằm phơi nắng tiêu hóa từ từ mà chẳng hề sụt cân! |  | tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh nằm khoanh tay phơi mình dưới ánh đèn sưởi hổ phách, đồng hồ đo năng lượng chỉ mức tiêu thụ cực thấp; KHÔNG có ngài Thám Tử trong cảnh này. |
| b09 | 00:54.8–01:02.2 (7.4s) | L192 | So với các loài thú ăn thịt máu nóng phải săn mồi liên tục để giữ thân nhiệt, Komodo tiết kiệm được tới gần 90% năng lượng sống! | **GIẢM 90%** · ít calo hơn thú săn · R/360 · [0.5, 0.5] | Đồ thị so sánh cột năng lượng khổng lồ của hổ sư tử với cột năng lượng nhỏ xíu tiết kiệm của tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh; KHÔNG có ngài Thám Tử trong cảnh này. |
| b10 | 01:02.2–01:09.5 (7.3s) | L193 | Nghe hợp lý đấy. Nhưng tôi còn phát hiện trên kính tủ đựng ngọc tại hiện trường có dấu vết trầy xước rất sâu, cứ như bị va đập bởi một bộ giáp kim loại cứng! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đứng dậy, dùng đầu tẩu gỗ gõ nhẹ lên lớp da sần sùi ở bả vai và đầu của tên rồng. |
| b11 | 01:09.5–01:14.9 (5.4s) | L194 | Cốp! Cốp! Tiếng va chạm phát ra đanh gọn chẳng khác nào gõ vào tấm gỗ cứng hay bộ áo giáp xích của hiệp sĩ trung cổ! |  | Cận cảnh đầu ngón tay và chiếc kính lúp đồng thau của ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chạm vào lớp da vảy nổi u cứng cáp của tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh. |
| b12 | 01:14.9–01:23.5 (8.6s) | L195 | Quý vị hành khách đừng lầm tưởng lớp da sần sùi kia chỉ là vảy mềm thông thường. Năm 2019, nhóm nghiên cứu của Maisano đã chụp cắt lớp vi tính và phát hiện ra một kỳ | **NĂM 2019** · giáp xương dưới da · L/340 · [0.5, 0.5] | Hình ảnh quét cắt lớp 3D cổ điển hộp sọ và cổ tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh hiện lên hàng ngàn mảnh xương nhỏ hình hoa thị đan kín; KHÔNG có ngài Thám Tử trong cảnh này. |
| b13 | 01:23.5–01:30.8 (7.3s) | L196 | quan! Bên dưới lớp da của Rồng Komodo trưởng thành là hàng ngàn tấm xương nhỏ li ti gọi là osteoderms đan xen chặt chẽ như một bộ áo giáp xích tự nhiên! |  | Phóng đại lớp da của tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh tách làm hai tầng: lớp vảy ngoài và lớp áo giáp xích xương dày đặc bên dưới; KHÔNG có ngài Thám Tử trong cảnh này. |
| b14 | 01:30.8–01:38.1 (7.3s) | L197 | Các mảnh xương hình hoa thị và hình sao này bao phủ kín từ đỉnh đầu, cổ cho tới 4 chân, giúp nó chống lại những cú cắn xé chí mạng từ chính đồng loại của mình! |  | Hai chú tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh hoạt hình đang đùa giỡn húc vào nhau, các mảnh giáp xương phát sáng vàng bảo vệ an toàn tuyệt đối; KHÔNG có ngài Thám Tử trong cảnh này. |
| b15 | 01:38.1–01:46.7 (8.7s) | L198 | Điều kỳ lạ là những con non mới nở hoàn toàn không có bộ giáp xích xương này; chúng chỉ mọc dần lên khi đạt độ tuổi trưởng thành để bước vào những cuộc tranh giành lãnh thổ! |  | So sánh chú rồng con da trơn nhẵn bên trái và gã tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh trưởng thành bọc giáp xích xương lấp lánh bên phải; KHÔNG có ngài Thám Tử trong cảnh này. |
| b16 | 01:46.7–01:53.2 (6.5s) | L199 | Chà, không có giáp xương khi còn nhỏ thì mấy chú rồng con làm sao sống sót nổi trước chính những gã hàng xóm khổng lồ háu đói như anh? |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng ló đầu qua ô cửa kính tròn trên cánh cửa toa, đôi mắt cú mèo tròn xoe tò mò; KHÔNG có ngài Thám Tử trong cảnh này. |
| b17 | 01:53.2–02:01.5 (8.2s) | L200 | Ồ, câu hỏi hay đấy anh bạn trưởng tàu! Lũ nhóc đó không chỉ trèo lên ngọn cây cao trốn đâu, chúng còn dùng một chiêu ngụy trang có mùi hơi... khó ngửi một chút! |  | tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh bật cười khà khà, chỉ tay xuống bức ảnh hồ sơ thời thơ ấu của mình treo trên tường toa; KHÔNG có ngài Thám Tử trong cảnh này. |
| b18 | 02:01.5–02:08.2 (6.7s) | L201 | Khi chưa kịp leo lên cây mà gặp đồng loại to lớn đi ngang qua, rồng Komodo con sẵn sàng lăn mình vào đống phân tươi để bôi kín khắp |  | Chú rồng con hoạt hình tinh nghịch nhảy ùm vào bãi bùn nâu có biển cảnh báo mùi hôi, che mũi lén nhìn xung quanh; KHÔNG có ngài Thám Tử trong cảnh này. |
| b19 | 02:08.2–02:17.4 (9.2s) | L202 | cơ thể! Mùi hôi thối nồng nặc đó khiến những gã rồng trưởng thành tưởng nhầm là đồ bỏ đi nên ngoảnh mặt bước qua không thèm ăn thịt! Một màn thoát chết tuy hơi mất vệ sinh nhưng hiệu quả tuyệt đối! |  | Gã tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh trưởng thành bịt mũi quay đi vẻ mặt chê bai, giúp chú rồng con thở phào nhẹ nhõm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b20 | 02:17.4–02:24.9 (7.5s) | L203 | Khoan đã! Tôi còn thấy trong góc phòng anh đặt một chiếc xô nhựa, vài đôi giày cũ và một quả bóng vải! Một gã sát thủ máu lạnh lại thích chơi đồ chơi sao?! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chỉ kính lúp vào góc phòng toa năm, nơi nằm lăn lóc mấy món đồ chơi kỳ lạ chẳng hợp phong cách rồng đảo chút nào. |
| b21 | 02:24.9–02:32.9 (8.0s) | L204 | À, các nhà khoa học hành vi động vật từng ghi nhận chúng tôi cực kỳ thích chơi đùa với vật thể lạ trong điều kiện nuôi nhốt, thậm chí còn nhận ra mặt từng người chăm sóc! |  | tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh vui vẻ đẩy nhẹ quả bóng vải bằng mũi, ánh mắt lộ vẻ thông minh tinh nghịch hiếm thấy; KHÔNG có ngài Thám Tử trong cảnh này. |
| b22 | 02:32.9–02:42.6 (9.7s) | L205 | Kèm theo đó, 2 nhánh đầu lưỡi chẻ đôi của chúng tôi hoạt động như bộ cảm biến lập thể: nhánh trái và nhánh phải đo độ đậm nhạt mùi hương độc lập để biết chính xác hướng đi của con mồi! |  | Sơ đồ đầu lưỡi chẻ đôi của tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh bắt hai luồng sóng mùi hương bên trái và bên phải dẫn vào cơ quan Jacobson trên vòm miệng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b23 | 02:42.6–02:51.4 (8.8s) | L206 | Đúng là nghệ thuật sinh tồn vừa thông minh vừa không ngại bẩn! Tuy nhiên, quay lại vụ án tối nay: anh có bộ giáp xích xương cứng thật, nhưng khi kiểm tra kỹ dấu vết cạnh tủ kính... |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mở cuốn sổ tay lật lại bản phác họa dấu chân tại hiện trường toa trung tâm để đối chiếu. |
| b24 | 02:51.4–02:58.6 (7.2s) | L207 | Vết trầy trên bệ nhung lại nằm ở độ cao sát sàn và tạo thành những vết răng cưa hình tam giác cực kỳ sắc bén, hoàn toàn không khớp với dấu chân của anh! |  | Hình đối chiếu dấu chân xòe rộng của tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh bên cạnh vết cắt tam giác sắc lẹm trên mặt gỗ hiện trường; KHÔNG có ngài Thám Tử trong cảnh này. |
| b25 | 02:58.6–03:05.4 (6.8s) | L208 | Thêm nữa, nhiệt độ lạnh buốt ở hành lang toa trung tâm khiến tốc độ di chuyển của loài bò sát nặng nề như anh giảm đi rõ rệt trong bóng tối. |  | tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh khẽ gật đầu đồng tình, kéo lại chiếc cà vạt đỏ rồi tựa lưng vào tảng đá sưởi ấm áp; KHÔNG có ngài Thám Tử trong cảnh này. |
| b26 | 03:05.4–03:12.6 (7.2s) | L209 | Vậy là hung thủ không phải ngài Rắn, không phải gã Cá Sấu, cũng chẳng phải anh bạn Komodo này. Vậy vết cắt hình tam giác sắc lẹm kia từ đâu ra? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nhíu mày gõ nhẹ lên mặt kính đồng hồ quả quýt, ánh mắt hướng thẳng về phía Toa Số Sáu. |
| b27 | 03:12.6–03:20.5 (7.9s) | L210 | Vết răng cưa hình tam giác dày cộp... chuyên dùng để cắt xuyên xương sườn cá voi cổ đại... Chẳng lẽ nào hung thủ là bóng ma từ kỷ nguyên hóa thạch?! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bật dậy khỏi ghế đá, sải bước ra hành lang hướng về phía Toa Bảo Tàng Hóa Thạch! |
| b28 | 03:20.5–03:28.0 (7.4s) | L211 | Trong ánh sáng mờ ảo của Khoang Hơi Nóng trên Chuyến Tàu Xuyên Đêm, Thám Tử Cáo Đỏ bất ngờ đặt lên bàn một mẫu men răng hóa thạch cổ đại có ánh xà cừ kỳ lạ. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối dùng găng tay trắng nâng chiếc răng tam giác màu xám đen đặt dưới kính lúp đồng thau soi sáng. |
| b29 | 03:28.0–03:35.3 (7.4s) | L212 | Các nhà cổ sinh vật học từng phân tích đồng vị oxy bên trong lớp men răng ấy để đo nhiệt độ cơ thể thực sự của siêu quái thú Megalodon thời tiền sử. |  | Biểu đồ đường nét Art Deco vàng kim hiển thị các mức đồng vị oxy bên cạnh lát cắt men răng hóa thạch; KHÔNG có ngài Thám Tử trong cảnh này. |
| b30 | 03:35.3–03:41.8 (6.4s) | L213 | Kết quả cho thấy chúng sở hữu khả năng giữ nhiệt cục bộ, giúp máu ở cơ bơi và não bộ luôn ấm hơn nước biển lạnh giá xung quanh tới 7 độ |  | Hình minh họa cắt lớp cơ thể Megalodon với vùng lõi cơ bơi rực đỏ ấm áp giữa làn nước đại dương xanh thẫm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b31 | 03:41.8–03:49.1 (7.3s) | L214 | C. Nhờ cơ thể ấm áp ấy, gã khổng lồ dài bằng cả toa tàu có thể tăng tốc truy đuổi con mồi ở những vùng nước sâu lạnh lẽo mà loài cá máu lạnh khác phải bỏ cuộc. |  | Bóng dáng khổng lồ của bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực lướt vút qua làn nước sâu tối thẫm với vệt bọt khí bạc lấp lánh; KHÔNG có ngài Thám Tử trong cảnh này. |
| b32 | 03:49.1–03:56.2 (7.1s) | L215 | Vị khách khổng lồ vừa nghe nhắc tới chuyện bơi nhanh liền vỗ ngực tự hào, làm nước trong bể kính sánh ra ướt cả vạt áo choàng của bác Trưởng Tàu Tê Giác. |  | bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực cười vang làm sóng nước tràn nhẹ qua thành bể, khiến chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng giật mình lấy khăn tay thấm |
| b33 | 03:56.2–04:04.2 (8.0s) | L216 | Thế nhưng gã to xác lại quên mất một điểm yếu chí mạng: kích thước đồ sộ khiến mỗi ngày hắn cần tiêu thụ hàng tấn thịt tươi để duy trì lò sưởi sinh học đó! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mỉm cười chỉ tay vào chiếc đĩa rỗng khổng lồ trên bàn ăn toa tàu bên cạnh bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực. |
| b34 | 04:04.2–04:12.5 (8.3s) | L217 | Phía sau cánh cửa đồng thau nặng nề của Toa Số Sáu, bá chủ đại dương cổ đại Cá Mập Megalodon đang chờ đợi với những bí mật rợn người ngay từ khi còn nằm trong bụng mẹ! |  | Cánh cửa Toa Số Sáu chạm khắc hình chiếc răng cá mập khổng lồ từ từ mở ra trong ánh sáng tím huyền bí; KHÔNG có ngài Thám Tử trong cảnh này. |

### scene07 · CUỘC CHIẾN TRONG BỤNG MẸ & SỐNG THỌ 100 NĂM · 253.1s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:05.2 (5.2s) | L218 | Ánh sáng tím huyền bí của Toa Bảo Tàng Hóa Thạch bao trùm lấy không gian ngay khi ngài Thám Tử Cổ Điển bước qua cánh cửa |  | Toàn cảnh Toa Bảo Tàng Hóa Thạch Art Deco với cột trụ đồng thau, các tủ trưng bày mẫu vật cổ sinh và bể kính tím sâu thẳm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b02 | 00:05.2–00:12.8 (7.6s) | L219 | đồng thau. Bơi lượn chậm rãi sau lớp kính cường lực dày 3 lớp là bá chủ đại dương cổ đại: Cá Mập Megalodon với cặp kính tím và mã vạch bảo tàng kẹp bên vây. |  | bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực bơi lừ đừ ngang qua tấm kính bảo tàng, hàm răng tam giác khổng lồ ánh lên sắc lạnh dưới ánh đèn tím; KHÔNG có ngài Thám Tử trong cảnh này. |
| b03 | 00:12.8–00:19.4 (6.6s) | L220 | Chào ngài bá chủ từ thế kỷ Mi-ô-xen. Tại hiện trường toa trung tâm, chúng tôi tìm thấy những vết cắt hình tam giác có răng cưa cực kỳ sắc bén! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đặt bản vẽ dấu vết hiện trường áp sát lên mặt kính bể nước, dùng kính lúp soi thẳng vào hàm răng của ngài Megalodon. |
| b04 | 00:19.4–00:26.4 (7.1s) | L221 | 0 con dao hay móng vuốt bình thường nào cắt gọn được khung gỗ gụ bọc đồng như thế. Phải chăng ngài đã thò hàm ra ngoài phá tủ kính? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nheo mắt chất vấn đầy nghiêm nghị, chiếc tẩu gỗ gõ nhịp đều đặn trên tay vịn đồng thau. |
| b05 | 00:26.4–00:32.8 (6.4s) | L222 | Thám tử ơi là thám tử, ngài nhìn kỹ lại hình dạng hàm răng của tôi đi rồi hãy kết tội! Răng của tôi không dùng để cạy tủ kính đâu! |  | bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực nhếch mép cười khẩy để lộ hàng răng tam giác khổng lồ dày cộp, chỉ vây vào mẫu tiêu bản răng trưng bày bên cạnh; KHÔNG có ngài Thám Tử trong cảnh này. |
| b06 | 00:32.8–00:40.6 (7.7s) | L223 | Cá mập thời nay có răng mảnh dẻ như lưỡi dao để xé thịt cá nhỏ. Còn răng hình tam giác cân đối và dày cui của tôi được tạo ra cho một mục đích hoàn toàn khác! |  | Hình so sánh cận cảnh chiếc răng nhọn mảnh của cá mập hiện đại với chiếc răng tam giác dày nặng của bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực; KHÔNG có ngài Thám Tử trong cảnh này. |
| b07 | 00:40.6–00:48.1 (7.5s) | L224 | Chính xác! Nghiên cứu hình thái học 5 2021 của Perez cùng cộng sự đã giải mã thiết kế vũ khí tối thượng này! | **NĂM 2021** · răng cắt xương cá voi · L/340 · [0.5, 0.48] | Bản vẽ kỹ thuật Art Deco 1930s minh họa lực cắt của chiếc răng tam giác bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực bổ thẳng xuyên qua đốt xương sườn khổng lồ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b08 | 00:48.1–00:56.5 (8.4s) | L225 | Lớp men răng siêu dày kết hợp cạnh răng cưa mịn như lưỡi cưa sắt cho phép Megalodon cắn xuyên qua cả những thanh xương sườn đặc cứng của cá voi cổ đại mà không bị mẻ! |  | Cận cảnh chiếc răng tam giác cắt ngọt qua khối xương cứng trong phòng thí nghiệm cổ sinh vật học, tia lửa vàng tóe nhẹ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b09 | 00:56.5–01:04.6 (8.1s) | L226 | Cùng 5 đó, việc tái dựng lại cột sống hóa thạch gồm 46 đốt sống dài tới 11m tìm thấy tại Bỉ đã gây chấn động giới cổ sinh học! | **46 ĐỐT** · cột sống dài 11m ở Bỉ · R/360 · [0.52, 0.5] | Bộ khung cột sống hóa thạch dài mười một mét trưng bày trang trọng dọc trần kính Toa Bảo Tàng dưới ánh đèn vàng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b10 | 01:04.6–01:12.2 (7.7s) | L227 | Kích thước đốt sống đồ sộ ấy chứng minh rằng thân hình thật của nó không chỉ to ngang mà còn sở hữu hệ cơ đuôi khỏe gấp nhiều lần để vượt đại dương! |  | Hình minh họa giải phẫu cơ đuôi vạm vỡ của bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực lướt êm trên bản đồ đại dương cổ đại; KHÔNG có ngài Thám Tử trong cảnh này. |
| b11 | 01:12.2–01:19.8 (7.6s) | L228 | Sức mạnh hủy diệt từ hàm răng tới cột sống thật đáng nể. Thế nhưng, điều khiến tôi tò mò hơn cả lại là hồ sơ tuổi tác trên mã vạch bảo tàng của ngài! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đưa kính lúp soi sát vào tấm thẻ mã vạch gắn trên vây ngực cá mập cổ đại, nét mặt thoáng vẻ kinh ngạc. |
| b12 | 01:19.8–01:26.5 (6.7s) | L229 | Thông thường những kẻ săn mồi khổng lồ sẽ sống rất ngắn vì tốn quá nhiều năng lượng. Ấy thế mà tuổi thọ của ngài lại vượt ngoài mọi dự đoán! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối lật mở cuốn hồ sơ niên đại cổ sinh vật học trên bàn, đối chiếu các vòng tròn đồng tâm trên sụn đốt sống. |
| b13 | 01:26.5–01:34.8 (8.3s) | L230 | Năm 2021, nhà cổ sinh vật học Kenshu Shimada công bố nghiên cứu chấn động về các vòng tăng trưởng trên đốt sống Megalodon! |  | Nhà khoa học cổ điển cầm kính lúp đếm từng vòng tròn tăng trưởng trên lát cắt đốt sống hóa thạch phát sáng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b14 | 01:34.8–01:43.0 (8.3s) | L231 | Giống như vòng gỗ thân cây, mỗi 5 sống sót để lại một vòng sụn mới. Kết quả đếm vòng cho thấy Megalodon có tuổi thọ trung bình từ 88-100 5! | **88-100 NĂM** · tuổi thọ ngang người · L/340 · [0.5, 0.48] | Sơ đồ lát cắt đốt sống bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực hiện rõ hàng loạt vòng tròn tăng trưởng đánh dấu mốc gần một thế kỷ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b15 | 01:43.0–01:50.2 (7.1s) | L232 | Nhưng bí mật rợn người nhất được phát hiện trong chính công trình ấy không nằm ở tuổi già... mà nằm ở giai đoạn ngài còn chưa chào đời! |  | Ánh đèn trong Toa Bảo Tàng đột ngột dịu xuống sắc tím sẫm, tạo bầu không khí bí ẩn rợn người; KHÔNG có ngài Thám Tử trong cảnh này. |
| b16 | 01:50.2–01:55.2 (5.0s) | L233 | Khoa học gọi đó là hiện tượng oophagy — tức là cuộc chiến sinh tồn tàn khốc diễn ra ngay bên trong bụng |  | Sơ đồ giải phẫu mờ ảo bên trong bụng cá mập mẹ, nơi một chú cá mập con to lớn đang bơi giữa nhiều quả trứng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b17 | 01:55.2–02:01.3 (6.1s) | L234 | mẹ! Con cá mập con nở sớm nhất trong tử cung sẽ lập tức ăn thịt toàn bộ các phôi thai và trứng chưa nở xung quanh để nạp năng lượng khổng |  | Chú bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực sơ sinh tý hon nhưng đã có hàm răng sắc nhọn bơi vờn quanh những quả trứng phát sáng trong bụng mẹ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b18 | 02:01.3–02:08.4 (7.1s) | L235 | lồ! Nhờ cuộc thanh trừng tàn nhẫn ấy ngay từ trong trứng nước, khi vừa lọt lòng mẹ, một chú Megalodon sơ sinh đã dài ngang một người trưởng thành rồi! |  | Chú bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực con mới sinh bơi kiêu hãnh bên cạnh hình bóng một thợ lặn cổ điển để so sánh kích thước khổng lồ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b19 | 02:08.4–02:15.8 (7.4s) | L236 | Chưa hết đâu, khi soi kỹ men răng của những chú cá mập non thời cổ đại, giới khoa học còn tìm thấy cả bản đồ những vườn ươm bí mật của ngài nữa! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối trải một tấm bản đồ hàng hải cổ xưa lên mặt bàn đồng thau, chỉ tay vào vùng eo biển Pa-na-ma và bờ biển Tây Ban Nha. |
| b20 | 02:15.8–02:23.2 (7.4s) | L237 | Tại những vùng vịnh nước nông ấm áp đó, hàng trăm con Megalodon non tập trung sinh sống an toàn suốt nhiều 5 đầu đời trước khi bơi ra đại dương sâu thẳm! |  | Đàn bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực nhỏ tung tăng bơi lội trong vùng vịnh cổ đại ngập nắng vàng, tránh xa kẻ săn mồi biển khơi; KHÔNG có ngài Thám Tử trong cảnh này. |
| b21 | 02:23.2–02:30.6 (7.3s) | L238 | Thế nhưng khi khí hậu Trái Đất nguội lạnh đi, mực nước biển rút xuống làm mất sạch các vườn ươm nông ấm này, khiến thế hệ kế cận không còn nơi trú ẩn! |  | Hình ảnh mực nước biển hạ thấp dần làm khô cạn vùng vịnh cổ đại, bóng bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực lặng lẽ bơi ra vùng biển tối; KHÔNG có ngài Thám Tử trong cảnh này. |
| b22 | 02:30.6–02:38.8 (8.2s) | L239 | Trời đất ơi, mới chưa đẻ ra mà đã ăn hết anh chị em để lớn, lớn lên lại mất sạch vườn ươm tuổi thơ! Thảo nào nhìn mặt ngài ấy lúc nào cũng lạnh lùng bất cần như thế! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng ôm chặt chiếc kìm đục vé trước ngực, rùng mình nhìn qua lớp kính dày của bể nước tím; KHÔNG có ngài Thám Tử trong cảnh này. |
| b23 | 02:38.8–02:46.0 (7.2s) | L240 | Thế mới xứng danh kẻ đứng đầu chuỗi thức ăn suốt 15 triệu 5 chứ anh bạn cú mèo! Nhưng thám tử này, tôi đâu có lý do gì để trộm viên ngọc đó! |  | bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực dừng lại sát mặt kính, vây ngực khẽ gõ nhẹ vào lớp kính cường lực dày hàng tấc không một vết nứt; KHÔNG có ngài Thám Tử trong cảnh này. |
| b24 | 02:46.0–02:52.9 (6.8s) | L241 | Quả thật vậy. Lớp kính bể của ngài dày 3 lớp và khóa chặt bằng chốt đồng thau từ bên ngoài suốt từ ga khởi hành tới giờ. Ngài hoàn toàn vô can! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối gật gù kiểm tra chốt đồng thau vẫn còn nguyên tem niêm phong giấy đỏ của nhà ga, rồi ghi chép vào sổ tay. |
| b25 | 02:52.9–03:00.1 (7.2s) | L242 | Khoan đã... nếu vết răng cưa tam giác không phải của Megalodon, vậy thì tại sao trên mặt sàn cạnh tủ kính lại có vài hạt cát nhỏ và vệt bụi đất khô? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chợt cúi xuống xem lại mẫu vật bụi nhỏ đựng trong ống thủy tinh, đôi mắt nheo lại suy luận. |
| b26 | 03:00.1–03:06.3 (6.2s) | L243 | Hạt cát và sỏi nhỏ... Không lẽ nào lại liên quan tới anh chàng Đặc vụ Tê Tê đang thu mình cuộn tròn dưới gầm bàn ăn ban nãy?! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối xoay người bước nhanh ra khỏi Toa Bảo Tàng, hướng thẳng về Toa Số Bảy! |
| b27 | 03:06.3–03:13.2 (6.9s) | L244 | Bước vào vùng ánh sáng tím của Toa Số Sáu, Thám Tử Cáo Đỏ lại phát hiện một vệt bột trắng mịn bám trên tay nắm cửa dẫn ra hành lang tối. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cúi xuống soi kính lúp vào tay nắm cửa đồng thau, nơi có lớp phấn trắng mờ phản chiếu ánh tím. |
| b28 | 03:13.2–03:20.3 (7.1s) | L245 | Trong thế giới thực, anh bạn Tê Tê hay đi dạo ban đêm không dùng tiếng gầm để đánh dấu lãnh thổ, mà dùng tuyến mùi đặc biệt tiết ra thứ dịch hăng nồng. |  | Hình minh họa chú Tê Tê đi dạo dưới ánh trăng rừng rậm, đánh dấu mùi nhẹ lên gốc cây cổ thụ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b29 | 03:20.3–03:28.1 (7.8s) | L246 | Thậm chí khi gặp kẻ săn mồi quá lì lợm không chịu bỏ đi, Tê Tê có thể phun thứ chất lỏng mùi hắc gần giống axit butyric từ tuyến hậu môn để xua đuổi đối thủ! |  | đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa rụt cổ lại ngượng ngùng giơ hai tay xua xua khi cả toa tàu đồng loạt bịt mũi cười ồ lên. |
| b30 | 03:28.1–03:36.3 (8.2s) | L247 | Ít ai ngờ hiệp sĩ mặc giáp vảy sừng nặng nề này lại biết bơi cực giỏi bằng cách chủ động hít đầy không khí vào dạ dày như một chiếc phao cứu sinh tự nhiên! |  | Minh họa chú Tê Tê nổi bồng bềnh trên mặt sông đêm tĩnh lặng, vẫy đôi chân trước bơi nhẹ nhàng qua dòng nước; KHÔNG có ngài Thám Tử trong cảnh này. |
| b31 | 03:36.3–03:43.9 (7.7s) | L248 | Chính chiếc phao hơi trong bụng ấy giúp Tê Tê vượt qua những con sông rộng giữa rừng già mà không bị lớp áo giáp vảy keratin kéo chìm xuống đáy. |  | đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa vỗ nhẹ lên chiếc bụng tròn trịa với vẻ tự hào, chiếc ống nghe cổ điển đung đưa trước ngực áo. |
| b32 | 03:43.9–03:51.7 (7.8s) | L249 | Nhưng ngài Thám Tử chỉ ra ngay một chi tiết đáng ngờ: nếu Tê Tê hoạt động về đêm và leo trèo khéo như vậy, anh ta hoàn toàn có thể đi qua hành lang 0 tiếng động! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối ghi nhanh vào cuốn sổ da nhỏ, ánh mắt sắc bén hướng thẳng về phía đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa đang đứng cạnh cửa sổ. |
| b33 | 03:51.7–03:58.4 (6.7s) | L250 | Thêm vào đó, chiếc lưỡi dài gần bằng cả thân mình của Tê Tê gắn sâu tận xương chậu, giúp nó thò sâu vào những khe hẹp mà không cần dùng tay! |  | Hình minh họa giải phẫu chiếc lưỡi dài màu hồng của Tê Tê vươn vào ổ kiến sâu trong thân gỗ mục; KHÔNG có ngài Thám Tử trong cảnh này. |
| b34 | 03:58.4–04:05.2 (6.8s) | L251 | Hiệp sĩ Tê Tê vội xua tay thanh minh rằng lưỡi mình chỉ dùng để bắt kiến ăn tối chứ tuyệt đối không biết móc khóa két sắt bằng lưỡi đâu! |  | đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa rụt rụt hai bàn tay có móng vuốt dài lại, mặt đỏ bừng cười trừ trước ánh mắt trêu chọc của chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt h |
| b35 | 04:05.2–04:13.1 (7.9s) | L252 | Đúng lúc đó, tiếng còi tàu rít lên chói tai khi đoàn tàu vượt qua vùng rừng đêm rậm rạp! Hãy vào Toa Phóng Viên Đêm thẩm vấn kẻ không có răng nhưng lại nuốt sỏi đá! |  | Cánh cửa gỗ màu xanh lá đậm của Toa Số Bảy mang phù hiệu kiểm lâm khẽ mở toang trước bước chân ngài Thám Tử. |

### scene08 · LƯỠI NEO XƯƠNG ỨC & SỎI NGHIỀN THỨC ĂN · 244.4s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:05.9 (5.9s) | L253 | Toa Số Bảy tối om và yên tĩnh lạ thường, chỉ có ánh đèn pin nhỏ xíu hắt ra từ góc ghế bọc nỉ xanh lá cây. |  | Khoang tàu thiết kế như trạm kiểm lâm thu nhỏ thập niên 1930, đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa đang cuộn nửa mình dưới ánh đèn lồng dịu nhẹ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b02 | 00:05.9–00:11.7 (5.8s) | L254 | Đặc vụ Tê Tê đội chiếc đèn pin mỏ trên trán, mặc áo gilet nhiều túi, khẽ giật mình khi thấy ngài Thám Tử Cổ Điển đẩy cửa bước vào. |  | đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa vội vàng nép sát vào góc ghế, hai tay ôm chặt chiếc ba lô vải bạt đầy vẻ rụt rè lo âu; KHÔNG có ngài Thám Tử trong cảnh này. |
| b03 | 00:11.7–00:17.3 (5.6s) | L255 | Xin đừng căng thẳng quá, anh bạn đặc vụ nhút nhát. Tôi chỉ tới để hỏi về vài hạt sỏi nhỏ rơi ra từ túi áo của anh ở Toa Trung Tâm |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nhẹ nhàng tháo mũ phớt đặt lên bàn, giơ ống thủy tinh chứa mấy hạt sỏi nhỏ li ti ra trước ánh đèn. |
| b04 | 00:17.3–00:23.7 (6.4s) | L256 | thôi! Chẳng lẽ anh đã dùng sỏi đá để ném vỡ tủ kính pha lê lấy cắp Viên Ngọc Tiến Hóa, rồi tiện tay giấu luôn vào 3 lô kiểm lâm? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối hỏi bằng giọng trầm ấm nhưng sắc bén, ánh mắt không rời khỏi biểu cảm bối rối của chú Tê Tê. |
| b05 | 00:23.7–00:29.5 (5.8s) | L257 | Ôi không! Xin thám tử đừng hiểu lầm! Tôi mà ném sỏi đi thì tối nay lấy gì để... tiêu hóa bữa tối của mình đây chứ?! |  | đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa vội xua tay rối rít, đèn pin trên trán lắc lư chiếu loạn xạ khắp trần toa tàu; KHÔNG có ngài Thám Tử trong cảnh này. |
| b06 | 00:29.5–00:35.6 (6.1s) | L258 | Tôi có hàm răng nào đâu mà nhai thức ăn! Mấy viên sỏi nhỏ trong túi áo đó là gia vị dự phòng cho cái dạ dày đặc biệt của tôi đấy ạ! |  | đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa mở nhẹ khóa kéo một ngăn túi áo gilet, bên trong là vài viên sỏi tròn nhẵn sạch sẽ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b07 | 00:35.6–00:43.6 (8.0s) | L259 | Khoan đã, nuốt sỏi để tiêu hóa thức ăn? Nghe tưởng chuyện đùa nhưng hoàn toàn là sự thật giải phẫu được Heath ghi nhận 5 1992! |  | Bản vẽ giải phẫu dạ dày của đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa phong cách Art Deco với lớp thành dạ dày dày sừng hóa và các viên sỏi sáng bóng bên trong; KHÔNG có ngài Thám Tử trong cảnh này. |
| b08 | 00:43.6–00:50.6 (7.0s) | L260 | Vì tiến hóa bỏ đi toàn bộ răng hàm, Tê Tê phải nuốt thêm những viên sỏi nhỏ gọi là gastroliths vào bên trong dạ dày của mình! |  | đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa dùng đầu ngón tay chỉ lên sơ đồ dạ dày có hàng loạt gai sừng nhỏ li ti đang nghiền nát thức ăn cùng những viên sỏi; KHÔNG có ngài Thám Tử trong cảnh này. |
| b09 | 00:50.6–00:58.8 (8.2s) | L261 | Lớp niêm mạc dạ dày của nó dày cộp như lớp sừng cứng, phủ đầy gai nhọn và co bóp cực mạnh kết hợp cùng đống sỏi đá kia để nghiền nát hàng ngàn xác kiến mối cứng! |  | Cận cảnh cối xay sinh học bên trong dạ dày đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa hoạt động nhịp nhàng như cối xay bột bằng đá cổ điển; KHÔNG có ngài Thám Tử trong cảnh này. |
| b10 | 00:58.8–01:05.2 (6.4s) | L262 | Nói một cách hình tượng thì Tê Tê mang hẳn một chiếc máy nghiền đá mini chạy bằng cơ bắp ngay bên trong ổ bụng của mình! |  | đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa mỉm cười hiền lành vỗ nhẹ lên cái bụng bọc vảy nâu, làm những viên sỏi bên trong khẽ kêu lách cách; KHÔNG có ngài Thám Tử trong cảnh này. |
| b11 | 01:05.2–01:12.4 (7.2s) | L263 | Thật là một chiếc mề gà tự nhiên tuyệt đỉnh! Nhưng còn một điều nữa làm tôi băn khoăn suốt nãy giờ: chiếc lưỡi siêu dài của anh được cất ở đâu? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bước tới gần, dùng kính lúp soi dọc phần hàm dưới mảnh mai không hề có góc hàm phình to của chú Tê Tê. |
| b12 | 01:12.4–01:18.5 (6.0s) | L264 | Theo logic giải phẫu thông thường, một chiếc lưỡi dài hàng chục phân phải gắn vào xương hàm hoặc xương móng ngay dưới cằm chứ? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nhíu mày lật trang sổ tay vẽ phác thảo khung xương đầu Tê Tê đầy thắc mắc. |
| b13 | 01:18.5–01:25.8 (7.3s) | L265 | Chính xác là công trình nghiên cứu 5 1995 của giáo sư Chan đã khiến giới giải phẫu học phải trầm trồ kinh ngạc! |  | Sơ đồ giải phẫu toàn thân đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa phát sáng vàng kim trên nền xanh thẫm, lộ rõ đường dây cơ lưỡi kéo dài tới tận ngực; KHÔNG có ngài Thám Tử trong cảnh này. |
| b14 | 01:25.8–01:33.6 (7.8s) | L266 | Lưỡi của Tê Tê hoàn toàn không neo vào xương hàm hay cổ họng! Nó chạy tuốt xuống bên dưới lồng ngực và neo chặt thẳng vào mỏm xương ức! |  | Cận cảnh dải cơ lưỡi của đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa uốn cong qua cổ họng nối trực tiếp xuống phần mỏm ức sâu trong khoang ngực; KHÔNG có ngài Thám Tử trong cảnh này. |
| b15 | 01:33.6–01:39.5 (5.9s) | L267 | Khi nghỉ ngơi, chiếc lưỡi khổng lồ ấy được cuộn gọn gàng vào một túi chứa đặc biệt nằm ngay trong khoang ngực gần xương |  | Hình minh họa chiếc lưỡi thu gọn như cuộn dây thừng thám hiểm nằm ngay ngắn trong khoang ngực đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa; KHÔNG có ngài Thám Tử trong cảnh này. |
| b16 | 01:39.5–01:47.6 (8.1s) | L268 | chậu! Thiết kế táo bạo này giúp Tê Tê phóng lưỡi sâu vào những ngóc ngách tổ mối chật hẹp nhất mà chẳng làm cồng kềnh khuôn mặt nhỏ nhắn chút nào! |  | đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa thè nhẹ đầu lưỡi mảnh mai chạm tới miệng lọ thủy tinh nhỏ đặt trên bàn rồi thu lại chớp nhoáng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b17 | 01:47.6–01:56.4 (8.8s) | L269 | Chà, giấu cả cái lưỡi dài vào trong lồng ngực! Thế khi anh chàng đào bới trong hang mối đầy bụi đất và hàng ngàn con mối lính cắn xé, mắt với tai anh không bị sưng vù lên sao? |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng chớp đôi mắt cú mèo to tròn ghé sát vào mặt chú Tê Tê để kiểm tra; KHÔNG có ngài Thám Tử trong cảnh này. |
| b18 | 01:56.4–02:02.6 (6.2s) | L270 | Ồ không đâu bác trưởng tàu! Tạo hóa trang bị cho Tê Tê bộ kính bảo hộ và nút bịt tai tự động tích hợp sẵn ngay trên mặt rồi! |  | đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa khẽ nháy đôi mắt nhỏ với lớp mí dày cộp như tấm khiên da sừng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b19 | 02:02.6–02:09.6 (6.9s) | L271 | Ngay trước khi thò mũi vào tổ kiến hay tổ mối hung dữ, Tê Tê có khả năng khép chặt cả 2 lỗ mũi và đóng kín 2 lỗ tai bằng cơ vòng chuyên dụng! |  | Cận cảnh đầu đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa với cơ chế đóng kín hoàn toàn lỗ tai và lỗ mũi như nắp tàu ngầm chống nước; KHÔNG có ngài Thám Tử trong cảnh này. |
| b20 | 02:09.6–02:15.6 (6.0s) | L272 | Đồng thời đôi mí mắt dày bất thường đóng sập lại giúp ngăn chặn hoàn toàn axit kiến và những cú cắn điên cuồng từ đội quân mối lính bảo vệ tổ! |  | Hàng chục chú mối lính hoạt hình cố cắn vào mí mắt và lớp vảy mũi đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa nhưng đều bật nảy ra vô hại; KHÔNG có ngài Thám Tử trong cảnh này. |
| b21 | 02:15.6–02:21.9 (6.4s) | L273 | Bịt tai, nhắm mắt, khóa mũi và thò lưỡi từ lồng ngực ra hút mồi — một đặc vụ hoạt động trong bóng tối hoàn hảo tới từng mi-li-mét! |  | đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa kéo sụp chiếc đèn pin mỏ xuống như một điệp viên đêm thực thụ, ánh sáng vàng rọi xuống sàn gỗ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b22 | 02:21.9–02:28.7 (6.8s) | L274 | Chưa hết đâu nhé, khi di chuyển trên mặt đất, anh còn có dáng đi vô cùng kỳ lạ nữa: gập ngược bộ móng vuốt khổng lồ vào trong để đi bằng đốt ngón tay! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cúi xuống soi kính lúp vào bàn chân trước của đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa, nơi những chiếc móng cong dài được gập gọn lên trên. |
| b23 | 02:28.7–02:35.4 (6.7s) | L275 | Đúng thế ạ! Bộ móng đào đất dài ngang cả cẳng tay quý giá lắm, tôi phải đi bằng mu bàn chân kiểu võ sĩ quyền anh để khỏi làm mòn mũi khoan của mình! |  | đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa khẽ bước nhẹ trên sàn gỗ gụ bằng hai mu bàn chân trước trông hệt như một vận động viên tập chống đẩy; KHÔNG có ngài Thám Tử trong cảnh này. |
| b24 | 02:35.4–02:42.0 (6.6s) | L276 | Thậm chí khi gặp dòng sông cản đường, tôi chỉ cần hít đầy không khí vào dạ dày làm phao nổi rồi bơi băng qua bờ bên kia dễ như ăn kẹo! |  | Hình minh họa đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa bụng phồng tròn như chiếc phao bơi lướt êm qua dòng sông đêm dưới ánh trăng vàng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b25 | 02:42.0–02:49.9 (7.9s) | L277 | Khoan đã! Nếu anh là bậc thầy hoạt động trong bóng tối hoàn hảo như thế, chẳng phải khi đèn tàu tắt phụt 30 giây, anh là người duy nhất không bị mù đường sao?! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đột ngột đứng bật dậy, ánh mắt sắc lạnh chiếu thẳng vào chiếc đèn pin trên trán chú Tê Tê! |
| b26 | 02:49.9–02:56.8 (6.9s) | L278 | Hơn nữa, tại sao trên tay áo gilet của anh lại có một mảnh vải nhung màu đỏ ruby... giống hệt tấm vải lót dưới bệ đựng Viên Ngọc Tiến Hóa?! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối dùng nhíp đồng thau gắp nhẹ một sợi chỉ đỏ li ti bám trên mép túi áo của đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa giơ lên trước ánh đèn! |
| b27 | 02:56.8–03:02.8 (5.9s) | L279 | Á! Cái đó... cái đó là... tôi chỉ lỡ va vào rèm cửa lúc chạy đi trốn thôi mà! Tôi thề là tôi không hề đập vỡ tủ kính! |  | đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa hoảng hốt rụt cổ lại, chuẩn bị cuộn tròn thành quả bóng lăn xuống gầm ghế; KHÔNG có ngài Thám Tử trong cảnh này. |
| b28 | 03:02.8–03:11.4 (8.6s) | L280 | Bình tĩnh nào anh bạn nhỏ. Sợi chỉ đỏ này đúng là từ bệ nhung, nhưng tôi nhận thấy trên đó không có mảnh kính vỡ nào cả. Tôi tạm ghi nhận tình tiết này và sẽ quay lại gặp anh ở toa cuối! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cất cẩn thận sợi chỉ đỏ vào túi áo, gật đầu đầy ẩn ý rồi bước ra khỏi Toa Số Bảy. |
| b29 | 03:11.4–03:18.5 (7.1s) | L281 | Ngồi trong Toa Phóng Viên Đêm ngập tràn mùi gỗ thông, Thám Tử Cáo Đỏ lật giở hồ sơ hải dương học để đối chiếu lịch trình di chuyển của vị khách số 8. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối trải bản đồ hải lưu màu xanh dương cổ điển lên mặt bàn gỗ xanh lá đậm, đặt thước đồng thau đo khoảng cách. |
| b30 | 03:18.5–03:25.8 (7.3s) | L282 | Vào mỗi mùa thu, Cá Mập Trắng thường tập trung quanh những hòn đảo có rừng tảo bẹ dày đặc, tận dụng bóng tối dưới đáy biển để tung cú đớp bất ngờ từ dưới lên. |  | Hình minh họa đáy biển với rừng tảo bẹ cao vút và bóng cá mập lướt êm ở tầng nước sâu tối màu; KHÔNG có ngài Thám Tử trong cảnh này. |
| b31 | 03:25.8–03:33.6 (7.7s) | L283 | Không chỉ là thợ săn đơn độc, sự hiện diện của Cá Mập Trắng còn giữ cân bằng cho cả hệ sinh thái biển bằng cách kiểm soát đàn hải cẩu không ăn cạn nguồn cá. |  | Sơ đồ chuỗi thức ăn biển phong cách Art Deco với biểu tượng cá mập ở đỉnh tháp vàng kim cân bằng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b32 | 03:33.6–03:41.3 (7.8s) | L284 | Ấy thế mà trên chuyến tàu này, tay võ sĩ đại dương lại tỏ ra cực kỳ sốt ruột vì khoang nước muối hơi chật và cứ nằng nặc đòi xuống trạm kế tiếp để đi săn. |  | võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác khoanh tay tựa lưng vào khung cửa, hai hàm răng trắng bóng nghiến nhẹ đầy sốt ruột. |
| b33 | 03:41.3–03:48.3 (7.0s) | L285 | Điều kỳ lạ là vết cắt hình tam giác trên tấm rèm nhung đỏ tại toa trung tâm lại có góc cạnh sắc lẹm giống hệt vết răng cưa của loài săn mồi biển |  | Cận cảnh vết rách hình tam giác đều trên nền vải nhung đỏ thẫm soi dưới ánh đèn vàng ấm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b34 | 03:48.3–03:56.5 (8.2s) | L286 | cả. Nhưng ngài Thám Tử vẫn giữ vẻ điềm tĩnh lạ thường, bởi một tay đấm to lớn như Cá Mập Trắng liệu có thể chui lọt qua ô cửa nhỏ để lấy chiếc đồng hồ vàng hay không? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chống cằm suy tư, một tay gõ nhẹ cây bút máy lên hồ sơ của võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác trước khi đứng dậy. |
| b35 | 03:56.5–04:04.4 (7.9s) | L287 | Sợi chỉ đỏ ở áo Tê Tê, cộng thêm vết cắt tam giác chưa rõ chủ nhân... Mảnh ghép đang dần hướng về gã võ sĩ cứ đòi xuống tàu ở Toa Số Tám: Cá Mập Trắng! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đẩy cửa tiến về Toa Đấu Trường Kính, nơi tiếng sóng nước vỗ ầm ào sau vách ngăn đồng thau. |

### scene09 · CẢM BIẾN ĐIỆN TỪ & QUÁN CÀ PHÊ GIỮA BIỂN · 240.6s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:06.2 (6.2s) | L288 | Cánh cửa đồng thau của Toa Số Tám vừa mở ra, không khí mát lạnh mang theo mùi muối biển phả ra từ bể đấu trường kính lớn. |  | Toàn cảnh Toa Đấu Trường Kính Art Deco với khung sắt mạ vàng, võ sĩ võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác đang bơi tuần tra vòng tròn đầy cảnh giác; KHÔNG có ngài Thám Tử trong cảnh này. |
| b02 | 00:06.2–00:11.8 (5.6s) | L289 | Võ sĩ Cá Mập Trắng quấn băng đô đỏ ngang trán, chiếc đai vô địch vàng lấp lánh quanh bụng, mắt liếc nhìn ngài Thám Tử Cổ Điển đầy vẻ cảnh giác. |  | võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác áp sát vào thành kính bể nước, giơ vây ngực lên thủ thế như một tay đấm quyền anh sắp lên sàn; KHÔNG có ngài Thám Tử trong cảnh này. |
| b03 | 00:11.8–00:18.6 (6.8s) | L290 | Chào nhà vô địch đại dương. Ban nãy ở Toa Ăn Uống, mới chỉ thấy tờ giấy nhắc tên Cá Voi Sát Thủ mà anh đã nhảy dựng lên đòi xuống tàu! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đứng tựa lan can đồng thau, khoanh tay nhìn thẳng vào đôi mắt đen nhánh của gã võ sĩ đại dương. |
| b04 | 00:18.6–00:25.4 (6.8s) | L291 | Nhưng điều tôi thắc mắc hơn là: tại sao anh biết chắc có người đang tiến tới cửa toa mình ngay cả khi đèn hành lang còn chưa bật sáng? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối giơ chiếc đèn pin nhỏ tắt ngóm để chứng minh màn đêm đặc quánh lúc mất điện, ánh mắt dò xét. |
| b05 | 00:25.4–00:33.0 (7.6s) | L292 | Ngài thám tử ơi, tôi chẳng cần mở đèn làm gì cho chói mắt! Trên mõm tôi lắp sẵn cả một dàn ra-đa điện từ nhạy hơn cả máy dò kim loại của cảnh sát đấy! |  | võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác chỉ vây vào hàng loạt lỗ chấm nhỏ li ti màu đen xung quanh phần mõm và hàm dưới đầy kiêu hãnh; KHÔNG có ngài Thám Tử trong cảnh này. |
| b06 | 00:33.0–00:39.4 (6.4s) | L293 | Mọi người thường nghĩ cá mập chỉ biết đánh hơi mùi máu từ xa. Thực chất vũ khí săn mồi đáng sợ nhất của tôi lại là điện trường sinh học! |  | Hình minh họa cận cảnh phần đầu võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác phát sáng mạng lưới các chấm cảm biến màu xanh ngọc xung quanh mõm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b07 | 00:39.4–00:45.6 (6.2s) | L294 | Khoa học gọi hệ thống chấm đen li ti chứa chất keo dẫn điện quanh mõm cá mập ấy là các ống Lorenzini! |  | Sơ đồ giải phẫu cổ điển ống Lorenzini phóng đại dưới kính lúp đồng thau gồm hàng trăm ống dẫn nhỏ nối tới dây thần kinh; KHÔNG có ngài Thám Tử trong cảnh này. |
| b08 | 00:45.6–00:51.8 (6.2s) | L295 | Ngay từ 5 1971, nhà khoa học Kalmijn đã thực hiện một thí nghiệm gây rúng động giới sinh vật học biển! | **NĂM 1971** · dò nhịp tim siêu nhỏ · L/340 · [0.5, 0.48] | Tranh minh họa thí nghiệm thập niên 1970: võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác bơi lướt qua lớp cát đáy biển tìm ra chính xác vị trí chú cá bơn trốn bên dưới; KHÔNG có ngài Thám Tử trong cảnh này. |
| b09 | 00:51.8–00:58.9 (7.1s) | L296 | Ông chôn giấu hoàn toàn những con cá bơn dưới lớp cát dày để chặn đứng tầm nhìn lẫn mùi hương, thậm chí bọc cả lớp màng cách ly hóa học! |  | Chú cá bơn nhỏ nằm vùi sâu dưới lớp cát trắng mịn, hoàn toàn vô hình và không tỏa ra bất kỳ mùi hương nào; KHÔNG có ngài Thám Tử trong cảnh này. |
| b10 | 00:58.9–01:07.8 (8.9s) | L297 | Ấy vậy mà cá mập vẫn lao thẳng xuống đớp chính xác vị trí con mồi chỉ nhờ cảm nhận điện trường cực nhỏ phát ra từ nhịp đập trái tim và cơ mang con cá ở ngưỡng 1 phần tỷ vôn! | **10^-9 VÔN** · cảm biến điện cực nhạy · R/360 · [0.52, 0.5] | Các vòng sóng điện từ phát ra từ nhịp tim chú cá dưới cát truyền thẳng vào hệ thống ống Lorenzini trên mõm võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác; KHÔNG có ngài Thám Tử trong cảnh này. |
| b11 | 01:07.8–01:15.2 (7.5s) | L298 | Nói cách khác, anh có thể nghe thấy từng nhịp tim đập thình thịch của bất kỳ kẻ nào đứng gần mình trong bóng tối mà chẳng cần nhìn thấy mặt! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối gật gù thán phục, tay ghi chú nhanh thông số vào sổ tay thám tử bìa da. |
| b12 | 01:15.2–01:23.9 (8.6s) | L299 | Thật đáng gờm! Nhưng khoan đã... nếu hệ thống cảm biến của anh siêu nhạy như thế, vậy trong 30 giây mất điện, anh có nghe thấy nhịp tim của tên trộm chạy ngang toa mình không? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bất ngờ xoay ngược mũi nhọn câu hỏi lại phía võ sĩ Cá Mập Trắng, khiến gã khựng lại đôi chút. |
| b13 | 01:23.9–01:30.8 (6.9s) | L300 | Ơ... lúc đó tôi đang mải run rẩy lo sợ tàu chạy qua vùng biển có 2 ả Cá Voi Sát Thủ nên tim tôi tự đập thình thịch át hết tín hiệu rồi! |  | võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác gãi đầu cười gượng, vây ngực khẽ chỉnh lại chiếc đai vô địch vàng cho bớt lúng túng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b14 | 01:30.8–01:37.4 (6.6s) | L301 | Hừm, lấy lý do tim đập nhanh để trốn tránh khai báo sao? Vậy còn chuyện hành trình bí mật hàng 5 của anh giữa vùng biển hoang vắng thì sao? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mở bản đồ hải trình Thái Bình Dương trên bàn đồng thau, khoanh tròn một vùng biển trống nằm giữa Hawaii và Bờ Tây nước Mỹ. |
| b15 | 01:37.4–01:43.8 (6.4s) | L302 | Năm 2010, công trình theo dõi vệ tinh của Jorgensen đã vén màn một bí mật kỳ lạ mang tên Quán Cà Phê Cá Mập Trắng! | **NĂM 2010** · hành trình 4.000km · L/340 · [0.5, 0.48] | Bản đồ hải trình cổ điển vẽ hàng trăm đường chấm vàng từ bờ biển Mỹ kéo dài bốn ngàn cây số ra vùng biển hoang giữa Thái Bình Dương; KHÔNG có ngài Thám Tử trong cảnh này. |
| b16 | 01:43.8–01:50.2 (6.4s) | L303 | Hàng trăm con Cá Mập Trắng bất ngờ rời bỏ vùng săn mồi béo bở ven bờ, bơi thẳng 4.000km ra vùng hoang mạc đại dương chẳng có mấy |  | Đàn võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác bơi thành từng nhóm hướng ra giữa đại dương xanh thẫm mênh mông có biểu tượng tách cà phê cổ điển; KHÔNG có ngài Thám Tử trong cảnh này. |
| b17 | 01:50.2–01:56.8 (6.6s) | L304 | thức ăn! Tại đó, chúng thực hiện những cú lặn sâu tới 900m xuống vùng nước lạnh tối om rồi lại ngoi lên theo chu kỳ suốt nhiều tháng liền! | **SÂU 900M** · lặn sâu biển khơi · R/360 · [0.52, 0.5] | Biểu đồ độ sâu hải dương với bóng võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác lặn thẳng xuống mốc chín trăm mét dưới làn nước xanh thẫm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b18 | 01:56.8–02:03.3 (6.5s) | L305 | Giới khoa học tới nay vẫn tranh luận xem đó là chuyến đi săn mực khổng lồ tầng sâu hay một buổi hẹn hò ghép đôi bí mật giữa lòng đại dương! |  | Hai chú võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác bơi song song dưới ánh trăng tròn giữa đại dương mênh mông đầy vẻ bí ẩn lãng mạn; KHÔNG có ngài Thám Tử trong cảnh này. |
| b19 | 02:03.3–02:11.2 (7.8s) | L306 | À, ra là đi hẹn hò bí mật ở quán cà phê giữa biển! Nhưng quay lại vụ án trên tàu: tại sao lúc anh bơi qua lại trong bể, tôi chẳng nghe thấy tiếng nước rẽ sóng ồn ào nào cả? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối ghé sát tai vào thành bể kính, kinh ngạc trước sự êm ái gần như tàng hình khi gã cá mập quẫy đuôi. |
| b20 | 02:11.2–02:17.2 (6.1s) | L307 | Đó là nhờ bộ đồ bơi công nghệ cao tự nhiên của tôi đấy ngài thám tử: hàng triệu chiếc vảy răng siêu nhỏ gọi là dermal denticles! |  | Cận cảnh làn da võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác phóng đại dưới kính lúp hiện lên hàng loạt vảy răng tí hon xếp khít nhau như ngói lợp nhà có rãnh dọc; KHÔNG có ngài Thám Tử trong cảnh này. |
| b21 | 02:17.2–02:23.4 (6.2s) | L308 | Bề mặt da cá mập không trơn nhẵn như cá thường mà phủ kín những rãnh siêu nhỏ giúp triệt tiêu dòng nước xoáy gây lực cản và tiếng ồn! |  | Luồng nước xanh lam lướt êm mượt mà qua bề mặt vảy răng võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác, không hề tạo ra bọt khí hay tiếng động; KHÔNG có ngài Thám Tử trong cảnh này. |
| b22 | 02:23.4–02:30.0 (6.6s) | L309 | Thậm chí các hãng đồ bơi Olympic và thiết kế vỏ tàu ngầm hiện đại của con người cũng phải sao chép cấu trúc vảy da cá mập để tăng tốc tối đa! |  | Hình ảnh chiếc tàu ngầm cổ điển lướt êm trong nước bên cạnh bản vẽ vảy da cá mập mạ vàng Art Deco; KHÔNG có ngài Thám Tử trong cảnh này. |
| b23 | 02:30.0–02:37.2 (7.2s) | L310 | Chưa hết đâu, tôi còn nghe nói anh có cơ chế sưởi ấm riêng biệt cho đôi mắt và bộ não để nhìn rõ trong làn nước sâu lạnh giá 900m kia! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối soi kính lúp vào đôi mắt đen bóng của võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác, chỉ lên mạng lưới mạch nước màu ấm áp bao quanh hốc mắt. |
| b24 | 02:37.2–02:43.8 (6.7s) | L311 | Đúng thế! Mạng lưới trao đổi nhiệt chuyên dụng giữ cho võng mạc mắt và não bộ luôn ấm áp, giúp tôi phản xạ nhanh gấp nhiều lần trong nước lạnh! |  | Sơ đồ giải phẫu đầu võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác với các vòng nhiệt màu cam sưởi ấm trực tiếp đôi mắt và não bộ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b25 | 02:43.8–02:51.7 (7.8s) | L312 | Và nếu lỡ có cắn nhầm vật lạ như tấm ván lướt sóng, chúng tôi thường chỉ dùng cú cắn thăm dò nhẹ nhàng chứ chẳng bao giờ tung lực săn mồi thật sự! |  | võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác khẽ lắc đầu mỉm cười, gõ nhẹ vây vào thành bể chứng minh mình vô hại với con người; KHÔNG có ngài Thám Tử trong cảnh này. |
| b26 | 02:51.7–02:59.5 (7.8s) | L313 | Thám tử thấy chưa! Tôi vừa bơi êm, vừa có ra-đa điện từ, nhưng đáng tiếc là bể kính toa 8 cũng có song sắt ngăn cách hoàn toàn với toa trung tâm! |  | võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác vỗ vây cười lớn, chỉ tay lên nắp lưới thép khóa kín bằng ổ khóa đồng thau to tướng trên đỉnh bể; KHÔNG có ngài Thám Tử trong cảnh này. |
| b27 | 02:59.5–03:08.7 (9.3s) | L314 | Đúng thế, anh có động cơ chạy trốn khỏi Cá Voi Sát Thủ thật, nhưng lại không có cơ hội rời khỏi bể nước. Tuy nhiên, lúc đèn tắt, hệ thống cảm biến điện của anh hẳn đã bắt được chuyển động trên trần toa! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối ngẩng phắt đầu nhìn lên trần toa tàu bằng gỗ sồi, nơi chạy dọc những thanh đồng thau thông gió nối thông các khoang! |
| b28 | 03:08.7–03:17.2 (8.5s) | L315 | Trong Toa Đấu Trường Kính ồn ào tiếng sóng, Thám Tử Cáo Đỏ lại chuyển hướng suy luận sang bầu trời cao nơi nữ phi công Đại Bàng Harpy đang chễm chệ trên xà gỗ. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối ngước nhìn lên thanh xà đồng thau trên cao, nơi ánh đèn chiếu sáng đôi mắt sắc bén. |
| b29 | 03:17.2–03:25.8 (8.6s) | L316 | Trong tự nhiên, Đại Bàng Harpy thường tái sử dụng chiếc tổ khổng lồ trên ngọn cây cao suốt nhiều 5 liền, liên tục gia cố bằng cành cây tươi để xua ký sinh trùng. |  | Minh họa tổ đại bàng khổng lồ trên tán cây rừng mưa Amazon với những cành lá xanh tươi đan xen chắc chắn; KHÔNG có ngài Thám Tử trong cảnh này. |
| b30 | 03:25.8–03:33.5 (7.7s) | L317 | Đáng nói hơn, dù đã lớn gần bằng bố mẹ, chim non Harpy vẫn nổi tiếng là đứa con bám mẹ nhất nhì rừng rậm khi tiếp tục xin ăn thêm suốt hơn 2 5 trời! |  | Hình vẽ hài hước một chú chim non to xác đội mũ phi công nhõng nhẽo đòi cá từ phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm đang thở dài ngao ngán. |
| b31 | 03:33.5–03:40.4 (6.9s) | L318 | Chính vì phải nuôi con lâu như vậy nên cặp bố mẹ Harpy chỉ đẻ một lứa duy nhất mỗi 2 đến 3 5, dồn toàn bộ kỹ năng săn mồi tinh nhuệ cho hậu duệ. |  | Biểu đồ thời gian vòng đời đơn giản bằng đường nét Art Deco vàng kim trên nền xanh rừng thẫm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b32 | 03:40.4–03:48.6 (8.1s) | L319 | Ngài Thám Tử mỉm cười ghi chú: một người mẹ kiên nhẫn và quan sát tinh tường từ trên cao chắc chắn đã nhìn thấy bóng dáng kẻ nào đó lướt qua nóc toa tàu đêm qua! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chạm nhẹ vành mũ phớt, ánh mắt đầy ẩn ý hướng về phía ô cửa kính tròn trên trần toa. |
| b33 | 03:48.6–03:54.4 (5.8s) | L320 | Trên trần toa trung tâm có cửa thông gió nhỏ vừa đúng sải cánh hoặc thân hình của những vị khách biết bay và biết leo trèo! |  | Ô cửa thông gió lưới đồng thau trên trần toa tàu hơi hé mở, một chiếc lông vũ xám nhỏ xíu vương lại trên mép khung; KHÔNG có ngài Thám Tử trong cảnh này. |
| b34 | 03:54.4–04:00.6 (6.2s) | L321 | Phi công Đại Bàng Harpy ở Toa Số Chín sắp phải đối mặt với bài thẩm vấn gắt gao nhất về chiếc lông vũ rơi tại hiện trường! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cầm chiếc lông vũ xám bằng nhíp đồng thau, bước dứt khoát về phía Toa Đài Quan Sát Trên Cao! |

### scene10 · CƠ NGỰC 30% & THỊ LỰC GẤP 8 LẦN · 251.6s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:07.0 (7.0s) | L322 | Toa Số Chín là đài quan sát mái vòm kính cao vút như một tán rừng mưa nhiệt đới thu nhỏ lơ lửng trên nóc đoàn tàu tốc hành. |  | Toàn cảnh Toa Đài Quan Sát mái vòm kính Art Deco ngập tràn cành cây gỗ lớn và ánh trăng xanh rọi xuống; KHÔNG có ngài Thám Tử trong cảnh này. |
| b02 | 00:07.0–00:13.2 (6.2s) | L323 | Trên thanh đồng thau cao sát vòm kính, Phi công Đại Bàng Harpy khoanh cánh đậu uy nghi, cặp kính bay đồng thau ánh lên vẻ kiêu hãnh. |  | phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm đội mũ da phi công nhìn xuống lạnh lùng, móng vuốt sắc bén bám chặt lấy thanh đồng thau sáng bóng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b03 | 00:13.2–00:19.5 (6.3s) | L324 | Chào ngài phi công bầu trời. Tôi vừa tìm thấy một chiếc lông vũ xám vướng ngay trên cửa thông gió trần toa trung tâm! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối giơ chiếc lông vũ xám trong ống thủy tinh lên trước mặt phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm, ánh mắt sắc lạnh như tia X. |
| b04 | 00:19.5–00:27.6 (8.1s) | L325 | Đừng nói với tôi là toa tàu chật hẹp nên ngài phi công không thể cất cánh bay thẳng đứng lên đường ống thông gió lúc tàu tắt đèn nhé! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối khoanh tay nhìn thẳng lên chiếc mũ da phi công, giọng nói trầm đanh thép đầy chất vấn. |
| b05 | 00:27.6–00:34.9 (7.3s) | L326 | Thám tử tinh mắt đấy, chiếc lông vũ đó đúng là của tôi rụng ra... nhưng không phải tôi trộm ngọc! Đó là lông thay theo chu kỳ tự nhiên thôi mà! |  | phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm gật đầu thừa nhận nhẹ nhàng rồi duỗi nhẹ đôi cánh xám để lộ hai hàng lông mọc so le đều đặn; KHÔNG có ngài Thám Tử trong cảnh này. |
| b06 | 00:34.9–00:41.5 (6.6s) | L327 | Với lại, ngài đừng đánh giá thấp khả năng bay thẳng đứng của tôi trong không gian chật hẹp nhé. Động cơ cất cánh của tôi cực kỳ khủng khiếp đấy! |  | phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm ưỡn phần ngực vạm vỡ đầy cơ bắp, kính phi công phản chiếu ánh đèn chùm vàng rực; KHÔNG có ngài Thám Tử trong cảnh này. |
| b07 | 00:41.5–00:50.1 (8.6s) | L328 | Công trình nghiên cứu 5 2002 của Touchton chứng minh rằng cơ ngực của Đại Bàng Harpy chiếm tới 30% toàn bộ trọng lượng cơ thể! | **30% NGỰC** · cất cánh thẳng đứng · L/340 · [0.5, 0.48] | Bản vẽ giải phẫu tỷ lệ cơ ngực khổng lồ màu đỏ hổ phách chiếm gần một phần ba thân phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b08 | 00:50.1–00:58.6 (8.5s) | L329 | Nhờ bộ cơ ngực siêu khỏe ấy, Harpy có thể tạo ra lực nâng tức thời để cất cánh thẳng đứng từ mặt đất bay vọt xuyên qua tán rừng rậm mà không cần đường băng chạy đà! |  | phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm vỗ mạnh một nhịp cánh bay vút thẳng đứng từ dưới sàn gỗ lên tận đỉnh vòm kính toa tàu như trực thăng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b09 | 00:58.6–01:06.3 (7.7s) | L330 | Thú vị hơn nữa, nghiên cứu 5 2010 2 của Muñiz-López phát hiện chu kỳ thay lông của Harpy kéo dài gần 2 5 liền! | **2 NĂM** · thay lông vẫn săn giỏi · R/360 · [0.52, 0.5] | Biểu đồ tuần tự thay từng chiếc lông cánh đối xứng của phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm qua hai mươi bốn tháng không bị trống cánh; KHÔNG có ngài Thám Tử trong cảnh này. |
| b10 | 01:06.3–01:13.2 (6.9s) | L331 | Lông cánh của chúng rụng từng cặp đối xứng rất chậm rãi suốt 2 5 để giữ cân bằng khí động học tuyệt đối, không bao giờ mất khả năng săn |  | Một chiếc lông vũ xám rơi nhẹ nhàng xuống nền gỗ gụ, bên cạnh chiếc lông mới mọc lên óng mượt; KHÔNG có ngài Thám Tử trong cảnh này. |
| b11 | 01:13.2–01:20.2 (7.0s) | L332 | mồi! Và sau khi ra ràng, chim non vẫn ở lại quanh tổ nhận thức ăn từ bố mẹ suốt hơn 10 tháng trời ngay cả khi đã mọc đủ lông bay! |  | Hình ảnh phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm bố mẹ mớm mồi chu đáo cho chú chim non lớn bổng trên cành cây cao; KHÔNG có ngài Thám Tử trong cảnh này. |
| b12 | 01:20.2–01:27.8 (7.6s) | L333 | Ngài bay giỏi như vậy, lại có đôi mắt nhìn xuyên kẽ lá... Vậy chắc chắn từ trên đài quan sát này, ngài đã nhìn thấy kẻ nào lẻn vào toa trung tâm lúc đèn sắp tắt! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bước lên bục gỗ quan sát, giơ kính lúp đối chiếu hướng nhìn từ cửa sổ Toa Chín xuống hành lang. |
| b13 | 01:27.8–01:34.2 (6.4s) | L334 | Quả thực đôi mắt của tôi giống như ống nhòm quân sự bậc nhất thế giới vậy thám tử ạ! Thị lực của đại bàng Harpy sắc bén gấp 8 lần mắt người! | **GẤP 8 LẦN** · nhìn rõ 2cm cách 200m · L/340 · [0.5, 0.48] | Sơ đồ tia nhìn sắc nét từ mắt phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm phóng thẳng qua vòm kính nhìn rõ một vật nhỏ bé hai xăng-ti-mét ở cách hai trăm mét; KHÔNG có ngài Thám Tử trong cảnh này. |
| b14 | 01:34.2–01:41.5 (7.3s) | L335 | Tôi có thể nhìn rõ từng cử động của một vật nhỏ chỉ 2cm từ khoảng cách 200m! Nhưng lúc tàu chui vào đường hầm, trần toa tối đen như mực! |  | phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm kéo nhẹ chiếc kính phi công xuống che mắt, tỏ ý rằng bóng tối đường hầm hoàn toàn vô hiệu hóa tầm nhìn ban ngày; KHÔNG có ngài Thám Tử trong cảnh này. |
| b15 | 01:41.5–01:48.6 (7.1s) | L336 | Chưa hết đâu, tôi còn thấy một chi tiết cực hay ở bộ móng vuốt của ngài: ngay cả khi ngủ say trên cành cây, ngón chân ngài vẫn không bao giờ buông lỏng! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối dùng đầu tẩu gỗ chỉ vào khớp cổ chân rắn chắc của ngài phi công đang bám trên thanh đồng thau. |
| b16 | 01:48.6–01:56.0 (7.4s) | L337 | Đó là cơ chế gân khóa tự động đấy thám tử! Trọng lượng cơ thể đè xuống làm sợi gân kéo căng, tự động khóa chặt các ngón vuốt quanh cành cây suốt đêm! |  | Bản vẽ cơ khí Art Deco minh họa hệ thống gân khóa bánh cóc (ratchet tendon) trong chân phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm tự động siết chặt; KHÔNG có ngài Thám Tử trong cảnh này. |
| b17 | 01:56.0–02:01.3 (5.4s) | L338 | Nhờ vậy tôi có thể đứng ngủ thẳng giấc trên cành cây cao chót vót giữa cơn bão mà chẳng tốn một giọt sức lực nào để |  | phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm khoanh cánh nhắm mắt bình thản đứng vững như bàn thạch trên thanh đồng lắc lư theo nhịp tàu chạy; KHÔNG có ngài Thám Tử trong cảnh này. |
| b18 | 02:01.3–02:10.4 (9.0s) | L339 | bám! Và về đời sống gia đình, cặp đôi đại bàng Harpy chúng tôi cực kỳ chung thủy một vợ một chồng suốt đời, cùng nhau tu sửa một chiếc tổ duy nhất suốt hàng chục 5! |  | Đôi phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm đứng cạnh nhau trang trọng bên chiếc tổ khổng lồ bện từ hàng trăm cành cây trên tán rừng cổ thụ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b19 | 02:10.4–02:16.2 (5.8s) | L340 | Vậy thì ngài phi công hoàn toàn đứng yên tại chỗ suốt cơn mất điện sao? Thế còn chiếc lông vũ rơi trên cửa thông gió? |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng giơ đèn lồng rọi lên ô cửa thông gió nối giữa Toa Chín và Toa Trung Tâm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b20 | 02:16.2–02:24.8 (8.6s) | L341 | Chiếc lông vũ đó đã rơi từ chiều lúc tôi kiểm tra hệ thống điều hòa không khí giúp trưởng tàu thôi! Nếu tôi bay trong ống thông gió chật hẹp đó thì cánh tôi kẹt cứng từ lâu rồi! |  | phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm sải đôi cánh rộng tới hai mét chạm kín hai bên vách kính toa tàu để chứng minh mình không thể chui vừa ống gió hẹp; KHÔNG có ngài Thám Tử trong cảnh này. |
| b21 | 02:24.8–02:32.7 (7.9s) | L342 | Vừa bước qua cửa toa, Thám Tử Cáo Đỏ nhận ra nhiệt độ trong Vườn Kính bỗng tăng nhẹ bởi công tử Tắc Kè Hoa vừa đổi màu da sang tông xanh ngọc mát mẻ. |  | công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu đứng thảnh thơi trên cành cây thủy sinh trong Vườn Kính, màu da ánh lên sắc xanh ngọc bích sang trọng. |
| b22 | 02:32.7–02:39.9 (7.2s) | L343 | Các nghiên cứu sinh học hiện đại chỉ ra rằng ngoài khả năng ngụy trang, lớp da tắc kè hoa còn phản xạ mạnh tia cận hồng ngoại giúp giảm hấp thụ nhiệt mặt trời. |  | Sơ đồ tia sáng mặt trời phản xạ ngược lại từ cấu trúc tinh thể nano trên lớp da xanh của tắc kè hoa; KHÔNG có ngài Thám Tử trong cảnh này. |
| b23 | 02:39.9–02:46.7 (6.8s) | L344 | Chưa hết, đôi mắt tháp pháo độc nhất vô nhị của chúng còn sử dụng thấu kính phân kỳ đặc biệt để đo chính xác khoảng cách tới con mồi chỉ bằng một mắt! |  | Hình minh họa mặt cắt nhãn cầu tắc kè hoa với tia lấy nét hình học vàng kim đo khoảng cách tới chú dế nhỏ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b24 | 02:46.7–02:53.6 (6.9s) | L345 | Nhờ trí nhớ không gian sắc sảo, Tắc Kè Hoa nhớ chính xác từng nhánh cây và vị trí lá rậm trong khu vườn rộng lớn để di chuyển êm ru giữa màn đêm. |  | công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu khẽ xoay một mắt nhìn thẳng vào ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối, mắt còn lại vẫn lơ đãng quan sát chiếc lá dương xỉ bên cạnh. |
| b25 | 02:53.6–03:01.6 (8.0s) | L346 | Thế nhưng công tử sành điệu vừa nghe bị nghi ngờ chui ống gió liền giãy nảy lên, khẳng định bộ vest lụa mới may của mình tuyệt đối không bao giờ chịu dính bụi! |  | công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu vuốt phẳng vạt áo lụa xanh ngọc, hất cằm đầy kiêu hãnh khiến chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng đứng sau khẽ bật cười. |
| b26 | 03:01.6–03:09.5 (7.9s) | L347 | Ngài Thám Tử bật đèn pin tia cực tím rọi lướt qua đôi găng tay của công tử, nhưng kỳ lạ thay lại chẳng tìm thấy bất kỳ dấu vết dầu mỡ nào của đường ống gió! |  | Tia sáng tím từ đèn pin của ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối quét qua đôi tay sạch bong của công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu, không một hạt bụi phát sáng nào hiện ra. |
| b27 | 03:09.5–03:17.9 (8.5s) | L348 | Bù lại, ánh sáng tím lại làm lộ ra một đặc điểm sinh học cực kỳ thú vị: dưới tia cực tím, các hoa văn xương trên đầu tắc kè hoa phát sáng rực màu xanh lam huyền ảo. |  | Cận cảnh chiếc đầu tắc kè hoa phát sáng họa tiết xương huỳnh quang xanh dương dưới ánh đèn tia cực tím; KHÔNG có ngài Thám Tử trong cảnh này. |
| b28 | 03:17.9–03:24.1 (6.2s) | L349 | Các nhà khoa học tin rằng tín hiệu phát sáng bí mật này giúp chúng nhận diện đồng loại và đánh giá sức khỏe bạn đời giữa tán rừng nhiệt đới rậm rạp. |  | Hai chú tắc kè hoa đậu trên cành cây tối màu, trao đổi tín hiệu phát sáng lấp lánh trên mào đầu; KHÔNG có ngài Thám Tử trong cảnh này. |
| b29 | 03:24.1–03:31.8 (7.7s) | L350 | Công tử Tắc Kè Hoa khoái chí cười tít mắt, bảo rằng đây chính là trang sức dạ hội tự nhiên giúp anh ta tỏa sáng trong mọi bữa tiệc đêm không cần đèn chùm! |  | công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu xoay người tạo dáng lịch lãm dưới ánh đèn tím khiến chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng phải vỗ tay tán thưởng. |
| b30 | 03:31.8–03:39.4 (7.6s) | L351 | Thế nhưng nếu đôi tay công tử hoàn toàn sạch sẽ không dính bụi ống gió, vậy rốt cuộc ai mới là người đã leo lên trần toa tàu và để lại chiếc lông vũ xám kia? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối tắt đèn pin tia cực tím, nheo mắt nhìn ra hành lang tối dẫn tới toa cuối cùng của đoàn tàu. |
| b31 | 03:39.4–03:47.8 (8.3s) | L352 | Khoan đã! Thám Tử Cáo Đỏ chợt nhớ ra chiếc tổ khổng lồ của Đại Bàng Harpy rộng tới gần 2 mét ngoài rừng Amazon thường được lót thêm lá xanh tươi mỗi tuần. |  | Hình minh họa chiếc tổ đại bàng rộng lớn trên tán cây cao với những cành lá xanh rì nổi bật giữa rừng thẫm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b32 | 03:47.8–03:55.6 (7.8s) | L353 | Chính tập tính giữ vệ sinh tổ cực kỳ kỹ lưỡng ấy chứng tỏ nữ phi công Harpy rất ghét bụi bẩn và tuyệt đối không bao giờ chui vào ống gió đầy dầu mỡ! |  | phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm đứng ở khung cửa nối toa, phủi nhẹ đôi găng tay da phi công với ánh mắt kiêu hãnh đầy tự tin. |
| b33 | 03:55.6–04:04.0 (8.4s) | L354 | Đúng là một chứng cứ vật lý thuyết phục! Sải cánh 2 mét không thể xoay xở trong ống gió nhỏ được. Nhưng có một người bạn cùng ở khu rừng nhiệt đới lại chui vừa khít đấy! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối gật đầu xác nhận rồi xoay người nhìn về phía cánh cửa kính xanh biếc của Toa Số Mười: Vườn Kính Tắc Kè Hoa! |
| b34 | 04:04.0–04:11.6 (7.6s) | L355 | Bậc thầy leo trèo có đuôi làm chi thứ 5 và đầu phát sáng tia cực tím... Hãy xem công tử Tắc Kè Hoa giải thích thế nào về những vết bám trên ống thông gió! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối rút chiếc đèn pin tia cực tím nhỏ trong túi áo dạ ra, bước nhanh sang khoang Vườn Kính kế bên! |

### scene11 · CHÂN KÌM 2-3 & PHÁT SÁNG TIA CỰC TÍM · 240.8s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:06.3 (6.3s) | L356 | Toa Số Mười được trang trí như một nhà kính thực vật học Art Deco lộng lẫy với hàng trăm nhành cây xanh mướt và ánh đèn pha lê dịu |  | Toàn cảnh Toa Vườn Kính Art Deco lung linh bảy sắc cầu vồng qua những tấm kính màu, công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu bám chặt cành cây; KHÔNG có ngài Thám Tử trong cảnh này. |
| b02 | 00:06.3–00:13.1 (6.9s) | L357 | nhẹ. Công tử Tắc Kè Hoa thắt cà vạt đen công sở ngay ngắn, đang cố nép mình vào tán lá xanh, 2 mắt tháp pháo đảo tròn lo lắng nhìn cửa toa bật |  | công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu chuyển màu da xanh lục hòa lẫn vào tán lá, nhưng chiếc cà vạt đen lại lộ rõ mồn một giữa lùm cây; KHÔNG có ngài Thám Tử trong cảnh này. |
| b03 | 00:13.1–00:20.6 (7.4s) | L358 | mở. Thôi nào công tử, đừng giả vờ làm chiếc lá nữa, chiếc cà vạt đen kia tố cáo cậu rồi! Tôi cần hỏi cậu về những vết trượt nhỏ trên ống thông gió đồng thau! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bước tới dưới tán cây, chỉ kính lúp thẳng lên vị trí chú tắc kè hoa đang bám lơ lửng. |
| b04 | 00:20.6–00:27.8 (7.2s) | L359 | Trần toa thông gió bằng đồng rất trơn và hẹp. Chỉ có một bậc thầy leo trèo kích thước gọn nhẹ như cậu mới bám dính lên đó được trong bóng tối! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nhướng mày hỏi bằng giọng trầm ấm nhưng sắc bén, khiến chú tắc kè lập tức đổi sang màu vàng chanh! |
| b05 | 00:27.8–00:35.5 (7.8s) | L360 | Ái chà! Bị nhìn thấu rồi sao... à không! Ý tôi là... đúng là tôi leo trèo giỏi thật, nhưng tôi chỉ leo lên đó hít thở không khí cho đỡ ngột ngạt thôi mà! |  | công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu giật bắn người rung lắc chiếc cà vạt đen, vội vàng xua hai bàn tay nhỏ nhắn đầy phân trần; KHÔNG có ngài Thám Tử trong cảnh này. |
| b06 | 00:35.5–00:42.6 (7.1s) | L361 | Ngài thám tử nhìn bàn tay tôi đi! Làm sao tôi cầm nổi hộp đựng Viên Ngọc Tiến Hóa nặng trịch khi mà tay chân tôi được thiết kế chỉ để kẹp chặt cành cây? |  | công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu giơ cả hai bàn chân trước và sau ra trước mặt thám tử để chứng minh mình vô tội; KHÔNG có ngài Thám Tử trong cảnh này. |
| b07 | 00:42.6–00:49.1 (6.5s) | L362 | Khoa học 5 2013 của Herrel mô tả bàn chân kìm đối xứng zygodactyl của tắc kè hoa như một kiệt tác cơ khí hoàn hảo! |  | Cận cảnh bàn chân trước và sau của công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu nắm chặt lấy thanh đồng tròn như hai gọng kìm thợ mộc; KHÔNG có ngài Thám Tử trong cảnh này. |
| b08 | 00:49.1–00:55.9 (6.8s) | L363 | Ở 2 chân trước, 2 ngón hướng ra ngoài và 3 ngón hướng vào trong; còn ở 2 chân sau thì ngược lại, 3 ngón ngoài kẹp 2 ngón trong! | **KÌM 2-3** · khóa chặt mọi cành cây · L/340 · [0.5, 0.48] | Sơ đồ giải phẫu đối xứng hai ngón và ba ngón kẹp chặt quanh cành cây của công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu cực kỳ chắc chắn; KHÔNG có ngài Thám Tử trong cảnh này. |
| b09 | 00:55.9–01:02.7 (6.9s) | L364 | Chưa hết, chiếc đuôi dài cuộn tròn còn đóng vai trò như chi thứ 5 hoàn chỉnh có khả năng chịu trọn trọng lượng cơ thể khi vươn người qua khoảng trống! | **CHI THỨ 5** · đuôi giữ thăng bằng · R/360 · [0.52, 0.5] | công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu buông cả bốn chân ra chỉ dùng chiếc đuôi xoắn ốc treo ngược thân mình lơ lửng dưới thanh đồng thau; KHÔNG có ngài Thám Tử trong cảnh này. |
| b10 | 01:02.7–01:10.1 (7.4s) | L365 | Chân kìm khóa chặt, đuôi làm chi thứ 5... Nhưng có một bí mật về công tử Tắc Kè Hoa mà ngay cả trong bóng tối hoàn toàn cũng khiến hắn bị phát hiện! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mỉm cười bí ẩn, rút từ trong túi áo dạ ra một chiếc đèn pin nhỏ phát ánh sáng tím kỳ lạ! |
| b11 | 01:10.1–01:15.2 (5.1s) | L366 | Quý vị hãy xem điều kỳ diệu gì xảy ra khi tôi chiếu tia cực tím lên đỉnh đầu công tử Tắc Kè Hoa nhé! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bấm công tắc bật luồng sáng tia cực tím chiếu thẳng lên hộp sọ của công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu trong góc tối! |
| b12 | 01:15.2–01:22.0 (6.7s) | L367 | Vụt! Toàn bộ các gờ xương trên sống mũi, đỉnh đầu và quanh hốc mắt của công tử Tắc Kè Hoa bỗng phát sáng huỳnh quang xanh lam rực rỡ như đèn neon! |  | Đầu của công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu phát sáng rực rỡ các đường viền hoa văn xanh lam neon tuyệt đẹp dưới ánh đèn cực tím; KHÔNG có ngài Thám Tử trong cảnh này. |
| b13 | 01:22.0–01:30.5 (8.5s) | L368 | Phát hiện gây chấn động 5 2018 của Prötzel trên tạp chí khoa học tự nhiên chứng minh gờ xương đầu tắc kè hoa phát huỳnh quang sinh học! | **NĂM 2018** · xương đầu phát sáng UV · L/340 · [0.5, 0.5] | Tranh minh họa khoa học gờ xương sọ công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu phát tia sáng huỳnh quang xanh lam dưới đèn UV cổ điển; KHÔNG có ngài Thám Tử trong cảnh này. |
| b14 | 01:30.5–01:39.1 (8.7s) | L369 | Lớp vảy mỏng trong suốt phủ trên các u xương hộp sọ hoạt động như cửa sổ cho tia cực tím đi qua, kích thích xương phát ra ánh sáng xanh lam giao tiếp bí mật trong rừng! |  | Hai chú công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu nhìn nhau phát sáng những chấm huỳnh quang xanh lam lấp lánh giữa tán rừng tối; KHÔNG có ngài Thám Tử trong cảnh này. |
| b15 | 01:39.1–01:47.0 (7.9s) | L370 | Chưa dừng lại ở đó, công tử Tắc Kè Hoa còn sở hữu thêm tầng tế bào sắc tố iridophore nằm sâu bên dưới da chuyên dùng để phản xạ lại tia hồng ngoại mặt |  | Lát cắt phóng đại làn da công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu cho thấy tầng tinh thể sâu phản xạ các mũi tên nhiệt hồng ngoại màu đỏ bật ngược trở ra; KHÔNG có ngài Thám Tử trong cảnh này. |
| b16 | 01:47.0–01:55.6 (8.6s) | L371 | trời! Và mỗi buổi sáng sớm lạnh giá trên tàu, cậu ta lại tự động chuyển da sang màu đen thẫm để hấp thụ tối đa hơi ấm trước khi bắt đầu ngày mới! |  | công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu chuyển sang màu xám đen đứng sưởi ấm dưới bóng đèn vàng trong toa vườn kính, đồng hồ nhiệt kế tăng dần; KHÔNG có ngài Thám Tử trong cảnh này. |
| b17 | 01:55.6–02:05.1 (9.5s) | L372 | Và đó cũng là lý do công tử Tắc Kè Hoa có chứng cứ ngoại phạm! Nếu cậu ta chui vào ống thông gió tối om, ánh sáng tia cực tím từ đèn khử trùng hành lang sẽ làm đầu cậu ta sáng rực như bóng đèn rồi! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối tắt đèn UV rồi vỗ nhẹ vai công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu đang thở phào nhẹ nhõm chuyển lại màu xanh lá êm dịu. |
| b18 | 02:05.1–02:12.1 (7.0s) | L373 | Thêm nữa, với thói quen ghi nhớ bản đồ vị trí từng cành cây quen thuộc, cậu ta chẳng bao giờ chịu rời khỏi vườn kính an toàn của mình lúc nửa đêm đâu! |  | công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu gật đầu liên tục, ôm chặt nhành cây xanh như ôm phao cứu sinh đầy nhẹ nhõm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b19 | 02:12.1–02:18.9 (6.8s) | L374 | Vậy là 9 trên 10 hành khách đều có lý do hợp lý rồi sao thám tử?! Chỉ còn duy nhất Bà Trùm Linh Cẩu Đốm ở Toa Số 11 thôi! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng lật vội cuốn sổ đếm tên nghi phạm, cánh rung lên bần bật vì hồi hộp; KHÔNG có ngài Thám Tử trong cảnh này. |
| b20 | 02:18.9–02:25.7 (6.7s) | L375 | Sau khi rời Vườn Kính, Thám Tử Cáo Đỏ bước vào Toa Thảo Nguyên nơi bà trùm Linh Cẩu Đốm đang ngồi ung dung nhâm nhi món sườn hầm xương cứng. |  | bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực ngồi vắt chân trên ghế nhung đỏ của Toa Thảo Nguyên, chiếc trâm cài vàng lấp lánh trên ve áo choàng lông. |
| b21 | 02:25.7–02:32.6 (7.0s) | L376 | Trong thế giới hoang dã, linh cẩu đốm nổi tiếng với sức bền chạy đường dài đáng nể, có thể duy trì tốc độ 40 cây số một giờ suốt nhiều dặm liền. |  | Minh họa đàn linh cẩu chạy bền bỉ qua vùng thảo nguyên vàng rực dưới ánh hoàng hôn châu Phi cổ điển; KHÔNG có ngài Thám Tử trong cảnh này. |
| b22 | 02:32.6–02:39.6 (7.0s) | L377 | Điểm kỳ dị hơn nữa nằm ở hệ tiêu hóa siêu hạng: chúng nghiền nát xương động vật giàu canxi rồi thải ra phân trắng tinh như phấn viết bảng! |  | Cận cảnh mẫu xương trắng và sơ đồ dạ dày axit mạnh mẽ được vẽ bằng đường nét Art Deco vàng kim; KHÔNG có ngài Thám Tử trong cảnh này. |
| b23 | 02:39.6–02:46.9 (7.3s) | L378 | Không chỉ săn mồi giỏi, bầy linh cẩu còn tổ chức tuần tra ranh giới lãnh thổ rất bài bản và giao tiếp bằng hơn 10 kiểu tiếng kêu khác nhau tùy thứ bậc. |  | bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực gõ nhẹ chiếc gậy ba toong đầu sư tử xuống sàn gỗ, ra hiệu cho bản đồ ranh giới thảo nguyên hiện ra sau lưng. |
| b24 | 02:46.9–02:54.8 (7.8s) | L379 | Bà trùm cười khà khà khẳng định nếu mình muốn lấy chiếc đồng hồ vàng, bà sẽ đi thẳng vào cửa chính chứ chẳng thèm chui rúc ống thông gió làm gì cho bẩn áo! |  | bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực ngửa cổ cười sảng khoái đầy quyền lực, làm ngài chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng vội lùi lại một bước chỉnh ngay cà vạt. |
| b25 | 02:54.8–03:01.7 (6.9s) | L380 | Nghe câu nói ấy kết hợp với vệt phấn trắng kỳ lạ ở đầu toa 6, ánh mắt của Thám Tử Cáo Đỏ chợt lóe sáng một tia suy đoán cực kỳ táo bạo! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối khựng lại, đôi tai cáo dựng đứng lên khi liên kết vệt bột trắng ban nãy với chi tiết vừa nghe từ bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực. |
| b26 | 03:01.7–03:09.4 (7.7s) | L381 | Xét về cấu trúc xã hội, bầy linh cẩu đốm tuân theo chế độ mẫu hệ tuyệt đối, nơi ngay cả con cái non tuổi nhất vẫn có địa vị cao hơn con đực trưởng thành. |  | Bức tranh Art Deco mô tả nữ hoàng linh cẩu ngồi trên ngai đá cao giữa thảo nguyên, phía dưới là cả đàn cúi chào; KHÔNG có ngài Thám Tử trong cảnh này. |
| b27 | 03:09.4–03:16.8 (7.4s) | L382 | Điều đáng kinh ngạc là não bộ vùng thùy trán của linh cẩu đốm phát triển rất mạnh, giúp chúng giải quyết các bài toán hợp tác nhóm phức tạp ngang ngửa loài linh trưởng! |  | Sơ đồ hộp sọ linh cẩu ánh vàng với phần thùy trán phát sáng rực rỡ kết nối các đường mạng lưới tư duy; KHÔNG có ngài Thám Tử trong cảnh này. |
| b28 | 03:16.8–03:24.7 (7.9s) | L383 | Thảo nào bà trùm trên tàu luôn giữ phong thái điềm tĩnh như đang điều hành cả một tập đoàn lớn, chẳng hề nao núng trước ánh mắt soi xét của thám tử lừng danh. |  | bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực nhấp ngụm trà hoa cúc thanh tao, khẽ liếc nhìn ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bằng nụ cười nửa miệng đầy tự tin. |
| b29 | 03:24.7–03:32.9 (8.1s) | L384 | Nhưng chính trí thông minh vượt trội ấy lại là lý do khiến bà trùm có thể tính toán chuẩn xác từng phút một để phối hợp nhịp nhàng trong vụ mất tích bí ẩn đêm nay! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối rút chiếc đồng hồ bỏ túi bằng bạc ra đối chiếu kim phút, khuôn mặt thoáng hiện nụ cười hiểu chuyện. |
| b30 | 03:32.9–03:40.3 (7.5s) | L385 | Không chỉ có trí óc sắc bén, hàm răng và cơ nhai khổng lồ của Linh Cẩu Đốm tạo ra lực cắn ngang ngửa gấu nâu, nghiền vụn cả xương đùi linh dương cứng nhất. |  | Hình minh họa cắt lớp hàm răng chắc khỏe của linh cẩu với các đường nét lực cắn vàng kim sắc lẹm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b31 | 03:40.3–03:47.0 (6.7s) | L386 | Ấy thế mà khi ở gần đàn con nhỏ, bà mẹ linh cẩu lại cực kỳ dịu dàng, chăm chút từng miếng ăn và bảo vệ con trước cả sư tử đầu đàn hung dữ! |  | bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực khẽ vuốt chiếc trâm cài vàng hình sư tử trên ngực áo, ánh mắt chợt dịu lại đầy tình cảm. |
| b32 | 03:47.0–03:54.0 (6.9s) | L387 | Chính sự kết hợp giữa bộ não thông minh, sức bền chạy đường dài và tinh thần đồng đội sắt đá khiến Linh Cẩu Đốm trở thành đối thủ khó lường nhất trên thảo nguyên. |  | Bức tranh Art Deco mô tả đàn linh cẩu xếp đội hình bán nguyệt dưới ánh trăng vàng rực rỡ trên thảo nguyên; KHÔNG có ngài Thám Tử trong cảnh này. |
| b33 | 03:54.0–04:00.8 (6.9s) | L388 | Đúng thế! Mà bà trùm này lại đang đòi lật đổ chính anh để nắm quyền kiểm soát đoàn tàu! Hãy sang Toa Thảo Nguyên gặp kẻ mưu trí nhất đêm nay! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đội lại chiếc mũ phớt fedora, bước thẳng tới cánh cửa mạ vàng khắc hình vương miện của Toa Số Mười Một! |

### scene12 · TRÍ TUỆ GIẢI ĐỐ & CHỮ KÝ MÙI HƯƠNG · 243.8s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:07.7 (7.7s) | L389 | Toa Số 11 được bài trí sang trọng bậc nhất trên chuyến tàu Hoang Dã Express, với rèm nhung vàng đồng, thảm da báo giả và ngai gỗ chạm khắc tinh xảo. |  | Toàn cảnh Toa Thảo Nguyên Hoàng Gia Art Deco rực rỡ ánh vàng đồng, bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực ngồi vắt chân trên ngai gỗ đầy uy nghi; KHÔNG có ngài Thám Tử trong cảnh này. |
| b02 | 00:07.7–00:14.7 (7.1s) | L390 | Bà trùm Linh Cẩu Đốm đội chiếc vương miện vàng lệch nhẹ trên đầu, chuỗi ngọc trai trắng lấp lánh trước ngực, ánh mắt sắc sảo nhìn thẳng vào ngài Thám Tử Cổ Điển. |  | bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực khẽ xoay chiếc nhẫn vàng trên ngón tay, nhếch mép cười kiêu kỳ khi thấy ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bước vào. |
| b03 | 00:14.7–00:21.7 (7.0s) | L391 | Chào quý bà quyền lực của đồng cỏ. Có 2 nhân chứng khai rằng trước khi tàu vào đường hầm, quý bà từng hỏi thăm rất kỹ về cơ chế khóa kép của tủ kính toa |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đặt chiếc mũ phớt lên bàn trà đồng thau, mở sổ tay đọc rõ lời khai của nhân viên phục vụ toa tàu. |
| b04 | 00:21.7–00:29.6 (7.9s) | L392 | trung tâm! Đừng nói với tôi là quý bà hỏi cho vui. Một kẻ đứng đầu gia tộc 8 mươi thành viên chẳng bao giờ làm việc gì mà không có tính toán chiến lược! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối kéo ghế ngồi đối diện, dùng kính lúp soi thẳng vào ánh mắt tự tin của bà trùm Linh Cẩu Đốm. |
| b05 | 00:29.6–00:37.0 (7.4s) | L393 | Thám tử quả nhiên nhìn người rất chuẩn xác! Tôi có hỏi thăm cái khóa kép đó thật... bởi vì tôi thích những câu đố đòi hỏi sự hợp tác thông minh! |  | bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực bật cười sang sảng, gõ nhẹ chuỗi ngọc trai trắng rồi chỉ tay về phía một chiếc hộp gỗ khóa hai đầu dây đặt trên bàn; KHÔNG có ngài Thám Tử trong cảnh này. |
| b06 | 00:37.0–00:44.8 (7.8s) | L394 | Đừng đem mấy lời đồn ngu ngốc trong phim hoạt hình ra đánh giá trí tuệ của tôi nhé thám tử. Về khoản giải đố phối hợp đồng đội, cả khu rừng phải gọi tôi bằng sư phụ! |  | bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực đẩy chiếc hộp câu đố có hai sợi dây thừng nhỏ về phía ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối, ánh mắt đầy thách thức. |
| b07 | 00:44.8–00:53.2 (8.4s) | L395 | Không hề nói quá chút nào đâu quý vị hành khách! Năm 2009, Christine Drea và Allisa Carter đã thực hiện một thí nghiệm chấn động! | **NĂM 2009** · giải đố hơn tinh tinh · L/340 · [0.5, 0.48] | Tranh minh họa phòng thí nghiệm thực địa: hai chú bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực phối hợp kéo cùng lúc hai đầu dây để mở nắp hộp thức ăn trên cao; KHÔNG có ngài Thám Tử trong cảnh này. |
| b08 | 00:53.2–01:01.5 (8.3s) | L396 | Các nhà khoa học thiết kế một bệ thức ăn treo cao đòi hỏi phải có 2 cá thể kéo cùng lúc 2 sợi dây mới mở được nắp hộp; nếu chỉ 1 con kéo thì thất bại hoàn toàn! |  | Sơ đồ chiếc hộp gỗ cơ khí với hai sợi dây thừng kéo song song; một chú bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực chờ đợi bạn đồng hành tới cùng kéo; KHÔNG có ngài Thám Tử trong cảnh này. |
| b09 | 01:01.5–01:10.1 (8.6s) | L397 | Kết quả khiến cả giới nghiên cứu sửng sốt: các cặp Linh Cẩu Đốm giải thành công 100% thử thách, phối hợp ăn ý ngay từ lần đầu mà không cần huấn luyện trước! | **100% ĐÚNG** · phối hợp hơn tinh tinh · R/360 · [0.52, 0.5] | Cặp đôi bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực mỉm cười đập tay ăn mừng khi chiếc hộp mở tung dễ dàng ngay trong lần thử nghiệm đầu tiên; KHÔNG có ngài Thám Tử trong cảnh này. |
| b10 | 01:10.1–01:17.9 (7.8s) | L398 | Thậm chí khi so sánh tốc độ xử lý vấn đề nhóm, Linh Cẩu Đốm còn giải quyết câu đố nhanh và hiệu quả hơn cả loài tinh tinh thông minh bậc nhất! |  | Biểu đồ cột so sánh tốc độ giải đố vượt trội của bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực so với các loài linh trưởng trong thí nghiệm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b11 | 01:17.9–01:24.6 (6.7s) | L399 | Một bộ óc tập thể siêu việt! Nhưng làm sao một loài thú ăn thịt đồng cỏ lại sở hữu khả năng tư duy chiến lược sắc bén tới nhường ấy? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chắp hai tay sau lưng đi vòng quanh bàn trà, đôi mắt lộ rõ sự thán phục trước trí thông minh của loài linh cẩu. |
| b12 | 01:24.6–01:29.2 (4.6s) | L400 | Câu trả lời nằm ngay bên trong cấu trúc vỏ não trước khổng lồ của dòng họ nhà tôi đấy thám tử ạ! |  | bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực chạm nhẹ ngón tay lên vương miện vàng, phía sau hiện lên hình ảnh chiếu X-quang hộp sọ phát sáng vùng não trước; KHÔNG có ngài Thám Tử trong cảnh này. |
| b13 | 01:29.2–01:37.6 (8.5s) | L401 | Nghiên cứu 5 2007 của Kay Holekamp chỉ ra rằng Linh Cẩu Đốm có phần vỏ não trước phát triển vượt trội tỷ lệ thuận với độ phức tạp của xã hội đàn! | **NĂM 2007** · não trước nhớ thứ bậc · L/340 · [0.5, 0.48] | Hình ảnh cắt lớp não bộ bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực với phần thùy trán phát sáng vàng rực kết nối hàng chục điểm mạng lưới; KHÔNG có ngài Thám Tử trong cảnh này. |
| b14 | 01:37.6–01:46.5 (8.8s) | L402 | Để sinh tồn trong một đế chế đông tới hàng chục cá thể, mỗi con linh cẩu phải ghi nhớ chính xác ai cao hơn ai, ai là đồng minh của ai và ai vừa nợ mình một ân huệ! |  | Sơ đồ mạng lưới xã hội hình kim tự tháp của bầy bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực nối bằng những sợi chỉ vàng lấp lánh phức tạp; KHÔNG có ngài Thám Tử trong cảnh này. |
| b15 | 01:46.5–01:53.5 (7.1s) | L403 | Cứ mỗi lần giải quyết xung đột hay lập liên minh tranh giành quyền lực, não bộ của chúng lại được rèn luyện hệt như những chính trị gia lão luyện! |  | Hai chú bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực bắt tay bàn bạc chiến lược bên bàn bản đồ thảo nguyên cổ điển dưới ánh đèn lồng vàng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b16 | 01:53.5–02:00.3 (6.8s) | L404 | Chưa hết đâu nhé, các nhà sinh vật học 5 2 ngàn 10 3 của Theis còn phát hiện thêm một bí mật khó tin về hệ thống liên lạc mùi hương của quý bà! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối giơ kính lúp soi một ống nghiệm nhỏ thu thập mùi hương đặc trưng bên cửa toa thảo nguyên. |
| b17 | 02:00.3–02:07.7 (7.4s) | L405 | Đúng thế! Mỗi gia tộc Linh Cẩu Đốm có một đội quân vi khuẩn lên men riêng biệt sống trong tuyến mùi, tạo ra chữ ký mùi hương độc quyền không thể làm giả! |  | Sơ đồ các phân tử mùi hương lấp lánh và vi khuẩn lên men tạo thành con dấu gia tộc riêng cho từng bầy bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực; KHÔNG có ngài Thám Tử trong cảnh này. |
| b18 | 02:07.7–02:13.8 (6.1s) | L406 | Nhờ vậy dù đi xa hàng chục cây số trong đêm tối, chỉ cần ngửi lướt qua dấu mùi trên ngọn cỏ là biết ngay đây là người nhà hay kẻ lạ đột nhập! |  | bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực ngẩng cao đầu đánh hơi làn gió đêm, đôi tai dựng đứng nhận diện chính xác mùi quen thuộc; KHÔNG có ngài Thám Tử trong cảnh này. |
| b19 | 02:13.8–02:21.6 (7.8s) | L407 | Thêm vào đó, trái tim của loài linh cẩu nặng tới gần 1% trọng lượng cơ thể, giúp chúng chạy đuổi mồi đường dài bền bỉ mà chẳng hề biết mệt! | **TIM 1%** · chạy bền bỉ nhiều km · L/340 · [0.5, 0.48] | Hình minh họa trái tim khỏe mạnh phát sáng vàng kim trong lồng ngực bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực đang sải bước trên thảo nguyên; KHÔNG có ngài Thám Tử trong cảnh này. |
| b20 | 02:21.6–02:29.2 (7.6s) | L408 | Vậy thì chết chắc rồi thám tử ơi! Trí thông minh hơn cả tinh tinh, lại biết phối hợp mở khóa kép, vậy bà trùm này dư sức mở tủ kính toa trung tâm rồi! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng giơ cao kìm đục vé chỉ thẳng vào mặt bà trùm bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực, đôi cánh cú mèo rung bần bật; KHÔNG có ngà |
| b21 | 02:29.2–02:36.7 (7.5s) | L409 | Khoan đã anh bạn trưởng tàu! Nếu tôi dùng trí thông minh của mình để mở tủ kính, tôi cần gì phải đập vỡ mặt kính pha lê làm rơi mảnh vụn đầy sàn nhà chứ?! |  | bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực bật cười khẩy đầy khinh khỉnh, gõ nhẹ móng vuốt lên chiếc bàn gỗ gụ bóng loáng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b22 | 02:36.7–02:44.1 (7.5s) | L410 | Rời Toa Thảo Nguyên của Chuyến Tàu Xuyên Đêm, ngài Thám Tử lật lại cuốn sổ da, rà soát từng chứng cứ vật lý tưởng chừng rời rạc từ đầu hành trình tới giờ. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối trải bản sơ đồ toàn bộ mười một toa tàu lên bàn đèn, dùng bút chì đỏ khoanh tròn các vị trí manh mối. |
| b23 | 02:44.1–02:51.7 (7.6s) | L411 | Một vết răng tam giác trên rèm nhung, một sợi chỉ đỏ vướng dưới đế giày, một chiếc lông vũ xám ở cửa gió trần, và vệt bột phấn trắng trên tay nắm cửa! |  | Bốn ô kính lúp Art Deco xếp hàng ngang, mỗi ô phóng đại một manh mối: vết cắt, sợi chỉ đỏ, lông vũ và bột phấn trắng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b24 | 02:51.7–02:58.6 (6.9s) | L412 | Khi ghép 4 dữ kiện ấy theo đúng trình tự thời gian từ lúc đồng hồ điểm 12 giờ đêm, một kịch bản tinh vi không ngờ bỗng hiện lên rõ mồn một. |  | Mặt đồng hồ quả lắc cổ chỉ đúng nửa đêm với kim giây vàng chạy ngược lại để tái hiện thời gian gây án; KHÔNG có ngài Thám Tử trong cảnh này. |
| b25 | 02:58.6–03:05.6 (7.0s) | L413 | Hóa ra 0 hành khách nào làm việc một mình, mà cả 4 dấu vết đều thuộc về những thời điểm khác nhau khi đoàn tàu vừa vượt qua đường hầm đá tối! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối khẽ gõ tẩu thuốc vào thái dương, ghép bốn mảnh giấy ghi chú cạnh nhau trên mặt bàn gỗ. |
| b26 | 03:05.6–03:12.9 (7.3s) | L414 | Bác Trưởng Tàu Tê Giác đứng bên cạnh nghe tới đây thì toát mồ hôi hột, vội lấy khăn chấm trán vì sợ chính mình cũng bị liệt vào danh sách đồng phạm! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng giật mình làm rơi chiếc còi đồng thau xuống sàn, hai tay giơ lên thanh minh rối rít trước ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối. |
| b27 | 03:12.9–03:20.0 (7.1s) | L415 | Thám Tử Cáo Đỏ phì cười vỗ vai bác Trưởng Tàu, bảo bác hãy yên tâm cầm đèn lồng dẫn đường xuống kiểm tra ổ khóa két sắt ở tầng hầm phía dưới. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối vỗ nhẹ vai chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng trấn an rồi ra hiệu về phía cánh cửa cầu thang sắt dẫn xuống khoang dưới. |
| b28 | 03:20.0–03:28.6 (8.6s) | L416 | Trên đường bước xuống cầu thang xoắn, ngài Thám Tử tổng kết lại một phát hiện thú vị: tất cả 10 vị khách đều sở hữu cơ chế phòng vệ và săn mồi mang tính chuyên môn hóa cực cao. |  | Hình đồ họa Art Deco chia mười ô vuông vàng kim tượng trưng cho mười siêu năng lực sinh học của mười loài vật; KHÔNG có ngài Thám Tử trong cảnh này. |
| b29 | 03:28.6–03:35.1 (6.5s) | L417 | Từ nọc độc thần kinh của Hổ Mang Chúa, lớp giáp sừng của Tê Tê cho tới khả năng giữ nhiệt máu nóng của Cá Mập Trắng và Megalodon thời tiền sử. |  | Ba biểu tượng nọc độc, khiên vảy sừng và ngọn lửa tim tỏa sáng nối tiếp nhau trên nền xanh thẫm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b30 | 03:35.1–03:43.7 (8.6s) | L418 | Bác Trưởng Tàu Tê Giác nghe xong liền gật gù cảm thán rằng làm người giữ vé trên chuyến tàu toàn siêu sao thế giới tự nhiên đúng là áp lực ngang ngửa đi vào rừng Amazon! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng lau mồ hôi trán, tay ôm chặt cuống vé đồng thau bước từng bậc thang sắt xuống tầng hầm. |
| b31 | 03:43.7–03:51.3 (7.6s) | L419 | Và cũng chính vì hiểu rõ bản tính từng loài, kẻ chủ mưu thực sự đã khéo léo mượn đặc điểm của nhiều hành khách để tạo ra màn đánh lạc hướng hoàn hảo nhất! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối dừng chân trước cánh cửa sắt nặng nề của Toa Hầm Hàng Hóa, tay đặt lên tay nắm cửa lạnh buốt. |
| b32 | 03:51.3–03:57.1 (5.8s) | L420 | Bà trùm nói hoàn toàn chính xác! Đây chính là điểm mấu chốt khiến vụ án tối nay trở nên kỳ lạ nhất trong sự nghiệp của tôi! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đột ngột đứng sững lại, hai mắt mở to khi mọi mảnh ghép rời rạc bỗng nhiên khớp lại thành một bức tranh hoàn chỉnh! |
| b33 | 03:57.1–04:03.8 (6.7s) | L421 | Nhưng trước khi tập hợp tất cả mọi người, tôi cần xuống Toa Hầm Hàng Hóa phía dưới kiểm tra một bằng chứng cuối cùng để khóa chặt toàn bộ suy luận! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối xoay người phất tà áo choàng dạ nâu bước nhanh ra cầu thang xoắn dẫn xuống Toa Hầm Hàng Hóa! |

### scene13 · TÁI HIỆN 30 GIÂY TRONG ĐƯỜNG HẦM · 217.2s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:06.7 (6.7s) | L422 | Toa Hầm Hàng Hóa nằm ngay bên dưới Toa Trung Tâm, chật kín những hòm gỗ đóng dấu hải quan, dây thừng và ánh đèn bão vàng vọt rung lắc. |  | Toàn cảnh Toa Hầm Hàng Hóa Art Deco với các thùng gỗ sồi cổ điển, ánh đèn lồng đung đưa và làn hơi nước mỏng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b02 | 00:06.7–00:12.8 (6.1s) | L423 | Ngài Thám Tử Cổ Điển đặt chiếc hộp đựng mẫu vật lên bàn gỗ, cẩn thận xếp cạnh nhau 4 manh mối thu được từ đầu đêm tới giờ. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đặt lên bàn mảnh kính pha lê vỡ, sợi chỉ nhung đỏ ruby, vài hạt sỏi nhỏ và chiếc lông vũ màu xám tro. |
| b03 | 00:12.8–00:18.6 (5.8s) | L424 | Nào anh bạn cú mèo trưởng tàu, anh có thấy điều kỳ lạ khi tôi đặt 4 vật chứng này nằm cạnh nhau dưới ánh kính lúp không? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối ra hiệu cho chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng bước lại gần bàn làm việc, tay giơ cao chiếc kính lúp đồng thau. |
| b04 | 00:18.6–00:26.6 (7.9s) | L425 | Thú thật là tôi thấy rối như tơ vò rồi thám tử ạ! Người thì gầm tần số thấp, kẻ ngủ nửa não, người lại phát sáng tia cực tím... chẳng biết ai là thủ phạm cả! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng gãi đầu làm lệch chiếc mũ kê-pi, đôi mắt tròn xoe nhìn chằm chằm vào bốn món đồ vật chứng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b05 | 00:26.6–00:32.1 (5.5s) | L426 | Hãy dùng vật lý học để tái hiện lại đúng 30 giây đèn tắt trong đường hầm vừa rồi. Bí mật nằm ở quy luật rơi của mảnh kính |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mở cuốn sổ tay vẽ sơ đồ hiện trường tủ kính pha lê vỡ tại Toa Trung Tâm. |
| b06 | 00:32.1–00:38.5 (6.4s) | L427 | vỡ! Khi tôi soi kỹ mặt cắt của những mảnh pha lê rơi trên tấm thảm nhung đỏ, toàn bộ các mảnh kính lớn đều văng ra... phía bên ngoài hành lang! |  | Sơ đồ đường bay của các mảnh kính vỡ văng từ trong tủ kính ra ngoài hành lang, trái ngược với cú đập từ bên ngoài; KHÔNG có ngài Thám Tử trong cảnh này. |
| b07 | 00:38.5–00:44.0 (5.4s) | L428 | Khoan đã! Nếu một tên trộm đứng ngoài đập vỡ tủ kính để thò tay vào lấy ngọc, mảnh kính vỡ phải bắn vào bên trong bệ nhung |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng chớp mắt ngạc nhiên, dùng kìm đục vé chỉ vào hướng mũi tên vẽ trên sơ đồ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b08 | 00:44.0–00:51.5 (7.5s) | L429 | chứ?! Đúng thế! Mảnh kính bắn ra ngoài chứng tỏ lực tác động xuất phát từ một chiếc búa hẹn giờ gắn sẵn bên trong hộp... hoặc từ một cú đánh lạc hướng! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối gõ nhẹ tẩu gỗ lên bản vẽ, ánh mắt sắc lạnh lóe lên tia sáng của chân lý. |
| b09 | 00:51.5–00:54.9 (3.4s) | L430 | Hãy xâu chuỗi lại toàn bộ sự thật vừa được kiểm chứng qua 10 toa tàu: |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối dùng sợi chỉ đỏ nối từng mảnh ghép trên bàn gỗ, từng điểm manh mối sáng lên rực rỡ. |
| b10 | 00:54.9–01:01.6 (6.8s) | L431 | Thứ nhất: Rắn Hổ Mang Chúa ghét khí lạnh, Cá Sấu ngủ nửa não canh cửa, Cá Voi Xanh và Megalodon bị khóa chặt sau 3 lớp kính cường lực! |  | Hình minh họa bốn hồ sơ của ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc, gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần, quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đư |
| b11 | 01:01.6–01:09.2 (7.5s) | L432 | Thứ 2: Rồng Komodo di chuyển chậm trong gió lạnh, Cá Mập Trắng bận hoảng loạn vì tin đồn Cá Voi Sát Thủ, còn Đại Bàng Harpy sải cánh 2 mét không chui vừa ống thông gió! |  | Ba hồ sơ của tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh, võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác và phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội |
| b12 | 01:09.2–01:17.0 (7.8s) | L433 | Thứ 3: Tắc Kè Hoa mà chui vào ống thông gió sẽ bị đèn UV hành lang chiếu sáng rực đầu như bóng đèn, còn Linh Cẩu Đốm thông minh chẳng bao giờ thèm đập vỡ kính thô bạo! |  | Hồ sơ của công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu và bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực cũng được xác nhận ngoại phạm hoàn toàn bằng chứng cứ khoa học; KHÔNG có ngài Thám Tử trong c |
| b13 | 01:17.0–01:25.3 (8.3s) | L434 | Vậy thì chỉ còn lại duy nhất một người trên chuyến tàu này có đủ cả 3 điều kiện: đi lại hoàn hảo trong bóng tối, giữ sợi chỉ nhung đỏ và mang theo sỏi đá trong túi áo! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối từ từ giơ tấm thẻ hồ sơ cuối cùng còn lại trên bàn lên trước ngọn đèn dầu vàng rực! |
| b14 | 01:25.3–01:31.9 (6.5s) | L435 | Đặc vụ Tê Tê! Chính anh ta đã lẻn vào toa trung tâm lúc đèn tắt phải không thám tử?! Mau còng tay anh ta lại ngay! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng nhảy dựng lên định bấm còi báo động toàn tàu, nhưng ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối giơ tay ngăn lại kịp thời. |
| b15 | 01:31.9–01:40.7 (8.8s) | L436 | Bình tĩnh nào anh bạn cú mèo! Nếu Đặc vụ Tê Tê là tên trộm thật, tại sao cậu ta lại ngây thơ để rơi sỏi đá và giữ nguyên sợi chỉ đỏ trên áo cho tôi bắt bài dễ dàng thế? |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bật cười hóm hỉnh, thu dọn toàn bộ vật chứng vào chiếc hộp da đen nhỏ gọn. |
| b16 | 01:40.7–01:47.0 (6.3s) | L437 | Và điều quan trọng nhất: làm sao một sinh vật không có lấy một chiếc răng nào lại có thể bẻ gãy chiếc ổ khóa đồng thau trên tủ kính được chứ?! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nhướng mày hỏi ngược lại, khiến chú cú mèo trưởng tàu đứng ngẩn người ra suy nghĩ. |
| b17 | 01:47.0–01:53.8 (6.8s) | L438 | Dưới ánh đèn dầu vàng vọt của Toa Hầm Hàng Hóa, Thám Tử Cáo Đỏ rắc một lớp bụi phấn mỏng lên ổ khóa đồng thau của chiếc két sắt bị mở tung. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối thổi nhẹ nhúm bột phấn trắng mịn lên bề mặt ổ khóa két sắt cổ điển, làm lộ ra những vết xước kim loại tinh vi. |
| b18 | 01:53.8–02:01.5 (7.7s) | L439 | Kỳ lạ thay, ổ khóa hoàn toàn không hề có dấu hiệu cạy phá thô bạo, mà được mở êm ái bằng chính chiếc chìa khóa dự phòng cất trong phòng trực của bác Trưởng Tàu! |  | Cận cảnh chiếc ổ khóa đồng thau sáng bóng không một vết trầy xước mạnh, bên cạnh là bóng chiếc chìa khóa vàng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b19 | 02:01.5–02:09.0 (7.4s) | L440 | Chưa hết, lớp bụi than từ đầu máy hơi nước đọng bên trong khay nhung chứng tỏ chiếc đồng hồ vàng đã được nhấc ra trước khi con tàu bước vào đường hầm thứ 2. |  | Một khay nhung đỏ rỗng không có dấu hằn hình tròn của chiếc đồng hồ quả quýt và vài hạt bụi than đen lấm tấm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b20 | 02:09.0–02:16.3 (7.4s) | L441 | Mọi mảnh ghép về đặc điểm sinh học của 10 vị khách VIP giờ đây trở thành chiếc chìa khóa vàng giúp giải thích tại sao mỗi người lại xuất hiện đúng chỗ ấy. |  | Sơ đồ liên kết mười biểu tượng động vật bằng các đường kẻ vàng kim nối thẳng tới chiếc đồng hồ ở trung tâm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b21 | 02:16.3–02:24.1 (7.7s) | L442 | Bác Trưởng Tàu Tê Giác lúc này mới ớ người nhận ra chiếc chìa khóa dự phòng trên thắt lưng mình thực ra là đồ giả bằng đồng sơn vàng đã bị tráo từ tối qua! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng rút chùm chìa khóa bên hông lên soi kỹ rồi há hốc mồm kinh ngạc khi thấy lớp sơn vàng bong nhẹ. |
| b22 | 02:24.1–02:31.3 (7.2s) | L443 | Thám Tử Cáo Đỏ mỉm cười đầy đắc thắng, cất kính lúp vào túi áo khoác dạ nâu và khẳng định màn kịch lớn nhất đêm nay đã tới hồi hạ màn! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cài lại cúc áo dạ nâu, ánh mắt rực sáng sự tự tin chuẩn bị cho buổi đối chất cuối cùng. |
| b23 | 02:31.3–02:39.4 (8.1s) | L444 | Ngài Thám Tử chỉ tay lên chiếc đồng hồ treo tường bằng đồng trong khoang hầm: kim đồng hồ vẫn chạy đều tăm tắp, chứng tỏ hệ thống điện từ đầu máy không hề bị ngắt. |  | Cận cảnh chiếc đồng hồ treo tường viền đồng thau cổ điển vẫn tích tắc chuyển động dưới ánh đèn dầu vàng ấm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b24 | 02:39.4–02:47.1 (7.7s) | L445 | Điều đó có nghĩa là vụ đánh tráo không hề xảy ra trong bóng tối hỗn loạn, mà diễn ra ngay trước mắt mọi người lúc đoàn tàu đang dừng lấy nước ở trạm giữa đèo! |  | Bức tranh đoàn tàu Hoang Dã Express dừng chân bên tháp nước cổ điển giữa đêm trăng sương mù xanh thẫm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b25 | 02:47.1–02:54.8 (7.8s) | L446 | Bác Trưởng Tàu Tê Giác vỗ trán cái bốp vì nhớ ra lúc tàu dừng lấy nước, bác có rời phòng trực đúng 5 phút để đi pha một bình trà gừng nóng cho hành khách! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng đập nhẹ tay lên trán, vẻ mặt bừng tỉnh đầy tiếc nuối dưới ánh đèn dầu vàng vọt. |
| b26 | 02:54.8–03:03.0 (8.1s) | L447 | Mọi manh mối cuối cùng đã khớp nhau tới từng milimet! Giờ là lúc triệu tập tất cả 10 vị khách VIP lên Toa Đầu Tàu để vạch trần chân tướng thật sự! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối giơ ngón tay trỏ lên đầy uy quyền, ra hiệu cho chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng tiến tới cần gạt chuông báo hiệu. |
| b27 | 03:03.0–03:10.6 (7.6s) | L448 | Trước khi rời khoang hầm, ngài Thám Tử còn cẩn thận nhặt lên một mảnh giấy ghi chú nhỏ viết bằng mực tàng hình chỉ hiện chữ khi hơ nhẹ gần ngọn đèn dầu. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối hơ mẩu giấy trắng nhỏ gần ngọn đèn dầu vàng ấm, những dòng chữ mật mã cổ điển từ từ hiện lên rõ nét. |
| b28 | 03:10.6–03:17.7 (7.2s) | L449 | Trên mảnh giấy ghi vỏn vẹn một câu đố hóc búa: chỉ những sinh vật vượt qua bài kiểm tra tiến hóa khắc nghiệt nhất mới xứng đáng nhìn thấy ánh bình minh! |  | Cận cảnh dòng chữ mật mã Art Deco vàng kim lấp lánh trên nền giấy da cũ kỹ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b29 | 03:17.7–03:25.3 (7.6s) | L450 | Bác Trưởng Tàu Tê Giác đọc xong liền tròn mắt kinh ngạc: hóa ra toàn bộ vụ án đêm nay chính là bài sát hạch đặc biệt do chính ngài Thám Tử bí mật sắp đặt? |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng giật mình đánh rơi chiếc kính một tròng, quay sang nhìn ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối với vẻ mặt ngỡ ngàng. |
| b30 | 03:25.3–03:31.8 (6.5s) | L451 | Đã tới lúc rồi! Hãy kéo cần gạt đồng thau truyền tin, tập hợp toàn bộ 10 hành khách VIP lên Toa Đầu Tàu ngay lập tức! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối sải bước dứt khoát lên cầu thang gỗ tiến thẳng về Toa Đầu Tàu, nơi ánh bình minh đang rọi xuống. |
| b31 | 03:31.8–03:37.2 (5.4s) | L452 | Màn phá án kinh điển nhất lịch sử Hoang Dã Express sắp chính thức bắt đầu trước khi đoàn tàu cập ga cuối! |  | Cánh cửa gỗ lớn của Toa Đầu Tàu từ từ mở ra, đón chào ánh sáng vàng rực của buổi bình minh trên vùng núi tuyết. |

### scene14 · VÉN MÀN BÍ ẨN & SỰ THẬT BẤT NGỜ · 519.0s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:06.9 (6.9s) | L453 | Ánh bình minh vàng nhạt đầu tiên xuyên qua tầng mây tuyết, rọi sáng Toa Đầu Tàu rộng lớn nơi cả 10 hành khách VIP đang tề tựu đông đủ. |  | Toàn cảnh Toa Đầu Tàu sang trọng Art Deco với khung kính lớn phía trước, toàn bộ mười con vật ngồi thành vòng bán nguyệt; KHÔNG có ngài Thám Tử trong cảnh này. |
| b02 | 00:06.9–00:12.0 (5.1s) | L454 | Không khí căng thẳng tới mức người ta có thể nghe rõ tiếng đồng hồ quả quýt tích tắc trên tay chú cú mèo trưởng tàu. |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng đứng cạnh cánh cửa đồng thau, hai tay nắm chặt chiếc đồng hồ vàng, mồ hôi lấm tấm trên trán; KHÔNG có ngài Thám Tử trong cảnh này. |
| b03 | 00:12.0–00:18.4 (6.3s) | L455 | Ngài Thám Tử Cổ Điển chậm rãi bước lên bục gỗ phía trước tấm bảng sơ đồ đoàn tàu, ánh mắt quét qua từng gương mặt của 10 nghi phạm. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đứng thẳng lưng trước tấm bảng sơ đồ mười toa tàu hơi nước Art Deco khung mạ vàng treo trên giá đồng thau, gắn mười thẻ hồ sơ hành khách và sợi chỉ đỏ nối manh mối (không có chữ, không có số), khẽ chỉnh lại vành mũ phớt và giơ chiếc kính lúp đồng thau lên. |
| b04 | 00:18.4–00:26.0 (7.7s) | L456 | Thưa quý vị hành khách, suốt đêm qua chúng ta đã đi qua 11 toa tàu, lật mở hàng chục bí mật sinh học kỳ diệu chưa từng được ghi trong hồ sơ cũ. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đặt tay lên từng hồ sơ chân dung trên bảng sơ đồ mười toa tàu hơi nước Art Deco khung mạ vàng treo trên giá đồng thau, gắn mười thẻ hồ sơ hành khách và sợi chỉ đỏ nối manh mối (không có chữ, không có số), từng tia sáng vàng nối liền các toa tàu. |
| b05 | 00:26.0–00:32.1 (6.0s) | L457 | Quý vị đều có những vũ khí tối thượng: từ tiếng gầm 2.500 Hz của Rắn Hổ Mang Chúa, dòng máu diệt khuẩn của Cá Sấu Nước |  | ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc và gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần ngồi sát bên trái vòng bán nguyệt khẽ gật đầu đầy kiêu hãnh; KHÔNG có ngài Thám Tử trong c |
| b06 | 00:32.1–00:37.7 (5.7s) | L458 | Mặn... Cho tới cuốn nhật ký sáp tai của Cá Voi Xanh, áo giáp xương của Rồng Komodo và tuổi thọ 100 5 từ trong bụng mẹ của Megalodon! |  | quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây trên màn hình kết nối toa thủy cung, cùng tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh và bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ |
| b07 | 00:37.7–00:45.8 (8.1s) | L459 | Cộng thêm cảm biến 1 phần tỷ vôn của Cá Mập Trắng, cơ ngực 30% của Đại Bàng Harpy, ánh sáng cực tím của Tắc Kè Hoa và trí tuệ giải đố của Linh Cẩu Đốm! |  | võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác, phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm, công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp |
| b08 | 00:45.8–00:52.3 (6.5s) | L460 | Thế nhưng... tất cả 9 vị khách trên đều có chứng cứ ngoại phạm không thể chối cãi! Vậy thì Viên Ngọc Tiến Hóa thực sự đang ở đâu?! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bất ngờ hạ thấp giọng, xoay người chỉ thẳng mũi kính lúp về phía góc ghế tối nhất cuối hàng! |
| b09 | 00:52.3–00:57.3 (5.0s) | L461 | Mọi ánh mắt lập tức đổ dồn vào nhân vật im lặng và rụt rè nhất từ đầu chuyến đi tới giờ: Đặc vụ Tê |  | Toàn bộ chín con vật cùng quay phắt đầu nhìn về phía đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa đang ôm chặt chiếc ba lô kiểm lâm ở góc toa; KHÔNG có ngài Thám Tử trong cảnh này. |
| b10 | 00:57.3–01:03.2 (5.9s) | L462 | Tê! Ôi không! Là chú Tê Tê sao?! Tôi biết ngay mà, anh ta có sợi chỉ nhung đỏ dính trên tay áo gilet và biết đi lại trong bóng tối! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng hét toáng lên, giơ kìm đục vé chỉ thẳng vào chiếc đèn pin mỏ trên trán chú Tê Tê; KHÔNG có ngài Thám Tử trong cảnh này. |
| b11 | 01:03.2–01:07.8 (4.6s) | L463 | Khoan đã anh bạn trưởng tàu! Đừng kết tội oan cho người hùng thầm lặng của chuyến tàu đêm nay! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mỉm cười nhân hậu, bước tới đặt tay lên vai đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa đang run rẩy trước ánh nhìn của cả toa tàu. |
| b12 | 01:07.8–01:13.9 (6.2s) | L464 | Cái gì cơ?! Người hùng thầm lặng?! Thám tử nói vậy nghĩa là sao? Sợi chỉ nhung đỏ và mảnh kính vỡ kia thì sao ạ?! |  | công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu chuyển màu sang tím ngỡ ngàng, hai mắt tháp pháo chớp liên hồi nhìn ngài Thám Tử; KHÔNG có ngài Thám Tử trong cảnh này. |
| b13 | 01:13.9–01:18.4 (4.5s) | L465 | Hãy mở chiếc 3 lô kiểm lâm của Đặc vụ Tê Tê ra cho toàn thể quý vị cùng chiêm ngưỡng ngay bây giờ! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối ra hiệu cho đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa kéo khóa chiếc ba lô vải bạt màu xanh rêu đặt lên mặt bàn trung tâm. |
| b14 | 01:18.4–01:25.0 (6.6s) | L466 | Lách cách! Bên trong chiếc 3 lô là chiếc hộp nhung đỏ còn nguyên vẹn, và nằm lấp lánh bên trong chính là Viên Ngọc Tiến Hóa sáng rực! |  | Chiếc hộp nhung đỏ bật nắp, bên trong Viên Ngọc Tiến Hóa tỏa sáng hào quang vàng ấm áp soi rọi cả toa tàu; KHÔNG có ngài Thám Tử trong cảnh này. |
| b15 | 01:25.0–01:31.0 (6.0s) | L467 | Thưa quý vị, chính tôi đã bí mật nhờ Đặc vụ Tê Tê bảo vệ Viên Ngọc Tiến Hóa ngay trước khi tàu chui vào đường hầm! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối vỗ nhẹ vai đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa, giải thích toàn bộ màn kịch phá án khiến cả toa tàu ồ lên kinh ngạc! |
| b16 | 01:31.0–01:39.1 (8.1s) | L468 | Khi phát hiện có kẻ gian định trà trộn lên tàu đánh cắp viên ngọc lúc mất điện, tôi cần một người bảo vệ đáng tin cậy nhất, khiêm nhường nhất và biết hoạt động trong bóng tối! |  | Tranh hồi tưởng cảnh ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối lặng lẽ trao hộp nhung đỏ cho đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa dưới ánh đèn lồng ga tàu đêm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b17 | 01:39.1–01:48.3 (9.3s) | L469 | Khi đèn tàu tắt phụt trong đường hầm, chiếc tủ kính giả đặt ở toa trung tâm đã tự kích hoạt cơ chế vỡ kính đánh lạc hướng... Còn đặc vụ Tê Tê thì lặng lẽ cuộn tròn ôm viên ngọc thật về toa an toàn! |  | đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa cuộn tròn thành quả bóng giáp vảy nâu che chở an toàn cho chiếc hộp ngọc báu giữa bóng tối; KHÔNG có ngài Thám Tử trong cảnh này. |
| b18 | 01:48.3–01:54.0 (5.6s) | L470 | Sợi chỉ nhung đỏ trên tay áo cậu ta chính là dấu vết lúc nhận mật lệnh từ tay tôi trước giờ khởi hành! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mỉm cười rút chiếc khăn tay lau nhẹ bụi đường trên chiếc đèn pin mỏ của đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa. |
| b19 | 01:54.0–02:01.7 (7.7s) | L471 | Trời đất ơi! Hóa ra suốt cả đêm nay chúng ta nghi ngờ lẫn nhau, cãi vã ầm ĩ ở Toa Ăn Uống, còn kẻ bị hiểu lầm nhút nhát nhất lại chính là người bảo vệ báu vật! |  | bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực bật cười sảng khoái, vỗ tay tán thưởng nhiệt liệt khiến cả toa tàu rộn ràng tiếng cười vang; KHÔNG có ngài Thám Tử trong cảnh này. |
| b20 | 02:01.7–02:07.6 (5.9s) | L472 | Và xin lỗi anh bạn Tê Tê nhé! Từ giờ trở đi không ai được phép coi thường đặc vụ không răng biết nuốt sỏi này nữa đâu! |  | võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác giơ vây vỗ vai đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa làm chú đặc vụ ngượng ngùng gãi đầu chuyển sang nụ cười tươi rói; KHÔNG có ngài T |
| b21 | 02:07.6–02:13.9 (6.4s) | L473 | Quý vị hành khách thân mến, đó cũng là thông điệp sâu sắc nhất mà Chuyến Tàu Tốc Hành Xuyên Đêm muốn gửi gắm trong tập đặc biệt hôm nay! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bước lại gần khung kính đầu tàu nhìn ra bình minh rực rỡ đang nhuộm hồng cả thung lũng tuyết trắng. |
| b22 | 02:13.9–02:22.3 (8.4s) | L474 | Thực chất, Viên Ngọc Tiến Hóa không phải là một món đồ trang sức bằng pha lê nằm trong tủ kính. Nó chính là sự đa dạng kỳ diệu đang chảy trong huyết quản của mỗi loài vật! |  | Bức tranh toàn cảnh mười loài vật từ Tập năm mươi mốt tới Tập sáu mươi đứng bên nhau rạng rỡ dưới ánh bình minh vàng kim; KHÔNG có ngài Thám Tử trong cảnh này. |
| b23 | 02:22.3–02:31.6 (9.3s) | L475 | Từ tiếng gầm của Rắn Hổ Mang Chúa, giáp mặt trời của Cá Sấu, bài ca đại dương của Cá Voi Xanh cho tới chiếc lưỡi neo xương ức của Tê Tê... mỗi loài đều là một kiệt tác độc bản không thể thay thế! |  | Mười khung chân dung Art Deco mạ vàng tỏa sáng hài hòa quanh biểu tượng Viên Ngọc Tiến Hóa lấp lánh; KHÔNG có ngài Thám Tử trong cảnh này. |
| b24 | 02:31.6–02:41.4 (9.7s) | L476 | Và câu hỏi dành cho quý vị đang theo dõi trên màn hình: Trong 10 vị khách đặc biệt trên chuyến tàu đêm nay, bạn ấn tượng với bí mật khoa học của loài vật nào nhất? Hãy bình luận ngay bên dưới nhé! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối quay lại mỉm cười lịch lãm, khẽ chạm ngón tay lên vành mũ phớt chào toàn thể khán giả. |
| b25 | 02:41.4–02:50.2 (8.8s) | L477 | Khi ánh bình minh rực rỡ tràn qua khung cửa kính Toa Đầu Tàu, toàn bộ 10 quái kiệt tự nhiên bỗng bật cười sảng khoái vì hiểu ra trò chơi thử thách trí tuệ suốt đêm qua. |  | Mười loài vật ngồi quây quần quanh chiếc bàn tròn trong Toa Đầu Tàu ngập tràn nắng sớm vàng óng, ai nấy đều tươi cười vui vẻ. |
| b26 | 02:50.2–02:58.8 (8.7s) | L478 | Từ cú đớp hàm 5 tấn của Cá Sấu, màn đóng băng thân nhiệt của Rùa, đến khả năng đọc điện trường của Cá Mập, mỗi kỹ năng đều là kiệt tác tiến hóa hàng triệu 5. |  | Bức tranh ghép mảnh Art Deco trưng bày mười biểu tượng sinh tồn đặc trưng của mười loài vật tỏa sáng rực rỡ trên nền xanh ngọc; KHÔNG có ngài Thám Tử trong cảnh này. |
| b27 | 02:58.8–03:06.1 (7.3s) | L479 | Chuyến tàu xuyên đêm không chỉ là một vụ án phá giải chiếc đồng hồ vàng, mà còn là hành trình chiêm ngưỡng trí tuệ sinh tồn kỳ diệu của thiên nhiên hoang dã. |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nâng chiếc đồng hồ quả quýt vàng đặt trang trọng trên bục gỗ, ánh sáng bình minh phản chiếu lấp lánh. |
| b28 | 03:06.1–03:13.3 (7.2s) | L480 | Mười vị khách dù đến từ đại dương sâu thẳm, rừng mưa rậm rạp hay thảo nguyên nắng cháy đều chứng minh sự cân bằng tuyệt mỹ của hệ sinh thái Trái Đất. |  | Quả địa cầu cổ điển xoay nhẹ với các tuyến đường ray vàng kim nối liền rừng rậm, biển sâu và thảo nguyên; KHÔNG có ngài Thám Tử trong cảnh này. |
| b29 | 03:13.3–03:20.6 (7.3s) | L481 | Bác Trưởng Tàu Tê Giác bấy giờ mới thở phào nhẹ nhõm, tự tay pha một ấm trà nóng mời cả hội đồng quái kiệt vừa nhâm nhi vừa kể chuyện phiếm. |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng bưng khay ấm trà đồng thau nghi ngút khói đi mời từng vị khách, khuôn mặt rạng rỡ nụ cười hiền hậu. |
| b30 | 03:20.6–03:26.8 (6.1s) | L482 | Còn ngài Cá Mập Trắng thì vẫn lẩm bẩm hỏi xem ga tới có bán hải sản tươi sống không khiến cả toa tàu lại được trận cười nghiêng ngả! |  | võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác gãi đầu cười ngượng bên khung cửa sổ trong khi bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực và đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu ón |
| b31 | 03:26.8–03:34.8 (8.0s) | L483 | Dưới ánh nắng ban mai ấm áp, 10 quái kiệt cùng nhau nâng ly nước ép trái cây chúc mừng chuyến hành trình kỳ diệu trên Chuyến Tàu Xuyên Đêm đã về đích an toàn. |  | Mười loài vật cùng ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối và chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng đồng loạt nâng ly thủy tinh lấp lánh ánh nắng vàng trong Toa Đầu Tàu. |
| b32 | 03:34.8–03:41.6 (6.8s) | L484 | Mỗi tập phim từ 50 mốt tới 60 đều để lại một bài học quý giá về sự thích nghi tuyệt vời của muôn loài trước thiên nhiên rộng lớn. |  | Bức tranh tổng hợp mười khung ảnh nhỏ xếp vòng tròn như mặt đồng hồ vàng kim lấp lánh; KHÔNG có ngài Thám Tử trong cảnh này. |
| b33 | 03:41.6–03:47.9 (6.4s) | L485 | Khoan đã... đoàn tàu Hoang Dã Express của chúng ta vẫn chưa dừng hẳn đâu! Tiếng còi tàu lại vừa hú vang phía trước đường chân trời mới! |  | Còi tàu hơi nước phun ra làn khói trắng muốt uốn lượn bay về phía dãy núi xa xăm rực nắng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b34 | 03:47.9–03:54.2 (6.3s) | L486 | Mùa sau, từ Tập 60 mốt trở đi, những vùng đất hoang dã bí ẩn hơn nữa đang chờ đón chúng ta với những quái kiệt chưa từng lộ |  | Bóng dáng bí ẩn của những sinh vật mới lấp ló sau màn sương bình minh vàng rực phía cuối đường ray; KHÔNG có ngài Thám Tử trong cảnh này. |
| b35 | 03:54.2–03:59.9 (5.7s) | L487 | diện! Hãy nhấn đăng ký kênh và bật chuông thông báo để không bỏ lỡ tấm vé bước lên chuyến hành trình tiếp theo cùng Vẽ Chuyện Hoang |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cùng chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng và cả mười loài vật vẫy tay chào tạm biệt khán giả qua ô cửa kính đoàn tàu. |
| b36 | 03:59.9–04:06.9 (7.0s) | L488 | Dã! Còn bây giờ, bình minh đã lên... Vụ án Chuyến Tàu Xuyên Đêm chính thức khép lại! Xin chào và hẹn gặp lại quý vị ở ga kế tiếp! |  | Đoàn tàu Hoang Dã Express lướt êm trên cầu cạn đá cổ điển rực nắng bình minh, để lại dải khói vàng lấp lánh trên bầu trời. |
| b37 | 04:06.9–04:15.2 (8.2s) | L489 | Ấy khoan đã quý vị ơi! Trước khi đoàn tàu thực sự dừng bánh tại nhà ga cuối cùng, Thám Tử Cáo Đỏ vừa rút từ trong cặp da ra một tập hồ sơ đóng dấu mật màu đỏ thẫm! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mở chiếc cặp da cổ điển ngay trên bục gỗ đầu tàu, rút ra tập tài liệu dày có dấu sáp đỏ nổi bật. |
| b38 | 04:15.2–04:22.5 (7.4s) | L490 | Trong tập hồ sơ hậu kỳ này là những phép so sánh đối chiếu cực kỳ thú vị giữa 10 vị khách VIP mà ngay cả những nhà tự nhiên học kỳ cựu cũng phải bật |  | Tập hồ sơ Art Deco mở tung trên bàn gỗ, để lộ mười thẻ bài chân dung vàng kim xếp thành hình quạt rực rỡ; KHÔNG có ngài Thám Tử trong cảnh này. |
| b39 | 04:22.5–04:29.2 (6.7s) | L491 | ngửa! Hãy cùng điểm qua bảng xếp hạng những kỷ lục khó tin nhất của các hành khách trên chuyến tàu Hoang Dã Express ngay trước giờ xuống ga nhé! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng tò mò ghé sát vai ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nhìn vào bảng so sánh kỷ lục được trang trí viền vàng tinh xảo. |
| b40 | 04:29.2–04:37.4 (8.2s) | L492 | Kỷ lục đầu tiên thuộc về sức bền và kích thước: nếu đặt Cá Voi Xanh nằm cạnh đoàn tàu 10 toa của chúng ta, chiều dài của ngài ấy vẫn ngang ngửa một toa rưỡi! |  | Hình minh họa so sánh tỷ lệ giữa quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây khổng lồ màu xanh lam và đoàn tàu hơi nước cổ điển chạy song song; KHÔNG có ngài Thám Tử trong cảnh này. |
| b41 | 04:37.4–04:45.7 (8.3s) | L493 | Trong khi đó, nếu xét về mật độ vũ khí trên từng xăng-ti-mét cơ thể, Hổ Mang Chúa chỉ nặng vài cân nhưng lượng nọc trong một cú cắn đủ hạ gục cả 1 con voi trưởng thành. |  | ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc vươn cổ bành mang đầy kiêu hãnh bên cạnh biểu tượng cân tiểu ly vàng kim lấp lánh ánh sáng bình minh. |
| b42 | 04:45.7–04:54.2 (8.5s) | L494 | Còn xét về độ lì lợm qua hàng triệu 5 lịch sử, Cá Sấu Nước Mặn và Tê Tê gần như giữ nguyên thiết kế áo giáp hoàn hảo từ thời tiền sử tới tận ngày nay! |  | Cặp khiên đồng thau chạm khắc vảy cá sấu và vảy sừng tê tê tỏa sáng rực rỡ trên nền xanh thẫm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b43 | 04:54.2–05:01.2 (6.9s) | L495 | Tiếp theo là bảng xếp hạng giác quan siêu phàm: Đại Bàng Harpy nhìn rõ mục tiêu nhỏ xíu từ khoảng cách 200m giữa tán rừng rậm rạp âm u. |  | phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm đậu trên thành cửa sổ toa tàu, đôi mắt sắc lẹm phóng tia nhìn vàng kim xuyên qua khoảng không xa tít. |
| b44 | 05:01.2–05:07.6 (6.4s) | L496 | Không hề kém cạnh, Tắc Kè Hoa lại xoay 2 mắt độc lập để quét trọn không gian 3 trăm 60 độ xung quanh mà chẳng cần nhúc nhích đầu dù chỉ một ly! |  | công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu khẽ xoay tròng mắt một vòng tròn hoàn hảo trong Vườn Kính, hai đường tia nhìn phân kỳ tỏa ra hai hướng. |
| b45 | 05:07.6–05:14.8 (7.3s) | L497 | Trong khi đó dưới làn nước tối đen, Cá Mập Trắng lại bỏ qua ánh sáng mà dùng hàng trăm lỗ cảm biến điện để nghe nhịp tim của con mồi ẩn mình dưới cát! |  | võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác lướt nhẹ qua tấm kính lớn, xung quanh phần mõm phát sáng các chấm cảm biến điện màu xanh ngọc. |
| b46 | 05:14.8–05:22.6 (7.8s) | L498 | Và cuối cùng là giải thưởng phong cách ẩm thực kỳ dị nhất đoàn tàu: Rồng Komodo ăn một bữa no nê rồi nằm nghỉ cả tháng trời không cần đụng đũa thêm lần nào! |  | tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh ngả lưng trên ghế nhung đỏ vỗ bụng no căng, vẻ mặt thỏa mãn hết nấc khiến chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng bật cười. |
| b47 | 05:22.6–05:30.0 (7.4s) | L499 | Ngược lại hoàn toàn, bà trùm Linh Cẩu Đốm lại nhai rốp rốp cả xương ống cứng nhất như bánh quy giòn tan để không lãng phí bất kỳ chút canxi quý giá nào! |  | bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực ung dung gõ nhẹ chiếc gậy ba toong, mỉm cười đầy tự hào bên cạnh chiếc đĩa sứ sang trọng. |
| b48 | 05:30.0–05:38.1 (8.1s) | L500 | Riêng bạo chúa cổ đại Megalodon thì ngậm ngùi nhận giải kẻ ăn nhiều nhất lịch sử đại dương khi mỗi ngày phải nạp khối lượng thức ăn nặng bằng cả một chiếc xe tải nhỏ! |  | bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực nhún vai cười lớn trong khoang bể kính, bọt nước tung lên lấp lánh dưới ánh nắng sớm mai. |
| b49 | 05:38.1–05:45.5 (7.4s) | L501 | Mười loài vật, 10 tuyệt kỹ tiến hóa khác biệt hoàn toàn, nhưng tất cả đều góp phần giữ nhịp đập sống động cho hành tinh xanh kỳ diệu của chúng ta! |  | Quả địa cầu cổ điển xoay tròn giữa bầu trời bình minh vàng rực, bao quanh bởi vòng nguyệt quế Art Deco lấp lánh; KHÔNG có ngài Thám Tử trong cảnh này. |
| b50 | 05:45.5–05:53.4 (7.9s) | L502 | Đoàn tàu Hoang Dã Express đã chính thức kéo còi cập bến ga Bình Minh! Cảm ơn quý vị khán giả đã đồng hành trọn vẹn suốt hành trình dài hơn 1 tiếng đồng hồ! |  | Đoàn tàu hơi nước tiến êm vào sân ga cổ điển ngập tràn nắng vàng rực rỡ, khói trắng bay nhẹ lên nền trời xanh. |
| b51 | 05:53.4–06:01.2 (7.9s) | L503 | Đừng quên để lại bình luận cho kênh biết vị khách nào trên Chuyến Tàu Xuyên Đêm khiến bạn ấn tượng nhất nhé! Chúc quý vị một ngày thật nhiều năng lượng và hẹn gặp lại! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nhấc mũ phớt chào tạm biệt đầy lịch lãm bên cạnh chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng và cả mười loài vật vẫy tay rạng rỡ! |
| b52 | 06:01.2–06:09.4 (8.2s) | L504 | À suýt nữa thì quên mất một chi tiết thú vị cuối cùng: bác Trưởng Tàu Tê Giác vẫn đang đứng ở cửa toa phát phiếu bốc thăm trúng thưởng vé tàu mùa sau cho khán giả! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng giơ cao xấp vé tàu bằng giấy bìa cứng viền vàng Art Deco trước cửa toa tàu ngập tràn nắng sớm. |
| b53 | 06:09.4–06:16.2 (6.8s) | L505 | Chỉ cần bình luận tên loài vật bạn thích nhất bên dưới, biết đâu chuyến tàu Hoang Dã Express tiếp theo sẽ ghé đón bạn tới vùng đất bí ẩn mới! |  | Hộp thư đồng thau cổ điển gắn bên thành toa tàu hơi nước lấp lánh ánh vàng dưới bầu trời xanh trong. |
| b54 | 06:16.2–06:23.6 (7.4s) | L506 | Còn ngài Thám Tử Cáo Đỏ thì xin phép châm lại tẩu thuốc và khép cuốn sổ tay trinh thám lại tại đây! Hẹn gặp lại quý vị ở những hành trình rực rỡ phía trước! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối khẽ gật đầu chào lần cuối, đóng cuốn sổ da nâu lại khi màn sương bình minh vàng óng tan dần trên sân ga. |
| b55 | 06:23.6–06:31.2 (7.6s) | L507 | Ấy khoan đã quý vị ơi! Khi đoàn tàu vừa lăn bánh rời ga Bình Minh, bác Trưởng Tàu Tê Giác lại hớt hải chạy tới gõ cửa khoang riêng của Thám Tử Cáo Đỏ! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng ôm xấp thư tay màu kem chạy vội dọc hành lang gỗ toa tàu, mũ lệch sang một bên đầy hớt hải. |
| b56 | 06:31.2–06:37.9 (6.7s) | L508 | Hóa ra trên sân ga vừa nhận được một túi thư hỏi đáp nóng hổi từ khán giả gửi về hỏi những câu cực kỳ hóc búa liên quan tới 10 vị khách VIP! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mở túi thư da đóng dấu bưu điện vàng kim, rút ra từng lá thư giấy gân cổ điển dưới ánh nắng ban mai. |
| b57 | 06:37.9–06:45.2 (7.3s) | L509 | Thám Tử Cáo Đỏ bật cười bảo rằng đã phá án xong xuôi thì ngại gì mà không giải mã nốt vài lầm tưởng kinh điển nhất của giới tự nhiên ngay trên toa tàu! |  | ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đeo lại kính một tròng đồng thau, ngồi tựa lưng vào ghế nhung đỏ sẵn sàng giải đáp từng thắc mắc. |
| b58 | 06:45.2–06:51.1 (5.9s) | L510 | Câu hỏi đầu tiên hỏi rằng có thật Rắn Hổ Mang Chúa lúc nào cũng hung hăng rượt đuổi con người như trong phim hành động hay không? |  | Bức tranh Art Deco vẽ bóng người bỏ chạy hài hước trong khi ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc đứng khoanh tay lắc đầu ngán ngẩm; KHÔNG có ngài Thám Tử trong cảnh này. |
| b59 | 06:51.1–06:59.5 (8.4s) | L511 | Thực tế hoàn toàn ngược lại nhé quý vị: dù sở hữu lượng nọc thần kinh đáng sợ, Hổ Mang Chúa cực kỳ nhút nhát và luôn ưu tiên lẩn tránh khi nghe tiếng bước chân người! |  | ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc khẽ kéo vành mũ phớt che mặt, lặng lẽ rẽ bụi rậm lùi bước thay vì lao ra tấn công vô cớ. |
| b60 | 06:59.5–07:06.1 (6.6s) | L512 | Chỉ khi bị dồn vào đường cùng hoặc khi rắn mẹ đang canh giữ ổ trứng lá khô quý giá, nó mới buộc phải dựng cao cổ bành mang để cảnh báo |  | Minh họa chú rắn mẹ cuộn tròn bảo vệ gò lá khô ấm áp giữa rừng nhiệt đới rậm rạp ánh vàng; KHÔNG có ngài Thám Tử trong cảnh này. |
| b61 | 07:06.1–07:14.4 (8.2s) | L513 | đối phương! Thắc mắc thứ 2 nhắm thẳng vào anh bạn Cá Sấu Nước Mặn: liệu loài bò sát khổng lồ này có thực sự khóc thương con mồi lúc đang ăn như truyền thuyết vẫn đồn? |  | gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần ngồi bên bàn trà lau khóe mắt bằng chiếc khăn tay trắng thêu chỉ vàng, vẻ mặt vô cùng oan ức. |
| b62 | 07:14.4–07:21.4 (7.0s) | L514 | Các nhà sinh học giải thích rằng tuyến lệ của cá sấu tiết nước mắt để bôi trơn mắt và thải bớt muối dư thừa, hoàn toàn không liên quan tới cảm xúc buồn thương! |  | Sơ đồ giải phẫu tuyến lệ bên khóe mắt cá sấu với những giọt nước muối lấp lánh dưới kính lúp khoa học; KHÔNG có ngài Thám Tử trong cảnh này. |
| b63 | 07:21.4–07:28.4 (7.0s) | L515 | Câu hỏi thứ 3 gửi tới quý bà Cá Voi Xanh: tại sao một sinh vật nặng hàng trăm tấn lại chỉ ăn những chú nhuyễn thể bé xíu xiu bằng đầu ngón tay? |  | Hình minh họa so sánh kích thước giữa quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây khổng lồ và đàn nhuyễn thể hồng bé nhỏ lấp lánh dưới biển sâu; KHÔNG có ngài Thám Tử trong cảnh này. |
| b64 | 07:28.4–07:36.4 (8.0s) | L516 | Bí mật nằm ở hiệu suất năng lượng: đại dương có hàng tỷ tấn nhuyễn thể tập trung thành đàn dày đặc, giúp cá voi hớp một ngụm là thu được hàng triệu calo mà không tốn sức |  | Cận cảnh tấm sừng lược khổng lồ trong miệng cá voi lọc sạch nước biển, giữ lại đám mây nhuyễn thể dày đặc; KHÔNG có ngài Thám Tử trong cảnh này. |
| b65 | 07:36.4–07:43.9 (7.6s) | L517 | đuổi bắt! Thắc mắc thứ tư dành cho Vua Rồng Komodo: phải chăng vết cắn của nó nguy hiểm chỉ nhờ vi khuẩn bẩn trong khoang miệng chứ chẳng hề có tuyến nọc độc nào? |  | tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh lắc đầu nguầy nguậy, chỉ tay vào bảng sơ đồ giải phẫu hàm dưới đặt trang trọng trên giá gỗ. |
| b66 | 07:43.9–07:51.7 (7.8s) | L518 | Các nghiên cứu chụp cộng hưởng từ hiện đại đã xác nhận Rồng Komodo sở hữu tuyến nọc độc thực thụ ở hàm dưới giúp làm tụt huyết áp và ngăn đông máu con mồi cực nhanh! |  | Hình quét cộng hưởng từ Art Deco màu xanh ngọc hiển thị hai tuyến nọc độc đối xứng dọc theo xương hàm dưới; KHÔNG có ngài Thám Tử trong cảnh này. |
| b67 | 07:51.7–07:59.4 (7.7s) | L519 | Câu hỏi thứ 5 hỏi về Cá Mập Trắng: có đúng là loài sát thủ đại dương này sẽ bị chết ngạt ngay lập tức nếu dừng bơi dù chỉ vài giây hay không? |  | võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác nhún vai cười lớn trong khoang kính, xoay nhẹ chiếc đai vô địch vàng kim trước ngực áo. |
| b68 | 07:59.4–08:06.4 (7.1s) | L520 | Sự thật là nhiều loài cá mập vẫn biết tận dụng dòng hải lưu ngầm giàu oxy để nằm nghỉ tại các hang đá dưới đáy biển mà không cần quạt mang liên tục! |  | Bức tranh đáy biển sâu nơi chú cá mập nằm thư giãn trên nền cát trắng giữa dòng hải lưu xanh biếc chảy qua mang; KHÔNG có ngài Thám Tử trong cảnh này. |
| b69 | 08:06.4–08:14.8 (8.4s) | L521 | Còn đối với câu hỏi về cặp đôi rừng rậm Đại Bàng Harpy và Tắc Kè Hoa: cả 2 có chung bí quyết gì để giữ thăng bằng hoàn hảo trên những cành cây đung đưa? |  | phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm và công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu cùng đứng trên thanh xà gỗ đầu toa tàu, một bên xòe đuôi lái gió còn bên kia dùng đuôi cuộn tròn. |
| b70 | 08:14.8–08:23.6 (8.8s) | L522 | Nếu Đại Bàng Harpy dùng chiếc đuôi dài làm bánh lái lượn lách giữa tán rừng rậm, thì Tắc Kè Hoa lại biến chiếc đuôi thành mỏ neo thứ 5 bám chặt mọi nhành cây nhỏ! |  | Bức tranh ghép đôi tinh tế giữa cánh đuôi xòe rộng trên không và chiếc đuôi xoắn ốc bám cành cây vàng kim; KHÔNG có ngài Thám Tử trong cảnh này. |
| b71 | 08:23.6–08:31.7 (8.1s) | L523 | Bác Trưởng Tàu Tê Giác nghe xong liền vỗ tay rào rào, bảo rằng tập phụ lục giải đáp hôm nay đúng là món quà tri ân quá đỗi tuyệt vời cho những khán giả tò mò nhất! |  | chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng giơ cao chiếc chuông đồng thau rung vang leng keng giữa toa tàu ngập tràn nắng vàng rực rỡ. |
| b72 | 08:31.7–08:39.0 (7.3s) | L524 | Chuyến tàu Hoang Dã Express giờ đây thực sự khuất bóng sau rặng núi xa, mang theo mọi ký ức đẹp đẽ của mùa phim thứ 6 để chuẩn bị cho hành trình mới! |  | Đoàn tàu hơi nước lướt xa dần trên cây cầu đá vòm cổ điển, ánh nắng bình minh nhuộm vàng cả bầu trời rộng lớn; KHÔNG có ngài Thám Tử trong cảnh này. |

## 5. Phân cảnh Shorts — từng beat

Banner: **CHUYẾN TÀU XUYÊN ĐÊM / 10 TOA BÍ ẨN TẬP 51-60** · giọng 52.9s + đệm 1.5s

| Beat | Bắt đầu | Ảnh | Lời thoại | Sticker |
|---|---|---|---|---|
| s01 | 00:00.0 | S01 | Nửa đêm trên chuyến tàu Hoang Dã Express! Đèn vụt tắt trong đường hầm và Viên Ngọc Tiến Hóa bỗng dưng biến mất không dấu vết! |  |
| s02 | 00:06.3 | S02 | Trên tàu nhốt chung 10 hành khách nguy hiểm nhất hành tinh! |  |
| s03 | 00:09.0 | S03 | Ngài Rắn Hổ Mang Chúa gầm gừ tần số thấp dưới 2.500 Hz bằng túi khí phổi! |  |
| s04 | 00:13.7 | S04 | Cá Sấu Nước Mặn nằm ngủ 1/2 bộ não, mắt trái mở trừng trừng canh cửa với dòng máu kháng khuẩn siêu hạng! |  |
| s05 | 00:18.9 | S05 | Cá Voi Xanh nặng trăm tấn giấu cuốn nhật ký stress lịch sử ngay trong nút sáp tai và bơm oxy nuôi cả đại dương! |  |
| s06 | 00:24.6 | S06 | Rồng Komodo mặc sẵn áo giáp xích xương dưới da chỉ ăn 12 bữa mỗi 5, |  |
| s07 | 00:28.7 | S07 | còn Megalodon sống thọ tới 100 5 từ cuộc chiến trong bụng mẹ! |  |
| s08 | 00:32.0 | S08 | Cá Mập Trắng dò nhịp tim con mồi ở ngưỡng 1 phần tỷ vôn, Đại Bàng Harpy sở hữu cơ ngực 30% bay thẳng |  |
| s09 | 00:37.4 | S09 | đứng! Tắc Kè Hoa phát sáng huỳnh quang xanh lam dưới tia cực tím, |  |
| s10 | 00:40.7 | S10 | Linh Cẩu Đốm giải đố đồng đội nhanh hơn cả tinh tinh, còn Tê Tê giấu lưỡi tận xương ức! |  |
| s11 | 00:45.1 | S11 | Ai là kẻ đã đập vỡ tủ kính trong 30 giây bóng tối kinh hoàng đó?! |  |
| s12 | 00:48.5 | S12 | Bấm ngay vào video dài để cùng Thám Tử Cổ Điển phá án trên chuyến tàu xuyên đêm này nhé! |  |

## 6. Prompt Gemini đầy đủ (nguyên văn đã gửi)

<details><summary>L01</summary>

```text
HÌNH L01 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nửa đêm. Cơn bão tuyết gầm rú trắng xóa qua 7 vùng khí hậu khắc nghiệt, nơi đoàn tàu hơi nước Hoang Dã Express đang xé màn đêm lao đi.". Bố cục: Đoàn tàu hơi nước cổ điển phong cách Art Deco thập niên 1930 rẽ tuyết lao đi trong đêm bão xanh thẫm, đèn pha vàng rực, khói trắng cuồn cuộn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L02</summary>

```text
HÌNH L02 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trên tấm vé đồng thau mạ vàng khắc nổi 4 chữ: Chuyến Tàu Xuyên Đêm. Một chuyến đi chỉ dành riêng cho 10 hành khách nguy hiểm nhất hành tinh.". Bố cục: Cận cảnh tấm vé tàu cổ điển bằng giấy kem viền vàng Art Deco đục lỗ trang trọng nằm trên khay đồng thau sáng bóng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L03</summary>

```text
HÌNH L03 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tôi là Thám Tử Cổ Điển, người đã giải mã hàng trăm vụ án hóc búa từ Luân Đôn sương mù tới những con tàu tốc hành vượt lục địa.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đứng ở hành lang toa hạng nhất bọc gỗ gụ, tay khẽ vuốt hàng ria mép cong, ánh mắt sắc sảo nhìn qua khung kính mờ hơi nước.
```
</details>

<details><summary>L04</summary>

```text
HÌNH L04 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng, khi nhìn qua danh sách 10 vị khách đặt khoang tối nay, chính đôi tay cầm kính lúp của tôi cũng phải khựng lại đôi chút.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cầm tập hồ sơ bằng da đen soi dưới ánh đèn lồng đồng thau ấm áp, hàng lông mày hơi nhíu lại đầy suy tư.
```
</details>

<details><summary>L05</summary>

```text
HÌNH L05 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Toàn bộ con tàu được chia làm 10 toa biệt lập, mô phỏng đủ mọi môi trường từ đáy vực băng giá cho tới rừng mưa nhiệt đới oi bức.". Bố cục: Mặt cắt ngang đoàn tàu mười toa lộng lẫy như bảo tàng thu nhỏ với khung hình học Art Deco vàng ánh kim; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L06</summary>

```text
HÌNH L06 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và nằm trang trọng trong chiếc tủ kính chống đạn tại toa trung tâm là báu vật vô giá: Viên Ngọc Tiến Hóa.". Bố cục: Chiếc lồng kính pha lê đặt trên bệ nhung đỏ ruby, bên trong là viên ngọc phát sáng rực rỡ tia sáng vàng kim; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L07</summary>

```text
HÌNH L07 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngài thám tử ơi! Không ổn rồi! Tàu sắp chui vào đường hầm núi đá dài nhất hành trình, mà hệ thống đèn báo động toa trung tâm cứ chập chờn liên tục!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng hớt hải chạy dọc hành lang thảm đỏ, chiếc đồng hồ quả quýt vàng trên tay lắc lư dữ dội, vẻ mặt tái xanh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L08</summary>

```text
HÌNH L08 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bình tĩnh nào anh bạn cú mèo. Càng những lúc bóng tối chuẩn bị ập xuống, sự thật lại càng lộ rõ những vết nứt đầu tiên.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối rút chiếc tẩu gỗ cổ điển gõ nhẹ vào thành đồng thau, nụ cười điềm tĩnh lạ thường hiện lên dưới vành mũ phớt.
```
</details>

<details><summary>L09</summary>

```text
HÌNH L09 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Rầm! Còi tàu rền vang chói tai đúng khoảnh khắc đầu máy lao thẳng vào lòng đường hầm đen kịt 0 tia sáng.". Bố cục: Cả đoàn tàu chìm vào bóng tối đặc quánh của cửa hầm đá đồ sộ, chỉ còn vệt khói trắng và tia lửa bánh sắt lóe lên; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L10</summary>

```text
HÌNH L10 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Suốt 30 giây tối đen như mực, hành lang toa tàu vang lên những tiếng bước chân vội vã, tiếng vảy sừng va lách cách và tiếng gầm khe khẽ.". Bố cục: Bóng tối bao trùm hành lang gỗ tối thẫm, những cặp mắt phát sáng mờ ảo ẩn hiện sau các cánh cửa khoang hé mở; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L100</summary>

```text
HÌNH L100 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đó là van vòm miệng thứ cấp đấy thám tử! Khi tôi há to hàm dưới nước để ngoạm mồi, chiếc van này đóng sập lại chặn đứng nước tràn vào phổi!". Bố cục: Sơ đồ giải phẫu phần họng gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần với chiếc van vòm miệng đóng kín khít như cửa sập tàu ngầm ngăn nước tràn vào khí quản; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L101</summary>

```text
HÌNH L101 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ vậy tôi ngậm miệng dưới nước hàng giờ mà không hề sặc một giọt nào, đồng thời vẫn nghe rõ từng tiếng động nhỏ trên bờ!". Bố cục: gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần ngâm nửa đầu dưới mặt nước bể đầm lầy, miệng vẫn há nhẹ tự tin tuyệt đối; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L102</summary>

```text
HÌNH L102 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngoài ra, trong suốt cuộc đời kéo dài 7 mươi 5, cá sấu có thể mọc thay tới hơn 3.000 chiếc răng mới mỗi khi răng cũ bị gãy hay mòn!". Bố cục: Cận cảnh hàm răng gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần với chiếc răng mới mọc từ bên dưới đẩy chiếc răng cũ bật ra ngoài như dây chuyền nhà máy; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L103</summary>

```text
HÌNH L103 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ấy thế mà gã chiến binh bọc thép lạnh lùng này lại có một khía cạnh dịu dàng ít ai ngờ tới mỗi khi nghe thấy tiếng kêu nhỏ xíu phát ra từ dưới lớp bùn ẩm!". Bố cục: Ánh đèn vàng ấm áp chiếu xuống góc bể đầm lầy nhân tạo, nơi mô phỏng một ụ đất cát ấm áp bên bờ sông; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L104</summary>

```text
HÌNH L104 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngay từ khi còn nằm bên trong vỏ trứng cứng vùi sâu dưới lớp đất cát, cá sấu con đã cất tiếng kêu chíp chíp rất vang để gọi mẹ!". Bố cục: Hình minh họa cắt lớp ụ đất có những quả trứng trắng tròn phát ra các vòng sóng âm nhỏ xinh xắn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L105</summary>

```text
HÌNH L105 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ thính giác siêu nhạy lọc đúng tần số tiếng con kêu, cá sấu mẹ lập tức dùng hàm răng sắt nhẹ nhàng đào đất và ngậm từng chú con nhỏ đưa xuống nước an toàn!". Bố cục: gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần mỉm cười dịu dàng nâng niu một chú cá sấu con bé xíu trên lòng bàn tay thép đầy ấm áp; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L106</summary>

```text
HÌNH L106 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Có lẽ đó là khoảnh khắc duy nhất mà bộ hàm khủng khiếp nhất hành tinh trở nên nhẹ nhàng như chiếc nôi em bé!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối khẽ gật đầu mỉm cười cảm động trước bức ảnh tư liệu treo trên vách thép toa tàu.
```
</details>

<details><summary>L107</summary>

```text
HÌNH L107 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Một hệ miễn dịch và cơ khí đáng kinh ngạc thật. Và tôi cũng đã kiểm tra xong vết si-rô dâu trên khung cửa: hoàn toàn không phải nước màu, cũng chẳng liên quan tới vụ trộm.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối dùng khăn tay trắng lau nhẹ giọt si-rô trên khung cửa rồi gật đầu mỉm cười với gã cá sấu.
```
</details>

<details><summary>L108</summary>

```text
HÌNH L108 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Anh được minh oan hoàn toàn, anh bạn giáp thép ạ. Tiếp tục ngủ nửa não của mình đi nhé, nhưng nhớ để mắt trái canh hành lang giúp tôi!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chạm nhẹ vành mũ phớt chào tạm biệt, rồi quay người bước về phía Toa Số Ba.
```
</details>

<details><summary>L109</summary>

```text
HÌNH L109 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thông báo từ buồng lái: Đoàn tàu sắp tiến vào khu vực cầu cạn băng giá! Quý khách tại Toa Số Ba vui lòng giữ chặt đồ đạc kẻo ngập nước!". Bố cục: Chiếc loa đồng thau vang lên tiếng rè rè báo hiệu, đèn hành lang chuyển sang sắc xanh lam lạnh lẽo; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L11</summary>

```text
HÌNH L11 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi đoàn tàu thoát khỏi đường hầm và ánh đèn vàng rực bật sáng trở lại, tiếng hét thất thanh của trưởng tàu xé toạc bầu không khí sang trọng!". Bố cục: Ánh đèn chùm pha lê bừng sáng trở lại rọi thẳng vào chiếc bệ nhung đỏ trống trơn, mảnh kính vỡ vương vãi trên sàn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L110</summary>

```text
HÌNH L110 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Phía sau cánh cửa kính dày chịu lực kia là một bể thủy cung khổng lồ đặt gọn trên toa tàu đặc biệt: khoang của Quý Ngài Cá Voi Xanh.". Bố cục: Cánh cửa toa kính cường lực khổng lồ hiện ra với ánh sáng xanh lam huyền ảo hắt ra từ mặt nước bên trong; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L111</summary>

```text
HÌNH L111 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngài ấy to bằng cả toa tàu, nặng 150 tấn thì không thể chui qua cửa hành lang trộm ngọc được... Nhưng tại sao máy đo âm thanh lại báo động ngay ở toa này?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối áp sát tai lên mặt kính lạnh buốt của Toa Số Ba, đôi mắt nheo lại đầy nghi hoặc.
```
</details>

<details><summary>L112</summary>

```text
HÌNH L112 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy bước vào Toa Đáy Vực ngay lập tức! Có một bản ghi âm lịch sử đang nằm gọn bên trong đôi tai của gã khổng lồ này!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối kéo cần gạt đồng thau mở cửa bước vào khoang quan sát bên cạnh bể kính cá voi.
```
</details>

<details><summary>L113</summary>

```text
HÌNH L113 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Toa Số Ba mát lạnh như một lát cắt đại dương sâu thẳm. Toàn bộ khoang là một bể kính cường lực khổng lồ với ánh sáng xanh lam dịu mắt.". Bố cục: Toàn cảnh toa thủy cung Art Deco sang trọng với khung đồng thau lớn, bên trong quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây đang lơ lửng bình thản trong làn nước xanh thẫm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L114</summary>

```text
HÌNH L114 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Quý ngài Cá Voi Xanh khổng lồ nằm gọn bên trong, đường sóng điện tâm đồ phát sáng nhẹ dọc 2 bên sườn như chiếc tàu ngầm quý tộc.". Bố cục: quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây mang gương soi y khoa trên trán và thẻ VIP bên vây, chậm rãi vẫy chiếc đuôi khổng lồ nhìn ra phía cửa kính; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L115</summary>

```text
HÌNH L115 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Xin lỗi đã làm phiền giấc nghỉ của ngài, quý ngài khổng lồ. Tôi biết kích thước của ngài không thể nào lọt qua cánh cửa hành lang toa trung tâm được.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đứng trước lớp kính trong suốt, khẽ ngả mũ phớt chào đầy lịch lãm trước quý ông đại dương.
```
</details>

<details><summary>L116</summary>

```text
HÌNH L116 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng hệ thống ghi âm của trưởng tàu vừa báo rằng đúng lúc mất điện, có một tần số âm thanh cực lạ phát ra từ chính toa của ngài!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối giơ máy đo tần số sóng âm bằng đồng thau hướng về phía mặt kính bể nước, kim đồng hồ rung bần bật.
```
</details>

<details><summary>L117</summary>

```text
HÌNH L117 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thám tử đừng nghi oan cho giọng hát trầm ấm của tôi chứ! Nhưng đúng là giọng hát của dòng họ nhà tôi đang thay đổi một cách bí ẩn thật đấy!". Bố cục: quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây khẽ mỉm cười hiền hậu, thổi lên một chuỗi bọt khí tròn lấp lánh hướng về phía micro thủy âm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L118</summary>

```text
HÌNH L118 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các nhà khoa học đại dương còn phát hiện một chuyện lạ lùng hơn nhiều: trong suốt nửa thế kỷ qua, giọng hát của cá voi xanh trên toàn thế giới đang ngày càng trầm xuống!". Bố cục: Bảng biểu đồ sóng âm đại dương thập niên 1960 so với hiện đại cho thấy đường tần số đi xuống rõ rệt; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L119</summary>

```text
HÌNH L119 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chính xác! Nghiên cứu 5 2009 của McDonald công bố con số gây ngạc nhiên: tần số tiếng hát cá voi xanh đã giảm 31% từ thập niên 1960!". Bố cục: Đồ thị âm thanh Art Deco mạ vàng minh họa tiếng hát quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây hạ thấp dần từ thập niên 1960 tới hiện đại; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L12</summary>

```text
HÌNH L12 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Báo động khẩn cấp! Tủ kính tại toa trung tâm đã bị phá vỡ! Viên Ngọc Tiến Hóa đã biến mất không dấu vết! Toàn bộ cửa toa lập tức khóa chặt!". Bố cục: Chiếc loa đồng thau cổ điển trên trần toa tàu rung lên bần bật, đèn báo động đỏ chớp nháy dọc hành lang; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L120</summary>

```text
HÌNH L120 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tại sao giọng hát của chúng lại trầm xuống như vậy? Các nhà nghiên cứu đặt giả thuyết rằng vì số lượng cá thể phục hồi hoặc tiếng ồn tàu biển tăng cao nên chúng đổi tông để tránh nhiễu!". Bố cục: Hình ảnh chiếc tàu thủy cổ đại đi ngang qua mặt biển tạo vòng sóng ồn, bên dưới quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây điều chỉnh tần số phát sóng trầm hơn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L121</summary>

```text
HÌNH L121 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cứ mỗi thập kỷ trôi qua, bản giao hưởng vĩ đại nhất đại dương lại hạ xuống thêm vài nấc trầm buồn đầy suy tư!". Bố cục: quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây nhắm mắt cất lên những vòng sóng âm xanh lam sâu thẳm lan tỏa khắp mặt kính toa tàu; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L122</summary>

```text
HÌNH L122 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Quả là một phát hiện thú vị. Nhưng điều khiến tôi tò mò hơn cả lại nằm sâu bên trong ống tai của ngài... một thứ giống như cuộn băng ghi âm bằng sáp!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối soi kính lúp thẳng vào vùng tai ẩn sau mắt của ngài cá voi, đôi mắt lóe lên tia sáng thích thú.
```
</details>

<details><summary>L123</summary>

```text
HÌNH L123 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "À, ngài thám tử tinh tường thật! Đó là nút sáp tai của cá voi tấm sừng hàm. Nó chính là cuốn nhật ký sinh học lưu giữ toàn bộ cuộc đời chúng tôi đấy!". Bố cục: quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây nghiêng nhẹ đầu, chiếu một lát cắt X-quang cổ điển lên mặt kính để thám tử quan sát rõ cấu trúc bên trong; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L124</summary>

```text
HÌNH L124 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Năm 2013, Trumble cùng cộng sự đã công bố trên tạp chí danh tiếng về bí mật nút sáp tai của cá voi xanh!". Bố cục: Cận cảnh nút sáp tai hình thuôn dài xếp nhiều lớp sáp sáng tối xen kẽ như vòng gỗ thân cây dưới kính lúp ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối.
```
</details>

<details><summary>L125</summary>

```text
HÌNH L125 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mỗi 5 trôi qua, tai cá voi lại tích tụ thêm một lớp sáp mới, xếp chồng lên nhau từng tầng y hệt vòng gỗ của một cái cây cổ thụ!". Bố cục: Sơ đồ mặt cắt phóng đại nút sáp tai gồm hàng chục vòng tròn đồng tâm đánh dấu từng năm tháng tuổi đời; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L126</summary>

```text
HÌNH L126 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Điều kỳ diệu là từng lớp sáp ấy khóa chặt lại toàn bộ nồng độ hormone căng thẳng cortisol, chất ô nhiễm thủy ngân và thuốc trừ sâu mà cá voi tiếp xúc trong 5 đó!". Bố cục: Các phân tử hormone và chất hóa học màu hổ phách nằm kẹt gọn gàng bên trong từng lớp sáp tai phát sáng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L127</summary>

```text
HÌNH L127 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ cuốn băng ghi âm sáp tai này, khoa học đọc lại được lịch sử stress của đại dương từ thời kỳ săn bắt cá voi tàn khốc cho tới tận ngày nay!". Bố cục: Một nhà khoa học cầm kính lúp đọc từng lớp sáp tai như đang lật từng trang sách lịch sử đại dương cổ xưa; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L128</summary>

```text
HÌNH L128 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tức là nếu ngài cá voi này có căng thẳng hay lo âu vì trộm ngọc tối nay, mai này cái nút sáp tai kia cũng ghi lại bằng chứng rành rành luôn sao!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng há hốc mồm ghé sát mặt vào bể kính nhìn chăm chăm vào đầu ngài cá voi; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L129</summary>

```text
HÌNH L129 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chính xác anh bạn cú mèo ạ! Nhưng tôi thì chẳng việc gì phải căng thẳng cả, vì tôi bận thực hiện một nhiệm vụ vĩ đại hơn nhiều cho cả đoàn tàu và hành tinh này!". Bố cục: quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây mỉm cười hiền từ, vẫy nhẹ chiếc vây khổng lồ làm làn nước gợn sóng lấp lánh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L13</summary>

```text
HÌNH L13 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chà, một màn ảo thuật kinh điển ngay giữa không gian khép kín. Không ai có thể nhảy xuống đoàn tàu đang chạy hết tốc lực giữa bão tuyết cả.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bước tới bên chiếc bệ nhung trống rỗng, dùng kính lúp soi kỹ từng mảnh pha lê nhỏ li ti trên tấm thảm đỏ.
```
</details>

<details><summary>L130</summary>

```text
HÌNH L130 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ít ai biết rằng, một sinh vật nặng hàng trăm tấn như ngài lại đóng vai trò như một chiếc máy bơm oxy thầm lặng cho toàn bộ Trái Đất!". Bố cục: Toàn cảnh đại dương xanh thẳm với ánh nắng mặt trời rọi xuống đàn sinh vật phù du li ti phát sáng lấp lánh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L131</summary>

```text
HÌNH L131 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Công trình 5 2010 của Roman và McCarthy gọi đó là hiện tượng Bơm Sinh Học Cá Voi!". Bố cục: Sơ đồ Bơm Sinh Học: quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây lặn sâu ăn mồi rồi trồi lên mặt nước thải ra luồng dưỡng chất nuôi tảo biển xanh rì; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L132</summary>

```text
HÌNH L132 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi lặn xuống tầng nước sâu tối tăm săn mồi rồi ngoi lên mặt nước thở, cá voi thải ra lượng phân lỏng cực kỳ giàu chất sắt và nitơ!". Bố cục: Những đám mây dưỡng chất màu ngọc bích lan tỏa trên tầng mặt biển đầy ánh nắng, thu hút hàng tỷ vi tảo; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L133</summary>

```text
HÌNH L133 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nguồn phân bón tự nhiên vô giá đó kích thích thực vật phù du sinh sôi nảy nở bùng nổ, hấp thụ khí các-bô-níc và tạo ra hàng trăm ngàn tấn oxy cho bầu khí quyển!". Bố cục: Thực vật phù du xanh tươi tỏa ra hàng loạt bong bóng oxy tinh khiết bay lên bầu trời xanh ngắt; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L134</summary>

```text
HÌNH L134 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa dừng lại ở đó đâu thám tử! Ngài thử nhìn xem tại sao một khối cơ thể khổng lồ như tôi lại nhịn thở dưới đáy biển lâu tới vậy mà không bị chuột rút!". Bố cục: quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây xoay nhẹ sườn để lộ ánh sáng X-quang đỏ thẫm rực rỡ dọc theo những bó cơ bắp vĩ đại; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L135</summary>

```text
HÌNH L135 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bí mật nằm ở loại đạm myoglobin dự trữ oxy trong cơ bắp của cá voi có nồng độ cao gấp 10 lần so với cơ bắp con người!". Bố cục: Cận cảnh thớ cơ quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây chứa hàng triệu phân tử myoglobin phát sáng màu đỏ ngọc tích trữ oxy; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L136</summary>

```text
HÌNH L136 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Lượng oxy dự trữ khổng lồ đó biến cơ bắp của tôi thành hàng trăm bình dưỡng khí dự phòng giúp tôi bơi băng qua hành trình di cư 16.000km mỗi 5!". Bố cục: Bản đồ hải trình cổ điển vẽ đường di cư dài mười sáu ngàn cây số của quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây từ vùng cực tới xích đạo; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L137</summary>

```text
HÌNH L137 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cộng thêm hàng trăm tấm sừng hàm cấu tạo từ chất keratin liên tục mọc dài như tấm rèm lọc mồi khổng lồ, tôi hoàn toàn tự cung tự cấp suốt chuyến đi dài!". Bố cục: Cận cảnh hàng tấm sừng hàm keratin của quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây xếp thẳng tắp như chiếc lược vàng khổng lồ lọc dòng nước biển; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L138</summary>

```text
HÌNH L138 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã quý ngài đại dương! Tôi còn thấy trên hồ sơ y tế của ngài ghi nhận một hiện tượng kỳ lạ khác về bộ khung xương khổng lồ dưới đáy biển!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối lật sang trang cuối hồ sơ bệnh án của ngài cá voi, chỉ kính lúp vào bản vẽ bộ xương màu xanh phát quang.
```
</details>

<details><summary>L139</summary>

```text
HÌNH L139 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi 1 con cá voi xanh già yếu qua đời và chìm xuống đáy biển sâu hàng ngàn mét, cơ thể nó không hề biến mất vô nghĩa mà tạo thành một ốc đảo sự sống kéo dài cả thế kỷ!". Bố cục: Bộ xương khổng lồ của cá voi nằm yên bình dưới đáy đại dương tối thẫm, phát sáng rực rỡ hệ sinh thái sinh vật biển sâu xung quanh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L14</summary>

```text
HÌNH L14 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thưa ngài thám tử, tất cả 10 vị khách VIP đều khẳng định mình không rời khỏi toa suốt 30 giây mất điện! Họ đều đang la lối đòi xuống tàu!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng vỗ cánh rối rít chỉ tay về phía tấm bảng sơ đồ mười toa tàu hơi nước Art Deco khung mạ vàng treo trên giá đồng thau, gắn mười thẻ hồ sơ hành khách và sợi chỉ đỏ nối manh mối (không có chữ, không có số) treo sơ đồ mười toa tàu; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L140</summary>

```text
HÌNH L140 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Giới khoa học gọi hiện tượng kỳ diệu ấy là Whale Fall — nơi hàng trăm loài sinh vật đáy biển sống sót qua nhiều thế hệ nhờ nguồn dinh dưỡng từ xác cá voi!". Bố cục: Hàng chục loài cua, giun biển và cá đáy sâu tụ tập quanh khung xương cá voi tạo thành khu vườn đại dương rực rỡ sắc màu; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L141</summary>

```text
HÌNH L141 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngay cả trong lúc sống hay khi nằm lại dưới đáy vực, loài cá voi xanh vẫn nuôi sống cả một thế giới bao quanh mình!". Bố cục: quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây nhắm mắt mỉm cười thanh thản trong làn nước xanh thẫm ấm áp, ánh đèn chùm hắt xuống lấp lánh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L142</summary>

```text
HÌNH L142 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không chỉ hiền lành, ngài còn là ân nhân thầm lặng của bầu khí quyển. Và với bể kính khóa kín từ bên ngoài, ngài có chứng cứ ngoại phạm tuyệt đối!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối ghi chép nhanh vào sổ tay rồi gạch chéo nhẹ nhàng bên cạnh hồ sơ của ngài Cá Voi Xanh trên bảng sơ đồ mười toa tàu hơi nước Art Deco khung mạ vàng treo trên giá đồng thau, gắn mười thẻ hồ sơ hành khách và sợi chỉ đỏ nối manh mối (không có chữ, không có số).
```
</details>

<details><summary>L143</summary>

```text
HÌNH L143 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng khoan đã... vừa rồi trong lúc trò chuyện với ngài, tôi bỗng nghe thấy tiếng cãi vã ầm ĩ vọng tới từ phía Toa Số Bốn!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chợt khựng lại, xoay đầu lắng nghe những tiếng la hét và tiếng đĩa sứ rơi loảng xoảng phía cuối hành lang.
```
</details>

<details><summary>L144</summary>

```text
HÌNH L144 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chết rồi thám tử ơi! Mấy vị khách kia đang tụ tập ở Toa Ăn Uống và bắt đầu tố cáo lẫn nhau ầm trời rồi! Mau chạy sang đó can ngăn kẻo vỡ hết bát đĩa!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng vỗ cánh bay loạn xạ dọc hành lang thảm đỏ, tay giữ chặt chiếc mũ kê-pi trên đầu; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L145</summary>

```text
HÌNH L145 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngài Thám Tử còn nhắc thêm một chi tiết ít người để ý: nhịp tim của cá voi xanh khi lặn sâu có thể hạ xuống chỉ còn 4 đến 8 nhịp mỗi phút!". Bố cục: Biểu đồ nhịp tim Art Deco vàng kim đập chậm rãi bên cạnh hình ảnh quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây lặn sâu trong làn nước xanh thẫm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L146</summary>

```text
HÌNH L146 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cơ chế tiết kiệm oxy đỉnh cao này cho phép gã khổng lồ giữ bình tĩnh tuyệt đối giữa đại dương sâu thẳm suốt hàng chục phút mà không cần ngoi lên thở.". Bố cục: quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây nhắm mắt thư thái trong khoang nước kính, bong bóng khí nhỏ xíu bay lên chậm rãi dưới ánh đèn vàng.
```
</details>

<details><summary>L147</summary>

```text
HÌNH L147 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nghe vậy, bác Trưởng Tàu Tê Giác liền đùa rằng giá như bác cũng giảm được nhịp tim xuống còn 5 nhịp lúc kiểm tra vé thì đỡ hồi hộp biết bao!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng ôm ngực thở phào cười tít mắt, làm chiếc cúc áo đồng thau lấp lánh dưới ánh đèn toa tàu.
```
</details>

<details><summary>L148</summary>

```text
HÌNH L148 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tuyệt vời! Trong trinh thám cổ điển, không có lúc nào kẻ có tật giật mình dễ lộ sơ hở hơn là trong một bữa tối hỗn loạn! Đi thôi!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đẩy gọng kính lúp, sải bước dài lao thẳng về phía cánh cửa mạ vàng của Toa Ăn Uống!
```
</details>

<details><summary>L149</summary>

```text
HÌNH L149 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cánh cửa Toa Ăn Uống vừa bật mở, một cảnh tượng hỗn loạn chưa từng thấy bày ra ngay trước mắt ngài Thám Tử Cổ Điển!". Bố cục: Toàn cảnh Toa Ăn Uống sang trọng thập niên 1930 với đèn chùm pha lê, bàn trải khăn trắng, các loài vật đang tranh cãi ầm ĩ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L15</summary>

```text
HÌNH L15 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không ai được phép rời đi khi vụ án chưa khép lại. Bởi vì chú sóc hoạt hình tinh nghịch chắc chắn đang ngồi ngay giữa 10 vị khách thượng lưu kia!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối xoay người nhìn dọc hành lang dài hun hút, ánh mắt quét qua mười cánh cửa gỗ sồi đóng kín.
```
</details>

<details><summary>L150</summary>

```text
HÌNH L150 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thay vì thưởng thức món súp nóng hổi dưới ánh nến vàng, các hành khách VIP đang đứng bật cả dậy, chỉ trỏ tố cáo lẫn nhau không ngớt!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đứng ngay ngưỡng cửa, một tay giữ vành mũ phớt, ánh mắt nửa ngạc nhiên nửa thích thú quan sát đám đông.
```
</details>

<details><summary>L151</summary>

```text
HÌNH L151 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trưởng tàu đâu rồi?! Tôi yêu cầu thiết lập ngay chế độ nữ quyền trên chuyến tàu này! Tên trộm chắc chắn là một gã đực yếu đuối nào đó đang run sợ!". Bố cục: bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực đứng hẳn lên chiếc ghế nhung, vương miện vàng lệch sang một bên, tay gõ thìa bạc xuống bàn đầy uy quyền; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L152</summary>

```text
HÌNH L152 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bà trùm Linh Cẩu Đốm vừa dứt lời, cả bàn ăn bỗng im bặt rồi quay phắt sang nhìn... công tử Tắc Kè Hoa ngồi ở góc cửa sổ!". Bố cục: Tất cả các con vật cùng quay đầu nhìn chằm chằm về phía góc bàn, nơi công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu đang ngồi cứng đờ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L153</summary>

```text
HÌNH L153 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mỗi khi một ánh mắt nghi ngờ lia tới, lớp da của công tử Tắc Kè Hoa lại chớp nháy đổi màu loạn xạ từ xanh lam sang cam chói rồi đỏ rực như đèn tín hiệu giao thông!". Bố cục: công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu toát mồ hôi hột, hai mắt tháp pháo xoay vòng vòng hai hướng khác nhau, da phát sáng bảy sắc cầu vồng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L154</summary>

```text
HÌNH L154 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tôi không có lấy! Tôi chỉ... tôi chỉ đang chỉnh màu cho hợp với rèm cửa thôi mà! Sao mọi người cứ nhìn tôi chằm chằm thế?!". Bố cục: công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu giơ hai bàn tay kìm lên phân trần đầy oan ức, chiếc cà vạt đen công sở xộc xệch sang một bên; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L155</summary>

```text
HÌNH L155 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã! Có kẻ đang cố tình lẩn trốn dưới gầm bàn ăn kia kìa! Bắt lấy quả bóng gai... à nhầm quả bóng vảy nâu đang lăn tròn kia lại!". Bố cục: võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác chỉ vây xuống gầm bàn trải khăn trắng, nơi một khối cầu tròn xoe đang lăn lóc qua lại giữa các chân ghế; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L156</summary>

```text
HÌNH L156 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hóa ra là Đặc vụ Tê Tê! Cứ mỗi lần nghe tiếng người hỏi cung dồn dập, anh chàng rụt rè này lại tự động cuộn tròn thành quả bóng giáp lăn dọc lối đi!". Bố cục: đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa cuộn tròn kín mít thành quả bóng vảy nâu bóng loáng lăn lông lốc trên sàn thảm đỏ né tránh ánh nhìn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L157</summary>

```text
HÌNH L157 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Xin lỗi... tôi không cố ý va vào chân bàn đâu... tôi chỉ bị giật mình khi nghe tiếng gõ thìa của bà trùm thôi mà!". Bố cục: đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa thò nhẹ cái đầu đội đèn pin mỏ ra khỏi lớp vảy, ánh mắt rụt rè liếc nhìn mọi người rồi lại rụt vào; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L158</summary>

```text
HÌNH L158 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đúng lúc đó, một tờ giấy ghi chú bị vo tròn bất ngờ bay vèo tới rơi trúng ngay chiếc tách trà của võ sĩ Cá Mập Trắng!". Bố cục: võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác giật bắn người nhìn tờ giấy rơi vào tách trà, vây ngực ôm chặt chiếc đai vô địch vàng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L159</summary>

```text
HÌNH L159 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chỉ một câu đùa ác ý ghi trên giấy: Nghe đồn 2 chị em Cá Voi Sát Thủ ở Mega 4 vừa mua vé lên tàu ở ga tiếp theo đấy!". Bố cục: Cận cảnh mảnh giấy nhắn có vẽ bóng hai chú cá voi sát thủ hài hước, khiến võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác mắt trợn tròn kinh hãi; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L16</summary>

```text
HÌNH L16 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy điểm mặt từng nghi phạm đang có mặt trên chuyến tàu định mệnh tối nay xem chúng ta đang đối đầu với những bộ óc quái kiệt nào!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối giơ ngón tay trỏ gõ nhẹ lên bảng sơ đồ mười toa tàu hơi nước Art Deco khung mạ vàng treo trên giá đồng thau, gắn mười thẻ hồ sơ hành khách và sợi chỉ đỏ nối manh mối (không có chữ, không có số), từng hồ sơ chân dung mười hành khách lần lượt sáng lên.
```
</details>

<details><summary>L160</summary>

```text
HÌNH L160 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cái gì?! Cho tôi đổi toa! Cho tôi xuống ga ngay lập tức! Tôi thà nhảy xuống đống tuyết kia còn hơn đi chung tàu với 2 kẻ moi gan đó!". Bố cục: võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác nhảy dựng lên ôm vội chiếc va-li da đòi lao ra cửa toa, khiến bàn ăn nghiêng ngả chao đảo; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L161</summary>

```text
HÌNH L161 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa kịp dứt tiếng ồn ào, bên kia bàn ăn, ngài Rắn Hổ Mang Chúa và tên Rồng Komodo lại bắt đầu đấu khẩu nảy lửa về thực đơn tối nay!". Bố cục: ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc dựng cổ lườm tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh đang ngồi khoanh tay cạnh đĩa bít-tết, không khí căng như dây đàn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L162</summary>

```text
HÌNH L162 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Này gã thằn lằn đeo cà vạt đỏ, món sườn cừu nóng hổi ngon thế mà ngươi không thèm đụng đũa là có ý khinh thường đầu bếp hoàng gia à?!". Bố cục: ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc giơ chiếc gậy vàng chỉ vào chiếc đĩa sứ trắng tinh còn nguyên vẹn trước mặt tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L163</summary>

```text
HÌNH L163 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khinh thường cái đầu ngươi ấy! Ta chỉ là người biết tiết kiệm năng lượng, chứ đâu phải loại ăn cả đồng loại như ai kia!". Bố cục: tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh nhếch mép đáp trả đầy châm biếm, chiếc thẻ số 16 trước ngực lắc nhẹ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L164</summary>

```text
HÌNH L164 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cả 2 bên chuẩn bị lao vào tranh luận xem ai mới là kẻ nước màu lạnh thông minh hơn thì 1 tiếng còi đồng thau vang dội cắt ngang tất cả!". Bố cục: Tiếng sóng âm vàng rực phát ra từ chiếc còi đồng thau khiến mọi hành khách lập tức đứng sững lại; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L165</summary>

```text
HÌNH L165 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đủ rồi! Toàn thể quý vị hãy ngồi xuống vị trí ngay lập tức! Nếu còn ai gây rối, tôi sẽ coi người đó là đồng phạm tiêu hủy hiện trường!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối rút chiếc còi đồng thau thổi một hồi dài đanh thép, âm thanh vang dội khiến cả toa ăn uống lập tức nín lặng.
```
</details>

<details><summary>L166</summary>

```text
HÌNH L166 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mọi người tưởng cãi cọ ầm ĩ là có thể che mắt được thám tử sao? Trái lại, trong lúc hỗn loạn vừa rồi, tôi đã nhìn thấy 3 chi tiết cực kỳ đắt giá!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chậm rãi đi dọc lối đi giữa hai dãy bàn, gõ nhẹ đầu tẩu gỗ lên mép bàn trải khăn trắng.
```
</details>

<details><summary>L167</summary>

```text
HÌNH L167 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thứ nhất: Tên Rồng Komodo ở đầu bàn kia suốt nãy giờ không hề động đũa tới miếng thịt bít-tết nào, chỉ thè lưỡi ngửi mùi lưu huỳnh từ ống thông gió!". Bố cục: tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh thắt cà vạt đỏ sậm ngồi khoanh tay bình thản ở đầu bàn, đĩa thức ăn trước mặt vẫn còn nguyên vẹn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L168</summary>

```text
HÌNH L168 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thứ 2: Ngài Cá Mập Megalodon dù ngồi trong bể kính nối liền toa sau nhưng liên tục dùng cặp kính tím quan sát thái độ của từng người qua vách ngăn!". Bố cục: bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực lơ lửng sau khung cửa kính tròn cuối toa ăn uống, ánh sáng tím từ cặp kính quét qua bàn ăn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L169</summary>

```text
HÌNH L169 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và thứ 3: Khi đèn vụt tắt, tại sao 0 ai nghe thấy tiếng vỗ cánh của Phi công Đại Bàng Harpy hay tiếng bước chân nặng nề của loài nào khác?". Bố cục: phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm đậu trên thanh đồng thau gần trần toa, mũ phi công kéo sụp xuống, ánh mắt sắc lạnh nhìn xuống bàn ăn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L17</summary>

```text
HÌNH L17 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nghi phạm số một tại Toa Khoang Vàng: Ngài Rắn Hổ Mang Chúa khoác áo nhung đỏ, kẻ có thể phát ra tiếng gầm trầm đục như thú dữ có vú!". Bố cục: ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc ngồi vắt vẻo trên ghế bành bọc nhung đỏ, cổ dựng cao kiêu hãnh, ánh mắt sắc lẹm liếc qua kính lúp; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L170</summary>

```text
HÌNH L170 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "À, tôi biết tại sao tên Rồng Komodo không thèm đụng đũa rồi thám tử ạ! Chắc chắn là hắn đã lén ăn no nê ở toa hàng hóa trước khi tàu chạy!". Bố cục: bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực nhếch mép cười khẩy chỉ thẳng ngón tay về phía tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh đang đeo thẻ số 16 trước ngực; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L171</summary>

```text
HÌNH L171 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Quý bà đừng vội quy chụp. Sự thật là hệ thống trao đổi chất kỳ lạ của gã này khiến hắn có thể nhịn ăn cả tháng trời mà vẫn khỏe như vâm!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối quay sang nhìn thẳng vào tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh, ra hiệu mời gã rời khỏi bàn ăn để bước sang Toa Số Năm thẩm vấn riêng.
```
</details>

<details><summary>L172</summary>

```text
HÌNH L172 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vua Rồng vừa nghe tới chuyện nghi ngờ liền khịt mũi cười khẩy, rồi kể luôn bí quyết giữ nhiệt cực kỳ tiết kiệm năng lượng ngoài đảo núi lửa nắng gắt.". Bố cục: tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh khoanh tay trước ngực, hơi ưỡn chiếc áo vest da nâu với nụ cười nhếch mép đầy tự tin.
```
</details>

<details><summary>L173</summary>

```text
HÌNH L173 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Là động vật nước màu lạnh, ban ngày Rồng Komodo phơi nắng dưới tán cây thưa, còn đêm xuống chúng đào hang sâu tới 2 mét dưới đất để giữ ấm cơ thể.". Bố cục: Mặt cắt ngang một chiếc hang đất sâu dưới rễ cây nhiệt đới nơi chú Rồng cuộn tròn ngủ ấm áp; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L174</summary>

```text
HÌNH L174 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ chiếc hang đất cách nhiệt tuyệt vời ấy, nhịp tim của chúng giảm chậm lại suốt đêm dài, giúp tiết kiệm lượng calo đáng kinh ngạc cho cả tuần lễ sau đó.". Bố cục: Sơ đồ nhiệt kế màu cam ấm áp bên trong lòng hang đối lập với bầu trời đêm xanh thẫm bên ngoài; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L175</summary>

```text
HÌNH L175 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa dừng ở đó, khứu giác của Vua Rồng còn vận hành bằng chiếc lưỡi chẻ đôi liên tục thè ra thụt vào để bắt phân tử mùi từ xác động vật cách xa hàng cây số.". Bố cục: Cận cảnh chiếc lưỡi vàng dài chẻ đôi chạm nhẹ vào cơ quan Jacobson trên vòm miệng để phân tích hướng gió; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L176</summary>

```text
HÌNH L176 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngài Hổ Mang Chúa ngồi bàn bên cạnh nghe xong liền gật gù công nhận đồng nghiệp bò sát có bộ radar mũi quá đỉnh, nhưng vẫn lẩm bẩm chê ông bạn ăn uống hơi bừa bãi.". Bố cục: ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc nhướng mày nâng tách trà đen, liếc sang tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh với vẻ mặt vừa nể phục vừa hơi e dè.
```
</details>

<details><summary>L177</summary>

```text
HÌNH L177 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thám Tử Cáo Đỏ gõ nhẹ tẩu thuốc lên mép bàn, nhắc khéo rằng bất kỳ ai sở hữu khứu giác nhạy bén từ xa đều có thể đánh hơi được mùi kim loại quý trong két sắt.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nheo mắt nhìn xoáy vào tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh, tay gõ nhịp nhẹ trên mặt bàn gỗ sồi bóng loáng.
```
</details>

<details><summary>L178</summary>

```text
HÌNH L178 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không chỉ có chiếc mũi siêu hạng, rùa biển và cá sấu ngồi cùng bàn ăn cũng phải dè chừng tốc độ chạy nước rút ngắn của Rồng Komodo lên tới 20 cây số một giờ.". Bố cục: Hình minh họa Rồng Komodo lao nhanh trên bãi cát vàng đảo núi lửa với bụi đất tung mù mịt; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L179</summary>

```text
HÌNH L179 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đáng nể hơn, Rồng Komodo có hệ thống miễn dịch cực kỳ bền bỉ, mang trong nước màu các phân tử kháng khuẩn tự nhiên giúp vết thương mau lành dù sống ở môi trường khắc nghiệt.". Bố cục: Sơ đồ kính hiển vi Art Deco mô phỏng các tế bào miễn dịch ánh vàng bảo vệ cơ thể bò sát khổng lồ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L18</summary>

```text
HÌNH L18 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nghi phạm số 2 tại Toa Đầm Lầy: Gã Cá Sấu Nước Mặn mặc giáp thép, kẻ ngủ bằng 1/2 bộ não nhưng vẫn mở trừng một mắt canh chừng cả đêm!". Bố cục: gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần nằm tựa lưng vào ghế da đinh tán, một mắt nhắm nghiền còn mắt kia mở to trừng trừng đầy cảnh giác; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L180</summary>

```text
HÌNH L180 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nghe vậy, Vua Rồng lập tức vênh mặt tự hào rồi làm một ngụm súp nóng, nhưng lại suýt sặc vì chiếc mũ phớt của bác Trưởng Tàu vô tình rơi xuống mép bàn.". Bố cục: tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh giật mình suýt đánh rơi thìa súp bạc khi chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng lúng túng nhặt chiếc mũ vừa trượt tay.
```
</details>

<details><summary>L181</summary>

```text
HÌNH L181 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thám Tử Cáo Đỏ mỉm cười ghi thêm một dòng vào sổ: sức khỏe dẻo dai như thép và khứu giác từ xa khiến Vua Rồng trở thành ứng viên sáng giá cho màn trộm đồ đêm nay!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối khép cuốn sổ tay bọc da nâu, đứng bật dậy chỉnh lại cổ áo vest kẻ sọc tinh tế.
```
</details>

<details><summary>L182</summary>

```text
HÌNH L182 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mời quý vị hành khách khác tiếp tục dùng súp tráng miệng. Riêng anh bạn Rồng Komodo, xin mời theo tôi sang Khoang Hơi Nóng Lưu Huỳnh!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối khẽ cúi người mở cánh cửa nối sang Toa Số Năm, nơi làn hơi nóng khô hắt ra rực rỡ sắc cam vàng.
```
</details>

<details><summary>L183</summary>

```text
HÌNH L183 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Những bí mật về chiếc áo giáp xích xương ẩn dưới lớp da sần sùi và thói quen ăn uống tiết kiệm đến khó tin sắp được phơi bày ngay sau đây!". Bố cục: Cánh cửa Toa Số Năm khép lại, bên trong khung cảnh vùng đảo núi lửa khô nóng thu nhỏ hiện ra mờ ảo dưới ánh đèn vàng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L184</summary>

```text
HÌNH L184 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Toa Số Năm nóng rực như một phòng xông hơi giữa vùng đảo núi lửa khô cằn, đối lập hoàn toàn với cơn bão tuyết đang gầm rú ngoài khung cửa sổ.". Bố cục: Khoang tàu thiết kế mô phỏng đảo đá núi lửa với đèn sưởi màu hổ phách ấm áp, tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh nằm dài trên tảng đá nhân tạo; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L185</summary>

```text
HÌNH L185 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tên Rồng Komodo nới lỏng chiếc cà vạt đỏ sậm, thẻ số 10 6 lủng lẳng trước ngực, chậm rãi nhìn ngài Thám Tử Cổ Điển bước vào.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối rút chiếc khăn tay lau nhẹ mồ hôi trên trán, kéo ghế ngồi xuống đối diện nghi phạm số bốn.
```
</details>

<details><summary>L186</summary>

```text
HÌNH L186 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nào anh bạn thằn lằn khổng lồ. Trong Toa Ăn Uống vừa rồi, mọi người đều ăn ngấu nghiến, riêng anh không thèm chạm vào bất kỳ món nào!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối gõ nhẹ kính lúp lên mặt bàn đá, ánh mắt dò xét chuyển động chậm rãi của chiếc lưỡi vàng.
```
</details>

<details><summary>L187</summary>

```text
HÌNH L187 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Có phải vì anh vừa nuốt xong một món đồ cứng bằng pha lê hoặc kim loại tại toa trung tâm nên mới no ngang như vậy không?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nghiêng người về phía trước, giọng nói trầm thấp đầy chất vấn.
```
</details>

<details><summary>L188</summary>

```text
HÌNH L188 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thám tử quá khen rồi! Thực ra chẳng cần ăn trộm viên ngọc gì cả, bình thường cả 5 tôi cũng chỉ cần ăn vài bữa là đủ sống khỏe re rồi!". Bố cục: tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh khẽ nhếch mép cười, vỗ nhẹ vào cái bụng phẳng lì đầy tự tin; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L189</summary>

```text
HÌNH L189 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chính xác là công trình nghiên cứu kinh điển của nhà sinh vật học Walter Auffenberg 5 1981 đã ghi nhận điều khó tin này!". Bố cục: Cuốn sổ ghi chép thực địa cổ điển bìa da nâu mở ra bản đồ đảo Komodo cùng biểu đồ bữa ăn thưa thớt theo năm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L19</summary>

```text
HÌNH L19 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nghi phạm số 3 tại Toa Đáy Vực: Quý ngài Cá Voi Xanh to lớn quá khổ, mang theo cả cuốn nhật ký stress lịch sử giấu kín bên trong ống tai!". Bố cục: quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây chiếm trọn cả một toa bể kính khổng lồ, dải điện tâm đồ xanh lam nhấp nháy dọc sườn đầy bí ẩn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L190</summary>

```text
HÌNH L190 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ tốc độ trao đổi chất cực thấp của loài bò sát biến nhiệt, 1 con Rồng Komodo trưởng thành chỉ cần ăn khoảng 12 bữa lớn trong suốt một 5!". Bố cục: Lịch năm gồm mười hai trang tháng hiện lên, mỗi tháng chỉ đánh dấu đúng một biểu tượng bữa ăn cho tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L191</summary>

```text
HÌNH L191 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tức là trung bình cả tháng trời nó chỉ cần nạp năng lượng đúng 1 lần, sau đó nằm phơi nắng tiêu hóa từ từ mà chẳng hề sụt cân!". Bố cục: tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh nằm khoanh tay phơi mình dưới ánh đèn sưởi hổ phách, đồng hồ đo năng lượng chỉ mức tiêu thụ cực thấp; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L192</summary>

```text
HÌNH L192 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "So với các loài thú ăn thịt nước màu nóng phải săn mồi liên tục để giữ thân nhiệt, Komodo tiết kiệm được tới gần 90% năng lượng sống!". Bố cục: Đồ thị so sánh cột năng lượng khổng lồ của hổ sư tử với cột năng lượng nhỏ xíu tiết kiệm của tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L193</summary>

```text
HÌNH L193 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nghe hợp lý đấy. Nhưng tôi còn phát hiện trên kính tủ đựng ngọc tại hiện trường có dấu vết trầy xước rất sâu, cứ như bị va đập bởi một bộ giáp kim loại cứng!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đứng dậy, dùng đầu tẩu gỗ gõ nhẹ lên lớp da sần sùi ở bả vai và đầu của tên rồng.
```
</details>

<details><summary>L194</summary>

```text
HÌNH L194 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cốp! Cốp! Tiếng va chạm phát ra đanh gọn chẳng khác nào gõ vào tấm gỗ cứng hay bộ áo giáp xích của hiệp sĩ trung cổ!". Bố cục: Cận cảnh đầu ngón tay và chiếc kính lúp đồng thau của ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chạm vào lớp da vảy nổi u cứng cáp của tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh.
```
</details>

<details><summary>L195</summary>

```text
HÌNH L195 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Quý vị hành khách đừng lầm tưởng lớp da sần sùi kia chỉ là vảy mềm thông thường. Năm 2019, nhóm nghiên cứu của Maisano đã chụp cắt lớp vi tính và phát hiện ra một kỳ quan!". Bố cục: Hình ảnh quét cắt lớp 3D cổ điển hộp sọ và cổ tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh hiện lên hàng ngàn mảnh xương nhỏ hình hoa thị đan kín; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L196</summary>

```text
HÌNH L196 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bên dưới lớp da của Rồng Komodo trưởng thành là hàng ngàn tấm xương nhỏ li ti gọi là osteoderms đan xen chặt chẽ như một bộ áo giáp xích tự nhiên!". Bố cục: Phóng đại lớp da của tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh tách làm hai tầng: lớp vảy ngoài và lớp áo giáp xích xương dày đặc bên dưới; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L197</summary>

```text
HÌNH L197 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các mảnh xương hình hoa thị và hình sao này bao phủ kín từ đỉnh đầu, cổ cho tới 4 chân, giúp nó chống lại những cú cắn xé chí mạng từ chính đồng loại của mình!". Bố cục: Hai chú tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh hoạt hình đang đùa giỡn húc vào nhau, các mảnh giáp xương phát sáng vàng bảo vệ an toàn tuyệt đối; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L198</summary>

```text
HÌNH L198 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Điều kỳ lạ là những con non mới nở hoàn toàn không có bộ giáp xích xương này; chúng chỉ mọc dần lên khi đạt độ tuổi trưởng thành để bước vào những cuộc tranh giành lãnh thổ!". Bố cục: So sánh chú rồng con da trơn nhẵn bên trái và gã tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh trưởng thành bọc giáp xích xương lấp lánh bên phải; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L199</summary>

```text
HÌNH L199 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chà, không có giáp xương khi còn nhỏ thì mấy chú rồng con làm sao sống sót nổi trước chính những gã hàng xóm khổng lồ háu đói như anh?". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng ló đầu qua ô cửa kính tròn trên cánh cửa toa, đôi mắt cú mèo tròn xoe tò mò; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L20</summary>

```text
HÌNH L20 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nghi phạm số 4 tại Toa Lưu Huỳnh: Tên Rồng Komodo thắt cà vạt đỏ sậm, kẻ mặc sẵn áo giáp xích xương dưới da và chỉ ăn 12 bữa mỗi 5!". Bố cục: tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh ngồi khoanh tay trên ghế bọc da, lưỡi vàng thè nhẹ dò xét không khí xung quanh đầy tính toán; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L200</summary>

```text
HÌNH L200 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ồ, câu hỏi hay đấy anh bạn trưởng tàu! Lũ nhóc đó không chỉ trèo lên ngọn cây cao trốn đâu, chúng còn dùng một chiêu ngụy trang có mùi hơi... khó ngửi một chút!". Bố cục: tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh bật cười khà khà, chỉ tay xuống bức ảnh hồ sơ thời thơ ấu của mình treo trên tường toa; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L201</summary>

```text
HÌNH L201 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi chưa kịp leo lên cây mà gặp đồng loại to lớn đi ngang qua, rồng Komodo con sẵn sàng lăn mình vào đống phân tươi để bôi kín khắp cơ thể!". Bố cục: Chú rồng con hoạt hình tinh nghịch nhảy ùm vào bãi bùn nâu có biển cảnh báo mùi hôi, che mũi lén nhìn xung quanh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L202</summary>

```text
HÌNH L202 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mùi hôi thối nồng nặc đó khiến những gã rồng trưởng thành tưởng nhầm là đồ bỏ đi nên ngoảnh mặt bước qua không thèm ăn thịt! Một màn thoát chết tuy hơi mất vệ sinh nhưng hiệu quả tuyệt đối!". Bố cục: Gã tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh trưởng thành bịt mũi quay đi vẻ mặt chê bai, giúp chú rồng con thở phào nhẹ nhõm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L203</summary>

```text
HÌNH L203 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã! Tôi còn thấy trong góc phòng anh đặt một chiếc xô nhựa, vài đôi giày cũ và một quả bóng vải! Một gã sát thủ nước màu lạnh lại thích chơi đồ chơi sao?!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chỉ kính lúp vào góc phòng toa năm, nơi nằm lăn lóc mấy món đồ chơi kỳ lạ chẳng hợp phong cách rồng đảo chút nào.
```
</details>

<details><summary>L204</summary>

```text
HÌNH L204 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "À, các nhà khoa học hành vi động vật từng ghi nhận chúng tôi cực kỳ thích chơi đùa với vật thể lạ trong điều kiện nuôi nhốt, thậm chí còn nhận ra mặt từng người chăm sóc!". Bố cục: tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh vui vẻ đẩy nhẹ quả bóng vải bằng mũi, ánh mắt lộ vẻ thông minh tinh nghịch hiếm thấy; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L205</summary>

```text
HÌNH L205 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Kèm theo đó, 2 nhánh đầu lưỡi chẻ đôi của chúng tôi hoạt động như bộ cảm biến lập thể: nhánh trái và nhánh phải đo độ đậm nhạt mùi hương độc lập để biết chính xác hướng đi của con mồi!". Bố cục: Sơ đồ đầu lưỡi chẻ đôi của tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh bắt hai luồng sóng mùi hương bên trái và bên phải dẫn vào cơ quan Jacobson trên vòm miệng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L206</summary>

```text
HÌNH L206 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đúng là nghệ thuật sinh tồn vừa thông minh vừa không ngại bẩn! Tuy nhiên, quay lại vụ án tối nay: anh có bộ giáp xích xương cứng thật, nhưng khi kiểm tra kỹ dấu vết cạnh tủ kính...". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mở cuốn sổ tay lật lại bản phác họa dấu chân tại hiện trường toa trung tâm để đối chiếu.
```
</details>

<details><summary>L207</summary>

```text
HÌNH L207 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vết trầy trên bệ nhung lại nằm ở độ cao sát sàn và tạo thành những vết răng cưa hình tam giác cực kỳ sắc bén, hoàn toàn không khớp với dấu chân của anh!". Bố cục: Hình đối chiếu dấu chân xòe rộng của tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh bên cạnh vết cắt tam giác sắc lẹm trên mặt gỗ hiện trường; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L208</summary>

```text
HÌNH L208 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thêm nữa, nhiệt độ lạnh buốt ở hành lang toa trung tâm khiến tốc độ di chuyển của loài bò sát nặng nề như anh giảm đi rõ rệt trong bóng tối.". Bố cục: tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh khẽ gật đầu đồng tình, kéo lại chiếc cà vạt đỏ rồi tựa lưng vào tảng đá sưởi ấm áp; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L209</summary>

```text
HÌNH L209 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vậy là hung thủ không phải ngài Rắn, không phải gã Cá Sấu, cũng chẳng phải anh bạn Komodo này. Vậy vết cắt hình tam giác sắc lẹm kia từ đâu ra?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nhíu mày gõ nhẹ lên mặt kính đồng hồ quả quýt, ánh mắt hướng thẳng về phía Toa Số Sáu.
```
</details>

<details><summary>L21</summary>

```text
HÌNH L21 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nghi phạm số 5 tại Toa Bảo Tàng: Bá chủ Cá Mập Megalodon, kẻ sống thọ tới 100 5 và có hàm răng chuyên cắt nát xương cá voi!". Bố cục: bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực lừ đừ bơi sau lớp kính cường lực dày cộp của toa bể cổ đại, cặp kính tím lóe sáng lạnh lùng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L210</summary>

```text
HÌNH L210 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vết răng cưa hình tam giác dày cộp... chuyên dùng để cắt xuyên xương sườn cá voi cổ đại... Chẳng lẽ nào hung thủ là bóng ma từ kỷ nguyên hóa thạch?!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bật dậy khỏi ghế đá, sải bước ra hành lang hướng về phía Toa Bảo Tàng Hóa Thạch!
```
</details>

<details><summary>L211</summary>

```text
HÌNH L211 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong ánh sáng mờ ảo của Khoang Hơi Nóng trên Chuyến Tàu Xuyên Đêm, Thám Tử Cáo Đỏ bất ngờ đặt lên bàn một mẫu men răng hóa thạch cổ đại có ánh xà cừ kỳ lạ.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối dùng găng tay trắng nâng chiếc răng tam giác màu xám đen đặt dưới kính lúp đồng thau soi sáng.
```
</details>

<details><summary>L212</summary>

```text
HÌNH L212 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các nhà cổ sinh vật học từng phân tích đồng vị oxy bên trong lớp men răng ấy để đo nhiệt độ cơ thể thực sự của siêu quái thú Megalodon thời tiền sử.". Bố cục: Biểu đồ đường nét Art Deco vàng kim hiển thị các mức đồng vị oxy bên cạnh lát cắt men răng hóa thạch; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L213</summary>

```text
HÌNH L213 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Kết quả cho thấy chúng sở hữu khả năng giữ nhiệt cục bộ, giúp nước màu ở cơ bơi và não bộ luôn ấm hơn nước biển lạnh giá xung quanh tới 7 độ C.". Bố cục: Hình minh họa cắt lớp cơ thể Megalodon với vùng lõi cơ bơi rực đỏ ấm áp giữa làn nước đại dương xanh thẫm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L214</summary>

```text
HÌNH L214 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ cơ thể ấm áp ấy, gã khổng lồ dài bằng cả toa tàu có thể tăng tốc truy đuổi con mồi ở những vùng nước sâu lạnh lẽo mà loài cá nước màu lạnh khác phải bỏ cuộc.". Bố cục: Bóng dáng khổng lồ của bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực lướt vút qua làn nước sâu tối thẫm với vệt bọt khí bạc lấp lánh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L215</summary>

```text
HÌNH L215 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vị khách khổng lồ vừa nghe nhắc tới chuyện bơi nhanh liền vỗ ngực tự hào, làm nước trong bể kính sánh ra ướt cả vạt áo choàng của bác Trưởng Tàu Tê Giác.". Bố cục: bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực cười vang làm sóng nước tràn nhẹ qua thành bể, khiến chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng giật mình lấy khăn tay thấm áo.
```
</details>

<details><summary>L216</summary>

```text
HÌNH L216 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng gã to xác lại quên mất một điểm yếu chí mạng: kích thước đồ sộ khiến mỗi ngày hắn cần tiêu thụ hàng tấn thịt tươi để duy trì lò sưởi sinh học đó!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mỉm cười chỉ tay vào chiếc đĩa rỗng khổng lồ trên bàn ăn toa tàu bên cạnh bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực.
```
</details>

<details><summary>L217</summary>

```text
HÌNH L217 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Phía sau cánh cửa đồng thau nặng nề của Toa Số Sáu, bá chủ đại dương cổ đại Cá Mập Megalodon đang chờ đợi với những bí mật rợn người ngay từ khi còn nằm trong bụng mẹ!". Bố cục: Cánh cửa Toa Số Sáu chạm khắc hình chiếc răng cá mập khổng lồ từ từ mở ra trong ánh sáng tím huyền bí; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L218</summary>

```text
HÌNH L218 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ánh sáng tím huyền bí của Toa Bảo Tàng Hóa Thạch bao trùm lấy không gian ngay khi ngài Thám Tử Cổ Điển bước qua cánh cửa đồng thau.". Bố cục: Toàn cảnh Toa Bảo Tàng Hóa Thạch Art Deco với cột trụ đồng thau, các tủ trưng bày mẫu vật cổ sinh và bể kính tím sâu thẳm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L219</summary>

```text
HÌNH L219 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bơi lượn chậm rãi sau lớp kính cường lực dày 3 lớp là bá chủ đại dương cổ đại: Cá Mập Megalodon với cặp kính tím và mã vạch bảo tàng kẹp bên vây.". Bố cục: bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực bơi lừ đừ ngang qua tấm kính bảo tàng, hàm răng tam giác khổng lồ ánh lên sắc lạnh dưới ánh đèn tím; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L22</summary>

```text
HÌNH L22 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nghi phạm số 6 tại Toa Phóng Viên: Đặc vụ Tê Tê rụt rè, kẻ giấu chiếc lưỡi dài tận xương ức và nuốt cả sỏi đá vào dạ dày để nghiền thức ăn!". Bố cục: đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa thu mình ngồi sát góc ghế, hai tay ôm chặt chiếc ba lô kiểm lâm, đèn pin trên trán hắt sáng yếu ớt; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L220</summary>

```text
HÌNH L220 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chào ngài bá chủ từ thế kỷ Mi-ô-xen. Tại hiện trường toa trung tâm, chúng tôi tìm thấy những vết cắt hình tam giác có răng cưa cực kỳ sắc bén!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đặt bản vẽ dấu vết hiện trường áp sát lên mặt kính bể nước, dùng kính lúp soi thẳng vào hàm răng của ngài Megalodon.
```
</details>

<details><summary>L221</summary>

```text
HÌNH L221 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "0 con dao hay móng vuốt bình thường nào cắt gọn được khung gỗ gụ bọc đồng như thế. Phải chăng ngài đã thò hàm ra ngoài phá tủ kính?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nheo mắt chất vấn đầy nghiêm nghị, chiếc tẩu gỗ gõ nhịp đều đặn trên tay vịn đồng thau.
```
</details>

<details><summary>L222</summary>

```text
HÌNH L222 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thám tử ơi là thám tử, ngài nhìn kỹ lại hình dạng hàm răng của tôi đi rồi hãy kết tội! Răng của tôi không dùng để cạy tủ kính đâu!". Bố cục: bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực nhếch mép cười khẩy để lộ hàng răng tam giác khổng lồ dày cộp, chỉ vây vào mẫu tiêu bản răng trưng bày bên cạnh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L223</summary>

```text
HÌNH L223 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cá mập thời nay có răng mảnh dẻ như lưỡi dao để xé thịt cá nhỏ. Còn răng hình tam giác cân đối và dày cui của tôi được tạo ra cho một mục đích hoàn toàn khác!". Bố cục: Hình so sánh cận cảnh chiếc răng nhọn mảnh của cá mập hiện đại với chiếc răng tam giác dày nặng của bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L224</summary>

```text
HÌNH L224 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chính xác! Nghiên cứu hình thái học 5 2021 của Perez cùng cộng sự đã giải mã thiết kế vũ khí tối thượng này!". Bố cục: Bản vẽ kỹ thuật Art Deco 1930s minh họa lực cắt của chiếc răng tam giác bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực bổ thẳng xuyên qua đốt xương sườn khổng lồ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L225</summary>

```text
HÌNH L225 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Lớp men răng siêu dày kết hợp cạnh răng cưa mịn như lưỡi cưa sắt cho phép Megalodon cắn xuyên qua cả những thanh xương sườn đặc cứng của cá voi cổ đại mà không bị mẻ!". Bố cục: Cận cảnh chiếc răng tam giác cắt ngọt qua khối xương cứng trong phòng thí nghiệm cổ sinh vật học, tia lửa vàng tóe nhẹ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L226</summary>

```text
HÌNH L226 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cùng 5 đó, việc tái dựng lại cột sống hóa thạch gồm 46 đốt sống dài tới 11m tìm thấy tại Bỉ đã gây chấn động giới cổ sinh học!". Bố cục: Bộ khung cột sống hóa thạch dài mười một mét trưng bày trang trọng dọc trần kính Toa Bảo Tàng dưới ánh đèn vàng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L227</summary>

```text
HÌNH L227 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Kích thước đốt sống đồ sộ ấy chứng minh rằng thân hình thật của nó không chỉ to ngang mà còn sở hữu hệ cơ đuôi khỏe gấp nhiều lần để vượt đại dương!". Bố cục: Hình minh họa giải phẫu cơ đuôi vạm vỡ của bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực lướt êm trên bản đồ đại dương cổ đại; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L228</summary>

```text
HÌNH L228 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sức mạnh hủy diệt từ hàm răng tới cột sống thật đáng nể. Thế nhưng, điều khiến tôi tò mò hơn cả lại là hồ sơ tuổi tác trên mã vạch bảo tàng của ngài!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đưa kính lúp soi sát vào tấm thẻ mã vạch gắn trên vây ngực cá mập cổ đại, nét mặt thoáng vẻ kinh ngạc.
```
</details>

<details><summary>L229</summary>

```text
HÌNH L229 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thông thường những kẻ săn mồi khổng lồ sẽ sống rất ngắn vì tốn quá nhiều năng lượng. Ấy thế mà tuổi thọ của ngài lại vượt ngoài mọi dự đoán!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối lật mở cuốn hồ sơ niên đại cổ sinh vật học trên bàn, đối chiếu các vòng tròn đồng tâm trên sụn đốt sống.
```
</details>

<details><summary>L23</summary>

```text
HÌNH L23 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nghi phạm số 7 tại Toa Đấu Trường: Võ sĩ Cá Mập Trắng đeo đai vô địch, kẻ dò tìm nhịp tim con mồi dưới cát bằng dòng điện yếu 1 phần tỷ vôn!". Bố cục: võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác đứng khoanh vây trước khung cửa kính, ánh mắt đảo liên hồi đầy vẻ lo âu cảnh giác; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L230</summary>

```text
HÌNH L230 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Năm 2021, nhà cổ sinh vật học Kenshu Shimada công bố nghiên cứu chấn động về các vòng tăng trưởng trên đốt sống Megalodon!". Bố cục: Nhà khoa học cổ điển cầm kính lúp đếm từng vòng tròn tăng trưởng trên lát cắt đốt sống hóa thạch phát sáng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L231</summary>

```text
HÌNH L231 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Giống như vòng gỗ thân cây, mỗi 5 sống sót để lại một vòng sụn mới. Kết quả đếm vòng cho thấy Megalodon có tuổi thọ trung bình từ 88-100 5!". Bố cục: Sơ đồ lát cắt đốt sống bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực hiện rõ hàng loạt vòng tròn tăng trưởng đánh dấu mốc gần một thế kỷ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L232</summary>

```text
HÌNH L232 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng bí mật rợn người nhất được phát hiện trong chính công trình ấy không nằm ở tuổi già... mà nằm ở giai đoạn ngài còn chưa chào đời!". Bố cục: Ánh đèn trong Toa Bảo Tàng đột ngột dịu xuống sắc tím sẫm, tạo bầu không khí bí ẩn rợn người; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L233</summary>

```text
HÌNH L233 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoa học gọi đó là hiện tượng oophagy — tức là cuộc chiến sinh tồn tàn khốc diễn ra ngay bên trong bụng mẹ!". Bố cục: Sơ đồ giải phẫu mờ ảo bên trong bụng cá mập mẹ, nơi một chú cá mập con to lớn đang bơi giữa nhiều quả trứng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L234</summary>

```text
HÌNH L234 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Con cá mập con nở sớm nhất trong tử cung sẽ lập tức ăn thịt toàn bộ các phôi thai và trứng chưa nở xung quanh để nạp năng lượng khổng lồ!". Bố cục: Chú bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực sơ sinh tý hon nhưng đã có hàm răng sắc nhọn bơi vờn quanh những quả trứng phát sáng trong bụng mẹ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L235</summary>

```text
HÌNH L235 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ cuộc thanh trừng tàn nhẫn ấy ngay từ trong trứng nước, khi vừa lọt lòng mẹ, một chú Megalodon sơ sinh đã dài ngang một người trưởng thành rồi!". Bố cục: Chú bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực con mới sinh bơi kiêu hãnh bên cạnh hình bóng một thợ lặn cổ điển để so sánh kích thước khổng lồ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L236</summary>

```text
HÌNH L236 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa hết đâu, khi soi kỹ men răng của những chú cá mập non thời cổ đại, giới khoa học còn tìm thấy cả bản đồ những vườn ươm bí mật của ngài nữa!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối trải một tấm bản đồ hàng hải cổ xưa lên mặt bàn đồng thau, chỉ tay vào vùng eo biển Pa-na-ma và bờ biển Tây Ban Nha.
```
</details>

<details><summary>L237</summary>

```text
HÌNH L237 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tại những vùng vịnh nước nông ấm áp đó, hàng trăm con Megalodon non tập trung sinh sống an toàn suốt nhiều 5 đầu đời trước khi bơi ra đại dương sâu thẳm!". Bố cục: Đàn bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực nhỏ tung tăng bơi lội trong vùng vịnh cổ đại ngập nắng vàng, tránh xa kẻ săn mồi biển khơi; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L238</summary>

```text
HÌNH L238 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng khi khí hậu Trái Đất nguội lạnh đi, mực nước biển rút xuống làm mất sạch các vườn ươm nông ấm này, khiến thế hệ kế cận không còn nơi trú ẩn!". Bố cục: Hình ảnh mực nước biển hạ thấp dần làm khô cạn vùng vịnh cổ đại, bóng bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực lặng lẽ bơi ra vùng biển tối; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L239</summary>

```text
HÌNH L239 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trời đất ơi, mới chưa đẻ ra mà đã ăn hết anh chị em để lớn, lớn lên lại mất sạch vườn ươm tuổi thơ! Thảo nào nhìn mặt ngài ấy lúc nào cũng lạnh lùng bất cần như thế!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng ôm chặt chiếc kìm đục vé trước ngực, rùng mình nhìn qua lớp kính dày của bể nước tím; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L24</summary>

```text
HÌNH L24 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nghi phạm số 8 tại Toa Đài Quan Sát: Phi công Đại Bàng Harpy, kẻ có khối cơ ngực chiếm tới 30% trọng lượng để bay vọt thẳng đứng!". Bố cục: phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm đậu uy nghi trên giá đồng thau, đôi cánh xám khép gọn, kính phi công phản chiếu ánh đèn lồng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L240</summary>

```text
HÌNH L240 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế mới xứng danh kẻ đứng đầu chuỗi thức ăn suốt 15 triệu 5 chứ anh bạn cú mèo! Nhưng thám tử này, tôi đâu có lý do gì để trộm viên ngọc đó!". Bố cục: bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực dừng lại sát mặt kính, vây ngực khẽ gõ nhẹ vào lớp kính cường lực dày hàng tấc không một vết nứt; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L241</summary>

```text
HÌNH L241 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Quả thật vậy. Lớp kính bể của ngài dày 3 lớp và khóa chặt bằng chốt đồng thau từ bên ngoài suốt từ ga khởi hành tới giờ. Ngài hoàn toàn vô can!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối gật gù kiểm tra chốt đồng thau vẫn còn nguyên tem niêm phong giấy đỏ của nhà ga, rồi ghi chép vào sổ tay.
```
</details>

<details><summary>L242</summary>

```text
HÌNH L242 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã... nếu vết răng cưa tam giác không phải của Megalodon, vậy thì tại sao trên mặt sàn cạnh tủ kính lại có vài hạt cát nhỏ và vệt bụi đất khô?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chợt cúi xuống xem lại mẫu vật bụi nhỏ đựng trong ống thủy tinh, đôi mắt nheo lại suy luận.
```
</details>

<details><summary>L243</summary>

```text
HÌNH L243 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hạt cát và sỏi nhỏ... Không lẽ nào lại liên quan tới anh chàng Đặc vụ Tê Tê đang thu mình cuộn tròn dưới gầm bàn ăn ban nãy?!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối xoay người bước nhanh ra khỏi Toa Bảo Tàng, hướng thẳng về Toa Số Bảy!
```
</details>

<details><summary>L244</summary>

```text
HÌNH L244 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bước vào vùng ánh sáng tím của Toa Số Sáu, Thám Tử Cáo Đỏ lại phát hiện một vệt bột trắng mịn bám trên tay nắm cửa dẫn ra hành lang tối.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cúi xuống soi kính lúp vào tay nắm cửa đồng thau, nơi có lớp phấn trắng mờ phản chiếu ánh tím.
```
</details>

<details><summary>L245</summary>

```text
HÌNH L245 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong thế giới thực, anh bạn Tê Tê hay đi dạo ban đêm không dùng tiếng gầm để đánh dấu lãnh thổ, mà dùng tuyến mùi đặc biệt tiết ra thứ dịch hăng nồng.". Bố cục: Hình minh họa chú Tê Tê đi dạo dưới ánh trăng rừng rậm, đánh dấu mùi nhẹ lên gốc cây cổ thụ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L246</summary>

```text
HÌNH L246 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí khi gặp kẻ săn mồi quá lì lợm không chịu bỏ đi, Tê Tê có thể phun thứ chất lỏng mùi hắc gần giống axit butyric từ tuyến phần đuôi để xua đuổi đối thủ!". Bố cục: đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa rụt cổ lại ngượng ngùng giơ hai tay xua xua khi cả toa tàu đồng loạt bịt mũi cười ồ lên.
```
</details>

<details><summary>L247</summary>

```text
HÌNH L247 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ít ai ngờ hiệp sĩ mặc giáp vảy sừng nặng nề này lại biết bơi cực giỏi bằng cách chủ động hít đầy không khí vào dạ dày như một chiếc phao cứu sinh tự nhiên!". Bố cục: Minh họa chú Tê Tê nổi bồng bềnh trên mặt sông đêm tĩnh lặng, vẫy đôi chân trước bơi nhẹ nhàng qua dòng nước; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L248</summary>

```text
HÌNH L248 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chính chiếc phao hơi trong bụng ấy giúp Tê Tê vượt qua những con sông rộng giữa rừng già mà không bị lớp áo giáp vảy keratin kéo chìm xuống đáy.". Bố cục: đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa vỗ nhẹ lên chiếc bụng tròn trịa với vẻ tự hào, chiếc ống nghe cổ điển đung đưa trước ngực áo.
```
</details>

<details><summary>L249</summary>

```text
HÌNH L249 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng ngài Thám Tử chỉ ra ngay một chi tiết đáng ngờ: nếu Tê Tê hoạt động về đêm và leo trèo khéo như vậy, anh ta hoàn toàn có thể đi qua hành lang 0 tiếng động!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối ghi nhanh vào cuốn sổ da nhỏ, ánh mắt sắc bén hướng thẳng về phía đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa đang đứng cạnh cửa sổ.
```
</details>

<details><summary>L25</summary>

```text
HÌNH L25 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nghi phạm số 9 tại Vườn Kính: Công tử Tắc Kè Hoa cà vạt đen, kẻ phát sáng huỳnh quang xanh lam kỳ dị khi rọi tia cực tím lên xương sọ!". Bố cục: công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu đảo hai mắt hai hướng ngược nhau, màu da chuyển liên tục từ xanh lam sang tím thẫm đầy hồi hộp; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L250</summary>

```text
HÌNH L250 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thêm vào đó, chiếc lưỡi dài gần bằng cả thân mình của Tê Tê gắn sâu tận xương chậu, giúp nó thò sâu vào những khe hẹp mà không cần dùng tay!". Bố cục: Hình minh họa giải phẫu chiếc lưỡi dài màu hồng của Tê Tê vươn vào ổ kiến sâu trong thân gỗ mục; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L251</summary>

```text
HÌNH L251 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hiệp sĩ Tê Tê vội xua tay thanh minh rằng lưỡi mình chỉ dùng để bắt kiến ăn tối chứ tuyệt đối không biết móc khóa két sắt bằng lưỡi đâu!". Bố cục: đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa rụt rụt hai bàn tay có móng vuốt dài lại, mặt đỏ bừng cười trừ trước ánh mắt trêu chọc của chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng.
```
</details>

<details><summary>L252</summary>

```text
HÌNH L252 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đúng lúc đó, tiếng còi tàu rít lên chói tai khi đoàn tàu vượt qua vùng rừng đêm rậm rạp! Hãy vào Toa Phóng Viên Đêm thẩm vấn kẻ không có răng nhưng lại nuốt sỏi đá!". Bố cục: Cánh cửa gỗ màu xanh lá đậm của Toa Số Bảy mang phù hiệu kiểm lâm khẽ mở toang trước bước chân ngài Thám Tử.
```
</details>

<details><summary>L253</summary>

```text
HÌNH L253 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Toa Số Bảy tối om và yên tĩnh lạ thường, chỉ có ánh đèn pin nhỏ xíu hắt ra từ góc ghế bọc nỉ xanh lá cây.". Bố cục: Khoang tàu thiết kế như trạm kiểm lâm thu nhỏ thập niên 1930, đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa đang cuộn nửa mình dưới ánh đèn lồng dịu nhẹ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L254</summary>

```text
HÌNH L254 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đặc vụ Tê Tê đội chiếc đèn pin mỏ trên trán, mặc áo gilet nhiều túi, khẽ giật mình khi thấy ngài Thám Tử Cổ Điển đẩy cửa bước vào.". Bố cục: đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa vội vàng nép sát vào góc ghế, hai tay ôm chặt chiếc ba lô vải bạt đầy vẻ rụt rè lo âu; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L255</summary>

```text
HÌNH L255 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Xin đừng căng thẳng quá, anh bạn đặc vụ nhút nhát. Tôi chỉ tới để hỏi về vài hạt sỏi nhỏ rơi ra từ túi áo của anh ở Toa Trung Tâm thôi!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nhẹ nhàng tháo mũ phớt đặt lên bàn, giơ ống thủy tinh chứa mấy hạt sỏi nhỏ li ti ra trước ánh đèn.
```
</details>

<details><summary>L256</summary>

```text
HÌNH L256 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chẳng lẽ anh đã dùng sỏi đá để ném vỡ tủ kính pha lê lấy cắp Viên Ngọc Tiến Hóa, rồi tiện tay giấu luôn vào 3 lô kiểm lâm?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối hỏi bằng giọng trầm ấm nhưng sắc bén, ánh mắt không rời khỏi biểu cảm bối rối của chú Tê Tê.
```
</details>

<details><summary>L257</summary>

```text
HÌNH L257 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ôi không! Xin thám tử đừng hiểu lầm! Tôi mà ném sỏi đi thì tối nay lấy gì để... tiêu hóa bữa tối của mình đây chứ?!". Bố cục: đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa vội xua tay rối rít, đèn pin trên trán lắc lư chiếu loạn xạ khắp trần toa tàu; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L258</summary>

```text
HÌNH L258 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tôi có hàm răng nào đâu mà nhai thức ăn! Mấy viên sỏi nhỏ trong túi áo đó là gia vị dự phòng cho cái dạ dày đặc biệt của tôi đấy ạ!". Bố cục: đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa mở nhẹ khóa kéo một ngăn túi áo gilet, bên trong là vài viên sỏi tròn nhẵn sạch sẽ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L259</summary>

```text
HÌNH L259 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã, nuốt sỏi để tiêu hóa thức ăn? Nghe tưởng chuyện đùa nhưng hoàn toàn là sự thật giải phẫu được Heath ghi nhận 5 1992!". Bố cục: Bản vẽ giải phẫu dạ dày của đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa phong cách Art Deco với lớp thành dạ dày dày sừng hóa và các viên sỏi sáng bóng bên trong; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L26</summary>

```text
HÌNH L26 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và nghi phạm số 10 tại Toa Thảo Nguyên: Bà trùm Linh Cẩu Đốm đội vương miện vàng, kẻ giải đố hợp tác còn nhanh hơn cả tinh tinh!". Bố cục: bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực ung dung vắt chân trên ghế nhung, chuỗi ngọc trai trắng lấp lánh dưới ánh đèn chùm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L260</summary>

```text
HÌNH L260 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vì tiến hóa bỏ đi toàn bộ răng hàm, Tê Tê phải nuốt thêm những viên sỏi nhỏ gọi là gastroliths vào bên trong dạ dày của mình!". Bố cục: đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa dùng đầu ngón tay chỉ lên sơ đồ dạ dày có hàng loạt gai sừng nhỏ li ti đang nghiền nát thức ăn cùng những viên sỏi; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L261</summary>

```text
HÌNH L261 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Lớp niêm mạc dạ dày của nó dày cộp như lớp sừng cứng, phủ đầy gai nhọn và co bóp cực mạnh kết hợp cùng đống sỏi đá kia để nghiền nát hàng ngàn xác kiến mối cứng!". Bố cục: Cận cảnh cối xay sinh học bên trong dạ dày đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa hoạt động nhịp nhàng như cối xay bột bằng đá cổ điển; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L262</summary>

```text
HÌNH L262 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nói một cách hình tượng thì Tê Tê mang hẳn một chiếc máy nghiền đá mini chạy bằng cơ bắp ngay bên trong ổ bụng của mình!". Bố cục: đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa mỉm cười hiền lành vỗ nhẹ lên cái bụng bọc vảy nâu, làm những viên sỏi bên trong khẽ kêu lách cách; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L263</summary>

```text
HÌNH L263 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thật là một chiếc mề gà tự nhiên tuyệt đỉnh! Nhưng còn một điều nữa làm tôi băn khoăn suốt nãy giờ: chiếc lưỡi siêu dài của anh được cất ở đâu?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bước tới gần, dùng kính lúp soi dọc phần hàm dưới mảnh mai không hề có góc hàm phình to của chú Tê Tê.
```
</details>

<details><summary>L264</summary>

```text
HÌNH L264 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Theo logic giải phẫu thông thường, một chiếc lưỡi dài hàng chục phân phải gắn vào xương hàm hoặc xương móng ngay dưới cằm chứ?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nhíu mày lật trang sổ tay vẽ phác thảo khung xương đầu Tê Tê đầy thắc mắc.
```
</details>

<details><summary>L265</summary>

```text
HÌNH L265 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chính xác là công trình nghiên cứu 5 1995 của giáo sư Chan đã khiến giới giải phẫu học phải trầm trồ kinh ngạc!". Bố cục: Sơ đồ giải phẫu toàn thân đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa phát sáng vàng kim trên nền xanh thẫm, lộ rõ đường dây cơ lưỡi kéo dài tới tận ngực; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L266</summary>

```text
HÌNH L266 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Lưỡi của Tê Tê hoàn toàn không neo vào xương hàm hay cổ họng! Nó chạy tuốt xuống bên dưới lồng ngực và neo chặt thẳng vào mỏm xương ức!". Bố cục: Cận cảnh dải cơ lưỡi của đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa uốn cong qua cổ họng nối trực tiếp xuống phần mỏm ức sâu trong khoang ngực; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L267</summary>

```text
HÌNH L267 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi nghỉ ngơi, chiếc lưỡi khổng lồ ấy được cuộn gọn gàng vào một túi chứa đặc biệt nằm ngay trong khoang ngực gần xương chậu!". Bố cục: Hình minh họa chiếc lưỡi thu gọn như cuộn dây thừng thám hiểm nằm ngay ngắn trong khoang ngực đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L268</summary>

```text
HÌNH L268 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thiết kế táo bạo này giúp Tê Tê phóng lưỡi sâu vào những ngóc ngách tổ mối chật hẹp nhất mà chẳng làm cồng kềnh khuôn mặt nhỏ nhắn chút nào!". Bố cục: đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa thè nhẹ đầu lưỡi mảnh mai chạm tới miệng lọ thủy tinh nhỏ đặt trên bàn rồi thu lại chớp nhoáng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L269</summary>

```text
HÌNH L269 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chà, giấu cả cái lưỡi dài vào trong lồng ngực! Thế khi anh chàng đào bới trong hang mối đầy bụi đất và hàng ngàn con mối lính cắn xé, mắt với tai anh không bị sưng vù lên sao?". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng chớp đôi mắt cú mèo to tròn ghé sát vào mặt chú Tê Tê để kiểm tra; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L27</summary>

```text
HÌNH L27 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trời đất ơi, nhốt chung 10 quái kiệt này trên cùng một đoàn tàu chẳng khác nào châm ngòi cho một kho thuốc nổ di động!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng ôm đầu ngồi thụp xuống bậc cầu thang gỗ, chiếc mũ kê-pi rơi lệch sang một bên đầy thảm hại; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L270</summary>

```text
HÌNH L270 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ồ không đâu bác trưởng tàu! Tạo hóa trang bị cho Tê Tê bộ kính bảo hộ và nút bịt tai tự động tích hợp sẵn ngay trên mặt rồi!". Bố cục: đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa khẽ nháy đôi mắt nhỏ với lớp mí dày cộp như tấm khiên da sừng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L271</summary>

```text
HÌNH L271 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngay trước khi thò mũi vào tổ kiến hay tổ mối hung dữ, Tê Tê có khả năng khép chặt cả 2 lỗ mũi và đóng kín 2 lỗ tai bằng cơ vòng chuyên dụng!". Bố cục: Cận cảnh đầu đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa với cơ chế đóng kín hoàn toàn lỗ tai và lỗ mũi như nắp tàu ngầm chống nước; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L272</summary>

```text
HÌNH L272 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đồng thời đôi mí mắt dày bất thường đóng sập lại giúp ngăn chặn hoàn toàn axit kiến và những cú cắn điên cuồng từ đội quân mối lính bảo vệ tổ!". Bố cục: Hàng chục chú mối lính hoạt hình cố cắn vào mí mắt và lớp vảy mũi đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa nhưng đều bật nảy ra vô hại; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L273</summary>

```text
HÌNH L273 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bịt tai, nhắm mắt, khóa mũi và thò lưỡi từ lồng ngực ra hút mồi — một đặc vụ hoạt động trong bóng tối hoàn hảo tới từng mi-li-mét!". Bố cục: đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa kéo sụp chiếc đèn pin mỏ xuống như một điệp viên đêm thực thụ, ánh sáng vàng rọi xuống sàn gỗ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L274</summary>

```text
HÌNH L274 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa hết đâu nhé, khi di chuyển trên mặt đất, anh còn có dáng đi vô cùng kỳ lạ nữa: gập ngược bộ móng vuốt khổng lồ vào trong để đi bằng đốt ngón tay!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cúi xuống soi kính lúp vào bàn chân trước của đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa, nơi những chiếc móng cong dài được gập gọn lên trên.
```
</details>

<details><summary>L275</summary>

```text
HÌNH L275 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đúng thế ạ! Bộ móng đào đất dài ngang cả cẳng tay quý giá lắm, tôi phải đi bằng mu bàn chân kiểu võ sĩ quyền anh để khỏi làm mòn mũi khoan của mình!". Bố cục: đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa khẽ bước nhẹ trên sàn gỗ gụ bằng hai mu bàn chân trước trông hệt như một vận động viên tập chống đẩy; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L276</summary>

```text
HÌNH L276 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí khi gặp dòng sông cản đường, tôi chỉ cần hít đầy không khí vào dạ dày làm phao nổi rồi bơi băng qua bờ bên kia dễ như ăn kẹo!". Bố cục: Hình minh họa đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa bụng phồng tròn như chiếc phao bơi lướt êm qua dòng sông đêm dưới ánh trăng vàng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L277</summary>

```text
HÌNH L277 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã! Nếu anh là bậc thầy hoạt động trong bóng tối hoàn hảo như thế, chẳng phải khi đèn tàu tắt phụt 30 giây, anh là người duy nhất không bị mù đường sao?!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đột ngột đứng bật dậy, ánh mắt sắc lạnh chiếu thẳng vào chiếc đèn pin trên trán chú Tê Tê!
```
</details>

<details><summary>L278</summary>

```text
HÌNH L278 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hơn nữa, tại sao trên tay áo gilet của anh lại có một mảnh vải nhung màu đỏ ruby... giống hệt tấm vải lót dưới bệ đựng Viên Ngọc Tiến Hóa?!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối dùng nhíp đồng thau gắp nhẹ một sợi chỉ đỏ li ti bám trên mép túi áo của đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa giơ lên trước ánh đèn!
```
</details>

<details><summary>L279</summary>

```text
HÌNH L279 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Á! Cái đó... cái đó là... tôi chỉ lỡ va vào rèm cửa lúc chạy đi trốn thôi mà! Tôi thề là tôi không hề đập vỡ tủ kính!". Bố cục: đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa hoảng hốt rụt cổ lại, chuẩn bị cuộn tròn thành quả bóng lăn xuống gầm ghế; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L28</summary>

```text
HÌNH L28 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngược lại đấy anh bạn nhỏ ạ. Khi 10 bộ óc dị thường bị khóa chung một chỗ, chính những phản xạ sinh học của chúng sẽ tự tố cáo chủ nhân!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mỉm cười đầy tự tin, nhặt một sợi chỉ đỏ dài trên bàn và ghim lên điểm đầu tiên của tấm bảng sơ đồ mười toa tàu hơi nước Art Deco khung mạ vàng treo trên giá đồng thau, gắn mười thẻ hồ sơ hành khách và sợi chỉ đỏ nối manh mối (không có chữ, không có số).
```
</details>

<details><summary>L280</summary>

```text
HÌNH L280 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bình tĩnh nào anh bạn nhỏ. Sợi chỉ đỏ này đúng là từ bệ nhung, nhưng tôi nhận thấy trên đó không có mảnh kính vỡ nào cả. Tôi tạm ghi nhận tình tiết này và sẽ quay lại gặp anh ở toa cuối!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cất cẩn thận sợi chỉ đỏ vào túi áo, gật đầu đầy ẩn ý rồi bước ra khỏi Toa Số Bảy.
```
</details>

<details><summary>L281</summary>

```text
HÌNH L281 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngồi trong Toa Phóng Viên Đêm ngập tràn mùi gỗ thông, Thám Tử Cáo Đỏ lật giở hồ sơ hải dương học để đối chiếu lịch trình di chuyển của vị khách số 8.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối trải bản đồ hải lưu màu xanh dương cổ điển lên mặt bàn gỗ xanh lá đậm, đặt thước đồng thau đo khoảng cách.
```
</details>

<details><summary>L282</summary>

```text
HÌNH L282 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vào mỗi mùa thu, Cá Mập Trắng thường tập trung quanh những hòn đảo có rừng tảo bẹ dày đặc, tận dụng bóng tối dưới đáy biển để tung cú đớp bất ngờ từ dưới lên.". Bố cục: Hình minh họa đáy biển với rừng tảo bẹ cao vút và bóng cá mập lướt êm ở tầng nước sâu tối màu; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L283</summary>

```text
HÌNH L283 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không chỉ là thợ săn đơn độc, sự hiện diện của Cá Mập Trắng còn giữ cân bằng cho cả hệ sinh thái biển bằng cách kiểm soát đàn hải cẩu không ăn cạn nguồn cá.". Bố cục: Sơ đồ chuỗi thức ăn biển phong cách Art Deco với biểu tượng cá mập ở đỉnh tháp vàng kim cân bằng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L284</summary>

```text
HÌNH L284 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ấy thế mà trên chuyến tàu này, tay võ sĩ đại dương lại tỏ ra cực kỳ sốt ruột vì khoang nước muối hơi chật và cứ nằng nặc đòi xuống trạm kế tiếp để đi săn.". Bố cục: võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác khoanh tay tựa lưng vào khung cửa, hai hàm răng trắng bóng nghiến nhẹ đầy sốt ruột.
```
</details>

<details><summary>L285</summary>

```text
HÌNH L285 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Điều kỳ lạ là vết cắt hình tam giác trên tấm rèm nhung đỏ tại toa trung tâm lại có góc cạnh sắc lẹm giống hệt vết răng cưa của loài săn mồi biển cả.". Bố cục: Cận cảnh vết rách hình tam giác đều trên nền vải nhung đỏ thẫm soi dưới ánh đèn vàng ấm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L286</summary>

```text
HÌNH L286 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng ngài Thám Tử vẫn giữ vẻ điềm tĩnh lạ thường, bởi một tay đấm to lớn như Cá Mập Trắng liệu có thể chui lọt qua ô cửa nhỏ để lấy chiếc đồng hồ vàng hay không?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chống cằm suy tư, một tay gõ nhẹ cây bút máy lên hồ sơ của võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác trước khi đứng dậy.
```
</details>

<details><summary>L287</summary>

```text
HÌNH L287 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sợi chỉ đỏ ở áo Tê Tê, cộng thêm vết cắt tam giác chưa rõ chủ nhân... Mảnh ghép đang dần hướng về gã võ sĩ cứ đòi xuống tàu ở Toa Số Tám: Cá Mập Trắng!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đẩy cửa tiến về Toa Đấu Trường Kính, nơi tiếng sóng nước vỗ ầm ào sau vách ngăn đồng thau.
```
</details>

<details><summary>L288</summary>

```text
HÌNH L288 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cánh cửa đồng thau của Toa Số Tám vừa mở ra, không khí mát lạnh mang theo mùi muối biển phả ra từ bể đấu trường kính lớn.". Bố cục: Toàn cảnh Toa Đấu Trường Kính Art Deco với khung sắt mạ vàng, võ sĩ võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác đang bơi tuần tra vòng tròn đầy cảnh giác; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L289</summary>

```text
HÌNH L289 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Võ sĩ Cá Mập Trắng quấn băng đô đỏ ngang trán, chiếc đai vô địch vàng lấp lánh quanh bụng, mắt liếc nhìn ngài Thám Tử Cổ Điển đầy vẻ cảnh giác.". Bố cục: võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác áp sát vào thành kính bể nước, giơ vây ngực lên thủ thế như một tay đấm quyền anh sắp lên sàn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L29</summary>

```text
HÌNH L29 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tôi không cần dùng tới còng tay sắt hay tra khảo thô bạo. Tôi sẽ dùng khoa học giải phẫu để thẩm vấn từng toa tàu một!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đẩy gọng kính lúp lên sát mắt, ánh mắt bừng sáng nét hóm hỉnh sắc sảo của bậc thầy phá án.
```
</details>

<details><summary>L290</summary>

```text
HÌNH L290 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chào nhà vô địch đại dương. Ban nãy ở Toa Ăn Uống, mới chỉ thấy tờ giấy nhắc tên Cá Voi Sát Thủ mà anh đã nhảy dựng lên đòi xuống tàu!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đứng tựa lan can đồng thau, khoanh tay nhìn thẳng vào đôi mắt đen nhánh của gã võ sĩ đại dương.
```
</details>

<details><summary>L291</summary>

```text
HÌNH L291 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng điều tôi thắc mắc hơn là: tại sao anh biết chắc có người đang tiến tới cửa toa mình ngay cả khi đèn hành lang còn chưa bật sáng?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối giơ chiếc đèn pin nhỏ tắt ngóm để chứng minh màn đêm đặc quánh lúc mất điện, ánh mắt dò xét.
```
</details>

<details><summary>L292</summary>

```text
HÌNH L292 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngài thám tử ơi, tôi chẳng cần mở đèn làm gì cho chói mắt! Trên mõm tôi lắp sẵn cả một dàn ra-đa điện từ nhạy hơn cả máy dò kim loại của cảnh sát đấy!". Bố cục: võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác chỉ vây vào hàng loạt lỗ chấm nhỏ li ti màu đen xung quanh phần mõm và hàm dưới đầy kiêu hãnh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L293</summary>

```text
HÌNH L293 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mọi người thường nghĩ cá mập chỉ biết đánh hơi mùi nước màu từ xa. Thực chất vũ khí săn mồi đáng sợ nhất của tôi lại là điện trường sinh học!". Bố cục: Hình minh họa cận cảnh phần đầu võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác phát sáng mạng lưới các chấm cảm biến màu xanh ngọc xung quanh mõm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L294</summary>

```text
HÌNH L294 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoa học gọi hệ thống chấm đen li ti chứa chất keo dẫn điện quanh mõm cá mập ấy là các ống Lorenzini!". Bố cục: Sơ đồ giải phẫu cổ điển ống Lorenzini phóng đại dưới kính lúp đồng thau gồm hàng trăm ống dẫn nhỏ nối tới dây thần kinh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L295</summary>

```text
HÌNH L295 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngay từ 5 1971, nhà khoa học Kalmijn đã thực hiện một thí nghiệm gây rúng động giới sinh vật học biển!". Bố cục: Tranh minh họa thí nghiệm thập niên 1970: võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác bơi lướt qua lớp cát đáy biển tìm ra chính xác vị trí chú cá bơn trốn bên dưới; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L296</summary>

```text
HÌNH L296 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ông chôn giấu hoàn toàn những con cá bơn dưới lớp cát dày để chặn đứng tầm nhìn lẫn mùi hương, thậm chí bọc cả lớp màng cách ly hóa học!". Bố cục: Chú cá bơn nhỏ nằm vùi sâu dưới lớp cát trắng mịn, hoàn toàn vô hình và không tỏa ra bất kỳ mùi hương nào; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L297</summary>

```text
HÌNH L297 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ấy vậy mà cá mập vẫn lao thẳng xuống đớp chính xác vị trí con mồi chỉ nhờ cảm nhận điện trường cực nhỏ phát ra từ nhịp đập trái tim và cơ mang con cá ở ngưỡng 1 phần tỷ vôn!". Bố cục: Các vòng sóng điện từ phát ra từ nhịp tim chú cá dưới cát truyền thẳng vào hệ thống ống Lorenzini trên mõm võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L298</summary>

```text
HÌNH L298 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nói cách khác, anh có thể nghe thấy từng nhịp tim đập thình thịch của bất kỳ kẻ nào đứng gần mình trong bóng tối mà chẳng cần nhìn thấy mặt!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối gật gù thán phục, tay ghi chú nhanh thông số vào sổ tay thám tử bìa da.
```
</details>

<details><summary>L299</summary>

```text
HÌNH L299 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thật đáng gờm! Nhưng khoan đã... nếu hệ thống cảm biến của anh siêu nhạy như thế, vậy trong 30 giây mất điện, anh có nghe thấy nhịp tim của tên trộm chạy ngang toa mình không?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bất ngờ xoay ngược mũi nhọn câu hỏi lại phía võ sĩ Cá Mập Trắng, khiến gã khựng lại đôi chút.
```
</details>

<details><summary>L30</summary>

```text
HÌNH L30 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trước khi bước đi, tôi phát hiện thêm 2 chi tiết kỳ lạ ngay trên mặt sàn gỗ gụ cạnh tủ kính: một sợi chỉ nhung đỏ và vài hạt sỏi nhỏ li ti!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cúi thấp người dùng nhíp đồng thau gắp mẫu vật cho vào lọ thủy tinh nhỏ trong suốt.
```
</details>

<details><summary>L300</summary>

```text
HÌNH L300 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ơ... lúc đó tôi đang mải run rẩy lo sợ tàu chạy qua vùng biển có 2 ả Cá Voi Sát Thủ nên tim tôi tự đập thình thịch át hết tín hiệu rồi!". Bố cục: võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác gãi đầu cười gượng, vây ngực khẽ chỉnh lại chiếc đai vô địch vàng cho bớt lúng túng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L301</summary>

```text
HÌNH L301 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hừm, lấy lý do tim đập nhanh để trốn tránh khai báo sao? Vậy còn chuyện hành trình bí mật hàng 5 của anh giữa vùng biển hoang vắng thì sao?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mở bản đồ hải trình Thái Bình Dương trên bàn đồng thau, khoanh tròn một vùng biển trống nằm giữa Hawaii và Bờ Tây nước Mỹ.
```
</details>

<details><summary>L302</summary>

```text
HÌNH L302 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Năm 2010, công trình theo dõi vệ tinh của Jorgensen đã vén màn một bí mật kỳ lạ mang tên Quán Cà Phê Cá Mập Trắng!". Bố cục: Bản đồ hải trình cổ điển vẽ hàng trăm đường chấm vàng từ bờ biển Mỹ kéo dài bốn ngàn cây số ra vùng biển hoang giữa Thái Bình Dương; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L303</summary>

```text
HÌNH L303 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hàng trăm con Cá Mập Trắng bất ngờ rời bỏ vùng săn mồi béo bở ven bờ, bơi thẳng 4.000km ra vùng hoang mạc đại dương chẳng có mấy thức ăn!". Bố cục: Đàn võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác bơi thành từng nhóm hướng ra giữa đại dương xanh thẫm mênh mông có biểu tượng tách cà phê cổ điển; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L304</summary>

```text
HÌNH L304 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tại đó, chúng thực hiện những cú lặn sâu tới 900m xuống vùng nước lạnh tối om rồi lại ngoi lên theo chu kỳ suốt nhiều tháng liền!". Bố cục: Biểu đồ độ sâu hải dương với bóng võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác lặn thẳng xuống mốc chín trăm mét dưới làn nước xanh thẫm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L305</summary>

```text
HÌNH L305 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Giới khoa học tới nay vẫn tranh luận xem đó là chuyến đi săn mực khổng lồ tầng sâu hay một buổi hẹn hò ghép đôi bí mật giữa lòng đại dương!". Bố cục: Hai chú võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác bơi song song dưới ánh trăng tròn giữa đại dương mênh mông đầy vẻ bí ẩn lãng mạn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L306</summary>

```text
HÌNH L306 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "À, ra là đi hẹn hò bí mật ở quán cà phê giữa biển! Nhưng quay lại vụ án trên tàu: tại sao lúc anh bơi qua lại trong bể, tôi chẳng nghe thấy tiếng nước rẽ sóng ồn ào nào cả?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối ghé sát tai vào thành bể kính, kinh ngạc trước sự êm ái gần như tàng hình khi gã cá mập quẫy đuôi.
```
</details>

<details><summary>L307</summary>

```text
HÌNH L307 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đó là nhờ bộ đồ bơi công nghệ cao tự nhiên của tôi đấy ngài thám tử: hàng triệu chiếc vảy răng siêu nhỏ gọi là dermal denticles!". Bố cục: Cận cảnh làn da võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác phóng đại dưới kính lúp hiện lên hàng loạt vảy răng tí hon xếp khít nhau như ngói lợp nhà có rãnh dọc; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L308</summary>

```text
HÌNH L308 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bề mặt da cá mập không trơn nhẵn như cá thường mà phủ kín những rãnh siêu nhỏ giúp triệt tiêu dòng nước xoáy gây lực cản và tiếng ồn!". Bố cục: Luồng nước xanh lam lướt êm mượt mà qua bề mặt vảy răng võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác, không hề tạo ra bọt khí hay tiếng động; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L309</summary>

```text
HÌNH L309 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí các hãng đồ bơi Olympic và thiết kế vỏ tàu ngầm hiện đại của con người cũng phải sao chép cấu trúc vảy da cá mập để tăng tốc tối đa!". Bố cục: Hình ảnh chiếc tàu ngầm cổ điển lướt êm trong nước bên cạnh bản vẽ vảy da cá mập mạ vàng Art Deco; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L31</summary>

```text
HÌNH L31 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không chỉ vậy, trên mép khung thông gió đồng thau phía trên đầu còn vương lại đúng một chiếc lông vũ màu xám tro!". Bố cục: Cận cảnh chiếc lông vũ xám vắt vẻo trên khung lưới thông gió đồng thau trần toa tàu dưới ánh đèn vàng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L310</summary>

```text
HÌNH L310 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa hết đâu, tôi còn nghe nói anh có cơ chế sưởi ấm riêng biệt cho đôi mắt và bộ não để nhìn rõ trong làn nước sâu lạnh giá 900m kia!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối soi kính lúp vào đôi mắt đen bóng của võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác, chỉ lên mạng lưới mạch nước màu ấm áp bao quanh hốc mắt.
```
</details>

<details><summary>L311</summary>

```text
HÌNH L311 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đúng thế! Mạng lưới trao đổi nhiệt chuyên dụng giữ cho võng mạc mắt và não bộ luôn ấm áp, giúp tôi phản xạ nhanh gấp nhiều lần trong nước lạnh!". Bố cục: Sơ đồ giải phẫu đầu võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác với các vòng nhiệt màu cam sưởi ấm trực tiếp đôi mắt và não bộ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L312</summary>

```text
HÌNH L312 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và nếu lỡ có cắn nhầm vật lạ như tấm ván lướt sóng, chúng tôi thường chỉ dùng cú cắn thăm dò nhẹ nhàng chứ chẳng bao giờ tung lực săn mồi thật sự!". Bố cục: võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác khẽ lắc đầu mỉm cười, gõ nhẹ vây vào thành bể chứng minh mình vô hại với con người; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L313</summary>

```text
HÌNH L313 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thám tử thấy chưa! Tôi vừa bơi êm, vừa có ra-đa điện từ, nhưng đáng tiếc là bể kính toa 8 cũng có song sắt ngăn cách hoàn toàn với toa trung tâm!". Bố cục: võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác vỗ vây cười lớn, chỉ tay lên nắp lưới thép khóa kín bằng ổ khóa đồng thau to tướng trên đỉnh bể; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L314</summary>

```text
HÌNH L314 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đúng thế, anh có động cơ chạy trốn khỏi Cá Voi Sát Thủ thật, nhưng lại không có cơ hội rời khỏi bể nước. Tuy nhiên, lúc đèn tắt, hệ thống cảm biến điện của anh hẳn đã bắt được chuyển động trên trần toa!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối ngẩng phắt đầu nhìn lên trần toa tàu bằng gỗ sồi, nơi chạy dọc những thanh đồng thau thông gió nối thông các khoang!
```
</details>

<details><summary>L315</summary>

```text
HÌNH L315 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong Toa Đấu Trường Kính ồn ào tiếng sóng, Thám Tử Cáo Đỏ lại chuyển hướng suy luận sang bầu trời cao nơi nữ phi công Đại Bàng Harpy đang chễm chệ trên xà gỗ.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối ngước nhìn lên thanh xà đồng thau trên cao, nơi ánh đèn chiếu sáng đôi mắt sắc bén.
```
</details>

<details><summary>L316</summary>

```text
HÌNH L316 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong tự nhiên, Đại Bàng Harpy thường tái sử dụng chiếc tổ khổng lồ trên ngọn cây cao suốt nhiều 5 liền, liên tục gia cố bằng cành cây tươi để xua ký sinh trùng.". Bố cục: Minh họa tổ đại bàng khổng lồ trên tán cây rừng mưa Amazon với những cành lá xanh tươi đan xen chắc chắn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L317</summary>

```text
HÌNH L317 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đáng nói hơn, dù đã lớn gần bằng bố mẹ, chim non Harpy vẫn nổi tiếng là đứa con bám mẹ nhất nhì rừng rậm khi tiếp tục xin ăn thêm suốt hơn 2 5 trời!". Bố cục: Hình vẽ hài hước một chú chim non to xác đội mũ phi công nhõng nhẽo đòi cá từ phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm đang thở dài ngao ngán.
```
</details>

<details><summary>L318</summary>

```text
HÌNH L318 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chính vì phải nuôi con lâu như vậy nên cặp bố mẹ Harpy chỉ đẻ một lứa duy nhất mỗi 2 đến 3 5, dồn toàn bộ kỹ năng săn mồi tinh nhuệ cho hậu duệ.". Bố cục: Biểu đồ thời gian vòng đời đơn giản bằng đường nét Art Deco vàng kim trên nền xanh rừng thẫm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L319</summary>

```text
HÌNH L319 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngài Thám Tử mỉm cười ghi chú: một người mẹ kiên nhẫn và quan sát tinh tường từ trên cao chắc chắn đã nhìn thấy bóng dáng kẻ nào đó lướt qua nóc toa tàu đêm qua!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chạm nhẹ vành mũ phớt, ánh mắt đầy ẩn ý hướng về phía ô cửa kính tròn trên trần toa.
```
</details>

<details><summary>L32</summary>

```text
HÌNH L32 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngoài ra, khi rọi ánh đèn dầu xuống bề mặt chiếc ổ khóa đồng thau nằm lăn lóc trên sàn, tôi thấy trên tay nắm vẫn còn vương một lớp bột trắng mờ như phấn!". Bố cục: Kính lúp đồng thau soi cận cảnh chiếc ổ khóa đồng có vết bột trắng mịn bám trên phần thân kim loại; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L320</summary>

```text
HÌNH L320 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trên trần toa trung tâm có cửa thông gió nhỏ vừa đúng sải cánh hoặc thân hình của những vị khách biết bay và biết leo trèo!". Bố cục: Ô cửa thông gió lưới đồng thau trên trần toa tàu hơi hé mở, một chiếc lông vũ xám nhỏ xíu vương lại trên mép khung; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L321</summary>

```text
HÌNH L321 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Phi công Đại Bàng Harpy ở Toa Số Chín sắp phải đối mặt với bài thẩm vấn gắt gao nhất về chiếc lông vũ rơi tại hiện trường!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cầm chiếc lông vũ xám bằng nhíp đồng thau, bước dứt khoát về phía Toa Đài Quan Sát Trên Cao!
```
</details>

<details><summary>L322</summary>

```text
HÌNH L322 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Toa Số Chín là đài quan sát mái vòm kính cao vút như một tán rừng mưa nhiệt đới thu nhỏ lơ lửng trên nóc đoàn tàu tốc hành.". Bố cục: Toàn cảnh Toa Đài Quan Sát mái vòm kính Art Deco ngập tràn cành cây gỗ lớn và ánh trăng xanh rọi xuống; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L323</summary>

```text
HÌNH L323 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trên thanh đồng thau cao sát vòm kính, Phi công Đại Bàng Harpy khoanh cánh đậu uy nghi, cặp kính bay đồng thau ánh lên vẻ kiêu hãnh.". Bố cục: phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm đội mũ da phi công nhìn xuống lạnh lùng, móng vuốt sắc bén bám chặt lấy thanh đồng thau sáng bóng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L324</summary>

```text
HÌNH L324 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chào ngài phi công bầu trời. Tôi vừa tìm thấy một chiếc lông vũ xám vướng ngay trên cửa thông gió trần toa trung tâm!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối giơ chiếc lông vũ xám trong ống thủy tinh lên trước mặt phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm, ánh mắt sắc lạnh như tia X.
```
</details>

<details><summary>L325</summary>

```text
HÌNH L325 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đừng nói với tôi là toa tàu chật hẹp nên ngài phi công không thể cất cánh bay thẳng đứng lên đường ống thông gió lúc tàu tắt đèn nhé!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối khoanh tay nhìn thẳng lên chiếc mũ da phi công, giọng nói trầm đanh thép đầy chất vấn.
```
</details>

<details><summary>L326</summary>

```text
HÌNH L326 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thám tử tinh mắt đấy, chiếc lông vũ đó đúng là của tôi rụng ra... nhưng không phải tôi trộm ngọc! Đó là lông thay theo chu kỳ tự nhiên thôi mà!". Bố cục: phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm gật đầu thừa nhận nhẹ nhàng rồi duỗi nhẹ đôi cánh xám để lộ hai hàng lông mọc so le đều đặn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L327</summary>

```text
HÌNH L327 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Với lại, ngài đừng đánh giá thấp khả năng bay thẳng đứng của tôi trong không gian chật hẹp nhé. Động cơ cất cánh của tôi cực kỳ khủng khiếp đấy!". Bố cục: phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm ưỡn phần ngực vạm vỡ đầy cơ bắp, kính phi công phản chiếu ánh đèn chùm vàng rực; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L328</summary>

```text
HÌNH L328 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Công trình nghiên cứu 5 2002 của Touchton chứng minh rằng cơ ngực của Đại Bàng Harpy chiếm tới 30% toàn bộ trọng lượng cơ thể!". Bố cục: Bản vẽ giải phẫu tỷ lệ cơ ngực khổng lồ màu đỏ hổ phách chiếm gần một phần ba thân phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L329</summary>

```text
HÌNH L329 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ bộ cơ ngực siêu khỏe ấy, Harpy có thể tạo ra lực nâng tức thời để cất cánh thẳng đứng từ mặt đất bay vọt xuyên qua tán rừng rậm mà không cần đường băng chạy đà!". Bố cục: phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm vỗ mạnh một nhịp cánh bay vút thẳng đứng từ dưới sàn gỗ lên tận đỉnh vòm kính toa tàu như trực thăng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L33</summary>

```text
HÌNH L33 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và điều kỳ quặc nhất: chiếc đồng hồ treo tường ngay phía trên tủ kính lại dừng kim đúng khoảnh khắc 12 giờ 30 giây, dù các toa khác vẫn chạy bình thường!". Bố cục: Chiếc đồng hồ cổ mặt số La Mã mạ vàng dừng kim đúng thời điểm mất điện giữa tiếng gió tuyết rít bên ngoài; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L330</summary>

```text
HÌNH L330 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thú vị hơn nữa, nghiên cứu 5 2010 2 của Muñiz-López phát hiện chu kỳ thay lông của Harpy kéo dài gần 2 5 liền!". Bố cục: Biểu đồ tuần tự thay từng chiếc lông cánh đối xứng của phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm qua hai mươi bốn tháng không bị trống cánh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L331</summary>

```text
HÌNH L331 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Lông cánh của chúng rụng từng cặp đối xứng rất chậm rãi suốt 2 5 để giữ cân bằng khí động học tuyệt đối, không bao giờ mất khả năng săn mồi!". Bố cục: Một chiếc lông vũ xám rơi nhẹ nhàng xuống nền gỗ gụ, bên cạnh chiếc lông mới mọc lên óng mượt; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L332</summary>

```text
HÌNH L332 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và sau khi ra ràng, chim non vẫn ở lại quanh tổ nhận thức ăn từ bố mẹ suốt hơn 10 tháng trời ngay cả khi đã mọc đủ lông bay!". Bố cục: Hình ảnh phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm bố mẹ mớm mồi chu đáo cho chú chim non lớn bổng trên cành cây cao; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L333</summary>

```text
HÌNH L333 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngài bay giỏi như vậy, lại có đôi mắt nhìn xuyên kẽ lá... Vậy chắc chắn từ trên đài quan sát này, ngài đã nhìn thấy kẻ nào lẻn vào toa trung tâm lúc đèn sắp tắt!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bước lên bục gỗ quan sát, giơ kính lúp đối chiếu hướng nhìn từ cửa sổ Toa Chín xuống hành lang.
```
</details>

<details><summary>L334</summary>

```text
HÌNH L334 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Quả thực đôi mắt của tôi giống như ống nhòm thế giới tự nhiên bậc nhất thế giới vậy thám tử ạ! Thị lực của đại bàng Harpy sắc bén gấp 8 lần mắt người!". Bố cục: Sơ đồ tia nhìn sắc nét từ mắt phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm phóng thẳng qua vòm kính nhìn rõ một vật nhỏ bé hai xăng-ti-mét ở cách hai trăm mét; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L335</summary>

```text
HÌNH L335 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tôi có thể nhìn rõ từng cử động của một vật nhỏ chỉ 2cm từ khoảng cách 200m! Nhưng lúc tàu chui vào đường hầm, trần toa tối đen như mực!". Bố cục: phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm kéo nhẹ chiếc kính phi công xuống che mắt, tỏ ý rằng bóng tối đường hầm hoàn toàn vô hiệu hóa tầm nhìn ban ngày; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L336</summary>

```text
HÌNH L336 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa hết đâu, tôi còn thấy một chi tiết cực hay ở bộ móng vuốt của ngài: ngay cả khi ngủ say trên cành cây, ngón chân ngài vẫn không bao giờ buông lỏng!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối dùng đầu tẩu gỗ chỉ vào khớp cổ chân rắn chắc của ngài phi công đang bám trên thanh đồng thau.
```
</details>

<details><summary>L337</summary>

```text
HÌNH L337 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đó là cơ chế gân khóa tự động đấy thám tử! Trọng lượng cơ thể đè xuống làm sợi gân kéo căng, tự động khóa chặt các ngón vuốt quanh cành cây suốt đêm!". Bố cục: Bản vẽ cơ khí Art Deco minh họa hệ thống gân khóa bánh cóc (ratchet tendon) trong chân phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm tự động siết chặt; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L338</summary>

```text
HÌNH L338 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ vậy tôi có thể đứng ngủ thẳng giấc trên cành cây cao chót vót giữa cơn bão mà chẳng tốn một giọt sức lực nào để bám!". Bố cục: phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm khoanh cánh nhắm mắt bình thản đứng vững như bàn thạch trên thanh đồng lắc lư theo nhịp tàu chạy; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L339</summary>

```text
HÌNH L339 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và về đời sống gia đình, cặp đôi đại bàng Harpy chúng tôi cực kỳ chung thủy một vợ một chồng suốt đời, cùng nhau tu sửa một chiếc tổ duy nhất suốt hàng chục 5!". Bố cục: Đôi phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm đứng cạnh nhau trang trọng bên chiếc tổ khổng lồ bện từ hàng trăm cành cây trên tán rừng cổ thụ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L34</summary>

```text
HÌNH L34 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngài thám tử ơi, hay là trên tàu có bóng ma vô hình thật?! Chứ làm sao ai có thể bẻ khóa, đập kính rồi biến mất 0 tiếng động giữa toa khóa kín được!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng ôm chặt chiếc đèn lồng đồng thau run lập cập, hai tai cú dựng thẳng đứng vì hoảng sợ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L340</summary>

```text
HÌNH L340 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vậy thì ngài phi công hoàn toàn đứng yên tại chỗ suốt cơn mất điện sao? Thế còn chiếc lông vũ rơi trên cửa thông gió?". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng giơ đèn lồng rọi lên ô cửa thông gió nối giữa Toa Chín và Toa Trung Tâm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L341</summary>

```text
HÌNH L341 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chiếc lông vũ đó đã rơi từ chiều lúc tôi kiểm tra hệ thống điều hòa không khí giúp trưởng tàu thôi! Nếu tôi bay trong ống thông gió chật hẹp đó thì cánh tôi kẹt cứng từ lâu rồi!". Bố cục: phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm sải đôi cánh rộng tới hai mét chạm kín hai bên vách kính toa tàu để chứng minh mình không thể chui vừa ống gió hẹp; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L342</summary>

```text
HÌNH L342 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vừa bước qua cửa toa, Thám Tử Cáo Đỏ nhận ra nhiệt độ trong Vườn Kính bỗng tăng nhẹ bởi công tử Tắc Kè Hoa vừa đổi màu da sang tông xanh ngọc mát mẻ.". Bố cục: công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu đứng thảnh thơi trên cành cây thủy sinh trong Vườn Kính, màu da ánh lên sắc xanh ngọc bích sang trọng.
```
</details>

<details><summary>L343</summary>

```text
HÌNH L343 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các nghiên cứu sinh học hiện đại chỉ ra rằng ngoài khả năng ngụy trang, lớp da tắc kè hoa còn phản xạ mạnh tia cận hồng ngoại giúp giảm hấp thụ nhiệt mặt trời.". Bố cục: Sơ đồ tia sáng mặt trời phản xạ ngược lại từ cấu trúc tinh thể nano trên lớp da xanh của tắc kè hoa; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L344</summary>

```text
HÌNH L344 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa hết, đôi mắt tháp pháo độc nhất vô nhị của chúng còn sử dụng thấu kính phân kỳ đặc biệt để đo chính xác khoảng cách tới con mồi chỉ bằng một mắt!". Bố cục: Hình minh họa mặt cắt nhãn cầu tắc kè hoa với tia lấy nét hình học vàng kim đo khoảng cách tới chú dế nhỏ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L345</summary>

```text
HÌNH L345 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ trí nhớ không gian sắc sảo, Tắc Kè Hoa nhớ chính xác từng nhánh cây và vị trí lá rậm trong khu vườn rộng lớn để di chuyển êm ru giữa màn đêm.". Bố cục: công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu khẽ xoay một mắt nhìn thẳng vào ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối, mắt còn lại vẫn lơ đãng quan sát chiếc lá dương xỉ bên cạnh.
```
</details>

<details><summary>L346</summary>

```text
HÌNH L346 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng công tử sành điệu vừa nghe bị nghi ngờ chui ống gió liền giãy nảy lên, khẳng định bộ vest lụa mới may của mình tuyệt đối không bao giờ chịu dính bụi!". Bố cục: công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu vuốt phẳng vạt áo lụa xanh ngọc, hất cằm đầy kiêu hãnh khiến chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng đứng sau khẽ bật cười.
```
</details>

<details><summary>L347</summary>

```text
HÌNH L347 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngài Thám Tử bật đèn pin tia cực tím rọi lướt qua đôi găng tay của công tử, nhưng kỳ lạ thay lại chẳng tìm thấy bất kỳ dấu vết dầu mỡ nào của đường ống gió!". Bố cục: Tia sáng tím từ đèn pin của ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối quét qua đôi tay sạch bong của công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu, không một hạt bụi phát sáng nào hiện ra.
```
</details>

<details><summary>L348</summary>

```text
HÌNH L348 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bù lại, ánh sáng tím lại làm lộ ra một đặc điểm sinh học cực kỳ thú vị: dưới tia cực tím, các hoa văn xương trên đầu tắc kè hoa phát sáng rực màu xanh lam huyền ảo.". Bố cục: Cận cảnh chiếc đầu tắc kè hoa phát sáng họa tiết xương huỳnh quang xanh dương dưới ánh đèn tia cực tím; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L349</summary>

```text
HÌNH L349 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các nhà khoa học tin rằng tín hiệu phát sáng bí mật này giúp chúng nhận diện đồng loại và đánh giá sức khỏe bạn đời giữa tán rừng nhiệt đới rậm rạp.". Bố cục: Hai chú tắc kè hoa đậu trên cành cây tối màu, trao đổi tín hiệu phát sáng lấp lánh trên mào đầu; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L35</summary>

```text
HÌNH L35 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trên đời này không có bóng ma nào biết dùng ổ khóa cơ khí đâu anh bạn nhỏ ạ. Mọi màn ảo thuật đều có công cụ vật lý đứng đằng sau cả!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối khẽ bật cười vỗ nhẹ lên vai chú cú mèo trưởng tàu, ánh mắt đầy tự tin và điềm tĩnh.
```
</details>

<details><summary>L350</summary>

```text
HÌNH L350 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Công tử Tắc Kè Hoa khoái chí cười tít mắt, bảo rằng đây chính là trang sức dạ hội tự nhiên giúp anh ta tỏa sáng trong mọi bữa tiệc đêm không cần đèn chùm!". Bố cục: công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu xoay người tạo dáng lịch lãm dưới ánh đèn tím khiến chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng phải vỗ tay tán thưởng.
```
</details>

<details><summary>L351</summary>

```text
HÌNH L351 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng nếu đôi tay công tử hoàn toàn sạch sẽ không dính bụi ống gió, vậy rốt cuộc ai mới là người đã leo lên trần toa tàu và để lại chiếc lông vũ xám kia?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối tắt đèn pin tia cực tím, nheo mắt nhìn ra hành lang tối dẫn tới toa cuối cùng của đoàn tàu.
```
</details>

<details><summary>L352</summary>

```text
HÌNH L352 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã! Thám Tử Cáo Đỏ chợt nhớ ra chiếc tổ khổng lồ của Đại Bàng Harpy rộng tới gần 2 mét ngoài rừng Amazon thường được lót thêm lá xanh tươi mỗi tuần.". Bố cục: Hình minh họa chiếc tổ đại bàng rộng lớn trên tán cây cao với những cành lá xanh rì nổi bật giữa rừng thẫm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L353</summary>

```text
HÌNH L353 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chính tập tính giữ vệ sinh tổ cực kỳ kỹ lưỡng ấy chứng tỏ nữ phi công Harpy rất ghét bụi bẩn và tuyệt đối không bao giờ chui vào ống gió đầy dầu mỡ!". Bố cục: phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm đứng ở khung cửa nối toa, phủi nhẹ đôi găng tay da phi công với ánh mắt kiêu hãnh đầy tự tin.
```
</details>

<details><summary>L354</summary>

```text
HÌNH L354 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đúng là một chứng cứ vật lý thuyết phục! Sải cánh 2 mét không thể xoay xở trong ống gió nhỏ được. Nhưng có một người bạn cùng ở khu rừng nhiệt đới lại chui vừa khít đấy!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối gật đầu xác nhận rồi xoay người nhìn về phía cánh cửa kính xanh biếc của Toa Số Mười: Vườn Kính Tắc Kè Hoa!
```
</details>

<details><summary>L355</summary>

```text
HÌNH L355 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bậc thầy leo trèo có đuôi làm chi thứ 5 và đầu phát sáng tia cực tím... Hãy xem công tử Tắc Kè Hoa giải thích thế nào về những vết bám trên ống thông gió!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối rút chiếc đèn pin tia cực tím nhỏ trong túi áo dạ ra, bước nhanh sang khoang Vườn Kính kế bên!
```
</details>

<details><summary>L356</summary>

```text
HÌNH L356 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Toa Số Mười được trang trí như một nhà kính thực vật học Art Deco lộng lẫy với hàng trăm nhành cây xanh mướt và ánh đèn pha lê dịu nhẹ.". Bố cục: Toàn cảnh Toa Vườn Kính Art Deco lung linh bảy sắc cầu vồng qua những tấm kính màu, công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu bám chặt cành cây; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L357</summary>

```text
HÌNH L357 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Công tử Tắc Kè Hoa thắt cà vạt đen công sở ngay ngắn, đang cố nép mình vào tán lá xanh, 2 mắt tháp pháo đảo tròn lo lắng nhìn cửa toa bật mở.". Bố cục: công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu chuyển màu da xanh lục hòa lẫn vào tán lá, nhưng chiếc cà vạt đen lại lộ rõ mồn một giữa lùm cây; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L358</summary>

```text
HÌNH L358 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thôi nào công tử, đừng giả vờ làm chiếc lá nữa, chiếc cà vạt đen kia tố cáo cậu rồi! Tôi cần hỏi cậu về những vết trượt nhỏ trên ống thông gió đồng thau!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bước tới dưới tán cây, chỉ kính lúp thẳng lên vị trí chú tắc kè hoa đang bám lơ lửng.
```
</details>

<details><summary>L359</summary>

```text
HÌNH L359 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trần toa thông gió bằng đồng rất trơn và hẹp. Chỉ có một bậc thầy leo trèo kích thước gọn nhẹ như cậu mới bám dính lên đó được trong bóng tối!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nhướng mày hỏi bằng giọng trầm ấm nhưng sắc bén, khiến chú tắc kè lập tức đổi sang màu vàng chanh!
```
</details>

<details><summary>L36</summary>

```text
HÌNH L36 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mảnh ghép manh mối đầu tiên đã vào túi áo. Quá nhiều nghi phạm có năng lực siêu phàm, nhưng sự thật bao giờ cũng chỉ có một!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cất cẩn thận chiếc lọ thủy tinh vào túi trong áo choàng dạ nâu, chỉnh lại mũ phớt ngay ngắn.
```
</details>

<details><summary>L360</summary>

```text
HÌNH L360 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ái chà! Bị nhìn thấu rồi sao... à không! Ý tôi là... đúng là tôi leo trèo giỏi thật, nhưng tôi chỉ leo lên đó hít thở không khí cho đỡ ngột ngạt thôi mà!". Bố cục: công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu giật bắn người rung lắc chiếc cà vạt đen, vội vàng xua hai bàn tay nhỏ nhắn đầy phân trần; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L361</summary>

```text
HÌNH L361 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngài thám tử nhìn bàn tay tôi đi! Làm sao tôi cầm nổi hộp đựng Viên Ngọc Tiến Hóa nặng trịch khi mà tay chân tôi được thiết kế chỉ để kẹp chặt cành cây?". Bố cục: công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu giơ cả hai bàn chân trước và sau ra trước mặt thám tử để chứng minh mình vô tội; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L362</summary>

```text
HÌNH L362 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoa học 5 2013 của Herrel mô tả bàn chân kìm đối xứng zygodactyl của tắc kè hoa như một kiệt tác cơ khí hoàn hảo!". Bố cục: Cận cảnh bàn chân trước và sau của công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu nắm chặt lấy thanh đồng tròn như hai gọng kìm thợ mộc; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L363</summary>

```text
HÌNH L363 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ở 2 chân trước, 2 ngón hướng ra ngoài và 3 ngón hướng vào trong; còn ở 2 chân sau thì ngược lại, 3 ngón ngoài kẹp 2 ngón trong!". Bố cục: Sơ đồ giải phẫu đối xứng hai ngón và ba ngón kẹp chặt quanh cành cây của công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu cực kỳ chắc chắn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L364</summary>

```text
HÌNH L364 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa hết, chiếc đuôi dài cuộn tròn còn đóng vai trò như chi thứ 5 hoàn chỉnh có khả năng chịu trọn trọng lượng cơ thể khi vươn người qua khoảng trống!". Bố cục: công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu buông cả bốn chân ra chỉ dùng chiếc đuôi xoắn ốc treo ngược thân mình lơ lửng dưới thanh đồng thau; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L365</summary>

```text
HÌNH L365 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chân kìm khóa chặt, đuôi làm chi thứ 5... Nhưng có một bí mật về công tử Tắc Kè Hoa mà ngay cả trong bóng tối hoàn toàn cũng khiến hắn bị phát hiện!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mỉm cười bí ẩn, rút từ trong túi áo dạ ra một chiếc đèn pin nhỏ phát ánh sáng tím kỳ lạ!
```
</details>

<details><summary>L366</summary>

```text
HÌNH L366 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Quý vị hãy xem điều kỳ diệu gì xảy ra khi tôi chiếu tia cực tím lên đỉnh đầu công tử Tắc Kè Hoa nhé!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bấm công tắc bật luồng sáng tia cực tím chiếu thẳng lên hộp sọ của công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu trong góc tối!
```
</details>

<details><summary>L367</summary>

```text
HÌNH L367 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vụt! Toàn bộ các gờ xương trên sống mũi, đỉnh đầu và quanh hốc mắt của công tử Tắc Kè Hoa bỗng phát sáng huỳnh quang xanh lam rực rỡ như đèn neon!". Bố cục: Đầu của công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu phát sáng rực rỡ các đường viền hoa văn xanh lam neon tuyệt đẹp dưới ánh đèn cực tím; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L368</summary>

```text
HÌNH L368 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Phát hiện gây chấn động 5 2018 của Prötzel trên tạp chí khoa học tự nhiên chứng minh gờ xương đầu tắc kè hoa phát huỳnh quang sinh học!". Bố cục: Tranh minh họa khoa học gờ xương sọ công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu phát tia sáng huỳnh quang xanh lam dưới đèn UV cổ điển; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L369</summary>

```text
HÌNH L369 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Lớp vảy mỏng trong suốt phủ trên các u xương hộp sọ hoạt động như cửa sổ cho tia cực tím đi qua, kích thích xương phát ra ánh sáng xanh lam giao tiếp bí mật trong rừng!". Bố cục: Hai chú công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu nhìn nhau phát sáng những chấm huỳnh quang xanh lam lấp lánh giữa tán rừng tối; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L37</summary>

```text
HÌNH L37 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Quý vị hành khách thân mến, xin hãy thắt chặt dây an toàn và giữ nguyên vị trí. Đừng tin bất kỳ lời khai ngoại phạm nào ngay lúc này!". Bố cục: Khung cảnh toàn đoàn tàu chạy xuyên đêm giữa vùng núi tuyết trắng xóa, ánh đèn vàng ấm áp hắt qua từng ô cửa sổ toa tàu; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L370</summary>

```text
HÌNH L370 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa dừng lại ở đó, công tử Tắc Kè Hoa còn sở hữu thêm tầng tế bào sắc tố iridophore nằm sâu bên dưới da chuyên dùng để phản xạ lại tia hồng ngoại mặt trời!". Bố cục: Lát cắt phóng đại làn da công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu cho thấy tầng tinh thể sâu phản xạ các mũi tên nhiệt hồng ngoại màu đỏ bật ngược trở ra; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L371</summary>

```text
HÌNH L371 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và mỗi buổi sáng sớm lạnh giá trên tàu, cậu ta lại tự động chuyển da sang màu đen thẫm để hấp thụ tối đa hơi ấm trước khi bắt đầu ngày mới!". Bố cục: công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu chuyển sang màu xám đen đứng sưởi ấm dưới bóng đèn vàng trong toa vườn kính, đồng hồ nhiệt kế tăng dần; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L372</summary>

```text
HÌNH L372 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và đó cũng là lý do công tử Tắc Kè Hoa có chứng cứ ngoại phạm! Nếu cậu ta chui vào ống thông gió tối om, ánh sáng tia cực tím từ đèn khử trùng hành lang sẽ làm đầu cậu ta sáng rực như bóng đèn rồi!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối tắt đèn UV rồi vỗ nhẹ vai công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu đang thở phào nhẹ nhõm chuyển lại màu xanh lá êm dịu.
```
</details>

<details><summary>L373</summary>

```text
HÌNH L373 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thêm nữa, với thói quen ghi nhớ bản đồ vị trí từng cành cây quen thuộc, cậu ta chẳng bao giờ chịu rời khỏi vườn kính an toàn của mình lúc nửa đêm đâu!". Bố cục: công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu gật đầu liên tục, ôm chặt nhành cây xanh như ôm phao cứu sinh đầy nhẹ nhõm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L374</summary>

```text
HÌNH L374 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vậy là 9 trên 10 hành khách đều có lý do hợp lý rồi sao thám tử?! Chỉ còn duy nhất Bà Trùm Linh Cẩu Đốm ở Toa Số 11 thôi!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng lật vội cuốn sổ đếm tên nghi phạm, cánh rung lên bần bật vì hồi hộp; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L375</summary>

```text
HÌNH L375 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sau khi rời Vườn Kính, Thám Tử Cáo Đỏ bước vào Toa Thảo Nguyên nơi bà trùm Linh Cẩu Đốm đang ngồi ung dung nhâm nhi món sườn hầm xương cứng.". Bố cục: bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực ngồi vắt chân trên ghế nhung đỏ của Toa Thảo Nguyên, chiếc trâm cài vàng lấp lánh trên ve áo choàng lông.
```
</details>

<details><summary>L376</summary>

```text
HÌNH L376 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong thế giới hoang dã, linh cẩu đốm nổi tiếng với sức bền chạy đường dài đáng nể, có thể duy trì tốc độ 40 cây số một giờ suốt nhiều dặm liền.". Bố cục: Minh họa đàn linh cẩu chạy bền bỉ qua vùng thảo nguyên vàng rực dưới ánh hoàng hôn châu Phi cổ điển; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L377</summary>

```text
HÌNH L377 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Điểm kỳ dị hơn nữa nằm ở hệ tiêu hóa siêu hạng: chúng nghiền nát xương động vật giàu canxi rồi thải ra phân trắng tinh như phấn viết bảng!". Bố cục: Cận cảnh mẫu xương trắng và sơ đồ dạ dày axit mạnh mẽ được vẽ bằng đường nét Art Deco vàng kim; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L378</summary>

```text
HÌNH L378 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không chỉ săn mồi giỏi, bầy linh cẩu còn tổ chức tuần tra ranh giới lãnh thổ rất bài bản và giao tiếp bằng hơn 10 kiểu tiếng kêu khác nhau tùy thứ bậc.". Bố cục: bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực gõ nhẹ chiếc gậy ba toong đầu sư tử xuống sàn gỗ, ra hiệu cho bản đồ ranh giới thảo nguyên hiện ra sau lưng.
```
</details>

<details><summary>L379</summary>

```text
HÌNH L379 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bà trùm cười khà khà khẳng định nếu mình muốn lấy chiếc đồng hồ vàng, bà sẽ đi thẳng vào cửa chính chứ chẳng thèm chui rúc ống thông gió làm gì cho bẩn áo!". Bố cục: bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực ngửa cổ cười sảng khoái đầy quyền lực, làm ngài chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng vội lùi lại một bước chỉnh ngay cà vạt.
```
</details>

<details><summary>L38</summary>

```text
HÌNH L38 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bởi vì sau cánh cửa gỗ gụ đầu tiên kia, nghi phạm số một đang chờ sẵn với một bí mật âm thanh mà ngay cả sách giáo khoa cũng ít khi nhắc tới!". Bố cục: Cánh cửa gỗ sồi chạm khắc biểu tượng rắn hổ mang bằng đồng thau khẽ hé mở trong làn khói trắng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L380</summary>

```text
HÌNH L380 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nghe câu nói ấy kết hợp với vệt phấn trắng kỳ lạ ở đầu toa 6, ánh mắt của Thám Tử Cáo Đỏ chợt lóe sáng một tia suy đoán cực kỳ táo bạo!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối khựng lại, đôi tai cáo dựng đứng lên khi liên kết vệt bột trắng ban nãy với chi tiết vừa nghe từ bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực.
```
</details>

<details><summary>L381</summary>

```text
HÌNH L381 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Xét về cấu trúc xã hội, bầy linh cẩu đốm tuân theo chế độ mẫu hệ tuyệt đối, nơi ngay cả con cái non tuổi nhất vẫn có địa vị cao hơn con đực trưởng thành.". Bố cục: Bức tranh Art Deco mô tả nữ hoàng linh cẩu ngồi trên ngai đá cao giữa thảo nguyên, phía dưới là cả đàn cúi chào; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L382</summary>

```text
HÌNH L382 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Điều đáng kinh ngạc là não bộ vùng thùy trán của linh cẩu đốm phát triển rất mạnh, giúp chúng giải quyết các bài toán hợp tác nhóm phức tạp ngang ngửa loài linh trưởng!". Bố cục: Sơ đồ hộp sọ linh cẩu ánh vàng với phần thùy trán phát sáng rực rỡ kết nối các đường mạng lưới tư duy; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L383</summary>

```text
HÌNH L383 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thảo nào bà trùm trên tàu luôn giữ phong thái điềm tĩnh như đang điều hành cả một tập đoàn lớn, chẳng hề nao núng trước ánh mắt soi xét của thám tử lừng danh.". Bố cục: bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực nhấp ngụm trà hoa cúc thanh tao, khẽ liếc nhìn ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bằng nụ cười nửa miệng đầy tự tin.
```
</details>

<details><summary>L384</summary>

```text
HÌNH L384 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng chính trí thông minh vượt trội ấy lại là lý do khiến bà trùm có thể tính toán chuẩn xác từng phút một để phối hợp nhịp nhàng trong vụ mất tích bí ẩn đêm nay!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối rút chiếc đồng hồ bỏ túi bằng bạc ra đối chiếu kim phút, khuôn mặt thoáng hiện nụ cười hiểu chuyện.
```
</details>

<details><summary>L385</summary>

```text
HÌNH L385 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không chỉ có trí óc sắc bén, hàm răng và cơ nhai khổng lồ của Linh Cẩu Đốm tạo ra lực cắn ngang ngửa gấu nâu, nghiền vụn cả xương đùi linh dương cứng nhất.". Bố cục: Hình minh họa cắt lớp hàm răng chắc khỏe của linh cẩu với các đường nét lực cắn vàng kim sắc lẹm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L386</summary>

```text
HÌNH L386 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ấy thế mà khi ở gần đàn con nhỏ, bà mẹ linh cẩu lại cực kỳ dịu dàng, chăm chút từng miếng ăn và bảo vệ con trước cả sư tử đầu đàn hung dữ!". Bố cục: bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực khẽ vuốt chiếc trâm cài vàng hình sư tử trên ngực áo, ánh mắt chợt dịu lại đầy tình cảm.
```
</details>

<details><summary>L387</summary>

```text
HÌNH L387 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chính sự kết hợp giữa bộ não thông minh, sức bền chạy đường dài và tinh thần đồng đội sắt đá khiến Linh Cẩu Đốm trở thành đối thủ khó lường nhất trên thảo nguyên.". Bố cục: Bức tranh Art Deco mô tả đàn linh cẩu xếp đội hình bán nguyệt dưới ánh trăng vàng rực rỡ trên thảo nguyên; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L388</summary>

```text
HÌNH L388 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đúng thế! Mà bà trùm này lại đang đòi lật đổ chính anh để nắm quyền kiểm soát đoàn tàu! Hãy sang Toa Thảo Nguyên gặp kẻ mưu trí nhất đêm nay!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đội lại chiếc mũ phớt fedora, bước thẳng tới cánh cửa mạ vàng khắc hình vương miện của Toa Số Mười Một!
```
</details>

<details><summary>L389</summary>

```text
HÌNH L389 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Toa Số 11 được bài trí sang trọng bậc nhất trên chuyến tàu Hoang Dã Express, với rèm nhung vàng đồng, thảm da báo giả và ngai gỗ chạm khắc tinh xảo.". Bố cục: Toàn cảnh Toa Thảo Nguyên Hoàng Gia Art Deco rực rỡ ánh vàng đồng, bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực ngồi vắt chân trên ngai gỗ đầy uy nghi; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L39</summary>

```text
HÌNH L39 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nào, hãy cùng tôi bước vào Toa Số Một và bắt đầu cuộc thẩm vấn lịch sử trên chuyến tàu Hoang Dã Express!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đặt tay lên nắm đấm cửa bằng đồng thau sáng bóng, đẩy mạnh cánh cửa tiến vào toa thứ nhất.
```
</details>

<details><summary>L390</summary>

```text
HÌNH L390 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bà trùm Linh Cẩu Đốm đội chiếc vương miện vàng lệch nhẹ trên đầu, chuỗi ngọc trai trắng lấp lánh trước ngực, ánh mắt sắc sảo nhìn thẳng vào ngài Thám Tử Cổ Điển.". Bố cục: bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực khẽ xoay chiếc nhẫn vàng trên ngón tay, nhếch mép cười kiêu kỳ khi thấy ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bước vào.
```
</details>

<details><summary>L391</summary>

```text
HÌNH L391 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chào quý bà quyền lực của đồng cỏ. Có 2 nhân chứng khai rằng trước khi tàu vào đường hầm, quý bà từng hỏi thăm rất kỹ về cơ chế khóa kép của tủ kính toa trung tâm!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đặt chiếc mũ phớt lên bàn trà đồng thau, mở sổ tay đọc rõ lời khai của nhân viên phục vụ toa tàu.
```
</details>

<details><summary>L392</summary>

```text
HÌNH L392 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đừng nói với tôi là quý bà hỏi cho vui. Một kẻ đứng đầu gia tộc 8 mươi thành viên chẳng bao giờ làm việc gì mà không có tính toán chiến lược!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối kéo ghế ngồi đối diện, dùng kính lúp soi thẳng vào ánh mắt tự tin của bà trùm Linh Cẩu Đốm.
```
</details>

<details><summary>L393</summary>

```text
HÌNH L393 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thám tử quả nhiên nhìn người rất chuẩn xác! Tôi có hỏi thăm cái khóa kép đó thật... bởi vì tôi thích những câu đố đòi hỏi sự hợp tác thông minh!". Bố cục: bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực bật cười sang sảng, gõ nhẹ chuỗi ngọc trai trắng rồi chỉ tay về phía một chiếc hộp gỗ khóa hai đầu dây đặt trên bàn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L394</summary>

```text
HÌNH L394 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đừng đem mấy lời đồn ngu ngốc trong phim hoạt hình ra đánh giá trí tuệ của tôi nhé thám tử. Về khoản giải đố phối hợp đồng đội, cả khu rừng phải gọi tôi bằng sư phụ!". Bố cục: bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực đẩy chiếc hộp câu đố có hai sợi dây thừng nhỏ về phía ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối, ánh mắt đầy thách thức.
```
</details>

<details><summary>L395</summary>

```text
HÌNH L395 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không hề nói quá chút nào đâu quý vị hành khách! Năm 2009, Christine Drea và Allisa Carter đã thực hiện một thí nghiệm chấn động!". Bố cục: Tranh minh họa phòng thí nghiệm thực địa: hai chú bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực phối hợp kéo cùng lúc hai đầu dây để mở nắp hộp thức ăn trên cao; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L396</summary>

```text
HÌNH L396 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các nhà khoa học thiết kế một bệ thức ăn treo cao đòi hỏi phải có 2 cá thể kéo cùng lúc 2 sợi dây mới mở được nắp hộp; nếu chỉ 1 con kéo thì thất bại hoàn toàn!". Bố cục: Sơ đồ chiếc hộp gỗ cơ khí với hai sợi dây thừng kéo song song; một chú bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực chờ đợi bạn đồng hành tới cùng kéo; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L397</summary>

```text
HÌNH L397 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Kết quả khiến cả giới nghiên cứu sửng sốt: các cặp Linh Cẩu Đốm giải thành công 100% thử thách, phối hợp ăn ý ngay từ lần đầu mà không cần huấn luyện trước!". Bố cục: Cặp đôi bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực mỉm cười đập tay ăn mừng khi chiếc hộp mở tung dễ dàng ngay trong lần thử nghiệm đầu tiên; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L398</summary>

```text
HÌNH L398 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí khi so sánh tốc độ xử lý vấn đề nhóm, Linh Cẩu Đốm còn giải quyết câu đố nhanh và hiệu quả hơn cả loài tinh tinh thông minh bậc nhất!". Bố cục: Biểu đồ cột so sánh tốc độ giải đố vượt trội của bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực so với các loài linh trưởng trong thí nghiệm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L399</summary>

```text
HÌNH L399 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Một bộ óc tập thể siêu việt! Nhưng làm sao một loài thú ăn thịt đồng cỏ lại sở hữu khả năng tư duy chiến lược sắc bén tới nhường ấy?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chắp hai tay sau lưng đi vòng quanh bàn trà, đôi mắt lộ rõ sự thán phục trước trí thông minh của loài linh cẩu.
```
</details>

<details><summary>L40</summary>

```text
HÌNH L40 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cánh cửa toa số một vừa khép lại, một luồng âm thanh trầm đục rền vang khiến ly rượu vang trên bàn gỗ rung lên lách tách!". Bố cục: Khoang tàu hạng nhất trang trí rèm nhung đỏ ruby, chiếc ly pha lê trên bàn gỗ rung nhẹ bởi sóng âm trầm lan tỏa; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L400</summary>

```text
HÌNH L400 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Câu trả lời nằm ngay bên trong cấu trúc vỏ não trước khổng lồ của dòng họ nhà tôi đấy thám tử ạ!". Bố cục: bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực chạm nhẹ ngón tay lên vương miện vàng, phía sau hiện lên hình ảnh chiếu X-quang hộp sọ phát sáng vùng não trước; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L401</summary>

```text
HÌNH L401 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nghiên cứu 5 2007 của Kay Holekamp chỉ ra rằng Linh Cẩu Đốm có phần vỏ não trước phát triển vượt trội tỷ lệ thuận với độ phức tạp của xã hội đàn!". Bố cục: Hình ảnh cắt lớp não bộ bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực với phần thùy trán phát sáng vàng rực kết nối hàng chục điểm mạng lưới; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L402</summary>

```text
HÌNH L402 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Để sinh tồn trong một đế chế đông tới hàng chục cá thể, mỗi con linh cẩu phải ghi nhớ chính xác ai cao hơn ai, ai là đồng minh của ai và ai vừa nợ mình một ân huệ!". Bố cục: Sơ đồ mạng lưới xã hội hình kim tự tháp của bầy bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực nối bằng những sợi chỉ vàng lấp lánh phức tạp; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L403</summary>

```text
HÌNH L403 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cứ mỗi lần giải quyết xung đột hay lập liên minh tranh giành quyền lực, não bộ của chúng lại được rèn luyện hệt như những chính trị gia lão luyện!". Bố cục: Hai chú bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực bắt tay bàn bạc chiến lược bên bàn bản đồ thảo nguyên cổ điển dưới ánh đèn lồng vàng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L404</summary>

```text
HÌNH L404 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa hết đâu nhé, các nhà sinh vật học 5 2 ngàn 10 3 của Theis còn phát hiện thêm một bí mật khó tin về hệ thống liên lạc mùi hương của quý bà!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối giơ kính lúp soi một ống nghiệm nhỏ thu thập mùi hương đặc trưng bên cửa toa thảo nguyên.
```
</details>

<details><summary>L405</summary>

```text
HÌNH L405 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đúng thế! Mỗi gia tộc Linh Cẩu Đốm có một đội quân vi khuẩn lên men riêng biệt sống trong tuyến mùi, tạo ra chữ ký mùi hương độc quyền không thể làm giả!". Bố cục: Sơ đồ các phân tử mùi hương lấp lánh và vi khuẩn lên men tạo thành con dấu gia tộc riêng cho từng bầy bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L406</summary>

```text
HÌNH L406 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ vậy dù đi xa hàng chục cây số trong đêm tối, chỉ cần ngửi lướt qua dấu mùi trên ngọn cỏ là biết ngay đây là người nhà hay kẻ lạ đột nhập!". Bố cục: bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực ngẩng cao đầu đánh hơi làn gió đêm, đôi tai dựng đứng nhận diện chính xác mùi quen thuộc; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L407</summary>

```text
HÌNH L407 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thêm vào đó, trái tim của loài linh cẩu nặng tới gần 1% trọng lượng cơ thể, giúp chúng chạy đuổi mồi đường dài bền bỉ mà chẳng hề biết mệt!". Bố cục: Hình minh họa trái tim khỏe mạnh phát sáng vàng kim trong lồng ngực bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực đang sải bước trên thảo nguyên; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L408</summary>

```text
HÌNH L408 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vậy thì chết chắc rồi thám tử ơi! Trí thông minh hơn cả tinh tinh, lại biết phối hợp mở khóa kép, vậy bà trùm này dư sức mở tủ kính toa trung tâm rồi!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng giơ cao kìm đục vé chỉ thẳng vào mặt bà trùm bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực, đôi cánh cú mèo rung bần bật; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L409</summary>

```text
HÌNH L409 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã anh bạn trưởng tàu! Nếu tôi dùng trí thông minh của mình để mở tủ kính, tôi cần gì phải đập vỡ mặt kính pha lê làm rơi mảnh vụn đầy sàn nhà chứ?!". Bố cục: bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực bật cười khẩy đầy khinh khỉnh, gõ nhẹ móng vuốt lên chiếc bàn gỗ gụ bóng loáng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L41</summary>

```text
HÌNH L41 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngài Rắn Hổ Mang Chúa đang ngồi uy nghi trên chiếc ghế bành mạ vàng, cổ dựng cao sừng sững như một vị bá tước khó tính.". Bố cục: ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc ngồi vắt vẻo trên ghế nhung đỏ, vương miện vàng lấp lánh, ánh mắt lạnh lùng nhìn thẳng vào cửa toa; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L410</summary>

```text
HÌNH L410 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Rời Toa Thảo Nguyên của Chuyến Tàu Xuyên Đêm, ngài Thám Tử lật lại cuốn sổ da, rà soát từng chứng cứ vật lý tưởng chừng rời rạc từ đầu hành trình tới giờ.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối trải bản sơ đồ toàn bộ mười một toa tàu lên bàn đèn, dùng bút chì đỏ khoanh tròn các vị trí manh mối.
```
</details>

<details><summary>L411</summary>

```text
HÌNH L411 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Một vết răng tam giác trên rèm nhung, một sợi chỉ đỏ vướng dưới đế giày, một chiếc lông vũ xám ở cửa gió trần, và vệt bột phấn trắng trên tay nắm cửa!". Bố cục: Bốn ô kính lúp Art Deco xếp hàng ngang, mỗi ô phóng đại một manh mối: vết cắt, sợi chỉ đỏ, lông vũ và bột phấn trắng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L412</summary>

```text
HÌNH L412 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi ghép 4 dữ kiện ấy theo đúng trình tự thời gian từ lúc đồng hồ điểm 12 giờ đêm, một kịch bản tinh vi không ngờ bỗng hiện lên rõ mồn một.". Bố cục: Mặt đồng hồ quả lắc cổ chỉ đúng nửa đêm với kim giây vàng chạy ngược lại để tái hiện thời gian gây án; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L413</summary>

```text
HÌNH L413 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hóa ra 0 hành khách nào làm việc một mình, mà cả 4 dấu vết đều thuộc về những thời điểm khác nhau khi đoàn tàu vừa vượt qua đường hầm đá tối!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối khẽ gõ tẩu thuốc vào thái dương, ghép bốn mảnh giấy ghi chú cạnh nhau trên mặt bàn gỗ.
```
</details>

<details><summary>L414</summary>

```text
HÌNH L414 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bác Trưởng Tàu Tê Giác đứng bên cạnh nghe tới đây thì toát mồ hôi hột, vội lấy khăn chấm trán vì sợ chính mình cũng bị liệt vào danh sách đồng phạm!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng giật mình làm rơi chiếc còi đồng thau xuống sàn, hai tay giơ lên thanh minh rối rít trước ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối.
```
</details>

<details><summary>L415</summary>

```text
HÌNH L415 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thám Tử Cáo Đỏ phì cười vỗ vai bác Trưởng Tàu, bảo bác hãy yên tâm cầm đèn lồng dẫn đường xuống kiểm tra ổ khóa két sắt ở tầng hầm phía dưới.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối vỗ nhẹ vai chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng trấn an rồi ra hiệu về phía cánh cửa cầu thang sắt dẫn xuống khoang dưới.
```
</details>

<details><summary>L416</summary>

```text
HÌNH L416 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trên đường bước xuống cầu thang xoắn, ngài Thám Tử tổng kết lại một phát hiện thú vị: tất cả 10 vị khách đều sở hữu cơ chế phòng vệ và săn mồi mang tính chuyên môn hóa cực cao.". Bố cục: Hình đồ họa Art Deco chia mười ô vuông vàng kim tượng trưng cho mười siêu năng lực sinh học của mười loài vật; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L417</summary>

```text
HÌNH L417 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Từ nọc độc thần kinh của Hổ Mang Chúa, lớp giáp sừng của Tê Tê cho tới khả năng giữ nhiệt nước màu nóng của Cá Mập Trắng và Megalodon thời tiền sử.". Bố cục: Ba biểu tượng nọc độc, khiên vảy sừng và ngọn lửa tim tỏa sáng nối tiếp nhau trên nền xanh thẫm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L418</summary>

```text
HÌNH L418 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bác Trưởng Tàu Tê Giác nghe xong liền gật gù cảm thán rằng làm người giữ vé trên chuyến tàu toàn siêu sao thế giới tự nhiên đúng là áp lực ngang ngửa đi vào rừng Amazon!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng lau mồ hôi trán, tay ôm chặt cuống vé đồng thau bước từng bậc thang sắt xuống tầng hầm.
```
</details>

<details><summary>L419</summary>

```text
HÌNH L419 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và cũng chính vì hiểu rõ bản tính từng loài, kẻ chủ mưu thực sự đã khéo léo mượn đặc điểm của nhiều hành khách để tạo ra màn đánh lạc hướng hoàn hảo nhất!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối dừng chân trước cánh cửa sắt nặng nề của Toa Hầm Hàng Hóa, tay đặt lên tay nắm cửa lạnh buốt.
```
</details>

<details><summary>L42</summary>

```text
HÌNH L42 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chào ngài bá tước rừng rậm. Trong 30 giây tàu tắt đèn vừa qua, hành khách ở toa bên cạnh nghe thấy 1 tiếng gầm trầm như chó ngao chứ không phải tiếng rít!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bước tới kéo ghế ngồi đối diện, nhẹ nhàng đặt chiếc đồng hồ quả quýt lên mặt bàn.
```
</details>

<details><summary>L420</summary>

```text
HÌNH L420 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bà trùm nói hoàn toàn chính xác! Đây chính là điểm mấu chốt khiến vụ án tối nay trở nên kỳ lạ nhất trong sự nghiệp của tôi!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đột ngột đứng sững lại, hai mắt mở to khi mọi mảnh ghép rời rạc bỗng nhiên khớp lại thành một bức tranh hoàn chỉnh!
```
</details>

<details><summary>L421</summary>

```text
HÌNH L421 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng trước khi tập hợp tất cả mọi người, tôi cần xuống Toa Hầm Hàng Hóa phía dưới kiểm tra một bằng chứng cuối cùng để khóa chặt toàn bộ suy luận!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối xoay người phất tà áo choàng dạ nâu bước nhanh ra cầu thang xoắn dẫn xuống Toa Hầm Hàng Hóa!
```
</details>

<details><summary>L422</summary>

```text
HÌNH L422 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Toa Hầm Hàng Hóa nằm ngay bên dưới Toa Trung Tâm, chật kín những hòm gỗ đóng dấu hải quan, dây thừng và ánh đèn bão vàng vọt rung lắc.". Bố cục: Toàn cảnh Toa Hầm Hàng Hóa Art Deco với các thùng gỗ sồi cổ điển, ánh đèn lồng đung đưa và làn hơi nước mỏng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L423</summary>

```text
HÌNH L423 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngài Thám Tử Cổ Điển đặt chiếc hộp đựng mẫu vật lên bàn gỗ, cẩn thận xếp cạnh nhau 4 manh mối thu được từ đầu đêm tới giờ.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đặt lên bàn mảnh kính pha lê vỡ, sợi chỉ nhung đỏ ruby, vài hạt sỏi nhỏ và chiếc lông vũ màu xám tro.
```
</details>

<details><summary>L424</summary>

```text
HÌNH L424 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nào anh bạn cú mèo trưởng tàu, anh có thấy điều kỳ lạ khi tôi đặt 4 vật chứng này nằm cạnh nhau dưới ánh kính lúp không?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối ra hiệu cho chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng bước lại gần bàn làm việc, tay giơ cao chiếc kính lúp đồng thau.
```
</details>

<details><summary>L425</summary>

```text
HÌNH L425 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thú thật là tôi thấy rối như tơ vò rồi thám tử ạ! Người thì gầm tần số thấp, kẻ ngủ nửa não, người lại phát sáng tia cực tím... chẳng biết ai là thủ phạm cả!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng gãi đầu làm lệch chiếc mũ kê-pi, đôi mắt tròn xoe nhìn chằm chằm vào bốn món đồ vật chứng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L426</summary>

```text
HÌNH L426 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy dùng vật lý học để tái hiện lại đúng 30 giây đèn tắt trong đường hầm vừa rồi. Bí mật nằm ở quy luật rơi của mảnh kính vỡ!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mở cuốn sổ tay vẽ sơ đồ hiện trường tủ kính pha lê vỡ tại Toa Trung Tâm.
```
</details>

<details><summary>L427</summary>

```text
HÌNH L427 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi tôi soi kỹ mặt cắt của những mảnh pha lê rơi trên tấm thảm nhung đỏ, toàn bộ các mảnh kính lớn đều văng ra... phía bên ngoài hành lang!". Bố cục: Sơ đồ đường bay của các mảnh kính vỡ văng từ trong tủ kính ra ngoài hành lang, trái ngược với cú đập từ bên ngoài; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L428</summary>

```text
HÌNH L428 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã! Nếu một tên trộm đứng ngoài đập vỡ tủ kính để thò tay vào lấy ngọc, mảnh kính vỡ phải bắn vào bên trong bệ nhung chứ?!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng chớp mắt ngạc nhiên, dùng kìm đục vé chỉ vào hướng mũi tên vẽ trên sơ đồ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L429</summary>

```text
HÌNH L429 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đúng thế! Mảnh kính bắn ra ngoài chứng tỏ lực tác động xuất phát từ một chiếc búa hẹn giờ gắn sẵn bên trong hộp... hoặc từ một cú đánh lạc hướng!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối gõ nhẹ tẩu gỗ lên bản vẽ, ánh mắt sắc lạnh lóe lên tia sáng của chân lý.
```
</details>

<details><summary>L43</summary>

```text
HÌNH L43 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngài đừng vội chối. Rắn thông thường không có dây thanh quản nên chỉ biết rít xì xì. Vậy tiếng gầm kỳ quái đó từ đâu mà chui ra?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối giơ kính lúp soi sát phần cổ họng của ngài rắn, nhướng mày chờ đợi câu trả lời.
```
</details>

<details><summary>L430</summary>

```text
HÌNH L430 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy xâu chuỗi lại toàn bộ sự thật vừa được kiểm chứng qua 10 toa tàu:". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối dùng sợi chỉ đỏ nối từng mảnh ghép trên bàn gỗ, từng điểm manh mối sáng lên rực rỡ.
```
</details>

<details><summary>L431</summary>

```text
HÌNH L431 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thứ nhất: Rắn Hổ Mang Chúa ghét khí lạnh, Cá Sấu ngủ nửa não canh cửa, Cá Voi Xanh và Megalodon bị khóa chặt sau 3 lớp kính cường lực!". Bố cục: Hình minh họa bốn hồ sơ của ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc, gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần, quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây và bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực được đóng dấu xanh ngoại phạm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L432</summary>

```text
HÌNH L432 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thứ 2: Rồng Komodo di chuyển chậm trong gió lạnh, Cá Mập Trắng bận hoảng loạn vì tin đồn Cá Voi Sát Thủ, còn Đại Bàng Harpy sải cánh 2 mét không chui vừa ống thông gió!". Bố cục: Ba hồ sơ của tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh, võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác và phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm lần lượt được đóng dấu xanh ngoại phạm ngay ngắn trên bàn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L433</summary>

```text
HÌNH L433 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thứ 3: Tắc Kè Hoa mà chui vào ống thông gió sẽ bị đèn UV hành lang chiếu sáng rực đầu như bóng đèn, còn Linh Cẩu Đốm thông minh chẳng bao giờ thèm đập vỡ kính thô bạo!". Bố cục: Hồ sơ của công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu và bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực cũng được xác nhận ngoại phạm hoàn toàn bằng chứng cứ khoa học; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L434</summary>

```text
HÌNH L434 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vậy thì chỉ còn lại duy nhất một người trên chuyến tàu này có đủ cả 3 điều kiện: đi lại hoàn hảo trong bóng tối, giữ sợi chỉ nhung đỏ và mang theo sỏi đá trong túi áo!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối từ từ giơ tấm thẻ hồ sơ cuối cùng còn lại trên bàn lên trước ngọn đèn dầu vàng rực!
```
</details>

<details><summary>L435</summary>

```text
HÌNH L435 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đặc vụ Tê Tê! Chính anh ta đã lẻn vào toa trung tâm lúc đèn tắt phải không thám tử?! Mau còng tay anh ta lại ngay!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng nhảy dựng lên định bấm còi báo động toàn tàu, nhưng ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối giơ tay ngăn lại kịp thời.
```
</details>

<details><summary>L436</summary>

```text
HÌNH L436 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bình tĩnh nào anh bạn cú mèo! Nếu Đặc vụ Tê Tê là tên trộm thật, tại sao cậu ta lại ngây thơ để rơi sỏi đá và giữ nguyên sợi chỉ đỏ trên áo cho tôi bắt bài dễ dàng thế?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bật cười hóm hỉnh, thu dọn toàn bộ vật chứng vào chiếc hộp da đen nhỏ gọn.
```
</details>

<details><summary>L437</summary>

```text
HÌNH L437 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và điều quan trọng nhất: làm sao một sinh vật không có lấy một chiếc răng nào lại có thể bẻ gãy chiếc ổ khóa đồng thau trên tủ kính được chứ?!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nhướng mày hỏi ngược lại, khiến chú cú mèo trưởng tàu đứng ngẩn người ra suy nghĩ.
```
</details>

<details><summary>L438</summary>

```text
HÌNH L438 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Dưới ánh đèn dầu vàng vọt của Toa Hầm Hàng Hóa, Thám Tử Cáo Đỏ rắc một lớp bụi phấn mỏng lên ổ khóa đồng thau của chiếc két sắt bị mở tung.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối thổi nhẹ nhúm bột phấn trắng mịn lên bề mặt ổ khóa két sắt cổ điển, làm lộ ra những vết xước kim loại tinh vi.
```
</details>

<details><summary>L439</summary>

```text
HÌNH L439 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Kỳ lạ thay, ổ khóa hoàn toàn không hề có dấu hiệu cạy phá thô bạo, mà được mở êm ái bằng chính chiếc chìa khóa dự phòng cất trong phòng trực của bác Trưởng Tàu!". Bố cục: Cận cảnh chiếc ổ khóa đồng thau sáng bóng không một vết trầy xước mạnh, bên cạnh là bóng chiếc chìa khóa vàng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L44</summary>

```text
HÌNH L44 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thám tử quả nhiên tai thính đấy, nhưng tiếc là ngài lại nghi ngờ nhầm ngay vào đặc sản âm thanh độc quyền của dòng họ nhà tôi rồi!". Bố cục: ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc khẽ bật cười khẩy, dùng đầu gậy gỗ chỉ nhẹ vào phần cổ bành rộng đầy kiêu hãnh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L440</summary>

```text
HÌNH L440 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa hết, lớp bụi than từ đầu máy hơi nước đọng bên trong khay nhung chứng tỏ chiếc đồng hồ vàng đã được nhấc ra trước khi con tàu bước vào đường hầm thứ 2.". Bố cục: Một khay nhung đỏ rỗng không có dấu hằn hình tròn của chiếc đồng hồ quả quýt và vài hạt bụi than đen lấm tấm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L441</summary>

```text
HÌNH L441 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mọi mảnh ghép về đặc điểm sinh học của 10 vị khách VIP giờ đây trở thành chiếc chìa khóa vàng giúp giải thích tại sao mỗi người lại xuất hiện đúng chỗ ấy.". Bố cục: Sơ đồ liên kết mười biểu tượng động vật bằng các đường kẻ vàng kim nối thẳng tới chiếc đồng hồ ở trung tâm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L442</summary>

```text
HÌNH L442 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bác Trưởng Tàu Tê Giác lúc này mới ớ người nhận ra chiếc chìa khóa dự phòng trên thắt lưng mình thực ra là đồ giả bằng đồng sơn vàng đã bị tráo từ tối qua!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng rút chùm chìa khóa bên hông lên soi kỹ rồi há hốc mồm kinh ngạc khi thấy lớp sơn vàng bong nhẹ.
```
</details>

<details><summary>L443</summary>

```text
HÌNH L443 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thám Tử Cáo Đỏ mỉm cười đầy đắc thắng, cất kính lúp vào túi áo khoác dạ nâu và khẳng định màn kịch lớn nhất đêm nay đã tới hồi hạ màn!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cài lại cúc áo dạ nâu, ánh mắt rực sáng sự tự tin chuẩn bị cho buổi đối chất cuối cùng.
```
</details>

<details><summary>L444</summary>

```text
HÌNH L444 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngài Thám Tử chỉ tay lên chiếc đồng hồ treo tường bằng đồng trong khoang hầm: kim đồng hồ vẫn chạy đều tăm tắp, chứng tỏ hệ thống điện từ đầu máy không hề bị ngắt.". Bố cục: Cận cảnh chiếc đồng hồ treo tường viền đồng thau cổ điển vẫn tích tắc chuyển động dưới ánh đèn dầu vàng ấm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L445</summary>

```text
HÌNH L445 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Điều đó có nghĩa là vụ đánh tráo không hề xảy ra trong bóng tối hỗn loạn, mà diễn ra ngay trước mắt mọi người lúc đoàn tàu đang dừng lấy nước ở trạm giữa đèo!". Bố cục: Bức tranh đoàn tàu Hoang Dã Express dừng chân bên tháp nước cổ điển giữa đêm trăng sương mù xanh thẫm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L446</summary>

```text
HÌNH L446 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bác Trưởng Tàu Tê Giác vỗ trán cái bốp vì nhớ ra lúc tàu dừng lấy nước, bác có rời phòng trực đúng 5 phút để đi pha một bình trà gừng nóng cho hành khách!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng đập nhẹ tay lên trán, vẻ mặt bừng tỉnh đầy tiếc nuối dưới ánh đèn dầu vàng vọt.
```
</details>

<details><summary>L447</summary>

```text
HÌNH L447 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mọi manh mối cuối cùng đã khớp nhau tới từng milimet! Giờ là lúc triệu tập tất cả 10 vị khách VIP lên Toa Đầu Tàu để vạch trần chân tướng thật sự!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối giơ ngón tay trỏ lên đầy uy quyền, ra hiệu cho chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng tiến tới cần gạt chuông báo hiệu.
```
</details>

<details><summary>L448</summary>

```text
HÌNH L448 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trước khi rời khoang hầm, ngài Thám Tử còn cẩn thận nhặt lên một mảnh giấy ghi chú nhỏ viết bằng mực tàng hình chỉ hiện chữ khi hơ nhẹ gần ngọn đèn dầu.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối hơ mẩu giấy trắng nhỏ gần ngọn đèn dầu vàng ấm, những dòng chữ mật mã cổ điển từ từ hiện lên rõ nét.
```
</details>

<details><summary>L449</summary>

```text
HÌNH L449 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trên mảnh giấy ghi vỏn vẹn một câu đố hóc búa: chỉ những sinh vật vượt qua bài kiểm tra tiến hóa khắc nghiệt nhất mới xứng đáng nhìn thấy ánh bình minh!". Bố cục: Cận cảnh dòng chữ mật mã Art Deco vàng kim lấp lánh trên nền giấy da cũ kỹ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L45</summary>

```text
HÌNH L45 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hầu hết mọi người đều tưởng mọi loài rắn đều chỉ biết kêu xì xì đơn điệu. Nhưng nghiên cứu 5 1991 của Bruce Young đã chứng minh điều hoàn toàn ngược lại!". Bố cục: Bức tranh sơ đồ âm học cổ điển thập niên 1930 so sánh sóng âm cao chót vót của rắn thường với sóng trầm rộng của hổ mang chúa; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L450</summary>

```text
HÌNH L450 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bác Trưởng Tàu Tê Giác đọc xong liền tròn mắt kinh ngạc: hóa ra toàn bộ vụ án đêm nay chính là bài sát hạch đặc biệt do chính ngài Thám Tử bí mật sắp đặt?". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng giật mình đánh rơi chiếc kính một tròng, quay sang nhìn ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối với vẻ mặt ngỡ ngàng.
```
</details>

<details><summary>L451</summary>

```text
HÌNH L451 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đã tới lúc rồi! Hãy kéo cần gạt đồng thau truyền tin, tập hợp toàn bộ 10 hành khách VIP lên Toa Đầu Tàu ngay lập tức!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối sải bước dứt khoát lên cầu thang gỗ tiến thẳng về Toa Đầu Tàu, nơi ánh bình minh đang rọi xuống.
```
</details>

<details><summary>L452</summary>

```text
HÌNH L452 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Màn phá án kinh điển nhất lịch sử Hoang Dã Express sắp chính thức bắt đầu trước khi đoàn tàu cập ga cuối!". Bố cục: Cánh cửa gỗ lớn của Toa Đầu Tàu từ từ mở ra, đón chào ánh sáng vàng rực của buổi bình minh trên vùng núi tuyết.
```
</details>

<details><summary>L453</summary>

```text
HÌNH L453 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ánh bình minh vàng nhạt đầu tiên xuyên qua tầng mây tuyết, rọi sáng Toa Đầu Tàu rộng lớn nơi cả 10 hành khách VIP đang tề tựu đông đủ.". Bố cục: Toàn cảnh Toa Đầu Tàu sang trọng Art Deco với khung kính lớn phía trước, toàn bộ mười con vật ngồi thành vòng bán nguyệt; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L454</summary>

```text
HÌNH L454 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không khí căng thẳng tới mức người ta có thể nghe rõ tiếng đồng hồ quả quýt tích tắc trên tay chú cú mèo trưởng tàu.". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng đứng cạnh cánh cửa đồng thau, hai tay nắm chặt chiếc đồng hồ vàng, mồ hôi lấm tấm trên trán; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L455</summary>

```text
HÌNH L455 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngài Thám Tử Cổ Điển chậm rãi bước lên bục gỗ phía trước tấm bảng sơ đồ đoàn tàu, ánh mắt quét qua từng gương mặt của 10 nghi phạm.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đứng thẳng lưng trước tấm bảng sơ đồ mười toa tàu hơi nước Art Deco khung mạ vàng treo trên giá đồng thau, gắn mười thẻ hồ sơ hành khách và sợi chỉ đỏ nối manh mối (không có chữ, không có số), khẽ chỉnh lại vành mũ phớt và giơ chiếc kính lúp đồng thau lên.
```
</details>

<details><summary>L456</summary>

```text
HÌNH L456 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thưa quý vị hành khách, suốt đêm qua chúng ta đã đi qua 11 toa tàu, lật mở hàng chục bí mật sinh học kỳ diệu chưa từng được ghi trong hồ sơ cũ.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đặt tay lên từng hồ sơ chân dung trên bảng sơ đồ mười toa tàu hơi nước Art Deco khung mạ vàng treo trên giá đồng thau, gắn mười thẻ hồ sơ hành khách và sợi chỉ đỏ nối manh mối (không có chữ, không có số), từng tia sáng vàng nối liền các toa tàu.
```
</details>

<details><summary>L457</summary>

```text
HÌNH L457 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Quý vị đều có những vũ khí tối thượng: từ tiếng gầm 2.500 Hz của Rắn Hổ Mang Chúa, dòng nước màu diệt khuẩn của Cá Sấu Nước Mặn...". Bố cục: ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc và gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần ngồi sát bên trái vòng bán nguyệt khẽ gật đầu đầy kiêu hãnh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L458</summary>

```text
HÌNH L458 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cho tới cuốn nhật ký sáp tai của Cá Voi Xanh, áo giáp xương của Rồng Komodo và tuổi thọ 100 5 từ trong bụng mẹ của Megalodon!". Bố cục: quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây trên màn hình kết nối toa thủy cung, cùng tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh và bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực lắng nghe chăm chú; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L459</summary>

```text
HÌNH L459 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cộng thêm cảm biến 1 phần tỷ vôn của Cá Mập Trắng, cơ ngực 30% của Đại Bàng Harpy, ánh sáng cực tím của Tắc Kè Hoa và trí tuệ giải đố của Linh Cẩu Đốm!". Bố cục: võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác, phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm, công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu và bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực đồng loạt nhìn thẳng lên bục gỗ chờ đợi lời tuyên án; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L46</summary>

```text
HÌNH L46 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khác hẳn họ hàng nhà rắn phát tiếng rít ở tần số cao chót vót, tiếng gầm gừ trứ danh của Rắn Hổ Mang Chúa lại nằm sâu ở dải tần dưới 2.500 Hz!". Bố cục: Sơ đồ giải phẫu phần cổ và phổi của ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc phát sáng vàng kim, biểu đồ sóng âm chạy ngang dải tần thấp; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L460</summary>

```text
HÌNH L460 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng... tất cả 9 vị khách trên đều có chứng cứ ngoại phạm không thể chối cãi! Vậy thì Viên Ngọc Tiến Hóa thực sự đang ở đâu?!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bất ngờ hạ thấp giọng, xoay người chỉ thẳng mũi kính lúp về phía góc ghế tối nhất cuối hàng!
```
</details>

<details><summary>L461</summary>

```text
HÌNH L461 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mọi ánh mắt lập tức đổ dồn vào nhân vật im lặng và rụt rè nhất từ đầu chuyến đi tới giờ: Đặc vụ Tê Tê!". Bố cục: Toàn bộ chín con vật cùng quay phắt đầu nhìn về phía đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa đang ôm chặt chiếc ba lô kiểm lâm ở góc toa; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L462</summary>

```text
HÌNH L462 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ôi không! Là chú Tê Tê sao?! Tôi biết ngay mà, anh ta có sợi chỉ nhung đỏ dính trên tay áo gilet và biết đi lại trong bóng tối!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng hét toáng lên, giơ kìm đục vé chỉ thẳng vào chiếc đèn pin mỏ trên trán chú Tê Tê; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L463</summary>

```text
HÌNH L463 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã anh bạn trưởng tàu! Đừng kết tội oan cho người hùng thầm lặng của chuyến tàu đêm nay!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mỉm cười nhân hậu, bước tới đặt tay lên vai đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa đang run rẩy trước ánh nhìn của cả toa tàu.
```
</details>

<details><summary>L464</summary>

```text
HÌNH L464 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cái gì cơ?! Người hùng thầm lặng?! Thám tử nói vậy nghĩa là sao? Sợi chỉ nhung đỏ và mảnh kính vỡ kia thì sao ạ?!". Bố cục: công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu chuyển màu sang tím ngỡ ngàng, hai mắt tháp pháo chớp liên hồi nhìn ngài Thám Tử; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L465</summary>

```text
HÌNH L465 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy mở chiếc 3 lô kiểm lâm của Đặc vụ Tê Tê ra cho toàn thể quý vị cùng chiêm ngưỡng ngay bây giờ!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối ra hiệu cho đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa kéo khóa chiếc ba lô vải bạt màu xanh rêu đặt lên mặt bàn trung tâm.
```
</details>

<details><summary>L466</summary>

```text
HÌNH L466 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Lách cách! Bên trong chiếc 3 lô là chiếc hộp nhung đỏ còn nguyên vẹn, và nằm lấp lánh bên trong chính là Viên Ngọc Tiến Hóa sáng rực!". Bố cục: Chiếc hộp nhung đỏ bật nắp, bên trong Viên Ngọc Tiến Hóa tỏa sáng hào quang vàng ấm áp soi rọi cả toa tàu; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L467</summary>

```text
HÌNH L467 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thưa quý vị, chính tôi đã bí mật nhờ Đặc vụ Tê Tê bảo vệ Viên Ngọc Tiến Hóa ngay trước khi tàu chui vào đường hầm!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối vỗ nhẹ vai đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa, giải thích toàn bộ màn kịch phá án khiến cả toa tàu ồ lên kinh ngạc!
```
</details>

<details><summary>L468</summary>

```text
HÌNH L468 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi phát hiện có kẻ gian định trà trộn lên tàu đánh cắp viên ngọc lúc mất điện, tôi cần một người bảo vệ đáng tin cậy nhất, khiêm nhường nhất và biết hoạt động trong bóng tối!". Bố cục: Tranh hồi tưởng cảnh ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối lặng lẽ trao hộp nhung đỏ cho đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa dưới ánh đèn lồng ga tàu đêm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L469</summary>

```text
HÌNH L469 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi đèn tàu tắt phụt trong đường hầm, chiếc tủ kính giả đặt ở toa trung tâm đã tự kích hoạt cơ chế vỡ kính đánh lạc hướng... Còn đặc vụ Tê Tê thì lặng lẽ cuộn tròn ôm viên ngọc thật về toa an toàn!". Bố cục: đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa cuộn tròn thành quả bóng giáp vảy nâu che chở an toàn cho chiếc hộp ngọc báu giữa bóng tối; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L47</summary>

```text
HÌNH L47 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã, không có dây thanh quản thì làm sao ngài tạo ra được âm trầm vang dội như tiếng gầm của thú dữ có vú được chứ?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nghiêng đầu đầy tò mò, tay ghi nhanh câu hỏi vào cuốn sổ tay bìa da nhỏ.
```
</details>

<details><summary>L470</summary>

```text
HÌNH L470 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sợi chỉ nhung đỏ trên tay áo cậu ta chính là dấu vết lúc nhận mật lệnh từ tay tôi trước giờ khởi hành!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mỉm cười rút chiếc khăn tay lau nhẹ bụi đường trên chiếc đèn pin mỏ của đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa.
```
</details>

<details><summary>L471</summary>

```text
HÌNH L471 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trời đất ơi! Hóa ra suốt cả đêm nay chúng ta nghi ngờ lẫn nhau, cãi vã ầm ĩ ở Toa Ăn Uống, còn kẻ bị hiểu lầm nhút nhát nhất lại chính là người bảo vệ báu vật!". Bố cục: bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực bật cười sảng khoái, vỗ tay tán thưởng nhiệt liệt khiến cả toa tàu rộn ràng tiếng cười vang; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L472</summary>

```text
HÌNH L472 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và xin lỗi anh bạn Tê Tê nhé! Từ giờ trở đi không ai được phép coi thường đặc vụ không răng biết nuốt sỏi này nữa đâu!". Bố cục: võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác giơ vây vỗ vai đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa làm chú đặc vụ ngượng ngùng gãi đầu chuyển sang nụ cười tươi rói; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L473</summary>

```text
HÌNH L473 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Quý vị hành khách thân mến, đó cũng là thông điệp sâu sắc nhất mà Chuyến Tàu Tốc Hành Xuyên Đêm muốn gửi gắm trong tập đặc biệt hôm nay!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bước lại gần khung kính đầu tàu nhìn ra bình minh rực rỡ đang nhuộm hồng cả thung lũng tuyết trắng.
```
</details>

<details><summary>L474</summary>

```text
HÌNH L474 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thực chất, Viên Ngọc Tiến Hóa không phải là một món đồ trang sức bằng pha lê nằm trong tủ kính. Nó chính là sự đa dạng kỳ diệu đang chảy trong huyết quản của mỗi loài vật!". Bố cục: Bức tranh toàn cảnh mười loài vật từ Tập năm mươi mốt tới Tập sáu mươi đứng bên nhau rạng rỡ dưới ánh bình minh vàng kim; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L475</summary>

```text
HÌNH L475 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Từ tiếng gầm của Rắn Hổ Mang Chúa, giáp mặt trời của Cá Sấu, bài ca đại dương của Cá Voi Xanh cho tới chiếc lưỡi neo xương ức của Tê Tê... mỗi loài đều là một kiệt tác độc bản không thể thay thế!". Bố cục: Mười khung chân dung Art Deco mạ vàng tỏa sáng hài hòa quanh biểu tượng Viên Ngọc Tiến Hóa lấp lánh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L476</summary>

```text
HÌNH L476 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và câu hỏi dành cho quý vị đang theo dõi trên màn hình: Trong 10 vị khách đặc biệt trên chuyến tàu đêm nay, bạn ấn tượng với bí mật khoa học của loài vật nào nhất? Hãy bình luận ngay bên dưới nhé!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối quay lại mỉm cười lịch lãm, khẽ chạm ngón tay lên vành mũ phớt chào toàn thể khán giả.
```
</details>

<details><summary>L477</summary>

```text
HÌNH L477 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi ánh bình minh rực rỡ tràn qua khung cửa kính Toa Đầu Tàu, toàn bộ 10 quái kiệt tự nhiên bỗng bật cười sảng khoái vì hiểu ra trò chơi thử thách trí tuệ suốt đêm qua.". Bố cục: Mười loài vật ngồi quây quần quanh chiếc bàn tròn trong Toa Đầu Tàu ngập tràn nắng sớm vàng óng, ai nấy đều tươi cười vui vẻ.
```
</details>

<details><summary>L478</summary>

```text
HÌNH L478 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Từ cú đớp hàm 5 tấn của Cá Sấu, màn đóng băng thân nhiệt của Rùa, đến khả năng đọc điện trường của Cá Mập, mỗi kỹ năng đều là kiệt tác tiến hóa hàng triệu 5.". Bố cục: Bức tranh ghép mảnh Art Deco trưng bày mười biểu tượng sinh tồn đặc trưng của mười loài vật tỏa sáng rực rỡ trên nền xanh ngọc; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L479</summary>

```text
HÌNH L479 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chuyến tàu xuyên đêm không chỉ là một vụ án phá giải chiếc đồng hồ vàng, mà còn là hành trình chiêm ngưỡng trí tuệ sinh tồn kỳ diệu của thiên nhiên hoang dã.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nâng chiếc đồng hồ quả quýt vàng đặt trang trọng trên bục gỗ, ánh sáng bình minh phản chiếu lấp lánh.
```
</details>

<details><summary>L48</summary>

```text
HÌNH L48 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Rất đơn giản! Bên trong khí quản của nó có hàng loạt túi khí phụ cộng hưởng nối liền với phổi, hoạt động hệt như thùng đàn ghi-ta trầm tự nhiên!". Bố cục: Hình ảnh cắt lớp khí quản của ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc với các khoang túi khí phụ rung động cộng hưởng như hộp đàn gỗ cổ điển; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L480</summary>

```text
HÌNH L480 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mười vị khách dù đến từ đại dương sâu thẳm, rừng mưa rậm rạp hay thảo nguyên nắng cháy đều chứng minh sự cân bằng tuyệt mỹ của hệ sinh thái Trái Đất.". Bố cục: Quả địa cầu cổ điển xoay nhẹ với các tuyến đường ray vàng kim nối liền rừng rậm, biển sâu và thảo nguyên; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L481</summary>

```text
HÌNH L481 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bác Trưởng Tàu Tê Giác bấy giờ mới thở phào nhẹ nhõm, tự tay pha một ấm trà nóng mời cả hội đồng quái kiệt vừa nhâm nhi vừa kể chuyện phiếm.". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng bưng khay ấm trà đồng thau nghi ngút khói đi mời từng vị khách, khuôn mặt rạng rỡ nụ cười hiền hậu.
```
</details>

<details><summary>L482</summary>

```text
HÌNH L482 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Còn ngài Cá Mập Trắng thì vẫn lẩm bẩm hỏi xem ga tới có bán hải sản tươi sống không khiến cả toa tàu lại được trận cười nghiêng ngả!". Bố cục: võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác gãi đầu cười ngượng bên khung cửa sổ trong khi bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực và đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa vỗ tay cười vang khoái chí.
```
</details>

<details><summary>L483</summary>

```text
HÌNH L483 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Dưới ánh nắng ban mai ấm áp, 10 quái kiệt cùng nhau nâng ly nước ép trái cây chúc mừng chuyến hành trình kỳ diệu trên Chuyến Tàu Xuyên Đêm đã về đích an toàn.". Bố cục: Mười loài vật cùng ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối và chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng đồng loạt nâng ly thủy tinh lấp lánh ánh nắng vàng trong Toa Đầu Tàu.
```
</details>

<details><summary>L484</summary>

```text
HÌNH L484 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mỗi tập phim từ 50 mốt tới 60 đều để lại một bài học quý giá về sự thích nghi tuyệt vời của muôn loài trước thiên nhiên rộng lớn.". Bố cục: Bức tranh tổng hợp mười khung ảnh nhỏ xếp vòng tròn như mặt đồng hồ vàng kim lấp lánh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L485</summary>

```text
HÌNH L485 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã... đoàn tàu Hoang Dã Express của chúng ta vẫn chưa dừng hẳn đâu! Tiếng còi tàu lại vừa hú vang phía trước đường chân trời mới!". Bố cục: Còi tàu hơi nước phun ra làn khói trắng muốt uốn lượn bay về phía dãy núi xa xăm rực nắng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L486</summary>

```text
HÌNH L486 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mùa sau, từ Tập 60 mốt trở đi, những vùng đất hoang dã bí ẩn hơn nữa đang chờ đón chúng ta với những quái kiệt chưa từng lộ diện!". Bố cục: Bóng dáng bí ẩn của những sinh vật mới lấp ló sau màn sương bình minh vàng rực phía cuối đường ray; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L487</summary>

```text
HÌNH L487 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy nhấn đăng ký kênh và bật chuông thông báo để không bỏ lỡ tấm vé bước lên chuyến hành trình tiếp theo cùng Vẽ Chuyện Hoang Dã!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cùng chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng và cả mười loài vật vẫy tay chào tạm biệt khán giả qua ô cửa kính đoàn tàu.
```
</details>

<details><summary>L488</summary>

```text
HÌNH L488 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Còn bây giờ, bình minh đã lên... Vụ án Chuyến Tàu Xuyên Đêm chính thức khép lại! Xin chào và hẹn gặp lại quý vị ở ga kế tiếp!". Bố cục: Đoàn tàu Hoang Dã Express lướt êm trên cầu cạn đá cổ điển rực nắng bình minh, để lại dải khói vàng lấp lánh trên bầu trời.
```
</details>

<details><summary>L489</summary>

```text
HÌNH L489 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ấy khoan đã quý vị ơi! Trước khi đoàn tàu thực sự dừng bánh tại nhà ga cuối cùng, Thám Tử Cáo Đỏ vừa rút từ trong cặp da ra một tập hồ sơ đóng dấu mật màu đỏ thẫm!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mở chiếc cặp da cổ điển ngay trên bục gỗ đầu tàu, rút ra tập tài liệu dày có dấu sáp đỏ nổi bật.
```
</details>

<details><summary>L49</summary>

```text
HÌNH L49 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mỗi khi luồng khí bị nén ép đi qua hệ thống túi khí ấy, nó tạo ra tiếng gầm trầm đục nghe chẳng khác nào tiếng chó gầm trong đêm tối!". Bố cục: ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc phồng nhẹ phần cổ dưới tạo thành âm vang trầm rung chuyển cả những ngọn nến trên bàn ăn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L490</summary>

```text
HÌNH L490 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong tập hồ sơ hậu kỳ này là những phép so sánh đối chiếu cực kỳ thú vị giữa 10 vị khách VIP mà ngay cả những nhà tự nhiên học kỳ cựu cũng phải bật ngửa!". Bố cục: Tập hồ sơ Art Deco mở tung trên bàn gỗ, để lộ mười thẻ bài chân dung vàng kim xếp thành hình quạt rực rỡ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L491</summary>

```text
HÌNH L491 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy cùng điểm qua bảng xếp hạng những kỷ lục khó tin nhất của các hành khách trên chuyến tàu Hoang Dã Express ngay trước giờ xuống ga nhé!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng tò mò ghé sát vai ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nhìn vào bảng so sánh kỷ lục được trang trí viền vàng tinh xảo.
```
</details>

<details><summary>L492</summary>

```text
HÌNH L492 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Kỷ lục đầu tiên thuộc về sức bền và kích thước: nếu đặt Cá Voi Xanh nằm cạnh đoàn tàu 10 toa của chúng ta, chiều dài của ngài ấy vẫn ngang ngửa một toa rưỡi!". Bố cục: Hình minh họa so sánh tỷ lệ giữa quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây khổng lồ màu xanh lam và đoàn tàu hơi nước cổ điển chạy song song; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L493</summary>

```text
HÌNH L493 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong khi đó, nếu xét về mật độ vũ khí trên từng xăng-ti-mét cơ thể, Hổ Mang Chúa chỉ nặng vài cân nhưng lượng nọc trong một cú cắn đủ hạ gục cả 1 con voi trưởng thành.". Bố cục: ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc vươn cổ bành mang đầy kiêu hãnh bên cạnh biểu tượng cân tiểu ly vàng kim lấp lánh ánh sáng bình minh.
```
</details>

<details><summary>L494</summary>

```text
HÌNH L494 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Còn xét về độ lì lợm qua hàng triệu 5 lịch sử, Cá Sấu Nước Mặn và Tê Tê gần như giữ nguyên thiết kế áo giáp hoàn hảo từ thời tiền sử tới tận ngày nay!". Bố cục: Cặp khiên đồng thau chạm khắc vảy cá sấu và vảy sừng tê tê tỏa sáng rực rỡ trên nền xanh thẫm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L495</summary>

```text
HÌNH L495 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Tiếp theo là bảng xếp hạng giác quan siêu phàm: Đại Bàng Harpy nhìn rõ mục tiêu nhỏ xíu từ khoảng cách 200m giữa tán rừng rậm rạp âm u.". Bố cục: phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm đậu trên thành cửa sổ toa tàu, đôi mắt sắc lẹm phóng tia nhìn vàng kim xuyên qua khoảng không xa tít.
```
</details>

<details><summary>L496</summary>

```text
HÌNH L496 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không hề kém cạnh, Tắc Kè Hoa lại xoay 2 mắt độc lập để quét trọn không gian 3 trăm 60 độ xung quanh mà chẳng cần nhúc nhích đầu dù chỉ một ly!". Bố cục: công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu khẽ xoay tròng mắt một vòng tròn hoàn hảo trong Vườn Kính, hai đường tia nhìn phân kỳ tỏa ra hai hướng.
```
</details>

<details><summary>L497</summary>

```text
HÌNH L497 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong khi đó dưới làn nước tối đen, Cá Mập Trắng lại bỏ qua ánh sáng mà dùng hàng trăm lỗ cảm biến điện để nghe nhịp tim của con mồi ẩn mình dưới cát!". Bố cục: võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác lướt nhẹ qua tấm kính lớn, xung quanh phần mõm phát sáng các chấm cảm biến điện màu xanh ngọc.
```
</details>

<details><summary>L498</summary>

```text
HÌNH L498 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và cuối cùng là giải thưởng phong cách ẩm thực kỳ dị nhất đoàn tàu: Rồng Komodo ăn một bữa no nê rồi nằm nghỉ cả tháng trời không cần đụng đũa thêm lần nào!". Bố cục: tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh ngả lưng trên ghế nhung đỏ vỗ bụng no căng, vẻ mặt thỏa mãn hết nấc khiến chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng bật cười.
```
</details>

<details><summary>L499</summary>

```text
HÌNH L499 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngược lại hoàn toàn, bà trùm Linh Cẩu Đốm lại nhai rốp rốp cả xương ống cứng nhất như bánh quy giòn tan để không lãng phí bất kỳ chút canxi quý giá nào!". Bố cục: bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực ung dung gõ nhẹ chiếc gậy ba toong, mỉm cười đầy tự hào bên cạnh chiếc đĩa sứ sang trọng.
```
</details>

<details><summary>L50</summary>

```text
HÌNH L50 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vậy là ngài dùng tiếng gầm đó để hù dọa trưởng tàu trong bóng tối rồi lẻn ra ngoài phải không? Không đâu thám tử, tôi còn một bí mật lớn hơn nữa!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối gõ nhẹ tẩu gỗ lên bàn, ánh mắt sắc bén xoáy sâu vào chiếc áo choàng nhung đỏ của nghi phạm.
```
</details>

<details><summary>L500</summary>

```text
HÌNH L500 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Riêng bạo chúa cổ đại Megalodon thì ngậm ngùi nhận giải kẻ ăn nhiều nhất lịch sử đại dương khi mỗi ngày phải nạp khối lượng thức ăn nặng bằng cả một chiếc xe tải nhỏ!". Bố cục: bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực nhún vai cười lớn trong khoang bể kính, bọt nước tung lên lấp lánh dưới ánh nắng sớm mai.
```
</details>

<details><summary>L501</summary>

```text
HÌNH L501 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mười loài vật, 10 tuyệt kỹ tiến hóa khác biệt hoàn toàn, nhưng tất cả đều góp phần giữ nhịp đập sống động cho hành tinh xanh kỳ diệu của chúng ta!". Bố cục: Quả địa cầu cổ điển xoay tròn giữa bầu trời bình minh vàng rực, bao quanh bởi vòng nguyệt quế Art Deco lấp lánh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L502</summary>

```text
HÌNH L502 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đoàn tàu Hoang Dã Express đã chính thức kéo còi cập bến ga Bình Minh! Cảm ơn quý vị khán giả đã đồng hành trọn vẹn suốt hành trình dài hơn 1 tiếng đồng hồ!". Bố cục: Đoàn tàu hơi nước tiến êm vào sân ga cổ điển ngập tràn nắng vàng rực rỡ, khói trắng bay nhẹ lên nền trời xanh.
```
</details>

<details><summary>L503</summary>

```text
HÌNH L503 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đừng quên để lại bình luận cho kênh biết vị khách nào trên Chuyến Tàu Xuyên Đêm khiến bạn ấn tượng nhất nhé! Chúc quý vị một ngày thật nhiều năng lượng và hẹn gặp lại!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nhấc mũ phớt chào tạm biệt đầy lịch lãm bên cạnh chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng và cả mười loài vật vẫy tay rạng rỡ!
```
</details>

<details><summary>L504</summary>

```text
HÌNH L504 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "À suýt nữa thì quên mất một chi tiết thú vị cuối cùng: bác Trưởng Tàu Tê Giác vẫn đang đứng ở cửa toa phát phiếu bốc thăm trúng thưởng vé tàu mùa sau cho khán giả!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng giơ cao xấp vé tàu bằng giấy bìa cứng viền vàng Art Deco trước cửa toa tàu ngập tràn nắng sớm.
```
</details>

<details><summary>L505</summary>

```text
HÌNH L505 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chỉ cần bình luận tên loài vật bạn thích nhất bên dưới, biết đâu chuyến tàu Hoang Dã Express tiếp theo sẽ ghé đón bạn tới vùng đất bí ẩn mới!". Bố cục: Hộp thư đồng thau cổ điển gắn bên thành toa tàu hơi nước lấp lánh ánh vàng dưới bầu trời xanh trong.
```
</details>

<details><summary>L506</summary>

```text
HÌNH L506 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Còn ngài Thám Tử Cáo Đỏ thì xin phép châm lại tẩu thuốc và khép cuốn sổ tay trinh thám lại tại đây! Hẹn gặp lại quý vị ở những hành trình rực rỡ phía trước!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối khẽ gật đầu chào lần cuối, đóng cuốn sổ da nâu lại khi màn sương bình minh vàng óng tan dần trên sân ga.
```
</details>

<details><summary>L507</summary>

```text
HÌNH L507 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ấy khoan đã quý vị ơi! Khi đoàn tàu vừa lăn bánh rời ga Bình Minh, bác Trưởng Tàu Tê Giác lại hớt hải chạy tới gõ cửa khoang riêng của Thám Tử Cáo Đỏ!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng ôm xấp thư tay màu kem chạy vội dọc hành lang gỗ toa tàu, mũ lệch sang một bên đầy hớt hải.
```
</details>

<details><summary>L508</summary>

```text
HÌNH L508 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hóa ra trên sân ga vừa nhận được một túi thư hỏi đáp nóng hổi từ khán giả gửi về hỏi những câu cực kỳ hóc búa liên quan tới 10 vị khách VIP!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối mở túi thư da đóng dấu bưu điện vàng kim, rút ra từng lá thư giấy gân cổ điển dưới ánh nắng ban mai.
```
</details>

<details><summary>L509</summary>

```text
HÌNH L509 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thám Tử Cáo Đỏ bật cười bảo rằng đã phá án xong xuôi thì ngại gì mà không giải mã nốt vài lầm tưởng kinh điển nhất của giới tự nhiên ngay trên toa tàu!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đeo lại kính một tròng đồng thau, ngồi tựa lưng vào ghế nhung đỏ sẵn sàng giải đáp từng thắc mắc.
```
</details>

<details><summary>L51</summary>

```text
HÌNH L51 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Quý vị hành khách trên tàu đều tưởng trên đời chỉ có một loài Rắn Hổ Mang Chúa duy nhất. Thực chất tấm vé tàu của tôi đang giấu một bí mật phân loại học!". Bố cục: ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc rút từ túi áo nhung ra một tập bản đồ cổ châu Á có đóng bốn con dấu sáp đỏ khác nhau; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L510</summary>

```text
HÌNH L510 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Câu hỏi đầu tiên hỏi rằng có thật Rắn Hổ Mang Chúa lúc nào cũng hung hăng rượt đuổi con người như trong phim hành động hay không?". Bố cục: Bức tranh Art Deco vẽ bóng người bỏ chạy hài hước trong khi ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc đứng khoanh tay lắc đầu ngán ngẩm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L511</summary>

```text
HÌNH L511 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thực tế hoàn toàn ngược lại nhé quý vị: dù sở hữu lượng nọc thần kinh đáng sợ, Hổ Mang Chúa cực kỳ nhút nhát và luôn ưu tiên lẩn tránh khi nghe tiếng bước chân người!". Bố cục: ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc khẽ kéo vành mũ phớt che mặt, lặng lẽ rẽ bụi rậm lùi bước thay vì lao ra tấn công vô cớ.
```
</details>

<details><summary>L512</summary>

```text
HÌNH L512 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chỉ khi bị dồn vào đường cùng hoặc khi rắn mẹ đang canh giữ ổ trứng lá khô quý giá, nó mới buộc phải dựng cao cổ bành mang để cảnh báo đối phương!". Bố cục: Minh họa chú rắn mẹ cuộn tròn bảo vệ gò lá khô ấm áp giữa rừng nhiệt đới rậm rạp ánh vàng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L513</summary>

```text
HÌNH L513 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thắc mắc thứ 2 nhắm thẳng vào anh bạn Cá Sấu Nước Mặn: liệu loài bò sát khổng lồ này có thực sự khóc thương con mồi lúc đang ăn như truyền thuyết vẫn đồn?". Bố cục: gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần ngồi bên bàn trà lau khóe mắt bằng chiếc khăn tay trắng thêu chỉ vàng, vẻ mặt vô cùng oan ức.
```
</details>

<details><summary>L514</summary>

```text
HÌNH L514 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các nhà sinh học giải thích rằng tuyến lệ của cá sấu tiết nước mắt để bôi trơn mắt và thải bớt muối dư thừa, hoàn toàn không liên quan tới cảm xúc buồn thương!". Bố cục: Sơ đồ giải phẫu tuyến lệ bên khóe mắt cá sấu với những giọt nước muối lấp lánh dưới kính lúp khoa học; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L515</summary>

```text
HÌNH L515 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Câu hỏi thứ 3 gửi tới quý bà Cá Voi Xanh: tại sao một sinh vật nặng hàng trăm tấn lại chỉ ăn những chú nhuyễn thể bé xíu xiu bằng đầu ngón tay?". Bố cục: Hình minh họa so sánh kích thước giữa quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây khổng lồ và đàn nhuyễn thể hồng bé nhỏ lấp lánh dưới biển sâu; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L516</summary>

```text
HÌNH L516 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bí mật nằm ở hiệu suất năng lượng: đại dương có hàng tỷ tấn nhuyễn thể tập trung thành đàn dày đặc, giúp cá voi hớp một ngụm là thu được hàng triệu calo mà không tốn sức đuổi bắt!". Bố cục: Cận cảnh tấm sừng lược khổng lồ trong miệng cá voi lọc sạch nước biển, giữ lại đám mây nhuyễn thể dày đặc; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L517</summary>

```text
HÌNH L517 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thắc mắc thứ tư dành cho Vua Rồng Komodo: phải chăng vết cắn của nó nguy hiểm chỉ nhờ vi khuẩn bẩn trong khoang miệng chứ chẳng hề có tuyến nọc độc nào?". Bố cục: tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh lắc đầu nguầy nguậy, chỉ tay vào bảng sơ đồ giải phẫu hàm dưới đặt trang trọng trên giá gỗ.
```
</details>

<details><summary>L518</summary>

```text
HÌNH L518 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các nghiên cứu chụp cộng hưởng từ hiện đại đã xác nhận Rồng Komodo sở hữu tuyến nọc độc thực thụ ở hàm dưới giúp làm tụt huyết áp và ngăn đông nước màu con mồi cực nhanh!". Bố cục: Hình quét cộng hưởng từ Art Deco màu xanh ngọc hiển thị hai tuyến nọc độc đối xứng dọc theo xương hàm dưới; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L519</summary>

```text
HÌNH L519 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Câu hỏi thứ 5 hỏi về Cá Mập Trắng: có đúng là loài sát thủ đại dương này sẽ bị chết ngạt ngay lập tức nếu dừng bơi dù chỉ vài giây hay không?". Bố cục: võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác nhún vai cười lớn trong khoang kính, xoay nhẹ chiếc đai vô địch vàng kim trước ngực áo.
```
</details>

<details><summary>L52</summary>

```text
HÌNH L52 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Công trình phân tích gen 5 2021 của nhóm tác giả Das công bố rằng cái tên Rắn Hổ Mang Chúa thực ra là 4 loài tách biệt!". Bố cục: Bản đồ Đông Nam Á và Ấn Độ cổ điển chia làm bốn vùng màu Art Deco riêng biệt tương ứng bốn quần thể rắn độc lập; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L520</summary>

```text
HÌNH L520 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sự thật là nhiều loài cá mập vẫn biết tận dụng dòng hải lưu ngầm giàu oxy để nằm nghỉ tại các hang đá dưới đáy biển mà không cần quạt mang liên tục!". Bố cục: Bức tranh đáy biển sâu nơi chú cá mập nằm thư giãn trên nền cát trắng giữa dòng hải lưu xanh biếc chảy qua mang; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L521</summary>

```text
HÌNH L521 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Còn đối với câu hỏi về cặp đôi rừng rậm Đại Bàng Harpy và Tắc Kè Hoa: cả 2 có chung bí quyết gì để giữ thăng bằng hoàn hảo trên những cành cây đung đưa?". Bố cục: phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm và công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu cùng đứng trên thanh xà gỗ đầu toa tàu, một bên xòe đuôi lái gió còn bên kia dùng đuôi cuộn tròn.
```
</details>

<details><summary>L522</summary>

```text
HÌNH L522 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu Đại Bàng Harpy dùng chiếc đuôi dài làm bánh lái lượn lách giữa tán rừng rậm, thì Tắc Kè Hoa lại biến chiếc đuôi thành mỏ neo thứ 5 bám chặt mọi nhành cây nhỏ!". Bố cục: Bức tranh ghép đôi tinh tế giữa cánh đuôi xòe rộng trên không và chiếc đuôi xoắn ốc bám cành cây vàng kim; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L523</summary>

```text
HÌNH L523 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bác Trưởng Tàu Tê Giác nghe xong liền vỗ tay rào rào, bảo rằng tập phụ lục giải đáp hôm nay đúng là món quà tri ân quá đỗi tuyệt vời cho những khán giả tò mò nhất!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng giơ cao chiếc chuông đồng thau rung vang leng keng giữa toa tàu ngập tràn nắng vàng rực rỡ.
```
</details>

<details><summary>L524</summary>

```text
HÌNH L524 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chuyến tàu Hoang Dã Express giờ đây thực sự khuất bóng sau rặng núi xa, mang theo mọi ký ức đẹp đẽ của mùa phim thứ 6 để chuẩn bị cho hành trình mới!". Bố cục: Đoàn tàu hơi nước lướt xa dần trên cây cầu đá vòm cổ điển, ánh nắng bình minh nhuộm vàng cả bầu trời rộng lớn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L53</summary>

```text
HÌNH L53 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Từ quần thể ở Ấn Độ, Đông Nam Á lục địa cho tới đảo Lu-dông hay vùng Xu-đa, chúng mang mã di truyền khác xa nhau tới mức không thể gộp chung!". Bố cục: Bốn mẫu DNA xoắn kép phát sáng bốn sắc màu vàng, đỏ, lục và lam đặt trong ống nghiệm thủy tinh viền đồng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L54</summary>

```text
HÌNH L54 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu bắt tôi nhận tội thay cho cả 3 anh em sinh đôi khác vùng địa lý trên thì e rằng bản án của ngài hơi thiếu công bằng đấy!". Bố cục: ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc khoanh đuôi bình thản nhấp một ngụm trà nóng từ tách sứ viền vàng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L55</summary>

```text
HÌNH L55 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chà chà, một cú lật bài bằng di truyền học khá ngoạn mục đấy. Nhưng ngài giải thích thế nào về chiếc tủ kính bị bẻ gãy và cái bụng phình to bất thường kia?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đứng dậy đi vòng quanh ghế, mắt liếc xuống phần thân giữa hơi phình lên của ngài rắn.
```
</details>

<details><summary>L56</summary>

```text
HÌNH L56 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chẳng lẽ ngài đã nuốt chửng luôn cả hộp đựng Viên Ngọc Tiến Hóa to gấp 3 lần đầu mình vào bụng rồi ngồi đây chối tội?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đưa kính lúp rà dọc thân chiếc áo choàng đỏ, vẻ mặt nửa đùa nửa thật đầy thách thức.
```
</details>

<details><summary>L57</summary>

```text
HÌNH L57 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu tôi thật sự muốn nuốt cái hộp vuông vức đó, tôi cũng chẳng cần dùng tay hay búa đâu thám tử ạ. Cơ thể tôi sinh ra để làm chuyện bất khả thi!". Bố cục: ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc bật cười lớn, khẽ vươn người để lộ khung xương sườn linh hoạt tuyệt đối dưới lớp vảy vàng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L58</summary>

```text
HÌNH L58 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khác với động vật có vú bị khóa chặt lồng ngực bởi xương ức cứng nhắc, loài rắn hoàn toàn không có xương ức ở phía trước bụng!". Bố cục: Bản vẽ X-quang đối chiếu lồng ngực khép kín của người với khung sườn mở tự do của ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L59</summary>

```text
HÌNH L59 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Toàn bộ các xương sườn của nó nối vào cột sống bằng khớp cơ động tự do, giúp lồng ngực mở bung sang 2 bên như cánh cửa xếp!". Bố cục: Khung xương sườn của ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc mở rộng ra hai bên một cách uyển chuyển, không gian bên trong giãn nở gấp ba lần; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L60</summary>

```text
HÌNH L60 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Kèm theo đó, 2 nửa xương hàm dưới không hề dính liền ở cằm mà nối bằng dây chằng đàn hồi cực dẻo, cho phép nuốt trọn vật to gấp 3 lần đường kính đầu!". Bố cục: Cận cảnh hộp sọ ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc với dây chằng hàm dưới kéo giãn linh hoạt nuốt một chiếc hộp đồng lớn tưởng tượng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L61</summary>

```text
HÌNH L61 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa hết đâu, tôi còn để ý thêm một chi tiết rất lạ trên đôi mắt của ngài Rắn Hổ Mang Chúa!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối ghé sát kính lúp vào đôi mắt vàng sắc lạnh của ngài rắn, phát hiện con ngươi tròn xoe khác hẳn loài rắn lục.
```
</details>

<details><summary>L62</summary>

```text
HÌNH L62 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khác với các loài rắn săn đêm có đồng tử xẻ dọc như mắt mèo, Hổ Mang Chúa sở hữu đồng tử tròn hoàn toàn và tầm nhìn ban ngày sắc nét đáng kinh ngạc!". Bố cục: Đối chiếu đôi mắt đồng tử tròn ban ngày của ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc với đôi mắt đồng tử dọc ban đêm của rắn lục; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L63</summary>

```text
HÌNH L63 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ thủy tinh thể lọc tia sáng chói và mật độ tế bào nón cao, nó có thể phát hiện chuyển động của một chú rắn nhỏ từ khoảng cách gần 100m!". Bố cục: Tầm nhìn tia sáng vàng từ mắt ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc quét xuyên qua khu rừng tre xanh rậm rạp tới tận một trăm mét phía xa; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L64</summary>

```text
HÌNH L64 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thế nhưng, điều đó lại vô tình chứng minh một điểm yếu chí mạng của ngài trong bóng tối đặc quánh của đường hầm tối nay: thị lực ban đêm của ngài kém hơn nhiều so với rắn đêm!". Bố cục: Bóng tối đường hầm bao trùm khiến ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc nheo mắt dùng đèn lồng tìm đường, không nhìn rõ vật nhỏ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L65</summary>

```text
HÌNH L65 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã bá tước! Ngài còn một chiêu trò nổi tiếng nữa khi bị dồn vào chân tường: khả năng nôn ngược bữa ăn và giả chết bất động suốt nhiều giờ!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chỉ tay vào cuốn hồ sơ hành vi rắn hổ mang đặt trên bàn trà, nhướng mày đầy ẩn ý.
```
</details>

<details><summary>L66</summary>

```text
HÌNH L66 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ồ, thám tử biết cả chiêu đó sao? Khi bị kẻ thù to lớn bất ngờ tóm cổ, việc nôn bớt con mồi vừa nuốt giúp cơ thể nhẹ hẳn đi để vọt chạy nhanh gấp đôi!". Bố cục: Hình minh họa ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc lướt êm qua bụi tre xanh rậm rạp với tốc độ cao thoát khỏi kẻ thù trong rừng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L67</summary>

```text
HÌNH L67 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Còn khi hoàn toàn hết đường lui, một số cá thể thậm chí lật ngửa bụng nằm đơ cứng như khúc gỗ để đánh lừa kẻ săn mồi tưởng nhầm là xác chết thối!". Bố cục: ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc tinh nghịch nằm lật ngửa bụng trên thảm nhung đỏ thè nhẹ đầu lưỡi giả vờ ngất xỉu hài hước; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L68</summary>

```text
HÌNH L68 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng tối nay tôi chẳng việc gì phải giả chết cả, bởi vì tôi có chứng cứ ngoại phạm sạch bóng!". Bố cục: ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc ngồi thẳng dậy chỉnh lại chiếc vương miện vàng nhỏ trên đầu, ánh mắt kiêu hãnh nhìn thẳng vào kính lúp; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L69</summary>

```text
HÌNH L69 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hơn nữa, hãy nhìn những mảnh pha lê vỡ tại hiện trường toa trung tâm. Vết cắt trên kính rất sắc gọn do lực đập từ bên ngoài, không hề có vết nước bọt hay dấu vảy trườn!". Bố cục: Kính lúp phóng đại mảnh kính vỡ sắc cạnh nằm trên thảm, hoàn toàn khô ráo không một dấu vết trườn bò; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L70</summary>

```text
HÌNH L70 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thêm một chi tiết nữa: loài rắn nước màu lạnh như ngài cực kỳ ghét khí lạnh bão tuyết luồn qua khe cửa toa trung tâm. Ngài chẳng dại gì mò ra ngoài lúc nửa đêm!". Bố cục: ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc khẽ gật đầu đồng tình, kéo vạt áo choàng nhung đỏ che kín phần cổ trước làn gió lùa; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L71</summary>

```text
HÌNH L71 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vậy là ngài Rắn Hổ Mang Chúa vô tội sao thưa thám tử? Thế còn tên hàng xóm mặc giáp sắt ở Toa Số Hai thì sao, hắn cứ lườm tôi suốt từ nãy tới giờ!". Bố cục: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng ló đầu qua khe cửa toa số một, run rẩy chỉ tay về phía toa kế tiếp.
```
</details>

<details><summary>L72</summary>

```text
HÌNH L72 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan kết luận vội. Trên chuyến tàu này, kẻ không biết ngủ yên mới là kẻ đáng ngờ nhất! Hãy sang Toa Đầm Lầy gặp gã Cá Sấu Nước Mặn ngay!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối nhét tẩu vào túi áo dạ, bước dứt khoát ra hành lang tiến về phía Toa Số Hai.
```
</details>

<details><summary>L73</summary>

```text
HÌNH L73 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Quý vị hãy chuẩn bị tinh thần, bởi vị khách tiếp theo đang giữ một bí mật miễn dịch có thể khiến cả ngành y học hiện đại phải ngả mũ thán phục!". Bố cục: Cánh cửa sắt đinh tán màu xanh rêu của Toa Số Hai hé mở trong làn hơi ẩm ấm nóng bốc lên nghi ngút; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L74</summary>

```text
HÌNH L74 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và quan trọng hơn cả: gã này tuyên bố mình đang ngủ say suốt lúc tàu mất điện... trong khi 1 con mắt của gã vẫn mở trừng trừng nhìn thẳng ra cửa!". Bố cục: Hình ảnh bóng tối mờ ảo trong toa số hai với một con mắt vàng rực của gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần mở to sáng quắc giữa đêm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L75</summary>

```text
HÌNH L75 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bước qua cánh cửa sắt nặng nề của Toa Số Hai, hơi ấm ẩm ướt của vùng đầm lầy nhiệt đới phả thẳng vào mặt chúng tôi.". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đẩy cửa bước vào toa tàu thiết kế như một khoang tàu ngầm bọc đồng thau xen kẽ đầm lầy nhân tạo.
```
</details>

<details><summary>L76</summary>

```text
HÌNH L76 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nằm dài trên chiếc ghế da khâu tay là gã Cá Sấu Nước Mặn to lớn mặc áo giáp thép, cặp kính bảo hộ đồng thau gác trễ trên trán.". Bố cục: gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần nằm vắt đuôi trên ghế dài, bộ giáp thép ánh lên dưới ngọn đèn lồng vàng, vẻ mặt bất cần đời; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L77</summary>

```text
HÌNH L77 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chào anh bạn thủy quân lục chiến. Có người làm chứng rằng đúng lúc mất điện, anh vẫn mở to mắt trái nhìn chằm chằm ra hành lang!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối rút kính lúp chỉ thẳng vào bên mắt trái đang mở sáng quắc của gã cá sấu.
```
</details>

<details><summary>L78</summary>

```text
HÌNH L78 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chứng cứ rành rành như thế, anh định giải thích thế nào về việc mình thức trắng đêm canh cửa toa trung tâm?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối khoanh tay đứng tựa khung cửa, ánh mắt lạnh lùng đầy uy lực.
```
</details>

<details><summary>L79</summary>

```text
HÌNH L79 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thám tử ơi là thám tử, ngài thông minh thế mà không biết chiêu ngủ nửa bộ não trứ danh của anh em nhà cá sấu chúng tôi sao?". Bố cục: gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần ngáp một cái rõ dài để lộ hàm răng trắng ởn, một bên mắt vẫn mở còn bên mắt kia nhắm tịt; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L80</summary>

```text
HÌNH L80 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nói thật nhé, lúc tàu chui vào đường hầm, 1/2 não bên phải của tôi đang ngủ say giấc nồng, còn nửa não bên trái vẫn thức trực gác đề phòng kẻ gian!". Bố cục: Hình minh họa mặt cắt bộ não gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần chia làm hai bán cầu: một bên tối sẫm có chữ Z ngủ say, một bên sáng rực thức tỉnh; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L81</summary>

```text
HÌNH L81 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã, ngủ 1/2 bộ não? Đó không phải lời nói dối bịa đặt đâu quý vị! Năm 2015, nhóm nghiên cứu của Kelly đã chứng minh sự thật này!". Bố cục: Tranh minh họa phòng thí nghiệm điện não đồ thập niên 1930 đo sóng não hai bán cầu của gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần phát sáng khác biệt; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L82</summary>

```text
HÌNH L82 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hiện tượng này được giới khoa học gọi là ngủ đơn bán cầu não. Khi nằm nghỉ ở vùng nước lạ hoặc gần mối nguy, cá sấu chỉ tắt 1/2 bộ não!". Bố cục: gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần nằm nửa chìm trong nước ấm dưới ánh trăng, một bên mắt mở tròn phản chiếu ánh đèn đường tàu; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L83</summary>

```text
HÌNH L83 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Con mắt nối với nửa não đang thức vẫn mở trừng trừng để theo dõi mọi chuyển động xung quanh, trong khi nửa não kia được nghỉ ngơi hồi phục hoàn toàn!". Bố cục: Sơ đồ dây thần kinh chéo nối từ mắt mở tới bán cầu não sáng đèn của gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần, ánh sáng vàng đồng Art Deco; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L84</summary>

```text
HÌNH L84 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đó là lý do cả đêm tôi chẳng bước chân ra khỏi toa nửa bước, chỉ mở một mắt xem có tên trộm nào lảng vảng ngang cửa sổ nhà mình không thôi!". Bố cục: gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần nháy nhẹ con mắt đang mở rồi vươn vai làm bộ giáp thép kêu lên ken két; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L85</summary>

```text
HÌNH L85 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Lập luận khá vững đấy. Nhưng tôi lại thấy trên vạt áo giáp sau lưng anh có một vết trầy xước rất mới, lại còn ấm nóng bất thường nữa!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối bước ra sau lưng ghế, dùng đầu tẩu gỗ chạm nhẹ vào những tấm vảy sần sùi dọc sống lưng cá sấu.
```
</details>

<details><summary>L86</summary>

```text
HÌNH L86 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "À, mấy tấm vảy lưng cứng như thép này không chỉ dùng để đỡ đạn đâu thám tử. Đó chính là hệ thống pin năng lượng mặt trời cổ đại của tôi đấy!". Bố cục: gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần vỗ bộp bộp vào hàng vảy lưng gồ ghề tạo ra tiếng vang đanh thép đầy tự hào; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L87</summary>

```text
HÌNH L87 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngay từ 5 1979, nhà nghiên cứu Seidel đã giải mã cấu trúc kỳ diệu của các tấm vảy xương lưng cá sấu gọi là osteoderms!". Bố cục: Bản vẽ giải phẫu tấm vảy xương osteoderms của gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần dưới kính lúp đồng thau với mạng lưới mạch nước màu dày đặc; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L88</summary>

```text
HÌNH L88 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ẩn sâu bên dưới từng khối vảy sừng cứng như đá ở lưng cá sấu là một mạng lưới mạch nước màu dày đặc đan chéo nhau vô cùng tinh vi.". Bố cục: Mặt cắt phóng đại lớp vảy xương lưng gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần rực sáng những đường ống mạch nước màu đỏ tươi dẫn nhiệt vào cơ thể; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L89</summary>

```text
HÌNH L89 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Mỗi khi nằm phơi nắng trên bãi bùn hay dưới đèn sưởi toa tàu, các tấm vảy lưng này hấp thụ nhiệt cực nhanh rồi truyền thẳng qua dòng nước màu đi khắp cơ thể!". Bố cục: Tia nắng vàng ấm áp chiếu thẳng xuống sống lưng gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần, chuyển thành dòng nhiệt lượng màu cam chảy dọc thân thể; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L90</summary>

```text
HÌNH L90 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngược lại khi trời quá nóng, chính mạng lưới mạch nước màu ấy lại tỏa nhiệt ra ngoài giúp cỗ máy bò sát không bị sốc nhiệt! Một bộ điều hòa 2 chiều hoàn hảo!". Bố cục: gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần nhắm mắt tận hưởng làn hơi ấm dịu nhẹ trong khoang đầm lầy, mỉm cười khoan khoái; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L91</summary>

```text
HÌNH L91 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chà, vừa là áo giáp chống va đập, vừa là tấm thu nhiệt mặt trời. Nhưng anh giải thích sao về vệt chất lỏng dính trên gờ cửa thép toa mình?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối cúi xuống soi kính lúp vào một giọt chất lỏng đỏ sẫm trên khung cửa sắt, vẻ mặt trở nên căng thẳng hơn bao giờ hết.
```
</details>

<details><summary>L92</summary>

```text
HÌNH L92 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nếu có ẩu đả xảy ra trong đường hầm và anh bị thương, vết thương đó chắc hẳn đã nhiễm trùng nặng giữa cái đầm lầy bẩn thỉu này rồi chứ?". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối quay ngoắt lại nhìn chằm chằm vào hai cánh tay vạm vỡ của gã cá sấu tìm kiếm vết xước.
```
</details>

<details><summary>L93</summary>

```text
HÌNH L93 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thưa ngài thám tử, vết đỏ kia là của anh bạn trưởng tàu vô tình làm rơi lọ si-rô dâu lúc chạy hớt hải thôi! Còn tôi mà bị xước da ấy à? Không bao giờ nhiễm trùng!". Bố cục: gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần bật cười ha hả chỉ tay ra hành lang, nơi chú chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng đang lấp ló gãi đầu ngượng ngùng.
```
</details>

<details><summary>L94</summary>

```text
HÌNH L94 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nước đầm lầy có bẩn tới mức nào, bọn tôi cắn nhau rách thịt mất cả chân tay dưới bùn lầy thì vết thương vẫn tự lành sạch sẽ 0 giọt mủ!". Bố cục: gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần giơ cánh tay thép lành lặn bóng loáng, xung quanh là hàng loạt vi khuẩn hoạt hình sợ hãi bỏ chạy tán loạn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L95</summary>

```text
HÌNH L95 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoa học 5 2005 của Merchant đã làm cả thế giới choáng váng khi phân tích huyết thanh nước màu của Cá Sấu Nước Mặn!". Bố cục: Hình minh họa phòng thí nghiệm thập niên 1930 với ống nghiệm chứa huyết thanh phát sáng xanh vàng của gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần tiêu diệt vi khuẩn; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L96</summary>

```text
HÌNH L96 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bên trong nước màu cá sấu chứa một loại peptide kháng khuẩn đặc biệt được đặt tên là crocodilin, mạnh hơn gấp nhiều lần thuốc kháng sinh thông thường của con người!". Bố cục: Các phân tử khiên vàng crocodilin bay ra từ giọt nước màu cá sấu đánh bật sạch tụ cầu vàng và mầm bệnh trên đĩa thí nghiệm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L97</summary>

```text
HÌNH L97 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí trong phòng thí nghiệm, huyết thanh của nó còn tiêu diệt được cả những chủng tụ cầu vàng kháng thuốc và ức chế virus gây suy giảm miễn dịch!". Bố cục: Đĩa petri thủy tinh trong suốt sạch bóng hoàn toàn dưới ánh đèn lúp của ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối đầy kinh ngạc.
```
</details>

<details><summary>L98</summary>

```text
HÌNH L98 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Sống qua 200 triệu 5 giữa những vùng nước tù đọng đầy mầm bệnh mà chẳng cần tới một viên thuốc kháng sinh nào, tất cả nhờ dòng nước màu thép ấy!". Bố cục: gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần đứng thẳng dậy vỗ ngực tự hào, ánh đèn Art Deco chiếu rọi bóng dáng uy nghi như chiến binh bất tử; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>L99</summary>

```text
HÌNH L99 (16:9 ngang, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khoan đã anh bạn giáp thép! Tôi còn thấy trong góc bể nước toa 2 có một cái van rất lạ nằm ngay sau cuống họng của anh!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối rọi đèn pin nhỏ vào lúc gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần há miệng ngáp dài, phát hiện một nắp thịt dày màu hồng đóng kín cuống họng.
```
</details>

<details><summary>S01</summary>

```text
HÌNH S01 (DỌC 9:16, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Nửa đêm trên chuyến tàu Hoang Dã Express! Đèn vụt tắt trong đường hầm và Viên Ngọc Tiến Hóa bỗng dưng biến mất không dấu vết!". Bố cục: Đoàn tàu hơi nước Art Deco lao vào đường hầm tối đen, ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối giơ cao kính lúp đồng thau soi hành lang báo động đỏ.
```
</details>

<details><summary>S02</summary>

```text
HÌNH S02 (DỌC 9:16, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Trên tàu nhốt chung 10 hành khách nguy hiểm nhất hành tinh!". Bố cục: Đoàn tàu hơi nước Art Deco với mười ô cửa sổ phát sáng chân dung mười quái thú nguy hiểm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>S03</summary>

```text
HÌNH S03 (DỌC 9:16, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Ngài Rắn Hổ Mang Chúa gầm gừ tần số thấp dưới 2.500 Hz bằng túi khí phổi!". Bố cục: ngài Rắn Hổ Mang Chúa hoạt hình khoác áo choàng nhung đỏ ruby viền vàng kim, đội chiếc vương miện vàng nhỏ trên đầu, ánh mắt sắc lạnh ngẩng cao cổ đầy uy quyền quý tộc khoác áo choàng nhung đỏ phồng cổ phát sóng âm trầm làm rung ly pha lê; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>S04</summary>

```text
HÌNH S04 (DỌC 9:16, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Cá Sấu Nước Mặn nằm ngủ 1/2 bộ não, mắt trái mở trừng trừng canh cửa với dòng nước màu kháng khuẩn siêu hạng!". Bố cục: gã Cá Sấu Nước Mặn hoạt hình mặc áo giáp thép đinh tán màu xanh rêu quân đội, đeo cặp kính bảo hộ đồng thau trên trán, hàm răng sắc nhọn nhe ra vẻ mặt bất cần mặc giáp thép mở một mắt vàng rực lườm ngang hành lang tàu tối thẫm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>S05</summary>

```text
HÌNH S05 (DỌC 9:16, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Cá Voi Xanh nặng trăm tấn giấu cuốn nhật ký stress lịch sử ngay trong nút sáp tai và bơm oxy nuôi cả đại dương!". Bố cục: quý ngài Cá Voi Xanh hoạt hình khổng lồ màu xanh lam thẫm có đường sóng điện tâm đồ phát sáng dọc sườn, đeo gương soi y khoa trên trán và thẻ tên hành khách VIP bên vây lơ lửng trong toa bể kính xanh thẫm, mặt cắt nút sáp tai xếp tầng như vòng gỗ cổ thụ; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>S06</summary>

```text
HÌNH S06 (DỌC 9:16, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Rồng Komodo mặc sẵn áo giáp xích xương dưới da chỉ ăn 12 bữa mỗi 5,". Bố cục: tên Rồng Komodo hoạt hình da sần sùi màu nâu xám khoác áo vest thám tử và thắt cà vạt đỏ sậm, đeo thẻ số 16 trước ngực, lưỡi vàng thè nhẹ dò xét xung quanh thắt cà vạt đỏ đứng kiêu hãnh trong khoang hơi nóng cam vàng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>S07</summary>

```text
HÌNH S07 (DỌC 9:16, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "còn Megalodon sống thọ tới 100 5 từ cuộc chiến trong bụng mẹ!". Bố cục: bá chủ Cá Mập Megalodon hoạt hình thân xám xanh đồ sộ đầy sẹo cổ đại, đeo kính bảo hộ thợ lặn màu tím phát sáng trên trán và kẹp mã vạch bảo tàng hóa thạch ở vây ngực răng tam giác dày cộp bơi lượn trong bể kính tím huyền bí; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>S08</summary>

```text
HÌNH S08 (DỌC 9:16, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Cá Mập Trắng dò nhịp tim con mồi ở ngưỡng 1 phần tỷ vôn, Đại Bàng Harpy sở hữu cơ ngực 30% bay thẳng đứng!". Bố cục: võ sĩ Cá Mập Trắng hoạt hình cơ bắp, quấn băng đô vải đỏ ngang trán và đeo chiếc đai vô địch mạ vàng sáng loáng quanh bụng, ánh mắt hay liếc dáo dác cảnh giác quấn băng đô đỏ lướt êm bên cạnh phi công Đại Bàng Harpy hoạt hình lông xám trắng vạm vỡ với chỏm lông mào dựng đứng, đội mũ da phi công và kính bay gọng đồng trên trán, móng vuốt sắc lẻm đội mũ phi công vỗ cánh thẳng đứng; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>S09</summary>

```text
HÌNH S09 (DỌC 9:16, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Tắc Kè Hoa phát sáng huỳnh quang xanh lam dưới tia cực tím,". Bố cục: công tử Tắc Kè Hoa hoạt hình da đổi màu óng ánh bảy sắc, thắt cà vạt đen công sở ngay ngắn, hai mắt tháp pháo xoay độc lập hai hướng ngó nghiêng đầy lo âu phát sáng xanh neon rực rỡ giữa Vườn Kính đêm tối; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>S10</summary>

```text
HÌNH S10 (DỌC 9:16, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Linh Cẩu Đốm giải đố đồng đội nhanh hơn cả tinh tinh, còn Tê Tê giấu lưỡi tận xương ức!". Bố cục: bà trùm Linh Cẩu Đốm hoạt hình lông vàng đốm đen sắc sảo, đội vương miện vàng nhỏ lệch một bên và đeo chuỗi vòng cổ ngọc trai trắng, ánh mắt kiêu kỳ quyền lực đội vương miện đứng cạnh đặc vụ Tê Tê hoạt hình toàn thân phủ vảy sừng nâu óng ánh, mặc áo gilet kiểm lâm nhiều túi, đội chiếc đèn pin mỏ trên trán, dáng vẻ rụt rè hay cuộn mình vào góc toa cuộn tròn ôm ba lô; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>S11</summary>

```text
HÌNH S11 (DỌC 9:16, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Ai là kẻ đã đập vỡ tủ kính trong 30 giây bóng tối kinh hoàng đó?!". Bố cục: Chiếc bệ nhung đỏ trống trơn với mảnh kính vỡ lấp lánh dưới ánh đèn chùm toa trung tâm; KHÔNG có ngài Thám Tử trong cảnh này.
```
</details>

<details><summary>S12</summary>

```text
HÌNH S12 (DỌC 9:16, Art Deco Noir & Golden Age 1930s Travel Poster và nhân vật ngài Thám Tử Cổ Điển áo măng-tô đội mũ phớt cùng 10 hành khách động vật kỳ dị trên chuyến tàu hơi nước sang trọng; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Bấm ngay vào video dài để cùng Thám Tử Cổ Điển phá án trên chuyến tàu xuyên đêm này nhé!". Bố cục: ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối chỉ tay vào liên kết video dài với nụ cười bí ẩn lịch lãm trước cửa Toa Đầu Tàu.
```
</details>

<details><summary>_first_long</summary>

```text
Tạo hình ảnh (cảnh 1/524 của video YouTube về 10 hành khách bí ẩn — Chuyến Tàu Tốc Hành Xuyên Đêm). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách tranh minh họa vẽ tay đặc trưng cho chủ đề, nét mực sắc nét, màu sắc tương phản cuốn hút, tối giản giàu tính biểu tượng khoa học; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: ngài Thám Tử Cổ Điển hoạt hình mặc áo choàng măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, hàng ria mép cong tỉa gọn tinh tế, tay cầm kính lúp viền đồng thau và tẩu gỗ cổ điển, ánh mắt sắc sảo như tia X. Nhân vật phụ cố định: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng; ngài Thám Tử Cổ Điển mặc áo măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, tay cầm kính lúp đồng thau soi manh mối. 
```
</details>

<details><summary>_first_shorts</summary>

```text
Tạo hình ảnh (cảnh 1/12 của video YouTube Shorts về 10 hành khách bí ẩn — Chuyến Tàu Tốc Hành Xuyên Đêm). QUY CHUẨN CHUNG cho mọi cảnh: tỉ lệ DỌC 9:16; phong cách tranh minh họa vẽ tay đặc trưng cho chủ đề, nét mực sắc nét, màu sắc tương phản cuốn hút, tối giản giàu tính biểu tượng khoa học; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: ngài Thám Tử Cổ Điển hoạt hình mặc áo choàng măng-tô dạ nâu thập niên 1930, đội mũ phớt fedora viền vàng, hàng ria mép cong tỉa gọn tinh tế, tay cầm kính lúp viền đồng thau và tẩu gỗ cổ điển, ánh mắt sắc sảo như tia X. Nhân vật phụ: chú cú mèo trưởng tàu hoạt hình mặc đồng phục xanh thẫm cài khuy đồng thau sáng bóng, đội mũ kê-pi trưởng tàu, tay cầm kìm đục vé và đồng hồ quả quýt vàng, vẻ mặt hốt hoảng. 
```
</details>

## 7. SEO

- **title:** 10 Sinh Vật Nguy Hiểm Nhất Hành Tinh Bị Nhốt Chung Trên Chuyến Tàu Lúc Nửa Đêm?!
- **hook_paragraph:** Đoàn tàu hơi nước Hoang Dã Express vừa chui vào đường hầm tuyết phủ thì Viên Ngọc Tiến Hóa bỗng dưng biến mất! Trên tàu là 10 hành khách đáng gờm nhất hành tinh từ Tập 51 đến Tập 60: Rắn Hổ Mang Chúa, Cá Sấu Nước Mặn, Cá Voi Xanh, Rồng Komodo, Cá Mập Megalodon, Tê Tê, Cá Mập Trắng, Đại Bàng Harpy, Tắc Kè Hoa và Linh Cẩu Đốm.
- **question:** Theo bạn, hành khách nào trên Chuyến Tàu Xuyên Đêm có siêu năng lực sinh tồn đỉnh nhất? Bình luận bên dưới nhé!
- **next_teaser:** Mùa mới từ Tập 61 với những sinh vật kỳ lạ chưa từng lộ diện!
- **shorts_title:** 10 Quái Thú Bị Nhốt Chung Trên Tàu Nửa Đêm?!
- **shorts_desc:** Đèn vụt tắt trong đường hầm và Viên Ngọc Tiến Hóa biến mất! 10 quái kiệt từ Tập 51-60 đều là nghi phạm trên Chuyến Tàu Xuyên Đêm. Xem ngay video dài để phá án cùng Thám Tử Cổ Điển!
- **bullets:** Vụ án mất tích Viên Ngọc Tiến Hóa trên đoàn tàu Hoang Dã Express với 10 hành khách VIP từ Tập 51 đến Tập 60 · 100% nội dung khoa học mới chưa từng kể ở tập lẻ: tiếng gầm dưới 2.500 Hz của Rắn Hổ Mang Chúa, ngủ nửa não của Cá Sấu, sáp tai Cá Voi Xanh · Giáp xương dưới da Rồng Komodo, đồng vị oxy Megalodon, Tê Tê bơi bằng dạ dày, điện cảm biến 1 phần tỷ vôn của Cá Mập Trắng · Màn lật mặt bất ngờ lúc bình minh giữa Đại Bàng Harpy, Tắc Kè Hoa phát sáng UV và bà trùm Linh Cẩu Đốm
- **tags:** chuyến tàu tốc hành bí ẩn, sinh vật nguy hiểm nhất hành tinh, trinh thám động vật, rắn hổ mang chúa, cá sấu nước mặn, cá voi xanh, rồng komodo, cá mập megalodon, tê tê, cá mập trắng, đại bàng harpy, tắc kè hoa, linh cẩu đốm, tập đặc biệt động vật, vẽ chuyện hoang dã

## 8. Lệnh tái tạo tập này (theo thứ tự)

```bash
python src/episode/pipeline.py check  projects/mega-06-chuyen-tau-toc-hanh-bi-an
python src/episode/pipeline.py tts    projects/mega-06-chuyen-tau-toc-hanh-bi-an     # chạy nền; part đã có trong audio/vs/ được giữ
python src/episode/pipeline.py align  projects/mega-06-chuyen-tau-toc-hanh-bi-an     # match >= 0.9 mỗi chương
python src/episode/pipeline.py spec   projects/mega-06-chuyen-tau-toc-hanh-bi-an     # phải in 'spec OK'
python scripts/audit_beats.py projects/mega-06-chuyen-tau-toc-hanh-bi-an              # Image reuse: {} ; mọi hold 3-15s
python src/episode/pipeline.py render projects/mega-06-chuyen-tau-toc-hanh-bi-an --force
python scripts/beat_sheet.py projects/mega-06-chuyen-tau-toc-hanh-bi-an               # xem renders/beat_audit/sceneXX.jpg
python scripts/hum_probe.py projects/mega-06-chuyen-tau-toc-hanh-bi-an/audio/shorts.wav projects/mega-06-chuyen-tau-toc-hanh-bi-an/renders/mega-06-chuyen-tau-toc-hanh-bi-an_shorts.mp4
python src/episode/pipeline.py qa     projects/mega-06-chuyen-tau-toc-hanh-bi-an
python src/episode/pipeline.py seo    projects/mega-06-chuyen-tau-toc-hanh-bi-an
python src/episode/episode_doc.py     projects/mega-06-chuyen-tau-toc-hanh-bi-an
```
