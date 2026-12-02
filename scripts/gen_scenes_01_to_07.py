# gen_scenes_01_to_07.py
import re
from pathlib import Path

CONTENT = Path("projects/mega-05-phong-cap-cuu-tao-hoa/content")

def check_and_save(fname, txt):
    for i, line in enumerate(txt.splitlines(), 1):
        if "::" in line:
            spoken = line.split("::")[0]
            m = re.search(r'\d', spoken)
            if m:
                print(f"ERROR: {fname}:{i} has digit '{m.group()}' in: {spoken[:50]}")
    p = CONTENT / fname
    p.write_text(txt.strip() + "\n", encoding="utf-8")
    print(f"Saved {fname}: {len(txt)} chars")

# S01:
s01 = """# scene01 | CA TRỰC ĐÊM | PHÒNG CẤP CỨU TẠO HÓA | Khởi động: Báo động đỏ lúc nửa đêm | 10 BỆNH NHÂN DỊ THƯỜNG | mood=nghiem_trang_gia
@ nghiem_trang_gia
Đồng hồ cổ trên tường thong thả điểm mười hai tiếng chuông trầm đục. Mười hai giờ đêm tại Phòng Cấp Cứu Tạo Hóa, thuộc Bệnh Viện Đa Khoa Tiến Hóa. :: Toàn cảnh sảnh trước của Bệnh Viện Đa Khoa Tiến Hóa phong cách cổ điển thập niên 1950, biển đèn neon chữ thập đỏ phát sáng le lói trong màn mưa đêm; {NO_HERO}.
Bên ngoài trời tối đen như mực, những cơn gió lạnh rít qua từng khe cửa và mưa bắt đầu trút xuống như thác đổ. :: Cửa sổ kính lớn của phòng cấp cứu mờ đi vì những vệt nước mưa chảy dài, bên ngoài là hàng cây nghiêng ngả trong gió bão; {NO_HERO}.
Tôi vừa rót một tách cà phê đen nóng, định bụng sẽ có một ca trực đêm yên bình để đọc nốt mấy bài báo cáo khoa học vừa gửi từ viện nghiên cứu. :: Trong phòng làm việc ấm cúng, {DOCTOR} đang ngồi bên bàn gỗ cổ điển, một tay nâng tách cà phê bốc khói, tay kia lật giở một tập hồ sơ y khoa dày cộp.
Nhưng các đồng nghiệp thân mến, làm bác sĩ ở cái bệnh viện kỳ dị này thì đừng bao giờ mong có hai từ bình yên trong từ điển! [laughter] :: Cận cảnh {DOCTOR} nhấp một ngụm cà phê rồi bất ngờ mở to mắt nhìn về phía cửa sổ sổ hành lang, chân mày hơi nhướn lên vẻ hoài nghi.
Bởi vì đúng lúc giọt cà phê đầu tiên chạm vào đầu lưỡi, còi báo động đỏ trên trần nhà đột ngột hú lên xé toạc màn đêm tĩnh lặng! :: Đèn xoay báo động màu đỏ trên trần hành lang bệnh viện chớp nháy liên hồi, các vệt sáng đỏ quét loang loáng trên các bức tường màu xanh phẫu thuật; {NO_HERO}.
@cast co_tro_ly
Bác sĩ trưởng khoa ơi nguy to rồi! Mười chiếc xe cứu thương quân sự cùng lúc phanh cháy lốp trước sảnh đón bệnh nhân! :: {NURSE} hớt hải đẩy tung cánh cửa đôi của phòng trực, chiếc mũ y tá lệch hẳn sang một bên, hai tai thỏ dựng đứng run bần bật vì hoảng sợ.
Cô y tá thở không ra hơi, hai tai thỏ run lẩy bẩy, trên tay cầm một xấp phiếu tiếp nhận bệnh nhân dày như cuốn danh bạ điện thoại! :: Cận cảnh gương mặt mếu máo của {NURSE}, hai tay ôm chặt tập giấy tờ bệnh án đang bay lả tả xuống sàn hành lang; {NO_HERO}.
Toàn là những ca cấp cứu kỳ dị chưa từng xuất hiện trong bất kỳ cuốn giáo trình y khoa nào suốt năm trăm triệu năm qua bác sĩ ơi! :: {NURSE} hoa chân múa tay chỉ ra phía sảnh lớn, vẻ mặt hoang mang tột độ như vừa nhìn thấy quái vật ngoài hành tinh; {NO_HERO}.
@ don_dap
Tôi vội buông tách cà phê, kẹp chặt bảng bệnh án bìa da dưới nách rồi sải bước dài lao thẳng ra khu vực sảnh tiếp đón trung tâm! :: {DOCTOR} sải bước dài dọc hành lang bệnh viện, áo blouse trắng tung bay theo nhịp chạy, ống nghe y tế đung đưa trước ngực.
Cửa trượt tự động bật mở toang, một luồng gió lạnh buốt ùa vào cùng ánh đèn pha chớp nháy loạn xạ của đoàn xe cứu thương xếp hàng dài dằng dặc! :: Cửa trượt tự động mở toang, khói lạnh và ánh đèn pha xe cứu thương chiếu rọi vào sảnh, mười chiếc cáng bệnh nhân xếp hàng dài chen chúc; {NO_HERO}.
Và khung cảnh đập vào mắt tôi thật sự là một ngày hội của những sự nổi loạn giải phẫu kinh hoàng nhất hành tinh! :: Toàn cảnh sảnh tiếp tân bệnh viện chật ních các cáng cứu thương quá khổ, các bác sĩ nội trú chạy đôn chạy đáo trong cảnh hỗn loạn; {NO_HERO}.
Bệnh nhân số một vừa bước xuống xe đã làm rung chuyển cả sàn nhà bê tông cốt thép: một anh Khỉ Đột Lưng Bạc nặng hai trăm ki-lô-gam đang ôm bụng khóc ròng! :: {GORILLA} to xác ngồi bệt xuống sàn phòng khám, hai tay ôm chặt cái bụng tròn ủng căng tròn như quả bóng bay, mặt mếu máo kêu đau; {NO_HERO}.
Cơ bắp cánh tay cuồn cuộn như lực sĩ cử tạ hạng nặng, nhưng gương mặt thì méo xẹo vì những cơn co thắt dữ dội từ bên trong ổ bụng khổng lồ! :: Cận cảnh bắp tay gân guốc của khỉ đột đang ôm chặt lấy chiếc bụng tròn phình to tướng phát ra tiếng ùng ục; {NO_HERO}.
@ hao_hung
Ngay bên cạnh, bệnh nhân số hai là một chú Cá Thòi Lòi nhảy chồm chồm trên sàn gạch, kiên quyết từ chối nằm vào bể nước và đòi đi bộ bằng hai cái vây ngực! :: {MUDSKIPPER} dùng hai vây ngực chống nạng nhảy lóc chóc quanh chân các nhân viên y tế, miệng ngoác ra đòi trèo lên bàn khám; {NO_HERO}.
Đôi mắt to tròn trên đỉnh đầu chú cá chớp chớp liên hồi, vừa nhảy vừa ngoác miệng đòi nhân viên y tế phải mang nước bùn ngập mặn ra phục vụ! :: {MUDSKIPPER} bám chặt vào chân một chiếc bàn inox, phùng mang trợn mắt nhìn các y tá đang lúng túng cầm xô nước sạch; {NO_HERO}.
Bệnh nhân số ba là một cô Ong Bắp Cày Ngọc phát sáng xanh biếc lộng lẫy, vừa vào cửa đã giật phăng chiếc dao mổ của y tá đòi tự tay phẫu thuật não cho các bệnh nhân khác! :: {WASP} bay lơ lửng giữa không trung, tay cầm chiếc dao mổ siêu nhỏ khua khoắng đầy tự tin khiến các bác sĩ nội trú phải lùi bước; {NO_HERO}.
Chiếc đuôi nhọn hoắt phát ra ánh kim loại lạnh tanh, sẵn sàng chích nọc vào bất kỳ ai dám cản đường hành nghề ngoại khoa của cô nàng! :: Cận cảnh chiếc kim nọc nhọn hoắt như kim tiêm vi phẫu thuật dưới bụng {WASP} đang nhấp nháy ánh xanh ngọc bích; {NO_HERO}.
@ bi_hai
Bệnh nhân số bốn làm sập luôn chiếc cáng cứu thương chịu tải nặng của viện: một khối thịt khổng lồ hai tấn hình cái đĩa tròn, chính là Cá Mặt Trăng! :: {MOLA} nằm bẹp dí trên chiếc cáng sắt quá khổ, hai chiếc vây dài ngoằng quét qua quét lại trên sàn, đôi mắt to tròn ngơ ngác nhìn trần nhà; {NO_HERO}.
Toàn bộ phần đuôi cá bị cắt cụt lủn không còn một mẩu cuống đuôi, nằm ngửa tênh hênh trên cáng với đôi mắt to tròn ngơ ngác như kẻ mất hồn! :: Cận cảnh khuôn mặt dẹt phẳng lì của chú cá mặt trăng hai tấn đang thở từng hơi ngắt quãng, miệng tròn xoe như chữ o; {NO_HERO}.
Bệnh nhân số năm là một chú Vẹt Kakapo béo tròn lông xanh rêu, đang cố dùng mỏ khoằm và móng vuốt trèo lên nóc máy khử rung tim! :: {KAKAPO} mập mạp bám chặt vào dây điện của máy sốc tim, hai cánh ngắn cũn cố vỗ phành phạch để giữ thăng bằng; {NO_HERO}.
Chú vẹt béo múp nặng bốn cân liên tục vỗ hai chiếc cánh ngắn cũn cỡn, miệng lẩm bẩm tuyên bố chuẩn bị bay lượn trên bầu trời phòng cấp cứu! :: {KAKAPO} ngửa cổ lên trần nhà phát ra tiếng kêu trầm đục rền vang như tiếng sấm nhỏ làm rung chuyển tủ thuốc; {NO_HERO}.
@ don_dap
Bệnh nhân số sáu là anh chàng Lợn Hươu Babirusa với bốn chiếc răng nanh mọc ngược dị thường đang gõ lách cách vào cánh cửa kính phòng chụp chiếu! :: {BABIRUSA} đứng trước gương soi mặt, dùng móng trước vuốt ve hai chiếc nanh hàm trên mọc xuyên qua sống mũi uốn ngược về phía trán; {NO_HERO}.
Hai chiếc nanh trên đâm xuyên qua da sống mũi cong vút về phía trán như chuẩn bị tự đâm thủng hộp sọ đến nơi rồi! :: Bản chụp X-quang sơ bộ vùng đầu của lợn babirusa hiển thị độ cong nguy hiểm của cặp nanh hàm trên sát sạt xương sọ; {NO_HERO}.
Bệnh nhân số bảy là một quý cô Hươu Cao Cổ cao kều, chiếc cổ dài chạm sát trần nhà khiến máy đo huyết áp của bệnh viện vừa gắn vào đã nổ tung vì áp suất quá cao! :: {GIRAFFE} cúi gập cổ xuống để chui qua cửa phòng khám, dải băng đo huyết áp màu đỏ quấn quanh cổ đang rung bần bật; {NO_HERO}.
Cô nàng cúi đầu xuống nhìn tôi với ánh mắt hiền từ, nhưng mạch máu ở cổ đang đập thình thịch như đường ống cao áp công nghiệp! :: Cận cảnh đường tĩnh mạch cổ to như ngón tay cái của hươu cao cổ đang phập phồng theo từng nhịp tim mạnh mẽ; {NO_HERO}.
@ bi_hai
Bệnh nhân số tám là Cò Mỏ Giày đứng sừng sững như tượng đá giữa cửa ra vào, ánh mắt lạnh như tiền nhìn chằm chằm vào tôi suốt mười phút không hề chớp mắt! :: {SHOEBILL} đứng bất động ngay giữa lối đi hành lang, chiếc mỏ guốc khổng lồ chúc xuống, xung quanh không ai dám bước qua; {NO_HERO}.
Chiếc mỏ guốc khổng lồ dài hai mươi tư xăng-ti-mét kẹp chặt lại, toát ra một sát khí lạnh gáy khiến chẳng một bác sĩ nội trú nào dám bước qua lối đi! :: Gương mặt xám xịt của chú cò mỏ giày đứng im như hóa thạch, chỉ có hơi thở nhè nhẹ phả ra từ đầu mỏ nhọn; {NO_HERO}.
Bệnh nhân số chín là Nhím Lông Nhọn béo tròn đang cọ lưng vào tường rụng lả tả ba mươi ngàn chiếc gai sắc nhọn như một bãi mìn di động giữa lối đi! :: {PORCUPINE} lững thững đi dọc hành lang, những chiếc gai trắng đen sau lưng dựng đứng đâm thủng một hộp giấy y tế bên cạnh; {NO_HERO}.
Và bệnh nhân số mười là chú Nhện Lặn Chuông tí hon đang ôm chặt một bong bóng khí trong cốc nước, cắn đứt dây thở và từ chối hít thở oxy của bệnh viện! :: {SPIDER} bơi lơ lửng trong một cốc thủy tinh đặt trên quầy tiếp tân, ôm quả bóng khí lấp lánh như viên pha lê dưới bụng; {NO_HERO}.
Những ca bệnh này thoạt nhìn như một sự hỗn loạn vô lý, nhưng thực chất là mười kỳ tích tiến hóa đang cùng lúc hội ngộ dưới một mái nhà! :: {DOCTOR} đứng giữa sảnh, ngắm nhìn mười sinh vật kỳ dị với ánh mắt ngập tràn sự tò mò và lòng kính trọng khoa học sâu sắc.
@ nghiem_trang_gia
[sigh] Tôi hít một hơi thật sâu, gõ mạnh chiếc bút bi xuống bảng bệnh án kẹp kim loại để lập lại trật tự cho toàn thể căn phòng. :: {DOCTOR} đứng giữa phòng hồi sức trung tâm, giơ cao bảng kẹp bệnh án da đen, ánh mắt nghiêm nghị nhìn bao quát toàn bộ căn phòng.
Toàn thể y bác sĩ chú ý! Đêm nay Phòng Cấp Cứu Tạo Hóa tiếp nhận mười ca bệnh được coi là những lỗi thiết kế khó hiểu nhất của tự nhiên! :: {BOARD} sáng đèn rực rỡ trên tường trung tâm, mười ô hồ sơ bệnh án lần lượt hiện lên với biểu tượng của mười loài vật và sóng điện tim ECG chạy dài.
Chúng ta sẽ không phán xét, không hoảng loạn. Chúng ta sẽ đưa từng bệnh nhân vào sáu khoa chuyên môn để giải phẫu và chẩn đoán chính xác! :: {DOCTOR} lật giở từng trang bệnh án, tay chỉ về phía các biển chỉ dẫn phòng khám chuyên khoa ở cuối hành lang.
Mỗi một nét dị thường trên cơ thể của mười bệnh nhân này đều chứa đựng những bí mật sinh tồn đỉnh cao mà khoa học hiện đại phải nghiêng mình thán phục! :: Cận cảnh ánh mắt kiên định và phong thái đĩnh đạc của {DOCTOR} làm các nhân viên y tế lập tức lấy lại bình tĩnh và kỷ luật.
Tôi hứa rằng sau đêm nay, các đồng nghiệp sẽ có một cái nhìn hoàn toàn mới về cách mà tự nhiên vận hành sự sống trên Trái Đất này! :: {DOCTOR} đặt tay lên ngực áo, mỉm cười tự tin nhìn khắp lượt mười bệnh nhân đang chăm chú lắng nghe.
@cast phat_thanh_vien
Thông báo toàn viện: Bác Sĩ Trưởng Khoa bắt đầu ca hội chẩn khẩn cấp! Khoa Cấp Cứu Ban Đầu chuẩn bị đón bệnh nhân số một! :: Loa phóng thanh treo góc tường bệnh viện phát ra âm thanh rè rè, các y tá chạy hối hả chuẩn bị các dụng cụ y tế; {NO_HERO}.
@ hao_hung
Được rồi các đồng nghiệp! Đeo găng tay y tế vào, bật đèn phẫu thuật lên! Ca trực đêm kinh hoàng nhất lịch sử tiến hóa chính thức bắt đầu! :: {DOCTOR} đeo đôi găng tay cao su màu trắng vào tay đánh tách một cái, ngẩng cao đầu bước vào phòng khám số một.
"""

# S02:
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
Hệ tiêu hóa thông thường của con người hay các loài ăn quả hoàn toàn bất lực trước lượng chất xơ thô cellulose khổng lồ và dai nhách này. :: Kính hiển vi quang học phóng đại cấu trúc sợi cellulose cứng như sợi thép đan xen chằng chịt trong phiến lá cây; {NO_HERO}.
Nếu chúng ta ăn đống lá cây xơ xác đó vào bụng, dạ dày sẽ bị thủng hoặc tắc ruột ngay lập tức vì không thể tiêu hóa nổi! :: Hình ảnh so sánh dạ dày đơn giản của người với đường ruột đồ sộ dài ngoằng của khỉ đột; {NO_HERO}.
@ don_dap
Nhưng tạo hóa đã trang bị cho khỉ đột một chiếc manh tràng và đại tràng với dung tích khổng lồ, chứa hàng nghìn tỷ vi khuẩn kỵ khí chuyên biệt! :: Cận cảnh các cụm vi khuẩn đường ruột có ích màu xanh ngọc bích đang bám quanh các sợi lá và phân hủy cellulose; {NO_HERO}.
Các vi khuẩn cộng sinh này làm việc miệt mài ngày đêm để bẻ gãy các liên kết phân tử cellulose cứng rắn nhất thành các hợp chất đơn giản hơn. :: Minh họa các enzym vi sinh vật cắt đứt các chuỗi phân tử đường phức tạp trong thành tế bào thực vật; {NO_HERO}.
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
Ca cấp cứu số một của Phòng Cấp Cứu Tạo Hóa hoàn thành xuất sắc! Giờ thì y tá, chuyển ngay hồ sơ ca số hai sang Khoa Hô Hấp Ngược cho tôi! :: {DOCTOR} đóng sập tập bệnh án số một lại, bước nhanh sang phòng khám chuyên khoa bên cạnh.
"""

# S03:
s03 = """# scene03 | KHOA HÔ HẤP | BỆNH NHÂN NHỆN LẶN CHUÔNG | Khoa Hô Hấp: Bình dưỡng khí tự dệt | LẶN HAI MƯƠI TƯ GIỜ DƯỚI NƯỚC | mood=tram_bi_an
@ tram_bi_an
Cánh cửa phòng khám Khoa Hô Hấp Ngược mở ra với một bầu không khí ẩm ướt lạ thường. :: {DOCTOR} đẩy cửa bước vào phòng khám hô hấp có các bồn nước và ống dẫn oxy, {NURSE} đang đứng bối rối bên cạnh một chiếc chậu thủy tinh trong suốt.
Và bệnh nhân số hai đang nằm trong một tình huống dở khóc dở cười nhất từ trước tới nay trong lịch sử cấp cứu của chúng tôi. :: Khung cảnh căn phòng khám chuyên khoa với các bình dưỡng khí cao áp xếp hàng, nhưng giữa bàn khám lại là một chậu nước đầy rong rêu; {NO_HERO}.
Chú Nhện Lặn Chuông tí hon dài chưa đầy hai xăng-ti-mét đang dùng hết sức bình sinh để... trốn khỏi chiếc mặt nạ thở oxy nhi khoa! :: Cận cảnh {SPIDER} màu nâu đen tám chân thoăn thoắt bò qua mép chiếc mặt nạ dưỡng khí mini, lao thẳng vào làn nước trong veo; {NO_HERO}.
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
Không chỉ dừng lại ở chiếc áo giáp khí di động đó, con nhện còn tiến hành xây dựng cả một căn cứ quân sự ngầm dưới đáy hồ! :: Chú {SPIDER} bắt đầu kéo những sợi tơ trong suốt đan dệt giữa hai nhánh rong rêu thủy sinh; {NO_HERO}.
@ tram_bi_an
Kỳ quan thực sự nằm ở chiếc chuông lặn mà chú nhện dệt nên dưới đáy hồ bằng chính những sợi tơ chuyên dụng của mình! :: Dưới đáy nước, chiếc chuông lặn bằng tơ nhện hình chiếc chuông úp ngược phát sáng trắng bạc, chứa đầy không khí trong suốt; {NO_HERO}.
Nó nhả ra những sợi tơ nhện không thấm nước đặc biệt, đan kết chúng thành một mái vòm hình chiếc chuông úp ngược neo chặt vào các thân rong rêu thủy sinh. :: Chú {SPIDER} thoăn thoắt dùng các chân sau dệt từng đường tơ trắng muốt đan xen chằng chit thành một mạng lưới vô cùng bền chắc; {NO_HERO}.
Sau đó, nhện liên tục ngoi lên mặt nước, dùng bụng vận chuyển từng bọt khí lớn lặn xuống nhả vào bên trong mái vòm tơ. :: Từng bọt khí được nhả ra tích tụ dần bên dưới mái vòm, đẩy toàn bộ nước ra ngoài và biến chiếc vòm tơ thành một căn phòng chứa đầy không khí khô ráo! :: Mái vòm tơ căng phồng lên như một quả bóng khí trong suốt, chú {SPIDER} thong thả chui vào bên trong ngồi nghỉ ngơi khô ráo; {NO_HERO}.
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
Bệnh nhân số hai đã tìm lại được bầu không khí quen thuộc! Giờ thì mời toàn đội di chuyển sang Khoa Chấn Thương Chỉnh Hình để đón tiếp một vận động viên điền kinh có vây! :: {DOCTOR} sải bước ra khỏi phòng khám hô hấp, hướng thẳng về phía phòng chỉnh hình đang có tiếng đập huỳnh huỵch ngoài cửa.
"""

# S04:
s04 = """# scene04 | CHẤN THƯƠNG | BỆNH NHÂN CÁ THÒI LÒI | Khoa Chỉnh Hình: Cá đi bộ đòi trèo cây | VÂY NGỰC THÀNH TAY VÀ THỤT MẮT | mood=don_dap
@ don_dap
Vừa bước qua ngưỡng cửa Khoa Chấn Thương Chỉnh Hình, một bóng đen nhỏ xíu đã phi thân vèo qua sát sạt chóp mũi tôi rồi bám chặt lên rèm cửa sổ! :: {DOCTOR} nghiêng đầu né trong tích tắc, một bóng dáng nhỏ xíu màu nâu lấm chấm xanh ngọc bám chặt vào mép rèm cửa sổ bằng vải; {NO_HERO}.
Tôi giật thót mình lùi lại một bước, đưa mắt nhìn lên thanh treo rèm bằng gỗ sồi ở độ cao gần hai mét so với mặt sàn. :: Thanh rèm cửa sổ bằng gỗ rung rinh nhẹ, một sinh vật nhỏ thó đang dùng hai chiếc vây trước bám chặt vào mép vải như giác hút; {NO_HERO}.
Đó là bệnh nhân số ba của chúng ta: chú Cá Thòi Lòi trứ danh đến từ những cánh rừng đước ngập mặn Cà Mau bạt ngàn của Việt Nam! :: Cận cảnh {MUDSKIPPER} bám trên mép gỗ rèm cửa, hai con mắt tròn xoe nằm chót vót trên đỉnh đầu xoay ba trăm sáu mươi độ độc lập nhau; {NO_HERO}.
Đôi mắt to tròn lồi hẳn ra ngoài hộp sọ như hai chiếc kính tiềm vọng mini đang chớp chớp nhìn tôi với vẻ mặt đầy thách thức và tinh quái! :: Khuôn mặt ngộ nghĩnh của cá thòi lòi với chiếc miệng rộng ngoác đang phát ra những tiếng phì phì nhỏ xíu như tiếng còi hơi; {NO_HERO}.
Cái đuôi khỏe khoắn của chú cá quẫy lia lịa, hai vây ngực bè to như đôi bàn tay bám chặt vào mép rèm không chịu buông ra dù chỉ nửa tấc! :: {MUDSKIPPER} ngọ nguậy thân mình, lớp da màu nâu xám lấp lánh những hạt bùn khoáng mịn màng; {NO_HERO}.
@cast co_tro_ly
Bác sĩ ơi em bảo nó nằm xuống cáng cứu thương mà nó nhảy một phát xa cả mét rồi leo tót lên rèm cửa sổ ngồi hát! :: {NURSE} cầm chiếc vợt lưới đứng dưới chân rèm cửa, ngửa cổ lên nhìn con cá vẻ mặt dở khóc dở cười.
Cá gì mà không chịu bơi dưới nước, cứ đòi làm vận động viên điền kinh vượt rào rồi trèo cây như khỉ thế này hả trời! :: {NURSE} lắc đầu ngao ngán, chiếc mũ y tá lại tụt xuống trán trong khi chú cá trên rèm cửa vẫn thản nhiên vẫy đuôi trêu ngươi; {NO_HERO}.
Em mang cả chậu nước mát rượi ra dụ mà nó còn quẫy đuôi hắt nước vào mặt em rồi nhảy phắt lên xà nhà kìa bác sĩ! :: {NURSE} giơ chiếc chậu nước rỗng lên than thở với bác sĩ trưởng khoa; {NO_HERO}.
@ hao_hung
[laughter] Xuống đây nào anh bạn nhỏ của rừng ngập mặn Cà Mau! Để tôi kiểm tra xem hệ thống cơ xương của cậu có bị tổn thương sau cú nhảy ngoạn mục vừa rồi không nhé! :: {DOCTOR} nhẹ nhàng đưa bàn tay ra, chú {MUDSKIPPER} nhảy tót xuống đậu ngay ngắn trên lòng bàn tay bác sĩ, hai vây ngực chống vững chãi như hai cánh tay lực sĩ.
Tôi đặt chú cá lên chiếc bàn khám bọc đệm êm ái, bật chiếc đèn rọi sáng để quan sát kỹ cấu trúc chi trước kỳ lạ của nó. :: {DOCTOR} dùng một chiếc panh y tế đầu bọc cao su nhẹ nhàng nâng chiếc vây ngực bên phải của con cá lên kiểm tra độ linh hoạt của các khớp xương.
Các đồng nghiệp nhìn kỹ mà xem: đây không phải là một chiếc vây cá thông thường dùng để quạt nước bơi lội trong làn sóng! :: Bức vẽ giải phẫu xương chi trước của cá thòi lòi, các tia vây mềm đã thoái hóa nhường chỗ cho khối cơ bắp và xương khớp gốc vây phát triển vạm vỡ; {NO_HERO}.
Đây là một kiệt tác chỉnh hình cơ xương khớp mà tạo hóa đã dày công đẽo gọt suốt hàng chục triệu năm qua! :: Sơ đồ so sánh bộ xương vây cá thòi lòi với cấu trúc xương chi trước của các loài động vật bốn chân trên cạn đầu tiên; {NO_HERO}.
Cặp vây ngực của cá thòi lòi sở hữu một khối cơ bắp lực lưỡng và các đốt xương gốc vây kéo dài, hoạt động y hệt như khớp vai và khớp khuỷu tay của động vật trên cạn! :: Mô hình 3D minh họa chuyển động gập duỗi nhịp nhàng của vây ngực giúp con cá bước từng bước vững chắc trên bãi bùn lầy; {NO_HERO}.
@ don_dap
Khi cần di chuyển trên bãi bùn lầy lội trơn trượt, nó chống hai chiếc vây ngực xuống đất rồi nhấc bổng toàn bộ thân mình về phía trước từng bước một. :: {MUDSKIPPER} bước đi thoăn thoắt trên mặt bàn khám y tế, hai vây ngực chống xuống như đôi nạng gỗ nâng đỡ cơ thể dẻo dai; {NO_HERO}.
Cặp vây bụng bên dưới lại dính liền với nhau tạo thành một chiếc đĩa hút chân không cực kỳ bám dính! :: Mặt dưới bụng cá thòi lòi hiển thị chiếc giác hút tròn xoe giúp con cá bám chặt vào vỏ cây trơn trượt mà không bị tuột ngã; {NO_HERO}.
Nhờ chiếc đĩa hút này, cá thòi lòi có thể dễ dàng leo thoăn thoắt lên những chiếc rễ cây đước dựng đứng cao cả mét để tránh thủy triều hoặc trốn kẻ thù! :: Cảnh một chú cá thòi lòi bám chặt vào rễ cây đước đung đưa trên mặt nước triều dâng giữa rừng ngập mặn Cà Mau; {NO_HERO}.
Và khi cần tăng tốc săn mồi hoặc tháo chạy khẩn cấp, nó uốn cong chiếc đuôi cơ bắp hình chữ U rồi bật mạnh ra như một chiếc lò xo thép! :: {MUDSKIPPER} uốn cong đuôi trên mặt bùn rồi bật nảy người lên không trung như một chú ếch nhảy; {NO_HERO}.
Cú búng đuôi uy lực đó phóng vọt toàn bộ cơ thể bay xa gấp bốn lần chiều dài thân mình trong chớp mắt, biến nó thành nhà vô địch nhảy xa của thế giới loài cá! :: Hình ảnh đường bay hình parabol của chú cá thòi lòi lướt qua mặt nước bùn với vận tốc đáng kinh ngạc; {NO_HERO}.
Vào mùa sinh sản, những con đực còn tổ chức những giải đấu nhảy cao ngoạn mục trên bãi bùn, giương vây lưng sặc sỡ để thu hút bạn tình! :: Đàn cá thòi lòi đực nhảy nảy tưng tưng trên bãi bùn lầy, vây lưng giương cao rực rỡ sắc màu dưới ánh mặt trời rực rỡ; {NO_HERO}.
@ tram_bi_an
Nhưng điều làm các nhà sinh vật học và y khoa tim mạch đau đầu nhất suốt hàng thế kỷ qua là: Tại sao một con cá rời khỏi nước hàng giờ đồng hồ mà không hề bị ngạt thở? :: {DOCTOR} dùng kính lúp y khoa soi vào vùng mang và lớp da ẩm ướt của chú cá thòi lòi trên bàn khám.
Bất kỳ một con cá chép hay cá hồi nào khi bị vớt lên cạn chỉ sau vài phút là các lá mang sẽ dính bết vào nhau, mất diện tích tiếp xúc và chết ngạt tức khắc. :: Hình ảnh so sánh các phiến mang cá thông thường bị xẹp lép dính chặt trên cạn với khoang mang phồng to vững chãi của cá thòi lòi; {NO_HERO}.
Nghiên cứu kinh điển của giáo sư Gordon trên Tạp Chí Sinh Học Thực Nghiệm đã giải mã bí mật sinh tồn phi thường này: :: Sơ đồ y học hiển thị luồng khí oxy thẩm thấu qua hai con đường: bề mặt da giàu mao mạch và khoang mang đóng kín; {NO_HERO}.
Cá thòi lòi đã phát triển một hệ thống hô hấp kép đa tầng cực kỳ độc đáo để thích nghi trọn vẹn với cuộc sống nửa cạn nửa nước. :: Hình vẽ mặt cắt ngang cơ thể cá hiển thị mạng lưới mạch máu đỏ rực phân bố dày đặc dưới da và trong niêm mạc vòm miệng; {NO_HERO}.
Lớp da ẩm ướt và toàn bộ niêm mạc khoang miệng của nó chứa một mạng lưới mao mạch dày đặc, đảm nhiệm tới năm mươi đến sáu mươi phần trăm lượng oxy hấp thụ khi ở trên cạn! :: Cận cảnh cấu trúc mao mạch máu đỏ tươi đan xen dưới lớp biểu bì da cá thòi lòi đang hấp thu oxy trực tiếp từ không khí; {NO_HERO}.
Chỉ cần lớp da giữ được độ ẩm tự nhiên, nó có thể thảnh thơi đi dạo trên bãi bùn phơi nắng suốt cả buổi chiều mà không hề cảm thấy ngột ngạt! :: Chú {MUDSKIPPER} nằm dài trên bãi bùn ngập nắng, thỉnh thoảng lăn mình một vòng trong vũng bùn ướt để làm ẩm lớp da hô hấp; {NO_HERO}.
Thậm chí dưới đáy hang bùn sâu hun hút ngập nước thiếu khí, nó còn biết ngậm từng ngụm không khí từ trên mặt đất lặn xuống nhả vào hang để nuôi dưỡng bầy trứng non! :: Hình ảnh chú cá thòi lòi nhả bọt khí tạo túi dưỡng khí ngầm trong hang bùn nuôi dưỡng ổ trứng bám trên vách hang; {NO_HERO}.
@ don_dap
Đồng thời, mỗi lần rời khỏi vũng nước, nó sẽ ngậm đầy một lượng nước giàu oxy vào hai khoang mang phồng to như hai quả bóng hai bên má! :: Hai bên má của {MUDSKIPPER} phồng căng tròn như quả bóng nhỏ, giữ kín lượng nước dự trữ để giữ ẩm cho các lá mang bên trong; {NO_HERO}.
Hai lỗ mang khép chặt lại như van đóng kín, giữ cho các lá mang bên trong luôn ngập trong nước dự trữ để tiếp tục trao đổi khí liên tục. :: Minh họa các van cơ học ở nắp mang đóng chặt giữ kín lượng nước bên trong không cho thất thoát ra ngoài môi trường; {NO_HERO}.
Nếu bạn ép một con cá thòi lòi ngâm mình mãi mãi dưới đáy nước tù đọng thiếu oxy, nó sẽ bị... chết đuối vì ngạt thở do không thể ngoi lên hít thở không khí! Thật sự là một nghịch lý sinh học quá đỗi buồn cười! [laughter] :: {DOCTOR} nháy mắt cười hóm hỉnh, tay khẽ gõ nhẹ vào tấm bảng bệnh án ghi chép chẩn đoán.
Và hãy nhìn kỹ vào đôi mắt to tròn ngộ nghĩnh của nó mà xem! Một màn ảo thuật y khoa chuẩn bị diễn ra ngay trước mắt các bạn đây! :: Cận cảnh gương mặt ngộ nghĩnh của {MUDSKIPPER} đang chớp mắt một cách kỳ lạ; {NO_HERO}.
Bụp! Đôi mắt to tròn trên đỉnh đầu bất ngờ thụt sâu xuống khoang miệng rồi lại nhô lên ngay lập tức! :: Hình ảnh giải phẫu chụp cắt lớp khoang sọ cho thấy cơ kéo nhãn cầu thụt toàn bộ mắt xuống một túi chứa nước bên dưới đáy hốc mắt; {NO_HERO}.
Nghiên cứu của tiến sĩ Michel đã chỉ ra rằng: hành động thụt mắt này vừa giúp bôi trơn nhãn cầu bằng lượng nước dự trữ trong hốc mắt, vừa tạo ra áp lực âm trong miệng để đẩy con mồi trôi tuột xuống thực quản! :: Sơ đồ cơ học mô phỏng chuyển động thụt nhãn cầu tạo lực ép khoang miệng nuốt gọn một chú giun nhỏ vào dạ dày; {NO_HERO}.
@ am_ap
Bệnh nhân số ba hoàn toàn khỏe mạnh! Hệ cơ xương vây ngực phát triển vượt bậc, khớp vai linh hoạt tuyệt hảo và phản xạ thụt mắt đạt điểm mười trọn vẹn! :: {DOCTOR} đặt chú {MUDSKIPPER} vào một khay bùn nhân tạo có rễ cây đước mô phỏng, chú cá lập tức trèo tót lên chạc cây ngồi ngắm nghía xung quanh.
Chẩn đoán của Phòng Cấp Cứu Tạo Hóa: Mang thân hình của loài cá nhưng mang trái tim quả cảm của kẻ tiên phong chinh phục đất liền! :: {DOCTOR} mỉm cười gật đầu ghi sổ bệnh án, chuẩn bị tinh thần bước ra sảnh lớn giải quyết đợt náo loạn tiếp theo.
Cho phép xuất viện! Nhưng dặn bệnh nhân lần sau có thi nhảy cao thì nhớ tránh xa thanh treo rèm cửa sổ của bệnh viện ra nhé! [laughter] :: {DOCTOR} đóng sập hồ sơ bệnh án số bốn, nghe tiếng hò reo inh ỏi ngoài phòng chờ cấp cứu báo hiệu một trận hỗn chiến mới vừa bùng nổ!
"""

# S05:
s05 = """# scene05 | PHÒNG CHỜ NÁO LOẠN | HỖN CHIẾN LÚC NỬA ĐÊM | Phòng Chờ Cấp Cứu #1: Vẹt nhảy dù và tượng đá | VẸT KAKAPO VÀ CÒ MỎ GIÀY | mood=bi_hai
@ bi_hai
[sigh] Hai giờ sáng. Tách cà phê trên bàn làm việc đã nguội ngắt từ lâu, và sảnh phòng chờ của Phòng Cấp Cứu Tạo Hóa bắt đầu biến thành một đấu trường náo loạn đúng nghĩa! :: {DOCTOR} bước ra khỏi phòng khám chỉnh hình, một tay xoa xoa vầng trán mệt mỏi, mắt nhìn bao quát sảnh phòng chờ chật kín các sinh vật kỳ dị.
Cảnh tượng đập vào mắt tôi làm tôi chỉ muốn nộp ngay một lá đơn xin nghỉ hưu non để về quê trồng rau nuôi cá cho thanh thản! [laughter] :: Toàn cảnh sảnh phòng chờ cấp cứu với ghế băng kim loại xáo trộn, bông găng y tế vương vãi, các bóng con vật nhốn nháo khắp các góc phòng; {NO_HERO}.
Ở góc bên trái phòng chờ, một đám đông bệnh nhân nhỏ đang vây quanh chiếc tủ thuốc sắt màu trắng cao hai mét rưỡi. :: Chiếc tủ thuốc y tế bằng sắt cao chót vót rung rinh bần bật, các chai lọ cồn đỏ và băng gạc trên nóc tủ va vào nhau lách cách; {NO_HERO}.
Và chót vót trên nóc tủ, chú Vẹt Kakapo béo tròn lông xanh rêu đã dùng chiếc mỏ khoằm và bốn móng vuốt bám trèo lên tới đỉnh tự bao giờ! :: {KAKAPO} đứng chênh vênh trên mép nóc tủ thuốc sắt màu trắng, bụng mỡ xệ xuống, mặt tròn ngơ ngác nhìn đàn thú bên dưới; {NO_HERO}.
Cái bụng mỡ tròn xoe nặng tới bốn ki-lô-gam của chú vẹt xệ xuống như một bao tải gạo, đung đưa chực rơi tự do xuống sàn nhà bê tông! :: Cận cảnh thân hình mũm mĩm của {KAKAPO}, hai chiếc chân ngắn có móng vuốt quặp chặt vào gờ mép tủ sắt trơn nhẵn; {NO_HERO}.
@cast chu_ngo_ngac
Các bác sĩ và bệnh nhân bên dưới chú ý! Hãy nhìn lên đây mà chiêm ngưỡng cháu nè! :: {KAKAPO} ngửa chiếc mỏ khoằm lên trần nhà, hai tai thỏ của y tá bên dưới dựng đứng lên vì sợ hãi.
Cháu là một con chim danh giá của New Zealand! Mà đã là chim thì sinh ra là để sải cánh bay lượn trên bầu trời bao la chứ không phải đi bộ lạch bạch dưới đất! :: Cận cảnh {KAKAPO} dang rộng hai chiếc cánh ngắn cũn cỡn, lông cánh màu xanh rêu rung bần bật lấy đà; {NO_HERO}.
Bây giờ cháu chuẩn bị biểu diễn màn phi thân xé gió từ nóc tủ xuống sảnh lớn cho cả bệnh viện lác mắt đây! Một, hai, ba... bay lên nào! :: Chú vẹt nhắm tịt hai mắt lại, hít một hơi thật sâu rồi nhún mạnh hai chân lấy đà nhảy vút ra khỏi nóc tủ thuốc; {NO_HERO}.
@ don_dap
Này anh bạn vẹt béo múp kia, đừng có nhảy! Dừng lại ngay kẻo gãy xương sườn bây giờ! :: {DOCTOR} vứt cả tập hồ sơ lao bổ tới giơ hai tay đỡ, các y tá xung quanh cũng hét toáng lên hoảng hốt.
Nhưng mọi lời can ngăn đều đã quá muộn màng trước quyết tâm bay lượn mù quáng của chú vẹt! :: {KAKAPO} lao mình vào không trung, hai cánh ngắn vỗ phành phạch trong tuyệt vọng nhưng trọng lượng bốn cân kéo tuột chú rơi tự do theo phương thẳng đứng; {NO_HERO}.
Trọng lực của Trái Đất lập tức nhắc nhở chú vẹt về định luật vạn vật hấp dẫn một cách vô cùng tàn nhẫn và dứt khoát! :: Hình ảnh đường rơi tự do thẳng đứng của chú vẹt tròn vo như một quả tạ rơi từ trên cao xuống đất; {NO_HERO}.
Bẹp! Chú vẹt tiếp đất bằng nguyên một cái bụng mỡ tròn vo mềm như đệm cao su ngay giữa đống gối y tế mà cô y tá vừa kịp quăng ra đỡ! :: {KAKAPO} nằm úp bụng xòe bốn vó trên đống gối bông trắng, đầu lắc lư quay mòng mòng, mắt nổi đom đóm nhưng không hề trầy xước một sợi lông; {NO_HERO}.
@ hao_hung
[laughter] Đỡ kịp rồi! Cả sảnh phòng chờ nín thở rồi đồng loạt vỗ tay rầm rộ như vừa xem xong một màn xiếc nhào lộn đỉnh cao! :: Toàn thể các bệnh nhân xung quanh vỗ tay reo hò, chú khỉ đột cười toe toét còn chú thòi lòi thì búng đuôi tán thưởng; {NO_HERO}.
Đấy, các đồng nghiệp thấy chưa? Đây chính là kỹ thuật nhảy dù úp bụng trứ danh của loài vẹt duy nhất không biết bay trên hành tinh của chúng ta! :: {DOCTOR} thở phào nhẹ nhõm cúi xuống bế chú vẹt béo tròn lên đặt lại vào chiếc ghế đệm êm ái.
Tổ tiên của Kakapo sống tách biệt trên những hòn đảo xa xôi của New Zealand suốt hàng chục triệu năm mà không hề có bất kỳ loài thú ăn thịt mặt đất nào đe dọa. :: Bản đồ New Zealand cổ đại với những cánh rừng dương xỉ nguyên sinh xanh mướt, nơi bầy vẹt kakapo thong dong đi bộ kiếm ăn dưới mặt đất; {NO_HERO}.
Vì không cần phải bay lên cao để trốn chạy kẻ thù, hệ thống cơ ức và xương lưỡi hái ở ngực của nó thoái hóa dần theo thời gian. :: Bản vẽ giải phẫu so sánh xương ức phát triển của chim bồ câu với xương ức phẳng lì thoái hóa của vẹt kakapo; {NO_HERO}.
Đổi lại, cơ thể nó tích tụ một lượng mỡ dồi dào, biến nó thành loài vẹt nặng nhất thế giới với tuổi thọ đáng kinh ngạc lên tới sáu mươi năm! :: {BOARD} bật sáng con số 4 kg và 60 năm tuổi thọ bên cạnh hình vẽ chú vẹt kakapo đang tươi cười; {NO_HERO}.
Vào mùa giao phối, những chú vẹt đực còn biết đào những chiếc hố trũng trên đỉnh đồi làm phễu khuếch đại âm thanh, phát ra tiếng kêu rền vang xa tới năm cây số trong đêm! :: Cảnh chú vẹt kakapo ngồi trong chiếc hố đất tròn phồng ngực phát ra tiếng gọi bạn tình trầm ấm vang vọng qua các dãy núi; {NO_HERO}.
Khi cần trèo lên ngọn cây rimu cao hai mươi mét để hái quả chín, nó leo trèo cừ khôi như một chú sóc nhỏ; nhưng khi xuống đất thì... cứ nhảy dù tự do rồi lấy bụng làm phao đỡ! [laughter] :: {KAKAPO} ngồi trên ghế băng, ngượng ngùng gãi đầu rồi nhặt một mẩu táo y tá đưa cho nhai tóp tép; {NO_HERO}.
@ tram_bi_an
Trong khi phòng chờ bên này đang rộn rã tiếng cười vì cú nhảy của chú vẹt, thì ở góc đối diện, một nỗi sợ hãi rợn người đang bao trùm lên toàn bộ quầy tiếp tân. :: Ánh đèn tuýp trên trần quầy tiếp tân chớp nháy chập chờn, bóng đen sừng sững của một con chim khổng lồ in trên vách tường; {NO_HERO}.
Cò Mỏ Giày vẫn đứng nguyên tại chỗ từ mười hai giờ đêm đến tận bây giờ! Không nhúc nhích một bước chân, không chớp mắt một lần, không cử động một sợi lông tơ! :: Cận cảnh gương mặt xám tro lạnh như băng của {SHOEBILL}, đôi mắt màu vàng nhạt nhìn chằm chằm vào khoảng không vô định, chiếc mỏ guốc khổng lồ chúc xuống góc bốn mươi lăm độ; {NO_HERO}.
Chiếc bóng khổng lồ của nó đổ dài trên sàn nhà dưới ánh đèn tuýp leo lét, tạo nên một cảm giác ma quái như một bức tượng thần chết đứng canh cổng địa ngục! :: Khung cảnh u ám góc hành lang với cái bóng xám xịt của chú cò cao hơn một mét đứng sừng sững giữa các dãy tủ sắt; {NO_HERO}.
@cast co_tro_ly
Bác sĩ trưởng khoa ơi cứu em với! Em ngồi trực quầy tiếp tân mà con chim khổng lồ này nó cứ đứng nhìn em trừng trừng hai tiếng đồng hồ rồi! :: {NURSE} ngồi thụp xuống dưới gầm bàn tiếp tân, chỉ dám thò hai mắt lên nhìn qua khe hở run lẩy bẩy.
Em tưởng ai mang tượng đá phong thủy đặt nhầm ở cửa, nhưng em vừa nhìn kỹ thì thấy hai lỗ mũi trên mỏ nó vẫn phả ra từng luồng hơi khói lạnh ngắt bác sĩ ơi! :: {NURSE} chỉ tay run rẩy về phía chiếc mỏ guốc khổng lồ màu vàng xám của chú chim đang đứng bất động như gỗ lim; {NO_HERO}.
@ nghiem_trang_gia
[laughter] Đừng sợ hãi cô y tá thân mến, bệnh nhân này đang kích hoạt chế độ tiết kiệm năng lượng sinh học tối thượng đấy thôi! :: {DOCTOR} bước tới quầy tiếp tân, gõ nhẹ chiếc bút bi lên mép bàn ngay trước mặt chú chim.
Cò Mỏ Giày là bậc thầy săn mồi bằng sự kiên nhẫn phục kích đỉnh cao ở các đầm lầy châu Phi hoang dã. :: Cảnh đầm lầy châu Phi mù sương ban mai, {SHOEBILL} đứng bất động như cọc gỗ ngâm mình dưới nước chờ đàn cá phổi ngoi lên; {NO_HERO}.
Nó có thể đứng im như một bức tượng đá suốt ba đến bốn tiếng đồng hồ dưới trời nắng như đổ lửa chỉ để chờ một con cá phổi sơ sẩy ngoi lên mặt nước thở! :: Biểu đồ nhịp tim và tần số hô hấp của cò mỏ giày hiển thị đường sóng phẳng lì, giảm chuyển hóa năng lượng xuống mức tối thiểu; {NO_HERO}.
Tất cả các cơ quan trong cơ thể nó chuyển sang trạng thái chuyển hóa tối thiểu để không tiêu hao một giọt calo thừa thãi nào. :: Sơ đồ nhiệt sinh học hiển thị thân nhiệt và nhịp tuần hoàn máu của cò mỏ giày hạ xuống mức ổn định hoàn hảo; {NO_HERO}.
@ don_dap
Nhưng một khi thời cơ chín muồi xuất hiện, toàn bộ khối cơ cổ và chiếc mỏ nặng cả cân sẽ bổ nhào xuống với tốc độ xé gió trong vòng một phần mười giây! :: Minh họa cú bổ nhào chớp nhoáng của chiếc mỏ guốc khổng lồ xuống mặt nước xé toạc làn sóng; {NO_HERO}.
Nên bây giờ nó chịu đứng im làm tượng phong thủy là may mắn cho cả cái bệnh viện này đấy! :: {DOCTOR} nháy mắt trêu cô y tá, làm cô y tá vừa ngượng vừa bật cười thở phào nhẹ nhõm.
Ai mà dại dột trêu chọc làm nó nổi cáu lên là chiếc mỏ thép kia nghiền nát cả chiếc bàn tiếp tân bằng gỗ này trong một nốt nhạc đấy! :: Cận cảnh chiếc móc câu sắc bén ở chóp mỏ của cò mỏ giày sáng lóa dưới ánh đèn tuýp; {NO_HERO}.
Được rồi, trật tự sảnh phòng chờ của Phòng Cấp Cứu Tạo Hóa đã tạm thời được vãn hồi! :: {DOCTOR} vỗ tay ra hiệu cho toàn thể các bệnh nhân giữ trật tự và trở về vị trí ghế ngồi của mình.
Giờ thì mời ca bệnh tiếp theo bước vào Khoa Ngoại Thần Kinh! Nữ bác sĩ mang dao mổ thần chết đang chờ đợi chúng ta bên trong phòng mổ vô trùng! :: {DOCTOR} quay gót sải bước về phía phòng phẫu thuật thần kinh, đèn mổ trên trần nhà bắt đầu bật sáng rực rỡ.
"""

# S06:
s06 = """# scene06 | PHẪU THUẬT NÃO | BÁC SĨ ONG BẮP CÀY NGỌC | Khoa Ngoại Thần Kinh: Dao mổ biến thành zombie | HAI PHÁT CHÍCH THẦN KINH NÃO BỘ | mood=tram_bi_an
@ tram_bi_an
Đèn chùm phẫu thuật tròn xoe trên trần Khoa Ngoại Thần Kinh bật sáng rực rỡ, chiếu ánh sáng trắng lạnh buốt xuống mặt bàn mổ inox sáng choang. :: Đèn chùm phẫu thuật hình tròn sáng lóa chiếu xuống bàn mổ inox sáng bóng, {DOCTOR} đứng bên cạnh đeo khẩu trang y tế và găng tay cao su.
Không khí vô trùng lạnh lẽo và mùi cồn sát trùng thoang thoảng bao trùm toàn bộ căn phòng mổ tĩnh mịch. :: Cận cảnh các khay inox đựng kéo vi phẫu, kẹp gắp và ống tiêm được xếp đặt ngăn nắp chuẩn bị cho ca đại phẫu; {NO_HERO}.
Nhưng đứng đối diện với tôi trên bàn mổ lúc này không phải là một bệnh nhân đang nằm run rẩy chờ được phẫu thuật cấp cứu! :: Trên khay inox vô trùng, {WASP} màu xanh ngọc bích phát sáng ánh kim loại đang giơ chiếc dao mổ vi phẫu thuật lên ngắm nghía, ánh mắt sắc lẹm đầy tự tin.
Đó là một sinh vật tí hon dài chưa đầy ba xăng-ti-mét nhưng toàn thân tỏa ra ánh hào quang xanh ngọc bích kim loại lộng lẫy và ma mị! :: Cận cảnh thân hình thon thả óng ánh sắc xanh lục và tím biếc của {WASP}, đôi cánh mỏng trong suốt khẽ rung rinh phát ra tiếng vo ve êm ái; {NO_HERO}.
Ong Bắp Cày Ngọc, sát thủ ngoại khoa khét tiếng và tàn nhẫn nhất trong toàn bộ vương quốc côn trùng nhiệt đới! :: Chú ong ngọc bước đi thanh mảnh trên những chiếc chân dài như gọng kìm, chiếc đầu nhỏ xoay chuyển linh hoạt đầy vẻ tính toán; {NO_HERO}.
@cast co_tro_ly
Bác sĩ trưởng khoa ơi em đưa nó vào đây để khám vết sứt nhỏ ở cánh sau, thế mà nó vừa nhìn thấy bộ dao kéo mổ não là mắt nó sáng rực lên! :: {NURSE} đứng ở góc phòng, tay cầm khay gạc y tế che nửa mặt, giọng run run chỉ về phía cô ong bắp cày ngọc.
Nó giật phăng chiếc dao mổ vi phẫu số mười một của em rồi giơ lên hoa mấy đường kiếm đạo, đòi tự tay thực hiện ca mổ thần kinh tiếp theo cho bệnh viện đấy bác sĩ ơi! :: {NURSE} mếu máo chỉ tay vào chiếc dao mổ sáng loáng đang nằm gọn trong đôi chân trước khéo léo của cô ong bắp cày ngọc; {NO_HERO}.
@ hao_hung
[laughter] Hãy cẩn thận và giữ khoảng cách an toàn cô y tá thân mến! Đừng bao giờ đánh giá thấp tay nghề ngoại khoa của nữ bác sĩ thần kinh tàn bạo nhất hành tinh này! :: {DOCTOR} kéo khẩu trang xuống cằm, mỉm cười cúi xuống quan sát chiếc vòi chích nọc nhọn hoắt như kim tiêm vi mô của cô ong.
Trong khi các bác sĩ phẫu thuật thần kinh của loài người chúng ta phải mất hơn mười năm rèn luyện gian khổ và sử dụng kính hiển vi điện tử đắt tiền mới dám mổ não, :: Bức tranh so sánh phòng phẫu thuật thần kinh hiện đại của con người với môi trường săn mồi tự nhiên của loài ong bắp cày ngọc; {NO_HERO}.
thì cô nàng tí hon này đã là một bậc thầy vi phẫu thuật thần kinh bẩm sinh từ hàng triệu năm trước khi con người xuất hiện trên Trái Đất! :: {WASP} giơ chiếc vòi chích cong vút ở chóp đuôi lên, một giọt nọc độc trong suốt lấp lánh như viên kim cương đọng trên đầu kim nhọn; {NO_HERO}.
Con mồi ưa thích duy nhất của nó là những con gián nhà to xác gấp ba lần cơ thể nó, sở hữu tốc độ chạy trốn cực nhanh và bộ giáp chitin kiên cố! :: Một chú gián nhà to lớn đang bò nhanh trên sàn đất rừng, giơ hai râu dài dò đường cảnh giác cao độ; {NO_HERO}.
Nếu đối đầu trực diện bằng sức mạnh cơ bắp đơn thuần, con ong nhỏ bé chắc chắn sẽ bị con gián to khỏe đạp bẹp dúm trong tích tắc! :: Hình ảnh so sánh tương quan thể lực giữa chú gián khổng lồ cơ bắp với thân hình mảnh dẻ của chú ong bắp cày ngọc; {NO_HERO}.
Loài gián sở hữu những cú đá hậu karate cực mạnh bằng đôi chân gai góc phía sau, thừa sức hất văng kẻ săn mồi ra xa nếu con ong sơ hở! :: Hình ảnh con gián vung chân sau tung cú đá hậu phòng vệ hất văng kẻ thù trong chớp mắt; {NO_HERO}.
@ don_dap
Để khuất phục gã khổng lồ này, ong bắp cày ngọc đã phát minh ra một quy trình đại phẫu hai bước chuẩn xác đến từng phần nghìn mi-li-mét! :: Sơ đồ giải phẫu hệ thần kinh của gián với các hạch thần kinh ngực và hạch não bộ phát sáng màu vàng cam; {NO_HERO}.
Bước thứ nhất trong ca mổ: ong lao xuống chớp nhoáng như một tia chớp xanh, dùng hàm kẹp chặt lấy khớp cổ con gián rồi uốn cong chiếc đuôi sắc nhọn. :: {WASP} bổ nhào xuống lưng gián, cong đuôi chích chính xác mũi kim đầu tiên vào khớp ngực trước của con mồi; {NO_HERO}.
Mũi tiêm đầu tiên này găm thẳng vào hạch thần kinh ngực, bơm vào một lượng độc tố làm tê liệt hoàn toàn hai chân trước của con gián trong vòng hai đến ba phút! :: Con gián ngã quỵ xuống đất, hai chân trước mềm oặt co giật nhẹ nhưng các chân sau vẫn còn cử động được; {NO_HERO}.
Hai chân trước bị liệt khiến con gián mất hoàn toàn khả năng vung chân karate để hất văng kẻ tấn công ra ngoài! :: Chiếc chân trước của gián mềm nhũn buông xuôi, tạo điều kiện thuận lợi cho con ong chuẩn bị cho bước phẫu thuật quyết định tiếp theo; {NO_HERO}.
@ tram_bi_an
Và đây mới là đỉnh cao rùng rợn của nghệ thuật phẫu thuật thần kinh côn trùng: Bước thứ hai trong ca đại phẫu! :: {DOCTOR} chỉ tay lên màn hình phóng đại cấu trúc não bộ côn trùng đang hiển thị trên tường phòng mổ.
Khi con gián đã bị vô hiệu hóa hai chân trước, con ong từ từ leo lên đầu con mồi một cách bình thản đến lạnh lùng. :: {WASP} trèo lên đỉnh đầu gián, dùng các chân mảnh khảnh giữ chặt hai bên hộp sọ của con mồi bất lực; {NO_HERO}.
Nó luồn chiếc vòi chích nọc dài xuyên qua lớp màng mềm ở khớp cổ, đâm thẳng vào bên trong hộp sọ cứng ngắc của con gián! :: Cận cảnh chiếc kim nọc của ong đâm xuyên qua khớp cổ đi thẳng vào trong hộp sọ tí hon của gián; {NO_HERO}.
Nghiên cứu kinh điển của giáo sư Frederic Libersat đã làm chấn động toàn bộ giới thần kinh học thế giới: :: Bản quét kính hiển vi điện tử hiển thị đầu kim nọc của ong có chứa hàng chục cảm biến cơ học và thụ thể hóa học siêu tinh vi; {NO_HERO}.
Đầu chiếc kim nọc của ong chứa các thụ thể xúc giác và hóa học tinh vi giúp nó tự cảm nhận được cấu trúc mô não và dò đường chuẩn xác trong bóng tối hộp sọ! :: Đồ họa hiển vi 3D mô phỏng đầu kim nọc của ong rẽ qua các mô não, phát hiện đúng vị trí hạch não dưới thực quản; {NO_HERO}.
Nó bỏ qua toàn bộ các vùng não khác, đâm trúng phóc vào hạch não dưới thực quản, nơi kiểm soát động lực vận động chủ động của con gián! :: Dòng nọc độc màu xanh ngọc bích tỏa ra phong tỏa các thụ thể dopamine và octopamine trong hạch não gián; {NO_HERO}.
@ hao_hung
Một lượng nọc độc chứa chất ức chế dẫn truyền thần kinh được bơm thẳng vào hạch não, lập tức khóa chặt các thụ thể dopamine của con mồi! :: Các phân tử độc tố bám chặt vào các thụ thể thần kinh, cắt đứt hoàn toàn tín hiệu phát động bước đi tự chủ từ não bộ; {NO_HERO}.
Kết quả của ca đại phẫu não bộ này kỳ diệu đến mức không tưởng: Con gián hoàn toàn không bị bại liệt cơ bắp! :: Con gián đứng dậy trên sáu chân, thân thể nguyên vẹn nhưng hai mắt mờ đục vô hồn như một cái xác không hồn; {NO_HERO}.
Toàn bộ hệ thống cơ quan nội tạng và các bó cơ bắp chân của nó vẫn khỏe mạnh và hoạt động hoàn hảo tròn trăm phần trăm! :: Đồ họa nhịp tim và phản xạ thần kinh tủy sống của con gián vẫn đập đều đặn, cơ thể hoàn toàn tươi sống nguyên vẹn; {NO_HERO}.
Nếu bạn ném nó xuống một vũng nước, bản năng tủy sống vẫn giúp nó bơi thoăn thoắt vào bờ để thoát thân! :: Hình ảnh con gián bơi lội trong nước khi bị rơi xuống hồ nước thí nghiệm của các nhà khoa học; {NO_HERO}.
Thế nhưng ở trên cạn, nó đã bị tước đoạt hoàn toàn ý chí sinh tồn! Nó mất sạch phản xạ tháo chạy và không còn chút động lực nào để tự mình bước đi! :: Hình ảnh con gián đứng yên ngoan ngoãn cúi đầu, để mặc chú {WASP} cắn đứt một nửa sợi râu dài rồi nắm lấy râu dắt đi như dắt một chú cún cưng! [laughter]
Con ong thậm chí còn uống một ngụm dịch huyết tương từ râu con gián để nạp lại năng lượng sau ca phẫu thuật căng thẳng! :: Chú {WASP} nhấm nháp giọt dịch râu gián trong khi con gián đứng yên như tượng gỗ không hề phản kháng; {NO_HERO}.
@ bi_hai
[sigh] Con gián đã chính thức biến thành một thây ma sống, một zombie ngoan ngoãn để con ong dắt đi hàng trăm mét vào chiếc hang tối dưới lòng đất! :: {WASP} dắt con gián bước vào một chiếc hang ngầm dưới lòng đất, bên cạnh là một quả trứng nhỏ xíu được đẻ dính chặt trên chân gián; {NO_HERO}.
Tại đó, con ong đẻ một quả trứng duy nhất dính chặt lên đùi con gián rồi dùng đất đá lấp kín miệng hang lại. :: Con gián zombie đứng yên bất động trong bóng tối hang ngầm, làm chiếc tủ lạnh chứa thịt tươi sống hoàn hảo cho ấu trùng ong; {NO_HERO}.
Khi ấu trùng nở ra, nó sẽ ăn các mô mỡ không thiết yếu trước, giữ cho con gián sống tươi ngon suốt mười ngày đêm cho tới khi hóa nhộng! :: Bản vẽ mô học cho thấy ấu trùng ong khéo léo tránh các cơ quan trọng yếu của gián để giữ vật chủ luôn sống sót; {NO_HERO}.
@ am_ap
Báo cáo Khoa Ngoại Thần Kinh của Phòng Cấp Cứu Tạo Hóa: Bệnh nhân sở hữu kỹ thuật mổ não đạt cấp bậc giáo sư tối cao của tự nhiên! :: {DOCTOR} vỗ tay khen ngợi, cẩn thận thu lại bộ dao kéo y tế và đưa cho cô ong một ống mật hoa ngọt ngào làm phần thưởng.
Tôi đề nghị cấp chứng chỉ hành nghề vi phẫu thuật danh dự cho cô nàng này ngay sau ca trực đêm hôm nay! :: {DOCTOR} mỉm cười ký tên vào hồ sơ bệnh án số sáu, vẫy tay chào cô ong ngọc đang say sưa nhấm nháp mật hoa.
Giờ thì mời toàn đội di chuyển khẩn cấp sang Khoa Tim Mạch và Hồi Sức Cấp Cứu! Một ca ngừng tim khổng lồ hai tấn đang báo động đỏ trên máy monitor điện tâm đồ! :: {DOCTOR} bước nhanh ra khỏi phòng mổ, hướng thẳng về phía phòng hồi sức tích cực ICU đang réo chuông liên hồi.
"""

# S07:
s07 = """# scene07 | HỒI SỨC CẤP CỨU | BỆNH NHÂN CÁ MẶT TRĂNG | Khoa Tim Mạch: Khối thịt hai tấn giả chết | MÁY MONITOR ECG BÁO ĐỘNG ĐỎ | mood=nghiem_trang_gia
@ nghiem_trang_gia
Tít... tít... tít... Tiếng còi báo động khẩn cấp của máy monitor điện tâm đồ ECG réo vang inh ỏi từng hồi khắp hành lang Khoa Hồi Sức Cấp Cứu! :: Phòng hồi sức cấp cứu ICU với ánh đèn xanh lam lạnh lẽo, màn hình monitor ECG trên tường hiển thị đường sóng nhịp tim màu đỏ chạy chậm chạp từng nhịp một.
Tôi lao như bay vào phòng cấp cứu trung tâm, nơi chiếc đèn cấp cứu màu đỏ đang quay tít mù trên trần nhà. :: {DOCTOR} xô cửa chạy vào phòng hồi sức cấp cứu, hai tay sẵn sàng cầm ống nghe và thiết bị cấp cứu khẩn cấp.
Trước mắt chúng tôi là một khối sinh vật khổng lồ choán hết ba phần tư diện tích sàn phòng cấp cứu: chú Cá Mặt Trăng nặng tới hai tấn! :: {MOLA} nằm bẹp dí trên chiếc giường sắt gia cố đặc biệt, thân hình dẹt mỏng khổng lồ hình chiếc đĩa tròn màu xám bạc, đôi mắt to tròn ngơ ngác vô cảm nhìn lên trần nhà; {DOCTOR} đang cầm hai bản điện cực sốc tim.
Chiếc giường cấp cứu chịu lực hai tấn bằng thép đặc biệt đang kêu cót két dưới sức nặng nghìn cân của bệnh nhân đặc biệt này. :: Bốn chiếc bánh xe của giường cấp cứu bẹp dí xuống sàn, khung thép uốn cong nhẹ dưới khối thân đồ sộ của chú cá mặt trăng; {NO_HERO}.
Toàn bộ phần thân sau của con cá bị cắt cụt lủn không hề có cuống đuôi hay vây đuôi cá như bình thường, thay vào đó là một thùy da lượn sóng kỳ dị gọi là clavus. :: Cận cảnh phần đuôi cụt lủn của cá mặt trăng với dải thùy da clavus dày cộp viền quanh mép sau cơ thể; {NO_HERO}.
Hai chiếc vây lưng và vây hậu môn dài ngoằng như hai chiếc kiếm gỗ buông thõng hai bên, đôi mắt to tròn ngơ ngác vô hồn nhìn trần nhà! :: Gương mặt dẹt xám xịt của chú cá mặt trăng với chiếc miệng tròn nhỏ xíu mở hé hé thở từng nhịp rời rạc; {NO_HERO}.
@cast co_tro_ly
Bác sĩ trưởng khoa ơi tim nó đập có mười nhịp một phút! Thân nhiệt đo qua da lạnh buốt có bốn độ C thôi! :: {NURSE} run rẩy cầm hai bản cực sốc tim đưa cho bác sĩ, đồng hồ đo nhịp tim trên monitor nhảy số đỏ chót báo động nguy kịch.
Nó nằm im lìm không có một phản xạ gân xương nào cả, đường điện tâm đồ phẳng lì sắp ngừng đập rồi! Chuẩn bị sốc điện cấp cứu nhanh lên bác sĩ ơi! :: {NURSE} hoa chân múa tay chỉ vào đường sóng tim màu đỏ chạy lờ đờ trên màn hình monitor; {NO_HERO}.
@ don_dap
Tất cả lùi lại giữ khoảng cách an toàn! Nạp điện ba trăm jun vào bản cực! Một, hai, ba... khoan đã! Bỏ bản cực sốc điện xuống ngay lập tức! :: {DOCTOR} giơ hai tay ngăn cản các y tá, mắt nhìn chằm chằm vào biểu đồ dòng máu và nhãn cầu của chú cá đang khẽ đảo tròn.
Tôi vừa nhìn thấy nhãn cầu to lớn của chú cá khẽ đảo nhẹ một vòng tròn hoàn hảo trong hốc mắt! :: Cận cảnh tròng mắt đen láy to như quả bóng tennis của cá mặt trăng khẽ liếc sang nhìn bác sĩ với vẻ mặt ngây thơ vô tội; {NO_HERO}.
Con cá này không hề bị ngừng tim hay hấp hối! Nó đang nằm sưởi nắng đấy các đồng nghiệp thân mến ạ! [laughter] :: {DOCTOR} thở hắt ra một hơi dài, đặt hai bản cực sốc tim lại lên giá đỡ rồi nhẹ nhàng xoa tay lên lớp da dày sần sùi của chú cá.
Hãy nhìn vào con số nhiệt độ trên nhiệt kế y tế chuyên dụng mà xem: bốn độ C! :: Cận cảnh đầu đo nhiệt độ cắm vào lớp mỡ dưới da cá hiển thị chính xác con số bốn độ C màu xanh dương; {NO_HERO}.
Đây chính là nhiệt độ đặc trưng của vùng biển sâu tám trăm mét dưới đáy đại dương thăm thẳm, nơi ánh sáng mặt trời không bao giờ rọi tới được! :: Đồ họa độ sâu đại dương hiển thị hành trình lặn thẳng đứng của cá mặt trăng từ mặt biển xuống vùng nước sâu thăm thẳm tám trăm mét; {NO_HERO}.
Dưới tầng nước sâu lạnh giá đó, áp suất nước cực lớn và nhiệt độ buốt giá làm chậm nhịp tim tự nhiên của con cá xuống mức tối thiểu! :: Hình ảnh đại dương sâu thẳm đen ngòm, nơi chú cá mặt trăng khổng lồ lững lờ bơi lội giữa làn nước băng giá; {NO_HERO}.
@ hao_hung
Mặc dù trông bề ngoài như một khối thịt lười biếng trôi nổi vô phương hướng, nhưng Cá Mặt Trăng thực chất là một thợ lặn đại dương vô cùng dũng mãnh! :: {MOLA} bơi giữa làn nước biển sâu tối đen, hai chiếc vây lưng và vây hậu môn dài ngoằng quạt nhịp nhàng đẩy khối thân hai tấn tiến về phía trước; {NO_HERO}.
Món ăn ưa thích duy nhất của nó là sứa biển, một loài thức ăn chứa tới chín mươi tám phần trăm là nước và cực kỳ nghèo nàn calo. :: Hàng đàn sứa biển trong suốt phát sáng lơ lửng dưới tầng nước sâu, {MOLA} mở chiếc miệng tròn nhỏ như chiếc mỏ chim hút từng con sứa vào bụng; {NO_HERO}.
Để duy trì được khối cơ thể hai tấn khổng lồ này, mỗi ngày chú cá phải lặn xuống vùng nước sâu băng giá bốn độ C hàng chục lần, nuốt chửng hàng trăm cân sứa biển! :: Dạ dày khổng lồ của cá mặt trăng chứa đầy dịch nhầy và các mảnh sứa biển đang được co bóp tiêu hóa chậm rãi; {NO_HERO}.
Và hai chiếc vây lưng vây bụng dài ngoằng kia hoạt động y hệt như hai chiếc cánh chim bay lượn trong lòng nước, đẩy khối thân hai tấn lướt đi ở tốc độ ba phẩy hai cây số một giờ! :: Mô phỏng động lực học chất lưu của dòng nước chảy mượt mà quanh cơ thể dẹt của cá mặt trăng lướt đi trong lòng đại dương; {NO_HERO}.
Lớp da dày tới bảy xăng-ti-mét chứa đầy chất keo collagen đặc biệt giúp cơ thể nó chịu được áp lực nước nghiền nát ở độ sâu thăm thẳm! :: Bản vẽ cắt lớp mô da dày cộp của cá mặt trăng với lớp đệm collagen bảo vệ các cơ quan nội tạng; {NO_HERO}.
@ tram_bi_an
Nghiên cứu gắn chip vệ tinh theo dõi trong các báo cáo hải dương học đã hé lộ một hành vi sinh tồn phi thường của gã khổng lồ này: :: {DOCTOR} kẹp bản báo cáo vệ tinh đại dương lên bảng kẹp bệnh án, chỉ vào đường biểu diễn thân nhiệt của cá mặt trăng.
Sau nhiều giờ đồng hồ liên tục ngâm mình săn mồi dưới đáy biển sâu lạnh giá, thân nhiệt của con cá giảm sâu xuống mức nguy hiểm, làm tê liệt các phản xạ thần kinh. :: Hình ảnh đồ họa mô phỏng dòng máu lạnh ngắt chảy chậm chạp qua các mạch máu lớn của cá mặt trăng; {NO_HERO}.
Để không bị đông cứng và tử vong vì hạ thân nhiệt, nó buộc phải bơi thật nhanh ngược lên tầng mặt biển chan hòa ánh nắng ấm áp! :: Chú {MOLA} quạt mạnh hai vây rẽ nước lao vút từ tầng sâu tối tăm lên mặt biển ngập tràn ánh nắng rực rỡ; {NO_HERO}.
Lên tới mặt nước, nó nghiêng toàn bộ cơ thể dẹt hai tấn nằm phẳng lì nổi bồng bềnh trên mặt biển như một chiếc đĩa khổng lồ! :: Trên mặt biển xanh ngắt đầy nắng ấm, chú {MOLA} nằm ngửa một bên sườn phơi mình dưới ánh mặt trời rực rỡ; {NO_HERO}.
Diện tích bề mặt khổng lồ giúp nó hấp thu tối đa năng lượng mặt trời, nhanh chóng sưởi ấm lại dòng máu lạnh giá trước khi bắt đầu chuyến lặn tiếp theo! :: Các tia nắng mặt trời màu vàng ấm áp chiếu rọi làm tăng nhiệt độ lớp mỡ dưới da cá mặt trăng, nhịp tim trên monitor bắt đầu tăng dần lên; {NO_HERO}.
Đồng thời, tư thế nằm phơi nắng này còn là lời mời gọi chim mòng biển và các loài cá nhỏ kéo tới rỉa sạch hơn bốn mươi loài ký sinh trùng bám trên da nó! :: Đàn chim mòng biển đậu trên lưng cá mặt trăng nhặt từng con ký sinh trùng nhỏ xíu làm vệ sinh da miễn phí cho gã khổng lồ; {NO_HERO}.
@ hao_hung
Và chưa dừng lại ở đó! Bệnh nhân này còn nắm giữ một kỷ lục vô tiền khoáng hậu trong toàn bộ giới động vật có xương sống trên Trái Đất! :: {BOARD} bật sáng con số 300 triệu trứng rực rỡ bên cạnh biểu tượng sinh sản đại dương; {NO_HERO}.
Một con cá mặt trăng cái trưởng thành có thể đẻ tới ba trăm triệu quả trứng trong một mùa sinh sản duy nhất! Chẳng có một loài vật có xương sống nào trên hành tinh sánh kịp! :: Hàng triệu hạt trứng li ti lấp lánh như bụi sao trôi dạt trong làn nước biển bao la; {NO_HERO}.
Khi mới nở, ấu trùng cá mặt trăng bé xíu xiu chỉ dài vẻn vẹn hai mi-li-mét, thân hình có nhiều gai nhọn trông giống hệt như một chú cá nóc tí hon! :: Hình ảnh ấu trùng cá mặt trăng nhỏ xíu có gai nhọn xung quanh bơi lội giữa đàn sinh vật phù du; {NO_HERO}.
Từ một chấm nhỏ hai mi-li-mét đó, nó đã tăng trưởng khối lượng cơ thể lên tới hơn sáu mươi triệu lần để đạt mốc hai tấn như ngày hôm nay! :: Hình ảnh ấu trùng cá mặt trăng nhỏ xíu biến đổi dần thành khối đĩa khổng lồ hai tấn; {NO_HERO}.
Đó là sự bùng nổ sinh học vĩ đại nhất từng được ghi nhận trong toàn bộ lịch sử tiến hóa của giới động vật! :: Biểu đồ tăng trưởng thể tích nhảy vọt gấp sáu mươi triệu lần làm toàn bộ hội đồng y khoa phải trầm trồ kinh ngạc; {NO_HERO}.
@ am_ap
[laughter] Chẩn đoán của Phòng Cấp Cứu Tạo Hóa: Bệnh nhân hoàn toàn khỏe mạnh, chỉ bị hạ thân nhiệt sinh lý sau ca làm việc cật lực dưới đáy đại dương! :: {DOCTOR} xé một tờ đơn thuốc dặn y tá: Bật đèn sưởi hồng ngoại công suất lớn trong phòng khám và cho bệnh nhân nghỉ ngơi phơi nắng ấm áp!
Được sưởi ấm dưới dàn đèn hồng ngoại ấm áp, đôi mắt chú cá tròn xoe chớp chớp vẻ khoan khoái, nhịp tim trên máy monitor bắt đầu tăng đều đặn trở lại. :: Chú {MOLA} thở từng nhịp êm dịu, đường sóng điện tim ECG trên màn hình nhảy nhót những nhịp đập khỏe khoắn bình thường.
Ca cấp cứu tim mạch hoàn thành mỹ mãn! Giờ thì mời toàn đội di chuyển sang Khoa Hộp Sọ và Nha Khoa Dị Tật! Một ca bệnh răng nanh kinh hoàng đang đợi chúng ta! :: {DOCTOR} tắt tiếng chuông báo động của máy monitor, mỉm cười gật đầu chào bệnh nhân hai tấn rồi rảo bước sang phòng nha khoa.
"""

check_and_save("s01.md", s01)
check_and_save("s02.md", s02)
check_and_save("s03.md", s03)
check_and_save("s04.md", s04)
check_and_save("s05.md", s05)
check_and_save("s06.md", s06)
check_and_save("s07.md", s07)
print("Scenes 1 to 7 successfully generated and saved!")

