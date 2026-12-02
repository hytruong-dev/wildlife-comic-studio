# gen_scenes_08_to_14.py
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

# S08:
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
@ hao_hung
Vậy tại sao tiến hóa lại ban tặng cho loài lợn này một bộ răng nanh nguy hiểm đến mức độ như thế này? :: {DOCTOR} khoanh tay trước ngực, đặt câu hỏi tu từ nhìn thẳng về phía các bác sĩ nội trú đang lắng nghe say mê.
Câu trả lời nằm ở quy luật chọn lọc giới tính khốc liệt suốt hàng triệu năm qua! :: Cảnh hai chú lợn babirusa đực đứng thẳng bằng hai chân sau giữa rừng nhiệt đới, dùng mõm và nanh gạt nhau trong cuộc chiến giành bạn tình; {NO_HERO}.
Các nghiên cứu thực địa gần đây đã chứng minh: lợn babirusa không hề dùng nanh trên để cắn hay đào bới thức ăn dưới đất! :: Chú lợn dùng mõm dẻo ủi nhẹ lớp lá mục tìm củ rễ cây chứ tuyệt đối không dùng nanh cày xới; {NO_HERO}.
Khi hai con đực giao đấu giành bạn tình, chúng đứng thẳng bằng hai chân sau như hai võ sĩ quyền anh, dùng mõm tì đè và gạt đòn của đối phương! :: Hai chú lợn đứng bằng hai chân sau giằng co quyết liệt giữa bụi cây rậm rạp; {NO_HERO}.
Cặp nanh cong vút trên mặt đóng vai trò như một chiếc khiên chắn bảo vệ đôi mắt và cổ họng của con đực trước những cú cắn hiểm ác của đối thủ! :: Đồ họa chuyển động chậm mô phỏng chiếc nanh trên gạt phăng cú đâm từ nanh dưới của đối thủ bảo vệ vùng mắt nhạy cảm; {NO_HERO}.
Đồng thời, con đực nào sở hữu cặp nanh dài và cong hoàn mỹ nhất sẽ chứng minh cho con cái thấy nó có bộ gen kiên cường và sức sống bền bỉ phi thường! :: Chú {BABIRUSA} đực kiêu hãnh ngẩng cao đầu khoe cặp nanh uốn lượn dưới ánh hoàng hôn rừng nhiệt đới; {NO_HERO}.
Nó giống như chiếc đuôi xòe lộng lẫy của chim công hay cặp sừng đồ sộ của loài hươu đực vậy! :: Hình ảnh so sánh nanh lợn babirusa với chiếc đuôi rực rỡ sắc màu của chim công đực; {NO_HERO}.
@ am_ap
[laughter] May mắn thay cho bệnh nhân của chúng ta hôm nay: chóp nanh vẫn cách xương trán tận hai xăng-ti-mét rưỡi, hoàn toàn an toàn và chưa cần phải mài bớt một mi-li-mét nào! :: {DOCTOR} mỉm cười dùng thước đo y tế kiểm tra khoảng cách, vỗ nhẹ vào bờ vai dày dặn của chú {BABIRUSA}.
Chẩn đoán của Phòng Cấp Cứu Tạo Hóa: Hàm răng kỳ dị nhưng là biểu tượng kiêu hãnh của tình yêu và lòng dũng cảm thảo nguyên nhiệt đới! :: {DOCTOR} đóng dấu ĐẠT CHUẨN lên bệnh án số năm, đưa cho chú lợn một túi quả ngọt tráng miệng.
Tôi chỉ cần vệ sinh sạch sẽ vùng chân răng xuyên qua sống mũi và bôi một lớp thuốc sát trùng nhẹ là anh chàng có thể tự tin đi tìm bạn gái được rồi! :: {DOCTOR} dùng tăm bông thấm thuốc sát trùng màu vàng lau nhẹ chân răng cho chú lợn, chú lợn híp mắt kêu ụt ịt tỏ vẻ hài lòng.
Hồ sơ Khoa Nha Khoa Dị Tật hoàn tất mỹ mãn! Giờ thì nghe kìa, tiếng la hét ngoài sảnh báo hiệu đợt náo loạn thứ hai vừa nổ ra! :: {DOCTOR} cất chiếc panh nha khoa, chạy vội ra hành lang xem chuyện gì đang xảy ra tiếp theo.
"""

# S09:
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
@ tram_bi_an
Gốc nang lông của chiếc gai gắn vào lớp da con nhím vô cùng lỏng lẻo, chỉ cần một va quẹt nhẹ như một cái phẩy tay là chiếc gai tự động rụng ra ngay lập tức. :: Hình vẽ giải phẫu gốc nang lông hình củ hành siêu nhỏ gắn hờ hững vào biểu bì da của chú nhím lông nhọn; {NO_HERO}.
Toàn bộ cơ thể của một con nhím lông nhọn Bắc Mỹ trưởng thành được bao bọc bởi hơn ba mươi ngàn chiếc lông gai sắc nhọn! :: {BOARD} bật sáng con số 30.000 chiếc gai rực rỡ bên cạnh hình ảnh đồ họa chiếc lông nhím; {NO_HERO}.
Mỗi chiếc gai thực chất là một sợi lông biến tính rỗng ruột bên trong, cực kỳ nhẹ nhưng lại cứng cáp phi thường nhờ cấu trúc vách xốp tổ ong. :: Bản vẽ cắt ngang sợi lông nhím hiển thị cấu trúc tổ ong xốp bên trong giúp tăng độ cứng và giảm trọng lượng tối đa; {NO_HERO}.
Và đây là bí mật khủng khiếp nhất khiến các bác sĩ ngoại khoa phải rùng mình kinh hãi: Cấu trúc vi cơ học ở phần chóp nhọn của mỗi chiếc gai! :: Kính hiển vi điện tử phóng đại chóp nhọn của chiếc gai nhím lên hàng nghìn lần, làm lộ ra một cấu trúc cơ học đáng sợ; {NO_HERO}.
Ở phần đầu của mỗi chiếc gai có chứa tới bảy trăm đến tám trăm chiếc vi ngạnh ngược siêu nhỏ xếp tầng tầng lớp lớp như vảy cá mập! :: Hàng trăm chiếc vảy ngạnh ngược sắc lẹm nhô ra hướng về phía sau như những chiếc lưỡi câu mini đan kết dày đặc; {NO_HERO}.
Những chiếc vi ngạnh này nhỏ đến mức mắt thường không thể nhìn thấy, nhưng chúng sắc bén vô song và cực kỳ dẻo dai! :: Kính hiển vi điện tử quét màu hiển thị các lưỡi ngạnh ngược bằng chất sừng keratin cứng cáp như mũi kim thép; {NO_HERO}.
@ don_dap
Nghiên cứu của tiến sĩ Cho công bố trên tạp chí Viện Hàn Lâm Khoa Học Hoa Kỳ PNAS đã đo đạc chính xác lực tác động cơ học này: :: {DOCTOR} giơ bản đồ thị lực kéo và lực đâm của lông nhím lên trước mặt toàn thể y bác sĩ.
Khi đâm vào da thịt, các vi ngạnh ngược này nằm ép sát xuôi chiều vào thân gai, giúp giảm tới năm mươi tư phần trăm lực đâm so với kim tiêm y tế thông thường! :: Mũi tên đồ họa màu xanh mô phỏng chiếc gai xuyên ngọt ngào qua lớp da với lực cản cực thấp; {NO_HERO}.
Nhờ đó, chiếc gai có thể xuyên ngọt lịm qua lớp da thịt dày cộp của kẻ thù chỉ bằng một cú quẫy đuôi nhẹ nhàng! :: Hình ảnh chiếc gai nhọn đâm xuyên qua lớp lông dày của một chú sói rừng đang cố tấn công con nhím; {NO_HERO}.
Nhưng một khi đã cắm sâu vào trong cơ thịt, các vi ngạnh này lập tức hút ẩm từ dịch mô cơ thể rồi xòe bung ra như những chiếc mỏ neo mini! :: Khi có lực kéo ngược ra ngoài, hàng trăm chiếc vảy ngạnh lập tức móc chặt vào các sợi cơ thịt xung quanh; {NO_HERO}.
Lực cần thiết để rút chiếc gai ra tăng vọt lên gấp ba lần so với lực đâm vào, gây đau đớn dữ dội và xé rách các mô xung quanh nếu cố giật mạnh bằng tay! :: Đồ thị lực kéo nhảy vọt lên đỉnh đỏ rực, mô phỏng cảm giác đau đớn khi cố tình giật chiếc gai ra bằng tay không; {NO_HERO}.
@ hao_hung
Thậm chí, nếu không được gắp ra đúng kỹ thuật ngoại khoa, sự co bóp tự nhiên của các thớ cơ sẽ khiến chiếc gai tự động di chuyển sâu hơn vào trong cơ thể mỗi ngày vài mi-li-mét! :: Sơ đồ y học minh họa chiếc gai nhím tự trườn sâu vào mô mỡ theo nhịp co bóp của cơ bắp; {NO_HERO}.
Đã từng có những con gấu hay báo sư tử bị gai nhím cắm vào mõm, chiếc gai tự trườn xuyên qua má, đâm vào mạch máu lớn hoặc mắt gây tử vong thương tâm! :: Bản vẽ hộp sọ của loài dã thú săn mồi với những chiếc gai nhím đâm sâu vào các hốc mô mềm; {NO_HERO}.
Nên cô y tá hãy ngồi yên trên ghế để tôi dùng kìm kẹp y tế chuyên dụng xoay nhẹ góc bốn mươi lăm độ rồi rút dứt khoát theo trục thẳng đứng nhé! :: {DOCTOR} quỳ một chân xuống, thao tác khéo léo dùng kìm kẹp từng chiếc gai cắm trên đế dép và gấu quần của y tá gắp ra an toàn.
Tách! Chiếc gai cuối cùng đã được đưa vào khay nhôm vô trùng. Sảnh phòng chờ của Phòng Cấp Cứu Tạo Hóa thở phào nhẹ nhõm như vừa vượt qua một bãi mìn sinh học! [laughter] :: {NURSE} xoa xoa gấu quần thở phào, các bệnh nhân xung quanh vỗ tay hoan hô tài nghệ của Bác Sĩ Trưởng Khoa.
@ am_ap
Được rồi anh bạn nhím béo tròn, mời anh vào phòng khám Khoa Da Liễu ngay để kiểm tra xem lớp kháng sinh tự nhiên trên lưng anh còn đủ dùng không nhé! :: {DOCTOR} dùng một chiếc chổi y tế gom các sợi gai rụng trên sàn, vỗ nhẹ vào chiếc mõm tròn của chú {PORCUPINE} đang chớp mắt ngây thơ.
Tôi yêu cầu chú nhím phải đi theo đường kẻ vạch cách ly màu vàng để không làm rụng gai thêm một lần nào nữa! :: Chú {PORCUPINE} ngoan ngoãn đi theo vạch sơn vàng trên sàn nhà, hai mắt chớp chớp vẻ hối lỗi ngộ nghĩnh; {NO_HERO}.
Ca trực đêm vẫn còn hai chuyên khoa hóc búa nhất đang chờ đón: Khoa Tuần Hoàn Áp Suất Cao và Khoa Rối Loạn Hành Vi! Toàn đội tiếp tục chiến đấu nào! :: {DOCTOR} cất chiếc kìm vào túi áo, hướng thẳng bước chân về phía phòng khám tuần hoàn áp lực cao ở cuối hành lang.
"""

# S10:
s10 = """# scene10 | TUẦN HOÀN CAO ÁP | BỆNH NHÂN HƯƠU CAO CỔ | Khoa Tuần Hoàn: Huyết áp ba trăm mi-li-mét | TIM MƯỜI MỘT CÂN VÀ MẠNG LƯỚI VAN | mood=don_dap
@ don_dap
Cửa phòng khám Khoa Tuần Hoàn Áp Suất Cao bật mở, và toàn bộ hội đồng y khoa phải ngửa cổ lên tới góc chín mươi độ mới nhìn thấy mặt bệnh nhân! :: Căn phòng khám có trần nhà cao vút, {GIRAFFE} đang đứng thẳng tắp, chiếc cổ dài chạm sát trần nhà, mắt to tròn hiền từ nhìn xuống {DOCTOR} đang đứng bên cạnh chiếc máy đo huyết áp cỡ đại.
Đó là quý cô Hươu Cao Cổ kiều diễm đến từ thảo nguyên savanna châu Phi bao la bát ngát! :: Toàn cảnh chú {GIRAFFE} với bộ lông đốm hoa văn nâu vàng sang trọng, đôi chân dài miên man như những cây cột chống đỡ cả tòa nhà; {NO_HERO}.
Với chiều cao tổng thể lên tới năm mét rưỡi, bệnh nhân này sở hữu chiếc cổ dài hơn hai mét thẳng đứng như một ngọn tháp canh! :: Chiếc cổ hươu cao cổ vươn thẳng tắp lên sát dàn đèn trần nhà, các đốt sống cổ to lớn xếp chồng lên nhau hoàn mỹ; {NO_HERO}.
Chiếc cổ dài kỳ vĩ đó đặt ra một bài toán thủy tĩnh học làm đau đầu toàn bộ các kỹ sư cơ học chất lưu và bác sĩ tim mạch trên toàn thế giới! :: Sơ đồ cơ học thủy lực minh họa cột chất lỏng cao hai mét cần một áp suất cực lớn ở đáy cột để đẩy máu lên đỉnh cao; {NO_HERO}.
Để thắng được trọng lực của Trái Đất và bơm được dòng máu đỏ tươi lên tới bộ não nằm cách xa hai mét ở phía trên, :: Đồ họa mũi tên lực trọng trường màu đen kéo dòng máu xuống đáy cơ thể đối nghịch với mũi tên áp suất màu đỏ đẩy lên đỉnh đầu; {NO_HERO}.
trái tim của loài động vật này bắt buộc phải hoạt động như một chiếc máy bơm cao áp công nghiệp cực kỳ mạnh mẽ! :: {DOCTOR} quấn một dải băng đo huyết áp khổng lồ màu đỏ quanh cẳng chân trước của chú hươu, bắt đầu bóp bóng bơm khí liên hồi.
Bảy đốt sống cổ kéo dài của nó được gia cố bằng một hệ thống dây chằng gáy cực kỳ dẻo dai giúp nâng đỡ khối đầu nặng nề! :: Bản vẽ giải phẫu hệ thống dây chằng gáy đàn hồi màu vàng bám dọc theo các gai sau của đốt sống cổ hươu; {NO_HERO}.
@ tram_bi_an
Tôi quấn dải băng đo huyết áp cỡ đại quanh cẳng chân trước của bệnh nhân rồi bắt đầu bơm căng khí. :: Cận cảnh bàn tay của {DOCTOR} bóp quả bóng cao su bơm khí vào dải băng đo huyết áp quấn quanh cẳng chân hươu; {NO_HERO}.
Đồng hồ đo huyết áp thủy ngân bắt đầu nhảy số vù vù như đồng hồ đo áp suất nồi hơi tàu thủy: :: Cột thủy ngân trong ống thủy tinh dâng cao vù vù qua các vạch chia độ màu đen; {NO_HERO}.
Một trăm năm mươi... hai trăm... hai trăm năm mươi... và kim dừng lại ở mốc ba trăm mi-li-mét thủy ngân! :: Cận cảnh cột thủy ngân của máy đo huyết áp dâng cao chót vót chạm mốc 300 mmHg, kim chỉ số rung bần bật; {NO_HERO}.
@cast co_tro_ly
Bác sĩ trưởng khoa ơi huyết áp của cô này lên tới ba trăm mi-li-mét thủy ngân! Cao gấp đôi người bình thường rồi! :: {NURSE} nhìn con số trên đồng hồ huyết áp mà mắt tròn mắt dẹt, tay run rẩy với lấy lọ thuốc hạ huyết áp trên khay.
Mạch máu não sắp nổ tung vì vỡ phình mạch mất thôi! Em chuẩn bị sẵn thuốc hạ áp khẩn cấp để tiêm tĩnh mạch ngay bây giờ nhé bác sĩ ơi! :: {NURSE} cầm ống tiêm thuốc hạ áp giơ lên ngực, vẻ mặt hoảng hốt tột độ như sắp xảy ra tai biến mạch máu não; {NO_HERO}.
@ hao_hung
Dừng tay lại ngay cô y tá! Tuyệt đối không được tiêm một giọt thuốc hạ áp nào vào cơ thể cô ấy! :: {DOCTOR} xua tay ngăn cản dứt khoát, mỉm cười giải thích bí ẩn sinh lý học vĩ đại nhất của loài động vật cao nhất Trái Đất.
Nếu cô hạ huyết áp của cô ấy xuống mức tròn trăm như người bình thường, dòng máu sẽ không thể vượt qua nổi chiếc cổ hai mét! :: Hình ảnh mô phỏng dòng máu bị tụt áp suất không thể leo lên tới não, làm bộ não trên đỉnh đầu bị thiếu máu cục bộ; {NO_HERO}.
Bộ não trên đỉnh đầu kia sẽ chết ngạt vì thiếu oxy trong vòng chưa đầy ba giây đồng hồ và con vật sẽ ngã gục ngay lập tức! [laughter] :: Hình ảnh biếm họa chú hươu cao cổ bị tụt huyết áp hoa mắt chóng mặt ngã kềnh ra đất; {NO_HERO}.
Huyết áp tâm thu dao động từ hai trăm tám mươi đến ba trăm mi-li-mét thủy ngân là mức huyết áp hoàn toàn bình thường và bắt buộc phải có đối với hươu cao cổ! :: {BOARD} hiển thị con số 280-300 mmHg phát sáng đỏ rực bên cạnh hình vẽ trái tim khổng lồ đang co bóp mạnh mẽ; {NO_HERO}.
Động cơ thúc đẩy cỗ máy cao áp này là một trái tim phi thường nặng tới mười một ki-lô-gam với bề dày tâm thất trái lên tới bảy đến tám xăng-ti-mét! :: Bức vẽ giải phẫu quả tim khổng lồ của hươu cao cổ với các thớ cơ tim dày cộp đỏ sẫm có sức co bóp phi thường; {NO_HERO}.
Thành cơ tim dày gấp đôi tim con người, mỗi nhịp đập tống đi một lượng máu với áp lực kinh hoàng đủ để đưa dòng máu vọt lên đỉnh đầu cao ngất ngưởng! :: Đồ họa y tế mô phỏng dòng máu đỏ tươi chảy cuồn cuộn ngược chiều trọng lực dọc theo động mạch cổ tiến thẳng lên não bộ; {NO_HERO}.
Thể tích tống máu mỗi nhát bóp lên tới vài lít máu, tạo nên một lưu lượng tuần hoàn ổn định nuôi dưỡng toàn bộ cơ thể khổng lồ! :: Sơ đồ thể tích tâm thu của tim hươu cao cổ so sánh với tim người và tim bò; {NO_HERO}.
@ don_dap
Nhưng một câu hỏi hóc búa được đặt ra: Với áp suất máu cao khủng khiếp như vậy ở đáy cơ thể, tại sao máu không bị ứ đọng và làm vỡ tung các mạch máu ở cẳng chân? :: {DOCTOR} cúi xuống dùng tay ấn nhẹ vào vùng da cẳng chân của hươu cao cổ để kiểm tra độ phù nề.
Nếu là con người với huyết áp ba trăm, hai bàn chân sẽ bị phù nề dữ dội và các mao mạch da sẽ vỡ nát ngay tức khắc! :: Hình ảnh so sánh chân người bị phù nề tĩnh mạch với cẳng chân thon gọn săn chắc của hươu cao cổ; {NO_HERO}.
Nghiên cứu của giáo sư Hargens công bố trên tạp chí Nature đã vén màn bí mật: :: Bản chụp vi cấu trúc da cẳng chân hươu cao cổ dưới kính hiển vi điện tử quét độ phân giải cao; {NO_HERO}.
Cẳng chân của hươu cao cổ được bao bọc bởi một lớp da và bao cân cơ cực kỳ dày và dai đặc biệt, có độ đàn hồi vô cùng hoàn hảo! :: Kính hiển vi mô học phóng to các sợi collagen đan kết chéo dày đặc trong lớp da cẳng chân hươu cao cổ tạo thành cấu trúc siêu đàn hồi; {NO_HERO}.
Lớp da này bó chặt cẳng chân giống hệt như một chiếc tất nén y tế chống giãn tĩnh mạch mà các phi hành gia vũ trụ sử dụng để chống tụ máu khi chịu gia tốc cao! :: Hình ảnh so sánh lớp da cẳng chân hươu với bộ đồ bay chống trọng lực của phi công chiến đấu phản lực; {NO_HERO}.
Áp lực từ bên ngoài ép chặt vào các mô kẽ, ngăn hoàn toàn hiện tượng thoát dịch phù nề và giữ cho máu lưu thông trơn tru trở lại tim! :: Sơ đồ áp lực thủy tĩnh cân bằng hoàn hảo giữa áp lực trong lòng mạch và lực ép từ bao cân cơ bên ngoài; {NO_HERO}.
@ tram_bi_an
Và điều kỳ diệu nhất trong toàn bộ hệ tuần hoàn của hươu cao cổ vẫn còn nằm ở phía trước: :: {DOCTOR} bước tới mô hình hộp sọ hươu cao cổ trên bàn khám, chỉ tay vào vùng đáy sọ bên dưới não bộ.
Chuyện gì sẽ xảy ra khi hươu cao cổ cúi gập chiếc cổ dài hai mét xuống ngang mặt đất để uống nước? :: Cảnh {GIRAFFE} dang rộng hai chân trước, từ từ cúi gập chiếc cổ dài hai mét xuống ngang mặt nước hồ; {NO_HERO}.
Khi đầu hạ thấp hai mét so với tim, trọng lực của cột máu sẽ dồn toàn bộ áp lực máu khổng lồ lao thẳng vào hộp sọ não! :: Đồ họa mô phỏng cột áp lực máu khổng lồ lao vun vút xuống đáy cổ đe dọa làm nổ tung các mạch máu não nhỏ bé; {NO_HERO}.
Áp lực dồn nén đó thừa sức làm nổ tung toàn bộ các mao mạch não mỏng manh và gây đột quỵ xuất huyết não tử vong ngay tức khắc! :: Mô phỏng mạch máu não bị phình to nguy hiểm nếu không có cơ chế bảo vệ giảm chấn đặc biệt; {NO_HERO}.
Nhưng tạo hóa đã trang bị một hệ thống giảm áp thủy lực tuyệt mỹ ngay tại gốc não: Mạng Lưới Mạch Máu Kỳ Diệu mang tên Rete Mirabile! :: Sơ đồ giải phẫu hiển vi hiển thị mạng lưới hàng nghìn mạch máu nhỏ li ti uốn lượn như mạng nhện nằm ngay bên dưới đáy hộp sọ; {NO_HERO}.
Mạng lưới Rete Mirabile này là một cụm hàng nghìn mạch máu nhỏ li ti đàn hồi đan xen chằng chịt như một miếng bọt biển sinh học. :: Dòng máu áp lực cao đi vào mạng lưới Rete Mirabile lập tức bị chia nhỏ và giảm tốc độ dòng chảy êm dịu như dòng suối nhỏ; {NO_HERO}.
Khi hươu cúi đầu, mạng lưới này giãn nở hấp thu toàn bộ áp lực thừa, biến dòng lũ cao áp thành dòng suối êm dịu tưới mát bộ não! :: Các mạch máu nhỏ trong mạng lưới phình nhẹ để hấp thu xung lực áp suất, bảo vệ an toàn tuyệt đối cho nhu mô não; {NO_HERO}.
Đồng thời, hàng loạt van một chiều dọc theo tĩnh mạch cổ lập tức đóng chặt lại, ngăn dòng máu đen chảy ngược về não gây phù não cấp tính! :: Các van lá một chiều trong lòng tĩnh mạch cổ khép kín lại tạo thành các chốt chặn áp suất vững chắc; {NO_HERO}.
@ am_ap
Nhờ cỗ máy tuần hoàn kỳ diệu này, hươu cao cổ có thể thoải mái cúi đầu uống nước rồi ngẩng phắt dậy chạy trốn sư tử mà không hề bị choáng váng hay hoa mắt một giây nào! :: {GIRAFFE} ngẩng cao đầu lên trần nhà, chớp chớp hàng mi dài xinh đẹp nhìn {DOCTOR} vẻ đầy biết ơn.
Chẩn đoán của Phòng Cấp Cứu Tạo Hóa: Trái tim và hệ thống mạch máu của bệnh nhân đạt đỉnh cao kỹ thuật cơ học thủy lực tối tân nhất hành tinh! :: {DOCTOR} xé tờ bệnh án đóng dấu ĐẠT LOẠI ƯU, vui vẻ vỗ nhẹ vào chân chú hươu cao cổ.
Ca khám số bảy hoàn thành vẻ vang! Giờ thì mời hai bệnh nhân cuối cùng của ca trực đêm bước vào Khoa Da Liễu và Khoa Rối Loạn Hành Vi! Ánh bình minh sắp ló dạng rồi! :: {DOCTOR} tháo dải băng đo huyết áp, bước nhanh sang phòng khám da liễu bên cạnh.
"""

# S11:
s11 = """# scene11 | KHOA DA LIỄU | BỆNH NHÂN NHÍM LÔNG NHỌN | Khoa Dị Hóa Sinh: Kháng sinh tự nhiên trên gai | VI NGẠNH NGƯỢC VÀ LỚP MỠ TỰ CHỮA | mood=hao_hung
@ hao_hung
Bệnh nhân số tám, mời bước vào phòng khám Khoa Da Liễu và Dị Hóa Sinh! Chú Nhím Lông Nhọn béo tròn đang chầm chậm bước vào với mùi tinh dầu thông ngào ngạt! :: {PORCUPINE} lặc lè bước vào phòng khám da liễu có kệ tủ chứa đầy các lọ cồn sát trùng và ống nghiệm hóa học, {DOCTOR} đang cầm một chiếc kính lúp soi nổi.
Tôi nhìn chú nhím đang ngơ ngác ngồi giữa phòng khám mà vừa thương vừa buồn cười trước sự vụng về của loài động vật này. :: {PORCUPINE} ngồi bệt xuống đất, ngửa mặt lên nhìn trần nhà rồi gãi đầu bằng chiếc chân sau ngắn cũn cỡn; {NO_HERO}.
Các đồng nghiệp có biết một nghịch lý trớ trêu nhất trong đời sống của loài nhím lông nhọn Bắc Mỹ là gì không? :: {DOCTOR} mỉm cười đặt câu hỏi, đưa tay chỉ vào bộ lông gai dựng đứng lởm chởm trên lưng bệnh nhân.
Trong khi cả khu rừng và cả phòng cấp cứu ai cũng khiếp sợ ba mươi ngàn chiếc gai sắc nhọn trên lưng nó, thì bản thân con nhím lại là... kẻ ngã cây nhiều nhất trong vương quốc động vật! [laughter] :: Cảnh một chú nhím đang bám vào cành cây thông cao mười mét gặm vỏ cây, bỗng nhiên cành cây gãy đánh rắc một cái; {NO_HERO}.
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
@ don_dap
Công trình nghiên cứu kinh điển của giáo sư Uldis Roze về loài nhím Bắc Mỹ đã làm sáng tỏ một cơ chế dược lý phi thường: :: Bảng phân tích sắc ký chất béo hiển thị các đỉnh phổ phân tử của các axit béo tự do mạch tự nhiên; {NO_HERO}.
Toàn bộ bề mặt ngoài của ba mươi ngàn chiếc lông gai nhím được bao phủ bởi một lớp màng chất béo mỏng chứa đầy các axit béo tự do có tính kháng sinh cực mạnh! :: Kính hiển vi quang học soi lớp màng mỡ mỏng màu vàng óng ánh bao bọc quanh thân sợi gai nhím; {NO_HERO}.
Các axit béo này bao gồm axit butyric, axit hexanoic và nhiều hợp chất lipid tự nhiên có khả năng diệt khuẩn phổ rộng. :: Mô hình phân tử hóa học của các chuỗi axit béo tự do phát sáng lấp lánh bao bọc quanh cấu trúc chitin của sợi lông; {NO_HERO}.
Chúng có khả năng tiêu diệt và ức chế sự phát triển của hầu hết các loài vi khuẩn Gram dương, đặc biệt là vi khuẩn tụ cầu vàng Staphylococcus aureus cực kỳ nguy hiểm! :: Đồ họa vi sinh vật hiển thị các tế bào vi khuẩn tụ cầu vàng bị lớp axit béo trên gai nhím phá hủy màng tế bào vỡ vụn; {NO_HERO}.
Đây thực chất là một lớp kem bôi kháng sinh tự nhiên mà tạo hóa đã hào phóng bôi sẵn lên từng chiếc mũi kim tiêm trên lưng con nhím! :: Hình ảnh minh họa sợi gai nhím được nhúng vào một lớp sáp kháng khuẩn tự nhiên trước khi mọc ra ngoài lớp da; {NO_HERO}.
Mỗi khi con nhím trượt chân ngã cây và tự đâm trúng gai của chính mình, lớp kháng sinh này sẽ lập tức khử trùng vết thương ngay tại chỗ! :: Vết đâm trên da nhím không hề bị sưng tấy mưng mủ, các tế bào biểu bì mau chóng phục hồi và lành lặn thần tốc; {NO_HERO}.
Nó hoạt động như một hệ thống an toàn tự động, đảm bảo rằng nếu vũ khí tự vệ phản chủ thì chủ nhân của nó vẫn hoàn toàn bình an vô sự! :: {PORCUPINE} thản nhiên rũ lông một cái đánh xào xạc, không hề tỏ ra đau đớn hay khó chịu trước vết gai cũ; {NO_HERO}.
@ hao_hung
Chưa hết đâu nhé! Lớp mỡ kháng sinh này còn phát tán một mùi hương hăng nồng đặc trưng vào không khí mỗi khi nhím dựng đứng các sợi gai lên cảnh cáo kẻ thù! :: Luồng phân tử mùi hương màu tím nhạt tỏa ra từ các sợi gai dựng đứng cảnh báo các loài thú ăn thịt xung quanh; {NO_HERO}.
Đó là lời nhắn nhủ rõ ràng của tự nhiên gửi tới các loài săn mồi: Tránh xa ra! Ở đây có ba mươi ngàn mũi kim tiêm tẩm thuốc tê và kháng sinh sẵn sàng phục vụ các bạn đấy! [laughter] :: {DOCTOR} nháy mắt mỉm cười nhìn chú {PORCUPINE} đang tò mò ngửi chiếc ống nghe trên bàn khám.
Tôi đã lấy mẫu chất béo trên lưng bệnh nhân để nuôi cấy vi sinh vật trong đĩa thạch thí nghiệm suốt hai mươi tư giờ qua. :: {DOCTOR} giơ chiếc đĩa petri thí nghiệm trong suốt lên dưới ánh đèn soi kiểm tra độ tinh sạch của mẫu cấy.
Và kết quả thu được hoàn toàn vô trùng tròn trăm phần trăm! Không có một khóm vi khuẩn gây hại nào có thể sống sót trên bộ lông gai này! :: Đĩa thạch trong veo không hề có một vết vẩn đục hay khuẩn lạc nào phát triển chứng minh hoạt tính kháng sinh tuyệt hảo; {NO_HERO}.
Lớp sáp kháng sinh này thậm chí còn không bị rửa trôi bởi nước mưa hay băng tuyết suốt cả mùa đông lạnh giá! :: Giọt nước mưa trượt tròn lăn khỏi bề mặt sợi gai nhím mà không làm phai mờ lớp màng kháng sinh bao phủ; {NO_HERO}.
@ am_ap
Chẩn đoán Khoa Da Liễu của Phòng Cấp Cứu Tạo Hóa: Bệnh nhân sở hữu nhà máy sản xuất thuốc mỡ kháng sinh xịn nhất thế giới động vật! :: {DOCTOR} gật đầu hài lòng, xoa nhẹ cái mũi ươn ướt của chú nhím và ký tên vào hồ sơ bệnh án số tám.
Cho phép xuất viện! Nhưng dặn bệnh nhân lần sau leo trèo hái quả thì nhớ thắt dây an toàn cẩn thận nhé, ngã hoài làm bệnh viện tốn bông băng lắm đấy! [laughter] :: {DOCTOR} trao chiếc túi đựng vài củ cà rốt tươi ngon cho chú nhím làm quà xuất viện, chú nhím ôm chặt củ cà rốt mừng rỡ lon ton bước ra ngoài.
Giờ thì chuyển ngay sang phòng khám cuối cùng: Khoa Tâm Thần và Rối Loạn Hành Vi! Bệnh nhân số chín đang đứng như tượng đá ngoài hành lang! :: {DOCTOR} cởi chiếc áo găng tay da liễu, bước thẳng về phía cửa phòng khám tâm thần nơi chú cò mỏ giày đang đợi.
"""

# S12:
s12 = """# scene12 | TÂM THẦN HỌC | BỆNH NHÂN CÒ MỎ GIÀY | Khoa Rối Loạn Hành Vi: Tượng đá biết xả súng | TIẾNG GÕ MỎ MỘT TRĂM MƯỜI LĂM ĐB | mood=tram_bi_an
@ tram_bi_an
Bốn giờ ba mươi phút sáng. Căn phòng khám Khoa Tâm Thần và Rối Loạn Hành Vi chìm trong bầu không khí yên ắng đến rợn người. :: Căn phòng khám có ánh sáng mờ ảo, {SHOEBILL} đứng sừng sững giữa phòng như một bức tượng điêu khắc bằng đá hoa cương xám, {DOCTOR} ngồi đối diện trên chiếc ghế xoay.
Bên ngoài cửa sổ, những cơn gió lạnh rít nhẹ qua khe kính, chỉ có tiếng kim đồng hồ tíc tắc gõ nhịp chậm rãi giữa căn phòng tĩnh mịch. :: Chiếc đồng hồ treo tường tròn xoe bằng đồng thau nhảy từng giây một, bóng kim đồng hồ in dài trên bức tường xám; {NO_HERO}.
Bệnh nhân số chín: Cò Mỏ Giày, sinh vật thời tiền sử còn sót lại giữa những đầm lầy hoang sơ miền Trung châu Phi xa xôi. :: Toàn cảnh chú {SHOEBILL} cao một mét hai, sải cánh dài hơn hai mét rưỡi, bộ lông màu xám tro cổ kính như một con khủng long bay bước ra từ kỷ Phấn Trắng; {NO_HERO}.
Từ lúc nhập viện lúc mười hai giờ đêm cho tới tận thời điểm này, bệnh nhân này không hề nhấc chân lên một lần nào! :: Cận cảnh đôi chân dài khẳng khiu với những chiếc ngón chân xòe rộng bám chặt xuống sàn gạch men không hề lay chuyển một mi-li-mét; {NO_HERO}.
Hai mắt màu vàng nhạt nhìn trừng trừng vào một điểm vô định trên tường, mi mắt hoàn toàn không chớp, nhịp thở chậm đến mức mắt thường không thể nhận biết được! :: Cận cảnh đôi mắt lạnh lùng không chút cảm xúc của cò mỏ giày, chiếc mỏ guốc khổng lồ dài hai mươi tư xăng-ti-mét chúc xuống đầy uy nghi; {NO_HERO}.
Chiếc mỏ guốc khổng lồ chúc xuống góc bốn mươi lăm độ, toát ra một vẻ mặt nghiêm nghị và đăm chiêu như một triết gia cổ đại đang trầm tư mặc tưởng. :: Gương mặt vuông vức bằng chất sừng cứng ngắc của chú cò mỏ giày, đầu có một túm lông tơ dựng ngược ngộ nghĩnh; {NO_HERO}.
@cast co_tro_ly
Bác sĩ trưởng khoa ơi em mang hồ sơ vào mà hai hàm răng em va vào nhau lập cập! :: {NURSE} rón rén bước vào phòng, tay ôm tập hồ sơ nép sát vào lưng bác sĩ thì thầm lo sợ.
Có phải con chim khổng lồ này bị trầm cảm phân liệt giai đoạn cuối hay bị đông cứng cơ thể kiểu mèo liệt cứng không bác sĩ? :: {NURSE} ngước nhìn đôi mắt màu vàng nhạt bất động của con chim, hai tay xoa xoa bắp tay vì ớn lạnh; {NO_HERO}.
Nó cứ nhìn em trừng trừng từ nửa đêm đến giờ, em cảm giác như linh hồn mình sắp bị chiếc mỏ kia nuốt chửng mất rồi bác sĩ ơi! :: {NURSE} run rẩy giơ chiếc đèn soi phản xạ đồng tử ra trước mắt con chim nhưng đồng tử của nó không hề co giãn; {NO_HERO}.
@ don_dap
Không hề có chứng liệt cứng hay trầm cảm nào ở đây cả cô y tá thân mến! :: {DOCTOR} đứng dậy bước chậm rãi quanh chú chim, quan sát kỹ từng đường nét giải phẫu trên chiếc đầu to lớn khác thường.
Đây chính là trạng thái thiền định săn mồi đỉnh cao của kẻ phục kích kiên nhẫn nhất thế giới tự nhiên hoang dã! :: Sơ đồ thần kinh trung ương của cò mỏ giày hiển thị các vùng kiểm soát phản xạ ức chế vận động hoạt động ở mức tối ưu; {NO_HERO}.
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
Đồng hồ điểm đúng năm giờ sáng! Đã đến lúc toàn thể y bác sĩ tập hợp tại hội trường lớn cho buổi giao ban kịch tính nhất lịch sử! :: {DOCTOR} tháo ống nghe, cùng y tá sải bước về phía hội trường trung tâm của bệnh viện.
"""

# S13:
s13 = """# scene13 | GIAO BAN BÌNH MINH | HỘI CHẨN TOÀN VIỆN | Buổi Giao Ban Plot Twist: Đỉnh cao tiến hóa | LỖI THIẾT KẾ HAY TUYỆT TÁC TỰ NHIÊN | mood=nghiem_trang_gia
@ nghiem_trang_gia
Năm giờ sáng. Những tia nắng bình minh đầu tiên của ngày mới bắt đầu chiếu xuyên qua khung cửa kính lớn của Hội Trường Giao Ban Toàn Viện. :: Ánh nắng ban mai màu vàng cam rực rỡ tràn ngập hội trường bệnh viện, các dãy ghế gỗ chật kín các bác sĩ, y tá và chuyên gia sinh học mặc áo blouse trắng.
Không khí trong hội trường trang nghiêm và tĩnh lặng tuyệt đối, chỉ có tiếng xào xạc của những tập tài liệu chuyên môn đang được lật giở. :: Toàn cảnh hội trường lớn với bục phát biểu bằng gỗ sồi ở giữa, hai bên là các dãy bàn họp của các giáo sư và tiến sĩ y khoa đầu ngành; {NO_HERO}.
Trên bục trung tâm, mười tập hồ sơ bệnh án dày cộp được xếp ngay ngắn thành hàng trước mặt tôi. :: {DOCTOR} đứng trên bục giảng gỗ cổ điển, hai tay chống xuống mặt bàn, ánh mắt sắc sảo nhìn bao quát toàn bộ hội trường đang im phăng phắc.
Phía sau lưng tôi, bảng điện tử khổng lồ đang chiếu sáng hình ảnh chân dung của toàn bộ mười bệnh nhân quái kiệt vừa trải qua ca trực đêm sinh tử! :: {BOARD} sáng rực rỡ với mười bức chân dung sống động: Khỉ Đột, Nhện Lặn, Cá Thòi Lòi, Ong Ngọc, Cá Mặt Trăng, Vẹt Kakapo, Lợn Babirusa, Hươu Cao Cổ, Nhím Lông Nhọn và Cò Mỏ Giày.
Kính thưa toàn thể hội đồng y khoa và các đồng nghiệp thân mến! :: {DOCTOR} hắng giọng, chỉnh lại chiếc micro cổ ngỗng trên bục giảng, giọng nói ấm áp và đầy uy lực vang vọng khắp hội trường.
Suốt năm tiếng đồng hồ bão táp vừa qua, Phòng Cấp Cứu Tạo Hóa đã tiếp nhận mười ca bệnh được người đời coi là những lỗi thiết kế ngớ ngẩn nhất của tự nhiên! :: {DOCTOR} chỉ tay lần lượt vào từng bức chân dung trên bảng chiếu.
@ bi_hai
[sigh] Hãy nghe những lời chê bai và định kiến sai lầm mà dư luận xã hội từng gán cho mười sinh vật này mà xem: :: {DOCTOR} lật giở một tập tài liệu có in các dòng chữ mỉa mai và các định kiến sai lệch trong dư luận.
Người ta cười nhạo một con chim vẹt nặng bốn cân không biết bay, mỗi lần xuống đất thì nhảy dù úp bụng ngã lăn quay trên thảm cỏ! :: Hình ảnh biếm họa chú vẹt kakapo béo tròn rơi tự do cắm đầu xuống đất trong tiếng cười nhạo; {NO_HERO}.
Người ta chê bai một con cá khổng lồ hai tấn không có đuôi cá bơi lờ đờ giả chết trên mặt biển, để cho hàng đàn ký sinh trùng bu kín người! :: Hình ảnh chú cá mặt trăng dẹt mỏng trôi nổi vô định như một chiếc đĩa vỡ trên đại dương; {NO_HERO}.
Người ta chế giễu một con lợn rừng mọc răng nanh đâm ngược vào trán tự sát, một con cá bỏ bơi dưới nước đòi đi bộ trên cạn, và một con khỉ đột cơ bắp lực sĩ nhưng bụng chứa toàn khí gas! :: Hình vẽ minh họa hài hước các dị tật giải phẫu của lợn babirusa, cá thòi lòi và khỉ đột; {NO_HERO}.
Nhiều cuốn sách trước đây thậm chí còn gọi chúng là những nhánh cụt của tiến hóa, những sản phẩm lỗi hỏng của tự nhiên đang chờ ngày tuyệt chủng! :: Tấm áp phích cũ in chữ LỖI TIẾN HÓA bị gạch chéo bằng một dấu hỏi chấm đỏ rực trên màn hình máy chiếu; {NO_HERO}.
@ don_dap
Liệu những nhận định đó có đúng sự thật khoa học hay không? :: {DOCTOR} gõ mạnh chiếc bút bi xuống mặt bục giảng, giọng nói đanh thép vang vọng khắp hội trường lớn.
Câu trả lời của tôi, với tư cách là Bác Sĩ Trưởng Khoa của Phòng Cấp Cứu Tạo Hóa, là: HOÀN TOÀN KHÔNG! [surprise-wa] :: Cận cảnh {DOCTOR} lắc đầu dứt khoát, ánh mắt rực sáng niềm tự hào và thán phục vô bờ bến đối với thiên nhiên diệu kỳ.
Đây tuyệt đối không phải là những lỗi thiết kế ngớ ngẩn hay sự vụng về của tạo hóa! :: Toàn bộ các bác sĩ nội trú dưới hội trường đồng loạt ngẩng đầu lên chăm chú lắng nghe, tiếng xì xào bàn tán im bặt; {NO_HERO}.
Mà ngược lại, đây chính là mười tuyệt tác thích nghi sinh tồn đỉnh cao nhất, vượt xa mọi quy chuẩn cơ học cứng nhắc của loài người! :: {DOCTOR} giơ cao tập hồ sơ bệnh án, ánh mắt bừng sáng niềm tin khoa học mãnh liệt.
@ hao_hung
Hãy nhìn vào bản đồ thời gian tiến hóa hàng trăm triệu năm qua các đại kỷ địa chất mà xem! :: Màn hình máy chiếu bật sáng sơ đồ cây phả hệ sinh học từ kỷ Cambri đến hiện đại với hàng triệu nhánh tiến hóa rực rỡ sắc màu; {NO_HERO}.
Vẹt Kakapo không cần bay vì suốt hàng triệu năm trên đảo New Zealand chẳng có loài thú ăn thịt nào săn đuổi nó! :: Cảnh bầy vẹt kakapo cổ đại sống yên bình giữa rừng dương xỉ nguyên sinh trù phú, cơ thể béo mập giúp chúng tích trữ năng lượng sống thọ tới sáu mươi năm; {NO_HERO}.
Nó đã đánh đổi năng lượng tốn kém của đôi cánh để đổi lấy tuổi thọ phi thường và trí nhớ không gian tuyệt đỉnh có thể nhớ từng gốc cây rừng! :: Biểu đồ sinh học so sánh mức tiêu hao năng lượng cực thấp của vẹt kakapo với các loài chim bay thông thường; {NO_HERO}.
Cá Mặt Trăng tiêu biến cuống đuôi vì hai chiếc vây lưng và vây hậu môn hoạt động như hai chiếc cánh chim bay dưới nước, đẩy nó lặn sâu tám trăm mét săn mồi ở tốc độ ba phẩy hai cây số một giờ! :: Mô phỏng động lực học chất lưu của dòng nước chảy mượt mà quanh cơ thể dẹt của cá mặt trăng lướt đi trong lòng đại dương; {NO_HERO}.
Cá Thòi Lòi rời khỏi nước để chiếm lĩnh toàn bộ vùng bãi bùn ngập mặn trù phú, nơi chẳng một loài cá nào dưới nước có thể cạnh tranh nguồn thức ăn với nó! :: Bãi bùn ngập mặn Cà Mau bạt ngàn thức ăn tươi ngon, nơi bầy cá thòi lòi tự do tung tăng săn mồi không sợ cá lớn đe dọa; {NO_HERO}.
Nhện Lặn Chuông chinh phục đáy hồ nước ngọt bằng lá phổi vật lý trao đổi oxy suốt hai mươi tư giờ, biến môi trường tử thần thành pháo đài sinh sản an toàn tuyệt đối! :: Chiếc chuông lặn dưới đáy hồ phát sáng lung linh, nơi những chú nhện non an toàn nở ra mà không sợ chim săn mồi; {NO_HERO}.
@ don_dap
Lợn Hươu Babirusa sở hữu cặp nanh cong vút để làm chiếc khiên bảo vệ mắt và họng trước những cú cắn hiểm hóc trong cuộc chiến sinh tồn giành bạn tình! :: Cảnh hai chú lợn babirusa đực giao đấu kiêu hãnh giữa rừng mưa nhiệt đới; {NO_HERO}.
Khỉ Đột Lưng Bạc sở hữu chiếc manh tràng lên men ruột sau để biến những cành lá xơ cứng thành bảy mươi phần trăm năng lượng nuôi sống khối cơ bắp nghìn cân! :: Chú khỉ đột lưng bạc cơ bắp cuồn cuộn đứng sừng sững giữa rừng xanh; {NO_HERO}.
Hươu Cao Cổ đẩy huyết áp lên ba trăm mi-li-mét thủy ngân và trang bị mạng lưới Rete Mirabile để độc quyền nguồn lá non trên ngọn cây cao năm mét mà không loài ăn cỏ nào với tới được! :: Chú hươu cao cổ vươn cổ thưởng thức những chồi non tươi mọng nhất trên đỉnh ngọn cây keo thảo nguyên châu Phi; {NO_HERO}.
Nhím Lông Nhọn mang ba mươi ngàn chiếc gai tẩm kháng sinh tự nhiên để dù có ngã cây cũng không bao giờ bị nhiễm trùng máu! :: Chú nhím lông nhọn rũ bộ lông gai xù xì kiêu hãnh trên cành cây thông cao vút; {NO_HERO}.
Và Cò Mỏ Giày đứng bất động hàng giờ với chiếc mỏ súng máy một trăm mười lăm đê-xi-ben để trở thành kẻ săn mồi kiên nhẫn nhất đầm lầy châu Phi! :: Chú cò mỏ giày uy nghi sải cánh bay lượn trên nền trời hoàng hôn rực rỡ; {NO_HERO}.
@ am_ap
Mỗi một nét giải phẫu mà chúng ta coi là dị thường hay khiếm khuyết thực chất là một lời giải đáp thiên tài của tự nhiên trước những thử thách sinh tồn nghiệt ngã nhất! :: {DOCTOR} đặt tay lên ngực áo, xúc động nhìn về phía mười bức chân dung bệnh nhân đang tỏa sáng rực rỡ.
Tạo hóa không hề tạo ra những cỗ máy hoàn hảo theo quy chuẩn cứng nhắc và hạn hẹp của con người. :: Bức tranh nghệ thuật tôn vinh sự đa dạng sinh học của muôn loài trên Trái Đất; {NO_HERO}.
Tự nhiên tạo ra sự đa dạng muôn màu muôn vẻ để sự sống có thể nảy mầm và trường tồn ở bất kỳ ngóc ngách nào trên Trái Đất tươi đẹp này! :: Toàn bộ hội trường đứng dậy vỗ tay vang dội, tiếng vỗ tay rộn rã xua tan đi màn đêm lạnh giá của ca trực bão táp; {NO_HERO}.
Hội Chẩn Toàn Viện của Phòng Cấp Cứu Tạo Hóa long trọng tuyên bố: Toàn bộ mười bệnh nhân đều đạt chuẩn sức khỏe sinh tồn xuất sắc! :: {DOCTOR} mỉm cười rạng rỡ, ký tên vào tấm biên bản hội chẩn toàn viện rồi bước xuống bục giảng trong tiếng hoan hô.
Chuẩn bị làm thủ tục xuất viện trong vinh quang cho mười quái kiệt của chúng ta! :: Các nhân viên y tế bắt đầu xếp hàng chuẩn bị hoa và giấy chứng nhận xuất viện danh dự; {NO_HERO}.
"""

# S14:
s14 = """# scene14 | XUẤT VIỆN | KẾT THÚC CA TRỰC | Bàn Giao Ca Trực: Tạm biệt 10 quái kiệt | HỒ SƠ MẬT CHUYẾN TÀU TỐC HÀNH | mood=am_ap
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
Chú Lợn Hươu Babirusa kiêu hãnh khoe bốn chiếc răng nanh cong vút đã được làm sạch sáng bóng, bước đi tự tin về lại hòn đảo nhiệt đới hoang dã! :: {BABIRUSA} ngẩng cao đầu sải bước dũng mãnh, ánh sáng phản chiếu lấp lánh trên cặp nanh cong hoàn mỹ; {NO_HERO}.
Quý cô Hươu Cao Cổ sải những bước chân thanh tao qua cổng bệnh viện, chiếc cổ dài hai mét vươn cao đón những làn gió mát lành của thảo nguyên! :: {GIRAFFE} bước đi uyển chuyển trong nắng mai, bóng dáng cao lều nghều in dài trên con đường rợp bóng cây; {NO_HERO}.
Chú Cò Mỏ Giày khẽ cúi đầu chào lịch thiệp, rồi đột ngột xòe đôi cánh rộng hai mét rưỡi bay vút lên không trung xé toạc làn sương sớm! :: {SHOEBILL} dang rộng đôi cánh khổng lồ màu xám tro, bay lượn uy nghi trên nền trời bình minh rực rỡ; {NO_HERO}.
Và chú Nhím Lông Nhọn cùng chú Nhện Lặn Chuông tí hon cũng đã yên vị trong những chiếc lồng sinh thái an toàn để trở về với thiên nhiên hoang dã! :: {PORCUPINE} và {SPIDER} trong bể thủy tinh mini được các tình nguyện viên cẩn thận đưa lên xe chuyên dụng; {NO_HERO}.
@ am_ap
[sigh] Tôi hít một hơi thật sâu làn không khí trong lành của buổi sớm mai, cất chiếc ống nghe y tế vào túi áo khoác. :: {DOCTOR} đứng trên bậc thềm nhìn theo đoàn xe khuất dần sau rặng cây xanh, một nụ cười ấm áp nở trên môi.
Ca trực đêm kinh hoàng nhất cuộc đời làm bác sĩ của tôi tại Phòng Cấp Cứu Tạo Hóa đã chính thức khép lại trong niềm vui trọn vẹn. :: {NURSE} đứng bên cạnh mỉm cười, trao cho bác sĩ một tách cà phê mới thơm lừng nóng hổi; {NO_HERO}.
Nhưng bài học sâu sắc mà mười sinh vật kỳ dị này để lại sẽ mãi mãi in đậm trong tâm trí của mỗi chúng ta: :: Cận cảnh gương mặt đôn hậu và ánh mắt tràn đầy cảm xúc của {DOCTOR} nhìn thẳng vào ống kính máy quay.
Trong thế giới tự nhiên kỳ diệu này, không có sinh vật nào là sai sót, không có nét giải phẫu nào là vô nghĩa. Mọi sự sống đều là một kiệt tác hoàn mỹ của mẹ Trái Đất! :: Bức tranh toàn cảnh thiên nhiên bao la với rừng rậm, đại dương, thảo nguyên và bầu trời xanh ngắt nơi muôn loài cùng chung sống hòa hợp; {NO_HERO}.
@ tram_bi_an
Tu... tu... tuuuu! Bất thình lình, một tiếng còi tàu hơi nước trầm đục và ma mị từ đâu vang vọng lại qua thung lũng sương mù dày đặc! :: Xa xa nơi đường ray xe lửa cổ uốn lượn quanh chân núi, một vệt khói trắng bốc lên cuồn cuộn giữa màn sương sớm bảng lảng; {NO_HERO}.
Tiếng còi tàu hú lên từng hồi dồn dập, báo hiệu chuyến tàu tốc hành xuyên đêm chở mười hành khách bí ẩn nhất hành tinh sắp lăn bánh vào ga! :: Cận cảnh đầu máy xe lửa hơi nước khổng lồ màu đen tuyền phong cách Art Deco thập niên 1930 với đèn pha vàng rực chiếu sáng đường ray; {NO_HERO}.
Một vụ án mất tích bí ẩn vừa xảy ra trên chuyến tàu tốc hành vượt bão tuyết! Và thám tử tài ba sẽ phải vào cuộc để vén màn mười bí mật sinh học gây sốc tiếp theo! :: Tấm vé tàu hỏa cổ điển đục lỗ mang dòng chữ HỒ SƠ MẬT MEGA 06: CHUYẾN TÀU TỐC HÀNH XUYÊN ĐÊM hiện lên trên màn hình trước khi khép lại; {NO_HERO}.
Những manh mối dấu vết của Rắn Hổ Mang Chúa, Cá Sấu Nước Mặn và Cá Mập Trắng đã bắt đầu lộ diện trên các toa tàu sương mù! :: Hình ảnh bóng đen của mười sinh vật bí ẩn trên chuyến tàu đêm đang lướt qua khung cửa sổ toa tàu hơi nước; {NO_HERO}.
@ hao_hung
Cảm ơn toàn thể các đồng nghiệp và quý khán giả đã đồng hành cùng tôi qua ca trực đêm đáng nhớ này tại Phòng Cấp Cứu Tạo Hóa! :: {DOCTOR} mỉm cười giơ tay vẫy chào tạm biệt khán giả trong khi nền nhạc tươi vui vang lên khép lại tập phim.
Đừng quên bấm đăng ký kênh và nhấn chuông thông báo để không bỏ lỡ hành trình phá án tiếp theo trên Chuyến Tàu Tốc Hành Bí Ẩn nhé! Xin chào và hẹn gặp lại! :: Dòng chữ VẼ CHUYỆN HOANG DÃ cùng biểu tượng nút đăng ký phát sáng rực rỡ trên màn hình kết thúc; {NO_HERO}.
"""

# SHORTS:
shorts = """## PHÒNG CẤP CỨU TẠO HÓA | 10 BỆNH NHÂN DỊ THƯỜNG
@ don_dap
Mười hai giờ đêm tại Phòng Cấp Cứu Tạo Hóa! Còi báo động đỏ réo vang khi mười ca bệnh kỳ dị nhất hành tinh cùng lúc ùa vào sảnh cấp cứu! :: Còi báo động đỏ chớp nháy liên hồi, {DOCTOR} quàng vội ống nghe lao ra sảnh cấp cứu đón mười cáng bệnh nhân xếp hàng chen chúc.
Anh Khỉ Đột Lưng Bạc nặng hai trăm cân, đấm bẹp cả đầu xe hơi nhưng đang nằm khóc ròng vì... bụng đầy khí gas! :: {GORILLA} ôm cái bụng tròn ủng như quả bóng bay rên rỉ, bên cạnh là tấm phim X-quang chụp ổ bụng chứa toàn bọt khí lên men; {NO_HERO}.
Chú Cá Thòi Lòi nhảy chồm chồm kiên quyết không thở dưới nước, đòi đi bộ bằng hai cái vây ngực và leo tót lên rèm cửa sổ! :: {MUDSKIPPER} dùng hai vây ngực chống nạng nhảy lóc chóc quanh chân bác sĩ rồi leo tót lên mép rèm cửa trố mắt nhìn; {NO_HERO}.
Cô Ong Bắp Cày Ngọc vừa vào đã giật dao mổ, đòi chích nọc vào não gián để biến nạn nhân thành zombie dắt đi như cún cưng! :: {WASP} cầm dao vi phẫu thuật bay lượn tự tin, phía dưới là chú gián ngoan ngoãn cúi đầu bước theo sau; {NO_HERO}.
Khối thịt hai tấn Cá Mặt Trăng nằm bẹp dí làm máy đo tim báo lỗi, hóa ra chỉ đang nằm nghiêng phơi nắng sau chuyến lặn tám trăm mét săn sứa! :: {MOLA} khổng lồ nằm ngửa trên cáng cứu thương mắt to tròn ngơ ngác, monitor ECG bên cạnh nhảy số nhịp tim chậm rì; {NO_HERO}.
Vẹt Kakapo béo tròn bốn cân trèo lên nóc tủ thuốc biểu diễn màn nhảy dù úp bụng xuống đống gối bông của y tá! :: {KAKAPO} xòe hai cánh ngắn cũn rơi tự do úp nguyên cái bụng mỡ tròn vo xuống đống gối y tế trắng tinh; {NO_HERO}.
Lợn Babirusa với bốn chiếc nanh cong vút đâm xuyên qua sống mũi uốn ngược về trán, suýt nữa thì tự đâm thủng sọ não! :: {BABIRUSA} giơ móng vuốt ve hai chiếc nanh hàm trên mọc ngược uốn cong chạm sát xương trán chụp trên phim CT; {NO_HERO}.
Hươu Cao Cổ đo huyết áp nhảy vọt lên ba trăm mi-li-mét thủy ngân, tim nặng mười một cân bơm máu ngược chiều trọng lực lên chiếc cổ hai mét! :: {GIRAFFE} quấn dải băng đo huyết áp đỏ quanh cổ dài, đồng hồ áp suất nhảy mốc ba trăm mi-li-mét thủy ngân rung bần bật; {NO_HERO}.
Nhím Lông Nhọn cọ tường rụng lả tả ba mươi ngàn chiếc gai có ngạnh ngược, nhưng trên gai tẩm sẵn lớp mỡ kháng sinh tự chữa lành thần tốc! :: {PORCUPINE} xù ba mươi ngàn chiếc gai nhọn trắng đen, một sợi gai phóng to dưới kính hiển vi lộ rõ lớp màng mỡ kháng khuẩn; {NO_HERO}.
Và Cò Mỏ Giày đứng bất động như tượng đá suốt hai tiếng rồi bất thình lình gõ mỏ vang rền một trăm mười lăm đê-xi-ben như súng máy liên thanh! :: {SHOEBILL} ngửa cổ đập hai hàm mỏ guốc khổng lồ vào nhau phát ra tia lửa và âm thanh súng máy làm y tá giật bắn người; {NO_HERO}.
Liệu đây là mười lỗi thiết kế ngớ ngẩn của tự nhiên hay đỉnh cao thích nghi sinh tồn của tạo hóa? Bấm ngay vào video dài để cùng Bác Sĩ Trưởng Khoa giải phẫu ca trực đêm kinh hoàng này nhé! :: {DOCTOR} giơ bảng kẹp bệnh án da đen chỉ tay vào liên kết video dài với nụ cười sắc sảo đầy lôi cuốn.
"""

check_and_save("s08.md", s08)
check_and_save("s09.md", s09)
check_and_save("s10.md", s10)
check_and_save("s11.md", s11)
check_and_save("s12.md", s12)
check_and_save("s13.md", s13)
check_and_save("s14.md", s14)
check_and_save("shorts.md", shorts)
print("Scenes 8 to 14 and shorts successfully generated and saved!")

