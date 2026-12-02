# TẬP 58 — ĐẠI BÀNG HARPY · TÀI LIỆU SẢN XUẤT ĐẦY ĐỦ (`tap-58-dai-bang-harpy`)

> Tài liệu sinh tự động từ dữ liệu thật của tập bằng `python src/episode/episode_doc.py projects/tap-58-dai-bang-harpy`.
> Dùng nó làm **khuôn mẫu đối chiếu** khi làm lại/làm tập mới: mỗi câu thoại ↔ 1 hình ↔ 1 prompt ↔ sticker chỉ đúng chi tiết.
> Quy trình chuẩn: `.agents/skills/core/episode-production/SKILL.md` · Hướng dẫn tổng: `docs/QUY_TRINH_SAN_XUAT_TAP_CHUAN.md`.

> **Format kể chuyện:** `F2` · **Persona giọng:** `ky_su_vu_khi` (`docs/strategy/FORMAT_KE_CHUYEN.md`, `docs/HE_THONG_GIONG_DOC_DA_PHONG_CACH.md`).

## 1. Tổng quan & kết quả

| Mục | Giá trị |
|---|---|
| Con vật | Đại Bàng Harpy |
| Tiêu đề YouTube | Đại Bàng Harpy: Móng Vuốt To Hơn Gấu Xám Chuyên Bắt Khỉ?! \| Tập 58 |
| Video dài | `renders/tap-58-dai-bang-harpy_long.mp4` — 8:59.7 (539.7s) |
| Shorts | `renders/tap-58-dai-bang-harpy_shorts.mp4` — 0:40.6 (40.6s) |
| Thumbnail | `renders/tap-58-dai-bang-harpy_thumbnail.jpg` |
| Số hình | dài 51 beat / 43 ảnh riêng; Shorts 10 beat |
| Giọng | VoiceStudio OmniVoice, clone `assets/voice_refs/adam_funny_ep1.wav`, speed 1.05, steps 32, **tempo dài 1.12**, Shorts tempo tự tính (≥ 0.99) |
| Thời lượng tối thiểu video dài | 08:30.0 (TASTE-61) |

## 2. Nhân vật & quy chuẩn hình

Prompt mở đầu chat Gemini (quy chuẩn chung + nhân vật cố định) đã dùng thật:

```text
Tạo hình ảnh (cảnh 1/43 của video YouTube về Đại Bàng Harpy). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Xưởng Kỹ Thuật Hàng Không Sinh Học & Thiết Kế Vũ Khí Tán Rừng Amazon (Rainforest Bio-Aviation Blueprint & Tactical Wing Ink): nét vẽ kỹ thuật sắc nét phối vàng đất đồng thau, xanh lục tán rừng nhiệt đới Amazon, sơ đồ khí động học cánh và bản vẽ cắt lớp khớp khóa vuốt; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực. Nhân vật phụ cố định: cô trợ lý kỹ sư hàng không sinh học đội mũ bảo hộ cầm thước kẹp đồng thau; chú nhân vật hoạt hình ngơ ngác cầm mô hình cánh máy bay gãi đầu hỏi; cụ già kiểm lâm Amazon râu trắng đeo kính tròn chỉ lên ngọn cây Kapok cao. 
```

Prompt các hình sau theo mẫu: `HÌNH Lxx (16:9 ngang, cùng quy chuẩn comic 2D whiteboard và cùng nhân vật …; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "<câu>". Bố cục: <TRÁI/GIỮA/PHẢI, ai làm gì, biểu cảm, đạo cụ hình ảnh hóa con số>`

## 3. Lời đọc đưa vào VoiceStudio (nguyên văn, có tag cảm xúc)

Tag chỉ dành cho giọng đọc, **không bao giờ hiện trên phụ đề** (pipeline tự bỏ). Số đọc bằng chữ, phụ đề hiện số qua `display_fix`.

### scene01 — MỞ XƯỞNG CHẾ TẠO PHI CƠ SĂN KHỈ
*Thẻ chương:* CON CÁI NẶNG GẤP ĐÔI CON ĐỰC

*Badge:* `HỒ SƠ PHI CƠ` · *mood mặc định:* `hao_hung`

**Part 0** → `audio/vs/scene01_p0.wav` (256 ký tự) · mood `hao_hung`

```text
Chào mừng cả xưởng cơ khí sinh học đã quay lại bàn thiết kế vũ khí tối mật! Hôm nay chúng ta không mổ xẻ xe bọc thép dưới bùn lầy nữa, mà sẽ ngước thẳng lên ngọn cây cao chót vót giữa rừng rậm Amazon để khám phá một chiến đấu cơ sống đáng sợ nhất bầu trời!
```
**Part 1** → `audio/vs/scene01_p1.wav` (176 ký tự) · mood `don_dap`

```text
[surprise-oh] Xin trân trọng ra mắt bản vẽ kỹ thuật của cỗ máy không chiến hạng nặng mang tên Đại Bàng Harpy — hay còn được tổ kỹ sư chúng tôi gọi bằng mật danh Phi Cơ Săn Khỉ!
```
**Part 2** → `audio/vs/scene01_p2.wav` (232 ký tự) · mood `hao_hung`

```text
Đừng nhìn cái mào lông dựng đứng như vương miện hoàng gia mà tưởng nó chỉ biết làm kiểng trên ngọn cây! Con Phi Cơ Săn Khỉ cái trưởng thành nặng tới khoảng chín ki-lô-gam — lớn gần gấp đôi con đực chỉ nặng tầm bốn đến năm ki-lô-gam!
```
**Part 3** → `audio/vs/scene01_p3.wav` (94 ký tự) · 🎭 cameo `co_tro_ly`

```text
Cô trợ lý kỹ thuật ơi, sao con mái nhà Phi Cơ Săn Khỉ lại to khỏe gấp đôi con trống thế này ạ?
```
**Part 4** → `audio/vs/scene01_p4.wav` (284 ký tự) · mood `bi_hai`

```text
[laughter] Thiết kế chuẩn quân sự luôn đấy kỹ sư tập sự ơi! Trong khi anh chồng gọn nhẹ nhanh thoăn thoắt bay đi tiếp tế mồi nhỏ lẻ, thì chị vợ nặng chín ki-lô-gam đóng vai trò pháo đài hạng nặng trấn giữ tổ cao tầng và đủ sức nhấc bổng những con mồi cỡ lớn như con lười hay khỉ nhện!
```
**Part 5** → `audio/vs/scene01_p5.wav` (151 ký tự) · mood `nghiem_trang_gia`

```text
Và trong bản vẽ hôm nay, tổ kỹ sư phát hiện ba chi tiết cơ khí không tưởng giúp cỗ máy này thống trị tuyệt đối tán rừng rậm Amazon suốt hàng triệu năm!
```
**Part 6** → `audio/vs/scene01_p6.wav` (225 ký tự) · mood `tram_bi_an`

```text
Thậm chí cái tên Harpy của ngài còn bắt nguồn từ tên gọi một nữ thần cánh chim trong thần thoại Hy Lạp cổ đại — đủ thấy người xưa đã kinh ngạc tới nhường nào trước dáng vẻ oai nghiêm pha chút kỳ bí của vị bá chủ tầng cây cao!
```
**Part 7** → `audio/vs/scene01_p7.wav` (192 ký tự) · mood `hao_hung`

```text
Với chiều dài cơ thể gần một mét và bộ chân trắng muốt vằn đen khỏe khoắn như cột trụ thép, Phi Cơ Săn Khỉ xứng đáng đứng đầu bảng xếp hạng những loài đại bàng rừng rậm nặng ký nhất hành tinh!
```

### scene02 — GIẢI MÃ CẶP CÀNG KẸP 530 PSI
*Thẻ chương:* CHỐT KHÓA BÁNH CÓC BẺ GÃY XƯƠNG

*Badge:* `VŨ KHÍ SỐ 1` · *mood mặc định:* `don_dap`

**Part 0** → `audio/vs/scene02_p0.wav` (148 ký tự) · mood `don_dap`

```text
Đi thẳng vào bộ phận đáng sợ nhất trên thân máy bay: hệ thống càng đáp thủy lực nằm ngay dưới đôi chân to ngang cổ tay người lớn của Phi Cơ Săn Khỉ!
```
**Part 1** → `audio/vs/scene02_p1.wav` (230 ký tự) · mood `don_dap`

```text
[surprise-wa] Hãy đặt thước kẹp đồng thau vào đo từng chiếc móng vuốt sau của ngài kìa: nó dài tới MƯỜI BA XĂNG-TI-MÉT — tức là dài ngang bằng hoặc thậm chí TO HƠN cả móng vuốt của một con gấu xám Bắc Mỹ trưởng thành nặng hàng tạ!
```
**Part 2** → `audio/vs/scene02_p2.wav` (222 ký tự) · mood `hao_hung`

```text
Chỉ riêng bộ khung kẹp đó đã đủ biến Phi Cơ Săn Khỉ thành loài chim sở hữu đôi vuốt lớn nhất thế giới tự nhiên hiện nay! Nhưng kích thước chưa phải thứ khiến con mồi tuyệt vọng nhất — mà chính là lực xiết cơ học bên trong!
```
**Part 3** → `audio/vs/scene02_p3.wav` (266 ký tự) · mood `nghiem_trang_gia`

```text
Khi đặt vào máy đo áp suất thủy lực, cặp chân to khỏe của Phi Cơ Săn Khỉ tạo ra lực siết tới khoảng năm trăm ba mươi PSI — tức hơn năm mươi ki-lô-gam lực bóp tập trung trên bốn mũi kim loại nhọn hoắt, đủ sức nghiền nát xương sống con mồi ngay trong tích tắc va chạm!
```
**Part 4** → `audio/vs/scene02_p4.wav` (294 ký tự) · mood `hao_hung`

```text
Chưa hết đâu nhé: bên trong ngón chân còn có cơ chế gân khóa tự động hệt như chiếc còng số tám một chiều! Một khi cặp vuốt đã găm chặt vào cành cây hoặc chú khỉ, hệ thống bánh cóc tự khóa lại giúp ngài treo lơ lửng mang nặng tới bảy ki-lô-gam bay xuyên rừng mà ngón chân chẳng tốn giọt sức nào!
```
**Part 5** → `audio/vs/scene02_p5.wav` (159 ký tự) · mood `tram_bi_an`

```text
Thật sự đáng kinh ngạc: các bộ tộc bản địa Amazon ngày xưa đặt biệt danh nó là loài chim 'bắt cả thế giới trên ngọn cây' hoàn toàn không hề phóng đại chút nào!
```
**Part 6** → `audio/vs/scene02_p6.wav` (261 ký tự) · mood `nghiem_trang_gia`

```text
Và điểm an toàn cực kỳ thông minh trong bản thiết kế cặp chân đó: lớp vảy da sừng dày cộp bao bọc toàn bộ ống chân đóng vai trò tấm khiên chống đạn tự nhiên, giúp Phi Cơ Săn Khỉ miễn nhiễm trước những cú cào cắn phản kháng tuyệt vọng của khỉ hoang hay con lười!
```
**Part 7** → `audio/vs/scene02_p7.wav` (208 ký tự) · mood `don_dap`

```text
Các kỹ sư giải phẫu còn so sánh khớp bàn chân của ngài với kìm cộng lực thủy lực: chỉ cần nhấc nhẹ con mồi lên không trung là mấu gân khóa cứng không thể rơi ra dù bay qua cơn gió giật mạnh giữa hai đỉnh cây!
```
**Part 8** → `audio/vs/scene02_p8.wav` (214 ký tự) · mood `don_dap`

```text
Các nhà nghiên cứu còn ghi nhận ngay cả nhím cây lông gai nhọn hoắt hay kỳ đà cây nặng cân cũng nằm gọn trong danh sách thực đơn thường ngày của Phi Cơ Săn Khỉ nhờ đôi vuốt thép đâm xuyên qua lớp phòng vệ tự nhiên!
```

### scene03 — VÌ SAO 2 MÉT LẠI GỌI LÀ CÁNH 'NGẮN'?
*Thẻ chương:* TIÊM KÍCH TÁN RỪNG BAY 80KM/H

*Badge:* `KHÍ ĐỘNG HỌC` · *mood mặc định:* `hao_hung`

**Part 0** → `audio/vs/scene03_p0.wav` (145 ký tự) · 🎭 cameo `chu_ngo_ngac`

```text
Ủa anh kỹ sư ơi, em đọc tài liệu thấy sải cánh của đại bàng Harpy rộng tới hai mét lận mà sao người ta lại bảo cánh nó thuộc loại 'ngắn' vậy anh?
```
**Part 1** → `audio/vs/scene03_p1.wav` (230 ký tự) · mood `bi_hai`

```text
[laughter] Câu hỏi chuẩn chuyên ngành khí động học luôn anh bạn ngơ ngác ơi! Nếu đem so một con chim nặng chín ki-lô-gam với loài chim biển bay lượn trên đại dương, đáng lẽ sải cánh phải dài tới ba bốn mét mới đúng chuẩn lướt gió!
```
**Part 2** → `audio/vs/scene03_p2.wav` (213 ký tự) · mood `don_dap`

```text
Nhưng giữa khu rừng rậm Amazon chi chít thân cây cổ thụ và dây leo chằng chịt, mang bộ cánh quá dài giống như lái chiếc xe buýt khổng lồ vào con hẻm nhỏ xíu — chỉ cần quẹt nhẹ một cành khô là rơi rầm ngay lập tức!
```
**Part 3** → `audio/vs/scene03_p3.wav` (170 ký tự) · mood `hao_hung`

```text
Vì thế kỹ sư tiến hóa đã thiết kế cho Phi Cơ Săn Khỉ đôi cánh sải hai mét NHƯNG bản cánh cực RỘNG và gọn gàng, kết hợp chiếc đuôi dài đóng vai bánh lái phản lực nhạy bén!
```
**Part 4** → `audio/vs/scene03_p4.wav` (193 ký tự) · mood `don_dap`

```text
Nhờ cấu trúc đó, Phi Cơ Săn Khỉ bay lượn y hệt chiếc tiêm kích thế hệ mới lao xuyên kẽ hở hẹp giữa tán cây với tốc độ lao xuống tới tám mươi ki-lô-mét mỗi giờ mà không hề chạm một chiếc lá nào!
```
**Part 5** → `audio/vs/scene03_p5.wav` (230 ký tự) · mood `hao_hung`

```text
Thậm chí nó còn sở hữu kỹ năng thắng gấp ngoặt chín mươi độ ngay giữa không trung để tóm gọn con lười bám chặt thân cây theo phương thẳng đứng — điều mà hầu hết các loài đại bàng chuyên săn đồng cỏ trống trải đều bó tay chịu thua!
```
**Part 6** → `audio/vs/scene03_p6.wav` (212 ký tự) · mood `hao_hung`

```text
Chưa dừng lại ở sải cánh luồn lách siêu đẳng, bộ lông đuôi cực dài có các sọc đen trắng rõ rệt hoạt động hệt cánh đuôi đứng trên máy bay phản lực giúp ngài bẻ lái cực gắt chỉ trong tấc gang trước thân cây cổ thụ!
```
**Part 7** → `audio/vs/scene03_p7.wav` (201 ký tự) · mood `nghiem_trang_gia`

```text
Không phải ngẫu nhiên mà các chuyên gia hàng không sinh học nhận xét Phi Cơ Săn Khỉ hy sinh khả năng lượn đường trường trên đồng cỏ để đổi lấy danh hiệu vô địch đánh cận chiến trong rừng rậm nhiệt đới!
```
**Part 8** → `audio/vs/scene03_p8.wav` (202 ký tự) · mood `don_dap`

```text
Mặt khác, nhờ cấu trúc xương rỗng nhẹ bền chắc điển hình của loài chim kết hợp khối cơ ngực khổng lồ, tỷ lệ lực đẩy trên trọng lượng của cỗ máy chín ki-lô-gam này vượt xa hầu hết mọi đối thủ trên không!
```

### scene04 — ĐĨA LÔNG DẪN SÓNG & THỰC ĐƠN KHỈ - LƯỜI
*Thẻ chương:* NGHE TIẾNG KHỈ NHAI LÁ SAU TÁN CÂY

*Badge:* `RADAR ÂM THANH` · *mood mặc định:* `tram_bi_an`

**Part 0** → `audio/vs/scene04_p0.wav` (156 ký tự) · mood `tram_bi_an`

```text
Bây giờ mời cả xưởng soi kính lúp thẳng vào phần mũi máy bay — bộ phận tưởng chỉ để trang trí cho oai hóa ra lại là radar quân sự bí mật của Phi Cơ Săn Khỉ!
```
**Part 1** → `audio/vs/scene04_p1.wav` (182 ký tự) · mood `hao_hung`

```text
[surprise-oh] Khi quan sát kỹ khuôn mặt ngài ở góc chính diện, bạn có thấy hai vòng lông xòe tròn xung quanh má có thể cụp mở tùy ý giống hệt khuôn mặt của loài cú mèo ban đêm không?
```
**Part 2** → `audio/vs/scene04_p2.wav` (248 ký tự) · mood `nghiem_trang_gia`

```text
Đó thực chất là một CHIẾC CHẢO ĂNG-TEN PHẢN XẠ ÂM THANH sinh học! Bất cứ tiếng sột soạt cực nhỏ nào của một chú con lười chậm chạp đang trở mình hay chú khỉ nhện bước nhẹ sau tầng lá rậm đều được đĩa lông kia gom tụ thẳng vào hai lỗ tai siêu thính!
```
**Part 3** → `audio/vs/scene04_p3.wav` (208 ký tự) · mood `tram_bi_an`

```text
Kết hợp cùng đôi mắt sắc nét gấp nhiều lần mắt người, Phi Cơ Săn Khỉ có thể đậu im phăng phắc suốt nhiều giờ trên nhánh cây cao rình nghe tiếng động, trước khi tung cú bổ nhào lặng im không một tiếng rít gió!
```
**Part 4** → `audio/vs/scene04_p4.wav` (193 ký tự) · mood `hao_hung`

```text
Chưa kể chiếc mào lông dựng ngược trên đỉnh đầu còn giúp ngài giao tiếp tâm trạng với đồng loại — cụp xuống khi lén lút rình mồi và dựng xòe rực rỡ mỗi khi cảnh báo đối thủ xâm phạm không phận!
```
**Part 5** → `audio/vs/scene04_p5.wav` (192 ký tự) · mood `don_dap`

```text
Trong hồ sơ săn mồi thực địa tại Amazon và Panama, món khoái khẩu chiếm phần lớn thực đơn của Phi Cơ Săn Khỉ chính là những chú lười ba ngón, lười hai ngón, khỉ hú và cả nhím cây đầy gai nhọn!
```
**Part 6** → `audio/vs/scene04_p6.wav` (241 ký tự) · mood `tram_bi_an`

```text
Thú vị hơn nữa, đôi mắt của Phi Cơ Săn Khỉ không quá khổng lồ như đại bàng săn đồng cỏ mà vừa vặn cân bằng hoàn hảo với hệ thống thính giác — chứng minh nó săn mồi dựa vào cặp bài trùng mắt tinh kết hợp tai radar cực nhạy dưới tán lá tối mờ!
```
**Part 7** → `audio/vs/scene04_p7.wav` (217 ký tự) · mood `bi_hai`

```text
Những chú con lười chậm chạp vốn nổi tiếng tàng hình nhờ lớp rêu xanh mọc trên bộ lông lưng cứ tưởng thoát nạn... nào ngờ chỉ một tiếng gãy cành khô rất khẽ cũng bị chảo ăng-ten trên mặt Phi Cơ Săn Khỉ bắt gọn tọa độ!
```
**Part 8** → `audio/vs/scene04_p8.wav` (185 ký tự) · mood `am_ap`

```text
Nhờ săn đều đặn những loài ăn lá cỡ trung bình như khỉ hú hay lười cây, Phi Cơ Săn Khỉ đóng vai trò bác sĩ cân bằng giúp hàng ngàn cây rừng Amazon phát triển xanh tươi không bị ăn trụi!
```
**Part 9** → `audio/vs/scene04_p9.wav` (189 ký tự) · mood `hao_hung`

```text
Hơn thế nữa, khả năng nhìn xuyên kẽ lá ngược sáng trong rừng mưa nhiệt đới giúp ngài phát hiện từng cử động nhỏ nhất của đàn khỉ từ khoảng cách hơn hai trăm mét trước khi bắt đầu lướt cánh!
```

### scene05 — TỔ KHỔNG LỒ CAO 40M & BÀI HỌC BẢO TỒN
*Thẻ chương:* NUÔI CON SUỐT GẦN MỘT NĂM TRỜI

*Badge:* `BẢO TRÌ PHÁO ĐÀI` · *mood mặc định:* `am_ap`

**Part 0** → `audio/vs/scene05_p0.wav` (108 ký tự) · 🎭 cameo `ong_gia_ke`

```text
Này kỹ sư ơi, mạnh mẽ vô địch bầu trời Amazon như thế chắc đẻ nhiều con đàn cháu đống đầy rừng luôn hả cháu?
```
**Part 1** → `audio/vs/scene05_p1.wav` (228 ký tự) · mood `bi_hai`

```text
[sigh] Dạ hoàn toàn ngược lại cụ ơi — đây chính là điểm yếu duy nhất trong bảng thiết kế của Phi Cơ Săn Khỉ! Để chế tạo nên một pháo đài sống dài hạn như vậy, cặp bố mẹ đầu tư thời gian cực kỳ khủng khiếp cho mỗi thế hệ kế thừa!
```
**Part 2** → `audio/vs/scene05_p2.wav` (185 ký tự) · mood `am_ap`

```text
Thay vì đẻ hàng chục trứng mỗi mùa, đôi vợ chồng Phi Cơ Săn Khỉ thường chỉ chọn đúng những cây gỗ Kapok cao chót vót vượt tán rừng xây chiếc tổ rộng tới hai mét bằng hàng trăm cành khô!
```
**Part 3** → `audio/vs/scene05_p3.wav` (138 ký tự) · mood `nghiem_trang_gia`

```text
Dù có khi đẻ hai quả trứng nhưng phần lớn cặp bố mẹ chỉ tập trung toàn lực nuôi dưỡng DUY NHẤT MỘT CHÚ CHIM NON mỗi chu kỳ hai đến ba năm!
```
**Part 4** → `audio/vs/scene05_p4.wav` (214 ký tự) · mood `am_ap`

```text
Ngay cả khi chú phi công nhí đã đủ lông đủ cánh tập bay khỏi tổ, bố mẹ vẫn tiếp tục mang khỉ và lười về tiếp tế nuôi ăn thêm suốt mười đến mười hai tháng trời nữa cho tới khi con non thành thạo kỹ năng không chiến!
```
**Part 5** → `audio/vs/scene05_p5.wav` (206 ký tự) · mood `tram_bi_an`

```text
Chính vì chu kỳ sinh sản chậm rãi đó mà nạn chặt phá những cây đại thụ Amazon đang đẩy Phi Cơ Săn Khỉ vào tình trạng báo động đỏ — mất một cái cây tổ cổ thụ đồng nghĩa mất luôn cả bệ phóng của nhiều thế hệ!
```
**Part 6** → `audio/vs/scene05_p6.wav` (258 ký tự) · mood `am_ap`

```text
Không dừng lại ở kích thước tổ rộng hai mét, đôi vợ chồng Phi Cơ Săn Khỉ còn thể hiện độ chung thủy đáng ngưỡng mộ khi gắn bó nhiều năm liền và tái sử dụng đúng chiếc tổ cổ thụ đó qua hàng thập kỷ bằng cách bồi thêm cành tươi có mùi thơm chống ký sinh trùng!
```
**Part 7** → `audio/vs/scene05_p7.wav` (193 ký tự) · mood `hao_hung`

```text
Hiện nay nhiều nhóm bảo tồn tại Brazil và Panama đang gắn camera năng lượng mặt trời và thiết bị GPS nhẹ lên chim non để lập bản đồ bảo vệ từng cụm cây cổ thụ tổ ấm cho gia đình Phi Cơ Săn Khỉ!
```
**Part 8** → `audio/vs/scene05_p8.wav` (186 ký tự) · mood `am_ap`

```text
May mắn thay, ở những khu vực người dân địa phương tham gia du lịch sinh thái ngắm chim thay vì săn bắn trộm, số lượng tổ thành công đã bắt đầu nhích tăng trở lại một cách đáng khích lệ!
```
**Part 9** → `audio/vs/scene05_p9.wav` (162 ký tự) · mood `am_ap`

```text
Nhờ kích thước hùng vĩ và vai trò sinh thái không thể thay thế, Phi Cơ Săn Khỉ còn được tôn vinh làm quốc điểu biểu tượng kiêu hãnh trên quốc huy đất nước Panama!
```

### scene06 — TỔNG KẾT THÔNG SỐ & PHIÊN TÒA TẬP 59
*Thẻ chương:* BỊ CÁO ĐỔI MÀU KHÔNG ĐỂ NGỤY TRANG

*Badge:* `HẠ CÁNH AN TOÀN` · *mood mặc định:* `am_ap`

**Part 0** → `audio/vs/scene06_p0.wav` (287 ký tự) · mood `am_ap`

```text
Khép lại bản vẽ kỹ thuật Tập năm mươi tám, Phi Cơ Săn Khỉ Đại Bàng Harpy thực sự là kiệt tác hàng không sinh học: vuốt dài mười ba xăng-ti-mét ngang gấu xám, lực bóp năm trăm ba mươi PSI, đôi cánh tiêm kích hai mét luồn lách tám mươi ki-lô-mét mỗi giờ và chiếc chảo radar trên khuôn mặt!
```
**Part 1** → `audio/vs/scene06_p1.wav` (209 ký tự) · mood `am_ap`

```text
Theo bạn, nếu giữ được đầy đủ những tán rừng cổ thụ nguyên sinh, liệu Phi Cơ Săn Khỉ có đủ sức đối đầu trực diện một con đại bàng đầu trắng trên sân nhà tán rừng rậm hay không? Bình luận phân tích của bạn nhé!
```
**Part 2** → `audio/vs/scene06_p2.wav` (186 ký tự) · mood `tram_bi_an`

```text
[surprise-oh] KHOAN ĐÃ! Búa thẩm phán vừa gõ vang khắp phòng xử án thiên nhiên Tập năm mươi chín để triệu tập một BỊ CÁO CỰC KỲ SẶC SỠ vừa bị cả thế giới hiểu lầm suốt hàng trăm năm qua!
```
**Part 3** → `audio/vs/scene06_p3.wav` (314 ký tự) · mood `tram_bi_an`

```text
Bị cáo bí ẩn này nổi tiếng với đôi mắt tháp pháo xoay ba trăm sáu mươi độ độc lập và chiếc lưỡi lò xo bắn nhanh trong một phần trăm giây... nhưng nghiên cứu năm hai ngàn không trăm mười lăm vừa minh oan: nó KHÔNG hề đổi màu da để ngụy trang, mà dùng các tinh thể na-nô dưới da để 'tâm sự' và chỉnh nhiệt độ cơ thể!
```
**Part 4** → `audio/vs/scene06_p4.wav` (85 ký tự) · mood `tram_bi_an`

```text
Bạn đoán xem bị cáo Tập năm mươi chín là loài nào? Ghi ngay đáp án vào bình luận nhé!
```

### Shorts → `audio/vs/shorts.wav`

```text
[surprise-oh] Có một loài chim sở hữu đôi móng vuốt dài tới MƯỜI BA XĂNG-TI-MÉT — to bằng cả móng vuốt gấu xám Bắc Mỹ — và nó dùng cặp vuốt đó để nhấc bổng khỉ và con lười ngay trên ngọn cây! Quái kiệt bầu trời này chính là Đại Bàng Harpy nặng tới chín ki-lô-gam ở rừng rậm Amazon! [laughter] Lực bóp từ cặp chân khổng lồ của nó đạt năm trăm ba mươi PSI, đủ sức bẻ gãy xương sống con mồi chỉ trong tích tắc kèm khóa bánh cóc giữ chặt con mồi bay xuyên rừng! Đặc biệt, đôi cánh sải hai mét bản rộng giúp nó luồn lách như tiêm kích ở vận tốc tám mươi ki-lô-mét mỗi giờ giữa thân cây rậm rạp, cùng vòng lông mặt hoạt động hệt chảo ăng-ten nghe tiếng khỉ ăn lá từ xa! Đúng là phi cơ săn mồi đỉnh cao của tán rừng Amazon!
```

**Whisper prompt:** `Đại Bàng Harpy, Phi Cơ Săn Khỉ, Amazon, gấu xám, 13 xăng-ti-mét, 530 PSI, con lười, khỉ, 2 mét, 9 ki-lô-gam, ăng-ten, Tắc Kè Hoa`

**display_fix (chữ đọc → chữ hiện trên phụ đề):**

| Lời đọc | Phụ đề |
|---|---|
| Tập năm mươi tám | Tập 58 |
| Tập năm mươi chín | Tập 59 |
| năm mươi chín | 59 |
| năm mươi tám | 58 |
| mười ba xăng-ti-mét | 13cm |
| chín ki-lô-gam | 9kg |
| bốn ki-lô-gam | 4kg |
| năm ki-lô-gam | 5kg |
| năm trăm ba mươi PSI | 530 PSI |
| năm mươi ki-lô-gam | 50kg |
| hai mét | 2m |
| tám mươi ki-lô-mét mỗi giờ | 80km/h |
| hai đến ba năm | 2-3 năm |
| mười hai tháng | 12 tháng |
| mười tháng | 10 tháng |
| bảy ki-lô-gam | 7kg |
| ba trăm | 300 |
| một trăm | 100 |
| một con | 1 con |
| hai trăm | 200 |
| ba trăm sáu mươi độ | 360° |
| một phần trăm giây | 1/100 giây |
| hàng triệu năm | hàng triệu năm |
| MƯỜI BA XĂNG-TI-MÉT | 13cm |
| Mười ba xăng-ti-mét | 13cm |
| tám một chiều | 8 một chiều |
| còng số tám | còng số 8 |
| ba bốn mét | 3-4m |
| chín mươi độ | 90° |
| không một | không 1 |
| hàng trăm năm | hàng trăm năm |
| năm hai ngàn không trăm mười lăm | năm 2015 |
| hai ngàn không trăm mười lăm | 2015 |
| hai mươi lăm ngàn | 25.000 |
| bốn mươi mét | 40m |
| năm mươi phần trăm | 50% |
| bảy mươi phần trăm | 70% |
| một trăm bốn mươi | 140 |

## 4. Phân cảnh video dài — từng beat

Cột *Lời thoại lúc hình hiện* lấy từ `audio/long_words_fixed.json` (đúng những chữ giọng đọc nói khi hình trên màn hình). Sticker: `giá trị · nhãn · bên/y · target[x,y]` (tỉ lệ 0..1 trên ảnh gốc, là điểm mũi tên chỉ vào).

### scene01 · MỞ XƯỞNG CHẾ TẠO PHI CƠ SĂN KHỈ · 82.0s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:13.7 (13.7s) | L01 | Chào mừng cả xưởng cơ khí sinh học đã quay lại bàn thiết kế vũ khí tối mật! Hôm nay chúng ta không mổ xẻ xe bọc thép dưới bùn lầy nữa, mà sẽ ngước thẳng lên ngọn cây cao chót vót giữa rừng rậm Amazon để khám phá một chiến đấu cơ sống đáng sợ nhất bầu trời! |  | Xưởng thiết kế hàng không sinh học trên ngọn cây cao Amazon: bàn kỹ thuật đồng thau đặt mô hình tán rừng nhiệt đới xanh thẫm kèm bảng bản vẽ chiến đấu cơ đang mở. KHÔNG có chú đại bàng Harpy đeo kính phi công trong cảnh này. |
| b02 | 00:13.7–00:22.2 (8.5s) | L02 | Xin trân trọng ra mắt bản vẽ kỹ thuật của cỗ máy không chiến hạng nặng mang tên Đại Bàng Harpy — hay còn được tổ kỹ sư chúng tôi gọi bằng mật danh Phi Cơ Săn Khỉ! |  | chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực bước ra giữa bản vẽ kỹ thuật khí động học phát sáng vàng đồng trên nền trắng tinh với mào lông dựng đứng oai phong. |
| b03 | 00:22.2–00:34.6 (12.4s) | L03 | Đừng nhìn cái mào lông dựng đứng như vương miện hoàng gia mà tưởng nó chỉ biết làm kiểng trên ngọn cây! Con Phi Cơ Săn Khỉ cái trưởng thành nặng tới khoảng 9kg — lớn gần gấp đôi con đực chỉ nặng tầm bốn đến 5kg! | **MÁI 9 KG** · gấp đôi chim trống · L/320 · [0.38, 0.5] | Bàn cân hàng không: TRÁI là chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực chim mái khổng lồ nặng 9kg đứng cao vượt trội; PHẢI là anh chồng chim trống nhỏ nhắn chỉ nặng 4-5kg. |
| b04 | 00:34.6–00:40.2 (5.6s) | L04 | Cô trợ lý kỹ thuật ơi, sao con mái nhà Phi Cơ Săn Khỉ lại to khỏe gấp đôi con trống thế này ạ? |  | BÊN TRÁI là cô trợ lý kỹ sư hàng không sinh học đội mũ bảo hộ cầm thước kẹp đồng thau cầm thước kẹp tò mò; BÊN PHẢI là sơ đồ chia vai: anh chồng nhẹ bay nhanh còn chị vợ khổng lồ trấn giữ tổ cao. KHÔNG có chú đại bàng Harpy đeo kính phi công trong cảnh này. |
| b05 | 00:40.2–00:53.4 (13.2s) | L05 | Thiết kế chuẩn quân sự luôn đấy kỹ sư tập sự ơi! Trong khi anh chồng gọn nhẹ nhanh thoăn thoắt bay đi tiếp tế mồi nhỏ lẻ, thì chị vợ nặng 9kg đóng vai trò pháo đài hạng nặng trấn giữ tổ cao tầng và đủ sức nhấc bổng những con mồi cỡ lớn như con lười hay khỉ nhện! |  | chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực chim mái nâng gọn chú con lười và chú khỉ nhện giả lập như pháo đài tải trọng nặng trong khi chim trống tiếp tế mồi nhỏ. |
| b06 | 00:53.4–01:00.7 (7.3s) | L06 | Và trong bản vẽ hôm nay, tổ kỹ sư phát hiện ba chi tiết cơ khí không tưởng giúp cỗ máy này thống trị tuyệt đối tán rừng rậm Amazon suốt hàng triệu năm! |  | Bảng bản vẽ 3 hệ thống vũ khí tỏa sáng xung quanh chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực: càng vuốt thép, đôi cánh tiêm kích và radar khuôn mặt. |
| b07 | 01:00.7–01:10.9 (10.2s) | L07 | Thậm chí cái tên Harpy của ngài còn bắt nguồn từ tên gọi một nữ thần cánh chim trong thần thoại Hy Lạp cổ đại — đủ thấy người xưa đã kinh ngạc tới nhường nào trước dáng vẻ oai nghiêm pha chút kỳ bí của vị bá chủ tầng |  | Bức tượng thần thoại Hy Lạp gắn đôi cánh oai nghiêm bên cạnh bản vẽ sinh học chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực trên ngọn cây cao. |
| b08 | 01:10.9–01:22.0 (11.1s) | L07 | cây cao! Với chiều dài cơ thể gần một mét và bộ chân trắng muốt vằn đen khỏe khoắn như cột trụ thép, Phi Cơ Săn Khỉ xứng đáng đứng đầu bảng xếp hạng những loài đại bàng rừng rậm nặng ký nhất hành tinh! |  | Bức tượng thần thoại Hy Lạp gắn đôi cánh oai nghiêm bên cạnh bản vẽ sinh học chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực trên ngọn cây cao. |

### scene02 · GIẢI MÃ CẶP CÀNG KẸP 530 PSI · 98.3s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:07.9 (7.9s) | L08 | Đi thẳng vào bộ phận đáng sợ nhất trên thân máy bay: hệ thống càng đáp thủy lực nằm ngay dưới đôi chân to ngang cổ tay người lớn của Phi Cơ Săn Khỉ! |  | Phóng to bộ càng đáp thủy lực: đôi chân vàng chắc nịch của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực to ngang cổ tay người trưởng thành kẹp chặt thước đo kỹ thuật. |
| b02 | 00:07.9–00:18.2 (10.4s) | L09 | Hãy đặt thước kẹp đồng thau vào đo từng chiếc móng vuốt sau của ngài kìa: nó dài tới 13cm — tức là dài ngang bằng hoặc thậm chí TO HƠN cả móng vuốt của 1 con gấu xám Bắc Mỹ trưởng thành nặng hàng tạ! | **VUỐT 13CM** · lớn hơn móng gấu xám · L/330 · [0.45, 0.5] | So sánh kích thước lịch sử: TRÁI chiếc móng vuốt sau dài 13cm của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực đo bằng thước kẹp; PHẢI bàn chân gấu xám Bắc Mỹ có móng ngắn hơn. |
| b03 | 00:18.2–00:30.1 (11.8s) | L10 | Chỉ riêng bộ khung kẹp đó đã đủ biến Phi Cơ Săn Khỉ thành loài chim sở hữu đôi vuốt lớn nhất thế giới tự nhiên hiện nay! Nhưng kích thước chưa phải thứ khiến con mồi tuyệt vọng nhất — mà chính là lực xiết cơ học bên trong! |  | chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực đứng giơ đôi vuốt kỷ lục lớn nhất thế giới loài chim giữa hàng huy hiệu chứng nhận vũ khí tự nhiên. |
| b04 | 00:30.1–00:42.5 (12.4s) | L11 | Khi đặt vào máy đo áp suất thủy lực, cặp chân to khỏe của Phi Cơ Săn Khỉ tạo ra lực siết tới khoảng 530 PSI — tức hơn 50kg lực bóp tập trung trên bốn mũi kim loại nhọn hoắt, đủ sức nghiền nát xương sống con mồi ngay trong tích tắc va chạm! | **530 PSI** · lực bóp >50kg bẻ xương · R/330 · [0.62, 0.5] | Máy đo áp lực thủy lực nổ đèn vàng rực khi cặp chân chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực bóp đạt mức 530 PSI tương đương hơn 50kg lực ép bẻ gãy xương. |
| b05 | 00:42.5–00:50.0 (7.5s) | L12 | Chưa hết đâu nhé: bên trong ngón chân còn có cơ chế gân khóa tự động hệt như chiếc còng số 8 một chiều! Một khi cặp vuốt đã găm chặt vào cành cây | **TẢI 7 KG** · cơ chế khóa bánh cóc · L/340 · [0.5, 0.5] | Sơ đồ cắt lớp cơ khí ngón chân chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực: hệ thống gân bánh cóc khóa cứng hệt còng số tám một chiều giúp nhấc bổng vật nặng 7kg không tốn sức. |
| b06 | 00:50.0–00:57.9 (7.9s) | L12 | hoặc chú khỉ, hệ thống bánh cóc tự khóa lại giúp ngài treo lơ lửng mang nặng tới 7kg bay xuyên rừng mà ngón chân chẳng tốn giọt sức nào! |  | Sơ đồ cắt lớp cơ khí ngón chân chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực: hệ thống gân bánh cóc khóa cứng hệt còng số tám một chiều giúp nhấc bổng vật nặng 7kg không tốn sức. |
| b07 | 00:57.9–01:05.8 (7.9s) | L13 | Thật sự đáng kinh ngạc: các bộ tộc bản địa Amazon ngày xưa đặt biệt danh nó là loài chim 'bắt cả thế giới trên ngọn cây' hoàn toàn không hề phóng đại chút nào! |  | Bản vẽ cổ phong thổ dân Amazon tôn vinh bóng dáng uy nghi của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực đậu trên vương miện tán rừng già. |
| b08 | 01:05.8–01:18.1 (12.3s) | L14 | Và điểm an toàn cực kỳ thông minh trong bản thiết kế cặp chân đó: lớp vảy da sừng dày cộp bao bọc toàn bộ ống chân đóng vai trò tấm khiên chống đạn tự nhiên, giúp Phi Cơ Săn Khỉ miễn nhiễm trước những cú cào cắn phản kháng tuyệt vọng của khỉ hoang hay con lười! |  | Lớp vảy da sừng dày cộp bọc quanh ống chân chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực như tấm khiên chống đạn chặn đứng móng vuốt con lười. |
| b09 | 01:18.1–01:28.0 (9.9s) | L15 | Các kỹ sư giải phẫu còn so sánh khớp bàn chân của ngài với kìm cộng lực thủy lực: chỉ cần nhấc nhẹ con mồi lên không trung là mấu gân khóa cứng không thể rơi ra dù bay qua cơn gió giật mạnh giữa hai đỉnh cây! |  | Mô phỏng kìm cộng lực thủy lực giữ chặt khúc gỗ khi bay qua luồng gió giật mạnh giữa hai đỉnh cây. |
| b10 | 01:28.0–01:38.3 (10.2s) | L15 | Các nhà nghiên cứu còn ghi nhận ngay cả nhím cây lông gai nhọn hoắt hay kỳ đà cây nặng cân cũng nằm gọn trong danh sách thực đơn thường ngày của Phi Cơ Săn Khỉ nhờ đôi vuốt thép đâm xuyên qua lớp phòng vệ tự nhiên! |  | Mô phỏng kìm cộng lực thủy lực giữ chặt khúc gỗ khi bay qua luồng gió giật mạnh giữa hai đỉnh cây. |

### scene03 · VÌ SAO 2 MÉT LẠI GỌI LÀ CÁNH 'NGẮN'? · 91.3s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:09.3 (9.3s) | L16 | Ủa anh kỹ sư ơi, em đọc tài liệu thấy sải cánh của đại bàng Harpy rộng tới 2m lận mà sao người ta lại bảo cánh nó thuộc loại 'ngắn' vậy anh? | **CÁNH 2M** · gọn để lạng giữa cây · R/320 · [0.6, 0.5] | BÊN TRÁI là chú nhân vật hoạt hình ngơ ngác cầm mô hình cánh máy bay gãi đầu hỏi cầm mô hình máy bay thắc mắc; BÊN PHẢI thước đo sải cánh 2m của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực kèm chữ 'NGẮN' khiến anh bạn ngơ ngác. |
| b02 | 00:09.3–00:19.9 (10.7s) | L17 | Câu hỏi chuẩn chuyên ngành khí động học luôn anh bạn ngơ ngác ơi! Nếu đem so 1 con chim nặng 9kg với loài chim biển bay lượn trên đại dương, đáng lẽ sải cánh phải dài tới 3-4m mới đúng chuẩn lướt gió! |  | Bảng so sánh khí động học: chim biển cánh dài 3-4m trượt nhẹ trên sóng, đối lập với thân hình 9kg nặng của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực cần sải cánh cơ động. |
| b03 | 00:19.9–00:30.1 (10.1s) | L18 | Nhưng giữa khu rừng rậm Amazon chi chít thân cây cổ thụ và dây leo chằng chịt, mang bộ cánh quá dài giống như lái chiếc xe buýt khổng lồ vào con hẻm nhỏ xíu — chỉ cần quẹt nhẹ một cành khô là rơi rầm ngay lập tức! |  | Ẩn dụ hài hước: chiếc xe buýt cánh dài bị kẹt cứng và gạch dấu X đỏ giữa các thân cây cổ thụ Amazon chằng chịt dây leo. KHÔNG có chú đại bàng Harpy đeo kính phi công trong cảnh này. |
| b04 | 00:30.1–00:39.2 (9.1s) | L19 | Vì thế kỹ sư tiến hóa đã thiết kế cho Phi Cơ Săn Khỉ đôi cánh sải 2m NHƯNG bản cánh cực RỘNG và gọn gàng, kết hợp chiếc đuôi dài đóng vai bánh lái phản lực nhạy bén! |  | Bản thiết kế đôi cánh 2m bản RỘNG và chiếc đuôi dài của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực vẽ đầy các đường luồng gió điều hướng phản lực. |
| b05 | 00:39.2–00:48.4 (9.2s) | L20 | Nhờ cấu trúc đó, Phi Cơ Săn Khỉ bay lượn y hệt chiếc tiêm kích thế hệ mới lao xuyên kẽ hở hẹp giữa tán cây với tốc độ lao xuống tới 80km/h mà không hề chạm một chiếc lá nào! | **80 KM/H** · tiêm kích luồn tán cây · L/330 · [0.5, 0.5] | chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực đeo kính phi công lao slalom cực gắt lượn qua khe hẹp giữa các thân cây với đồng hồ đo tốc độ 80km/h sáng rực. |
| b06 | 00:48.4–01:00.8 (12.4s) | L21 | Thậm chí nó còn sở hữu kỹ năng thắng gấp ngoặt 90° ngay giữa không trung để tóm gọn con lười bám chặt thân cây theo phương thẳng đứng — điều mà hầu hết các loài đại bàng chuyên săn đồng cỏ trống trải đều bó tay chịu thua! |  | chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực phanh gấp giữa không trung xoay 90 độ vồ lấy chú con lười hoạt hình bám thân cây theo phương thẳng đứng. |
| b07 | 01:00.8–01:12.0 (11.2s) | L22 | Chưa dừng lại ở sải cánh luồn lách siêu đẳng, bộ lông đuôi cực dài có các sọc đen trắng rõ rệt hoạt động hệt cánh đuôi đứng trên máy bay phản lực giúp ngài bẻ lái cực gắt chỉ trong tấc gang trước thân cây cổ thụ! |  | Bộ lông đuôi sọc đen trắng của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực bẻ góc như cánh lái phản lực tránh sát thân cây cổ thụ. |
| b08 | 01:12.0–01:21.7 (9.6s) | L23 | Không phải ngẫu nhiên mà các chuyên gia hàng không sinh học nhận xét Phi Cơ Săn Khỉ hy sinh khả năng lượn đường trường trên đồng cỏ để đổi lấy danh hiệu vô địch đánh cận chiến trong rừng rậm nhiệt đới! |  | Chia đôi: đồng cỏ lượn thẳng bị gạch dấu X, tán rừng rậm đánh dấu tích xanh dành cho chiến đấu cơ chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực. |
| b09 | 01:21.7–01:31.3 (9.6s) | L23 | Mặt khác, nhờ cấu trúc xương rỗng nhẹ bền chắc điển hình của loài chim kết hợp khối cơ ngực khổng lồ, tỷ lệ lực đẩy trên trọng lượng của cỗ máy 9kg này vượt xa hầu hết mọi đối thủ trên không! |  | Chia đôi: đồng cỏ lượn thẳng bị gạch dấu X, tán rừng rậm đánh dấu tích xanh dành cho chiến đấu cơ chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực. |

### scene04 · ĐĨA LÔNG DẪN SÓNG & THỰC ĐƠN KHỈ - LƯỜI · 100.8s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:08.7 (8.7s) | L24 | Bây giờ mời cả xưởng soi kính lúp thẳng vào phần mũi máy bay — bộ phận tưởng chỉ để trang trí cho oai hóa ra lại là radar quân sự bí mật của Phi Cơ Săn Khỉ! |  | Kính lúp kỹ thuật soi thẳng lên phần đầu của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực phát tín hiệu radar bí mật giữa nền trắng xưởng thiết kế. |
| b02 | 00:08.7–00:17.6 (8.9s) | L25 | Khi quan sát kỹ khuôn mặt ngài ở góc chính diện, bạn có thấy hai vòng lông xòe tròn xung quanh má có thể cụp mở tùy ý giống hệt khuôn mặt của loài cú mèo ban đêm không? |  | Cận cảnh chính diện khuôn mặt chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực: hai vòng lông má xòe tròn đều đặn có thể cụp mở giống hệt chiếc đĩa mặt loài cú mèo. |
| b03 | 00:17.6–00:29.3 (11.8s) | L26 | Đó thực chất là một CHIẾC CHẢO ĂNG-TEN PHẢN XẠ ÂM THANH sinh học! Bất cứ tiếng sột soạt cực nhỏ nào của một chú con lười chậm chạp đang trở mình hay chú khỉ nhện bước nhẹ sau tầng lá rậm đều được đĩa lông kia gom tụ thẳng vào hai lỗ tai siêu thính! |  | Sơ đồ sóng âm thanh vẽ vòng cung từ tiếng sột soạt lá cây hội tụ thẳng vào chảo ăng-ten mặt lông dẫn tới hai lỗ tai chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực. |
| b04 | 00:29.3–00:39.6 (10.2s) | L27 | Kết hợp cùng đôi mắt sắc nét gấp nhiều lần mắt người, Phi Cơ Săn Khỉ có thể đậu im phăng phắc suốt nhiều giờ trên nhánh cây cao rình nghe tiếng động, trước khi tung cú bổ nhào lặng im không 1 tiếng rít gió! |  | chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực đậu im như tượng đồng trên cành cao chờ đợi trước khi tung cú bổ nhào lặng thinh không tạo tiếng rít gió. |
| b05 | 00:39.6–00:50.0 (10.4s) | L28 | Chưa kể chiếc mào lông dựng ngược trên đỉnh đầu còn giúp ngài giao tiếp tâm trạng với đồng loại — cụp xuống khi lén lút rình mồi và dựng xòe rực rỡ mỗi khi cảnh báo đối thủ xâm phạm không phận! |  | Cận cảnh mào lông đỉnh đầu của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực dựng xòe rực rỡ biểu cảm cảnh giới lãnh thổ đối lập với trạng thái cụp gọn khi rình mồi. |
| b06 | 00:50.0–00:59.2 (9.2s) | L29 | Trong hồ sơ săn mồi thực địa tại Amazon và Panama, món khoái khẩu chiếm phần lớn thực đơn của Phi Cơ Săn Khỉ chính là những chú lười ba ngón, lười hai ngón, khỉ hú và cả nhím cây đầy gai nhọn! |  | Bảng thực đơn Amazon của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực: hình minh họa chú lười ba ngón, khỉ nhện đuôi dài và chú nhím cây đầy gai. |
| b07 | 00:59.2–01:10.9 (11.7s) | L30 | Thú vị hơn nữa, đôi mắt của Phi Cơ Săn Khỉ không quá khổng lồ như đại bàng săn đồng cỏ mà vừa vặn cân bằng hoàn hảo với hệ thống thính giác — chứng minh nó săn mồi dựa vào cặp bài trùng mắt tinh kết hợp tai radar cực nhạy dưới tán lá tối mờ! |  | Cặp bài trùng radar âm thanh tai thính và mắt sắc nét hoạt động song song dưới tầng tán lá rừng rậm. |
| b08 | 01:10.9–01:20.3 (9.4s) | L31 | Những chú con lười chậm chạp vốn nổi tiếng tàng hình nhờ lớp rêu xanh mọc trên bộ lông lưng cứ tưởng thoát nạn... nào ngờ chỉ một tiếng gãy cành khô rất khẽ cũng bị chảo ăng-ten trên mặt Phi Cơ Săn |  | Chú con lười mặc áo rêu xanh cố nấp sau cành cây nhưng làm gãy cành khô bị chảo ăng-ten chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực tóm tọa độ. |
| b09 | 01:20.3–01:32.4 (12.1s) | L31 | Khỉ bắt gọn tọa độ! Nhờ săn đều đặn những loài ăn lá cỡ trung bình như khỉ hú hay lười cây, Phi Cơ Săn Khỉ đóng vai trò bác sĩ cân bằng giúp hàng ngàn cây rừng Amazon phát triển xanh tươi không bị ăn trụi! Hơn thế nữa, khả năng |  | Chú con lười mặc áo rêu xanh cố nấp sau cành cây nhưng làm gãy cành khô bị chảo ăng-ten chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực tóm tọa độ. |
| b10 | 01:32.4–01:40.8 (8.4s) | L31 | nhìn xuyên kẽ lá ngược sáng trong rừng mưa nhiệt đới giúp ngài phát hiện từng cử động nhỏ nhất của đàn khỉ từ khoảng cách hơn 200 mét trước khi bắt đầu lướt cánh! |  | Chú con lười mặc áo rêu xanh cố nấp sau cành cây nhưng làm gãy cành khô bị chảo ăng-ten chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực tóm tọa độ. |

### scene05 · TỔ KHỔNG LỒ CAO 40M & BÀI HỌC BẢO TỒN · 94.1s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:06.6 (6.6s) | L32 | Này kỹ sư ơi, mạnh mẽ vô địch bầu trời Amazon như thế chắc đẻ nhiều con đàn cháu đống đầy rừng luôn hả cháu? |  | BÊN TRÁI là cụ già kiểm lâm Amazon râu trắng đeo kính tròn chỉ lên ngọn cây Kapok cao chỉ tay lên ngọn cây Kapok cao ngất trời; BÊN PHẢI biểu tượng gia đình chim nhỏ đang đếm lịch năm. KHÔNG có chú đại bàng Harpy đeo kính phi công trong cảnh này. |
| b02 | 00:06.6–00:17.2 (10.6s) | L33 | Dạ hoàn toàn ngược lại cụ ơi — đây chính là điểm yếu duy nhất trong bảng thiết kế của Phi Cơ Săn Khỉ! Để chế tạo nên một pháo đài sống dài hạn như vậy, cặp bố mẹ đầu tư thời gian cực kỳ khủng khiếp cho mỗi thế hệ kế thừa! |  | Phòng kỹ thuật hiện thẻ báo bảo trì đặc biệt của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực: cần đầu tư nguồn lực khổng lồ để hoàn thiện một phi công trẻ. |
| b03 | 00:17.2–00:26.4 (9.2s) | L34 | Thay vì đẻ hàng chục trứng mỗi mùa, đôi vợ chồng Phi Cơ Săn Khỉ thường chỉ chọn đúng những cây gỗ Kapok cao chót vót vượt tán rừng xây chiếc tổ rộng tới 2m bằng hàng trăm cành khô! |  | Cảnh chiếc tổ rộng 2m dệt bằng hàng trăm cành khô đặt chót vót trên ngọn cây Kapok cổ thụ cao vượt tán rừng Amazon. |
| b04 | 00:26.4–00:33.1 (6.7s) | L35 | Dù có khi đẻ hai quả trứng nhưng phần lớn cặp bố mẹ chỉ tập trung toàn lực nuôi dưỡng DUY NHẤT MỘT CHÚ CHIM NON mỗi chu kỳ 2-3 năm! | **2-3 NĂM** · chỉ nuôi 1 con non · R/330 · [0.6, 0.5] | Tổ ấm của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực mẹ ân cần che chở DUY NHẤT 1 chú chim non bông xù trắng cùng tờ lịch chu kỳ 2-3 năm. |
| b05 | 00:33.1–00:43.6 (10.5s) | L36 | Ngay cả khi chú phi công nhí đã đủ lông đủ cánh tập bay khỏi tổ, bố mẹ vẫn tiếp tục mang khỉ và lười về tiếp tế nuôi ăn thêm suốt mười đến 12 tháng trời nữa cho tới khi con non thành thạo kỹ năng không chiến! | **12 THÁNG** · tiếp tế tập bay · L/340 · [0.5, 0.52] | Chú phi công nhí đã mọc đủ lông bay vẫn được chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực bố mẹ mớm thức ăn suốt 10-12 tháng tập bay qua các tán cây. |
| b06 | 00:43.6–00:53.8 (10.2s) | L37 | Chính vì chu kỳ sinh sản chậm rãi đó mà nạn chặt phá những cây đại thụ Amazon đang đẩy Phi Cơ Săn Khỉ vào tình trạng báo động đỏ — mất một cái cây tổ cổ thụ đồng nghĩa mất luôn cả bệ phóng của nhiều thế hệ! |  | Thông điệp bảo tồn cây cổ thụ Amazon: bảo vệ cây Kapok vững chãi giúp gia đình chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực giữ trọn bệ phóng cho thế hệ mai sau. |
| b07 | 00:53.8–01:06.5 (12.8s) | L38 | Không dừng lại ở kích thước tổ rộng 2m, đôi vợ chồng Phi Cơ Săn Khỉ còn thể hiện độ chung thủy đáng ngưỡng mộ khi gắn bó nhiều năm liền và tái sử dụng đúng chiếc tổ cổ thụ đó qua hàng thập kỷ bằng cách bồi thêm cành tươi có mùi thơm chống ký sinh trùng! |  | chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực bố mẹ cùng tha những nhành lá tươi có mùi thơm đặt lên chiếc tổ cổ thụ chung thủy qua hàng thập kỷ. |
| b08 | 01:06.5–01:20.1 (13.6s) | L39 | Hiện nay nhiều nhóm bảo tồn tại Brazil và Panama đang gắn camera năng lượng mặt trời và thiết bị GPS nhẹ lên chim non để lập bản đồ bảo vệ từng cụm cây cổ thụ tổ ấm cho gia đình Phi Cơ Săn Khỉ! May mắn thay, ở những khu vực người dân địa phương tham gia du lịch |  | Các nhà khoa học gắn chíp GPS nhẹ và đặt máy quay năng lượng mặt trời bảo vệ cây tổ của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực ở Amazon. |
| b09 | 01:20.1–01:34.1 (14.0s) | L39 | sinh thái ngắm chim thay vì săn bắn trộm, số lượng tổ thành công đã bắt đầu nhích tăng trở lại một cách đáng khích lệ! Nhờ kích thước hùng vĩ và vai trò sinh thái không thể thay thế, Phi Cơ Săn Khỉ còn được tôn vinh làm quốc điểu biểu tượng kiêu hãnh trên quốc huy đất nước Panama! |  | Các nhà khoa học gắn chíp GPS nhẹ và đặt máy quay năng lượng mặt trời bảo vệ cây tổ của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực ở Amazon. |

### scene06 · TỔNG KẾT THÔNG SỐ & PHIÊN TÒA TẬP 59 · 53.0s
| Beat | Thời gian | Ảnh | Lời thoại lúc hình hiện | Sticker | Prompt Gemini (bố cục) |
|---|---|---|---|---|---|
| b01 | 00:00.0–00:14.2 (14.2s) | L40 | Khép lại bản vẽ kỹ thuật Tập 58, Phi Cơ Săn Khỉ Đại Bàng Harpy thực sự là kiệt tác hàng không sinh học: vuốt dài 13cm ngang gấu xám, lực bóp 530 PSI, đôi cánh tiêm kích 2m luồn lách 80km/h và chiếc chảo radar trên khuôn mặt! |  | Tổng kết bản vẽ kỹ thuật hoàn mỹ của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực tỏa hào quang giữa bốn huy hiệu: vuốt 13cm, lực 530 PSI, cánh 80km/h và chảo radar. |
| b02 | 00:14.2–00:24.4 (10.2s) | L41 | Theo bạn, nếu giữ được đầy đủ những tán rừng cổ thụ nguyên sinh, liệu Phi Cơ Săn Khỉ có đủ sức đối đầu trực diện 1 con đại bàng đầu trắng trên sân nhà tán rừng rậm hay không? Bình luận phân tích của bạn nhé! |  | Đấu trường giả tưởng trong tán rừng rậm Amazon giữa chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực và đại bàng đầu trắng cùng dấu hỏi bình luận lơ lửng. |
| b03 | 00:24.4–00:33.5 (9.1s) | L42 | KHOAN ĐÃ! Búa thẩm phán vừa gõ vang khắp phòng xử án thiên nhiên Tập 59 để triệu tập một BỊ CÁO CỰC KỲ SẶC SỠ vừa bị cả thế giới hiểu lầm suốt hàng trăm năm qua! |  | Cảnh teaser Tập 59 cực kỳ bí ẩn: giữa bục vành móng ngựa tòa án hiện lên BÓNG ĐEN sặc sỡ có đôi mắt lồi như tháp pháo xoay và đuôi cuộn tròn trên cành cây kèm dấu hỏi chấm vàng. KHÔNG có chú đại bàng Harpy đeo kính phi công trong cảnh này. |
| b04 | 00:33.5–00:42.6 (9.2s) | L43 | Bị cáo bí ẩn này nổi tiếng với đôi mắt tháp pháo xoay 360° độc lập và chiếc lưỡi lò xo bắn nhanh trong 1/100 giây... nhưng nghiên cứu năm 2015 vừa minh oan: |  | Cảnh teaser Tập 59: BÓNG ĐEN phóng chiếc lưỡi lò xo siêu dài trong 1/100 giây và dưới lớp da hiện các chấm tinh thể nano đổi màu nói chuyện kèm dấu hỏi lớn. KHÔNG có chú đại bàng Harpy đeo kính phi công trong cảnh này. |
| b05 | 00:42.6–00:53.0 (10.4s) | L43 | nó KHÔNG hề đổi màu da để ngụy trang, mà dùng các tinh thể na-nô dưới da để 'tâm sự' và chỉnh nhiệt độ cơ thể! Bạn đoán xem bị cáo Tập 59 là loài nào? Ghi ngay đáp án vào bình luận nhé! |  | Cảnh teaser Tập 59: BÓNG ĐEN phóng chiếc lưỡi lò xo siêu dài trong 1/100 giây và dưới lớp da hiện các chấm tinh thể nano đổi màu nói chuyện kèm dấu hỏi lớn. KHÔNG có chú đại bàng Harpy đeo kính phi công trong cảnh này. |

## 5. Phân cảnh Shorts — từng beat

Banner: **MÓNG VUỐT TO HƠN / GẤU XÁM BẮC MỸ?!** · giọng 39.1s + đệm 1.5s

| Beat | Bắt đầu | Ảnh | Lời thoại | Sticker |
|---|---|---|---|---|
| s01 | 00:00.0 | S01 | Có một loài chim sở hữu đôi móng vuốt dài tới 13cm — to bằng cả móng vuốt gấu xám Bắc Mỹ — | **VUỐT 13CM** · to hơn móng gấu xám · L/580 · [0.5, 0.48] |
| s02 | 00:06.5 | S02 | và nó dùng cặp vuốt đó để nhấc bổng khỉ và con lười ngay trên ngọn cây! |  |
| s03 | 00:10.4 | S03 | Quái kiệt bầu trời này chính là Đại Bàng Harpy nặng tới 9kg ở rừng rậm Amazon! |  |
| s04 | 00:16.1 | S04 | Lực bóp từ cặp chân khổng lồ của nó đạt 530 PSI, | **530 PSI** · lực bóp khóa bánh cóc · R/600 · [0.5, 0.5] |
| s05 | 00:19.9 | S04b | đủ sức bẻ gãy xương sống con mồi chỉ trong tích tắc kèm khóa bánh cóc giữ chặt con |  |
| s06 | 00:23.9 | S05 | mồi bay xuyên rừng! |  |
| s07 | 00:24.9 | S06 | Đặc biệt, đôi cánh sải 2m bản rộng giúp nó luồn lách như | **80 KM/H** · cánh 2m luồn tán rừng · L/620 · [0.5, 0.5] |
| s08 | 00:28.1 | S06b | tiêm kích ở vận tốc 80km/h giữa thân cây rậm rạp, |  |
| s09 | 00:32.3 | S07 | cùng vòng lông mặt hoạt động hệt chảo ăng-ten nghe tiếng khỉ ăn lá từ xa! |  |
| s10 | 00:36.0 | S08 | Đúng là phi cơ săn mồi đỉnh cao của tán rừng Amazon! |  |

## 6. Prompt Gemini đầy đủ (nguyên văn đã gửi)

<details><summary>L01</summary>

```text
HÌNH L01 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chào mừng cả xưởng cơ khí sinh học đã quay lại bàn thiết kế vũ khí tối mật! Hôm nay chúng ta không mổ xẻ xe bọc thép dưới bùn lầy nữa, mà sẽ ngước thẳng lên ngọn cây cao chót vót giữa rừng rậm Amazon để khám phá một chiến đấu cơ sống đáng sợ nhất bầu trời!". Bố cục: Xưởng thiết kế hàng không sinh học trên ngọn cây cao Amazon: bàn kỹ thuật đồng thau đặt mô hình tán rừng nhiệt đới xanh thẫm kèm bảng bản vẽ chiến đấu cơ đang mở. KHÔNG có chú đại bàng Harpy đeo kính phi công trong cảnh này.
```
</details>

<details><summary>L02</summary>

```text
HÌNH L02 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Xin trân trọng ra mắt bản vẽ kỹ thuật của cỗ máy không chiến hạng nặng mang tên Đại Bàng Harpy — hay còn được tổ kỹ sư chúng tôi gọi bằng mật danh Phi Cơ Săn Khỉ!". Bố cục: chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực bước ra giữa bản vẽ kỹ thuật khí động học phát sáng vàng đồng trên nền trắng tinh với mào lông dựng đứng oai phong.
```
</details>

<details><summary>L03</summary>

```text
HÌNH L03 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đừng nhìn cái mào lông dựng đứng như vương miện hoàng gia mà tưởng nó chỉ biết làm kiểng trên ngọn cây! Con Phi Cơ Săn Khỉ cái trưởng thành nặng tới khoảng 9kg — lớn gần gấp đôi con đực chỉ nặng tầm bốn đến 5kg!". Bố cục: Bàn cân hàng không: TRÁI là chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực chim mái khổng lồ nặng 9kg đứng cao vượt trội; PHẢI là anh chồng chim trống nhỏ nhắn chỉ nặng 4-5kg.
```
</details>

<details><summary>L04</summary>

```text
HÌNH L04 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Cô trợ lý kỹ thuật ơi, sao con mái nhà Phi Cơ Săn Khỉ lại to khỏe gấp đôi con trống thế này ạ?". Bố cục: BÊN TRÁI là cô trợ lý kỹ sư hàng không sinh học đội mũ bảo hộ cầm thước kẹp đồng thau cầm thước kẹp tò mò; BÊN PHẢI là sơ đồ chia vai: anh chồng nhẹ bay nhanh còn chị vợ khổng lồ trấn giữ tổ cao. KHÔNG có chú đại bàng Harpy đeo kính phi công trong cảnh này.
```
</details>

<details><summary>L05</summary>

```text
HÌNH L05 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thiết kế chuẩn thế giới tự nhiên luôn đấy kỹ sư tập sự ơi! Trong khi anh chồng gọn nhẹ nhanh thoăn thoắt bay đi tiếp tế mồi nhỏ lẻ, thì chị vợ nặng 9kg đóng vai trò pháo đài hạng nặng trấn giữ tổ cao tầng và đủ sức nhấc bổng những con mồi cỡ lớn như con lười hay khỉ nhện!". Bố cục: chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực chim mái nâng gọn chú con lười và chú khỉ nhện giả lập như pháo đài tải trọng nặng trong khi chim trống tiếp tế mồi nhỏ.
```
</details>

<details><summary>L06</summary>

```text
HÌNH L06 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và trong bản vẽ hôm nay, tổ kỹ sư phát hiện ba chi tiết cơ khí không tưởng giúp cỗ máy này thống trị tuyệt đối tán rừng rậm Amazon suốt hàng triệu năm!". Bố cục: Bảng bản vẽ 3 hệ thống vũ khí tỏa sáng xung quanh chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực: càng vuốt thép, đôi cánh tiêm kích và radar khuôn mặt.
```
</details>

<details><summary>L07</summary>

```text
HÌNH L07 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí cái tên Harpy của ngài còn bắt nguồn từ tên gọi một nữ thần cánh chim trong thần thoại Hy Lạp cổ đại — đủ thấy người xưa đã kinh ngạc tới nhường nào trước dáng vẻ oai nghiêm pha chút kỳ bí của vị bá chủ tầng cây cao! Với chiều dài cơ thể gần một mét và bộ chân trắng muốt vằn đen khỏe khoắn như cột trụ thép, Phi Cơ Săn Khỉ xứng đáng đứng đầu bảng xếp hạng những loài đại bàng rừng rậm nặng ký nhất hành tinh!". Bố cục: Bức tượng thần thoại Hy Lạp gắn đôi cánh oai nghiêm bên cạnh bản vẽ sinh học chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực trên ngọn cây cao.
```
</details>

<details><summary>L08</summary>

```text
HÌNH L08 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đi thẳng vào bộ phận đáng sợ nhất trên thân máy bay: hệ thống càng đáp thủy lực nằm ngay dưới đôi chân to ngang cổ tay người lớn của Phi Cơ Săn Khỉ!". Bố cục: Phóng to bộ càng đáp thủy lực: đôi chân vàng chắc nịch của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực to ngang cổ tay người trưởng thành kẹp chặt thước đo kỹ thuật.
```
</details>

<details><summary>L09</summary>

```text
HÌNH L09 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hãy đặt thước kẹp đồng thau vào đo từng chiếc móng vuốt sau của ngài kìa: nó dài tới 13cm — tức là dài ngang bằng hoặc thậm chí TO HƠN cả móng vuốt của 1 con gấu xám Bắc Mỹ trưởng thành nặng hàng tạ!". Bố cục: So sánh kích thước lịch sử: TRÁI chiếc móng vuốt sau dài 13cm của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực đo bằng thước kẹp; PHẢI bàn chân gấu xám Bắc Mỹ có móng ngắn hơn.
```
</details>

<details><summary>L10</summary>

```text
HÌNH L10 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chỉ riêng bộ khung kẹp đó đã đủ biến Phi Cơ Săn Khỉ thành loài chim sở hữu đôi vuốt lớn nhất thế giới tự nhiên hiện nay! Nhưng kích thước chưa phải thứ khiến con mồi tuyệt vọng nhất — mà chính là lực xiết cơ học bên trong!". Bố cục: chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực đứng giơ đôi vuốt kỷ lục lớn nhất thế giới loài chim giữa hàng huy hiệu chứng nhận vũ khí tự nhiên.
```
</details>

<details><summary>L11</summary>

```text
HÌNH L11 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi đặt vào máy đo áp suất thủy lực, cặp chân to khỏe của Phi Cơ Săn Khỉ tạo ra lực siết tới khoảng 530 PSI — tức hơn 50kg lực bóp tập trung trên bốn mũi kim loại nhọn hoắt, đủ sức nghiền nát xương sống con mồi ngay trong tích tắc va chạm!". Bố cục: Máy đo áp lực thủy lực nổ đèn vàng rực khi cặp chân chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực bóp đạt mức 530 PSI tương đương hơn 50kg lực ép bẻ gãy xương.
```
</details>

<details><summary>L12</summary>

```text
HÌNH L12 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa hết đâu nhé: bên trong ngón chân còn có cơ chế gân khóa tự động hệt như chiếc còng số 8 một chiều! Một khi cặp vuốt đã găm chặt vào cành cây hoặc chú khỉ, hệ thống bánh cóc tự khóa lại giúp ngài treo lơ lửng mang nặng tới 7kg bay xuyên rừng mà ngón chân chẳng tốn giọt sức nào!". Bố cục: Sơ đồ cắt lớp cơ khí ngón chân chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực: hệ thống gân bánh cóc khóa cứng hệt còng số tám một chiều giúp nhấc bổng vật nặng 7kg không tốn sức.
```
</details>

<details><summary>L13</summary>

```text
HÌNH L13 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thật sự đáng kinh ngạc: các bộ tộc bản địa Amazon ngày xưa đặt biệt danh nó là loài chim 'bắt cả thế giới trên ngọn cây' hoàn toàn không hề phóng đại chút nào!". Bố cục: Bản vẽ cổ phong thổ dân Amazon tôn vinh bóng dáng uy nghi của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực đậu trên vương miện tán rừng già.
```
</details>

<details><summary>L14</summary>

```text
HÌNH L14 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Và điểm an toàn cực kỳ thông minh trong bản thiết kế cặp chân đó: lớp vảy da sừng dày cộp bao bọc toàn bộ ống chân đóng vai trò tấm khiên chống đạn tự nhiên, giúp Phi Cơ Săn Khỉ miễn nhiễm trước những cú cào cắn phản kháng tuyệt vọng của khỉ hoang hay con lười!". Bố cục: Lớp vảy da sừng dày cộp bọc quanh ống chân chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực như tấm khiên chống đạn chặn đứng móng vuốt con lười.
```
</details>

<details><summary>L15</summary>

```text
HÌNH L15 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Các kỹ sư giải phẫu còn so sánh khớp bàn chân của ngài với kìm cộng lực thủy lực: chỉ cần nhấc nhẹ con mồi lên không trung là mấu gân khóa cứng không thể rơi ra dù bay qua cơn gió giật mạnh giữa hai đỉnh cây! Các nhà nghiên cứu còn ghi nhận ngay cả nhím cây lông gai nhọn hoắt hay kỳ đà cây nặng cân cũng nằm gọn trong danh sách thực đơn thường ngày của Phi Cơ Săn Khỉ nhờ đôi vuốt thép đâm xuyên qua lớp phòng vệ tự nhiên!". Bố cục: Mô phỏng kìm cộng lực thủy lực giữ chặt khúc gỗ khi bay qua luồng gió giật mạnh giữa hai đỉnh cây.
```
</details>

<details><summary>L16</summary>

```text
HÌNH L16 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ủa anh kỹ sư ơi, em đọc tài liệu thấy sải cánh của đại bàng Harpy rộng tới 2m lận mà sao người ta lại bảo cánh nó thuộc loại 'ngắn' vậy anh?". Bố cục: BÊN TRÁI là chú nhân vật hoạt hình ngơ ngác cầm mô hình cánh máy bay gãi đầu hỏi cầm mô hình máy bay thắc mắc; BÊN PHẢI thước đo sải cánh 2m của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực kèm chữ 'NGẮN' khiến anh bạn ngơ ngác.
```
</details>

<details><summary>L17</summary>

```text
HÌNH L17 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Câu hỏi chuẩn chuyên ngành khí động học luôn anh bạn ngơ ngác ơi! Nếu đem so 1 con chim nặng 9kg với loài chim biển bay lượn trên đại dương, đáng lẽ sải cánh phải dài tới 3-4m mới đúng chuẩn lướt gió!". Bố cục: Bảng so sánh khí động học: chim biển cánh dài 3-4m trượt nhẹ trên sóng, đối lập với thân hình 9kg nặng của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực cần sải cánh cơ động.
```
</details>

<details><summary>L18</summary>

```text
HÌNH L18 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhưng giữa khu rừng rậm Amazon chi chít thân cây cổ thụ và dây leo chằng chịt, mang bộ cánh quá dài giống như lái chiếc xe buýt khổng lồ vào con hẻm nhỏ xíu — chỉ cần quẹt nhẹ một cành khô là rơi rầm ngay lập tức!". Bố cục: Ẩn dụ hài hước: chiếc xe buýt cánh dài bị kẹt cứng và gạch dấu X đỏ giữa các thân cây cổ thụ Amazon chằng chịt dây leo. KHÔNG có chú đại bàng Harpy đeo kính phi công trong cảnh này.
```
</details>

<details><summary>L19</summary>

```text
HÌNH L19 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Vì thế kỹ sư tiến hóa đã thiết kế cho Phi Cơ Săn Khỉ đôi cánh sải 2m NHƯNG bản cánh cực RỘNG và gọn gàng, kết hợp chiếc đuôi dài đóng vai bánh lái phản lực nhạy bén!". Bố cục: Bản thiết kế đôi cánh 2m bản RỘNG và chiếc đuôi dài của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực vẽ đầy các đường luồng gió điều hướng phản lực.
```
</details>

<details><summary>L20</summary>

```text
HÌNH L20 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Nhờ cấu trúc đó, Phi Cơ Săn Khỉ bay lượn y hệt chiếc tiêm kích thế hệ mới lao xuyên kẽ hở hẹp giữa tán cây với tốc độ lao xuống tới 80km/h mà không hề chạm một chiếc lá nào!". Bố cục: chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực đeo kính phi công lao slalom cực gắt lượn qua khe hẹp giữa các thân cây với đồng hồ đo tốc độ 80km/h sáng rực.
```
</details>

<details><summary>L21</summary>

```text
HÌNH L21 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thậm chí nó còn sở hữu kỹ năng thắng gấp ngoặt 90° ngay giữa không trung để tóm gọn con lười bám chặt thân cây theo phương thẳng đứng — điều mà hầu hết các loài đại bàng chuyên săn đồng cỏ trống trải đều bó tay chịu thua!". Bố cục: chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực phanh gấp giữa không trung xoay 90 độ vồ lấy chú con lười hoạt hình bám thân cây theo phương thẳng đứng.
```
</details>

<details><summary>L22</summary>

```text
HÌNH L22 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa dừng lại ở sải cánh luồn lách siêu đẳng, bộ lông đuôi cực dài có các sọc đen trắng rõ rệt hoạt động hệt cánh đuôi đứng trên máy bay phản lực giúp ngài bẻ lái cực gắt chỉ trong tấc gang trước thân cây cổ thụ!". Bố cục: Bộ lông đuôi sọc đen trắng của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực bẻ góc như cánh lái phản lực tránh sát thân cây cổ thụ.
```
</details>

<details><summary>L23</summary>

```text
HÌNH L23 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không phải ngẫu nhiên mà các chuyên gia hàng không sinh học nhận xét Phi Cơ Săn Khỉ hy sinh khả năng lượn đường trường trên đồng cỏ để đổi lấy danh hiệu vô địch đánh cận chiến trong rừng rậm nhiệt đới! Mặt khác, nhờ cấu trúc xương rỗng nhẹ bền chắc điển hình của loài chim kết hợp khối cơ ngực khổng lồ, tỷ lệ lực đẩy trên trọng lượng của cỗ máy 9kg này vượt xa hầu hết mọi đối thủ trên không!". Bố cục: Chia đôi: đồng cỏ lượn thẳng bị gạch dấu X, tán rừng rậm đánh dấu tích xanh dành cho chiến đấu cơ chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực.
```
</details>

<details><summary>L24</summary>

```text
HÌNH L24 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bây giờ mời cả xưởng soi kính lúp thẳng vào phần mũi máy bay — bộ phận tưởng chỉ để trang trí cho oai hóa ra lại là radar thế giới tự nhiên bí mật của Phi Cơ Săn Khỉ!". Bố cục: Kính lúp kỹ thuật soi thẳng lên phần đầu của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực phát tín hiệu radar bí mật giữa nền trắng xưởng thiết kế.
```
</details>

<details><summary>L25</summary>

```text
HÌNH L25 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khi quan sát kỹ khuôn mặt ngài ở góc chính diện, bạn có thấy hai vòng lông xòe tròn xung quanh má có thể cụp mở tùy ý giống hệt khuôn mặt của loài cú mèo ban đêm không?". Bố cục: Cận cảnh chính diện khuôn mặt chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực: hai vòng lông má xòe tròn đều đặn có thể cụp mở giống hệt chiếc đĩa mặt loài cú mèo.
```
</details>

<details><summary>L26</summary>

```text
HÌNH L26 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Đó thực chất là một CHIẾC CHẢO ĂNG-TEN PHẢN XẠ ÂM THANH sinh học! Bất cứ tiếng sột soạt cực nhỏ nào của một chú con lười chậm chạp đang trở mình hay chú khỉ nhện bước nhẹ sau tầng lá rậm đều được đĩa lông kia gom tụ thẳng vào hai lỗ tai siêu thính!". Bố cục: Sơ đồ sóng âm thanh vẽ vòng cung từ tiếng sột soạt lá cây hội tụ thẳng vào chảo ăng-ten mặt lông dẫn tới hai lỗ tai chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực.
```
</details>

<details><summary>L27</summary>

```text
HÌNH L27 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Kết hợp cùng đôi mắt sắc nét gấp nhiều lần mắt người, Phi Cơ Săn Khỉ có thể đậu im phăng phắc suốt nhiều giờ trên nhánh cây cao rình nghe tiếng động, trước khi tung cú bổ nhào lặng im không 1 tiếng rít gió!". Bố cục: chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực đậu im như tượng đồng trên cành cao chờ đợi trước khi tung cú bổ nhào lặng thinh không tạo tiếng rít gió.
```
</details>

<details><summary>L28</summary>

```text
HÌNH L28 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chưa kể chiếc mào lông dựng ngược trên đỉnh đầu còn giúp ngài giao tiếp tâm trạng với đồng loại — cụp xuống khi lén lút rình mồi và dựng xòe rực rỡ mỗi khi cảnh báo đối thủ xâm phạm không phận!". Bố cục: Cận cảnh mào lông đỉnh đầu của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực dựng xòe rực rỡ biểu cảm cảnh giới lãnh thổ đối lập với trạng thái cụp gọn khi rình mồi.
```
</details>

<details><summary>L29</summary>

```text
HÌNH L29 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Trong hồ sơ săn mồi thực địa tại Amazon và Panama, món khoái khẩu chiếm phần lớn thực đơn của Phi Cơ Săn Khỉ chính là những chú lười ba ngón, lười hai ngón, khỉ hú và cả nhím cây đầy gai nhọn!". Bố cục: Bảng thực đơn Amazon của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực: hình minh họa chú lười ba ngón, khỉ nhện đuôi dài và chú nhím cây đầy gai.
```
</details>

<details><summary>L30</summary>

```text
HÌNH L30 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thú vị hơn nữa, đôi mắt của Phi Cơ Săn Khỉ không quá khổng lồ như đại bàng săn đồng cỏ mà vừa vặn cân bằng hoàn hảo với hệ thống thính giác — chứng minh nó săn mồi dựa vào cặp bài trùng mắt tinh kết hợp tai radar cực nhạy dưới tán lá tối mờ!". Bố cục: Cặp bài trùng radar âm thanh tai thính và mắt sắc nét hoạt động song song dưới tầng tán lá rừng rậm.
```
</details>

<details><summary>L31</summary>

```text
HÌNH L31 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Những chú con lười chậm chạp vốn nổi tiếng tàng hình nhờ lớp rêu xanh mọc trên bộ lông lưng cứ tưởng thoát nạn... nào ngờ chỉ một tiếng gãy cành khô rất khẽ cũng bị chảo ăng-ten trên mặt Phi Cơ Săn Khỉ bắt gọn tọa độ! Nhờ săn đều đặn những loài ăn lá cỡ trung bình như khỉ hú hay lười cây, Phi Cơ Săn Khỉ đóng vai trò bác sĩ cân bằng giúp hàng ngàn cây rừng Amazon phát triển xanh tươi không bị ăn trụi! Hơn thế nữa, khả năng nhìn xuyên kẽ lá ngược sáng trong rừng mưa nhiệt đới giúp ngài phát hiện từng cử động nhỏ nhất của đàn khỉ từ khoảng cách hơn 200 mét trước khi bắt đầu lướt cánh!". Bố cục: Chú con lười mặc áo rêu xanh cố nấp sau cành cây nhưng làm gãy cành khô bị chảo ăng-ten chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực tóm tọa độ.
```
</details>

<details><summary>L32</summary>

```text
HÌNH L32 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Này kỹ sư ơi, mạnh mẽ vô địch bầu trời Amazon như thế chắc đẻ nhiều con đàn cháu đống đầy rừng luôn hả cháu?". Bố cục: BÊN TRÁI là cụ già kiểm lâm Amazon râu trắng đeo kính tròn chỉ lên ngọn cây Kapok cao chỉ tay lên ngọn cây Kapok cao ngất trời; BÊN PHẢI biểu tượng gia đình chim nhỏ đang đếm lịch năm. KHÔNG có chú đại bàng Harpy đeo kính phi công trong cảnh này.
```
</details>

<details><summary>L33</summary>

```text
HÌNH L33 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Dạ hoàn toàn ngược lại cụ ơi — đây chính là điểm yếu duy nhất trong bảng thiết kế của Phi Cơ Săn Khỉ! Để chế tạo nên một pháo đài sống dài hạn như vậy, cặp bố mẹ đầu tư thời gian cực kỳ khủng khiếp cho mỗi thế hệ kế thừa!". Bố cục: Phòng kỹ thuật hiện thẻ báo bảo trì đặc biệt của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực: cần đầu tư nguồn lực khổng lồ để hoàn thiện một phi công trẻ.
```
</details>

<details><summary>L34</summary>

```text
HÌNH L34 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Thay vì đẻ hàng chục trứng mỗi mùa, đôi vợ chồng Phi Cơ Săn Khỉ thường chỉ chọn đúng những cây gỗ Kapok cao chót vót vượt tán rừng xây chiếc tổ rộng tới 2m bằng hàng trăm cành khô!". Bố cục: Cảnh chiếc tổ rộng 2m dệt bằng hàng trăm cành khô đặt chót vót trên ngọn cây Kapok cổ thụ cao vượt tán rừng Amazon.
```
</details>

<details><summary>L35</summary>

```text
HÌNH L35 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Dù có khi đẻ hai quả trứng nhưng phần lớn cặp bố mẹ chỉ tập trung toàn lực nuôi dưỡng DUY NHẤT MỘT CHÚ CHIM NON mỗi chu kỳ 2-3 năm!". Bố cục: Tổ ấm của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực mẹ ân cần che chở DUY NHẤT 1 chú chim non bông xù trắng cùng tờ lịch chu kỳ 2-3 năm.
```
</details>

<details><summary>L36</summary>

```text
HÌNH L36 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Ngay cả khi chú phi công nhí đã đủ lông đủ cánh tập bay khỏi tổ, bố mẹ vẫn tiếp tục mang khỉ và lười về tiếp tế nuôi ăn thêm suốt mười đến 12 tháng trời nữa cho tới khi con non thành thạo kỹ năng không chiến!". Bố cục: Chú phi công nhí đã mọc đủ lông bay vẫn được chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực bố mẹ mớm thức ăn suốt 10-12 tháng tập bay qua các tán cây.
```
</details>

<details><summary>L37</summary>

```text
HÌNH L37 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Chính vì chu kỳ sinh sản chậm rãi đó mà nạn chặt phá những cây đại thụ Amazon đang đẩy Phi Cơ Săn Khỉ vào tình trạng báo động đỏ — mất một cái cây tổ cổ thụ đồng nghĩa mất luôn cả bệ phóng của nhiều thế hệ!". Bố cục: Thông điệp bảo tồn cây cổ thụ Amazon: bảo vệ cây Kapok vững chãi giúp gia đình chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực giữ trọn bệ phóng cho thế hệ mai sau.
```
</details>

<details><summary>L38</summary>

```text
HÌNH L38 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Không dừng lại ở kích thước tổ rộng 2m, đôi vợ chồng Phi Cơ Săn Khỉ còn thể hiện độ chung thủy đáng ngưỡng mộ khi gắn bó nhiều năm liền và tái sử dụng đúng chiếc tổ cổ thụ đó qua hàng thập kỷ bằng cách bồi thêm cành tươi có mùi thơm chống ký sinh trùng!". Bố cục: chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực bố mẹ cùng tha những nhành lá tươi có mùi thơm đặt lên chiếc tổ cổ thụ chung thủy qua hàng thập kỷ.
```
</details>

<details><summary>L39</summary>

```text
HÌNH L39 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Hiện nay nhiều nhóm bảo tồn tại Brazil và Panama đang gắn camera năng lượng mặt trời và thiết bị GPS nhẹ lên chim non để lập bản đồ bảo vệ từng cụm cây cổ thụ tổ ấm cho gia đình Phi Cơ Săn Khỉ! May mắn thay, ở những khu vực người dân địa phương tham gia du lịch sinh thái ngắm chim thay vì săn bắn trộm, số lượng tổ thành công đã bắt đầu nhích tăng trở lại một cách đáng khích lệ! Nhờ kích thước hùng vĩ và vai trò sinh thái không thể thay thế, Phi Cơ Săn Khỉ còn được tôn vinh làm quốc điểu biểu tượng kiêu hãnh trên quốc huy đất nước Panama!". Bố cục: Các nhà khoa học gắn chíp GPS nhẹ và đặt máy quay năng lượng mặt trời bảo vệ cây tổ của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực ở Amazon.
```
</details>

<details><summary>L40</summary>

```text
HÌNH L40 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Khép lại bản vẽ kỹ thuật Tập 58, Phi Cơ Săn Khỉ Đại Bàng Harpy thực sự là kiệt tác hàng không sinh học: vuốt dài 13cm ngang gấu xám, lực bóp 530 PSI, đôi cánh tiêm kích 2m luồn lách 80km/h và chiếc chảo radar trên khuôn mặt!". Bố cục: Tổng kết bản vẽ kỹ thuật hoàn mỹ của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực tỏa hào quang giữa bốn huy hiệu: vuốt 13cm, lực 530 PSI, cánh 80km/h và chảo radar.
```
</details>

<details><summary>L41</summary>

```text
HÌNH L41 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Theo bạn, nếu giữ được đầy đủ những tán rừng cổ thụ nguyên sinh, liệu Phi Cơ Săn Khỉ có đủ sức đối đầu trực diện 1 con đại bàng đầu trắng trên sân nhà tán rừng rậm hay không? Bình luận phân tích của bạn nhé!". Bố cục: Đấu trường giả tưởng trong tán rừng rậm Amazon giữa chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực và đại bàng đầu trắng cùng dấu hỏi bình luận lơ lửng.
```
</details>

<details><summary>L42</summary>

```text
HÌNH L42 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "KHOAN ĐÃ! Búa thẩm phán vừa gõ vang khắp phòng xử án thiên nhiên Tập 59 để triệu tập một BỊ CÁO CỰC KỲ SẶC SỠ vừa bị cả thế giới hiểu lầm suốt hàng trăm năm qua!". Bố cục: Cảnh teaser Tập 59 cực kỳ bí ẩn: giữa bục vành móng ngựa tòa án hiện lên BÓNG ĐEN sặc sỡ có đôi mắt lồi như tháp pháo xoay và đuôi cuộn tròn trên cành cây kèm dấu hỏi chấm vàng. KHÔNG có chú đại bàng Harpy đeo kính phi công trong cảnh này.
```
</details>

<details><summary>L43</summary>

```text
HÌNH L43 (16:9 ngang, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo). Lời thoại: "Bị cáo bí ẩn này nổi tiếng với đôi mắt tháp pháo xoay 360° độc lập và chiếc lưỡi lò xo bắn nhanh trong 1/100 giây... nhưng nghiên cứu năm 2015 vừa minh oan: nó KHÔNG hề đổi màu da để ngụy trang, mà dùng các tinh thể na-nô dưới da để 'tâm sự' và chỉnh nhiệt độ cơ thể! Bạn đoán xem bị cáo Tập 59 là loài nào? Ghi ngay đáp án vào bình luận nhé!". Bố cục: Cảnh teaser Tập 59: BÓNG ĐEN phóng chiếc lưỡi lò xo siêu dài trong 1/100 giây và dưới lớp da hiện các chấm tinh thể nano đổi màu nói chuyện kèm dấu hỏi lớn. KHÔNG có chú đại bàng Harpy đeo kính phi công trong cảnh này.
```
</details>

<details><summary>S01</summary>

```text
HÌNH S01 (DỌC 9:16, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Có một loài chim sở hữu đôi móng vuốt dài tới 13cm — to bằng cả móng vuốt gấu xám Bắc Mỹ —". Bố cục: Cận cảnh đôi móng vuốt sau dài tới 13cm của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực đo kẹp cạnh chân gấu xám Bắc Mỹ khiến ai nấy kinh ngạc.
```
</details>

<details><summary>S02</summary>

```text
HÌNH S02 (DỌC 9:16, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "và nó dùng cặp vuốt đó để nhấc bổng khỉ và con lười ngay trên ngọn cây!". Bố cục: chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực xòe đôi vuốt thép giơ lên trên ngọn cây cao nơi chú khỉ và con lười đang bám cành lo lắng.
```
</details>

<details><summary>S03</summary>

```text
HÌNH S03 (DỌC 9:16, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Quái kiệt bầu trời này chính là Đại Bàng Harpy nặng tới 9kg ở rừng rậm Amazon!". Bố cục: chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực chim cái nặng 9kg đeo kính phi công oai vệ sải cánh trên bản vẽ kỹ thuật tán rừng rậm Amazon.
```
</details>

<details><summary>S04</summary>

```text
HÌNH S04 (DỌC 9:16, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Lực bóp từ cặp chân khổng lồ của nó đạt 530 PSI, đủ sức bẻ gãy xương sống con mồi chỉ trong tích tắc kèm khóa bánh cóc giữ chặt con mồi". Bố cục: Máy đo áp lực chớp sáng chỉ số 530 PSI với khóa bánh cóc gân chân bóp nát xương con mồi.
```
</details>

<details><summary>S05</summary>

```text
HÌNH S05 (DỌC 9:16, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "bay xuyên rừng!". Bố cục: chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực kẹp gọn con mồi dưới càng khóa tự động bay lướt êm ru qua ngọn cây cao Amazon.
```
</details>

<details><summary>S06</summary>

```text
HÌNH S06 (DỌC 9:16, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Đặc biệt, đôi cánh sải 2m bản rộng giúp nó luồn lách như tiêm kích ở vận tốc 80km/h giữa thân cây rậm rạp,". Bố cục: chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực lạng lách slalom cực nhanh ở tốc độ 80km/h với đôi cánh 2m bản rộng giữa các thân cây chằng chịt.
```
</details>

<details><summary>S07</summary>

```text
HÌNH S07 (DỌC 9:16, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "cùng vòng lông mặt hoạt động hệt chảo ăng-ten nghe tiếng khỉ ăn lá từ xa!". Bố cục: Sơ đồ khuôn mặt đĩa lông của chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực thu sóng âm thanh như chảo ăng-ten định vị tiếng động giữa tán lá.
```
</details>

<details><summary>S08</summary>

```text
HÌNH S08 (DỌC 9:16, phong cách Thiết Kế Hàng Không Sinh Học Tán Rừng Amazon (Bio-Aviation Blueprint) và nhân vật chú đại bàng Harpy hoạt hình đeo kính phi công đồng thau; nền trắng tinh hoàn toàn, KHÔNG chữ, không số, không logo; chủ thể to rõ chiếm phần giữa khung dọc). Lời thoại: "Đúng là phi cơ săn mồi đỉnh cao của tán rừng Amazon!". Bố cục: chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực giơ ngón cánh chào đầy tự hào trên bản thiết kế chiến đấu cơ hoàn chỉnh, khép lại câu chuyện.
```
</details>

<details><summary>_first_long</summary>

```text
Tạo hình ảnh (cảnh 1/43 của video YouTube về Đại Bàng Harpy). QUY CHUẨN CHUNG cho mọi cảnh tôi sẽ gửi: tỉ lệ NGANG 16:9; phong cách Xưởng Kỹ Thuật Hàng Không Sinh Học & Thiết Kế Vũ Khí Tán Rừng Amazon (Rainforest Bio-Aviation Blueprint & Tactical Wing Ink): nét vẽ kỹ thuật sắc nét phối vàng đất đồng thau, xanh lục tán rừng nhiệt đới Amazon, sơ đồ khí động học cánh và bản vẽ cắt lớp khớp khóa vuốt; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực. Nhân vật phụ cố định: cô trợ lý kỹ sư hàng không sinh học đội mũ bảo hộ cầm thước kẹp đồng thau; chú nhân vật hoạt hình ngơ ngác cầm mô hình cánh máy bay gãi đầu hỏi; cụ già kiểm lâm Amazon râu trắng đeo kính tròn chỉ lên ngọn cây Kapok cao. 
```
</details>

<details><summary>_first_shorts</summary>

```text
Tạo hình ảnh (cảnh 1/8 của video YouTube Shorts về Đại Bàng Harpy). QUY CHUẨN CHUNG cho mọi cảnh: tỉ lệ DỌC 9:16; phong cách Xưởng Kỹ Thuật Hàng Không Sinh Học & Thiết Kế Vũ Khí Tán Rừng Amazon (Rainforest Bio-Aviation Blueprint & Tactical Wing Ink): nét vẽ kỹ thuật sắc nét phối vàng đất đồng thau, xanh lục tán rừng nhiệt đới Amazon, sơ đồ khí động học cánh và bản vẽ cắt lớp khớp khóa vuốt; NỀN TRẮNG TINH hoàn toàn, không khung viền, KHÔNG chữ, không số, không logo; chủ thể nằm gọn trong khung, chừa lề trắng. NHÂN VẬT CHÍNH cố định: chú đại bàng Harpy hoạt hình oai vệ màu xám trắng đen với chùm mào lông vương miện dựng đứng, đeo kính phi công đồng thau trên trán và tấm thẻ thông số kỹ thuật cánh cài ở áo giáp ngực. Nhân vật phụ: cô trợ lý kỹ sư hàng không sinh học đội mũ bảo hộ cầm thước kẹp đồng thau; chú nhân vật hoạt hình ngơ ngác cầm mô hình cánh máy bay gãi đầu hỏi; cụ già kiểm lâm Amazon râu trắng đeo kính tròn chỉ lên ngọn cây Kapok cao. 
```
</details>

## 7. SEO

- **title:** Đại Bàng Harpy: Móng Vuốt To Hơn Gấu Xám Chuyên Bắt Khỉ?! | Tập 58
- **hook_paragraph:** Khám phá bản vẽ kỹ thuật sinh học của Đại Bàng Harpy tại rừng Amazon: nặng tới 9kg, cặp móng vuốt sau dài 13cm to ngang móng gấu xám Bắc Mỹ tạo lực siết 530 PSI kèm khóa bánh cóc bẻ xương, sải cánh 2m luồn lách 80km/h giữa thân cây và khuôn mặt chảo radar bắt trọn tiếng động của khỉ & con lười!
- **question:** Theo bạn, Đại Bàng Harpy có đủ sức thắng thế nếu đối đầu trực diện trong tán rừng rậm với đại bàng đầu trắng hoặc báo đốm không? Và bạn đoán bị cáo đổi màu Tập 59 KHÔNG đổi màu để ngụy trang là loài nào?
- **next_teaser:** Tập 59: Phiên tòa minh oan lời đồn trăm năm — sinh vật mắt xoay 360° lưỡi bắn 1/100 giây KHÔNG đổi màu để ngụy trang mà để 'tâm sự' bằng tinh thể nano!
- **shorts_title:** Móng vuốt dài bằng GẤU XÁM — dùng để bắt khỉ trên ngọn cây?! 🦅⚡ #độngvật #đạibàng
- **shorts_desc:** Đại Bàng Harpy sở hữu móng vuốt sau dài 13cm to ngang gấu xám Bắc Mỹ, lực siết 530 PSI bẻ xương và đĩa lông mặt như chảo radar bắt khỉ và lười trên tán rừng Amazon!
- **bullets:** Kích thước ngược: con cái nặng tới 9kg gấp đôi con đực (4-5kg) để nhấc mồi nặng · Móng vuốt sau dài 13cm bằng móng gấu xám + lực bóp 530 PSI với khóa bánh cóc tự động · Khí động học tán rừng: sải cánh 2m bản rộng ngoặt góc siêu hẹp ở 80km/h · Đĩa lông mặt phản xạ âm thanh như ăng-ten + chu kỳ nuôi 1 chim non mỗi 2-3 năm
- **tags:** đại bàng harpy, dai bang harpy, đại bàng lớn nhất thế giới, chim săn mồi amazon, đại bàng săn khỉ, vẽ chuyện hoang dã, thế giới động vật, khoa học động vật, tập 58

## 8. Lệnh tái tạo tập này (theo thứ tự)

```bash
python src/episode/pipeline.py check  projects/tap-58-dai-bang-harpy
python src/episode/pipeline.py tts    projects/tap-58-dai-bang-harpy     # chạy nền; part đã có trong audio/vs/ được giữ
python src/episode/pipeline.py align  projects/tap-58-dai-bang-harpy     # match >= 0.9 mỗi chương
python src/episode/pipeline.py spec   projects/tap-58-dai-bang-harpy     # phải in 'spec OK'
python scripts/audit_beats.py projects/tap-58-dai-bang-harpy              # Image reuse: {} ; mọi hold 3-15s
python src/episode/pipeline.py render projects/tap-58-dai-bang-harpy --force
python scripts/beat_sheet.py projects/tap-58-dai-bang-harpy               # xem renders/beat_audit/sceneXX.jpg
python scripts/hum_probe.py projects/tap-58-dai-bang-harpy/audio/shorts.wav projects/tap-58-dai-bang-harpy/renders/tap-58-dai-bang-harpy_shorts.mp4
python src/episode/pipeline.py qa     projects/tap-58-dai-bang-harpy
python src/episode/pipeline.py seo    projects/tap-58-dai-bang-harpy
python src/episode/episode_doc.py     projects/tap-58-dai-bang-harpy
```
