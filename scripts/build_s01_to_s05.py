# build_s01_to_s05.py
import sys
from pathlib import Path

CONTENT = Path("projects/mega-05-phong-cap-cuu-tao-hoa/content")

def write_file(filename, content):
    p = CONTENT / filename
    p.write_text(content.strip() + "\n", encoding="utf-8")
    print(f"Generated {filename}: {len(content)} chars")

# ==============================================================================
# S01: CA TRỰC ĐÊM KINH HOÀNG
# ==============================================================================
s01 = """# scene01 | CA TRỰC ĐÊM | PHÒNG CẤP CỨU TẠO HÓA | Khởi động: Báo động đỏ lúc nửa đêm | 10 BỆNH NHÂN DỊ THƯỜNG | mood=nghiem_trang_gia
@ nghiem_trang_gia
Mười hai giờ đêm tại Bệnh Viện Đa Khoa Tiến Hóa. Bầu trời bên ngoài tối đen như mực và mưa bắt đầu rơi nặng hạt. :: Toàn cảnh sảnh trước của Bệnh Viện Đa Khoa Tiến Hóa phong cách cổ điển thập niên 1950, biển đèn neon chữ thập đỏ phát sáng le lói trong màn mưa đêm; {NO_HERO}.
Tôi vừa rót một tách cà phê đen nóng, định bụng sẽ có một ca trực đêm yên bình để đọc nốt mấy bài báo cáo khoa học. :: Trong phòng làm việc ấm cúng, {DOCTOR} đang ngồi bên bàn gỗ cổ điển, một tay nâng tách cà phê bốc khói, tay kia lật giở một tập hồ sơ y khoa dày cộp.
Nhưng các đồng nghiệp thân mến, làm bác sĩ ở cái bệnh viện kỳ dị này thì đừng bao giờ mong có hai từ bình yên! [laughter] :: Cận cảnh {DOCTOR} nhấp một ngụm cà phê rồi bất ngờ mở to mắt nhìn về phía cửa sổ sổ hành lang, chân mày hơi nhướn lên vẻ hoài nghi.
Bởi vì đúng lúc tiếng chuông đồng hồ điểm mười hai tiếng, còi báo động đỏ của phòng cấp cứu đột ngột hú lên xé toạc màn đêm! :: Đèn xoay báo động màu đỏ trên trần hành lang bệnh viện chớp nháy liên hồi, các vệt sáng đỏ quét loang loáng trên các bức tường màu xanh phẫu thuật; {NO_HERO}.
@cast co_tro_ly
Bác sĩ ơi nguy to rồi! Mười chiếc xe cấp cứu cùng lúc phanh cháy đường trước sảnh lớn! Toàn ca nặng chưa từng thấy trong sách giáo khoa! :: {NURSE} hớt hải đẩy tung cánh cửa đôi của phòng trực, chiếc mũ y tá lệch hẳn sang một bên, hai tai thỏ dựng đứng run bần bật vì hoảng sợ.
@ don_dap
Tôi vội buông tách cà phê, kẹp vội bảng bệnh án chạy thẳng ra sảnh đón bệnh nhân. Và khung cảnh trước mắt thật sự là một cơn ác mộng y khoa! :: {DOCTOR} sải bước dài dọc hành lang bệnh viện, áo blouse trắng tung bay theo nhịp chạy, ống nghe y tế đung đưa trước ngực.
Cửa sảnh cấp cứu bật mở toang, mười cáng cứu thương nối đuôi nhau tràn vào phòng hồi sức trung tâm! :: Cửa trượt tự động mở toang, khói lạnh và ánh đèn pha xe cứu thương chiếu rọi vào sảnh, mười chiếc cáng bệnh nhân xếp hàng dài chen chúc; {NO_HERO}.
Bệnh nhân số một vừa bước xuống xe đã làm rung chuyển cả sàn nhà bê tông: một anh Khỉ Đột Lưng Bạc nặng hai trăm ki-lô-gam đang ôm bụng khóc ròng! :: {GORILLA} to xác ngồi bệt xuống sàn phòng khám, hai tay ôm chặt cái bụng tròn ủng căng tròn như quả bóng bay, mặt mếu máo kêu đau; {NO_HERO}.
Bệnh nhân số hai là một chú Cá Thòi Lòi nhảy chồm chồm trên sàn, kiên quyết từ chối nằm vào bể nước và đòi đi bộ bằng hai cái vây ngực! :: {MUDSKIPPER} dùng hai vây ngực chống nạng nhảy lóc chóc quanh chân các nhân viên y tế, miệng ngoác ra đòi trèo lên bàn khám; {NO_HERO}.
Bệnh nhân số ba là một cô Ong Bắp Cày Ngọc phát sáng xanh biếc, vừa vào cửa đã giật lấy chiếc dao mổ của y tá đòi tự tay phẫu thuật não cho các bệnh nhân khác! :: {WASP} bay lơ lửng giữa không trung, tay cầm chiếc dao mổ siêu nhỏ khua khoắng đầy tự tin khiến các bác sĩ nội trú phải lùi bước; {NO_HERO}.
@ hao_hung
Bệnh nhân số bốn làm sập luôn chiếc cáng cứu thương tiêu chuẩn: một khối thịt khổng lồ hai tấn hình cái đĩa tròn, chính là Cá Mặt Trăng! :: {MOLA} nằm bẹp dí trên chiếc cáng sắt quá khổ, hai chiếc vây dài ngoằng quét qua quét lại trên sàn, đôi mắt to tròn ngơ ngác nhìn trần nhà; {NO_HERO}.
Bệnh nhân số năm là một chú Vẹt Kakapo béo tròn lông xanh rêu, đang cố dùng mỏ và móng vuốt trèo lên nóc máy khử rung tim! :: {KAKAPO} mập mạp bám chặt vào dây điện của máy sốc tim, hai cánh ngắn cũn cố vỗ phành phạch để giữ thăng bằng; {NO_HERO}.
Bệnh nhân số sáu là anh chàng Lợn Hươu Babirusa với bốn chiếc răng nanh mọc ngược dị thường đang gõ lách cách vào cánh cửa kính! :: {BABIRUSA} đứng trước gương soi mặt, dùng móng trước vuốt ve hai chiếc nanh hàm trên mọc xuyên qua sống mũi uốn cong về phía trán; {NO_HERO}.
Bệnh nhân số bảy là một quý cô Hươu Cao Cổ cao kều, chiếc cổ dài chạm tới trần nhà khiến máy đo huyết áp của bệnh viện vừa gắn vào đã nổ tung vì áp suất quá cao! :: {GIRAFFE} cúi gập cổ xuống để chui qua cửa phòng khám, dải băng đo huyết áp màu đỏ quấn quanh cổ đang rung bần bật; {NO_HERO}.
@ bi_hai
Bệnh nhân số tám là Cò Mỏ Giày đứng sừng sững như tượng đá giữa cửa ra vào, ánh mắt lạnh như tiền nhìn chằm chằm vào tôi suốt mười phút không hề chớp mắt! :: {SHOEBILL} đứng bất động ngay giữa lối đi hành lang, chiếc mỏ guốc khổng lồ chúc xuống, xung quanh không ai dám bước qua; {NO_HERO}.
Bệnh nhân số chín là Nhím Lông Nhọn béo tròn đang cọ lưng vào tường rụng lả tả ba mươi ngàn chiếc gai sắc nhọn như bãi mìn di động! :: {PORCUPINE} lững thững đi dọc hành lang, những chiếc gai trắng đen sau lưng dựng đứng đâm thủng một hộp giấy y tế bên cạnh; {NO_HERO}.
Và bệnh nhân số mười là chú Nhện Lặn Chuông tí hon đang ôm chặt một bong bóng khí trong cốc nước, từ chối thở oxy bệnh viện! :: {SPIDER} bơi lơ lửng trong một cốc thủy tinh đặt trên quầy tiếp tân, ôm quả bóng khí lấp lánh như viên pha lê dưới bụng; {NO_HERO}.
@ nghiem_trang_gia
[sigh] Tôi hít một hơi thật sâu, gõ mạnh chiếc bút bi xuống bảng bệnh án kẹp kim loại để lập lại trật tự. :: {DOCTOR} đứng giữa phòng hồi sức trung tâm, giơ cao bảng kẹp bệnh án da đen, ánh mắt nghiêm nghị nhìn bao quát toàn bộ căn phòng.
Toàn thể y bác sĩ chú ý! Đêm nay chúng ta tiếp nhận mười ca bệnh được coi là những lỗi thiết kế khó hiểu nhất của tự nhiên! :: {BOARD} sáng đèn rực rỡ trên tường trung tâm, mười ô hồ sơ bệnh án lần lượt hiện lên với biểu tượng của mười loài vật và sóng điện tim ECG chạy dài.
Chúng ta sẽ không phán xét, không hoảng loạn. Chúng ta sẽ đưa từng bệnh nhân vào sáu khoa chuyên môn để giải phẫu và chẩn đoán chính xác! :: {DOCTOR} lật giở từng trang bệnh án, tay chỉ về phía các biển chỉ dẫn phòng khám chuyên khoa ở cuối hành lang.
@cast phat_thanh_vien
Thông báo toàn viện: Bác Sĩ Trưởng Khoa bắt đầu ca hội chẩn khẩn cấp! Khoa Cấp Cứu Ban Đầu chuẩn bị đón bệnh nhân số một! :: Loa phóng thanh treo góc tường bệnh viện phát ra âm thanh rè rè, các y tá chạy hối hả chuẩn bị các dụng cụ y tế; {NO_HERO}.
@ hao_hung
Được rồi các đồng nghiệp! Đeo găng tay y tế vào, bật đèn phẫu thuật lên! Ca trực đêm kinh hoàng nhất lịch sử tiến hóa chính thức bắt đầu! :: {DOCTOR} đeo đôi găng tay cao su màu trắng vào tay đánh tách một cái, ngẩng cao đầu bước vào phòng khám số một.
"""

# ==============================================================================
# S02: KHOA CẤP CỨU BAN ĐẦU: BỆNH NHÂN KHỈ ĐỘT LƯNG BẠC
# ==============================================================================
s02 = """# scene02 | KHOA CẤP CỨU | BỆNH NHÂN KHỈ ĐỘT LƯNG BẠC | Khoa Cấp Cứu: Bụng đầy khí gas | CÚ ĐẤM MỘT TẤN BA VÀ KHÍ GAS | mood=hao_hung
@ hao_hung
Bệnh nhân số một, mời vào bàn khám! Khỉ Đột Lưng Bạc, cân nặng hai trăm ki-lô-gam, cơ bắp cuồn cuộn như lực sĩ thể hình hạng nặng! :: {GORILLA} ngồi trên giường bệnh khám inox, cơ bắp cánh tay to như cột nhà nổi gân cuồn cuộn, nhưng hai tay lại ôm cái bụng phình to vẻ mặt mếu máo; {DOCTOR} đứng bên cạnh cầm ống nghe.
Theo lý thuyết giải phẫu, một cú đấm của anh chàng này có lực tác động lên tới một ngàn ba trăm ki-lô-gam, đủ sức làm bẹp dúm phần đầu của một chiếc xe hơi! :: Bức tranh giải phẫu cơ xương tay của khỉ đột với các bó cơ delta và cơ nhị đầu đồ sộ chịu lực va đập cực đại; {NO_HERO}.
Xương khớp tay chân của khỉ đột dày gấp ba lần xương người, mật độ khoáng chất cao đến mức gần như miễn nhiễm với các chấn thương gãy xương thông thường. :: Bản chụp X-quang xương cẳng tay của khỉ đột sáng trắng cho thấy cấu trúc vỏ xương đặc quánh và các khớp nối vững chãi; {NO_HERO}.
Thế nhưng hiện tại, cỗ máy chiến đấu vô địch rừng nhiệt đới này lại đang nằm co quắp rên rỉ như một đứa trẻ con! :: {GORILLA} nằm nghiêng trên giường bệnh, ôm hai đầu gối vào ngực, miệng thở hắt ra từng hơi vẻ bất lực; {NO_HERO}.
@ nghiem_trang_gia
Y tá, đặt ống nghe vào góc phần tư ổ bụng bên phải cho tôi! :: {DOCTOR} ấn đầu ống nghe kim loại lạnh ngắt vào bụng khỉ đột, mắt chăm chú lắng nghe từng tiếng động bên trong.
Âm thanh truyền vào tai tôi không phải tiếng sôi ruột bình thường, mà là tiếng ùng ục ùng ục rền vang như một lò phản ứng hóa học đang sôi sục! [laughter] :: Hình ảnh đồ họa mô phỏng bên trong ổ bụng khỉ đột với chiếc manh tràng khổng lồ đang sủi bọt khí gas liên hồi; {NO_HERO}.
Tôi lập tức cho chụp X-quang ổ bụng toàn phần. Và kết quả trên tấm phim rọi sáng làm cả phòng cấp cứu phải trố mắt kinh ngạc! :: {DOCTOR} kẹp tấm phim X-quang to bản lên hộp đèn sáng trắng trên tường, chỉ tay vào vùng khoang bụng khổng lồ chứa đầy bóng khí.
@cast co_tro_ly
Bác sĩ ơi, cái bụng anh này chứa toàn là khí gas! Có phải anh ấy ăn nhầm thuốc nổ hay chất độc gì trong rừng không ạ? :: {NURSE} đứng bên cạnh nhìn tấm phim X-quang, hai tay ôm má hốt hoảng kêu lên.
@ hao_hung
Không hề có chất độc nào cả! Đây chính là bí mật sinh học vĩ đại nhất của loài khỉ đột mà sách giáo khoa ít khi nhắc tới! :: {DOCTOR} mỉm cười lắc đầu, quay lại vỗ nhẹ vào vai bệnh nhân khỉ đột đang lo lắng.
Anh chàng này không hề bị bệnh dạ dày, mà ổ bụng của anh ấy thực chất là một nhà máy lên men vi sinh vật ruột sau khổng lồ! :: Sơ đồ sinh học minh họa đường tiêu hóa của khỉ đột, nổi bật là phần manh tràng phình đại gấp nhiều lần so với con người; {NO_HERO}.
Hàng ngày, một con khỉ đột lưng bạc trưởng thành phải nạp vào cơ thể tới hai mươi đến ba mươi cân lá cây, vỏ cây và cành non xơ cứng. :: {GORILLA} ngồi giữa một đống lá cây rừng to như ngọn đồi nhỏ, nhồm nhoàm nhai từng bó lá xơ ráp đầy ngon lành; {NO_HERO}.
Hệ tiêu hóa thông thường của động vật linh trưởng hoàn toàn bất lực trước lượng chất xơ thô cellulose khổng lồ này. :: Kính hiển vi quang học phóng đại cấu trúc sợi cellulose cứng như sợi thép đan xen chằng chịt trong phiến lá cây; {NO_HERO}.
@ don_dap
Nhưng tạo hóa đã trang bị cho khỉ đột một chiếc manh tràng và đại tràng với hàng nghìn tỷ vi khuẩn kỵ khí chuyên biệt! :: Cận cảnh các cụm vi khuẩn đường ruột có ích màu xanh ngọc bích đang bám quanh các sợi lá và phân hủy cellulose; {NO_HERO}.
Quá trình lên men vi sinh vật này giải phóng ra một lượng khí gas khổng lồ, đồng thời tổng hợp nên các axit béo chuỗi ngắn cực kỳ giàu năng lượng! :: Đồ họa hóa học hiển thị các phân tử axit béo chuỗi ngắn acetate và propionate phát sáng vàng kim hấp thu qua thành ruột; {NO_HERO}.
Nghiên cứu dinh dưỡng của tiến sĩ Popovich năm 1997 đã chứng minh một sự thật chấn động: tới bảy mươi phần trăm năng lượng calo mỗi ngày của khỉ đột đến từ chính quá trình lên men chất xơ này! :: {BOARD} bật sáng dòng chữ số 70% calo phát sáng rực rỡ bên cạnh biểu tượng chiếc lá cây biến thành năng lượng cơ bắp; {NO_HERO}.
@ am_ap
Nói cách khác, cái bụng bự phình to của anh chàng không phải là mỡ thừa, mà là một cỗ máy sinh học biến cỏ rác thành cơ bắp cuồn cuộn! :: {GORILLA} đứng dậy ưỡn ngực đấm thùm thụp vào ngực khoe cơ bắp rắn chắc, bụng phình to đầy tự hào; {DOCTOR} mỉm cười gật đầu tán thưởng.
Được rồi anh bạn cơ bắp, tôi kê đơn cho anh hai viên thuốc hỗ trợ tiêu hóa thảo dược và cho phép anh ngồi nghỉ ở góc phòng chờ! :: {DOCTOR} xé một tờ đơn thuốc nhỏ đưa cho {GORILLA}, anh chàng khỉ đột mừng rỡ nhận lấy rồi cúi đầu cảm ơn rối rít.
Ca cấp cứu số một hoàn thành xuất sắc! Giờ thì y tá, chuyển hồ sơ ca số hai sang Khoa Hô Hấp Ngược ngay lập tức! :: {DOCTOR} đóng sập tập bệnh án số một lại, bước nhanh sang phòng khám chuyên khoa bên cạnh.
"""

# ==============================================================================
# S03: KHOA HÔ HẤP NGƯỢC: BỆNH NHÂN NHỆN LẶN CHUÔNG
# ==============================================================================
s03 = """# scene03 | KHOA HÔ HẤP | BỆNH NHÂN NHỆN LẶN CHUÔNG | Khoa Hô Hấp: Bình dưỡng khí tự dệt | LẶN HAI MƯƠI TƯ GIỜ DƯỚI NƯỚC | mood=tram_bi_an
@ tram_bi_an
Phòng khám Hô Hấp Ngược mở cửa. Và bệnh nhân số hai đang nằm trong một tình huống dở khóc dở cười nhất từ trước tới nay. :: {DOCTOR} đẩy cửa bước vào phòng khám hô hấp có các bồn nước và ống dẫn oxy, {NURSE} đang đứng bối rối bên cạnh một chiếc chậu thủy tinh trong suốt.
Chú Nhện Lặn Chuông tí hon đang cố gắng hết sức để... trốn khỏi mặt nạ thở oxy và nhảy tọt xuống đáy bình nước! :: Cận cảnh {SPIDER} màu nâu đen tám chân thoăn thoắt bò qua mép chiếc mặt nạ dưỡng khí mini, lao thẳng vào làn nước trong veo; {NO_HERO}.
@cast co_tro_ly
Bác sĩ ơi em chụp mặt nạ oxy vào mặt nó mà nó cứ cắn đứt dây rồi nhảy xuống nước! Con nhện này bị trầm cảm muốn tự vẫn hay sao ấy ạ? :: {NURSE} giơ sợi dây thở oxy bị cắn cụt lủn lên, vẻ mặt vừa thương cảm vừa bất lực tột cùng.
@ hao_hung
[laughter] Bình tĩnh nào cô y tá! Nó không hề muốn tự vẫn, mà chúng ta đang ép một thợ lặn chuyên nghiệp thở theo cách của người đi bộ đấy! :: {DOCTOR} bật cười bước tới bên bình nước, cúi sát mặt quan sát từng cử động tinh vi của chú nhện dưới làn nước trong vắt.
Đây là loài nhện duy nhất trong số hơn năm mươi ngàn loài nhện trên Trái Đất dành toàn bộ cuộc đời của mình dưới đáy nước ngọt! :: {SPIDER} bơi lội uyển chuyển giữa các nhánh rong xanh biếc, thân mình phủ một lớp ánh bạc lấp lánh như được dát kim loại; {NO_HERO}.
Về mặt sinh học, nhện lặn chuông vẫn là động vật thở bằng phổi sách và ống khí quản, nghĩa là nó bắt buộc phải hít thở khí oxy dạng tự do trong không khí. :: Sơ đồ giải phẫu hiển vi của nhện hiển thị hệ thống phổi sách và các lỗ thở nhỏ li ti xếp dọc hai bên bụng; {NO_HERO}.
Thế nhưng thay vì phải liên tục ngoi lên mặt nước để thở như cá voi hay hải cẩu, anh chàng này lại phát minh ra một kỳ quan công nghệ nano độc nhất vô nhị! :: {SPIDER} dùng các chân sau vuốt nhẹ lên lớp lông bụng dày đặc, tạo ra một màng không khí bám chặt quanh cơ thể; {NO_HERO}.
@ don_dap
Bí mật nằm ở hàng triệu sợi lông kỵ nước siêu nhỏ bao phủ toàn bộ vùng bụng và chân của con nhện. :: Kính hiển vi điện tử quét phóng đại hàng triệu sợi lông tơ nano có cấu trúc rãnh khía đặc biệt đẩy lùi các phân tử nước; {NO_HERO}.
Mỗi lần nhô phần đuôi lên khỏi mặt nước, các sợi lông này sẽ giữ chặt một bọt khí lớn, rồi chú nhện kéo bọt khí đó lặn sâu xuống đáy bùn. :: {SPIDER} ngoi phần chóp bụng lên mặt nước trong chớp mắt rồi lặn nhanh xuống, kéo theo một khối bong bóng khí tròn xoe; {NO_HERO}.
Tại đáy hồ, nó dệt một mái vòm bằng tơ nhện dẻo dai neo chặt vào các cành rong rêu, sau đó nhả từng bọt khí vào bên trong cho tới khi căng phồng thành một chiếc chuông lặn! :: Dưới đáy nước, chiếc chuông lặn bằng tơ nhện hình chiếc chuông úp ngược phát sáng trắng bạc, chứa đầy không khí trong suốt; {NO_HERO}.
@ tram_bi_an
Nghiên cứu kinh điển của giáo sư Seymour năm 2011 trên tạp chí Sinh Học Thực Nghiệm đã chứng minh một cơ chế vật lý làm kinh ngạc giới khoa học: :: {DOCTOR} giơ ngón tay chỉ lên màn hình hiển thị đồ thị nồng độ oxy hòa tan trong nước.
Chiếc chuông lặn bằng tơ này không chỉ là một cái bình chứa khí thông thường, mà nó hoạt động chính xác như một lá phổi vật lý hay mang nhân tạo! :: Hình ảnh đồ họa mô phỏng các phân tử oxy hòa tan trong nước xung quanh tự động khuếch tán thẩm thấu qua màng tơ mỏng đi vào trong chuông; {NO_HERO}.
Khi nhện tiêu thụ oxy bên trong chuông, áp suất riêng phần của oxy trong chuông giảm xuống thấp hơn nồng độ oxy hòa tan trong nước xung quanh. :: Mũi tên đồ họa màu xanh lục mô phỏng dòng oxy tự động chảy ngược từ nước vào chuông qua chênh lệch áp suất; {NO_HERO}.
Đồng thời, khí carbonic do nhện thở ra sẽ khuếch tán ra ngoài môi trường nước, giúp chuông lặn tự lọc sạch không khí liên tục! :: Các bọt khí CO2 màu xám li ti thẩm thấu xuyên qua lớp màng tơ trôi dạt ra ngoài dòng nước; {NO_HERO}.
@ hao_hung
Nhờ cơ chế trao đổi khí thần kỳ này, một chiếc chuông lặn nhỏ xíu có thể cung cấp đủ dưỡng khí cho chú nhện sống khỏe re suốt hơn hai mươi tư giờ mà không cần ngoi lên mặt nước một lần nào! :: {BOARD} hiển thị con số 24 giờ cùng biểu tượng đồng hồ cát phát sáng xanh bên cạnh chiếc chuông lặn; {NO_HERO}.
Vào mùa đông giá rét khi mặt hồ đóng băng dày đặc, nhện chỉ việc rút sâu xuống đáy bùn, gia cố chuông tơ thật kín và ngủ đông yên bình ở nhiệt độ không độ C! :: Cảnh mặt hồ phủ băng tuyết trắng xóa, phía sâu dưới đáy bùn chú {SPIDER} cuộn tròn ngủ say sưa bên trong chiếc chuông tơ ấm áp; {NO_HERO}.
@ am_ap
[laughter] Thế nên cô y tá đừng lo nữa nhé, chỉ cần đổ đầy nước sạch vào bể kính và thả thêm vài cành rong là bệnh nhân này khỏe như voi ngay! :: {DOCTOR} cất chiếc ống nghe vào túi áo, mỉm cười nhìn chú {SPIDER} đang tung tăng bơi lượn trong bể nước mới.
Hồ sơ bệnh án Khoa Hô Hấp Ngược: hoàn toàn bình thường, thậm chí hệ hô hấp còn hiện đại hơn tàu ngầm hạt nhân của con người! :: {DOCTOR} ký xoẹt một chữ ký sắc sảo vào bệnh án số hai, quay sang vỗ vai y tá chuẩn bị cho ca tiếp theo.
"""

# ==============================================================================
# S04: KHOA CHẤN THƯƠNG CHỈNH HÌNH: BỆNH NHÂN CÁ THÒI LÒI
# ==============================================================================
s04 = """# scene04 | CHẤN THƯƠNG | BỆNH NHÂN CÁ THÒI LÒI | Khoa Chỉnh Hình: Cá đi bộ đòi trèo cây | VÂY NGỰC THÀNH TAY VÀ THỤT MẮT | mood=don_dap
@ don_dap
Vừa bước qua cửa Khoa Chấn Thương Chỉnh Hình, một bóng đen đã phi thân vèo qua trước mũi tôi rồi bám chặt lên rèm cửa sổ! :: {DOCTOR} nghiêng đầu né trong tích tắc, một bóng dáng nhỏ xíu màu nâu lấm chấm xanh ngọc bám chặt vào mép rèm cửa sổ bằng vải; {NO_HERO}.
Đó là bệnh nhân số ba: chú Cá Thòi Lòi rừng ngập mặn Cà Mau, đang giương hai con mắt lồi to tướng nhìn tôi đầy thách thức! :: Cận cảnh {MUDSKIPPER} bám trên mép gỗ rèm cửa, hai con mắt tròn xoe nằm chót vót trên đỉnh đầu xoay ba trăm sáu mươi độ độc lập nhau; {NO_HERO}.
@cast co_tro_ly
Bác sĩ ơi em bảo nó nằm xuống cáng mà nó nhảy một phát xa cả mét rồi leo tót lên rèm cửa sổ ngồi hát! Cá gì mà không chịu bơi, cứ đòi làm vận động viên điền kinh thế này! :: {NURSE} cầm chiếc vợt lưới đứng dưới chân rèm cửa, ngửa cổ lên nhìn con cá vẻ mặt dở khóc dở cười.
@ hao_hung
[laughter] Xuống đây nào anh bạn nhỏ! Để tôi kiểm tra xem hai cái vây ngực của cậu có bị trật khớp sau cú nhảy kỷ lục vừa rồi không! :: {DOCTOR} nhẹ nhàng đưa bàn tay ra, chú {MUDSKIPPER} nhảy tót xuống đậu ngay ngắn trên lòng bàn tay bác sĩ, hai vây ngực chống vững chãi như hai cánh tay lực sĩ.
Các đồng nghiệp nhìn kỹ mà xem: đây không phải là vây cá thông thường mà là một kiệt tác biến tính chỉnh hình của tạo hóa! :: Bức vẽ giải phẫu xương chi trước của cá thòi lòi, các tia vây mềm đã thoái hóa nhường chỗ cho khối cơ bắp và xương khớp gốc vây phát triển vạm vỡ; {NO_HERO}.
Cặp vây ngực của cá thòi lòi sở hữu các khớp xương linh hoạt hoạt động y hệt như khớp vai và khớp khuỷu tay của động vật bốn chân trên cạn. :: Mô hình 3D minh họa chuyển động gập duỗi nhịp nhàng của vây ngực giúp con cá bước từng bước vững chắc trên bãi bùn lầy; {NO_HERO}.
Khi cần tăng tốc săn mồi hoặc trốn kẻ thù, nó gập mạnh chiếc đuôi cơ bắp rồi bung ra như lò xo, phóng vọt đi xa gấp bốn lần chiều dài thân mình trong chớp mắt! :: {MUDSKIPPER} uốn cong đuôi trên mặt bùn rồi bật nảy người lên không trung như một chú ếch nhảy; {NO_HERO}.
@ tram_bi_an
Nhưng điều làm các nhà sinh vật học đau đầu nhất suốt hàng thế kỷ qua là: tại sao một con cá rời khỏi nước hàng giờ đồng hồ mà không hề bị ngạt thở? :: {DOCTOR} dùng kính lúp y khoa soi vào vùng mang và lớp da ẩm ướt của chú cá thòi lòi trên bàn khám.
Nghiên cứu của giáo sư Gordon từ năm 1969 đã chỉ ra rằng: cá thòi lòi đã phát triển một hệ hô hấp đa tầng cực kỳ độc đáo. :: Sơ đồ y học hiển thị luồng khí oxy thẩm thấu qua hai con đường: bề mặt da giàu mao mạch và khoang mang đóng kín; {NO_HERO}.
Lớp da ẩm và niêm mạc khoang miệng của nó chứa một mạng lưới mao mạch dày đặc, đảm nhiệm tới năm mươi đến sáu mươi phần trăm lượng oxy hấp thụ khi ở trên cạn! :: Cận cảnh cấu trúc mao mạch máu đỏ tươi đan xen dưới lớp biểu bì da cá thòi lòi đang hấp thu oxy trực tiếp từ không khí; {NO_HERO}.
Đồng thời, mỗi khi rời khỏi vũng nước, nó sẽ ngậm đầy nước vào hai khoang mang phồng to như hai chiếc túi bóng khí hai bên má. :: Hai bên má của {MUDSKIPPER} phồng căng tròn như quả bóng nhỏ, giữ kín lượng nước dự trữ để giữ ẩm cho các lá mang bên trong; {NO_HERO}.
@ don_dap
Nếu bạn ép một con cá thòi lòi ngâm mình mãi mãi dưới đáy nước tù thiếu oxy, nó sẽ bị... chết đuối vì ngạt thở! Thật sự là một nghịch lý sinh học quá đỗi buồn cười! [laughter] :: {DOCTOR} nháy mắt cười hóm hỉnh, tay khẽ gõ nhẹ vào tấm bảng bệnh án ghi chép chẩn đoán.
Và hãy nhìn vào đôi mắt của nó mà xem! Một màn ảo thuật y khoa chuẩn bị diễn ra ngay trước mắt các bạn đây! :: Cận cảnh gương mặt ngộ nghĩnh của {MUDSKIPPER} đang chớp mắt một cách kỳ lạ; {NO_HERO}.
Bụp! Đôi mắt to tròn trên đỉnh đầu bất ngờ thụt sâu xuống khoang miệng rồi lại nhô lên ngay lập tức! :: Hình ảnh giải phẫu chụp cắt lớp khoang sọ cho thấy cơ kéo nhãn cầu thụt toàn bộ mắt xuống một túi chứa nước bên dưới đáy hốc mắt; {NO_HERO}.
Hành động thụt mắt này vừa giúp bôi trơn nhãn cầu bằng lượng nước dự trữ trong hốc mắt, vừa tạo ra áp lực âm trong miệng để đẩy con mồi trôi tuột xuống thực quản! :: Sơ đồ cơ học mô phỏng chuyển động thụt nhãn cầu tạo lực ép khoang miệng nuốt gọn một chú giun nhỏ vào dạ dày; {NO_HERO}.
@ am_ap
Bệnh nhân số ba hoàn toàn khỏe mạnh, khung xương chi trước phát triển vượt bậc, phản xạ thụt mắt đạt điểm mười tuyệt đối! :: {DOCTOR} đặt chú {MUDSKIPPER} vào một khay bùn nhân tạo có rễ cây đước mô phỏng, chú cá lập tức trèo tót lên chạc cây ngồi ngắm nghía xung quanh.
Chẩn đoán: Cá nhưng tâm hồn thuộc về đất liền! Cho phép xuất viện về lại bãi bùn Cà Mau ngay trong ngày mai! :: {DOCTOR} mỉm cười gật đầu ghi sổ bệnh án, chuẩn bị tinh thần bước ra hành lang giải quyết đợt náo loạn tiếp theo.
"""

# ==============================================================================
# S05: PHÒNG CHỜ CẤP CỨU HỖN LOẠN #1 (INTERLUDE HÀI)
# ==============================================================================
s05 = """# scene05 | PHÒNG CHỜ NÁO LOẠN | HỖN CHIẾN LÚC NỬA ĐÊM | Phòng Chờ Cấp Cứu #1: Vẹt nhảy dù và tượng đá | VẸT KAKAPO VÀ CÒ MỎ GIÀY | mood=bi_hai
@ bi_hai
[sigh] Hai giờ sáng. Cà phê trong tách đã nguội ngắt từ lâu, và sảnh phòng chờ cấp cứu bắt đầu biến thành một sở thú hỗn loạn đúng nghĩa! :: {DOCTOR} bước ra khỏi phòng khám chỉnh hình, một tay xoa xoa vầng trán mệt mỏi, mắt nhìn bao quát sảnh phòng chờ chật kín các sinh vật kỳ dị.
Cảnh tượng trước mắt làm tôi chỉ muốn nộp đơn xin nghỉ hưu non ngay lập tức! [laughter] :: Toàn cảnh sảnh phòng chờ cấp cứu với ghế băng kim loại xáo trộn, bông găng y tế vương vãi, các bóng con vật nhốn nháo khắp các góc phòng; {NO_HERO}.
Ở góc bên trái phòng chờ, chú Vẹt Kakapo béo tròn bốn cân đã trèo lên được nóc chiếc tủ thuốc cao hai mét rưỡi bằng mỏ và móng vuốt! :: {KAKAPO} đứng chênh vênh trên mép nóc tủ thuốc sắt màu trắng, bụng mỡ xệ xuống, mặt tròn ngơ ngác nhìn đàn thú bên dưới; {NO_HERO}.
@cast chu_ngo_ngac
Mọi người nhìn cháu nè! Cháu là chim, mà chim thì phải biết bay! Cháu chuẩn bị bay lượn trên bầu trời đêm đây! :: Cận cảnh {KAKAPO} dang rộng hai chiếc cánh ngắn cũn cỡn, lông cánh màu xanh rêu rung bần bật lấy đà; {NO_HERO}.
@ don_dap
Này anh bạn vẹt béo múp, đừng có nhảy! Xuống ngay! :: {DOCTOR} vứt cả tập hồ sơ lao bổ tới giơ hai tay đỡ, các y tá xung quanh cũng hét toáng lên.
Nhưng đã quá muộn! Chú vẹt nhắm tịt mắt, lấy hết can đảm nhảy vút ra khỏi nóc tủ thuốc! :: {KAKAPO} lao mình vào không trung, hai cánh vỗ phành phạch trong tuyệt vọng nhưng trọng lượng bốn cân kéo tuột chú rơi tự do theo phương thẳng đứng; {NO_HERO}.
Bẹp! Chú vẹt tiếp đất bằng nguyên một cái bụng tròn vo mềm như đệm cao su ngay giữa đống gối y tế mà y tá vừa kịp quăng ra! :: {KAKAPO} nằm úp bụng xòe bốn vó trên đống gối bông trắng, đầu lắc lư quay mòng mòng, mắt nổi đom đóm nhưng không hề trầy xước một sợi lông; {NO_HERO}.
@ hao_hung
Đấy, các đồng nghiệp thấy chưa? Đây chính là kỹ thuật nhảy dù úp bụng trứ danh của loài vẹt duy nhất không biết bay trên hành tinh! :: {DOCTOR} thở phào nhẹ nhõm cúi xuống bế chú vẹt béo tròn lên đặt lại vào chiếc ghế đệm êm ái.
Tổ tiên của Kakapo sống ở New Zealand hàng triệu năm không hề có thú săn mồi trên mặt đất, nên đôi cánh dần thoái hóa và cơ thể tích tụ mỡ thành loài vẹt nặng nhất thế giới. :: Bản đồ New Zealand cổ đại với những cánh rừng dương xỉ nguyên sinh xanh mướt, nơi bầy vẹt kakapo thong dong đi bộ kiếm ăn dưới mặt đất; {NO_HERO}.
Khi cần trèo lên ngọn cây rimu cao hai mươi mét để hái quả, nó leo trèo cừ khôi như khỉ; nhưng khi xuống đất thì... cứ nhảy dù tự do rồi lấy bụng làm phao đỡ! [laughter] :: {KAKAPO} ngồi trên ghế băng, ngượng ngùng gãi đầu rồi nhặt một mẩu táo y tá đưa cho nhai tóp tép; {NO_HERO}.
@ tram_bi_an
Trong khi phòng chờ đang náo loạn vì cú nhảy của chú vẹt, thì ở góc đối diện, một nỗi sợ hãi rợn người đang bao trùm lên toàn bộ quầy tiếp tân. :: Ánh đèn tuýp trên trần quầy tiếp tân chớp nháy chập chờn, bóng đen sừng sững của một con chim khổng lồ in trên vách tường; {NO_HERO}.
Cò Mỏ Giày vẫn đứng nguyên tại chỗ từ mười hai giờ đêm đến giờ! Không nhúc nhích một bước chân, không chớp mắt một lần, không cử động một sợi lông tơ! :: Cận cảnh gương mặt xám tro lạnh như băng của {SHOEBILL}, đôi mắt màu vàng nhạt nhìn chằm chằm vào khoảng không vô định, chiếc mỏ guốc khổng lồ chúc xuống góc bốn mươi lăm độ; {NO_HERO}.
@cast co_tro_ly
Bác sĩ ơi cứu em với! Em ngồi trực quầy mà con chim này nó cứ nhìn em chằm chằm hai tiếng đồng hồ rồi! Em tưởng nó là tượng đồng ai đặt nhầm, nhưng em vừa thấy cái mỏ nó thở ra hơi khói! :: {NURSE} ngồi thụp xuống dưới gầm bàn tiếp tân, chỉ dám thò hai mắt lên nhìn qua khe hở run lẩy bẩy.
@ nghiem_trang_gia
[laughter] Đừng sợ cô y tá, bệnh nhân này đang kích hoạt chế độ tiết kiệm năng lượng tối thượng đấy thôi! :: {DOCTOR} bước tới quầy tiếp tân, gõ nhẹ chiếc bút bi lên mép bàn ngay trước mặt chú chim.
Cò Mỏ Giày là bậc thầy săn mồi bằng sự kiên nhẫn phục kích ở các đầm lầy châu Phi hoang dã. :: Cảnh đầm lầy châu Phi mù sương ban mai, {SHOEBILL} đứng bất động như cọc gỗ ngâm mình dưới nước chờ đàn cá phổi ngoi lên; {NO_HERO}.
Nó có thể đứng im như một bức tượng đá suốt ba đến bốn tiếng đồng hồ dưới trời nắng gắt chỉ để chờ một con cá phổi sơ sẩy ngoi lên thở! :: Biểu đồ nhịp tim và tần số hô hấp của cò mỏ giày hiển thị đường sóng phẳng lì, giảm chuyển hóa năng lượng xuống mức tối thiểu; {NO_HERO}.
@ don_dap
Nhưng một khi con mồi xuất hiện, toàn bộ chiếc mỏ nặng cả cân sẽ bổ nhào xuống với tốc độ xé gió trong vòng không phẩy một giây! :: Minh họa cú bổ nhào chớp nhoáng của chiếc mỏ guốc khổng lồ xuống mặt nước xé toạc làn sóng; {NO_HERO}.
Nên bây giờ nó đứng im là may mắn cho cả cái bệnh viện này đấy! Ai mà làm nó cáu lên là chiếc mỏ kia nghiền nát cả cái bàn tiếp tân trong một nốt nhạc! :: {DOCTOR} khẽ lùi lại một bước, ra hiệu cho y tá giữ yên lặng để không kích hoạt bản năng săn mồi của chú chim.
Được rồi, tình hình phòng chờ tạm thời được kiểm soát! Giờ thì mời ca bệnh tiếp theo vào Khoa Phẫu Thuật Não! Một ca mổ thần kinh kỳ dị nhất lịch sử y khoa đang chờ đón chúng ta! :: {DOCTOR} quay gót sải bước về phía phòng phẫu thuật thần kinh, đèn mổ trên trần nhà bắt đầu bật sáng rực rỡ.
"""

write_file("s01.md", s01)
write_file("s02.md", s02)
write_file("s03.md", s03)
write_file("s04.md", s04)
write_file("s05.md", s05)
print("Scenes 1 to 5 written successfully!")

