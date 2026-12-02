import re
from pathlib import Path

content_dir = Path("projects/mega-05-phong-cap-cuu-tao-hoa/content")

def lint_check(text, scene_name):
    for i, line in enumerate(text.splitlines(), 1):
        if "::" in line:
            parts = line.split("::")
            if len(parts) > 2:
                raise ValueError(f"{scene_name}:{i} has more than one '::': '{line}'")
            vo = parts[0].strip()
            digits = re.findall(r"\d", vo)
            if digits:
                raise ValueError(f"{scene_name}:{i} has digits in voiceover: '{vo}'")
            if "không một" in vo.lower():
                raise ValueError(f"{scene_name}:{i} has 'không một' in voiceover: '{vo}'")
            if "một không" in vo.lower():
                raise ValueError(f"{scene_name}:{i} has 'một không' in voiceover: '{vo}'")
            if "rưỡi không" in vo.lower():
                raise ValueError(f"{scene_name}:{i} has 'rưỡi không' in voiceover: '{vo}'")
    cur_mood = "init"
    part_chars = 0
    parts = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"): continue
        if line.startswith("@"):
            if part_chars > 0:
                parts.append((cur_mood, part_chars))
            cur_mood = line[1:].strip()
            part_chars = 0
            continue
        vo = line.split("::")[0].strip()
        vo_clean = re.sub(r"\[.*?\]", "", vo).strip()
        part_chars += len(vo_clean)
    if part_chars > 0:
        parts.append((cur_mood, part_chars))
    for m, c in parts:
        if c > 1200:
            raise ValueError(f"{scene_name} part '@ {m}' is too long: {c} chars > 1200")
    total_len = sum(c for _, c in parts)
    return total_len, parts

s01 = """# scene01 | CA TRỰC ĐÊM | PHÒNG CẤP CỨU TẠO HÓA | Khởi Đầu Ca Trực: Bão đêm và mười ca bệnh | MƯỜI BỆNH NHÂN DỊ THƯỜNG NHẬP VIỆN | mood=nghiem_trang_gia
@ nghiem_trang_gia
Mười hai giờ đêm. Cơn bão giông nhiệt đới cấp mười hai đang gào thét dữ dội ngoài khung cửa kính phòng cấp cứu. :: Bầu trời đêm đen kịt vần vũ mây bão, tia sét ngoằn ngoèo xé toạc màn đêm chiếu rọi tòa nhà bệnh viện cổ kính phong cách retro thập niên 1950; {NO_HERO}.
Những vệt sét trắng xóa liên tục xé toạc bầu trời, rọi sáng tấm biển đồng cổ kính treo trước cổng lớn: Phòng Cấp Cứu Tạo Hóa. :: Tấm biển đồng thau cổ điển khắc chìm dòng chữ PHÒNG CẤP CỨU TẠO HÓA phát sáng dưới ánh chớp bão đêm; {NO_HERO}.
Tôi là Bác Sĩ Trưởng Khoa, người đã cầm dao mổ và ống nghe suốt ba mươi năm qua giữa những ca bệnh nghẹt thở nhất của tự nhiên. :: {DOCTOR} đứng bên cửa sổ phòng làm việc, tay cầm tách cà phê đen nóng bốc khói nghi ngút, ánh mắt trầm tư nhìn ra màn mưa bão trắng xóa.
Nhưng linh cảm nghề nghiệp mách bảo tôi rằng, đêm nay sẽ là ca trực điên rồ và kỳ quặc nhất trong toàn bộ sự nghiệp y khoa của mình. :: {DOCTOR} nhấp một ngụm cà phê đắng, quay lại nhìn chiếc đồng hồ quả lắc bằng đồng đang gõ nhịp tích tắc trên tường.
Chiếc bàn làm việc bằng gỗ sồi của tôi chất đầy những xấp bệnh án ngả vàng, cùng chiếc ống nghe bằng đồng thau sáng bóng. :: Bàn làm việc ngổn ngang hồ sơ bệnh án cổ điển, kính lúp y khoa, ống nghe bằng đồng và ngọn đèn bàn chụp xanh phong cách retro; {NO_HERO}.
Một ca trực đêm chuẩn mực đòi hỏi tinh thần thép, đôi bàn tay không bao giờ run rẩy và một lượng caffeine đủ để vận hành một đầu máy xe lửa! :: {DOCTOR} với tay rót thêm một tách cà phê đen sánh mịn từ chiếc bình thủy tinh cổ điển bốc khói nghi ngút.
@cast co_tro_ly
Bác sĩ trưởng khoa ơi! Nguy to rồi bác sĩ ơi! Toàn bộ chuông báo động ở mười phòng khám chuyên khoa đang reo inh ỏi cùng một lúc kìa! :: {NURSE} hớt hải đẩy tung cánh cửa gỗ đôi chạy vào phòng, hai tai thỏ dài rung lên bần bật, tay ôm xấp hồ sơ dày cộp.
Hệ thống đường dây nóng khẩn cấp của bệnh viện vừa bị nghẽn mạch hoàn toàn vì hàng loạt cuộc gọi cấp cứu dồn dập từ khắp các châu lục! :: {NURSE} chỉ tay về phía bảng tổng đài điện thoại cổ điển sau lưng đang nhấp nháy đèn đỏ liên hồi kèm chuông reo dồn dập; {NO_HERO}.
Mười bệnh nhân quái đản nhất hành tinh đang cùng lúc đổ bộ vào sảnh cấp cứu của chúng ta trên đủ mọi loại phương tiện vận chuyển! :: {NURSE} run rẩy giơ xấp giấy bệnh án có dán mười bức ảnh sinh vật kỳ dị ra trước mặt bác sĩ trưởng khoa; {NO_HERO}.
@ don_dap
Bình tĩnh nào cô y tá! Quy tắc số một của phòng cấp cứu: Càng hoảng loạn thì càng phải pha một tách cà phê thật đậm và kiểm tra lại danh sách bệnh nhân! :: {DOCTOR} đặt tách cà phê xuống đĩa sứ, kéo chiếc kính lão đồi mồi xuống sống mũi rồi đón lấy tập hồ sơ từ tay y tá.
Để tôi đọc to danh sách phân loại bệnh nhân đêm nay cho toàn thể kíp trực cùng nghe xem tạo hóa vừa gửi tới những ca hóc búa nào! :: {DOCTOR} lật giở từng trang hồ sơ bệnh án kẹp trên chiếc {BOARD}, ánh mắt sáng lên vẻ thích thú và tò mò cao độ.
Ca số một: Một anh chàng Khỉ Đột Lưng Bạc nặng hai trăm cân, sở hữu cú đấm ngàn cân nhưng đang nằm ôm bụng khóc thét vì ứ đọng khí gas! :: {GORILLA} nằm co ro trên giường bệnh dã chiến, hai tay ôm chiếc bụng tròn ủng căng phồng vẻ mặt mếu máo tội nghiệp; {NO_HERO}.
Ca số hai: Một chú Nhện Lặn Chuông tí hon đang cố tình nhảy ra khỏi mặt nạ thở oxy nhi khoa để lao đầu xuống chậu nước! :: {SPIDER} tám chân thoăn thoắt bò trốn khỏi chiếc mặt nạ dưỡng khí mini, nhảy ùm vào bình nước thủy tinh; {NO_HERO}.
Ca số ba: Một vận động viên bơi lội có tên Cá Thòi Lòi kiên quyết không chịu nằm yên trong bồn nước mà cứ đòi leo lên bàn khám để chống đẩy! :: {MUDSKIPPER} dùng hai vây ngực cơ bắp chống thẳng đứng trên mặt bàn khám, đôi mắt lồi đảo tròn tinh nghịch; {NO_HERO}.
Ca số bốn: Một nữ phẫu thuật viên tí hon mang tên Ong Bắp Cày Ngọc đang dẫn giải một con gián khổng lồ đi vào phòng mổ thần kinh như dắt thú cưng! :: {WASP} màu xanh ngọc bích óng ánh đang dùng râu kéo lê một chú gián to lớn ngoan ngoãn bước từng bước vô hồn; {NO_HERO}.
@ hao_hung
Ca số năm: Một khối thịt khổng lồ nặng hai tấn mang tên Cá Mặt Trăng vừa làm sập gãy hoàn toàn chiếc bàn nâng thủy lực của đội vận chuyển! :: {MOLA} tròn xoe như chiếc bánh kếp khổng lồ nằm bẹp trên sàn sảnh đón tiếp, đôi mắt tròn xoe ngơ ngác chớp chớp; {NO_HERO}.
Ca số sáu: Một chàng Vẹt Kakapo béo tròn bốn cân rưỡi chẳng hề biết bay, vừa rơi từ trên cây cao xuống đất vì tưởng mình là đại bàng! :: {KAKAPO} lông xanh rêu béo múp míp đang ngồi xoa chiếc mông tròn xoe giữa đống lông vũ rụng tơi bời; {NO_HERO}.
Ca số bảy: Một chú Lợn Hươu Babirusa với bốn chiếc răng nanh cong vút dị thường đang có nguy cơ tự đâm thủng hộp sọ của chính mình! :: {BABIRUSA} với cặp nanh trên mọc ngược xuyên qua sống mũi uốn cong sát trán, vẻ mặt đầy bối rối lo âu; {NO_HERO}.
Ca số tám: Một quý cô Hươu Cao Cổ cao năm mét đang choáng váng ngất xỉu với chỉ số huyết áp tâm thu vọt lên ngưỡng gần ba trăm mi-li-mét thủy ngân! :: {GIRAFFE} gục chiếc cổ dài hai mét lên thành quầy tiếp nhận bệnh nhân, mắt hoa lên nhìn những vòng tròn xoay tít; {NO_HERO}.
Ca số chín: Một chú Nhím Lông Nhọn Bắc Mỹ vừa ngã từ cây thông xuống đất và tự cắm hàng trăm chiếc gai sắc nhọn vào đùi của chính mình! :: {PORCUPINE} xù lông gai lởm chởm, một bên chân ngắn cũn cắm đầy những mảnh gai gãy nhăn nhó gãi đầu; {NO_HERO}.
Và ca số mười: Một pho tượng đá sống mang tên Cò Mỏ Giày đứng bất động năm tiếng đồng hồ không thèm chớp mắt giữa sảnh chờ! :: {SHOEBILL} đứng sừng sững như tượng đá xám giữa sảnh bệnh viện, chiếc mỏ guốc khổng lồ chúc xuống góc bốn mươi lăm độ đầy ma mị; {NO_HERO}.
@ bi_hai
[laughter] Trời đất ơi! Nhìn vào bảng tiếp nhận này thì đây không phải là một bệnh viện thông thường nữa, mà là một viện bảo tàng giải phẫu học kỳ dị nhất vũ trụ! :: {DOCTOR} bật cười thành tiếng, lắc đầu thán phục trước danh sách bệnh nhân vô tiền khoáng hậu đang hiện diện trước mắt.
Bác sĩ trưởng khoa đã từng thấy ca trực nào mà toàn bộ sách giáo khoa giải phẫu kinh điển đều phải xé bỏ viết lại từ đầu như đêm nay chưa? :: {NURSE} đưa tay lên trán thở dài thườn thượt, gương mặt thỏ trắng lộ rõ vẻ mệt mỏi nhưng cũng đầy hồi hộp chờ đợi; {NO_HERO}.
Chưa từng có một tiền lệ nào tương tự trong suốt ba thập kỷ làm nghề y của tôi cả cô y tá thân mến ạ! :: {DOCTOR} mỉm cười đôn hậu, bước tới tủ thuốc lấy ra chiếc áo choàng phẫu thuật màu xanh ngọc bích quen thuộc.
Mỗi sinh vật đang nằm ngoài kia là một bài toán hóc búa, một nghịch lý cơ thể học thách thức mọi định luật sinh học mà con người từng biết đến! :: {DOCTOR} khoác chiếc áo blouse trắng tinh tươm, đeo găng tay cao su vô trùng và chỉnh lại chiếc ống nghe trên cổ.
@ don_dap
Rầm! Rầm! Rầm! Tiếng đập cửa kính sảnh đón tiếp dồn dập vang lên át cả tiếng sấm rền ngoài trời! :: Cánh cửa kính lớn rung bần bật dưới áp lực xô đẩy từ bên ngoài, bóng đen đồ sộ của các loài vật in dài trên nền sàn gạch hoa cương; {NO_HERO}.
Đoàn xe cứu thương chuyên dụng nối đuôi nhau rọi đèn pha vàng rực vào sảnh bệnh viện, còi hụ vang rền xé toạc màn đêm u tối! :: Dãy xe cứu thương cổ điển bật đèn chớp xoay tròn màu đỏ rực, tiếng còi hụ khẩn cấp inh ỏi ngoài sân bệnh viện; {NO_HERO}.
Các nhân viên điều dưỡng đang hối hả đẩy những chiếc cáng cứu thương quá khổ vào bên trong hành lang lát gạch men sáng loáng! :: Hàng chục nhân viên y tế hối hả chạy dọc hành lang đẩy các cáng cứu hộ chuyên dụng có gắn bình dưỡng khí và máy đo nhịp tim; {NO_HERO}.
Mùi cồn sát trùng hòa lẫn với mùi ẩm ướt của bùn lầy, mùi tinh dầu thông và hơi muối biển mặn mòi tràn ngập bầu không khí! :: Khung cảnh nhộn nhịp khẩn trương của sảnh cấp cứu với làn khói thuốc sát trùng mờ ảo và ánh đèn neon rực rỡ; {NO_HERO}.
@ bi_hai
Mọi người chú ý giữ trật tự! Xin mời các bệnh nhân không chen lấn xô đẩy tại quầy tiếp đón khẩn cấp! :: {DOCTOR} bước ra sảnh lớn, cất giọng vang ấm dõng dạc trấn an toàn bộ đám đông đang nhốn nháo ngoài sảnh.
Anh khỉ đột xin vui lòng không dựa lưng vào vách kính tủ thuốc kẻo vỡ kính! Và chú nhím lông nhọn làm ơn giữ khoảng cách an toàn với dép xốp của các cô y tá! [laughter] :: {GORILLA} ngượng ngùng né người khỏi tủ thuốc, chú {PORCUPINE} chớp mắt ngơ ngác lùi lại phía sau hàng ghế chờ.
Toàn thể đội ngũ y bác sĩ nội trú mau chóng vào vị trí trực chiến! Chuẩn bị máy chụp X-quang, máy siêu âm và các bộ dụng cụ vi phẫu ngay lập tức! :: Các bác sĩ trẻ trong trang phục y tế hối hả mở các tủ đồ nghề kim loại sáng loáng, chuẩn bị sẵn sàng cho ca trực đêm; {NO_HERO}.
Đêm nay chúng ta sẽ không chợp mắt dù chỉ một giây để giải mã toàn bộ mười kỳ quan cơ thể học này! :: {DOCTOR} nhìn quanh toàn thể đội ngũ y tế với ánh mắt kiên định và đầy nhiệt huyết của người thầy thuốc dày dạn kinh nghiệm.
@ nghiem_trang_gia
Bởi vì nguyên lý tối thượng tại Phòng Cấp Cứu Tạo Hóa của chúng ta luôn luôn là: :: {DOCTOR} chỉ tay lên dòng khẩu hiệu bằng chữ mạ vàng gắn trang trọng trên vòm cửa sảnh đón tiếp.
Không có sinh vật nào trên Trái Đất này sinh ra với một nét giải phẫu thừa thãi hay một cấu trúc sai lầm! :: Cận cảnh gương mặt thông thái và nghiêm nghị của {DOCTOR} toát lên niềm tin mãnh liệt vào sự hoàn mỹ của tự nhiên.
Những gì mắt thường nhìn vào tưởng như dị tật, bệnh hoạn hay ngớ ngẩn, thực chất lại là tuyệt tác đỉnh cao của hàng triệu năm chọn lọc tự nhiên khốc liệt! :: Bức tranh toàn cảnh hội tụ mười sinh vật kỳ dị dưới ánh sáng rực rỡ của đèn phòng mổ, mỗi loài mang một cấu trúc cơ thể phi thường; {NO_HERO}.
Và nhiệm vụ của người thầy thuốc đêm nay là lắng nghe câu chuyện sinh tồn kỳ diệu được khắc ghi sâu bên trong từng thớ cơ và mạch máu của chúng! :: {DOCTOR} mỉm cười đầy xúc động, nhẹ nhàng mở chiếc cặp da đựng dụng cụ y tế chuyên dụng.
@cast phat_thanh_vien
Thông báo khẩn cấp từ tổng đài bệnh viện: Bệnh nhân số một tại Khoa Cấp Cứu Tổng Hợp đang có dấu hiệu quá tải áp suất ổ bụng nghiêm trọng! Đề nghị Bác Sĩ Trưởng Khoa có mặt ngay lập tức! :: Chiếc loa phát thanh bằng kim loại gắn trên góc tường rung lên phát ra giọng thông báo khẩn thiết của nhân viên tổng đài trực ban; {NO_HERO}.
@ hao_hung
Được rồi! Đội ngũ y tế theo tôi bước vào phòng khám số một ngay! Cuộc chiến cứu hộ mười quái kiệt sinh học chính thức bắt đầu! :: {DOCTOR} cùng {NURSE} sải những bước chân dứt khoát hướng thẳng về phía cánh cửa phòng khám chuyên khoa đang mở rộng đón chờ."""

s02 = """# scene02 | KHOA CẤP CỨU | BỆNH NHÂN KHỈ ĐỘT LƯNG BẠC | Khoa Cấp Cứu: Bụng đầy khí gas | CÚ ĐẤM MỘT TẤN BA VÀ KHÍ GAS | mood=hao_hung
@ hao_hung
Bệnh nhân số một, mời vào bàn khám! Khỉ Đột Lưng Bạc, cân nặng hai trăm ki-lô-gam, cơ bắp cuồn cuộn như lực sĩ thể hình hạng nặng! :: {GORILLA} ngồi trên giường bệnh khám inox, cơ bắp cánh tay to như cột nhà nổi gân cuồn cuộn, nhưng hai tay lại ôm cái bụng phình to vẻ mặt mếu máo; {DOCTOR} đứng bên cạnh cầm ống nghe.
Tôi nhìn vào các chỉ số thể chất ghi trên phiếu tiếp nhận mà không khỏi trầm trồ trước sức mạnh phi thường của loài linh trưởng vĩ đại này. :: {DOCTOR} cầm bảng theo dõi chỉ số sinh tồn, ngước nhìn khối cơ bắp vai đồ sộ của chú khỉ đột đang ngồi co ro trên giường.
Theo các nghiên cứu cơ sinh học hiện đại, một cú đấm toàn lực của một con khỉ đột đực trưởng thành có lực tác động lên tới một ngàn ba trăm ki-lô-gam! :: Bức tranh giải phẫu cơ xương tay của khỉ đột với các bó cơ delta và cơ nhị đầu đồ sộ chịu lực va đập cực đại; {NO_HERO}.
Lực va chạm khủng khiếp đó thừa sức làm bẹp dúm phần đầu của một chiếc xe hơi bốn chỗ hoặc bẻ gãy một thân cây gỗ lim trong nháy mắt! :: Hình ảnh mô phỏng cú đấm uy lực của khỉ đột làm nứt toác tấm bia thử nghiệm lực cơ học trong phòng thí nghiệm; {NO_HERO}.
Xương khớp tay chân của khỉ đột dày gấp ba lần xương người, mật độ khoáng chất cao đến mức gần như miễn nhiễm với các chấn thương gãy xương thông thường. :: Bản chụp X-quang xương cẳng tay của khỉ đột sáng trắng cho thấy cấu trúc vỏ xương đặc quánh và các khớp nối vững chãi; {NO_HERO}.
Thế nhưng hiện tại, cỗ máy chiến đấu vô địch của những cánh rừng mưa nhiệt đới này lại đang nằm co quắp rên rỉ như một đứa trẻ con! :: {GORILLA} nằm nghiêng trên giường bệnh, ôm hai đầu gối vào ngực, miệng thở hắt ra từng hơi vẻ bất lực; {NO_HERO}.
Gương mặt nhăn nhó tội nghiệp của chú khỉ đột to lớn làm cô y tá vừa buồn cười vừa thương cảm vô cùng! :: Cận cảnh gương mặt nhiều nếp nhăn của chú khỉ đột đang chớp mắt cầu cứu bác sĩ trưởng khoa; {NO_HERO}.
@ nghiem_trang_gia
Y tá, đặt ống nghe vào góc phần tư ổ bụng bên phải cho tôi! Cẩn thận kẻo anh chàng giật mình lại tung một đòn thì bay cả phòng khám đấy! :: {DOCTOR} ấn đầu ống nghe kim loại lạnh ngắt vào bụng khỉ đột, mắt chăm chú lắng nghe từng tiếng động bên trong.
Tôi áp đầu ống nghe vào lớp da bụng dày cộp căng tròn như chiếc trống đồng của bệnh nhân. :: Cận cảnh đầu ống nghe y tế bằng kim loại sáng loáng áp sát vào lớp da lông đen nhánh của khỉ đột; {NO_HERO}.
Âm thanh truyền vào tai tôi không phải tiếng sôi ruột bình thường, mà là tiếng ùng ục ùng ục rền vang như một lò phản ứng hóa học đang sôi sục! [laughter] :: Hình ảnh đồ họa mô phỏng bên trong ổ bụng khỉ đột với chiếc manh tràng khổng lồ đang sủi bọt khí gas liên hồi; {NO_HERO}.
Cảm giác như có một cơn lốc xoáy khí gas đang cuộn trào bên trong đường ruột của anh chàng lực sĩ này vậy! :: Đồ họa sóng âm thanh hiển thị các dao động áp suất khí gas tăng vọt liên hồi trong khoang bụng bệnh nhân; {NO_HERO}.
Tôi lập tức cho chụp X-quang ổ bụng toàn phần để tìm ra nguyên nhân gốc rễ của cơn đau quằn quại này. :: {DOCTOR} bấm nút điều khiển máy chụp X-quang kỹ thuật số công suất lớn quét qua toàn bộ thân hình đồ sộ của khỉ đột.
Và kết quả trên tấm phim rọi sáng làm cả phòng cấp cứu phải trố mắt kinh ngạc vì sự đồ sộ của hệ thống tiêu hóa bên trong! :: {DOCTOR} kẹp tấm phim X-quang to bản lên hộp đèn sáng trắng trên tường, chỉ tay vào vùng khoang bụng khổng lồ chứa đầy bóng khí.
@cast co_tro_ly
Bác sĩ ơi, cái bụng anh này chứa toàn là khí gas! Có phải anh ấy ăn nhầm thuốc nổ hay ăn trúng nấm độc gì trong rừng sâu không ạ? :: {NURSE} đứng bên cạnh nhìn tấm phim X-quang, hai tay ôm má hốt hoảng kêu lên.
Nhìn tấm phim chụp mà em tưởng như đang nhìn vào một quả bóng bay khí cầu khổng lồ sắp nổ tung tới nơi rồi bác sĩ ơi! :: {NURSE} run run chỉ ngón tay vào những khoảng sáng rực của các túi khí gas phân bố khắp ổ bụng khỉ đột; {NO_HERO}.
Em có nên chuẩn bị một chiếc kim chọc hút khí màng bụng để giải áp ngay bây giờ không ạ? :: {NURSE} cầm chiếc kim tiêm dài vẻ lo lắng ngước nhìn bác sĩ trưởng khoa xin ý kiến; {NO_HERO}.
@ hao_hung
Tuyệt đối không được chọc kim vào bụng bệnh nhân cô y tá nhé! Không hề có chất độc hay thuốc nổ nào ở đây cả! :: {DOCTOR} mỉm cười lắc đầu, quay lại vỗ nhẹ vào vai bệnh nhân khỉ đột đang lo lắng.
Đây chính là bí mật sinh học vĩ đại nhất của loài khỉ đột mà sách giáo khoa ít khi nhắc tới! :: {DOCTOR} tháo kính mắt, dùng khăn lau nhẹ rồi hướng dẫn các bác sĩ nội trú quan sát cấu trúc đường ruột trên phim chụp.
Anh chàng này không hề bị ngộ độc dạ dày, mà ổ bụng của anh ấy thực chất là một nhà máy lên men vi sinh vật ruột sau khổng lồ hoạt động ngày đêm! :: Sơ đồ sinh học minh họa đường tiêu hóa của khỉ đột, nổi bật là phần manh tràng phình đại gấp nhiều lần so với con người; {NO_HERO}.
Hãy nhìn vào chế độ ăn uống hàng ngày của loài khỉ đột trong tự nhiên mà xem: một thực đơn làm bất kỳ loài động vật ăn thịt nào cũng phải lắc đầu lè lưỡi! :: Bức tranh miêu tả rừng mưa rậm rạp nhiệt đới châu Phi, nơi bầy khỉ đột đang thong thả hái lượm thức ăn giữa thảm thực vật hoang sơ; {NO_HERO}.
Hàng ngày, một con khỉ đột lưng bạc trưởng thành phải nạp vào cơ thể tới hai mươi đến ba mươi cân lá cây, vỏ cây, thân cây tầm ma và cành non xơ cứng. :: {GORILLA} ngồi giữa một đống lá cây rừng to như ngọn đồi nhỏ, nhồm nhoàm nhai từng bó lá xơ ráp đầy ngon lành; {NO_HERO}.
@ tram_bi_an
Đặc biệt là những cây tầm ma có đầy gai châm chứa độc tố histamine và axit formic gây ngứa rát buốt da người, nhưng chú khỉ đột lại nhai ngấu nghiến ngon lành! :: Cận cảnh hàm răng khỉ đột nhai nát những nhánh cây tầm ma đầy lông ngứa mà niêm mạc miệng không hề bị sưng tấy tổn thương; {NO_HERO}.
Bởi vì tuyến nước bọt của khỉ đột tiết ra các enzym đặc biệt có tính kiềm cao, nhanh chóng trung hòa toàn bộ các phân tử độc tố gây bỏng rát trước khi lá trôi xuống dạ dày! :: Sơ đồ tuyến nước bọt khỉ đột giải phóng dòng enzym trung hòa màu xanh bảo vệ lớp niêm mạc thực quản; {NO_HERO}.
Hệ tiêu hóa thông thường của con người hay các loài ăn quả hoàn toàn bất lực trước lượng chất xơ thô cellulose khổng lồ và dai nhách này. :: Kính hiển vi quang học phóng đại cấu trúc sợi cellulose cứng như sợi thép đan xen chằng chịt trong phiến lá cây; {NO_HERO}.
Nếu chúng ta ăn đống lá cây xơ xác đó vào bụng, dạ dày sẽ bị thủng hoặc tắc ruột ngay lập tức vì không thể tiêu hóa nổi! :: Hình ảnh so sánh dạ dày đơn giản của người với đường ruột đồ sộ dài ngoằng của khỉ đột; {NO_HERO}.
@ don_dap
Nhưng tạo hóa đã trang bị cho khỉ đột một chiếc manh tràng và đại tràng với dung tích khổng lồ, chứa hàng nghìn tỷ vi khuẩn kỵ khí chuyên biệt! :: Cận cảnh các cụm vi khuẩn đường ruột có ích màu xanh ngọc bích đang bám quanh các sợi lá và phân hủy cellulose; {NO_HERO}.
Các vi khuẩn cộng sinh này làm việc miệt mài ngày đêm để bẻ gãy các liên kết phân tử cellulose cứng rắn nhất thành các hợp chất đơn giản hơn. :: Minh họa các enzym vi sinh vật cắt đứt các chuỗi phân tử đường phức tạp trong thành tế bào thực vật; {NO_HERO}.
Thời gian lưu chuyển thức ăn trong đại tràng của khỉ đột kéo dài từ ba mươi lăm đến hơn bốn mươi giờ liên tục, đủ để vi khuẩn phân giải triệt để từng sợi xơ thực vật! :: {BOARD} hiển thị con số 40 giờ lưu chuyển thức ăn cùng sơ đồ đường ruột dài gấp sáu lần chiều dài cơ thể; {NO_HERO}.
Quá trình lên men vi sinh vật tự nhiên này giải phóng ra một lượng khí gas khổng lồ, đồng thời tổng hợp nên các axit béo chuỗi ngắn cực kỳ giàu năng lượng! :: Đồ họa hóa học hiển thị các phân tử axit béo chuỗi ngắn acetate và propionate phát sáng vàng kim hấp thu qua thành ruột; {NO_HERO}.
Nghiên cứu dinh dưỡng đột phá trong công trình khoa học nổi tiếng của tiến sĩ Popovich trên Tạp Chí Dinh Dưỡng học đã chứng minh một sự thật chấn động toàn cầu: :: {DOCTOR} giơ bản báo cáo khoa học của tiến sĩ Popovich lên trước ánh đèn, chỉ vào bảng số liệu phân tích calo đường ruột.
Tới bảy mươi phần trăm tổng năng lượng calo mỗi ngày của khỉ đột không đến từ đường hay tinh bột, mà đến từ chính quá trình lên men chất xơ này! :: {BOARD} bật sáng dòng chữ số 70% calo phát sáng rực rỡ bên cạnh biểu tượng chiếc lá cây biến thành năng lượng cơ bắp; {NO_HERO}.
Các axit béo chuỗi ngắn sau khi lên men được hấp thu trực tiếp qua thành đại tràng, đi thẳng vào máu và nuôi dưỡng toàn bộ khối cơ bắp khổng lồ của con vật! :: Dòng năng lượng màu vàng ánh kim từ thành ruột lan tỏa khắp các bó cơ bắp cuồn cuộn trên lưng và cánh tay khỉ đột; {NO_HERO}.
Chúng hoạt động tương tự như loài bò hay ngựa, nhưng thay vì lên men ở dạ cỏ phía trước thì khỉ đột lên men ở ruột sau vô cùng tinh vi! :: Sơ đồ so sánh cơ chế lên men dạ cỏ của bò với cơ chế lên men ruột sau của khỉ đột; {NO_HERO}.
@ am_ap
Nói cách khác, cái bụng bự phình to của anh chàng không phải là mỡ thừa lười biếng, mà là một cỗ máy sinh học siêu đẳng biến cỏ rác thành cơ bắp cuồn cuộn! :: {GORILLA} đứng dậy ưỡn ngực đấm thùm thụp vào ngực khoe cơ bắp rắn chắc, bụng phình to đầy tự hào; {DOCTOR} mỉm cười gật đầu tán thưởng.
Nhưng hôm nay, do ăn hơi nhiều mầm tre non lên men nhanh vào buổi chiều nên lượng khí gas sinh ra quá mức làm căng tức thành bụng tạm thời mà thôi! :: {DOCTOR} cười xòa, giải thích cặn kẽ cho chú khỉ đột đang lắng nghe từng lời của bác sĩ.
Được rồi anh bạn cơ bắp, tôi kê đơn cho anh hai viên men tiêu hóa thảo dược và một tách trà gừng ấm để tống bớt lượng khí thừa ra ngoài nhé! :: {DOCTOR} xé một tờ đơn thuốc nhỏ đưa cho {GORILLA}, anh chàng khỉ đột mừng rỡ nhận lấy rồi cúi đầu cảm ơn rối rít.
Chỉ cần ợ hơi vài tiếng sấm sét là anh lại có thể đấm vỡ đá và vỗ ngực vang rền khắp thảo nguyên được rồi! [laughter] :: Chú {GORILLA} uống cạn cốc nước ấm y tá đưa, phát ra một tiếng ợ hơi trầm đục làm rung rinh cả rèm cửa phòng khám trong tiếng cười vui vẻ.
Ca cấp cứu số một của Phòng Cấp Cứu Tạo Hóa hoàn thành xuất sắc! Giờ thì y tá, chuyển ngay hồ sơ ca số hai sang Khoa Hô Hấp Ngược cho tôi! :: {DOCTOR} đóng sập tập bệnh án số một lại, bước nhanh sang phòng khám chuyên khoa bên cạnh."""

s03 = """# scene03 | KHOA HÔ HẤP | BỆNH NHÂN NHỆN LẶN CHUÔNG | Khoa Hô Hấp: Bình dưỡng khí tự dệt | LẶN HAI MƯƠI TƯ GIỜ DƯỚI NƯỚC | mood=tram_bi_an
@ tram_bi_an
Cánh cửa phòng khám Khoa Hô Hấp Ngược mở ra với một bầu không khí ẩm ướt lạ thường. :: {DOCTOR} đẩy cửa bước vào phòng khám hô hấp có các bồn nước và ống dẫn oxy, {NURSE} đang đứng bối rối bên cạnh một chiếc chậu thủy tinh trong suốt.
Và bệnh nhân số hai đang nằm trong một tình huống dở khóc dở cười nhất từ trước tới nay trong lịch sử cấp cứu của chúng tôi. :: Khung cảnh căn phòng khám chuyên khoa với các bình dưỡng khí cao áp xếp hàng, nhưng giữa bàn khám lại là một chậu nước đầy rong rêu; {NO_HERO}.
Chú Nhện Lặn Chuông tí hon dài chưa đầy hai xăng-ti-mét đang dùng hết sức bình sinh để trốn khỏi chiếc mặt nạ thở oxy nhi khoa! :: Cận cảnh {SPIDER} màu nâu đen tám chân thoăn thoắt bò qua mép chiếc mặt nạ dưỡng khí mini, lao thẳng vào làn nước trong veo; {NO_HERO}.
Mỗi lần cô y tá đưa chiếc ống thở tới gần mũi, chú nhện lại cắn phăng một nhát rồi lặn một hơi mất tăm xuống tận đáy chậu nước! :: {SPIDER} bơi thoăn thoắt xuống đáy chậu, chui tọt vào giữa đám rong đuôi chó xanh biếc, giương tám chiếc mắt nhỏ xíu nhìn lên vẻ đề phòng; {NO_HERO}.
Chiếc đuôi nhỏ xíu của nó khẽ lắc lư, để lộ một vầng hào quang lấp lánh như viên ngọc trai bọc quanh phần bụng dưới làn nước trong vắt. :: Cận cảnh bọt khí tròn xoe ôm lấy phần bụng của chú nhện lặn chuông dưới đáy chậu nước; {NO_HERO}.
@cast co_tro_ly
Bác sĩ ơi em chụp mặt nạ oxy vào mặt nó mà nó cứ cắn đứt dây rồi nhảy xuống nước! Con nhện này bị trầm cảm muốn tự vẫn hay sao ấy ạ? :: {NURSE} giơ sợi dây thở oxy bị cắn cụt lủn lên, vẻ mặt vừa thương cảm vừa bất lực tột cùng.
Em vớt nó lên thở không khí bình thường thì nó cứ nằm đờ đẫn ra, thế mà vừa thả vào nước là nó bơi nhanh như một chiếc tàu ngầm mini! :: {NURSE} chỉ tay vào chậu nước, nơi chú nhện đang bơi lội tung tăng như cá cảnh giữa đàn rong xanh; {NO_HERO}.
Có khi nào con nhện này bị đột biến gen thành loài cá không bác sĩ ơi? :: {NURSE} ngước nhìn bác sĩ với đôi mắt thỏ tròn xoe ngây thơ; {NO_HERO}.
@ hao_hung
[laughter] Bình tĩnh nào cô y tá! Nó không hề muốn tự vẫn đâu, mà chúng ta đang ép một thợ lặn chuyên nghiệp thở theo cách của người đi bộ trên cạn đấy! :: {DOCTOR} bật cười bước tới bên bình nước, cúi sát mặt quan sát từng cử động tinh vi của chú nhện dưới làn nước trong vắt.
Đây là loài nhện duy nhất trong số hơn năm mươi ngàn loài nhện đã được phát hiện trên Trái Đất dành toàn bộ cuộc đời của mình dưới đáy nước ngọt! :: {SPIDER} bơi lội uyển chuyển giữa các nhánh rong xanh biếc, thân mình phủ một lớp ánh bạc lấp lánh như được dát kim loại; {NO_HERO}.
Nó sinh ra dưới nước, săn mồi dưới nước, giao phối dưới nước, đẻ trứng dưới nước và thậm chí ngủ đông cũng ở dưới đáy bùn nước! :: Hình ảnh một chú nhện lặn chuông đang bắt một ấu trùng muỗi nước dưới đáy hồ trong suốt; {NO_HERO}.
Thế nhưng về mặt nguồn gốc giải phẫu, nhện lặn chuông vẫn là một loài chân khớp thở bằng phổi sách và hệ thống ống khí quản trên cạn. :: Sơ đồ giải phẫu hiển vi của nhện hiển thị hệ thống phổi sách và các lỗ thở nhỏ li ti xếp dọc hai bên bụng; {NO_HERO}.
Nghĩa là nó bắt buộc phải hít thở khí oxy dạng phân tử tự do trong không khí chứ mang của nó hoàn toàn không thể lọc oxy hòa tan như loài cá! :: Hình vẽ so sánh lá mang của cá với hệ thống phổi sách nhiều nếp gấp của nhện lặn chuông; {NO_HERO}.
Vậy làm thế nào mà một sinh vật thở bằng không khí lại có thể sống cả đời dưới nước mà không hề bị chết đuối? :: {DOCTOR} khoanh tay trước ngực, đặt câu hỏi đầy gợi mở nhìn về phía các bác sĩ nội trú đang vây quanh bàn khám.
@ don_dap
Câu trả lời nằm ở một phát minh công nghệ nano sinh học độc nhất vô nhị mà loài nhện này đã hoàn thiện qua hàng triệu năm tiến hóa! :: Kính hiển vi điện tử quét phóng đại hàng triệu sợi lông tơ nano có cấu trúc rãnh khía đặc biệt đẩy lùi các phân tử nước; {NO_HERO}.
Toàn bộ vùng bụng và các kẽ chân của nhện lặn chuông được bao phủ bởi hàng triệu sợi lông kỵ nước siêu nhỏ với mật độ dày đặc phi thường. :: Các sợi lông nano xếp nghiêng góc chính xác, tạo ra một sức căng bề mặt cực lớn ngăn không cho các phân tử nước chạm vào lớp da bụng; {NO_HERO}.
Mỗi khi cần dưỡng khí, chú nhện chỉ việc nhô phần đuôi lên khỏi mặt nước trong đúng một phần mười giây rồi lặn nhanh xuống. :: {SPIDER} ngoi phần chóp bụng lên mặt nước trong chớp mắt rồi lặn nhanh xuống, kéo theo một khối bong bóng khí tròn xoe; {NO_HERO}.
Lớp lông kỵ nước lập tức bẫy chặt một lớp màng không khí bao quanh toàn bộ cơ thể, biến con nhện thành một thợ lặn bọc trong một chiếc áo giáp khí óng ánh như bạc! :: Cơ thể chú nhện phát sáng lung linh dưới nước nhờ lớp bọt khí bạc bao phủ toàn thân như một bộ đồ lặn vũ trụ mini; {NO_HERO}.
Hai chiếc chân sau của nó được cấu tạo như những chiếc bàn chải chuyên dụng, thường xuyên chải chuốt các sợi lông để loại bỏ cặn bẩn bám dính, giữ cho lớp áo giáp khí luôn thông thoáng! :: Chú {SPIDER} dùng hai chân sau vuốt ve các sợi lông trên bụng một cách tỉ mỉ để duy trì sức căng bề mặt tối ưu; {NO_HERO}.
Không chỉ dừng lại ở chiếc áo giáp khí di động đó, con nhện còn tiến hành xây dựng cả một căn cứ quân sự ngầm dưới đáy hồ! :: Chú {SPIDER} bắt đầu kéo những sợi tơ trong suốt đan dệt giữa hai nhánh rong rêu thủy sinh; {NO_HERO}.
@ tram_bi_an
Kỳ quan thực sự nằm ở chiếc chuông lặn mà chú nhện dệt nên dưới đáy hồ bằng chính những sợi tơ chuyên dụng của mình! :: Dưới đáy nước, chiếc chuông lặn bằng tơ nhện hình chiếc chuông úp ngược phát sáng trắng bạc, chứa đầy không khí trong suốt; {NO_HERO}.
Nó nhả ra những sợi tơ nhện không thấm nước đặc biệt, đan kết chúng thành một mái vòm hình chiếc chuông úp ngược neo chặt vào các thân rong rêu thủy sinh. :: Chú {SPIDER} thoăn thoắt dùng các chân sau dệt từng đường tơ trắng muốt đan xen chằng chit thành một mạng lưới vô cùng bền chắc; {NO_HERO}.
Sau đó, nhện liên tục ngoi lên mặt nước, dùng bụng vận chuyển từng bọt khí lớn lặn xuống nhả vào bên trong mái vòm tơ. :: Từng bọt khí được nhả ra tích tụ dần bên dưới mái vòm, đẩy toàn bộ nước ra ngoài và biến chiếc vòm tơ thành một căn phòng chứa đầy không khí khô ráo; {NO_HERO}.
Mái vòm tơ căng phồng lên như một quả bóng khí trong suốt, chú nhện thong thả chui vào bên trong ngồi nghỉ ngơi khô ráo! :: {SPIDER} ngồi vắt vẻo bên trong chiếc chuông lặn khô ráo, tám chân buông thõng thư giãn giữa làn nước sâu; {NO_HERO}.
Và đây là điều kỳ diệu nhất mà nghiên cứu kinh điển của giáo sư Seymour công bố trên Tạp Chí Sinh Học Thực Nghiệm đã chứng minh: :: {DOCTOR} giơ ngón tay chỉ lên màn hình hiển thị đồ thị nồng độ oxy hòa tan trong nước.
Chiếc chuông lặn bằng tơ này không chỉ là một cái kho chứa khí thụ động, mà nó hoạt động chính xác như một lá phổi vật lý hay một chiếc mang nhân tạo siêu việt! :: Hình ảnh đồ họa mô phỏng các phân tử oxy hòa tan trong nước xung quanh tự động khuếch tán thẩm thấu qua màng tơ mỏng đi vào trong chuông; {NO_HERO}.
@ don_dap
Khi nhện tiêu thụ oxy bên trong chuông, nồng độ oxy trong chuông giảm xuống thấp hơn nồng độ oxy hòa tan trong nước xung quanh chiếc chuông. :: Mũi tên đồ họa màu xanh lục mô phỏng dòng oxy tự động chảy ngược từ nước vào chuông qua chênh lệch áp suất; {NO_HERO}.
Chênh lệch áp suất riêng phần này thúc đẩy các phân tử oxy từ nước tự động khuếch tán thẩm thấu xuyên qua màng tơ mỏng đi vào bên trong chuông! :: Dòng dưỡng khí oxy liên tục được bổ sung tự động từ môi trường nước vào trong không gian sống của chú nhện; {NO_HERO}.
Đồng thời, khí các-bô-níc độc hại do con nhện thở ra sẽ dễ dàng hòa tan và khuếch tán ngược ra ngoài dòng nước chảy xung quanh. :: Các bọt khí CO2 màu xám li ti thẩm thấu xuyên qua lớp màng tơ trôi dạt ra ngoài dòng nước; {NO_HERO}.
Nhờ cơ chế trao đổi khí thần kỳ đó, lượng oxy khuếch tán vào chuông có thể đáp ứng đủ nhu cầu hô hấp của chú nhện suốt hơn hai mươi tư giờ liên tục! :: {BOARD} hiển thị con số 24 giờ cùng biểu tượng đồng hồ cát phát sáng xanh bên cạnh chiếc chuông lặn; {NO_HERO}.
Con nhện có thể nằm ngủ say sưa, ăn thịt con mồi và chăm sóc bầy con non trong chiếc chuông lặn suốt cả ngày đêm mà không cần phải ngoi lên mặt nước một lần nào! :: Cảnh gia đình nhện lặn chuông sum vầy ấm cúng bên trong mái vòm khí sáng rực dưới đáy hồ trong vắt; {NO_HERO}.
Thậm chí chú nhện đực còn dệt chiếc chuông lặn lớn hơn con cái ba mươi phần trăm để làm phòng tân hôn lãng mạn dưới đáy nước! :: Hai chú nhện lặn chuông bơi lội quấn quýt bên nhau trong chiếc chuông lặn rộng rãi dưới làn nước trong xanh; {NO_HERO}.
@ hao_hung
Vào mùa đông băng giá khi mặt hồ đóng băng dày đặc, nhện chỉ việc rút sâu xuống đáy bùn, gia cố chuông tơ thật kín và ngủ đông yên bình ở nhiệt độ không độ C! :: Cảnh mặt hồ phủ băng tuyết trắng xóa, phía sâu dưới đáy bùn chú {SPIDER} cuộn tròn ngủ say sưa bên trong chiếc chuông tơ ấm áp; {NO_HERO}.
Lớp màng tơ nhện bảo vệ nó khỏi các tinh thể băng giá sắc nhọn và giữ cho áp suất dưỡng khí bên trong luôn ở mức ổn định suốt nhiều tháng ròng! :: Lớp băng tuyết bao phủ bên trên nhưng chiếc chuông lặn dưới đáy bùn vẫn nguyên vẹn ấm áp như một chiếc kén sinh học kỳ diệu; {NO_HERO}.
Thử hỏi có chiếc tàu ngầm hạt nhân hay bộ đồ lặn hiện đại nào của loài người có thể hoạt động bền bỉ và thông minh đến mức độ như thế này không? :: {DOCTOR} nháy mắt cười hóm hỉnh nhìn toàn thể hội đồng y khoa đang gật gù thán phục.
@ am_ap
Chẩn đoán Khoa Hô Hấp Ngược của Phòng Cấp Cứu Tạo Hóa: Bệnh nhân sở hữu hệ hô hấp dưới nước hiện đại và tiết kiệm năng lượng nhất hành tinh! :: {DOCTOR} cất chiếc ống nghe vào túi áo, mỉm cười nhìn chú {SPIDER} đang tung tăng bơi lượn trong bể nước mới.
Đơn thuốc cho bệnh nhân: một bể thủy tinh nước ngọt sâu ba mươi xăng-ti-mét, bổ sung vài cành rong đuôi chó tươi ngon và tuyệt đối cấm dùng mặt nạ thở oxy! [laughter] :: {DOCTOR} ký xoẹt một chữ ký sắc sảo vào bệnh án số hai, đưa cho y tá đi chuẩn bị chỗ nghỉ ngơi cho chú nhện.
Bệnh nhân số hai đã tìm lại được bầu không khí quen thuộc! Giờ thì mời toàn đội di chuyển sang Khoa Chấn Thương Chỉnh Hình để đón tiếp một vận động viên điền kinh có vây! :: {DOCTOR} sải bước ra khỏi phòng khám hô hấp, hướng thẳng về phía phòng chỉnh hình đang có tiếng đập huỳnh huỵch ngoài cửa."""

s04 = """# scene04 | CHẤN THƯƠNG | BỆNH NHÂN CÁ THÒI LÒI | Khoa Chỉnh Hình: Vây biến thành chân điền kinh | MẮT KÍNH TIỀM VỌNG VÀ CÚ NHẢY SÁU MƯƠI PHÂN | mood=don_dap
@ don_dap
Huỳnh huỵch! Bẹp bẹp bẹp! Tiếng đập sàn dồn dập vang lên ngay khi chúng tôi vừa mở cửa phòng khám Khoa Chấn Thương Chỉnh Hình! :: {DOCTOR} mở cửa bước vào, một bóng đen nhỏ xíu nhảy vèo qua đầu bác sĩ rồi đáp bẹp xuống chiếc bàn khám kim loại sáng bóng.
Và cảnh tượng trước mắt làm các bác sĩ ngoại khoa phải đứng hình trong kinh ngạc! :: Căn phòng khám chỉnh hình với các nẹp xương và mô hình xương khớp, nhưng giữa phòng là một chú cá đang nhảy nhót tưng bừng; {NO_HERO}.
Một chú Cá Thòi Lòi dài hai mươi xăng-ti-mét, mình mẩy lấm lem bùn đất, đang dùng hai chiếc vây ngực cơ bắp chống thẳng đứng trên mặt bàn như một lực sĩ đang hít đất! :: Cận cảnh {MUDSKIPPER} da xám đốm hoa văn bùn lầy, hai vây ngực to bè như đôi tay lực lưỡng đang chống đỡ toàn bộ nửa thân trước; {NO_HERO}.
Đôi mắt to tròn như hai chiếc kính tiềm vọng nhô hẳn lên trên đỉnh đầu, xoay tít ba trăm sáu mươi độ quét nhìn khắp lượt các bác sĩ trong phòng khám! :: Đôi mắt lồi ngộ nghĩnh của cá thòi lòi xoay độc lập hai hướng, con ngươi đen láy chớp chớp đầy cảnh giác; {NO_HERO}.
Cứ mỗi lần cô y tá cầm chiếc khăn ẩm tiến lại gần, chú cá lại quẫy đuôi một cú đánh tách, phóng bổng người lên không trung cao tới sáu mươi xăng-ti-mét! :: Chú cá búng mạnh chiếc đuôi cơ bắp, bay bổng lên cao vượt qua đầu y tá rồi đáp xuống khay nhôm y tế kêu leng keng; {NO_HERO}.
@cast co_tro_ly
Bác sĩ ơi bắt nó lại giùm em với! Con cá này bị co giật động kinh hay bị gãy xương chậu mà nó cứ nhảy lung tung khắp phòng thế này ạ? :: {NURSE} hai tay cầm chiếc vợt lưới y tế mini rượt đuổi chú cá quanh bàn khám, thở hổn hển mặt đỏ bừng bừng.
Nó là loài cá mà sao nó không chịu ở dưới nước, lại cứ thích leo lên bậc cửa sổ rồi leo lên bàn làm việc ngồi nhìn ra ngoài đường thế này? :: {NURSE} chỉ tay lên gờ cửa sổ gỗ, nơi chú cá vừa nhảy tót lên bám chặt vào mép gỗ bằng giác hút ở bụng; {NO_HERO}.
Có khi nào xương vây của nó bị biến dạng thành chân khỉ rồi không bác sĩ ơi? :: {NURSE} tròn xoe mắt thỏ ngơ ngác nhìn chú cá đang trố mắt nhìn lại mình; {NO_HERO}.
@ hao_hung
[laughter] Hãy cất chiếc vợt lưới đi cô y tá! Đây không phải là cá bị co giật, mà là sinh vật chuyển tiếp vĩ đại nhất còn sống sót từ kỷ Devon cách đây gần bốn trăm triệu năm! :: {DOCTOR} bật cười giơ tay ra hiệu cho y tá dừng lại, bước tới quan sát gần chú cá đang hiên ngang chống vây trên bàn.
Cá Thòi Lòi là loài cá lưỡng cư độc nhất vô nhị có thể dành tới chín mươi phần trăm thời gian trong ngày sống hoàn toàn trên cạn! :: {MUDSKIPPER} đứng hiên ngang trên bờ bùn đất ven rừng ngập mặn Cà Mau, xung quanh là những rễ cây đước ngoằn ngoèo nhô lên khỏi mặt nước; {NO_HERO}.
Nó có thể đi bộ, chạy nước rút trên bùn lầy, trèo thoăn thoắt lên các rễ cây đước và thậm chí nhảy cao gấp ba lần chiều dài cơ thể mình! :: Chú cá thòi lòi dùng hai vây ngực bám vào rễ cây đước cao nửa mét trên mặt nước, ngẩng cao đầu đón gió biển; {NO_HERO}.
Hãy nhìn vào cấu trúc giải phẫu của hai chiếc vây ngực này trên phim chụp X-quang: Đây chính là tiền thân của đôi cánh tay và đôi chân động vật bốn chân trên cạn! :: {DOCTOR} bật đèn soi phim X-quang, chỉ vào các khớp xương vây ngực có cấu trúc xương cánh tay và xương quay nguyên thủy.
Các xương vây ngực đã tiến hóa thành các khớp xương trục có cơ bắp khỏe khoắn nâng đỡ, hoạt động tương tự như khuỷu tay và cổ tay của động vật trên cạn! :: Sơ đồ giải phẫu ba chiều hiển thị bó cơ bắp dày đặc liên kết giữa xương bả vai nguyên thủy và các tia vây biến tính của cá thòi lòi; {NO_HERO}.
Hai vây bụng của nó hợp nhất lại ở phía dưới tạo thành một giác hút hình chiếc cốc vô cùng chắc chắn! :: Cận cảnh mặt bụng của cá thòi lòi với giác hút tròn xoe giúp nó bám chặt như keo dính vào các thân cây trơn trượt; {NO_HERO}.
Vào mùa giao phối, các chàng cá đực còn dựng đứng chiếc vây lưng sặc sỡ như một cánh buồm ngũ sắc, nhảy múa tưng bừng trên bãi bùn để thu hút bạn tình! :: Chú cá thòi lòi đực xòe chiếc vây lưng màu xanh lam viền đỏ rực rỡ, uốn lượn nhảy múa giữa thảm bùn rừng đước; {NO_HERO}.
@ don_dap
Nhưng bí ẩn lớn nhất khiến các nhà sinh lý học hô hấp phải kinh ngạc là: Làm thế nào một con cá có thể thở trên cạn suốt nhiều giờ liền mà không bị ngạt thở? :: {DOCTOR} đưa ngón tay trỏ nhẹ nhàng nâng phần nắp mang phồng to của chú cá lên để kiểm tra.
Bởi vì mang cá thông thường khi lên cạn sẽ bị khô ráp, các phiến mang dính bết lại với nhau làm mất diện tích tiếp xúc với không khí và con cá sẽ chết ngạt nhanh chóng! :: Hình ảnh so sánh lá mang cá bình thường bị bết dính trên cạn với khoang mang phồng tròn căng mọng của cá thòi lòi; {NO_HERO}.
Thế nhưng cá thòi lòi lại sở hữu hai khoang mang khổng lồ có van đóng mở kín mít như hai chiếc bình dưỡng khí của thợ lặn! :: Sơ đồ giải phẫu khoang mang của cá thòi lòi hiển thị van cơ vòng đóng chặt giữ lại một lượng nước biển giàu oxy bên trong; {NO_HERO}.
Trước khi rời khỏi mặt nước để bò lên bãi bùn, nó ngậm đầy một họng nước và không khí rồi siết chặt van nắp mang lại! :: Chú {MUDSKIPPER} ngụp đầu xuống nước hút căng khoang miệng rồi bò lên bãi bùn với hai bên má phồng to như hai quả bóng bàn; {NO_HERO}.
Bằng cách đó, các phiến mang bên trong luôn luôn được ngâm ngập trong nước giàu dưỡng khí, cho phép nó hô hấp bình thường ngay giữa bãi cạn khô khốc! :: Hình ảnh minh họa các tia nước giàu oxy luân chuyển liên tục bên trong khoang mang kín mít nuôi dưỡng các tế bào; {NO_HERO}.
@ tram_bi_an
Chưa hết đâu nhé! Cá thòi lòi còn có khả năng hô hấp qua da và niêm mạc miệng cực kỳ tinh vi! :: {DOCTOR} dùng kính lúp soi lớp da nhầy bóng loáng phủ đầy các mao mạch máu li ti của chú cá.
Hơn năm mươi phần trăm lượng oxy của nó được hấp thu trực tiếp qua lớp da mỏng giàu mạch máu, miễn là da của nó luôn được giữ ẩm ướt! :: Sơ đồ mạng lưới mao mạch máu dày đặc nằm ngay dưới lớp biểu bì da cá thòi lòi đang hấp thu các phân tử oxy tự do từ không khí; {NO_HERO}.
Đó là lý do tại sao anh chàng này thỉnh thoảng lại lăn lộn trên bùn nhão để tráng một lớp bùn bảo vệ giữ ẩm cho làn da của mình! :: Chú cá thòi lòi thích thú nằm lăn qua lăn lại trên lớp bùn mịn màng như đang tắm bùn khoáng spa; {NO_HERO}.
Và các bạn hãy nhìn vào đôi mắt kỳ diệu nhô cao trên đỉnh đầu của nó mà xem! :: {DOCTOR} chỉ đầu bút vào đôi mắt lồi to tướng đang chớp chớp liên hồi của chú cá.
Đó là hai chiếc kính tiềm vọng thực thụ giúp nó vừa ngâm mình dưới nước vừa quan sát được toàn bộ con mồi và kẻ thù trên cạn! :: Hình ảnh chú cá ẩn mình dưới nước chỉ để lộ hai con mắt nhô lên khỏi mặt bùn quan sát xung quanh; {NO_HERO}.
Mỗi khi mắt bị khô do gió biển, cá thòi lòi chỉ việc thụt hai mắt vào trong hốc đầu, nơi có một túi nước đặc biệt để rửa sạch và cấp ẩm cho giác mạc rồi lại đẩy mắt nhô lên! :: Đồ họa chuyển động chậm mô phỏng mắt cá thụt xuống hốc nước dưới đáy mắt để chớp mắt rồi bật ngược trở lại; {NO_HERO}.
Thật là một cơ chế chớp mắt độc nhất vô nhị không hề giống bất kỳ loài động vật có xương sống nào trên Trái Đất! :: {DOCTOR} thích thú dùng đèn soi phản xạ giác mạc của chú cá đang thụt mắt xuống hốc nước rồi đẩy lên đầy ngộ nghĩnh.
@ don_dap
Vào mùa sinh sản, những chú cá thòi lòi đực còn đào những chiếc hang bùn sâu tới một mét rưỡi có cấu trúc hình chữ U vô cùng phức tạp! :: Bản vẽ mặt cắt địa chất đáy rừng ngập mặn hiển thị chiếc hang bùn hình chữ U sâu một mét rưỡi dưới đáy bãi lầy; {NO_HERO}.
Đáy hang là một túi khí ngầm hoàn toàn kỵ khí và không có dưỡng khí tự nhiên. :: Sơ đồ buồng ấp trứng ngầm dưới đáy hang sâu tăm tối; {NO_HERO}.
Để bảo vệ bầy trứng non, cá bố liên tục ngoi lên mặt nước ngậm từng ngụm không khí rồi lặn xuống đáy hang nhả vào buồng ấp trứng! :: Chú cá thòi lòi bố cần mẫn ngậm không khí lặn xuống nhả bóng khí vào buồng ấp trứng cho đến khi buồng chứa đầy dưỡng khí; {NO_HERO}.
Nó thực hiện hàng trăm chuyến lặn tiếp oxy như một thợ lặn chuyên nghiệp để nuôi dưỡng bầy con thơ! :: Hình ảnh cảm động về chú cá bố túc trực bên bầy trứng non phát sáng lấp lánh dưới đáy hang ngầm; {NO_HERO}.
Thật là một người cha mẫu mực và một chiến binh sinh học kiên cường bậc nhất của thế giới ngập mặn! :: {DOCTOR} vỗ nhẹ lên lưng chú cá, ánh mắt ánh lên niềm khâm phục chân thành.
Chúng còn đắp những bức tường thành bằng bùn cao tới mười phân quanh miệng hang để phân chia ranh giới lãnh thổ với hàng xóm! :: Chú cá thòi lòi cần mẫn ngoạm từng viên bùn đắp thành bờ lũy kiên cố quanh tổ ấm của mình; {NO_HERO}.
Khi có kẻ thù xâm phạm bờ cõi, chàng cá lập tức dựng vây lưng lên thách đấu và búng người tung cú húc đầu sấm sét để đuổi kẻ lạ mặt! :: Hai chú cá thòi lòi đối đầu nảy lửa trên bờ bùn, giương vây búng đuôi tranh giành từng tấc đất; {NO_HERO}.
@ am_ap
Chẩn đoán Khoa Chấn Thương Chỉnh Hình của Phòng Cấp Cứu Tạo Hóa: Không có gãy xương hay dị tật nào cả! Đây là một vận động viên điền kinh lưỡng cư khỏe mạnh tròn trăm phần trăm! :: {DOCTOR} đóng dấu ĐẠT CHUẨN XUẤT SẮC lên bệnh án số ba, đưa cho chú cá một miếng tôm nhỏ tươi ngon.
Đơn thuốc cho bệnh nhân: Một khay bùn ngập mặn ẩm ướt pha chút muối biển và vài nhánh rễ cây để anh chàng tha hồ tập hít đất và leo trèo! [laughter] :: {DOCTOR} đặt chú cá vào khay bùn chuyên dụng, chú {MUDSKIPPER} híp mắt nhai miếng tôm rồi búng đuôi một cái như lời cảm ơn sâu sắc.
Vừa dứt lời thì từ sảnh chính bỗng vang lên một tiếng rầm chấn động cả sàn nhà! Báo động đỏ: Phòng chờ cấp cứu vừa bị sập một mảng sàn! :: {DOCTOR} và y tá giật bắn người, lập tức lao nhanh ra sảnh chính xem chuyện gì đang xảy ra."""

s05 = """# scene05 | PHÒNG CHỜ NÁO LOẠN | BỆNH NHÂN CÁ MẶT TRĂNG DẠT VÀO | Phòng Chờ Cấp Cứu #1: Hai tấn thịt đè bẹp bàn nâng | CƠ CƠN BÁO ĐỘNG ĐỎ VÀ KHỐI SỤN HAI TẤN | mood=bi_hai
@ bi_hai
[sigh] Một giờ ba mươi phút sáng. Tôi vừa bước chân ra khỏi Khoa Chấn Thương thì một tiếng rầm long trời lở đất vang lên làm rung chuyển cả tòa nhà bệnh viện! :: Bụi vôi trắng từ trần nhà rơi lả tả xuống sàn hành lang, các bóng đèn neon trên trần chao đảo dữ dội, tiếng kim loại gãy vụn rền vang từ sảnh lớn; {NO_HERO}.
Các giá thuốc thủy tinh rung lên bần bật kêu leng keng, sàn gạch men dưới chân tôi nứt toác ra một đường dài ba mét! :: Cận cảnh đường nứt trên sàn gạch men hoa cương sảnh bệnh viện dưới sức nặng ngàn cân đè nén; {NO_HERO}.
Tiếng còi báo động khẩn cấp rú lên từng hồi chói tai, hòa lẫn với tiếng thét thất thanh của đội điều dưỡng tiếp đón ngoài cửa sảnh! :: Đèn báo động màu đỏ rực trên tường nhấp nháy liên hồi, các nhân viên bảo vệ và y tá chạy tán loạn; {NO_HERO}.
Trời đất quỷ thần ơi! Chuyện gì vừa xảy ra thế này? Xe tải chở đá tảng đâm sập cổng bệnh viện hay có thiên thạch vừa rơi trúng phòng tiếp đón vậy? :: {DOCTOR} hớt hải chạy vội ra sảnh lớn, tay vịn vào lan can cầu thang nhìn xuống sảnh đón tiếp đầy khói bụi.
Cả bệnh viện rung chuyển như vừa trải qua một trận động đất bảy độ richter giữa đêm khuya thanh vắng! :: Khung cảnh hỗn loạn nơi sảnh đón tiếp với các y bác sĩ ôm chặt cột nhà để giữ thăng bằng; {NO_HERO}.
Hàng loạt hồ sơ bệnh án bay tứ tung giữa làn khói bụi mịt mù, tiếng chuông điện thoại bàn reo inh ỏi không dứt! :: Các xấp giấy bệnh án bay lượn trong không trung như đàn bướm trắng giữa sảnh bệnh viện ngổn ngang; {NO_HERO}.
@cast chu_ngo_ngac
Bác sĩ trưởng khoa ơi cứu tụi em với! Cái bàn nâng thủy lực tải trọng hai tấn của đội vận chuyển vừa bị gãy đôi làm đôi mảnh rồi! :: Chú bảo vệ gấu đen lực lưỡng mặc áo đồng phục bảo vệ đang ôm chiếc kích thủy lực bị bẹp rúm, mặt mày tái mét hoảng hốt kêu cứu.
Chúng em vừa khiêng bệnh nhân số bốn từ xe tải thùng bạt xuống cáng thì cái cáng sắt gãy đánh rắc một cái, đè bẹp dúm luôn cả chiếc xe đẩy thuốc bên dưới! :: Chiếc bàn nâng thủy lực bằng thép dày mười phân bị cong vênh gãy đôi, dầu thủy lực màu đỏ chảy lênh láng trên sàn nhà; {NO_HERO}.
Bệnh nhân này to như một gian nhà lá, trơn tuột như cục xà bông khổng lồ và không có cổ, không có đuôi gì hết trơn bác sĩ ơi! :: Chú bảo vệ giơ hai tay miêu tả kích thước khổng lồ của sinh vật lạ đang nằm chắn ngang sảnh đón tiếp; {NO_HERO}.
@ don_dap
Tôi vội vàng rẽ đám đông bước tới hiện trường, và một cảnh tượng choáng ngợp hiện ra làm tôi phải dụi mắt ba lần! :: {DOCTOR} sải bước dài tới trước đống đổ nát của chiếc bàn nâng thủy lực, ngước nhìn khối sinh vật khổng lồ đang nằm bẹp trên sàn.
Nằm sừng sững giữa sảnh đón tiếp của Phòng Cấp Cứu Tạo Hóa là một chiếc bánh kếp sinh học khổng lồ hình tròn dẹt, dài hơn ba mét và cao gần bốn mét! :: Toàn cảnh {MOLA} khổng lồ da màu xám bạc loang lổ, thân hình tròn dẹt như chiếc đĩa bay khổng lồ nằm choán hết hai phần ba diện tích sảnh đón tiếp; {NO_HERO}.
Đó là Cá Mặt Trăng đại dương Mola mola, loài cá có xương nặng nhất hành tinh, với cân nặng đo được tại chỗ lên tới hai tấn tròn trĩnh! :: {BOARD} bật sáng con số 2.000 kg nhấp nháy đỏ rực bên cạnh hình vẽ mô phỏng kích thước của cá mặt trăng so với một chiếc xe hơi bốn chỗ; {NO_HERO}.
Toàn bộ cơ thể của nó dường như chỉ có một cái đầu khổng lồ gắn liền với hai chiếc vây dài ngoằng dựng đứng lên trời và chỉa xuống đất! :: Chiếc vây lưng và vây hậu môn dài hơn một mét của cá mặt trăng dựng đứng như hai cánh buồm lớn; {NO_HERO}.
Không hề có vây đuôi bình thường như các loài cá khác, phần đuôi của nó bị tiêu giảm thành một dải diềm lượn sóng ngắn ngủn nhìn như bị ai đó dùng dao cắt cụt! :: Cận cảnh phần đuôi cụt ngủn kỳ dị của cá mặt trăng có gờ lượn sóng tròn viền quanh thân sau; {NO_HERO}.
Bộ xương sống của nó đã tiêu giảm gần hết, chỉ còn lại đúng mười sáu đốt sống lưng, ít nhất trong toàn bộ thế giới các loài cá! :: Bản chụp X-quang toàn thân cá mặt trăng cho thấy cột sống ngắn ngủn bất thường chỉ có mười sáu đốt sống thô ráp; {NO_HERO}.
Hai chiếc vây lưng và vây hậu môn dài ngoằng đập so le nhịp nhàng như đôi cánh chim bay lượn giữa lòng đại dương bao la! :: Đồ họa cơ sinh học mô phỏng chuyển động đập vây của cá mặt trăng tương tự chuyển động bay lượn của loài chim cánh cụt dưới nước; {NO_HERO}.
@ hao_hung
Và điều làm cô y tá hoảng sợ nhất chính là cái miệng của nó: Cái miệng tròn vo hình chữ O đang há hốc ra ngơ ngác, hoàn toàn không thể khép lại được! :: Cận cảnh chiếc miệng nhỏ xíu tròn xoe như chiếc ống hút của cá mặt trăng, hai hàm răng hợp nhất thành một mỏ cứng như mỏ vẹt; {NO_HERO}.
Đôi mắt to tròn như hai chiếc đĩa sứ chớp chớp chậm rãi nhìn trần nhà với vẻ mặt ngơ ngác đến mức tội nghiệp! :: Đôi mắt tròn xoe vô hồn của cá mặt trăng chớp chớp ngây thơ giữa gương mặt phẳng lì xám xịt; {NO_HERO}.
Bác sĩ ơi, có phải nó bị tai biến mạch máu não làm liệt cơ hàm méo miệng rồi không? Sao cái miệng nó cứ há toang hoác ra thế kia mà không chịu ngậm lại? :: {NURSE} run rẩy cầm chiếc đèn pin y tế soi vào trong khoang miệng cá mặt trăng, vẻ mặt đầy bối rối lo âu; {NO_HERO}.
Không hề có tai biến hay liệt cơ nào ở đây cả cô y tá thân mến! Đó là cấu trúc hàm hợp nhất tự nhiên của bộ cá nóc mà loài cá này thuộc về! :: {DOCTOR} mỉm cười giải thích, đưa tay sờ vào lớp da dày cộp xù xì như giấy ráp của bệnh nhân khổng lồ.
Răng của nó đã tiêu biến và hợp nhất lại thành một chiếc mỏ sừng sắc bén, dùng để hút và nghiền nát những con sứa biển trơn tuột dưới đại dương sâu thẳm! :: Hình ảnh mô phỏng bộ hàm hợp nhất hình chiếc mỏ chim của cá mặt trăng đang hút trọn một đàn sứa phát sáng dưới làn nước biển xanh thẳm; {NO_HERO}.
Thức ăn ưa thích của nó là các loài động vật thân mềm bồng bềnh chứa tới chín mươi lăm phần trăm là nước và cực kỳ ít calo, khiến con vật phải ăn liên tục suốt ngày đêm! :: Đồ họa chuỗi thức ăn hiển thị hàng trăm con sứa trong suốt bị hút gọn vào khoang miệng cá mặt trăng; {NO_HERO}.
@ tram_bi_an
Nhưng điều làm tôi lo ngại nhất lúc này không phải là chiếc miệng, mà là áp lực trọng lực đang đè nén lên các cơ quan nội tạng của con vật! :: {DOCTOR} áp ống nghe vào lớp da dày cộp của con cá, lắng nghe nhịp tim đập chậm rãi của khối cơ thể hai tấn.
Dưới đáy đại dương, lực đẩy Ác-si-mét nâng đỡ toàn bộ khối cơ thể hai tấn này một cách nhẹ nhàng êm ái. :: Bức tranh miêu tả cá mặt trăng đang bơi lội thanh thoát giữa đại dương bao la, ánh nắng mặt trời chiếu xuyên qua làn nước trong vắt; {NO_HERO}.
Nhưng khi bị đưa lên cạn, trọng lượng khổng lồ sẽ ép bẹp các mạch máu và làm suy hô hấp nghiêm trọng nếu không được giải phóng kịp thời! :: Đồ họa y học hiển thị áp lực cơ học đè nặng lên các cơ quan nội tạng bên trong khi cá mặt trăng nằm trên mặt phẳng cứng; {NO_HERO}.
Hơn nữa, trên lớp da dày tới bảy xăng-ti-mét rưỡi bằng sụn xơ của nó đang có hơn bốn mươi loài ký sinh trùng khác nhau đang bám dính dày đặc như một viện bảo tàng ký sinh trùng sống! :: Kính lúp y khoa soi bề mặt da cá mặt trăng với hàng chục loài ký sinh trùng giáp xác và giun dẹp bám chặt vào lớp biểu bì; {NO_HERO}.
@cast co_tro_ly
Bác sĩ trưởng khoa ơi, da nó dày cứng như lốp xe tải thế này thì kim tiêm nào đâm cho thủng được ạ? :: {NURSE} cầm chiếc kim tiêm chuyên dụng ấn thử vào da cá nhưng mũi kim bị uốn cong queo không thể xuyên qua lớp sụn xơ dày cộp.
Chúng ta phải làm sao để cứu anh chàng khổng lồ ngơ ngác này bây giờ bác sĩ ơi? :: {NURSE} lo lắng nhìn khối thịt hai tấn đang thở phì phò trên sàn sảnh đón tiếp; {NO_HERO}.
@ nghiem_trang_gia
Đội cứu hộ khẩn cấp nghe lệnh tôi! Lập tức điều động chiếc xe cẩu chuyên dụng mười tấn và dây đai bạt cứu hộ vào sảnh đón tiếp ngay lập tức! :: {DOCTOR} cầm bộ đàm ra lệnh dõng dạc, ánh mắt quyết đoán và bình tĩnh điều phối toàn bộ hiện trường cấp cứu.
Chúng ta không thể khám bệnh cho khối thịt hai tấn này trên sàn nhà cứng ngắc này được! :: {DOCTOR} chỉ huy đội bảo vệ căng các tấm đệm hơi cao su quanh thân cá mặt trăng để giảm áp lực tì đè cơ học.
Mở van nước xả đầy chiếc bể ngâm nước muối sinh lý dung tích năm mươi mét khối ở Khoa Hồi Sức Cấp Cứu Đại Dương! :: Chiếc bể bơi y tế khổng lồ lát gạch xanh ngọc bích bắt đầu được bơm đầy nước muối biển nhân tạo có hệ thống sục khí oxy cực mạnh; {NO_HERO}.
Dùng dây đai bạt luồn nhẹ nhàng dưới bụng cá mặt trăng, cẩu bổng anh chàng lên và chuyển thẳng vào bể hồi sức ngay trong mười lăm phút tới! :: Chiếc cần cẩu y tế màu vàng từ từ hạ móc cáp thép xuống, các điều dưỡng viên cẩn thận luồn những dải đai bạt mềm mại quanh thân cá mặt trăng; {NO_HERO}.
@ don_dap
Một, hai, ba, nâng! Dưới sự điều khiển nhịp nhàng của kíp trực, khối sinh vật hai tấn từ từ được nhấc bổng lên không trung trong sự reo hò thán phục của toàn thể bệnh nhân trong sảnh! :: Khối cơ thể khổng lồ của {MOLA} lơ lửng trên không trung giữa sảnh bệnh viện, đôi mắt tròn xoe ngơ ngác nhìn đám đông bên dưới chớp chớp như đang đi du lịch; {NO_HERO}.
Sàn sảnh đón tiếp tạm thời được giải tỏa an toàn! Nhưng đừng vội mừng, vì ngay cạnh phòng mổ số hai, tiếng kêu thất thanh của một chú gián đang báo hiệu ca phẫu thuật thần kinh dị thường nhất trần đời vừa bắt đầu! :: {DOCTOR} lau mồ hôi trên trán, rảo bước chạy vội về phía phòng phẫu thuật thần kinh nơi có ánh đèn huỳnh quang màu xanh ngọc bích đang chiếu sáng."""

s06 = """# scene06 | PHẪU THUẬT NÃO | BỆNH NHÂN ONG BẮP CÀY NGỌC | Khoa Phẫu Thuật Não: Bác sĩ tí hon thôi miên gián | HAI MŨI TIÊM THẦN KINH VÀ ZOMBIE | mood=tram_bi_an
@ tram_bi_an
Cánh cửa phòng mổ thần kinh số hai mở ra trong một bầu không khí lạnh ngắt và tĩnh lặng đến gai người. :: Căn phòng mổ vô trùng sáng choang ánh đèn phẫu thuật, các khay dao mổ siêu vi sáng loáng xếp hàng ngay ngắn trên bàn inox; {NO_HERO}.
Trên bàn mổ chính bọc khăn vải xanh vô trùng, một cảnh tượng rùng rợn và kỳ quái làm bất kỳ ai chứng kiến cũng phải sởn gai ốc từ đầu đến chân! :: {DOCTOR} đeo kính hiển vi phẫu thuật phóng đại, cúi nhìn chăm chú vào bàn mổ; {NURSE} đứng nép một góc run rẩy ôm chặt tập hồ sơ bệnh án.
Một chú gián Mỹ khổng lồ dài năm xăng-ti-mét, to gấp sáu lần một con ong, đang đứng im phăng phắc như một pho tượng gỗ vô hồn! :: Một chú gián Mỹ màu nâu cánh gián to lớn đứng bất động trên tấm khăn mổ vô trùng, hai sợi râu dài buông thõng rũ rượi; {NO_HERO}.
Hai chiếc râu dài của nó bị cắt cụt một nửa, đôi mắt kép đờ đẫn mất hoàn toàn phản xạ trốn chạy hay phòng vệ tự nhiên! :: Cận cảnh đôi mắt kép màu đen đục vô hồn của chú gián, hoàn toàn không có bất kỳ phản xạ giật mình nào khi có bóng người lướt qua; {NO_HERO}.
Và đứng kiêu hãnh trên lưng chú gián khổng lồ là bệnh nhân số năm của chúng ta: Cô Ong Bắp Cày Ngọc Ampulex compressa! :: {WASP} toàn thân phát sáng màu xanh ngọc bích ánh kim lộng lẫy như một viên đá quý, sải chân dài thanh mảnh kiêu hãnh đứng trên lưng chú gián; {NO_HERO}.
Cô ong đang dùng chiếc vòi miệng tí hon của mình bình thản gặm nhấm vết cắt ở râu chú gián để hút dịch bạch huyết như đang thưởng thức một ly nước ngọt giải khát! :: Cận cảnh vòi miệng của ong bắp cày ngọc đang hút giọt dịch bạch huyết màu trắng trong suốt rỉ ra từ gốc râu chú gián; {NO_HERO}.
@cast co_tro_ly
Bác sĩ trưởng khoa ơi cứu em với! Con ong xanh lấp lánh kia nó vừa làm phép phù thủy biến con gián thành thây ma sống kìa! :: {NURSE} hai tay ôm mặt run lẩy bẩy, chỉ ngón tay vào chú gián to lớn đang đứng ngoan ngoãn như một chú cún con.
Con gián to gấp sáu lần con ong, chân cẳng khỏe như lực sĩ mà sao nó không thèm đá văng con ong ra để chạy trốn hả bác sĩ? :: {NURSE} ngạc nhiên tột cùng nhìn chú gián to lớn hoàn toàn đủ sức đè bẹp chú ong nhỏ bé nhưng lại đứng im chịu trận; {NO_HERO}.
Có phải con ong này biết thuật thôi miên tà đạo hay dùng bùa ngải gì không bác sĩ ơi? :: {NURSE} ngước nhìn bác sĩ với ánh mắt đầy khiếp hãi và tò mò cao độ; {NO_HERO}.
@ hao_hung
[laughter] Không hề có bùa ngải hay phép thuật phù thủy nào ở đây cả cô y tá thân mến! :: {DOCTOR} mỉm cười chỉnh lại độ nét của chiếc kính hiển vi phẫu thuật, say mê quan sát từng chi tiết giải phẫu tinh vi của cô ong ngọc bích.
Đây chính là nữ phẫu thuật viên thần kinh lỗi lạc và tàn nhẫn nhất trong toàn bộ lịch sử tiến hóa của giới côn trùng! :: {WASP} vươn đôi cánh mỏng trong suốt màu khói, ánh xanh lục bảo lấp lánh phản chiếu rực rỡ dưới ánh đèn mổ phẫu thuật; {NO_HERO}.
Loài ong bắp cày ngọc này không hề giết chết con gián, mà nó thực hiện một ca phẫu thuật não bộ hai giai đoạn với độ chính xác cơ học vượt xa tay nghề của các giáo sư ngoại thần kinh hàng đầu loài người! :: Sơ đồ giải phẫu hệ thần kinh của gián với các hạch thần kinh ngực và hạch thần kinh dưới thực quản phát sáng dưới tia tử ngoại; {NO_HERO}.
Hãy nhìn vào quy trình hai mũi tiêm thần kinh chết người mà nghiên cứu kinh điển của giáo sư Libersat công bố trên Tạp Chí Sinh Học Thực Nghiệm đã giải mã! :: {DOCTOR} giơ bản đồ giải phẫu thần kinh côn trùng lên trước ánh đèn, chỉ vào từng vị trí đâm kim chính xác đến từng mi-crô-mét.
@ don_dap
Mũi tiêm thứ nhất: Khi bắt gặp con gián, ong bắp cày lao tới vật ngửa con mồi ra và cắm ngập chiếc ngòi sắc bén vào hạch thần kinh ngực đầu tiên của con gián! :: Hình ảnh mô phỏng ong bắp cày dùng hàm kẹp chặt gián, uốn cong bụng cắm chiếc ngòi nhọn hoắt vào phần ngực dưới của con mồi; {NO_HERO}.
Mũi tiêm đầu tiên này chứa một lượng lớn chất dẫn truyền thần kinh ức chế GABA và các chất làm tê liệt cơ bắp tạm thời. :: Đồ họa hóa học hiển thị các phân tử nọc độc khóa chặt các thụ thể thần kinh vận động ở hai chân trước của con gián; {NO_HERO}.
Trong đúng hai phút đồng hồ, hai chân trước của con gián bị tê liệt hoàn toàn, khiến nó không thể giơ chân lên gạt đòn hay phản kháng được nữa! :: Con gián giãy giụa bất lực khi hai chân trước rũ liệt hoàn toàn, tạo điều kiện thuận lợi tuyệt đối cho mũi tiêm quyết định thứ hai; {NO_HERO}.
Và đây mới là đỉnh cao giải phẫu học làm rung chuyển giới y khoa: Mũi tiêm thứ hai xuyên thẳng qua lớp vỏ kitin cứng ở cổ, chọc sâu vào tận hạch thần kinh dưới thực quản bên trong não bộ con gián! :: Đồ họa cắt lớp hiển thị chiếc ngòi ong uốn lượn luồn lách qua các mô mềm ở cổ gián, đâm chính xác tuyệt đối vào hạch não điều khiển hành vi; {NO_HERO}.
Chiếc ngòi của ong được trang bị các cơ quan thụ cảm cơ học và hóa học siêu nhỏ, cho phép nó cảm nhận và định vị chính xác hạch não trong bóng tối tăm mù mịt bên trong hộp sọ con mồi! :: Đầu ngòi ong phóng đại hiển thị các sợi cảm biến nano đang dò tìm tín hiệu hóa học của mô não gián với độ sai lệch bằng không; {NO_HERO}.
@ tram_bi_an
Nọc độc của mũi tiêm thứ hai là một ly cocktail hóa sinh phức tạp bậc nhất tự nhiên, chứa các chất ức chế thụ thể dopamine và octopamine chuyên biệt! :: Các phân tử độc tố màu đỏ thẫm len lỏi phong tỏa hoàn toàn các thụ thể dopamine trong trung khu điều khiển vận động chủ động của não gián; {NO_HERO}.
Chất octopamine là chất kích hoạt phản xạ trốn chạy khi gặp nguy hiểm ở loài côn trùng. :: Đồ họa thần kinh hiển thị đường dẫn truyền tín hiệu phản xạ trốn chạy của gián bị cắt đứt hoàn toàn như sợi dây điện bị ngắt cầu dao; {NO_HERO}.
Khi bị nọc độc khóa chặt thụ thể này, con gián hoàn toàn mất đi ý chí sinh tồn và phản xạ tự vệ, biến thành một thây ma sống đúng nghĩa đen! :: Cận cảnh chú gián đứng im như pho tượng, dù có tiếng động lớn hay bị chạm vào người cũng không hề buồn nhúc nhích; {NO_HERO}.
Chú gián vẫn thở bình thường, tim vẫn đập, chân cẳng vẫn hoạt động tốt, nhưng động lực tự bước đi để cứu lấy bản thân đã bị xóa sổ tròn trăm phần trăm! :: Đồ họa sinh lý học hiển thị các chức năng sống cơ bản của gián duy trì bình thường nhưng mất hoàn toàn khả năng tự chủ vận động; {NO_HERO}.
Sau đó, cô ong cắt bớt hai chiếc râu dài của gián để uống dịch bạch huyết bù đắp năng lượng tiêu hao sau trận đấu vật căng thẳng! :: Cô ong dùng đôi hàm sắc như kéo cắt đứt ngọt ngào hai sợi râu của chú gián trước sự sững sờ của các bác sĩ; {NO_HERO}.
Rồi cô ong ngậm lấy phần gốc râu còn lại, dắt con gián to lớn lững thững đi theo mình về chiếc tổ ngầm dưới lòng đất như dắt một chú cún ngoan ngoãn đi dạo phố! :: Bức tranh miêu tả cô {WASP} nhỏ bé ngậm râu dắt chú gián khổng lồ ngoan ngoãn bước từng bước theo sau đi vào chiếc hang tối; {NO_HERO}.
Tại chiếc tổ đó, ong sẽ đẻ một quả trứng duy nhất lên bụng con gián, niêm phong cửa hang lại bằng đất đá. :: Ấu trùng ong bắp cày màu trắng ngà phát triển bên cạnh chú gián sống trong chiếc tổ ngầm kiên cố; {NO_HERO}.
Sau khi đẻ trứng xong, cô ong mẹ còn tỉ mỉ nhặt từng viên sỏi nhỏ và cành cây khô che phủ kín miệng hang để ngụy trang tuyệt đối trước các loài săn mồi khác! :: Chú {WASP} cần mẫn gắp từng hạt cát hạt sỏi nhỏ lấp kín lối vào căn hầm ngầm bí mật; {NO_HERO}.
@ hao_hung
Đó là sự tàn nhẫn lạnh lùng nhưng cũng là sự tinh vi cơ học tuyệt đối của tự nhiên: Giữ cho con mồi sống tươi nguyên suốt nhiều tuần lễ mà không cần tủ lạnh bảo quản! :: {DOCTOR} thở dài thán phục, gật đầu công nhận sự hoàn mỹ của cơ chế ký sinh thần kinh độc nhất vô nhị này.
Cô ong của chúng ta hôm nay nhập viện không phải vì bị bệnh, mà vì vô tình bay lạc vào phòng mổ bệnh viện qua lỗ thông gió trong khi đang dẫn giải con gián đi tìm tổ! :: {DOCTOR} mỉm cười nhìn cô ong ngọc bích đang nghiêng đầu làm duyên trên lưng chú gián.
Toàn bộ hệ thống ngòi tiêm và tuyến nọc độc của cô nàng hoạt động hoàn hảo tuyệt đối không tì vết, phản xạ vận động đạt điểm mười trên mười! :: {DOCTOR} dùng kính hiển vi soi kỹ phần bụng dưới của {WASP}, nơi chiếc ngòi thép thu gọn an toàn bên trong bao trùm kitin sáng bóng.
Các nhà dược lý học hiện đại đang nghiên cứu công thức nọc độc của ong bắp cày ngọc để điều chế các loại thuốc gây mê thần kinh thế hệ mới không gây nghiện! :: Mô hình phân tử hóa học của các hợp chất giảm đau thế hệ mới lấy cảm hứng từ nọc ong ngọc bích phát sáng trên màn hình máy tính; {NO_HERO}.
@ bi_hai
Thôi được rồi cô nàng phẫu thuật viên tí hon lộng lẫy ơi! Phòng mổ của tôi là nơi cứu người chứ không phải nơi cô mở lò đào tạo thây ma gián nhé! [laughter] :: {DOCTOR} bật cười lắc đầu, dùng một chiếc hộp mica trong suốt chuyên dụng nhẹ nhàng chụp lấy cả cô ong lẫn chú gián.
Chúng tôi sẽ chuyển cả hai bạn sang Viện Nghiên Cứu Côn Trùng Học Quốc Gia để các nhà thần kinh học tiếp tục học hỏi công thức chế tạo thuốc tê thần kinh từ cô nàng nhé! :: {NURSE} cẩn thận dán nhãn chuyển viện lên chiếc hộp mica, thở phào nhẹ nhõm khi tiễn được ca bệnh thần kinh rùng rợn này ra khỏi phòng mổ.
@ am_ap
Hồ sơ Khoa Phẫu Thuật Não hoàn tất xuất sắc! Giờ thì nghe kìa, tiếng máy bơm nước từ Khoa Hồi Sức Đại Dương báo hiệu bể ngâm cá mặt trăng hai tấn đã sẵn sàng! Toàn đội chạy nhanh nào! :: {DOCTOR} cởi áo choàng phẫu thuật, chạy vội về phía khu hồi sức cấp cứu đại dương."""

s07 = """# scene07 | HỒI SỨC CẤP CỨU | BỆNH NHÂN CÁ MẶT TRĂNG HAI TẤN | Khoa Hồi Sức: Bể ngâm nước muối sinh lý | BỘ NÃO BỐN GAM VÀ BA TRĂM TRIỆU TRỨNG | mood=nghiem_trang_gia
@ nghiem_trang_gia
Ùng oàng! Bùm! Khối cơ thể khổng lồ hai tấn của chú Cá Mặt Trăng Mola mola được cần cẩu hạ cánh an toàn xuống bể ngâm nước muối sinh lý dung tích năm mươi mét khối! :: Sóng nước màu xanh ngọc bích bắn tung tóe lên thành bể kính dày mười phân, bọt khí sủi tăm trắng xóa bao bọc quanh thân hình tròn dẹt khổng lồ của {MOLA}; {NO_HERO}.
Lực đẩy Ác-si-mét của dòng nước mặn lập tức nâng bổng khối cơ thể nặng ngàn cân lên một cách nhẹ nhàng như một chiếc lá trôi bồng bềnh. :: Khối cơ thể hai tấn trôi lơ lửng nhẹ nhàng giữa làn nước trong suốt, các áp lực cơ học đè nặng lên tim phổi được giải phóng hoàn toàn; {NO_HERO}.
Các đường ống sục khí oxy công suất lớn sủi bọt cuồn cuộn quanh các lá mang của chú cá, cung cấp nguồn dưỡng khí dồi dào tức thì. :: Hệ thống ống dẫn oxy sục bọt trắng xóa quanh hai nắp mang nhỏ xíu của cá mặt trăng, chú cá bắt đầu thở phập phồng nhịp nhàng; {NO_HERO}.
Tôi cùng kíp trực Khoa Hồi Sức Cấp Cứu Đại Dương bước lên cầu quan sát bằng kính chịu lực bắc ngang qua mặt bể để tiến hành thăm khám toàn diện. :: {DOCTOR} đứng trên cầu kính quan sát, tay cầm bảng ghi chép chỉ số sinh tồn; {NURSE} cầm chiếc máy đo nồng độ muối và nhiệt độ nước theo dõi sát sao.
Nhịp tim của chú cá qua máy theo dõi điện tâm đồ thủy sinh dao động ở mức ba mươi nhịp mỗi phút, vô cùng ổn định và đều đặn! :: Màn hình điện tâm đồ nhấp nháy những đường sóng P-Q-R-S màu xanh lá cây hiển thị nhịp tim ba mươi lần một phút nhịp nhàng; {NO_HERO}.
@cast co_tro_ly
Bác sĩ trưởng khoa ơi em vừa chạy xong bản quét cộng hưởng từ MRI toàn thân cho khối thịt hai tấn này! :: {NURSE} giơ tập phim chụp cộng hưởng từ MRI kích thước khổng lồ lên trước màn hình rọi sáng, vẻ mặt đầy bàng hoàng không tin vào mắt mình.
Em tìm mỏi cả mắt mà không thấy bóng hơi hay bong bóng cá ở đâu cả bác sĩ ơi! :: {NURSE} chỉ tay vào khoảng trống rỗng nơi đáng lẽ phải có bóng khí bơi lội của các loài cá thông thường; {NO_HERO}.
Và đây nữa nè: Hộp sọ của nó to bằng chiếc thùng phi mười lít, nhưng bộ não bên trong của nó... trời đất ơi, nó chỉ nhỏ bằng hạt đậu phộng thôi bác sĩ ơi! Có phải máy quét MRI của em bị lỗi kỹ thuật không ạ? :: {NURSE} mở to mắt chỉ vào chấm nhỏ xíu phát sáng màu cam nằm cô độc giữa khoang sọ khổng lồ của cá mặt trăng; {NO_HERO}.
@ don_dap
[laughter] Máy quét của cô hoàn toàn chính xác tròn trăm phần trăm không hề có một lỗi kỹ thuật nào cô y tá thân mến! :: {DOCTOR} bật cười giơ tấm phim chụp lên trước ánh sáng đèn soi, chỉ vào cấu trúc sọ não kỳ lạ của chú cá.
Chào mừng toàn thể kíp trực đến với nghịch lý giải phẫu vĩ đại nhất của đại dương bao la: Bệnh nhân sở hữu tỷ lệ não bộ trên trọng lượng cơ thể nhỏ nhất trong toàn bộ giới động vật có xương sống! :: {DOCTOR} chỉ đầu bút vào điểm sáng li ti của bộ não trên phim chụp MRI.
Một con cá mặt trăng trưởng thành nặng tới hai tấn tròn trĩnh, nhưng toàn bộ khối lượng bộ não của nó chỉ vỏn vẹn đúng... bốn gam! :: {BOARD} bật sáng con số 4 gam bên cạnh con số 2.000 kg với dấu chấm than đỏ chót biểu thị tỷ lệ một phần năm trăm ngàn không tưởng; {NO_HERO}.
Nghĩa là bộ não của nó chỉ chiếm một phần năm trăm ngàn tổng trọng lượng cơ thể! Nhỏ hơn cả bộ não của một con mèo con hay một chú chuột nhắt tí hon! :: Hình ảnh so sánh hạt đậu phộng nhỏ xíu đặt cạnh khối thịt hai tấn đồ sộ của cá mặt trăng; {NO_HERO}.
Thế nhưng với bộ não bốn gam đó, nó vẫn điều khiển thành công cỗ máy sinh học hai tấn vượt qua hàng ngàn hải lý đại dương suốt hàng chục năm ròng rã! :: Bản đồ vệ tinh hiển thị lộ trình di cư xuyên đại dương hàng chục ngàn cây số của các chú cá mặt trăng gắn máy định vị vệ tinh; {NO_HERO}.
@ hao_hung
Và tại sao nó lại không hề có bóng hơi để bơi lội như các loài cá thông thường? :: {DOCTOR} đặt câu hỏi đầy hào hứng nhìn về phía các bác sĩ nội trú đang chăm chú lắng nghe từng lời phân tích.
Bởi vì môi trường kiếm ăn chính của cá mặt trăng là vùng nước sâu tăm tối twilight zone ở độ sâu từ bốn trăm đến tận tám trăm mét dưới đáy biển! :: Bức tranh miêu tả vùng biển sâu thăm thẳm lạnh ngắt tăm tối nơi ánh sáng mặt trời không thể chiếu tới, chú {MOLA} đang bơi lội kiếm ăn giữa đàn sứa phát sáng; {NO_HERO}.
Ở độ sâu tám trăm mét, áp suất nước biển lên tới tám mươi át-mốt-phe, thừa sức bóp bẹp rúm bất kỳ chiếc bóng hơi nào trong chớp mắt! :: Hình ảnh mô phỏng quả bóng hơi bằng cao su bị áp lực nước sâu bóp nát vụn thành mảnh vụn nhỏ; {NO_HERO}.
Nếu có bóng hơi, cá mặt trăng sẽ không thể lao nhanh từ độ sâu tám trăm mét lên mặt nước mà không bị vỡ nội tạng do giảm áp đột ngột! :: Sơ đồ y học hiển thị hiện tượng thuyên tắc khí nguy hiểm nếu động vật có bóng hơi nổi lên quá nhanh từ đáy sâu; {NO_HERO}.
Vì vậy, tiến hóa đã thay thế toàn bộ bóng khí bằng một lớp sụn xơ gelatin dày tới bảy phân rưỡi nằm ngay dưới lớp da của nó! :: Bản vẽ cắt ngang lớp da cá mặt trăng hiển thị lớp mô liên kết gelatin xốp màu trắng ngà nhẹ hơn nước biển; {NO_HERO}.
Lớp mô gelatin kỳ diệu này có tỷ trọng gần như tương đương với nước biển, giúp con cá đạt trạng thái trôi nổi trung tính ở bất kỳ độ sâu nào mà không sợ áp suất nghiền nát! :: Chú cá mặt trăng trôi lơ lửng tự nhiên trong nước mà không cần tốn một chút năng lượng nào để duy trì độ sâu; {NO_HERO}.
@ tram_bi_an
Sau mỗi chuyến lặn sâu tám trăm mét xuống vùng nước băng giá bốn độ C để săn sứa, thân nhiệt của chú cá bị hạ xuống mức báo động nguy hiểm. :: Đồ thị đo thân nhiệt của cá mặt trăng lao dốc xuống vùng màu xanh băng giá bốn độ C sau chuyến lặn sâu; {NO_HERO}.
Đó là lý do tại sao nó phải bơi lên mặt biển, nằm nghiêng hoàn toàn thân hình dẹt hai mét của mình phơi nắng trên mặt nước như một chiếc đĩa bay tắm nắng! :: Chú {MOLA} nằm ngang trên mặt biển phẳng lặng như gương, ánh nắng vàng rực rỡ sưởi ấm toàn bộ thân hình tròn dẹt lấp lánh; {NO_HERO}.
Hành vi tắm nắng này giúp hấp thu tối đa năng lượng mặt trời để sưởi ấm lại các thớ cơ và mạch máu bị đông cứng dưới đáy sâu! :: Dòng nhiệt lượng màu đỏ ấm áp từ ánh nắng mặt trời thẩm thấu qua lớp da làm ấm các mạch máu nuôi tim và não bộ; {NO_HERO}.
Đồng thời, khi nằm phơi nắng trên mặt nước, các đàn chim biển và cá nhỏ sẽ bu lại rỉa sạch hơn bốn mươi loài ký sinh trùng bám trên da cho nó như một dịch vụ spa biển khơi miễn phí! :: Đàn mòng biển trắng muốt đậu lên thân cá mặt trăng đang nằm nổi trên mặt nước rỉa sạch các con rận biển bám trên da; {NO_HERO}.
Nhịp tim của cá mặt trăng khi lặn sâu chỉ khoảng hai mươi nhịp mỗi phút để tiết kiệm oxy tối đa giữa vùng nước thiếu dưỡng khí! :: Sơ đồ theo dõi nhịp tim lặn sâu của cá mặt trăng với nhịp đập chậm rãi tiết kiệm năng lượng tuyệt hảo; {NO_HERO}.
@ hao_hung
Chưa hết đâu nhé! Cá mặt trăng cái còn nắm giữ kỷ lục vô địch tuyệt đối về khả năng sinh sản trong toàn bộ vương quốc động vật có xương sống! :: {DOCTOR} giơ ngón tay cái lên tỏ vẻ thán phục đỉnh cao trước con số thống kê sinh học phi thường.
Mỗi lần sinh sản, một con cá mặt trăng mẹ có thể phóng thích vào đại dương tới ba trăm triệu quả trứng cùng một lúc! :: {BOARD} rực sáng con số 300.000.000 quả trứng với biểu tượng hàng ngàn tia sáng lấp lánh phát tán khắp đại dương; {NO_HERO}.
Khi mới nở, con non chỉ dài vỏn vẹn hai mi-li-mét, tròn xoe và có gai nhọn bao quanh trông như một chú cá nóc mini tí hon ngộ nghĩnh! :: Kính hiển vi hiển thị chú cá mặt trăng sơ sinh dài hai mi-li-mét có các gai nhọn bao quanh trông như một ngôi sao biển mini; {NO_HERO}.
Từ một chấm nhỏ hai mi-li-mét đó, nó lớn lên và tăng trọng lượng tới sáu mươi triệu lần để đạt kích thước khổng lồ hai tấn như bệnh nhân đang nằm trước mặt chúng ta! :: Sơ đồ tiến hóa kích thước từ ấu trùng hai mi-li-mét phóng đại vọt lên con cá khổng lồ dài ba mét nặng hai tấn; {NO_HERO}.
Sự gia tăng kích thước tới sáu mươi triệu lần này là kỷ lục tăng trưởng vĩ đại nhất trong toàn bộ thế giới động vật trên Trái Đất! :: Biểu đồ tăng trưởng dốc đứng hình tên lửa chứng minh sức sống mãnh liệt của loài cá mặt trăng qua hàng triệu năm sóng gió; {NO_HERO}.
@ am_ap
Chẩn đoán Khoa Hồi Sức Cấp Cứu Đại Dương: Bệnh nhân hoàn toàn khỏe mạnh, nhịp tim ổn định, bộ não bốn gam đang vận hành cỗ máy hai tấn ở hiệu suất tuyệt hảo! :: {DOCTOR} mỉm cười gật đầu hài lòng, đưa tay vỗ nhẹ vào chiếc vây lưng nhô lên khỏi mặt nước của chú {MOLA}.
Đơn thuốc cho bệnh nhân: Tiếp tục ngâm mình thư giãn trong bể nước muối sinh lý, bổ sung một bữa tiệc sứa biển tươi sống và chuẩn bị xe cẩu đưa anh chàng ra vịnh biển lúc rạng đông! [laughter] :: {DOCTOR} ký tên vào bệnh án số bốn, chú cá mặt trăng quẫy nhẹ hai chiếc vây làm bọt nước tung tóe như một lời cảm ơn ngây ngô.
Hai giờ bốn mươi phút sáng! Chúng ta đã vượt qua được nửa chặng đường của ca trực đêm kinh hoàng! Toàn đội chuyển ngay sang Khoa Hộp Sọ và Răng Hàm Mặt để xử lý ca bệnh nanh dài đâm trán! :: {DOCTOR} cùng y tá rảo bước rời khỏi khu hồi sức đại dương, hướng về phía phòng khám nha khoa chuyên dụng."""

print("Checking and writing scenes 01 to 07...")
for name, content in [('s01.md', s01), ('s02.md', s02), ('s03.md', s03), ('s04.md', s04), ('s05.md', s05), ('s06.md', s06), ('s07.md', s07)]:
    total, parts = lint_check(content, name)
    (content_dir / name).write_text(content, encoding='utf-8')
    print(f"  {name}: {total} chars | {len(parts)} parts -> OK")
print("Part 1 complete.")
