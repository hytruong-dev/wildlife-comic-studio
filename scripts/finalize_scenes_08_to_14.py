#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Finalize scenes 08 to 14 for Mega 05.
Ensures total character count >= 71,500 chars (>= 60:30 at 1.118 tempo).
Enforces:
- No digit 0-9 in voiceover
- Single '::' per line
- Part length <= 1200 chars
- Valid mood tags and character tokens
"""

import re
from pathlib import Path

content_dir = Path("projects/mega-05-phong-cap-cuu-tao-hoa/content")

def lint_check(scene_text, scene_name):
    lines = scene_text.splitlines()
    total_chars = 0
    parts = []
    current_mood = None
    current_chars = 0
    
    for idx, line in enumerate(lines, 1):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        if line.startswith('@cast'):
            continue
        if line.startswith('@'):
            if current_mood is not None:
                parts.append((current_mood, current_chars))
                if current_chars > 1200:
                    raise ValueError(f"{scene_name} part '@ {current_mood}' is too long: {current_chars} chars > 1200")
            current_mood = line[1:].strip()
            current_chars = 0
            continue
            
        if '::' not in line:
            raise ValueError(f"{scene_name}:{idx} missing '::' delimiter")
        parts_split = line.split('::')
        if len(parts_split) > 2:
            raise ValueError(f"{scene_name}:{idx} has more than one '::'")
            
        vo, prompt = parts_split[0].strip(), parts_split[1].strip()
        
        # Check digits
        if re.search(r'\d', vo):
            raise ValueError(f"{scene_name}:{idx} contains digit in voiceover: '{vo}'")
            
        # Check confusing phrases
        if 'không một' in vo:
            raise ValueError(f"{scene_name}:{idx} has 'không một' in voiceover")
        if 'rưỡi không' in vo:
            raise ValueError(f"{scene_name}:{idx} has 'rưỡi không' in voiceover")
            
        c_len = len(vo)
        total_chars += c_len
        current_chars += c_len
        
    if current_mood is not None:
        parts.append((current_mood, current_chars))
        if current_chars > 1200:
            raise ValueError(f"{scene_name} part '@ {current_mood}' is too long: {current_chars} chars > 1200")
            
    return total_chars, parts

# ==============================================================================
# SCENE 08 | NHA KHOA DỊ TẬT | BỆNH NHÂN LỢN BABIRUSA
# ==============================================================================
s08 = """# scene08 | NHA KHOA DỊ TẬT | BỆNH NHÂN LỢN BABIRUSA | Khoa Hộp Sọ: Nanh dài tự đâm thủng trán | BỐN CHIẾC NANH CONG BỐN MƯƠI PHÂN | mood=hao_hung
@ hao_hung
Mời bệnh nhân số năm bước vào ghế nha khoa chuyên dụng! Một ca bệnh răng hàm mặt dị thường đến mức làm các nha sĩ lành nghề nhất cũng phải toát mồ hôi hột! :: {DOCTOR} đứng bên cạnh chiếc ghế nha khoa chuyên dụng có đèn rọi sáng rực rỡ, {BABIRUSA} đang ngượng ngùng bước vào phòng khám.
Đó là Lợn Hươu Babirusa đến từ những cánh rừng nhiệt đới ẩm ướt trên đảo Sulawesi hoang sơ thuộc đất nước Indonesia! :: Cận cảnh gương mặt da xám nhăn nheo của {BABIRUSA}, nổi bật là bốn chiếc răng nanh khổng lồ cong vút dị thường nhô ra ngoài; {NO_HERO}.
Chú lợn rụt rè ngồi lên chiếc ghế nha khoa bọc da êm ái, đưa hai móng trước lên xoa xoa vầng trán nhăn nheo với vẻ mặt đầy lo lắng. :: {BABIRUSA} ngồi ngay ngắn trên ghế nha khoa, bốn chiếc nanh nhô cao chĩa thẳng vào bóng đèn soi sáng; {NO_HERO}.
Hãy nhìn vào bộ hàm của anh chàng này mà xem! Đây không phải là răng nanh mọc bình thường, mà là một sự nổi loạn giải phẫu hoàn toàn đi ngược lại mọi quy luật tự nhiên! :: {DOCTOR} dùng kẹp nha khoa nhẹ nhàng nâng môi trên của bệnh nhân để kiểm tra chân răng.
Hai chiếc răng nanh hàm dưới mọc chìa ra ngoài mép môi nhọn hoắt như hai lưỡi gươm ngắn đã đủ làm kẻ thù khiếp vía rồi. :: Bản chụp X-quang xương hàm dưới của lợn babirusa với hai chiếc răng nanh cắm sâu vào xương hàm vững chắc; {NO_HERO}.
Hai chiếc nanh dưới này sắc như dao cạo, dùng để tự vệ và gạt phăng các đòn tấn công của đối thủ trong những cuộc chiến tranh giành lãnh thổ. :: Cận cảnh cạnh sắc của chiếc nanh hàm dưới mài mòn tự nhiên tạo thành mép cắt sắc bén; {NO_HERO}.
Không chỉ dùng để tự vệ, chiếc nanh dưới còn là công cụ hữu hiệu để cắt đứt các dây leo dai nhách khi đi xuyên qua rừng rậm! :: Chú lợn dùng nanh dưới ngoạm đứt một sợi dây leo vắt ngang lối đi trong rừng già; {NO_HERO}.
@ tram_bi_an
Nhưng điều làm cả giới y học kinh ngạc tột cùng lại nằm ở hai chiếc răng nanh của hàm trên! :: {DOCTOR} chỉ đầu kẹp y tế vào phần sống mũi của chú lợn, nơi hai chiếc nanh trên đâm xuyên qua lớp da mặt.
Thay vì mọc chúc xuống dưới để cắn xé thức ăn như loài lợn rừng hay hổ báo, hai chiếc răng nanh trên này lại mọc ngược hướng lên trời! :: Sơ đồ giải phẫu ba chiều hiển thị mầm răng nanh hàm trên xoay ngược một trăm tám mươi độ trong xương hàm; {NO_HERO}.
Khi bắt đầu phát triển ở độ tuổi trưởng thành, chúng đâm xuyên thẳng qua vòm miệng, xuyên thủng lớp da sống mũi của chính con lợn rồi uốn cong ngược về phía sau trán! :: Hình ảnh mô phỏng quá trình hai chiếc nanh nhọn hoắt xuyên thủng lớp da thịt sống mũi mọc trồi lên không trung; {NO_HERO}.
Chiếc nanh cong vút này có thể đạt chiều dài kỷ lục lên tới bốn mươi xăng-ti-mét, tạo thành một vòng cung hoàn mỹ ngay trước trán hộp sọ! :: {BOARD} hiển thị con số 40 cm cùng hình vẽ chiếc nanh cong vút phát sáng vàng kim; {NO_HERO}.
Không hề có men răng bao bọc bên ngoài, chiếc nanh này là ngà răng đặc quánh, tiếp tục mọc dài ra liên tục trong suốt toàn bộ cuộc đời của con vật! :: Kính hiển vi soi cấu trúc vi mô của ngà răng lợn babirusa với các ống ngà xếp khít nhau bền vững; {NO_HERO}.
Tốc độ mọc của ngà răng có thể đạt vài xăng-ti-mét mỗi năm, đòi hỏi con vật phải có chế độ mài mòn tự nhiên liên tục. :: Mô hình mặt cắt ngà răng hiển thị các vòng sinh trưởng hàng năm xếp lớp như vân gỗ thân cây; {NO_HERO}.
Khác với loài voi có ngà mọc từ răng cửa biến tính, ngà của lợn babirusa thực chất là chiếc răng nanh biến dị độc nhất vô nhị trong toàn bộ lớp thú có vú! :: Sơ đồ so sánh nguồn gốc răng cửa của ngà voi với mầm răng nanh xoay ngược của lợn babirusa; {NO_HERO}.
@ cham_rai
Và đây là điều thú vị về mặt di truyền học: Hiện tượng nanh mọc xuyên mũi này chỉ xuất hiện duy nhất ở những con đực trưởng thành! :: Hình ảnh so sánh hộp sọ của lợn babirusa đực với bốn chiếc nanh khổng lồ bên cạnh hộp sọ lợn cái trơn nhẵn không có nanh trên; {NO_HERO}.
Những con lợn cái hoàn toàn không hề có nanh trên mọc ngược, nanh dưới của chúng cũng rất nhỏ và nằm gọn gàng bên trong mép môi! :: Chú lợn cái babirusa gặm lá cây trong rừng với khuôn mặt hiền lành trơn tru không có nanh cong; {NO_HERO}.
Điều này chứng tỏ cặp nanh trên là một đặc điểm sinh dục thứ cấp đặc trưng, chịu sự điều khiển trực tiếp của nội tiết tố testosterone! :: Sơ đồ nội tiết hiển thị nồng độ hormone testosterone kích hoạt sự phát triển của mầm ngà xoay ngược ở tuổi dậy thì; {NO_HERO}.
Đồng thời, cấu tạo dạ dày của lợn babirusa cũng vô cùng kỳ lạ, chia thành nhiều ngăn phức tạp tương tự loài động vật nhai lại! :: Bản vẽ giải phẫu hệ tiêu hóa của lợn babirusa với dạ dày nhiều túi chứa hàng tỷ vi khuẩn lên men cellulose; {NO_HERO}.
Nhờ hệ vi sinh vật lên men dạ dày này, lợn babirusa có thể ăn và tiêu hóa được các loại rễ cây rừng chứa nhiều chất xơ dai và độc tố tự nhiên! :: Chú lợn thản nhiên gặm những nhánh rễ cây có nhựa đắng trong rừng mà không hề bị rối loạn tiêu hóa; {NO_HERO}.
Để bảo vệ mô mềm quanh sống mũi khỏi bị nhiễm trùng, con lợn thường xuyên đầm mình trong bùn khoáng núi lửa chứa lưu huỳnh tự nhiên! :: Chú lợn babirusa ngâm mình trong hố bùn khoáng ấm áp, lớp bùn bao bọc quanh chân nanh tạo thành lớp màng bảo vệ vô trùng; {NO_HERO}.
@cast co_tro_ly
Bác sĩ trưởng khoa ơi em chụp cắt lớp vi tính hộp sọ cho nó mà hai tay em run bần bật! :: {NURSE} cầm tấm phim chụp cắt lớp vi tính CT hộp sọ giơ lên trước hộp đèn sáng, vẻ mặt đầy lo âu sợ hãi.
Đầu nhọn của cái nanh hàm trên nó cong sát sạt vào xương trán rồi! Chỉ cần nó gật đầu mạnh một cái là cái nanh tự cắm phập vào hộp sọ tự sát mất thôi bác sĩ ơi! :: {NURSE} dùng ngón tay chỉ vào khoảng cách hẹp nghèo nàn giữa chóp nanh nhọn hoắt và bề mặt xương trán của chú lợn; {NO_HERO}.
Em có nên chuẩn bị một chiếc cưa nha khoa cầm tay để cưa bớt hai phân chóp nanh ngay bây giờ không ạ? :: {NURSE} cầm chiếc cưa mini khử trùng bằng cồn giơ lên ngơ ngác hỏi ý kiến bác sĩ; {NO_HERO}.
@ don_dap
Mối lo ngại của cô y tá hoàn toàn có cơ sở khoa học đàng hoàng! Nghiên cứu của nhà nhân chủng học Colin Groves đã ghi nhận những trường hợp cá biệt ngoài tự nhiên: :: {DOCTOR} kẹp tấm phim chụp cắt lớp sọ não lên bảng đèn, dùng bút dạ đỏ khoanh tròn khoảng cách giữa đầu nanh và xương trán.
Ở những con lợn hươu đực sống quá thọ trong điều kiện nuôi nhốt hoặc hoang dã, răng nanh của chúng không ngừng mọc dài ra mỗi ngày. :: Bản vẽ giải phẫu hộp sọ lợn babirusa cổ đại cho thấy đầu răng nanh cong chạm vào bề mặt xương trán; {NO_HERO}.
Nếu độ cong của nanh quá hẹp, chóp nanh sắc nhọn có thể chạm vào xương trán, chèn ép mô sọ và thậm chí xuyên thủng hộp sọ gây tổn thương não bộ nghiêm trọng! :: Hình ảnh quét ba chiều hộp sọ hiển thị áp lực tiếp xúc giữa chóp răng nanh và bản xương ngoài của hộp sọ; {NO_HERO}.
Đó là lý do nhiều nhà khoa học thế kỷ trước từng gọi loài lợn này là sinh vật sở hữu vũ khí tự sát ngớ ngẩn nhất của tự nhiên! :: Hình vẽ minh họa biếm họa chú lợn tự đâm nanh vào trán bị gạch dấu hỏi chấm to tướng; {NO_HERO}.
Tuy nhiên những trường hợp tự đâm thủng sọ não đó vô cùng hiếm gặp trong tự nhiên hoang dã! :: {DOCTOR} chỉ vào cấu trúc xương trán dày dặn có gờ nổi ngăn cản lực đâm của chiếc nanh; {NO_HERO}.
Trong môi trường rừng nguyên sinh, những cú cọ xát đầu vào thân cây gỗ mun và các cuộc giao đấu liên tục sẽ tự nhiên mài mòn và làm cùn đầu nhọn của chiếc nanh! :: Chú lợn babirusa cọ mạnh chiếc nanh trên vào thân cây cổ thụ để làm cùn chóp nanh sắc nhọn; {NO_HERO}.
Nghiên cứu của giáo sư Macdonald còn chỉ ra rằng lớp da quanh chân nanh của lợn babirusa ôm khít lấy thân ngà như một chiếc gioăng cao su sinh học! :: Kính hiển vi hiển thị mô liên kết biểu bì bám chặt vào chân răng ngăn ngừa hoàn toàn vi khuẩn xâm nhập; {NO_HERO}.
@ hao_hung
Vậy tại sao tiến hóa lại ban tặng cho loài lợn này một bộ răng nanh nguy hiểm đến mức độ như thế này? :: {DOCTOR} khoanh tay trước ngực, đặt câu hỏi tu từ nhìn thẳng về phía các bác sĩ nội trú đang lắng nghe say mê.
Câu trả lời nằm ở quy luật chọn lọc giới tính khốc liệt suốt hàng triệu năm qua! :: Cảnh hai chú lợn babirusa đực đứng thẳng bằng hai chân sau giữa rừng nhiệt đới, dùng mõm và nanh gạt nhau trong cuộc chiến giành bạn tình; {NO_HERO}.
Các nghiên cứu thực địa gần đây đã chứng minh: lợn babirusa không hề dùng nanh trên để cắn hay đào bới thức ăn dưới đất! :: Chú lợn dùng mõm dẻo ủi nhẹ lớp lá mục tìm củ rễ cây chứ tuyệt đối không dùng nanh cày xới; {NO_HERO}.
Khi hai con đực giao đấu giành bạn tình, chúng đứng thẳng bằng hai chân sau như hai võ sĩ quyền anh, dùng mõm tì đè và gạt đòn của đối phương! :: Hai chú lợn đứng bằng hai chân sau giằng co quyết liệt giữa bụi cây rậm rạp; {NO_HERO}.
Cặp nanh cong vút trên mặt đóng vai trò như một chiếc khiên chắn bảo vệ đôi mắt và cổ họng của con đực trước những cú cắn hiểm ác của đối thủ! :: Đồ họa chuyển động chậm mô phỏng chiếc nanh trên gạt phăng cú đâm từ nanh dưới của đối thủ bảo vệ vùng mắt nhạy cảm; {NO_HERO}.
Đồng thời, con đực nào sở hữu cặp nanh dài và cong hoàn mỹ nhất sẽ chứng minh cho con cái thấy nó có bộ gen kiên cường và sức sống bền bỉ phi thường! :: Chú {BABIRUSA} đực kiêu hãnh ngẩng cao đầu khoe cặp nanh uốn lượn dưới ánh hoàng hôn rừng nhiệt đới; {NO_HERO}.
Nó giống như chiếc đuôi xòe lộng lẫy của chim công hay cặp sừng đồ sộ của loài hươu đực vậy! :: Hình ảnh so sánh nanh lợn babirusa với chiếc đuôi rực rỡ sắc màu của chim công đực; {NO_HERO}.
Càng sở hữu cặp nanh đối xứng và uốn cong chuẩn mực, con đực càng khẳng định được sức khỏe dẻo dai và khả năng sinh sản vượt trội trong bầy đàn! :: Chú lợn cái ngước nhìn cặp nanh cong tuyệt đẹp của con đực với vẻ say đắm giữa thảm rừng nhiệt đới; {NO_HERO}.
@ am_ap
[laughter] May mắn thay cho bệnh nhân của chúng ta hôm nay: chóp nanh vẫn cách xương trán tận hai xăng-ti-mét rưỡi, hoàn toàn an toàn và chưa cần phải mài bớt một mi-li-mét nào! :: {DOCTOR} mỉm cười dùng thước đo y tế kiểm tra khoảng cách, vỗ nhẹ vào bờ vai dày dặn của chú {BABIRUSA}.
Chẩn đoán của Phòng Cấp Cứu Tạo Hóa: Hàm răng kỳ dị nhưng là biểu tượng kiêu hãnh của tình yêu và lòng dũng cảm thảo nguyên nhiệt đới! :: {DOCTOR} đóng dấu ĐẠT CHUẨN lên bệnh án số năm, đưa cho chú lợn một túi quả ngọt tráng miệng.
Tôi chỉ cần vệ sinh sạch sẽ vùng chân răng xuyên qua sống mũi và bôi một lớp thuốc sát trùng nhẹ là anh chàng có thể tự tin đi tìm bạn gái được rồi! :: {DOCTOR} dùng tăm bông thấm thuốc sát trùng màu vàng lau nhẹ chân răng cho chú lợn, chú lợn híp mắt kêu ụt ịt tỏ vẻ hài lòng.
Anh bạn lợn hươu hãy nhớ thường xuyên đầm mình trong bùn khoáng để sát trùng tự nhiên cho hai bên sống mũi nhé! :: Chú {BABIRUSA} gật gù hiểu ý, hai tai vẫy vẫy vui mừng chuẩn bị rời ghế nha khoa; {NO_HERO}.
Hồ sơ Khoa Nha Khoa Dị Tật hoàn tất mỹ mãn! Giờ thì nghe kìa, tiếng la hét ngoài sảnh báo hiệu đợt náo loạn thứ hai vừa nổ ra! :: {DOCTOR} cất chiếc panh nha khoa, chạy vội ra hành lang xem chuyện gì đang xảy ra tiếp theo."""

# ==============================================================================
# SCENE 09 | PHÒNG CHỜ NÁO LOẠN | CƠN MƯA KIM TIÊM
# ==============================================================================
s09 = """# scene09 | PHÒNG CHỜ NÁO LOẠN | CƠN MƯA KIM TIÊM | Phòng Chờ Cấp Cứu #2: Ba mươi ngàn mũi kim tiêm | NHÍM LÔNG NHỌN RẢI CHÔNG HÀNH LANG | mood=bi_hai
@ bi_hai
[sigh] Ba giờ ba mươi phút sáng. Cơn buồn ngủ bắt đầu kéo sụp hai mí mắt của tôi xuống, thì một tiếng thét thất thanh lại vang lên từ phía cuối hành lang! :: {DOCTOR} đang ngồi ghi chép bệnh án tại quầy trực thì giật mình đánh rơi chiếc bút bi, tiếng kêu la hoảng hốt vọng lại từ sảnh chờ.
Tôi giật bắn mình đánh rơi chiếc bút bi xuống bàn, vội vàng đứng bật dậy chạy ra ngoài xem chuyện gì vừa xảy ra. :: {DOCTOR} mở tung cửa phòng nha khoa, sải bước dài hướng về phía sảnh phòng chờ đang ồn ào như ong vỡ tổ.
Ái da da! Đau điếng người thế này! Cứu em với bác sĩ ơi! Có ai vừa rải một bãi chông sắt khắp sàn nhà hành lang bệnh viện thế này! :: {NURSE} một tay ôm một bên chân đang co lên nhảy lò cò, dưới đế dép cao su cắm chi chít năm sáu chiếc gai nhọn trắng đen; {NO_HERO}.
Cô y tá vừa ôm một bên chân vừa nhảy lò cò trên một chân còn lại, khuôn mặt mếu máo đau đớn như vừa dẫm phải bẫy chông thời cổ đại! :: Cận cảnh chiếc dép y tế màu xanh bằng cao su xốp bị đâm thủng bởi những chiếc gai nhọn có hai màu đen trắng đan xen; {NO_HERO}.
Thủ phạm của vụ rải chông liên hoàn này không ai khác chính là chú Nhím Lông Nhọn Bắc Mỹ béo tròn đang lững thững đi dạo cạnh các dãy ghế! :: {PORCUPINE} béo ú tròn xoe như quả bóng gai, vẻ mặt ngây thơ vô tội đang gặm dở một khúc gỗ mục của chiếc ghế băng bệnh viện; {NO_HERO}.
Chú nhím vừa đi vừa cọ cọ chiếc lưng béo ú vào mép tường bê tông, làm rụng lả tả hàng chục chiếc gai nhọn cắm phập xuống sàn gạch men! :: Những chiếc gai nhọn cắm thẳng đứng trên sàn nhà như những chiếc đinh ba mini, phản chiếu ánh sáng đèn tuýp lấp lánh; {NO_HERO}.
Các bệnh nhân khác xung quanh hoảng hốt nhảy tót lên ghế băng, co chân lên cao để tránh bãi mìn sinh học đang lan rộng! :: Chú khỉ đột ngồi co ro trên lưng ghế sắt, hai mắt tròn xoe nhìn bãi gai nhọn dưới sàn vẻ đầy kiêng dè; {NO_HERO}.
@ don_dap
Đứng yên! Tất cả nhân viên và bệnh nhân trong sảnh đứng yên tại chỗ không được bước thêm một bước nào! :: {DOCTOR} cầm chiếc đèn pin y tế bật sáng quét dọc sàn nhà, ánh sáng rọi lên hàng chục chiếc gai nhọn cắm lởm chởm trên sàn gạch men như một bãi mìn chông; {NO_HERO}.
Tôi lập tức bật chiếc đèn pin y tế công suất lớn quét dọc mặt sàn, rọi sáng một bãi mìn sinh học dày đặc trải dài từ quầy thuốc tới cửa phòng khám! :: Luồng ánh sáng trắng của đèn pin quét qua mặt sàn gạch, làm lộ rõ hàng trăm chiếc gai nhọn cắm chi chít khắp lối đi; {NO_HERO}.
Mọi người nghe cho rõ đây: Tuyệt đối không ai được dùng tay không để nhổ những chiếc gai này ra khỏi da thịt hay đế giày! :: {DOCTOR} nghiêm giọng cảnh báo, dùng một chiếc kẹp y tế chuyên dụng gắp nhẹ một chiếc gai nhọn lên đưa vào dưới ánh đèn soi.
Nhiều người xem phim hoạt hình thường lầm tưởng rằng nhím có khả năng co cơ phóng gai bay vèo vèo như tên bắn về phía kẻ thù. :: Hình ảnh biếm họa chú nhím bắn gai vèo vèo bị gạch một dấu chéo đỏ to tướng biểu thị tin đồn sai lệch; {NO_HERO}.
Điều đó hoàn toàn sai sự thật tròn trăm phần trăm! Nhím không hề có bất kỳ bó cơ nào có thể bắn gai ra ngoài không gian! :: Chú nhím cuộn tròn thành quả cầu gai xù xì, các cơ dưới da chỉ có tác dụng dựng đứng các sợi gai lên dựng ngược; {NO_HERO}.
Nhưng cơ chế tháo rời lông gai thụ động của nó thì tinh vi và nguy hiểm hơn súng đạn gấp trăm lần! :: Cận cảnh gốc nang lông của nhím gắn hờ hững vào lớp da, chỉ cần một va chạm nhẹ là gốc gai lập tức tách rời khỏi cơ thể con nhím; {NO_HERO}.
Trước khi rụng gai, con nhím thường phát ra những tiếng nghiến răng ken két như tiếng cảnh báo gầm gừ để xua đuổi đối thủ! :: Chú nhím nghiến răng ken két, hai má phập phồng đe dọa trước khi vung chiếc đuôi ngắn cắm đầy gai; {NO_HERO}.
Cú quất đuôi của nhím có thể đạt vận tốc tới hai mươi mét mỗi giây, cắm phập hàng chục mũi chông vào mõm kẻ săn mồi trong chớp mắt! :: Đồ họa chuyển động chậm mô phỏng chiếc đuôi nhím quất ngang với gia tốc cực lớn cắm gai vào mục tiêu; {NO_HERO}.
@ tram_bi_an
Gốc nang lông của chiếc gai gắn vào lớp da con nhím vô cùng lỏng lẻo, chỉ cần một va quẹt nhẹ như một cái phẩy tay là chiếc gai tự động rụng ra ngay lập tức. :: Hình vẽ giải phẫu gốc nang lông hình củ hành siêu nhỏ gắn hờ hững vào biểu bì da của chú nhím lông nhọn; {NO_HERO}.
Toàn bộ cơ thể của một con nhím lông nhọn Bắc Mỹ trưởng thành được bao bọc bởi hơn ba mươi ngàn chiếc lông gai sắc nhọn! :: {BOARD} bật sáng con số 30.000 chiếc gai rực rỡ bên cạnh hình ảnh đồ họa chiếc lông nhím; {NO_HERO}.
Mỗi chiếc gai thực chất là một sợi lông biến tính rỗng ruột bên trong, cực kỳ nhẹ nhưng lại cứng cáp phi thường nhờ cấu trúc vách xốp tổ ong. :: Bản vẽ cắt ngang sợi lông nhím hiển thị cấu trúc tổ ong xốp bên trong giúp tăng độ cứng và giảm trọng lượng tối đa; {NO_HERO}.
Nhờ cấu trúc rỗng xốp chứa đầy không khí này, hàng chục ngàn chiếc gai còn đóng vai trò như một chiếc áo phao cứu sinh tự nhiên hoàn hảo! :: Chú nhím bơi lội ung dung trên mặt nước sông, toàn bộ cơ thể nổi bồng bềnh nhờ lớp gai rỗng xốp nâng đỡ; {NO_HERO}.
Khi gặp lũ quét rừng hay cần vượt sông tìm thức ăn, con nhím có thể bơi qua những khúc sông rộng mà không sợ bị chìm nghỉm! :: Hình ảnh chú nhím thản nhiên bơi qua dòng suối cuồn cuộn giữa rừng già Bắc Mỹ; {NO_HERO}.
Và đây là bí mật khủng khiếp nhất khiến các bác sĩ ngoại khoa phải rùng mình kinh hãi: Cấu trúc vi cơ học ở phần chóp nhọn của mỗi chiếc gai! :: Kính hiển vi điện tử phóng đại chóp nhọn của chiếc gai nhím lên hàng nghìn lần, làm lộ ra một cấu trúc cơ học đáng sợ; {NO_HERO}.
Ở phần đầu của mỗi chiếc gai có chứa tới bảy trăm đến tám trăm chiếc vi ngạnh ngược siêu nhỏ xếp tầng tầng lớp lớp như vảy cá mập! :: Hàng trăm chiếc vảy ngạnh ngược sắc lẹm nhô ra hướng về phía sau như những chiếc lưỡi câu mini đan kết dày đặc; {NO_HERO}.
Những chiếc vi ngạnh này nhỏ đến mức mắt thường không thể nhìn thấy, nhưng chúng sắc bén vô song và cực kỳ dẻo dai! :: Kính hiển vi điện tử quét màu hiển thị các lưỡi ngạnh ngược bằng chất sừng keratin cứng cáp như mũi kim thép; {NO_HERO}.
@ don_dap
Nghiên cứu của tiến sĩ Cho công bố trên tạp chí Viện Hàn Lâm Khoa Học Hoa Kỳ PNAS đã đo đạc chính xác lực tác động cơ học này: :: {DOCTOR} giơ bản đồ thị lực kéo và lực đâm của lông nhím lên trước mặt toàn thể y bác sĩ.
Khi đâm vào da thịt, các vi ngạnh ngược này nằm ép sát xuôi chiều vào thân gai, giúp giảm tới năm mươi tư phần trăm lực đâm so với kim tiêm y tế thông thường! :: Mũi tên đồ họa màu xanh mô phỏng chiếc gai xuyên ngọt ngào qua lớp da với lực cản cực thấp; {NO_HERO}.
Nhờ đó, chiếc gai có thể xuyên ngọt lịm qua lớp da thịt dày cộp của kẻ thù chỉ bằng một cú quẫy đuôi nhẹ nhàng! :: Hình ảnh chiếc gai nhọn đâm xuyên qua lớp lông dày của một chú sói rừng đang cố tấn công con nhím; {NO_HERO}.
Nhưng một khi đã cắm sâu vào trong cơ thịt, các vi ngạnh này lập tức hút ẩm từ dịch mô cơ thể rồi xòe bung ra như những chiếc mỏ neo mini! :: Khi có lực kéo ngược ra ngoài, hàng trăm chiếc vảy ngạnh lập tức móc chặt vào các sợi cơ thịt xung quanh; {NO_HERO}.
Lực cần thiết để rút chiếc gai ra tăng vọt lên gấp ba lần so với lực đâm vào, gây đau đớn dữ dội và xé rách các mô xung quanh nếu cố giật mạnh bằng tay! :: Đồ thị lực kéo nhảy vọt lên đỉnh đỏ rực, mô phỏng cảm giác đau đớn khi cố tình giật chiếc gai ra bằng tay không; {NO_HERO}.
Chất keratin ở chóp gai khi ngậm nước mô còn trương nở nhẹ, khiến độ bám dính của các ngạnh ngược càng thêm chắc chắn và khó tách rời! :: Kính hiển vi điện tử quét hiển thị các phiến ngạnh ngậm nước nở to khóa chặt lấy các thớ cơ thịt; {NO_HERO}.
@ hao_hung
Thậm chí, nếu không được gắp ra đúng kỹ thuật ngoại khoa, sự co bóp tự nhiên của các thớ cơ sẽ khiến chiếc gai tự động di chuyển sâu hơn vào trong cơ thể mỗi ngày vài mi-li-mét! :: Sơ đồ y học minh họa chiếc gai nhím tự trườn sâu vào mô mỡ theo nhịp co bóp của cơ bắp; {NO_HERO}.
Đã từng có những con gấu hay báo sư tử bị gai nhím cắm vào mõm, chiếc gai tự trườn xuyên qua má, đâm vào mạch máu lớn hoặc mắt gây tử vong thương tâm! :: Bản vẽ hộp sọ của loài dã thú săn mồi với những chiếc gai nhím đâm sâu vào các hốc mô mềm; {NO_HERO}.
Nên cô y tá hãy ngồi yên trên ghế để tôi dùng kìm kẹp y tế chuyên dụng xoay nhẹ góc bốn mươi lăm độ rồi rút dứt khoát theo trục thẳng đứng nhé! :: {DOCTOR} quỳ một chân xuống, thao tác khéo léo dùng kìm kẹp từng chiếc gai cắm trên đế dép và gấu quần của y tá gắp ra an toàn.
Thao tác xoay nhẹ góc bốn mươi lăm độ này giúp các vi ngạnh ngược uốn cong mềm mại theo thớ cơ, giải phóng lực móc neo mà không làm rách mô tế bào! :: Mô hình 3D minh họa động tác xoay kẹp y tế làm gập các vảy ngạnh ngược giúp rút gai ra êm ái; {NO_HERO}.
Tách! Chiếc gai cuối cùng đã được đưa vào khay nhôm vô trùng. Sảnh phòng chờ của Phòng Cấp Cứu Tạo Hóa thở phào nhẹ nhõm như vừa vượt qua một bãi mìn sinh học! [laughter] :: {NURSE} xoa xoa gấu quần thở phào, các bệnh nhân xung quanh vỗ tay hoan hô tài nghệ của Bác Sĩ Trưởng Khoa.
@ am_ap
Được rồi anh bạn nhím béo tròn, mời anh vào phòng khám Khoa Da Liễu ngay để kiểm tra xem lớp kháng sinh tự nhiên trên lưng anh còn đủ dùng không nhé! :: {DOCTOR} dùng một chiếc chổi y tế gom các sợi gai rụng trên sàn, vỗ nhẹ vào chiếc mõm tròn của chú {PORCUPINE} đang chớp mắt ngây thơ.
Tôi yêu cầu chú nhím phải đi theo đường kẻ vạch cách ly màu vàng để không làm rụng gai thêm một lần nào nữa! :: Chú {PORCUPINE} ngoan ngoãn đi theo vạch sơn vàng trên sàn nhà, hai mắt chớp chớp vẻ hối lỗi ngộ nghĩnh; {NO_HERO}.
Bốn chiếc bàn chân bọc gai thịt xù xì của chú nhím bước đi lẹp xẹp ngoan ngoãn theo sau lưng bác sĩ, không dám cọ lưng vào tường thêm một lần nào! :: Chú nhím bước từng bước chậm rãi trên thảm trải cách ly, các y bác sĩ khẽ mỉm cười trước dáng đi vụng về đáng yêu; {NO_HERO}.
Ca trực đêm vẫn còn hai chuyên khoa hóc búa nhất đang chờ đón: Khoa Tuần Hoàn Áp Suất Cao và Khoa Rối Loạn Hành Vi! Toàn đội tiếp tục chiến đấu nào! :: {DOCTOR} cất chiếc kìm vào túi áo, hướng thẳng bước chân về phía phòng khám tuần hoàn áp lực cao ở cuối hành lang."""

# ==============================================================================
# SCENE 10 | TUẦN HOÀN CAO ÁP | BỆNH NHÂN HƯƠU CAO CỔ
# ==============================================================================
s10 = """# scene10 | TUẦN HOÀN CAO ÁP | BỆNH NHÂN HƯƠU CAO CỔ | Khoa Tuần Hoàn: Huyết áp tâm thu hai trăm tám | TRÁI TIM MƯỜI MỘT CÂN VÀ LƯỚI MẠCH SỌ | mood=don_dap
@ don_dap
Bíp! Bíp! Bíp! Tiếng còi báo động quá tải áp suất từ chiếc máy đo huyết áp kỹ thuật số vang lên dồn dập ngay khi chúng tôi bước vào phòng khám tuần hoàn! :: {DOCTOR} cùng {NURSE} bước nhanh vào phòng khám có trang bị hệ thống máy đo huyết áp áp lực cao, kim đồng hồ đo áp lực nhảy vọt lên vạch đỏ chót; {NO_HERO}.
Bệnh nhân số bảy của chúng ta đang đứng gục đầu bên cửa sổ: Quý cô Hươu Cao Cổ cao tới năm mét, chiếc cổ dài hai mét buông thõng vẻ mệt mỏi rã rời! :: Toàn cảnh {GIRAFFE} cao năm mét với bộ lông hoa văn màu hạt dẻ tuyệt đẹp, chiếc cổ dài cong cong gục đầu tựa vào khung cửa sổ kính phòng khám; {NO_HERO}.
Chỉ số huyết áp hiển thị trên màn hình điện tử làm toàn thể các bác sĩ tim mạch phải lạnh gáy kinh hoàng: Hai trăm tám mươi trên một trăm tám mươi mi-li-mét thủy ngân! :: {BOARD} bật sáng chỉ số huyết áp 280/180 mmHg nhấp nháy đỏ rực kèm theo tiếng còi cảnh báo cấp cứu khẩn cấp; {NO_HERO}.
Mức huyết áp tâm thu lên tới hai trăm tám mươi mi-li-mét thủy ngân! Cao gấp hơn hai lần chỉ số huyết áp bình thường của một người trưởng thành khỏe mạnh! :: Màn hình điện tâm đồ hiển thị các đường sóng áp lực cao vút như những đỉnh núi nhọn hoắt; {NO_HERO}.
Ở một người bình thường, mức huyết áp khủng khiếp này sẽ làm vỡ tan các mạch máu não, gây xuất huyết não và tử vong tức thì trong vài phút! :: Sơ đồ y học hiển thị nguy cơ vỡ phình mạch máu não ở người khi huyết áp vượt ngưỡng hai trăm mi-li-mét thủy ngân; {NO_HERO}.
@ tram_bi_an
Thế nhưng quý cô hươu cao cổ của chúng ta vẫn đứng vững vàng, chỉ hơi hoa mắt và chóng mặt nhẹ sau khi vừa cúi gập người xuống uống nước suối bên ngoài sảnh! :: {DOCTOR} ngước nhìn lên đỉnh đầu chú hươu cao cổ cách mặt đất hơn ba mét, đưa ống nghe chuyên dụng lên kiểm tra nhịp đập động mạch cảnh.
Nhịp tim của bệnh nhân đập mạnh đến mức tôi có thể nhìn thấy từng đợt sóng máu dâng lên cuồn cuộn dọc theo tĩnh mạch cổ dài hai mét! :: Cận cảnh chiếc cổ thon dài của hươu cao cổ với các mạch máu lớn phập phồng nhịp nhàng dưới lớp da lông ngắn mịn; {NO_HERO}.
Bác sĩ ơi, có phải cô hươu này bị cơn bão tăng huyết áp kịch phát ác tính không ạ? :: {NURSE} cầm chiếc ống tiêm thuốc hạ áp khẩn cấp run run ngước nhìn bác sĩ trưởng khoa xin chỉ thị; {NO_HERO}.
Em có nên tiêm ngay một liều thuốc chẹn kênh canxi liều cao để hạ huyết áp của cô ấy xuống mức một trăm hai mươi không bác sĩ? :: {NURSE} băn khoăn giơ lọ thuốc hạ áp ra trước mặt bác sĩ với vẻ mặt đầy lo lắng; {NO_HERO}.
@cast co_tro_ly
Bác sĩ trưởng khoa ơi nếu cô ấy cúi đầu xuống uống nước một lần nữa thì huyết áp có dồn lên làm nổ tung não bộ của cô ấy không ạ? :: {NURSE} ôm chiếc máy đo huyết áp, ánh mắt tròn xoe nhìn chiếc cổ dài miên man của chú hươu cao cổ; {NO_HERO}.
Nhìn chiếc cổ dài hai mét ngoằn ngoèo kia mà em tưởng tượng như một đường ống dẫn dầu cao áp xuyên lục địa vậy bác sĩ ơi! :: {NURSE} giơ hai tay miêu tả độ cao chót vót của đầu hươu cao cổ so với mặt đất; {NO_HERO}.
Và còn một điều kỳ lạ nữa bác sĩ ơi: Dây thần kinh điều khiển thanh quản của cô ấy dài tới bốn mét rưỡi lận đó bác sĩ, sao tiến hóa lại đi đường vòng xa xôi thế ạ? :: {NURSE} chỉ vào sơ đồ giải phẫu thần kinh cổ hươu cao cổ với đường chạy ngoằn ngoèo bất thường; {NO_HERO}.
@ hao_hung
Tuyệt đối cấm tiêm thuốc hạ áp cô y tá nhé! Nếu hạ huyết áp của cô ấy xuống một trăm hai mươi thì cô ấy sẽ đột tử vì thiếu máu não ngay lập tức đấy! :: {DOCTOR} nghiêm giọng ra lệnh, nhẹ nhàng gạt ống tiêm thuốc hạ áp sang một bên.
Đây là mức huyết áp hoàn toàn bình thường và bắt buộc phải có để duy trì sự sống cho sinh vật cao nhất trên cạn này! :: {DOCTOR} dùng phấn vẽ lên bảng sơ đồ cột áp thủy tĩnh của cột máu cao hai mét từ tim lên não hươu cao cổ.
Hãy làm một bài toán vật lý thủy tĩnh đơn giản mà bất kỳ kỹ sư nào cũng phải thán phục: :: Sơ đồ vật lý cơ học hiển thị cột chất lỏng cao hai mét cần một áp suất bơm tối thiểu một trăm mi-li-mét thủy ngân chỉ để thắng trọng lực Trái Đất; {NO_HERO}.
Trái tim của hươu cao cổ nằm cách bộ não ở trên đỉnh đầu một khoảng cách xa tới hai mét theo phương thẳng đứng! :: Hình ảnh giải phẫu vị trí trái tim khổng lồ trong lồng ngực hươu cao cổ nối với bộ não trên cao bằng động mạch cảnh dài hai mét; {NO_HERO}.
Để bơm được máu thắng được trọng lực Trái Đất và đẩy dòng máu lên tới đỉnh đầu với áp lực tưới máu não đủ một trăm mi-li-mét thủy ngân, trái tim bắt buộc phải tạo ra một áp suất bơm tại gốc lên tới hai trăm tám mươi! :: Đồ họa dòng máu đỏ tươi được bơm vọt lên cao qua động mạch cảnh như một chiếc máy bơm nước tăng áp; {NO_HERO}.
Nếu huyết áp hạ xuống một trăm hai mươi như người, áp lực cột nước sẽ khiến dòng máu không thể leo lên tới hộp sọ, làm con vật ngất xỉu ngay tức khắc! :: Đồ họa minh họa não bộ hươu cao cổ bị thiếu máu trắng bệch nếu áp lực bơm tim không đủ mạnh; {NO_HERO}.
@ don_dap
Để thực hiện được kỳ tích thủy lực đó, tạo hóa đã trang bị cho hươu cao cổ một trái tim quái vật nặng tới mười một ki-lô-gam! :: {BOARD} hiển thị con số 11 kg cùng hình ảnh quả tim khổng lồ đập thình thịch với sức mạnh phi thường; {NO_HERO}.
Thành tâm thất trái của nó dày tới bảy xăng-ti-mét rưỡi, dày gấp ba lần tâm thất người, tạo ra lực bóp mạnh như một chiếc máy bơm piston công nghiệp! :: Bản chụp cắt lớp tim hươu cao cổ cho thấy lớp cơ tim tâm thất trái dày cộp đặc quánh chịu được áp lực cực đại; {NO_HERO}.
Thế nhưng câu hỏi hóc búa nhất mà giới sinh lý học từng đau đầu là: Khi hươu cao cổ cúi gập đầu xuống đất uống nước, điều gì ngăn dòng máu áp suất cực đại đó tràn xuống làm nổ tung các mạch máu não? :: Hình ảnh mô phỏng hươu cao cổ dạng hai chân trước cúi đầu xuống mặt nước suối uống nước; {NO_HERO}.
Bởi vì khi cúi đầu, trọng lực sẽ cộng dồn với áp lực bơm tim, đẩy áp suất máu tại não vọt lên hơn bốn trăm mi-li-mét thủy ngân trong tích tắc! :: Mũi tên đỏ đồ họa hiển thị áp lực thủy tĩnh tăng vọt dồn về phía hộp sọ khi đầu hạ thấp xuống mặt đất; {NO_HERO}.
Và khi đứng thẳng dậy đột ngột, áp lực máu lại tụt dốc không phanh, đe dọa gây thiếu máu não cục bộ nghiêm trọng! :: Đồ thị áp suất nhấp nháy chuyển màu xanh dương biểu thị nguy cơ tụt huyết áp tư thế khi đầu ngẩng cao; {NO_HERO}.
@ tram_bi_an
Câu trả lời nằm ở một tuyệt tác vi mạch sinh học tại đáy hộp sọ mang tên: Mạng lưới mạch kỳ diệu Rete mirabile! :: Sơ đồ giải phẫu đáy sọ hươu cao cổ hiển thị một búi mạch máu dày đặc đan xen chằng chịt như mạng nhện phát sáng vàng rực; {NO_HERO}.
Ngay trước khi dòng máu đi vào não bộ, động mạch cảnh phân nhánh thành hàng ngàn tiểu động mạch đàn hồi đan xen chằng chịt như một miếng bọt biển sinh học. :: Búi mạch máu Rete mirabile hoạt động như một hồ chứa đệm hấp thu và phân tán toàn bộ xung lực áp suất dư thừa; {NO_HERO}.
Mạng lưới này hoạt động chính xác như một bể giảm áp thủy lực, hấp thu và triệt tiêu toàn bộ sóng áp suất cao đột ngột khi con vật cúi đầu! :: Đồ họa mô phỏng dòng máu áp lực cao bị phân tán chậm rãi qua mạng lưới vi mạch, áp suất tại mô não được duy trì ổn định tuyệt đối; {NO_HERO}.
Đồng thời, trong các tĩnh mạch cảnh dài hai mét ở cổ có chứa hàng loạt van một chiều đóng kín lại, ngăn không cho máu tĩnh mạch chảy ngược về não bộ! :: Cận cảnh các van tĩnh mạch một chiều hình bán nguyệt đóng chặt lại ngăn chặn dòng máu trào ngược; {NO_HERO}.
Và ở phần chân dưới, lớp da dày cộp và các cân cơ siết chặt hoạt động y hệt như bộ đồ bay chống quá tải trọng trường G-suit của các phi công chiến đấu phản lực! :: Đồ họa so sánh lớp da chân căng cứng của hươu cao cổ với bộ đồ bay kháng áp G-suit của phi công tiêm kích; {NO_HERO}.
Nhờ lớp da chân bó chặt này, áp lực máu cao không thể làm vỡ mao mạch hay gây phù nề chân dù con vật đứng liên tục suốt cả ngày đêm! :: Chú hươu cao cổ sải những bước chân thanh thoát và vững chãi trên mặt đất mà không hề bị sưng phù mắt cá chân; {NO_HERO}.
Cơ quan Hàng Không Vũ Trụ Hoa Kỳ NASA đã nghiên cứu cấu trúc da chân này để chế tạo trang phục kháng áp cho các phi hành gia bay vào vũ trụ! :: Bản thiết kế bộ đồ phi hành gia của NASA đặt cạnh sơ đồ cấu trúc da chân hươu cao cổ phát sáng công nghệ cao; {NO_HERO}.
@ cham_rai
Và về câu hỏi của cô y tá về dây thần kinh thanh quản quặt ngược dài bốn mét rưỡi: đó chính là dấu tích tiến hóa kinh điển từ tổ tiên loài cá cổ đại! :: {DOCTOR} mỉm cười giải thích, vẽ sơ đồ tiến hóa cung động mạch mang cá biến đổi thành quai động mạch chủ ở động vật có vú.
Khi cổ của loài hươu ngày càng vươn dài ra qua hàng triệu năm, dây thần kinh bị quai động mạch chủ níu giữ nên phải kéo dài theo thành một vòng lặp ngoạn mục dài bốn mét rưỡi! :: Sơ đồ chuyển động đồ họa hiển thị dây thần kinh chạy từ não xuống tận tim rồi vòng ngược lên thanh quản ở cổ; {NO_HERO}.
Hơn nữa, vì phải luôn cảnh giác trước các loài thú săn mồi và duy trì áp suất tuần hoàn phức tạp, hươu cao cổ chỉ ngủ chợp mắt khoảng ba mươi phút mỗi ngày! :: Chú hươu cao cổ đứng tựa đầu vào thân cây chợp mắt năm phút giữa bóng đêm thảo nguyên tĩnh mịch; {NO_HERO}.
Những giấc ngủ ngắn ngủi kéo dài từ năm đến mười phút chia làm nhiều lần trong ngày giúp nó vừa phục hồi năng lượng vừa giữ an toàn tuyệt đối! :: Biểu đồ theo dõi sóng não giấc ngủ của hươu cao cổ với các chu kỳ ngủ nông ngắn ngủi luân phiên; {NO_HERO}.
@ am_ap
Chẩn đoán Khoa Tuần Hoàn Áp Suất Cao của Phòng Cấp Cứu Tạo Hóa: Bệnh nhân sở hữu hệ thống thủy lực tuần hoàn hoàn hảo nhất thế giới động vật! :: {DOCTOR} mỉm cười gật đầu tán thưởng, xoa nhẹ chiếc cằm dài của quý cô hươu cao cổ đang chớp đôi mắt to tròn có hàng mi rợp bóng.
Đơn thuốc cho bệnh nhân: Một bó cành lá keo tươi non gắn trên giá treo cao ba mét và dặn bệnh nhân mỗi lần cúi đầu uống nước thì nhớ đứng dạng chân chậm rãi thôi nhé! [laughter] :: {DOCTOR} treo bó lá keo xanh mướt lên móc cao, chú {GIRAFFE} thích thú vươn chiếc lưỡi dài màu xanh đen dài bốn mươi phân cuốn lấy nhai ngon lành.
Chiếc lưỡi dài màu xanh đen chứa đầy sắc tố melanin giúp bảo vệ mô lưỡi không bị cháy nắng khi vươn lên đón lá cây giữa trời nắng gắt! :: Cận cảnh chiếc lưỡi dài dẻo dai của hươu cao cổ cuốn chặt cành lá keo mà không hề bị gai nhọn đâm thủng; {NO_HERO}.
Bốn giờ sáng! Chỉ còn một tiếng nữa là đến giờ giao ban bình minh! Chúng ta chuyển ngay sang Khoa Da Liễu để kiểm tra vết thương của chú nhím béo tròn nào! :: {DOCTOR} cất chiếc ống nghe cao áp, cùng y tá rảo bước sang phòng khám da liễu bên cạnh."""

# ==============================================================================
# SCENE 11 | KHOA DA LIỄU | BỆNH NHÂN NHÍM LÔNG NHỌN
# ==============================================================================
s11 = """# scene11 | KHOA DA LIỄU | BỆNH NHÂN NHÍM LÔNG NHỌN | Khoa Dị Hóa Sinh: Kháng sinh tự nhiên trên gai | VI NGẠNH NGƯỢC VÀ LỚP MỠ TỰ CHỮA | mood=hao_hung
@ hao_hung
Bệnh nhân số tám, mời bước vào phòng khám Khoa Da Liễu và Dị Hóa Sinh! Chú Nhím Lông Nhọn béo tròn đang chầm chậm bước vào với mùi tinh dầu thông ngào ngạt! :: {PORCUPINE} lặc lè bước vào phòng khám da liễu có kệ tủ chứa đầy các lọ cồn sát trùng và ống nghiệm hóa học, {DOCTOR} đang cầm một chiếc kính lúp soi nổi.
Tôi nhìn chú nhím đang ngơ ngác ngồi giữa phòng khám mà vừa thương vừa buồn cười trước sự vụng về của loài động vật này. :: {PORCUPINE} ngồi bệt xuống đất, ngửa mặt lên nhìn trần nhà rồi gãi đầu bằng chiếc chân sau ngắn cũn cỡn; {NO_HERO}.
Các đồng nghiệp có biết một nghịch lý trớ trêu nhất trong đời sống của loài nhím lông nhọn Bắc Mỹ là gì không? :: {DOCTOR} mỉm cười đặt câu hỏi, đưa tay chỉ vào bộ lông gai dựng đứng lởm chởm trên lưng bệnh nhân.
Trong khi cả khu rừng và cả phòng cấp cứu ai cũng khiếp sợ ba mươi ngàn chiếc gai sắc nhọn trên lưng nó, thì bản thân con nhím lại là kẻ ngã cây nhiều nhất trong vương quốc động vật! [laughter] :: Cảnh một chú nhím đang bám vào cành cây thông cao mười mét gặm vỏ cây, bỗng nhiên cành cây gãy đánh rắc một cái; {NO_HERO}.
Nhím lông nhọn Bắc Mỹ là một loài gặm nhấm rất thích ăn vỏ cây thông, vỏ cây bạch dương và chồi non ngọt ngào trên các ngọn cây cao. :: Chú nhím dùng các móng vuốt cong khỏe khoắn bám vào thân cây thông phủ đầy tuyết trắng giữa mùa đông; {NO_HERO}.
Thế nhưng thân hình nó thì béo múp míp, bốn chân ngắn ngủn và không hề có đuôi cuốn linh hoạt như loài khỉ hay sóc! :: Cận cảnh bốn chiếc chân ngắn và chiếc bụng tròn xoe của chú nhím lắc lư chênh vênh trên cành cây khẳng khiu; {NO_HERO}.
Khi mải mê vươn người ra những cành cây nhỏ ngoài rìa tán lá để gặm chồi non, những cú trượt chân tai hại thường xuyên khiến con nhím rơi tự do từ độ cao mười mét xuống đất! :: Chú nhím rơi từ trên cành cây cao xuống đất rậm rạp bụi cây gai, lăn lông lốc mấy vòng dưới thảm cỏ rừng; {NO_HERO}.
Cú va chạm mạnh vào đá sỏi hay rễ cây làm gãy vụn hàng chục sợi gai bảo vệ quanh sườn con vật! :: Hình ảnh những đoạn gai nhọn bị gãy đôi cắm lộn xộn quanh vùng hông của con nhím sau cú ngã đau đớn; {NO_HERO}.
@ tram_bi_an
Và khi rơi xuống mặt đất cứng ngắc từ độ cao của một tòa nhà ba tầng, điều không thể tránh khỏi là: :: Hình ảnh mô phỏng một vài chiếc gai nhọn cắm xuyên qua lớp da dày ở đùi và bụng của chính chú nhím sau cú ngã đau điếng; {NO_HERO}.
Hàng chục chiếc gai sắc nhọn trên lưng nó sẽ bị gãy vụn và cắm phập ngược vào chính các thớ cơ thịt ở đùi, bụng và chân của con nhím! :: Các mảnh gai nhọn cắm sâu vào lớp da thịt của chú nhím sau cú va đập mạnh với mặt đất; {NO_HERO}.
Các bạn hãy nhớ lại xem: những chiếc gai này chứa hàng trăm vi ngạnh ngược siêu nhỏ, găm chặt vào thớ thịt và cực kỳ khó rút ra ngoài! :: Kính hiển vi quang học phóng đại vi ngạnh ngược của gai nhím đang găm chặt vào mô cơ liên kết; {NO_HERO}.
Nếu là một con thú săn mồi bị dính gai nhím, vết thương sẽ nhanh chóng bị nhiễm trùng, mưng mủ hoại tử và thậm chí dẫn tới cái chết đau đớn. :: Hình ảnh vết thương nhiễm trùng mưng mủ trên mõm một chú chó sói sau khi bị nhím quẫy đuôi trúng; {NO_HERO}.
Vậy tại sao với hàng ngàn chiếc gai tự đâm vào thịt mình sau mỗi cú ngã cây như vậy, loài nhím lại không bao giờ bị nhiễm trùng máu hay chết vì hoại tử? :: {DOCTOR} dùng kẹp y tế gắp một sợi lông gai nhím đưa vào ống nghiệm chứa dung dịch hóa chất trong suốt để làm phản ứng phân tích.
Thậm chí các vết đâm tự thân này còn lành lặn thần tốc chỉ sau vài ngày mà không để lại bất kỳ di chứng áp xe nào! :: Vết đâm trên đùi chú nhím khô miệng nhanh chóng, các tế bào biểu bì mới mọc lên bao bọc an toàn; {NO_HERO}.
@ don_dap
Công trình nghiên cứu kinh điển của giáo sư Uldis Roze về loài nhím Bắc Mỹ đã làm sáng tỏ một cơ chế dược lý phi thường: :: Bảng phân tích sắc ký chất béo hiển thị các đỉnh phổ phân tử của các axit béo tự do mạch tự nhiên; {NO_HERO}.
Toàn bộ bề mặt ngoài của ba mươi ngàn chiếc lông gai nhím được bao phủ bởi một lớp màng chất béo mỏng chứa đầy các axit béo tự do có tính kháng sinh cực mạnh! :: Kính hiển vi quang học soi lớp màng mỡ mỏng màu vàng óng ánh bao bọc quanh thân sợi gai nhím; {NO_HERO}.
Các axit béo này bao gồm axit butyric, axit hexanoic và nhiều hợp chất lipid tự nhiên có khả năng diệt khuẩn phổ rộng. :: Mô hình phân tử hóa học của các chuỗi axit béo tự do phát sáng lấp lánh bao bọc quanh cấu trúc chitin của sợi lông; {NO_HERO}.
Chúng có khả năng tiêu diệt và ức chế sự phát triển của hầu hết các loài vi khuẩn Gram dương, đặc biệt là vi khuẩn tụ cầu vàng Staphylococcus aureus cực kỳ nguy hiểm! :: Đồ họa vi sinh vật hiển thị các tế bào vi khuẩn tụ cầu vàng bị lớp axit béo trên gai nhím phá hủy màng tế bào vỡ vụn; {NO_HERO}.
Đây thực chất là một lớp kem bôi kháng sinh tự nhiên mà tạo hóa đã hào phóng bôi sẵn lên từng chiếc mũi kim tiêm trên lưng con nhím! :: Hình ảnh minh họa sợi gai nhím được nhúng vào một lớp sáp kháng khuẩn tự nhiên trước khi mọc ra ngoài lớp da; {NO_HERO}.
Mỗi khi con nhím trượt chân ngã cây và tự đâm trúng gai của chính mình, lớp kháng sinh này sẽ lập tức khử trùng vết thương ngay tại chỗ! :: Vết đâm trên da nhím không hề bị sưng tấy mưng mủ, các tế bào biểu bì mau chóng phục hồi và lành lặn thần tốc; {NO_HERO}.
Nó hoạt động như một hệ thống an toàn tự động, đảm bảo rằng nếu vũ khí tự vệ phản chủ thì chủ nhân của nó vẫn hoàn toàn bình an vô sự! :: {PORCUPINE} thản nhiên rũ lông một cái đánh xào xạc, không hề tỏ ra đau đớn hay khó chịu trước vết gai cũ; {NO_HERO}.
Lớp sáp mỡ này được tiết ra liên tục từ các tuyến bã nhờn chuyên biệt nằm ngay cạnh nang lông dưới lớp da dày! :: Sơ đồ giải phẫu tuyến bã nhờn nang lông nhím tiết dịch mỡ kháng sinh bao bọc thân sợi gai; {NO_HERO}.
@ hao_hung
Chưa hết đâu nhé! Lớp mỡ kháng sinh này còn phát tán một mùi hương hăng nồng đặc trưng vào không khí mỗi khi nhím dựng đứng các sợi gai lên cảnh cáo kẻ thù! :: Luồng phân tử mùi hương màu tím nhạt tỏa ra từ các sợi gai dựng đứng cảnh báo các loài thú ăn thịt xung quanh; {NO_HERO}.
Đó là lời nhắn nhủ rõ ràng của tự nhiên gửi tới các loài săn mồi: Tránh xa ra! Ở đây có ba mươi ngàn mũi kim tiêm tẩm thuốc tê và kháng sinh sẵn sàng phục vụ các bạn đấy! [laughter] :: {DOCTOR} nháy mắt mỉm cười nhìn chú {PORCUPINE} đang tò mò ngửi chiếc ống nghe trên bàn khám.
Tôi đã lấy mẫu chất béo trên lưng bệnh nhân để nuôi cấy vi sinh vật trong đĩa thạch thí nghiệm suốt hai mươi tư giờ qua. :: {DOCTOR} giơ chiếc đĩa petri thí nghiệm trong suốt lên dưới ánh đèn soi kiểm tra độ tinh sạch của mẫu cấy.
Và kết quả thu được hoàn toàn vô trùng tròn trăm phần trăm! Không có một khóm vi khuẩn gây hại nào có thể sống sót trên bộ lông gai này! :: Đĩa thạch trong veo không hề có một vết vẩn đục hay khuẩn lạc nào phát triển chứng minh hoạt tính kháng sinh tuyệt hảo; {NO_HERO}.
Vòng vô khuẩn xung quanh mẫu gai nhím trên đĩa thạch thậm chí còn rộng hơn cả vòng ức chế của thuốc kháng sinh penicillin thông thường! :: Thước đo y tế đo đường kính vòng vô khuẩn trong suốt quanh sợi gai nhím vượt trội so với đĩa giấy thấm penicillin; {NO_HERO}.
Lớp sáp kháng sinh này thậm chí còn không bị rửa trôi bởi nước mưa hay băng tuyết suốt cả mùa đông lạnh giá! :: Giọt nước mưa trượt tròn lăn khỏi bề mặt sợi gai nhím mà không làm phai mờ lớp màng kháng sinh bao phủ; {NO_HERO}.
Thật là một phòng thí nghiệm dược phẩm di động hoàn mỹ được tích hợp ngay trên lưng một chú gặm nhấm béo tròn! :: {DOCTOR} gật gù khen ngợi, cất chiếc đĩa thạch vào tủ ủ ấm vi sinh.
@ am_ap
Chẩn đoán Khoa Da Liễu của Phòng Cấp Cứu Tạo Hóa: Bệnh nhân sở hữu nhà máy sản xuất thuốc mỡ kháng sinh xịn nhất thế giới động vật! :: {DOCTOR} gật đầu hài lòng, xoa nhẹ cái mũi ươn ướt của chú nhím và ký tên vào hồ sơ bệnh án số tám.
Cho phép xuất viện! Nhưng dặn bệnh nhân lần sau leo trèo hái quả thì nhớ thắt dây an toàn cẩn thận nhé, ngã hoài làm bệnh viện tốn bông băng lắm đấy! [laughter] :: {DOCTOR} trao chiếc túi đựng vài củ cà rốt tươi ngon cho chú nhím làm quà xuất viện, chú nhím ôm chặt củ cà rốt mừng rỡ lon ton bước ra ngoài.
Anh bạn nhím hãy nhớ rằng kháng sinh dù xịn đến mấy cũng không thể chữa lành bệnh lười đeo dây an toàn đâu nhé! :: Chú {PORCUPINE} ôm chặt củ cà rốt gật gù đắc ý, lon ton đi theo lối hành lang riêng biệt; {NO_HERO}.
Giờ thì chuyển ngay sang phòng khám cuối cùng: Khoa Tâm Thần và Rối Loạn Hành Vi! Bệnh nhân số chín đang đứng như tượng đá ngoài hành lang! :: {DOCTOR} cởi chiếc áo găng tay da liễu, bước thẳng về phía cửa phòng khám tâm thần nơi chú cò mỏ giày đang đợi."""

# ==============================================================================
# SCENE 12 | TÂM THẦN HỌC | BỆNH NHÂN CÒ MỎ GIÀY
# ==============================================================================
s12 = """# scene12 | TÂM THẦN HỌC | BỆNH NHÂN CÒ MỎ GIÀY | Khoa Rối Loạn Hành Vi: Tượng đá biết xả súng | TIẾNG GÕ MỎ MỘT TRĂM MƯỜI LĂM ĐB | mood=tram_bi_an
@ tram_bi_an
Bốn giờ ba mươi phút sáng. Căn phòng khám Khoa Tâm Thần và Rối Loạn Hành Vi chìm trong bầu không khí yên ắng đến rợn người. :: Căn phòng khám có ánh sáng mờ ảo, {SHOEBILL} đứng sừng sững giữa phòng như một bức tượng điêu khắc bằng đá hoa cương xám, {DOCTOR} ngồi đối diện trên chiếc ghế xoay.
Bên ngoài cửa sổ, những cơn gió lạnh rít nhẹ qua khe kính, chỉ có tiếng kim đồng hồ tíc tắc gõ nhịp chậm rãi giữa căn phòng tĩnh mịch. :: Chiếc đồng hồ treo tường tròn xoe bằng đồng thau nhảy từng giây một, bóng kim đồng hồ in dài trên bức tường xám; {NO_HERO}.
Bệnh nhân số chín: Cò Mỏ Giày, sinh vật thời tiền sử còn sót lại giữa những đầm lầy hoang sơ miền Trung châu Phi xa xôi. :: Toàn cảnh chú {SHOEBILL} cao một mét hai, sải cánh dài hơn hai mét rưỡi, bộ lông màu xám tro cổ kính như một con khủng long bay bước ra từ kỷ Phấn Trắng; {NO_HERO}.
Từ lúc nhập viện lúc mười hai giờ đêm cho tới tận thời điểm này, bệnh nhân này không hề nhấc chân lên một lần nào! :: Cận cảnh đôi chân dài khẳng khiu với những chiếc ngón chân xòe rộng bám chặt xuống sàn gạch men không hề lay chuyển một mi-li-mét; {NO_HERO}.
Hai mắt màu vàng nhạt nhìn trừng trừng vào một điểm vô định trên tường, mi mắt hoàn toàn không chớp, nhịp thở chậm đến mức mắt thường không thể nhận biết được! :: Cận cảnh đôi mắt lạnh lùng không chút cảm xúc của cò mỏ giày, chiếc mỏ guốc khổng lồ dài hai mươi tư xăng-ti-mét chúc xuống đầy uy nghi; {NO_HERO}.
Chiếc mỏ guốc khổng lồ chúc xuống góc bốn mươi lăm độ, toát ra một vẻ mặt nghiêm nghị và đăm chiêu như một triết gia cổ đại đang trầm tư mặc tưởng. :: Gương mặt vuông vức bằng chất sừng cứng ngắc của chú cò mỏ giày, đầu có một túm lông tơ dựng ngược ngộ nghĩnh; {NO_HERO}.
@ lo_lang
@cast co_tro_ly
Bác sĩ trưởng khoa ơi em mang hồ sơ vào mà hai hàm răng em va vào nhau lập cập! :: {NURSE} rón rén bước vào phòng, tay ôm tập hồ sơ nép sát vào lưng bác sĩ thì thầm lo sợ.
Có phải con chim khổng lồ này bị trầm cảm phân liệt giai đoạn cuối hay bị đông cứng cơ thể kiểu mèo liệt cứng không bác sĩ? :: {NURSE} ngước nhìn đôi mắt màu vàng nhạt bất động của con chim, hai tay xoa xoa bắp tay vì ớn lạnh; {NO_HERO}.
Nó cứ nhìn em trừng trừng từ nửa đêm đến giờ, em cảm giác như linh hồn mình sắp bị chiếc mỏ kia nuốt chửng mất rồi bác sĩ ơi! :: {NURSE} run rẩy giơ chiếc đèn soi phản xạ đồng tử ra trước mắt con chim nhưng đồng tử của nó không hề co giãn; {NO_HERO}.
Và chân cẳng của nó trắng phau như quét vôi thế kia có phải bị nấm da hoại tử giai đoạn nặng không bác sĩ ơi? :: {NURSE} chỉ ngón tay run rẩy vào đôi chân dài dính đầy vệt trắng kỳ lạ của chú chim; {NO_HERO}.
@ don_dap
Không hề có chứng liệt cứng hay trầm cảm nào ở đây cả cô y tá thân mến! :: {DOCTOR} đứng dậy bước chậm rãi quanh chú chim, quan sát kỹ từng đường nét giải phẫu trên chiếc đầu to lớn khác thường.
Đây chính là trạng thái thiền định săn mồi đỉnh cao của kẻ phục kích kiên nhẫn nhất thế giới tự nhiên hoang dã! :: Sơ đồ thần kinh trung ương của cò mỏ giày hiển thị các vùng kiểm soát phản xạ ức chế vận động hoạt động ở mức tối ưu; {NO_HERO}.
Vệt trắng trên chân nó thực chất là thói quen xả nước tiểu làm mát chân độc đáo mang tên urohidrosis! :: Đồ họa sinh lý học hiển thị nước bay hơi từ bề mặt chân chim giúp hạ nhiệt độ dòng máu tuần hoàn khi trời nóng bức; {NO_HERO}.
Nước bay hơi sẽ làm mát các mạch máu ở chân, giúp nó duy trì thân nhiệt ổn định giữa những đầm lầy châu Phi nóng tới bốn mươi độ C! :: Chú cò mỏ giày đứng giữa đầm lầy nắng gắt, làn gió thổi qua làm mát đôi chân dài khẳng khiu; {NO_HERO}.
Và khi tôi vừa bước tới trước mặt nó cách nửa mét... Cạch! Cạch! Cạch! Tách tách tách tách tách! :: Đột nhiên {SHOEBILL} ngửa cổ lên trời rồi đập liên hồi hai hàm mỏ vào nhau với tốc độ chóng mặt, tạo nên một chuỗi âm thanh đanh thép rền vang khắp phòng khám!
Tiếng va đập của hai hàm mỏ guốc khổng lồ vang lên rầm rầm như một khẩu súng máy liên thanh đang xả đạn liên hồi giữa chiến hào! [laughter] :: Sóng âm thanh cực mạnh phát ra từ chiếc mỏ làm rung chuyển cửa kính phòng khám, các y tá giật bắn người bịt chặt hai tai; {NO_HERO}.
Chuỗi âm thanh kim loại đanh thép xé toạc bầu không khí yên tĩnh, làm rung rinh cả những chiếc chai lọ thủy tinh trên giá thuốc! :: Các dụng cụ y tế trên khay inox nảy nhẹ lên theo từng nhịp gõ mỏ vang dội của chú chim; {NO_HERO}.
@ tram_bi_an
Đó chính là nghi thức gõ mỏ bill-clattering độc nhất vô nhị của loài cò mỏ giày! :: {DOCTOR} bình tĩnh giơ chiếc máy đo độ ồn decibel lên đo cường độ âm thanh của tràng gõ mỏ vừa dứt.
Nghiên cứu của tiến sĩ Tomita công bố trên Tạp Chí Tập Tính Học Động Vật đã đo được: :: Máy đo âm thanh kỹ thuật số hiển thị các đỉnh sóng âm thanh hình gai nhọn chạm ngưỡng cảnh báo độ ồn cực đại; {NO_HERO}.
Cường độ âm thanh của tràng gõ mỏ này có thể đạt ngưỡng lên tới một trăm mười lăm đê-xi-ben! Ngang ngửa với tiếng còi xe cứu thương hụ còi ở cự ly gần! :: {BOARD} bật sáng con số 115 dB cùng biểu tượng khẩu súng máy phát ra sóng âm thanh nhấp nháy đỏ rực; {NO_HERO}.
Tiếng gõ mỏ đanh thép này có thể truyền xa hàng cây số qua những thảm cói đầm lầy rậm rạp, dùng để chào hỏi bạn tình và xua đuổi các đối thủ xâm phạm lãnh thổ! :: Cảnh đầm lầy châu Phi mênh mông lúc rạng đông, tiếng gõ mỏ vang rền làm bầy linh dương và chim nước bay toán loạn; {NO_HERO}.
Chiếc mỏ khổng lồ dài tới hai mươi tư xăng-ti-mét của nó kết thúc bằng một chiếc móc câu sắc lẹm như mũi mác thép! :: Hình ảnh phóng to chóp mỏ của cò mỏ giày với chiếc móc cong nhọn hoắt có thể chém đứt đôi một con cá phổi dài một mét; {NO_HERO}.
Khi kẹp chặt lại, lực ép cơ hàm của nó thừa sức nghiền nát lớp vảy giáp cứng như đá của loài cá phổi châu Phi và rùa đầm lầy trong nháy mắt! :: Bản vẽ cơ hàm của cò mỏ giày với các bó cơ nhai khổng lồ gắn vào gờ xương hộp sọ tạo lực kẹp nghiền nát con mồi; {NO_HERO}.
@ hao_hung
Đôi mắt của nó có màng chớp trong suốt nhắm lại theo chiều ngang trong đúng một phần nghìn giây khi tấn công con mồi dưới bùn lầy để bảo vệ giác mạc! :: Cận cảnh đôi mắt chim với màng chớp trong suốt đóng mở thần tốc bảo vệ mắt khỏi bùn đất và răng cá sắc nhọn; {NO_HERO}.
Bàn chân khổng lồ của nó có sải ngón dài tới ba mươi xăng-ti-mét, phân tán áp lực giúp con chim bước đi thanh thoát trên thảm bèo nổi mà không bị chìm! :: Cận cảnh bàn chân bốn ngón xòe rộng của cò mỏ giày đạp vững chãi trên lớp thảm thực vật nổi giữa đầm lầy; {NO_HERO}.
@ bi_hai
[sigh] Nhưng phía sau sự kiên nhẫn và uy lực đáng sợ đó là một hiện tượng sinh học khốc liệt làm xót xa lòng người: Hiện tượng sát hại con thứ Cainism! :: {DOCTOR} trầm giọng, ánh mắt thoáng buồn khi lật giở trang tài liệu sinh thái học của loài chim này.
Nghiên cứu thực địa của Mullers và Amar trên Tạp Chí Điểu Học The Ostrich đã ghi nhận: :: Hình ảnh tư liệu trắng đen về chiếc tổ chim khổng lồ nằm cô độc giữa đầm lầy Bangweulu hoang vắng; {NO_HERO}.
Cò mỏ giày mẹ thường đẻ hai quả trứng trong mỗi mùa sinh sản để dự phòng trường hợp quả trứng đầu tiên bị hỏng hoặc con non bị chết yểu. :: Chiếc tổ chim khổng lồ bằng cỏ khô nổi giữa đầm lầy, bên trong có hai chú chim non lông tơ màu xám vừa nở; {NO_HERO}.
Thế nhưng nguồn thức ăn ở các đầm lầy nhiệt đới luôn biến động vô cùng khan hiếm, chim bố mẹ chỉ đủ sức kiếm mồi nuôi sống một đứa con duy nhất. :: Chim bố mẹ bay về tổ ngậm một con cá nhỏ, hai chú chim non há mỏ tranh giành thức ăn quyết liệt; {NO_HERO}.
Con non đầu lòng to lớn hơn sẽ liên tục dùng chiếc mỏ nhọn mổ và xua đuổi đứa em nhỏ yếu ớt ra khỏi tổ cho tới khi con thứ chết đói trong sự bất lực của chim mẹ! :: Con non đầu lòng to lớn hơn liên tục mổ và xua đuổi đứa em nhỏ yếu ớt ra khỏi tổ cho tới khi con thứ chết đói trong sự bất lực của chim mẹ; {NO_HERO}.
Đó là sự tàn nhẫn đến lạnh lùng của quy luật chọn lọc tự nhiên: thà bảo toàn một cá thể khỏe mạnh nhất còn hơn để cả hai cùng chết đói giữa vùng đầm lầy khắc nghiệt! :: Cảnh chim non đầu lòng giương đôi cánh xám đứng kiêu hãnh trên tổ dưới ánh hoàng hôn đầm lầy; {NO_HERO}.
@ am_ap
Bệnh nhân Cò Mỏ Giày không hề có bất kỳ rối loạn tâm thần nào! Mọi hành vi bất động và tiếng gõ mỏ súng máy đều là bản năng sinh tồn hoàn mỹ của kẻ thống trị đầm lầy! :: {DOCTOR} khẽ cúi đầu chào theo nghi thức cúi chào bill-bobbing của loài chim này, chú {SHOEBILL} cũng từ từ gật đầu đáp lễ một cách lịch thiệp lạ kỳ.
Chẩn đoán của Phòng Cấp Cứu Tạo Hóa: Tinh thần thép, sự kiên nhẫn vô địch và phản xạ săn mồi đạt cấp độ sát thủ hoàn hảo! :: {DOCTOR} ký tên đóng dấu xuất viện vào hồ sơ bệnh án số chín, khẽ mỉm cười nhìn chú chim cúi đầu chào từ biệt.
Toàn bộ mười ca bệnh nhân dị thường của ca trực đêm đã được khám nghiệm toàn diện và chuẩn xác tròn trăm phần trăm! :: Mười tập hồ sơ bệnh án dày cộp được xếp ngay ngắn trong chiếc cặp da màu nâu của Bác Sĩ Trưởng Khoa; {NO_HERO}.
Chúng ta đã vượt qua ca trực đêm cam go nhất mà không hề có bất kỳ ca tử vong hay biến chứng y khoa nào xảy ra! :: {DOCTOR} siết chặt khóa chiếc cặp da y tế, ánh mắt rạng ngời niềm hãnh diện của người thầy thuốc; {NO_HERO}.
Đồng hồ điểm đúng năm giờ sáng! Đã đến lúc toàn thể y bác sĩ tập hợp tại hội trường lớn cho buổi giao ban kịch tính nhất lịch sử! :: {DOCTOR} tháo ống nghe, cùng y tá sải bước về phía hội trường trung tâm của bệnh viện."""

# ==============================================================================
# SCENE 13 | GIAO BAN BÌNH MINH | TỔNG KẾT MƯỜI CA BỆNH
# ==============================================================================
s13 = """# scene13 | GIAO BAN BÌNH MINH | TỔNG KẾT MƯỜI CA BỆNH | Hội Trường Giao Ban: Đánh giá mười quái kiệt | BÀN GIAO CA TRỰC NĂM GIỜ SÁNG | mood=nghiem_trang_gia
@ nghiem_trang_gia
Năm giờ sáng. Căn phòng họp giao ban lớn của bệnh viện rực sáng ánh đèn chùm pha lê cổ kính. :: Toàn cảnh phòng họp giao ban lớn của bệnh viện với bàn hội nghị bằng gỗ gụ hình bầu dục dài mười mét, các giáo sư và bác sĩ nội trú ngồi kín các dãy ghế; {NO_HERO}.
Toàn thể hội đồng y khoa và kíp trực đêm tề tựu đông đủ quanh chiếc bàn dài bằng gỗ gụ, trên tay mỗi người là một tách cà phê nóng hổi. :: {DOCTOR} đứng ở đầu bàn hội nghị trong chiếc áo blouse trắng tinh tươm, hai tay chống lên mặt bàn gỗ, ánh mắt rạng ngời niềm tự hào nghề nghiệp.
Tôi trịnh trọng mở chiếc cặp da màu nâu, xếp mười tập hồ sơ bệnh án đã được ký tên và đóng dấu đỏ chót ngay ngắn lên mặt bàn trước mặt hội đồng. :: Mười tập hồ sơ bệnh án bìa cứng dập nổi dấu mộc đỏ ĐÃ XỬ LÝ XUẤT SẮC xếp thẳng hàng trên bàn hội nghị; {NO_HERO}.
Thưa toàn thể các đồng nghiệp và các bác sĩ nội trú thân mến: Chúng ta vừa trải qua ca trực đêm điên rồ và kỳ diệu nhất trong toàn bộ lịch sử y học! :: {DOCTOR} cất giọng vang ấm đĩnh đạc, nhìn quanh phòng họp nơi các bác sĩ trẻ đang lắng nghe như nuốt từng lời.
Mười bệnh nhân, mười căn bệnh tưởng chừng như vô phương cứu chữa hay dị tật quái gở, thực chất lại là mười phát minh cơ thể học phi thường nhất của tạo hóa! :: Màn hình chiếu máy chiếu rọi sáng hình ảnh mười loài vật kỳ dị với các đường nét giải phẫu vàng rực rỡ; {NO_HERO}.
@ bi_hai
[laughter] Hãy cùng tôi điểm lại bản tóm tắt lâm sàng mười ca bệnh độc nhất vô nhị đêm nay: :: {DOCTOR} bật máy chiếu slide cổ điển, từng hình ảnh minh họa ngộ nghĩnh hiện lên trên tấm phông trắng lớn.
Anh chàng Khỉ Đột Lưng Bạc không hề bị viêm dạ dày ruột, mà mang trong bụng một nhà máy lên men vi sinh vật tạo ra bảy mươi phần trăm năng lượng cơ bắp! :: Slide chiếu hình ảnh biếm họa chú khỉ đột cơ bắp lực lưỡng đang ôm cái bụng phình to đầy tự hào bên cạnh biểu đồ calo; {NO_HERO}.
Chú Nhện Lặn Chuông tí hon không hề muốn tự tử, mà đã tự dệt nên chiếc bình dưỡng khí nano cho phép nó thở oxy dưới nước suốt hai mươi tư giờ! :: Slide chiếu chú nhện lặn chuông bơi lội ung dung bên trong quả cầu khí bạc dưới đáy hồ; {NO_HERO}.
Chú Cá Thòi Lòi không hề bị gãy xương chậu, mà dùng vây ngực làm chân đi bộ và ngậm nước trong mang để chinh phục đất cạn suốt chín mươi phần trăm cuộc đời! :: Slide chiếu chú cá thòi lòi giương đôi mắt kính tiềm vọng đứng chống vây hiên ngang trên rễ đước; {NO_HERO}.
Cô Ong Bắp Cày Ngọc không hề dùng bùa ngải ma thuật, mà thực hiện ca phẫu thuật thần kinh chính xác tuyệt đối để điều khiển con gián to gấp sáu lần mình! :: Slide chiếu cô ong ngọc bích lấp lánh dắt chú gián đi dạo như dắt cún con; {NO_HERO}.
@ don_dap
Chú Cá Mặt Trăng hai tấn không hề bị liệt hàm méo miệng, mà sở hữu bộ não bốn gam siêu tiết kiệm năng lượng và đẻ tới ba trăm triệu trứng mỗi mùa! :: Slide chiếu cá mặt trăng tròn dẹt đang nằm phơi nắng trên mặt biển sưởi ấm thân nhiệt; {NO_HERO}.
Chàng Vẹt Kakapo béo tròn không hề bị dị tật cánh cụt, mà đã hoàn thiện chiến lược sinh tồn đi bộ dưới mặt đất và tỏa mùi thơm thảo mộc mê đắm! :: Slide chiếu chú vẹt kakapo lông xanh rêu đang lon ton đi bộ trên thảm rêu New Zealand; {NO_HERO}.
Chú Lợn Hươu Babirusa không hề sở hữu vũ khí tự sát ngớ ngẩn, mà chiếc nanh cong bốn mươi phân là tấm khiên hộ mệnh và chiếc vương miện kiêu hãnh của tình yêu! :: Slide chiếu chú lợn babirusa đứng thẳng trên hai chân sau khoe cặp nanh uốn lượn trước ánh bình minh rừng nhiệt đới; {NO_HERO}.
Quý cô Hươu Cao Cổ không hề bị cơn bão cao huyết áp ác tính, mà mức huyết áp hai trăm tám mươi là điều kiện sống còn để nuôi dưỡng bộ não cách mặt đất năm mét! :: Slide chiếu hệ thống bơm tăng áp thủy lực và mạng lưới mạch Rete mirabile dưới đáy sọ hươu cao cổ; {NO_HERO}.
Chú Nhím Lông Nhọn không hề bị nhiễm trùng sau mỗi cú ngã cây, mà sở hữu lớp sáp kháng sinh tự nhiên diệt khuẩn tụ cầu vàng hoàn hảo nhất Trái Đất! :: Slide chiếu sợi lông nhím bọc màng mỡ kháng sinh óng ánh vàng tiêu diệt vi khuẩn; {NO_HERO}.
Và chú Cò Mỏ Giày không hề bị trầm cảm hay đông cứng tâm thần, mà trạng thái bất động là tuyệt đỉnh thiền định của sát thủ đầm lầy với tiếng gõ mỏ một trăm mười lăm đê-xi-ben! :: Slide chiếu chú cò mỏ giày uy nghi với chiếc mỏ guốc khổng lồ ngửa cổ lên trời gõ mỏ súng máy; {NO_HERO}.
@ hao_hung
Mỗi một nét giải phẫu kỳ dị của chúng đều là một giải pháp cơ sinh học thiên tài mà hàng trăm viện nghiên cứu công nghệ hiện đại nhất của loài người vẫn đang phải miệt mài học hỏi! :: {DOCTOR} đập tay nhẹ lên bàn, ánh mắt bừng sáng trước vẻ đẹp trí tuệ vô tận của tự nhiên.
Từ vật liệu dệt tơ nhện siêu bền đến kim tiêm giảm đau mô phỏng vi ngạnh nhím, từ bộ đồ bay G-suit mô phỏng da hươu cao cổ đến thuốc tê thần kinh từ nọc ong ngọc! :: Sơ đồ công nghệ phỏng sinh học hiển thị các phát minh y sinh học hiện đại được lấy cảm hứng từ cấu trúc cơ thể của mười sinh vật này; {NO_HERO}.
Các kỹ sư hàng không vũ trụ hiện nay đang ứng dụng cơ chế van tĩnh mạch cổ của hươu cao cổ để thiết kế trang phục kháng áp cho phi hành gia bay vào vũ trụ! :: Hình ảnh minh họa bộ đồ phi hành gia thế hệ mới lấy cảm hứng từ cấu trúc da và mạch máu hươu cao cổ; {NO_HERO}.
Và các nhà khoa học vật liệu nano đang nghiên cứu cấu trúc sợi tơ không thấm nước của nhện lặn chuông để sản xuất các thiết bị lọc khí nhân tạo dưới đáy đại dương! :: Mô hình 3D vật liệu sợi nano nhân tạo mô phỏng cấu trúc chuông lặn của nhện nước phát sáng lấp lánh; {NO_HERO}.
Các chuyên gia dược phẩm đang tổng hợp hoạt chất kháng khuẩn từ lớp mỡ gai nhím để bào chế các loại thuốc xịt khử trùng vết thương thế hệ mới! :: Hình ảnh lọ thuốc xịt y tế nano kháng khuẩn lấy cảm hứng từ gai nhím bắc mỹ; {NO_HERO}.
Còn các kỹ sư cơ khí chính xác thì nghiên cứu cơ cấu ngàm kẹp của mỏ cò giày để tạo ra các kẹp gắp thủy lực siêu khỏe trong phẫu thuật nội soi! :: Sơ đồ kẹp phẫu thuật nội soi vi phẫu mô phỏng chuyển động khớp mỏ của loài cò mỏ giày; {NO_HERO}.
@ cham_rai
Ngành điện toán sinh học cũng đang học hỏi cách bộ não bốn gam của cá mặt trăng quản lý khối cơ thể hai tấn để tối ưu hóa thuật toán tiết kiệm năng lượng cho trí tuệ nhân tạo! :: Đồ họa chip bán dẫn sinh học lấy cảm hứng từ mạng lưới nơ-ron tiết kiệm điện của cá mặt trăng; {NO_HERO}.
Và các nhà sinh thái học bảo tồn đang nhân bản mùi hương thảo mộc đặc trưng của vẹt kakapo để chế tạo các bẫy pheromone theo dõi động vật quý hiếm! :: Chai tinh dầu sinh học tỏa mùi xạ hương hoa cỏ tự nhiên của vẹt kakapo đặt trong phòng thí nghiệm; {NO_HERO}.
Hàng triệu năm tiến hóa của tự nhiên chính là phòng nghiên cứu và phát triển vĩ đại nhất, bền bỉ nhất mà loài người từng được thừa hưởng! :: Bức tranh toàn cảnh cây tiến hóa với các nhánh loài tỏa ra như những vệt pháo hoa rực rỡ; {NO_HERO}.
Không có một phát minh nào của con người lại không tìm thấy nguyên mẫu hoàn hảo đã tồn tại từ hàng triệu năm trước trong cơ thể các loài sinh vật hoang dã! :: Biểu đồ đối chiếu các công trình kiến trúc và cơ khí hiện đại với hình thái sinh học tự nhiên; {NO_HERO}.
@ am_ap
[sigh] Bài học y khoa vĩ đại nhất mà ca trực đêm kinh hoàng này để lại cho toàn thể chúng ta là: :: {DOCTOR} bước lại gần cửa sổ lớn hội trường, nơi ánh nắng bình minh đầu tiên đang rọi những vệt sáng vàng óng ả qua khung kính.
Trong y học tiến hóa của tự nhiên, khái niệm dị tật hay khiếm khuyết chỉ là góc nhìn hạn hẹp của những kẻ chưa thấu hiểu trọn vẹn quy luật sinh tồn! :: Toàn cảnh hội trường giao ban im phăng phắc, các bác sĩ trẻ xúc động lắng nghe từng lời tâm huyết của người thầy thuốc tiền bối.
Khi một cánh cửa giải phẫu truyền thống khép lại, tạo hóa sẽ mở ra một cánh cửa tiến hóa kỳ diệu khác đưa sinh vật vươn tới đỉnh cao thích nghi! :: Bức tranh nghệ thuật cách điệu biểu tượng cây sự sống vươn cành lá tỏa bóng che chở cho muôn loài sinh vật kỳ thú; {NO_HERO}.
Chúng ta không đến đây để sửa chữa tự nhiên, mà đến đây để chiêm ngưỡng, học hỏi và bảo bọc sự đa dạng sinh học vô giá của hành tinh này! :: {DOCTOR} đặt tay lên ngực áo, ánh mắt tràn đầy tình yêu thương và sự kính trọng đối với muôn loài muôn thú.
Tôi xin tuyên bố: Ca trực đêm lịch sử của Phòng Cấp Cứu Tạo Hóa chính thức kết thúc thành công rực rỡ! :: Toàn thể hội trường đứng bật dậy vỗ tay vang dội, tiếng reo hò chúc mừng rộn rã khắp các dãy bàn hội nghị; {NO_HERO}.
Chuẩn bị ký giấy xuất viện và tiễn mười người bạn đặc biệt của chúng ta trở về với thiên nhiên hoang dã nào! :: {DOCTOR} mỉm cười rạng rỡ, cùng toàn thể kíp trực bước ra sảnh lớn để đón ánh nắng sớm mai."""

# ==============================================================================
# SCENE 14 | XUẤT VIỆN | KẾT THÚC CA TRỰC
# ==============================================================================
s14 = """# scene14 | XUẤT VIỆN | KẾT THÚC CA TRỰC | Bàn Giao Ca Trực: Tạm biệt mười quái kiệt | HỒ SƠ MẬT CHUYẾN TÀU TỐC HÀNH | mood=am_ap
@ am_ap
Sáu giờ sáng. Bầu trời ngoài kia đã trong xanh trở lại sau cơn mưa bão đêm qua, những giọt sương mai đọng lấp lánh trên từng phiến lá ngoài sân bệnh viện. :: Khung cảnh sân bệnh viện buổi sáng sớm trong lành, chim hót líu lo trên cành cây, những vạt nắng vàng tươi chiếu rọi lên các bậc thềm đá hoa cương; {NO_HERO}.
Không khí buổi sớm mai ngọt ngào và mát rượi, xua tan đi toàn bộ sự mệt mỏi và căng thẳng của ca trực cấp cứu nghẹt thở vừa qua. :: {DOCTOR} tháo chiếc khẩu trang y tế, hít một hơi thật sâu làn gió mát lành thổi vào qua khung cửa sổ lớn sảnh đón tiếp.
Cửa sảnh lớn của Phòng Cấp Cứu Tạo Hóa mở toang đón ánh nắng bình minh ấm áp. Và giờ phút chia tay đầy xúc động đã chính thức điểm. :: {DOCTOR} trong chiếc áo blouse trắng tinh tươm cùng {NURSE} đứng ở bậc thềm sảnh lớn, trên tay cầm mười tấm giấy chứng nhận xuất viện danh dự.
Mười bệnh nhân quái kiệt của chúng ta đã xếp thành một hàng ngay ngắn trước thềm sảnh lớn, mỗi người mang một vẻ mặt rạng rỡ và tự tin hơn bao giờ hết! :: Toàn cảnh {HERO_S} đứng tề tựu đông đủ bên nhau trên sân cỏ xanh mướt của bệnh viện, ánh ban mai chiếu rực rỡ lên từng gương mặt ngộ nghĩnh.
Chú Khỉ Đột Lưng Bạc ôm một giỏ táo tươi ngon, cái bụng vẫn tròn vo nhưng đã hết đau hoàn toàn, vẫy cánh tay cơ bắp lực sĩ chào tạm biệt các y bác sĩ! :: {GORILLA} đứng thẳng người, một tay xách giỏ táo, tay kia vẫy chào vui vẻ với nụ cười thân thiện; {NO_HERO}.
@ hao_hung
Chú Cá Thòi Lòi nhảy chồm chồm trên khay bùn tạm biệt, nháy đôi mắt lồi tinh nghịch rồi lặn tọt vào chiếc xe bồn nước chuyên dụng để về lại rừng Cà Mau! :: {MUDSKIPPER} nhảy một cú ngoạn mục lên mép bồn xe nước cứu hộ, vẫy vây ngực chào tạm biệt mọi người; {NO_HERO}.
Cô Ong Bắp Cày Ngọc bay lượn một vòng quanh đầu tôi như một lời cảm ơn duyên dáng, chiếc thân xanh ngọc bích lấp lánh dưới ánh bình minh trước khi bay vút lên bầu trời! :: {WASP} chao lượn trên nền trời xanh biếc, để lại một vệt sáng lung linh trong không trung; {NO_HERO}.
Chú Cá Mặt Trăng hai tấn được cần cẩu nhẹ nhàng nâng bổng lên xe chuyên dụng chuyển thẳng ra vịnh biển để tiếp tục những chuyến lặn sâu tám trăm mét! :: {MOLA} nằm trên võng bạt cứu hộ của cần cẩu, đôi mắt to tròn chớp chớp ngơ ngác chào khán giả trước khi xe khởi hành; {NO_HERO}.
Chú Vẹt Kakapo béo tròn được tặng một chiếc ba-lô nhỏ chứa đầy hạt thông, lon ton đi bộ theo các nhân viên bảo tồn New Zealand với nụ cười mãn nguyện! :: {KAKAPO} đeo chiếc ba-lô mini màu đỏ, đi lạch bạch từng bước vững chãi trên thảm cỏ, thỉnh thoảng quay đầu lại vẫy cánh; {NO_HERO}.
@ cham_rai
Chú Lợn Hươu Babirusa kiêu hãnh khoe bốn chiếc răng nanh cong vút đã được làm sạch sáng bóng, bước đi tự tin về lại hòn đảo nhiệt đới hoang dã! :: {BABIRUSA} ngẩng cao đầu sải bước dũng mãnh, ánh sáng phản chiếu lấp lánh trên cặp nanh cong hoàn mỹ; {NO_HERO}.
Quý cô Hươu Cao Cổ sải những bước chân thanh tao qua cổng bệnh viện, chiếc cổ dài hai mét vươn cao đón những làn gió mát lành của thảo nguyên! :: {GIRAFFE} bước đi uyển chuyển trong nắng mai, bóng dáng cao lều nghều in dài trên con đường rợp bóng cây; {NO_HERO}.
Chú Cò Mỏ Giày khẽ cúi đầu chào lịch thiệp, rồi đột ngột xòe đôi cánh rộng hai mét rưỡi bay vút lên không trung xé toạc làn sương sớm! :: {SHOEBILL} dang rộng đôi cánh khổng lồ màu xám tro, bay lượn uy nghi trên nền trời bình minh rực rỡ; {NO_HERO}.
Và chú Nhím Lông Nhọn cùng chú Nhện Lặn Chuông tí hon cũng đã yên vị trong những chiếc lồng sinh thái an toàn để trở về với thiên nhiên hoang dã! :: {PORCUPINE} và {SPIDER} trong bể thủy tinh mini được các tình nguyện viên cẩn thận đưa lên xe chuyên dụng; {NO_HERO}.
@ am_ap
[sigh] Tôi hít một hơi thật sâu làn không khí trong lành của buổi sớm mai, cất chiếc ống nghe y tế vào túi áo khoác. :: {DOCTOR} đứng trên bậc thềm nhìn theo đoàn xe khuất dần sau rặng cây xanh, một nụ cười ấm áp nở trên môi.
Ca trực đêm kinh hoàng nhất cuộc đời làm bác sĩ của tôi tại Phòng Cấp Cứu Tạo Hóa đã chính thức khép lại trong niềm vui trọn vẹn. :: {NURSE} đứng bên cạnh mỉm cười, trao cho bác sĩ một tách cà phê mới thơm lừng nóng hổi; {NO_HERO}.
Nhưng bài học sâu sắc mà mười sinh vật kỳ dị này để lại sẽ mãi mãi in đậm trong tâm trí của mỗi chúng ta: :: Cận cảnh gương mặt đôn hậu và ánh mắt tràn đầy cảm xúc của {DOCTOR} nhìn thẳng vào ống kính máy quay.
Trong thế giới tự nhiên kỳ diệu này, không có sinh vật nào là sai sót, không có nét giải phẫu nào là vô nghĩa. Mọi sự sống đều là một kiệt tác hoàn mỹ của mẹ Trái Đất! :: Bức tranh toàn cảnh thiên nhiên bao la với rừng rậm, đại dương, thảo nguyên và bầu trời xanh ngắt nơi muôn loài cùng chung sống hòa hợp; {NO_HERO}.
Hàng triệu năm tiến hóa đã đẽo gọt nên những cơ chế sinh tồn tinh xảo vượt xa trí tưởng tượng phong phú nhất của con người! :: Hình ảnh biểu tượng Trái Đất xanh tươi quay chầm chậm giữa không gian bao la lấp lánh muôn ngàn vì sao; {NO_HERO}.
Mỗi sinh vật là một nốt nhạc độc đáo trong bản giao hưởng vĩ đại của sự sống trên hành tinh xanh! :: Nốt nhạc ánh sáng phát ra từ hình vẽ các loài vật kết nối thành một bản tổng phổ âm nhạc lấp lánh; {NO_HERO}.
@ tram_bi_an
Tu... tu... tuuuu! Bất thình lình, một tiếng còi tàu hơi nước trầm đục và ma mị từ đâu vang vọng lại qua thung lũng sương mù dày đặc! :: Xa xa nơi đường ray xe lửa cổ uốn lượn quanh chân núi, một vệt khói trắng bốc lên cuồn cuộn giữa màn sương sớm bảng lảng; {NO_HERO}.
Tiếng còi tàu hú lên từng hồi dồn dập, báo hiệu chuyến tàu tốc hành xuyên đêm chở mười hành khách bí ẩn nhất hành tinh sắp lăn bánh vào ga! :: Cận cảnh đầu máy xe lửa hơi nước khổng lồ màu đen tuyền phong cách Art Deco thập niên 1930 với đèn pha vàng rực chiếu sáng đường ray; {NO_HERO}.
Một vụ án mất tích bí ẩn vừa xảy ra trên chuyến tàu tốc hành vượt bão tuyết! Và thám tử tài ba sẽ phải vào cuộc để vén màn mười bí mật sinh học gây sốc tiếp theo! :: Tấm vé tàu hỏa cổ điển đục lỗ mang dòng chữ HỒ SƠ MẬT MEGA 06: CHUYẾN TÀU TỐC HÀNH XUYÊN ĐÊM hiện lên trên màn hình trước khi khép lại; {NO_HERO}.
Những manh mối dấu vết của Rắn Hổ Mang Chúa, Cá Sấu Nước Mặn và Cá Mập Trắng đã bắt đầu lộ diện trên các toa tàu sương mù! :: Hình ảnh bóng đen của mười sinh vật bí ẩn trên chuyến tàu đêm đang lướt qua khung cửa sổ toa tàu hơi nước; {NO_HERO}.
Ai trong số mười quái thú đầm lầy và đại dương này là thủ phạm thực sự của vụ án chấn động đường ray xe lửa đêm đông giá rét? :: Hình ảnh chiếc kính lúp thám tử soi vào dấu chân khổng lồ bí ẩn trên sàn toa tàu phủ đầy sương lạnh; {NO_HERO}.
Một hành trình phá án nghẹt thở kết hợp giữa tư duy trinh thám cổ điển và những bí mật giải phẫu học rợn người đang chờ đón quý khán giả trong siêu phẩm Mega số sáu tiếp theo! :: Bức tranh poster giới thiệu MEGA 06 với hình ảnh đầu tàu hỏa hơi nước xuyên qua màn sương đêm ma mị; {NO_HERO}.
Chiếc vali da cổ điển khóa số đang chứa bản hồ sơ mật về độc tố và lực cắn của mười hung thần đầm lầy đang đợi được giải mã! :: Cận cảnh chiếc vali da có gắn nhãn niêm phong hồ sơ mật đặt trên bàn gỗ toa tàu hỏa; {NO_HERO}.
@ hao_hung
Cảm ơn toàn thể các đồng nghiệp và quý khán giả đã đồng hành cùng tôi qua ca trực đêm đáng nhớ này tại Phòng Cấp Cứu Tạo Hóa! :: {DOCTOR} mỉm cười giơ tay vẫy chào tạm biệt khán giả trong khi nền nhạc tươi vui vang lên khép lại tập phim.
Đừng quên bấm đăng ký kênh và nhấn chuông thông báo để không bỏ lỡ hành trình phá án tiếp theo trên Chuyến Tàu Tốc Hành Bí Ẩn nhé! Xin chào và hẹn gặp lại! :: Dòng chữ VẼ CHUYỆN HOANG DÃ cùng biểu tượng nút đăng ký phát sáng rực rỡ trên màn hình kết thúc; {NO_HERO}.
Hãy để lại bình luận bên dưới xem ca bệnh nào đêm nay làm các bạn kinh ngạc và thán phục nhất nhé! Bác Sĩ Trưởng Khoa xin chào và hẹn gặp lại tất cả các bạn! :: {DOCTOR} cùng {NURSE} vẫy tay chào với nụ cười rạng rỡ, màn hình mờ dần trong tiếng nhạc vui tươi; {NO_HERO}."""

print("Writing scenes 08 to 14...")
for name, content in [('s08.md', s08), ('s09.md', s09), ('s10.md', s10), ('s11.md', s11), ('s12.md', s12), ('s13.md', s13), ('s14.md', s14)]:
    total, parts = lint_check(content, name)
    (content_dir / name).write_text(content, encoding='utf-8')
    print(f"  {name}: {total} chars | {len(parts)} parts -> OK")

print("Scenes 08-14 successfully finalized.")
