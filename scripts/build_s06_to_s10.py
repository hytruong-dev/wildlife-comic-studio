# build_s06_to_s10.py
from pathlib import Path

CONTENT = Path("projects/mega-05-phong-cap-cuu-tao-hoa/content")

def write_file(filename, content):
    p = CONTENT / filename
    p.write_text(content.strip() + "\n", encoding="utf-8")
    print(f"Generated {filename}: {len(content)} chars")

# ==============================================================================
# S06: KHOA NGOẠI THẦN KINH: BÁC SĨ THỰC TẬP ONG BẮP CÀY NGỌC
# ==============================================================================
s06 = """# scene06 | PHẪU THUẬT NÃO | BÁC SĨ ONG BẮP CÀY NGỌC | Khoa Ngoại Thần Kinh: Dao mổ biến thành zombie | HAI PHÁT CHÍCH THẦN KINH NÃO BỘ | mood=tram_bi_an
@ tram_bi_an
Đèn phòng mổ Khoa Ngoại Thần Kinh bật sáng rực rỡ. Không khí vô trùng lạnh lẽo bao trùm căn phòng. :: Đèn chùm phẫu thuật hình tròn sáng lóa chiếu xuống bàn mổ inox sáng bóng, {DOCTOR} đứng bên cạnh đeo khẩu trang y tế và găng tay cao su.
Nhưng đứng đối diện với tôi trên bàn mổ không phải là một bệnh nhân nằm chờ cấp cứu, mà là một sinh vật đang cầm một chiếc dao mổ siêu nhỏ! :: Trên khay inox vô trùng, {WASP} màu xanh ngọc bích phát sáng ánh kim loại đang giơ chiếc dao mổ vi phẫu thuật lên ngắm nghía, ánh mắt sắc lẹm đầy tự tin.
Đó là Ong Bắp Cày Ngọc, sát thủ thần kinh khét tiếng nhất trong thế giới côn trùng nhiệt đới! :: Cận cảnh thân hình thon thả óng ánh sắc xanh lục và tím biếc của {WASP}, đôi cánh mỏng trong suốt khẽ rung rinh phát ra tiếng vo ve êm ái; {NO_HERO}.
@cast co_tro_ly
Bác sĩ ơi em đưa nó vào đây để khám vết thương ở cánh, thế mà nó vừa thấy bộ dao kéo mổ não là nó giật lấy rồi đòi tự tay thực hiện ca phẫu thuật tiếp theo! :: {NURSE} đứng ở góc phòng, tay cầm khay gạc y tế che nửa mặt, giọng run run chỉ về phía cô ong bắp cày ngọc.
@ hao_hung
[laughter] Hãy cẩn thận đấy cô y tá! Đừng bao giờ đánh giá thấp tay nghề của nữ bác sĩ ngoại thần kinh tàn bạo nhất hành tinh này! :: {DOCTOR} kéo khẩu trang xuống cằm, mỉm cười cúi xuống quan sát chiếc vòi chích nọc nhọn hoắt như kim tiêm vi mô của cô ong.
Trong khi các bác sĩ loài người phải mất mười năm học đại học và dùng kính hiển vi điện tử để mổ não, thì cô nàng này đã là bậc thầy phẫu thuật thần kinh bẩm sinh từ hàng triệu năm trước! :: Hình ảnh minh họa so sánh chiếc kim tiêm y tế hiện đại với chiếc vòi chích nọc siêu tinh vi của ong bắp cày ngọc dưới kính hiển vi điện tử; {NO_HERO}.
Mục tiêu ưa thích của nó là những con gián nhà to xác gấp ba lần cơ thể nó, sở hữu tốc độ chạy trốn cực nhanh và bộ giáp chitin kiên cố. :: Một chú gián nhà to lớn đang bò nhanh trên sàn đất rừng, giơ hai râu dài dò đường cảnh giác cao độ; {NO_HERO}.
@ don_dap
Để khuất phục con mồi khổng lồ này, ong bắp cày ngọc thực hiện một chuỗi phẫu thuật hai bước chuẩn xác đến từng phần nghìn mi-li-mét! :: Sơ đồ giải phẫu hệ thần kinh của gián với các hạch thần kinh ngực và hạch não bộ phát sáng màu vàng cam; {NO_HERO}.
Bước thứ nhất: ong lao xuống chớp nhoáng, chích một mũi nọc cực độc vào hạch thần kinh ngực của con gián. :: {WASP} bổ nhào xuống lưng gián, cong đuôi chích chính xác mũi kim đầu tiên vào khớp ngực trước của con mồi; {NO_HERO}.
Mũi tiêm đầu tiên này làm tê liệt hoàn toàn hai chân trước của con gián trong vòng hai đến ba phút, tước bỏ mọi khả năng chống trả hoặc vùng vẫy! :: Con gián ngã quỵ xuống đất, hai chân trước mềm oặt co giật nhẹ nhưng các chân sau vẫn còn cử động được; {NO_HERO}.
@ tram_bi_an
Và đây mới là đỉnh cao rùng rợn của nghệ thuật phẫu thuật thần kinh: Bước thứ hai! :: {DOCTOR} chỉ tay lên màn hình phóng đại cấu trúc não bộ côn trùng đang hiển thị trên tường phòng mổ.
Ong bắp cày ngọc không hề giết chết con gián. Nó từ từ định vị đầu con mồi, luồn chiếc vòi chích xuyên qua lớp vỏ sọ cứng ngắc! :: Cận cảnh chiếc kim nọc của ong đâm xuyên qua khớp cổ đi thẳng vào trong hộp sọ tí hon của gián; {NO_HERO}.
Nghiên cứu của giáo sư Gal và Libersat năm 2010 đã làm chấn động giới y khoa thế giới: chiếc vòi của ong chứa các thụ thể cơ học và hóa học tinh vi giúp nó tự dò đường trong mô não gián! :: Đồ họa hiển vi 3D mô phỏng đầu kim nọc của ong rẽ qua các mô não, phát hiện đúng vị trí hạch não dưới thực quản; {NO_HERO}.
Nó tiêm thẳng một hỗn hợp độc tố thần kinh cực mạnh vào hạch não dưới thực quản, nơi kiểm soát phản xạ vận động chủ động của con gián! :: Dòng nọc độc màu xanh ngọc bích tỏa ra phong tỏa các thụ thể dopamine và octopamine trong hạch não gián; {NO_HERO}.
@ hao_hung
Kết quả của ca đại phẫu não bộ này là gì? Con gián hoàn toàn không bị liệt cơ! Hệ thống cơ bắp của nó vẫn hoạt động hoàn hảo một trăm phần trăm! :: Con gián đứng dậy trên sáu chân, thân thể nguyên vẹn nhưng hai mắt mờ đục vô hồn như một cái xác không hồn; {NO_HERO}.
Nếu bạn ném nó xuống nước, nó vẫn bơi thoăn thoắt để thoát thân; nhưng ở trên cạn, nó đã mất sạch hoàn toàn ý chí chạy trốn và phản xạ tự vệ! :: Hình ảnh con gián đứng yên ngoan ngoãn cúi đầu, để mặc chú {WASP} cắn đứt một nửa sợi râu dài rồi nắm lấy râu dắt đi như dắt một chú cún cưng! [laughter]
Con gián đã chính thức biến thành một thây ma sống, một zombie ngoan ngoãn tự nguyện bước vào hang tối để làm thức ăn tươi sống nuôi ấu trùng ong suốt mười ngày đêm! :: {WASP} dắt con gián bước vào một chiếc hang ngầm dưới lòng đất, bên cạnh là một quả trứng nhỏ xíu được đẻ dính chặt trên chân gián; {NO_HERO}.
@ am_ap
Báo cáo Khoa Ngoại Thần Kinh: Kỹ thuật mổ não của bệnh nhân đạt cấp độ giáo sư hàng đầu thế giới! :: {DOCTOR} vỗ tay khen ngợi, cẩn thận thu lại bộ dao kéo y tế và đưa cho cô ong một ống mật hoa ngọt ngào làm phần thưởng.
Tôi đề nghị tuyển dụng cô nàng này làm bác sĩ phẫu thuật danh dự của bệnh viện ngay sau ca trực đêm nay! :: {DOCTOR} mỉm cười ký tên vào hồ sơ bệnh án số sáu, vẫy tay chào cô ong ngọc đang say sưa nhấm nháp mật hoa.
Giờ thì mời toàn đội di chuyển khẩn cấp sang Khoa Tim Mạch và Hồi Sức Cấp Cứu! Một ca ngừng tim khổng lồ hai tấn đang báo động đỏ trên máy monitor! :: {DOCTOR} bước nhanh ra khỏi phòng mổ, hướng thẳng về phía phòng hồi sức tích cực ICU đang réo chuông liên hồi.
"""

# ==============================================================================
# S07: KHOA TIM MẠCH & HỒI SỨC: BỆNH NHÂN CÁ MẶT TRĂNG
# ==============================================================================
s07 = """# scene07 | HỒI SỨC CẤP CỨU | BỆNH NHÂN CÁ MẶT TRĂNG | Khoa Tim Mạch: Khối thịt hai tấn giả chết | MÁY MONITOR ECG BÁO ĐỘNG ĐỎ | mood=nghiem_trang_gia
@ nghiem_trang_gia
Tít... tít... tít... Tiếng chuông cảnh báo ngừng tuần hoàn của máy monitor điện tâm đồ réo vang inh ỏi khắp hành lang Khoa Hồi Sức Cấp Cứu! :: Phòng hồi sức cấp cứu ICU với ánh đèn xanh lam lạnh lẽo, màn hình monitor ECG trên tường hiển thị đường sóng nhịp tim màu đỏ chạy chậm chạp từng nhịp một.
Trước mặt chúng tôi là một khối sinh vật khổng lồ choán hết ba phần tư diện tích phòng cấp cứu: một chú Cá Mặt Trăng nặng tới hai tấn! :: {MOLA} nằm bẹp dí trên chiếc giường sắt gia cố đặc biệt, thân hình dẹt mỏng khổng lồ hình chiếc đĩa tròn màu xám bạc, đôi mắt to tròn ngơ ngác vô cảm nhìn lên trần nhà; {DOCTOR} đang cầm hai bản điện cực sốc tim.
Toàn bộ phần thân sau của con cá bị cắt cụt lủn không hề có cuống đuôi hay vây đuôi cá như bình thường, thay vào đó là một thùy da lượn sóng kỳ dị gọi là clavus. :: Cận cảnh phần đuôi cụt lủn của cá mặt trăng với dải thùy da clavus dày cộp viền quanh mép sau cơ thể; {NO_HERO}.
@cast co_tro_ly
Bác sĩ ơi tim nó đập có mười nhịp một phút! Thân nhiệt lạnh ngắt có bốn độ C! Nó nằm im lìm không cử động, chuẩn bị sốc điện cấp cứu nhanh lên bác sĩ ơi! :: {NURSE} run rẩy cầm hai bản cực sốc tim đưa cho bác sĩ, đồng hồ đo nhịp tim trên monitor nhảy số đỏ chót báo động nguy kịch.
@ don_dap
Tất cả tránh ra! Chuẩn bị sốc điện ba trăm jun! Một, hai, ba... khoan đã! Bỏ bản cực sốc điện xuống ngay! :: {DOCTOR} giơ hai tay ngăn cản các y tá, mắt nhìn chằm chằm vào biểu đồ dòng máu và nhãn cầu của chú cá đang khẽ đảo tròn.
Con cá này không hề bị ngừng tim! Nó đang nằm sưởi nắng đấy các đồng nghiệp ạ! [laughter] :: {DOCTOR} thở hắt ra một hơi dài, đặt hai bản cực sốc tim lại lên giá đỡ rồi nhẹ nhàng xoa tay lên lớp da dày sần sùi của chú cá.
Hãy nhìn vào nhiệt kế y tế mà xem: bốn độ C! Đây là nhiệt độ đặc trưng của vùng biển sâu tám trăm mét dưới đáy đại dương tối tăm! :: Đồ thị độ sâu đại dương hiển thị hành trình lặn thẳng đứng của cá mặt trăng từ mặt biển xuống vùng nước sâu thăm thẳm tám trăm mét; {NO_HERO}.
@ hao_hung
Mặc dù trông bề ngoài như một khối thịt lười biếng trôi nổi vô phương hướng, nhưng Cá Mặt Trăng thực chất là một thợ lặn đại dương vô cùng dũng mãnh! :: {MOLA} bơi giữa làn nước biển sâu tối đen, hai chiếc vây lưng và vây hậu môn dài ngoằng quạt nhịp nhàng đẩy khối thân hai tấn tiến về phía trước; {NO_HERO}.
Món ăn ưa thích duy nhất của nó là sứa biển, một loài thức ăn chứa tới chín mươi tám phần trăm là nước và cực kỳ nghèo nàn calo. :: Hàng đàn sứa biển trong suốt phát sáng lơ lửng dưới tầng nước sâu, {MOLA} mở chiếc miệng tròn nhỏ như chiếc mỏ chim hút từng con sứa vào bụng; {NO_HERO}.
Để duy trì được khối cơ thể hai tấn khổng lồ này, mỗi ngày chú cá phải lặn xuống vùng nước sâu băng giá bốn độ C hàng chục lần, nuốt chửng hàng trăm cân sứa biển! :: Dạ dày khổng lồ của cá mặt trăng chứa đầy dịch nhầy và các mảnh sứa biển đang được co bóp tiêu hóa chậm rãi; {NO_HERO}.
@ tram_bi_an
Nghiên cứu gắn chip theo dõi của tiến sĩ Nakamura năm 2015 đã hé lộ một hành vi sinh tồn phi thường: :: {DOCTOR} kẹp bản báo cáo vệ tinh đại dương lên bảng kẹp bệnh án, chỉ vào đường biểu diễn thân nhiệt của cá mặt trăng.
Sau nhiều giờ đồng hồ lặn ngụp dưới đáy biển lạnh giá, thân nhiệt của con cá giảm sâu xuống mức nguy hiểm, làm chậm toàn bộ các phản xạ thần kinh và tuần hoàn máu. :: Hình ảnh đồ họa mô phỏng dòng máu lạnh ngắt chảy chậm chạp qua các mạch máu lớn của cá mặt trăng; {NO_HERO}.
Lúc này, nó buộc phải bơi ngược lên tầng mặt biển, nghiêng toàn bộ cơ thể dẹt hai tấn nằm phẳng lì trên mặt nước như một chiếc đĩa nổi! :: Trên mặt biển xanh ngắt đầy nắng ấm, chú {MOLA} nằm ngửa một bên sườn phơi mình dưới ánh mặt trời rực rỡ; {NO_HERO}.
Diện tích bề mặt khổng lồ hấp thu tối đa ánh nắng mặt trời, sưởi ấm lại dòng máu lạnh giá và phục hồi thân nhiệt trước khi bắt đầu chuyến lặn tiếp theo! :: Các tia nắng mặt trời màu vàng ấm áp chiếu rọi làm tăng nhiệt độ lớp mỡ dưới da cá mặt trăng, nhịp tim trên monitor bắt đầu tăng dần lên; {NO_HERO}.
@ hao_hung
Và chưa hết đâu! Bệnh nhân này còn nắm giữ một kỷ lục vô tiền khoáng hậu trong toàn bộ giới động vật có xương sống trên hành tinh: :: {BOARD} bật sáng con số 300 triệu trứng rực rỡ bên cạnh biểu tượng sinh sản đại dương; {NO_HERO}.
Một con cá mặt trăng cái trưởng thành có thể đẻ tới ba trăm triệu quả trứng trong một lần sinh sản duy nhất! Nhiều hơn bất kỳ loài sinh vật nào từng bước chân lên bàn khám của chúng ta! :: Hàng triệu hạt trứng li ti lấp lánh như bụi sao trôi dạt trong làn nước biển bao la; {NO_HERO}.
Từ một ấu trùng bé xíu chỉ dài hai mi-li-mét bơi lội ngây thơ, nó đã tăng trưởng khối lượng cơ thể lên tới hơn sáu mươi triệu lần để đạt mốc hai tấn như ngày hôm nay! :: Hình ảnh ấu trùng cá mặt trăng nhỏ xíu có gai nhọn xung quanh biến đổi dần thành khối đĩa khổng lồ hai tấn; {NO_HERO}.
@ am_ap
[laughter] Chẩn đoán Khoa Hồi Sức Cấp Cứu: Bệnh nhân hoàn toàn tỉnh táo, chỉ bị hạ thân nhiệt sinh lý sau ca làm việc vất vả dưới đáy biển sâu! :: {DOCTOR} xé một tờ đơn thuốc dặn y tá: Bật đèn sưởi hồng ngoại công suất lớn trong phòng khám và cho bệnh nhân nghỉ ngơi phơi nắng ấm áp!
Được sưởi ấm, đôi mắt chú cá tròn xoe chớp chớp vẻ khoan khoái, nhịp tim trên máy monitor trở về mức ổn định bình thường. Ca cấp cứu tim mạch thành công mỹ mãn! :: {DOCTOR} tắt tiếng còi báo động của máy monitor, mỉm cười gật đầu chào bệnh nhân hai tấn rồi rảo bước sang Khoa Hộp Sọ và Nha Khoa Dị Tật.
"""

# ==============================================================================
# S08: KHOA HỘP SỌ & NHA KHOA DỊ TẬT: BỆNH NHÂN LỢN BABIRUSA
# ==============================================================================
s08 = """# scene08 | NHA KHOA DỊ TẬT | BỆNH NHÂN LỢN BABIRUSA | Khoa Hộp Sọ: Nanh dài tự đâm thủng trán | BỐN CHIẾC NANH CONG BỐN MƯƠI PHÂN | mood=hao_hung
@ hao_hung
Mời bệnh nhân số năm vào ghế nha khoa! Một ca bệnh răng hàm mặt dị thường đến mức làm các nha sĩ lành nghề nhất cũng phải toát mồ hôi hột! :: {DOCTOR} đứng bên cạnh chiếc ghế nha khoa chuyên dụng có đèn rọi sáng rực rỡ, {BABIRUSA} đang ngượng ngùng bước vào phòng khám.
Đó là Lợn Hươu Babirusa đến từ những cánh rừng nhiệt đới trên đảo Sulawesi thuộc Indonesia xa xôi. :: Cận cảnh gương mặt da xám nhăn nheo của {BABIRUSA}, nổi bật là bốn chiếc răng nanh khổng lồ cong vút dị thường nhô ra ngoài; {NO_HERO}.
Hãy nhìn vào hàm răng của anh chàng này mà xem! Đây không phải là răng nanh mọc bình thường, mà là một sự nổi loạn giải phẫu hoàn toàn đi ngược lại mọi quy luật tự nhiên! :: {DOCTOR} dùng kẹp nha khoa nhẹ nhàng nâng môi trên của bệnh nhân để kiểm tra chân răng.
Hai chiếc răng nanh hàm dưới mọc chìa ra ngoài mép môi nhọn hoắt như hai lưỡi gươm ngắn đã đủ đáng sợ rồi. :: Bản chụp X-quang xương hàm dưới của lợn babirusa với hai chiếc răng nanh cắm sâu vào xương hàm vững chắc; {NO_HERO}.
@ tram_bi_an
Nhưng điều làm cả giới y học kinh ngạc tột cùng lại nằm ở hai chiếc răng nanh của hàm trên! :: {DOCTOR} chỉ đầu kẹp y tế vào phần sống mũi của chú lợn, nơi hai chiếc nanh trên đâm xuyên qua lớp da mặt.
Thay vì mọc chúc xuống dưới để cắn xé thức ăn như loài lợn rừng hay hổ báo, hai chiếc răng nanh trên này lại mọc ngược hướng lên trên! :: Sơ đồ giải phẫu 3D hiển thị mầm răng nanh hàm trên xoay ngược một trăm tám mươi độ trong xương hàm; {NO_HERO}.
Khi bắt đầu phát triển, chúng đâm xuyên thẳng qua vòm miệng, xuyên thủng lớp da sống mũi của chính con lợn rồi uốn cong ngược về phía sau trán! :: Hình ảnh mô phỏng quá trình hai chiếc nanh nhọn hoắt xuyên thủng lớp da thịt sống mũi mọc trồi lên không trung; {NO_HERO}.
Chiếc nanh cong vút này có thể đạt chiều dài kỷ lục lên tới bốn mươi xăng-ti-mét, tạo thành một vòng cung hoàn mỹ ngay trước trán hộp sọ! :: {BOARD} hiển thị con số 40 cm cùng hình vẽ chiếc nanh cong vút phát sáng vàng kim; {NO_HERO}.
@cast co_tro_ly
Bác sĩ ơi em chụp CT sọ não cho nó mà em run tay quá! Đầu nhọn của cái nanh nó cong sát vào xương trán rồi! Có khi nào nó tự đâm thủng sọ não tự sát không bác sĩ? :: {NURSE} cầm tấm phim chụp cắt lớp vi tính CT hộp sọ giơ lên trước hộp đèn sáng, vẻ mặt đầy lo âu sợ hãi.
@ don_dap
Câu hỏi của cô y tá hoàn toàn có cơ sở khoa học đàng hoàng! Nghiên cứu của nhà nhân chủng học Colin Groves năm 1980 đã ghi nhận những trường hợp cá biệt ngoài tự nhiên: :: {DOCTOR} kẹp tấm phim CT sọ não lên bảng đèn, dùng bút dạ đỏ khoanh tròn khoảng cách giữa đầu nanh và xương trán.
Ở những con lợn hươu đực sống quá thọ trong điều kiện nuôi nhốt hoặc hoang dã, răng nanh của chúng không ngừng mọc dài ra trong suốt cuộc đời. :: Bản vẽ giải phẫu hộp sọ lợn babirusa cổ đại cho thấy đầu răng nanh cong chạm vào bề mặt xương trán; {NO_HERO}.
Nếu độ cong của nanh quá hẹp, chóp nanh sắc nhọn có thể chạm vào xương trán, chèn ép mô sọ và thậm chí xuyên thủng hộp sọ gây tổn thương não bộ nghiêm trọng! :: Hình ảnh quét 3D hộp sọ hiển thị áp lực tiếp xúc giữa chóp răng nanh và bản xương ngoài của hộp sọ; {NO_HERO}.
@ hao_hung
Vậy tại sao tiến hóa lại ban tặng cho loài lợn này một vũ khí tự sát nguy hiểm đến mức này? :: {DOCTOR} khoanh tay trước ngực, đặt câu hỏi tu từ nhìn thẳng về phía các bác sĩ nội trú đang lắng nghe say mê.
Câu trả lời nằm ở quy luật chọn lọc giới tính khốc liệt suốt hàng triệu năm qua! :: Cảnh hai chú lợn babirusa đực đứng thẳng bằng hai chân sau giữa rừng nhiệt đới, dùng mõm và nanh gạt nhau trong cuộc chiến giành bạn tình; {NO_HERO}.
Cặp nanh cong vút trên mặt không dùng để đào bới hay săn mồi, mà là một chiếc khiên bảo vệ đôi mắt và cổ họng của con đực trước những cú cắn của đối thủ! :: Đồ họa chuyển động chậm mô phỏng chiếc nanh trên gạt phăng cú đâm từ nanh dưới của đối thủ bảo vệ vùng mắt nhạy cảm; {NO_HERO}.
Đồng thời, con đực nào sở hữu cặp nanh dài và cong hoàn mỹ nhất sẽ chứng minh cho con cái thấy nó có bộ gen kiên cường và sức sống bền bỉ phi thường! :: Chú {BABIRUSA} đực kiêu hãnh ngẩng cao đầu khoe cặp nanh uốn lượn dưới ánh hoàng hôn rừng nhiệt đới; {NO_HERO}.
@ am_ap
[laughter] May mắn thay cho bệnh nhân của chúng ta hôm nay: chóp nanh vẫn cách xương trán tận hai xăng-ti-mét rưỡi, hoàn toàn an toàn và chưa cần phải mài bớt! :: {DOCTOR} mỉm cười dùng thước đo y tế kiểm tra khoảng cách, vỗ nhẹ vào bờ vai dày dặn của chú {BABIRUSA}.
Tôi chỉ cần vệ sinh sạch sẽ vùng chân răng xuyên qua sống mũi và bôi một lớp thuốc sát trùng nhẹ là anh chàng có thể tự tin đi tìm bạn gái được rồi! :: {DOCTOR} dùng tăm bông thấm thuốc sát trùng màu vàng lau nhẹ chân răng cho chú lợn, chú lợn híp mắt kêu ụt ịt tỏ vẻ hài lòng.
Hồ sơ Khoa Nha Khoa Dị Tật hoàn tất! Bệnh nhân sở hữu nụ cười độc nhất vô nhị hành tinh được phép xuất viện! :: {DOCTOR} đóng dấu kiểm định chất lượng lên bệnh án số năm, quay sang quầy tiếp tân tiếp tục ca trực đêm.
"""

# ==============================================================================
# S09: PHÒNG CHỜ CẤP CỨU HỖN LOẠN #2 (INTERLUDE HÀI)
# ==============================================================================
s09 = """# scene09 | PHÒNG CHỜ NÁO LOẠN | CƠN MƯA KIM TIÊM | Phòng Chờ Cấp Cứu #2: Ba mươi ngàn mũi kim tiêm | NHÍM LÔNG NHỌN RẢI CHÔNG HÀNH LANG | mood=bi_hai
@ bi_hai
[sigh] Ba giờ ba mươi phút sáng. Cơn buồn ngủ bắt đầu kéo sụp hai mí mắt của tôi xuống, thì một tiếng thét thất thanh lại vang lên từ phía cuối hành lang! :: {DOCTOR} đang ngồi ghi chép bệnh án tại quầy trực thì giật mình đánh rơi chiếc bút bi, tiếng kêu la hoảng hốt vọng lại từ sảnh chờ.
Ái da! Cứu tôi với! Có ai rải chông sắt khắp hành lang bệnh viện thế này! :: {NURSE} một tay ôm một bên chân đang co lên nhảy lò cò, dưới đế dép cao su cắm chi chít năm sáu chiếc gai nhọn trắng đen; {NO_HERO}.
Thủ phạm không ai khác chính là chú Nhím Lông Nhọn Bắc Mỹ, đang lững thững đi dạo cạnh các dãy ghế ngồi, vừa đi vừa cọ cọ chiếc lưng béo tròn vào mép tường! :: {PORCUPINE} béo ú tròn xoe như quả bóng gai, vẻ mặt ngây thơ vô tội đang gặm dở một khúc gỗ mục của chiếc ghế băng bệnh viện; {NO_HERO}.
@ don_dap
Đứng yên! Tất cả nhân viên và bệnh nhân đứng yên tại chỗ không được bước thêm một bước nào! :: {DOCTOR} cầm chiếc đèn pin y tế bật sáng quét dọc sàn nhà, ánh sáng rọi lên hàng chục chiếc gai nhọn cắm lởm chởm trên sàn gạch men như một bãi mìn chông; {NO_HERO}.
Mọi người nghe cho rõ đây: đừng có ai dại dột dùng tay không để nhổ những chiếc gai này ra! :: {DOCTOR} nghiêm giọng cảnh báo, dùng một chiếc kẹp y tế chuyên dụng gắp nhẹ một chiếc gai nhọn lên đưa vào dưới ánh đèn soi.
Nhiều người lầm tưởng rằng nhím có khả năng bắn gai như phi tiêu trong phim hoạt hình. Điều đó hoàn toàn sai sự thật! :: Hình ảnh biếm họa chú nhím bắn gai vèo vèo bị gạch một dấu chéo đỏ to tướng biểu thị tin đồn sai lệch; {NO_HERO}.
Nhím không hề biết bắn gai. Nhưng cơ chế tháo rời lông gai của nó thì tinh vi và nguy hiểm hơn súng đạn gấp trăm lần! :: Cận cảnh gốc nang lông của nhím gắn hờ hững vào lớp da, chỉ cần một va chạm nhẹ là gốc gai lập tức tách rời khỏi cơ thể con nhím; {NO_HERO}.
@ tram_bi_an
Toàn bộ cơ thể của một con nhím lông nhọn Bắc Mỹ được bao bọc bởi hơn ba mươi ngàn chiếc lông gai sắc bén! :: {BOARD} bật sáng con số 30.000 chiếc gai rực rỡ bên cạnh hình ảnh đồ họa chiếc lông nhím; {NO_HERO}.
Mỗi chiếc gai thực chất là một sợi lông biến tính rỗng ruột, nhẹ nhưng vô cùng cứng cáp nhờ cấu trúc vách xốp bên trong. :: Bản vẽ cắt ngang sợi lông nhím hiển thị cấu trúc tổ ong xốp bên trong giúp tăng độ cứng và giảm trọng lượng tối đa; {NO_HERO}.
Và đây là bí mật khủng khiếp nhất khiến các bác sĩ ngoại khoa phải rùng mình: phần chóp nhọn của mỗi chiếc gai! :: Kính hiển vi điện tử phóng đại chóp nhọn của chiếc gai nhím lên hàng nghìn lần, làm lộ ra một cấu trúc cơ học đáng sợ; {NO_HERO}.
Ở phần đầu của mỗi chiếc gai có chứa tới bảy trăm đến tám trăm chiếc vi ngạnh ngược siêu nhỏ xếp tầng tầng lớp lớp như vảy cá! :: Hàng trăm chiếc vảy ngạnh ngược sắc lẹm nhô ra hướng về phía sau như những chiếc lưỡi câu mini đan kết dày đặc; {NO_HERO}.
@ don_dap
Nghiên cứu của tiến sĩ Cho công bố trên tạp chí PNAS danh tiếng năm 2012 đã đo đạc chính xác lực tác động cơ học này: :: {DOCTOR} giơ bản đồ thị lực kéo và lực đâm của lông nhím lên trước mặt toàn thể y bác sĩ.
Khi đâm vào da thịt, các vi ngạnh ngược này nằm ép sát vào thân gai, giúp giảm tới năm mươi tư phần trăm lực đâm so với một chiếc kim tiêm y tế thông thường! :: Mũi tên đồ họa màu xanh mô phỏng chiếc gai xuyên ngọt ngào qua lớp da với lực cản cực thấp; {NO_HERO}.
Nhưng một khi đã cắm sâu vào trong cơ thịt, các vi ngạnh này lập tức xòe bung ra như những chiếc mỏ neo mini! :: Khi có lực kéo ngược ra ngoài, hàng trăm chiếc vảy ngạnh lập tức móc chặt vào các sợi cơ thịt xung quanh; {NO_HERO}.
Lực cần thiết để rút chiếc gai ra tăng vọt lên gấp ba lần so với lực đâm vào, gây đau đớn dữ dội và xé rách các mô xung quanh nếu giật mạnh! :: Đồ thị lực kéo nhảy vọt lên đỉnh đỏ rực, mô phỏng cảm giác đau đớn khi cố tình giật chiếc gai ra bằng tay không; {NO_HERO}.
@ hao_hung
Thậm chí, nếu không được gắp ra đúng kỹ thuật, sự co bóp tự nhiên của các thớ cơ sẽ khiến chiếc gai tự động di chuyển sâu hơn vào trong cơ thể mỗi ngày vài mi-li-mét! :: Sơ đồ y học minh họa chiếc gai nhím tự trườn sâu vào mô mỡ theo nhịp co bóp của cơ bắp; {NO_HERO}.
Nên cô y tá hãy ngồi yên trên ghế để tôi dùng kìm chuyên dụng xoay nhẹ góc bốn mươi lăm độ rồi rút dứt khoát ra nhé! :: {DOCTOR} quỳ một chân xuống, thao tác khéo léo dùng kìm kẹp từng chiếc gai cắm trên đế dép và gấu quần của y tá gắp ra an toàn.
Tách! Chiếc gai cuối cùng đã được đưa vào khay nhôm vô trùng. Sảnh phòng chờ thở phào nhẹ nhõm như vừa vượt qua một bãi mìn sinh học! [laughter] :: {NURSE} xoa xoa gấu quần thở phào, các bệnh nhân xung quanh vỗ tay hoan hô tài nghệ của Bác Sĩ Trưởng Khoa.
@ am_ap
Được rồi anh bạn nhím béo tròn, mời anh vào phòng khám Khoa Da Liễu ngay để kiểm tra xem lớp kháng sinh tự nhiên trên lưng anh còn đủ dùng không nhé! :: {DOCTOR} dùng một chiếc chổi y tế gom các sợi gai rụng trên sàn, vỗ nhẹ vào chiếc mõm tròn của chú {PORCUPINE} đang chớp mắt ngây thơ.
Ca trực đêm vẫn còn hai chuyên khoa hóc búa nhất đang chờ đón: Khoa Tuần Hoàn Áp Suất Cao và Khoa Rối Loạn Hành Vi! Toàn đội tiếp tục chiến đấu nào! :: {DOCTOR} cất chiếc kìm vào túi áo, hướng thẳng bước chân về phía phòng khám tuần hoàn áp lực cao ở cuối hành lang.
"""

# ==============================================================================
# S10: KHOA TUẦN HOÀN ÁP SUẤT CAO: BỆNH NHÂN HƯƠU CAO CỔ
# ==============================================================================
s10 = """# scene10 | TUẦN HOÀN CAO ÁP | BỆNH NHÂN HƯƠU CAO CỔ | Khoa Tuần Hoàn: Huyết áp ba trăm mi-li-mét | TIM MƯỜI MỘT CÂN VÀ MẠNG LƯỚI VAN | mood=don_dap
@ don_dap
Cửa phòng khám Khoa Tuần Hoàn Áp Suất Cao bật mở, và các bác sĩ nội trú phải ngửa cổ lên tới góc chín mươi độ mới nhìn thấy mặt bệnh nhân! :: Căn phòng khám có trần nhà cao vút, {GIRAFFE} đang đứng thẳng tắp, chiếc cổ dài chạm sát trần nhà, mắt to tròn hiền từ nhìn xuống {DOCTOR} đang đứng bên cạnh chiếc máy đo huyết áp cỡ đại.
Đó là quý cô Hươu Cao Cổ đến từ thảo nguyên hoang dã châu Phi, sở hữu chiều cao lên tới năm mét rưỡi! :: Toàn cảnh chú {GIRAFFE} với bộ lông đốm hoa văn nâu vàng sang trọng, đôi chân dài miên man như những cây cột chống đỡ cả tòa nhà; {NO_HERO}.
Chiếc cổ dài hơn hai mét của bệnh nhân đặt ra một bài toán thủy tĩnh học làm điên đầu toàn bộ các kỹ sư tim mạch trên thế giới! :: Sơ đồ cơ học thủy lực minh họa cột chất lỏng cao hai mét cần một áp suất cực lớn ở đáy cột để đẩy máu lên đỉnh cao; {NO_HERO}.
Để bơm được máu từ lồng ngực lên tới bộ não nằm cách xa hai mét ở phía trên, trái tim của loài động vật này phải hoạt động như một máy bơm cao áp công nghiệp! :: {DOCTOR} quấn một dải băng đo huyết áp khổng lồ màu đỏ quanh cẳng chân trước của chú hươu, bắt đầu bóp bóng bơm khí liên hồi.
@ tram_bi_an
Đồng hồ đo huyết áp thủy ngân bắt đầu nhảy số vù vù: một trăm năm mươi... hai trăm... hai trăm năm mươi... và dừng lại ở mốc ba trăm mi-li-mét thủy ngân! :: Cận cảnh cột thủy ngân của máy đo huyết áp dâng cao chót vót chạm mốc 300 mmHg, kim chỉ số rung bần bật; {NO_HERO}.
@cast co_tro_ly
Bác sĩ ơi huyết áp của cô này lên tới ba trăm mi-li-mét thủy ngân! Gấp đôi người bình thường rồi! Mạch máu não sắp nổ tung mất thôi, chuẩn bị thuốc hạ áp khẩn cấp đi ạ! :: {NURSE} nhìn con số trên đồng hồ huyết áp mà mắt tròn mắt dẹt, tay run rẩy với lấy lọ thuốc hạ huyết áp trên khay.
@ hao_hung
Dừng tay lại cô y tá! Tuyệt đối không được tiêm thuốc hạ áp! Nếu hạ huyết áp của cô ấy xuống mức người bình thường, bộ não trên đỉnh đầu kia sẽ chết ngạt vì thiếu máu trong vòng ba giây! [laughter] :: {DOCTOR} xua tay ngăn cản, mỉm cười giải thích bí ẩn sinh lý học vĩ đại nhất của loài động vật cao nhất Trái Đất.
Huyết áp tâm thu dao động từ hai trăm tám mươi đến ba trăm mi-li-mét thủy ngân là mức huyết áp hoàn toàn bình thường và bắt buộc phải có đối với hươu cao cổ! :: {BOARD} hiển thị con số 280-300 mmHg phát sáng đỏ rực bên cạnh hình vẽ trái tim khổng lồ đang co bóp mạnh mẽ; {NO_HERO}.
Động cơ thúc đẩy cỗ máy cao áp này là một trái tim phi thường nặng tới mười một ki-lô-gam với bề dày tâm thất trái lên tới bảy đến tám xăng-ti-mét! :: Bức vẽ giải phẫu quả tim khổng lồ của hươu cao cổ với các thớ cơ tim dày cộp đỏ sẫm có sức co bóp phi thường; {NO_HERO}.
Mỗi nhịp đập, quả tim này tống đi một lượng máu với áp lực kinh hoàng đủ để thắng được trọng lực và đưa dòng máu giàu oxy vọt lên đỉnh đầu cao hai mét! :: Đồ họa y tế mô phỏng dòng máu đỏ tươi chảy cuồn cuộn ngược chiều trọng lực dọc theo động mạch cổ tiến thẳng lên não bộ; {NO_HERO}.
@ don_dap
Nhưng nghịch lý nằm ở chỗ: với áp suất cao như vậy, tại sao máu không bị ứ đọng và làm vỡ tung các mạch máu ở cẳng chân dưới đáy cơ thể? :: {DOCTOR} cúi xuống dùng tay ấn nhẹ vào vùng da cẳng chân của hươu cao cổ để kiểm tra độ phù nề.
Nghiên cứu của giáo sư Hargens công bố trên tạp chí Nature năm 1987 đã vén màn bí mật: cẳng chân của hươu cao cổ được bao bọc bởi một lớp da và bao cân cơ cực kỳ dày và dai đặc biệt! :: Kính hiển vi mô học phóng to các sợi collagen đan kết chéo dày đặc trong lớp da cẳng chân hươu cao cổ tạo thành cấu trúc siêu đàn hồi; {NO_HERO}.
Lớp da này bó chặt cẳng chân giống hệt như một chiếc tất nén y tế chống giãn tĩnh mạch mà các phi hành gia vũ trụ sử dụng để chống tụ máu khi chịu gia tốc cao! :: Hình ảnh so sánh lớp da cẳng chân hươu với bộ đồ bay chống trọng lực G-suit của phi công chiến đấu phản lực; {NO_HERO}.
@ tram_bi_an
Và điều kỳ diệu nhất vẫn còn nằm ở phía trước: Chuyện gì sẽ xảy ra khi hươu cao cổ cúi gập đầu xuống mặt đất để uống nước? :: Cảnh {GIRAFFE} dang rộng hai chân trước, từ từ cúi gập chiếc cổ dài hai mét xuống ngang mặt nước hồ; {NO_HERO}.
Khi đầu hạ thấp hai mét so với tim, trọng lực sẽ cộng hưởng với áp suất tim tạo ra một cột áp suất khổng lồ dồn thẳng vào não, đủ sức gây vỡ mạch máu não và đột quỵ tử vong tức khắc! :: Đồ họa mô phỏng cột áp lực máu khổng lồ lao vun vút xuống đáy cổ đe dọa làm nổ tung các mạch máu não nhỏ bé; {NO_HERO}.
Nhưng tạo hóa đã lắp đặt một hệ thống van giảm áp tinh xảo tại gốc não: Mạng Lưới Mạch Máu Kỳ Diệu mang tên Rete Mirabile! :: Sơ đồ giải phẫu hiển vi hiển thị mạng lưới hàng nghìn mạch máu nhỏ li ti uốn lượn như mạng nhện nằm ngay bên dưới đáy hộp sọ; {NO_HERO}.
Mạng lưới Rete Mirabile này hoạt động như một bể giảm chấn thủy lực, hấp thu và phân tán toàn bộ áp lực máu dư thừa trước khi máu đi vào nhu mô não! :: Dòng máu áp lực cao đi vào mạng lưới Rete Mirabile lập tức bị chia nhỏ và giảm tốc độ dòng chảy êm dịu như dòng suối nhỏ; {NO_HERO}.
Đồng thời, hàng loạt van một chiều dọc theo tĩnh mạch cổ lập tức đóng chặt lại, ngăn dòng máu đen chảy ngược về não gây phù não cấp tính! :: Các van lá một chiều trong lòng tĩnh mạch cổ khép kín lại tạo thành các chốt chặn áp suất vững chắc; {NO_HERO}.
@ am_ap
Nhờ cỗ máy tuần hoàn kỳ diệu này, hươu cao cổ có thể thoải mái cúi đầu uống nước rồi ngẩng phắt dậy chạy trốn sư tử mà không hề bị choáng váng hay hoa mắt một giây nào! :: {GIRAFFE} ngẩng cao đầu lên trần nhà, chớp chớp hàng mi dài xinh đẹp nhìn {DOCTOR} vẻ đầy biết ơn.
Chẩn đoán Khoa Tuần Hoàn Áp Suất Cao: Hệ tim mạch và van áp lực đạt chuẩn kỹ thuật hàng không vũ trụ tối tân nhất hành tinh! :: {DOCTOR} xé tờ bệnh án đóng dấu ĐẠT LOẠI ƯU, vui vẻ vỗ nhẹ vào chân chú hươu cao cổ.
Ca khám số bảy hoàn thành vẻ vang! Giờ thì mời hai bệnh nhân cuối cùng của ca trực đêm bước vào Khoa Da Liễu và Khoa Rối Loạn Hành Vi! Ánh bình minh sắp ló dạng rồi! :: {DOCTOR} tháo dải băng đo huyết áp, bước nhanh sang phòng khám da liễu bên cạnh.
"""

write_file("s06.md", s06)
write_file("s07.md", s07)
write_file("s08.md", s08)
write_file("s09.md", s09)
write_file("s10.md", s10)
print("Scenes 6 to 10 written successfully!")

