# write_mega05_part3.py: Scenes 9 to 11
from pathlib import Path

CONTENT = Path("projects/mega-05-phong-cap-cuu-tao-hoa/content")

def save(fname, txt):
    p = CONTENT / fname
    p.write_text(txt.strip() + "\n", encoding="utf-8")
    print(f"Saved {fname}: {len(txt)} chars")

# ==============================================================================
# S09: PHÒNG CHỜ CẤP CỨU HỖN LOẠN #2 (INTERLUDE HÀI)
# ==============================================================================
s09 = """# scene09 | PHÒNG CHỜ NÁO LOẠN | CƠN MƯA KIM TIÊM | Phòng Chờ Cấp Cứu #2: Ba mươi ngàn mũi kim tiêm | NHÍM LÔNG NHỌN RẢI CHÔNG HÀNH LANG | mood=bi_hai
@ bi_hai
[sigh] Ba giờ ba mươi phút sáng. Cơn buồn ngủ bắt đầu kéo sụp hai mí mắt của tôi xuống, thì một tiếng thét thất thanh lại vang lên từ phía cuối hành lang! :: {DOCTOR} đang ngồi ghi chép bệnh án tại quầy trực thì giật mình đánh rơi chiếc bút bi, tiếng kêu la hoảng hốt vọng lại từ sảnh chờ.
Tôi giật bắn mình đánh rơi chiếc bút bi xuống bàn, vội vàng đứng bật dậy chạy ra ngoài xem chuyện gì vừa xảy ra. :: {DOCTOR} mở tung cửa phòng nha khoa, sải bước dài hướng về phía sảnh phòng chờ đang ồn ào như ong vỡ tổ.
Ái da da! Đau điếng người thế này! Cứu em với bác sĩ ơi! Có ai vừa rải một bãi chông sắt khắp sàn nhà hành lang bệnh viện thế này! :: {NURSE} một tay ôm một bên chân đang co lên nhảy lò cò, dưới đế dép cao su cắm chi chít năm sáu chiếc gai nhọn trắng đen; {NO_HERO}.
Cô y tá vừa ôm một bên chân vừa nhảy lò cò trên một chân còn lại, khuôn mặt mếu máo đau đớn như vừa dẫm phải bẫy chông thời cổ đại! :: Cận cảnh chiếc dép y tế màu xanh bằng cao su xốp bị đâm thủng bởi những chiếc gai nhọn có hai màu đen trắng đan xen; {NO_HERO}.
Thủ phạm của vụ rải chông liên hoàn này không ai khác chính là chú Nhím Lông Nhọn Bắc Mỹ béo tròn đang lững thững đi dạo cạnh các dãy ghế! :: {PORCUPINE} béo ú tròn xoe như quả bóng gai, vẻ mặt ngây thơ vô tội đang gặm dở một khúc gỗ mục của chiếc ghế băng bệnh viện; {NO_HERO}.
Chú nhím vừa đi vừa cọ cọ chiếc lưng béo ú vào mép tường bê tông, làm rụng lả tả hàng chục chiếc gai nhọn cắm phập xuống sàn gạch men! :: Những chiếc gai nhọn cắm thẳng đứng trên sàn nhà như những chiếc đinh ba mini, phản chiếu ánh sáng đèn tuýp lấp lánh; {NO_HERO}.
@ don_dap
Đứng yên! Tất cả nhân viên và bệnh nhân trong sảnh đứng yên tại chỗ không được bước thêm một bước nào! :: {DOCTOR} cầm chiếc đèn pin y tế bật sáng quét dọc sàn nhà, ánh sáng rọi lên hàng chục chiếc gai nhọn cắm lởm chởm trên sàn gạch men như một bãi mìn chông; {NO_HERO}.
Tôi lập tức bật chiếc đèn pin y tế công suất lớn quét dọc mặt sàn, rọi sáng một bãi mìn sinh học dày đặc trải dài từ quầy thuốc tới cửa phòng khám! :: Luồng ánh sáng trắng của đèn pin quét qua mặt sàn gạch, làm lộ rõ hàng trăm chiếc gai nhọn cắm chi chít khắp lối đi; {NO_HERO}.
Mọi người nghe cho rõ đây: Tuyệt đối không ai được dùng tay không để nhổ những chiếc gai này ra khỏi da thịt hay đế giày! :: {DOCTOR} nghiêm giọng cảnh báo, dùng một chiếc kẹp y tế chuyên dụng gắp nhẹ một chiếc gai nhọn lên đưa vào dưới ánh đèn soi.
Nhiều người xem phim hoạt hình thường lầm tưởng rằng nhím có khả năng co cơ phóng gai bay vèo vèo như tên bắn về phía kẻ thù. :: Hình ảnh biếm họa chú nhím bắn gai vèo vèo bị gạch một dấu chéo đỏ to tướng biểu thị tin đồn sai lệch; {NO_HERO}.
Điều đó hoàn toàn sai sự thật một trăm phần trăm! Nhím không hề có bất kỳ bó cơ nào có thể bắn gai ra ngoài không gian! :: Chú nhím cuộn tròn thành quả cầu gai xù xì, các cơ dưới da chỉ có tác dụng dựng đứng các sợi gai lên dựng ngược; {NO_HERO}.
Nhưng cơ chế tháo rời lông gai thụ động của nó thì tinh vi và nguy hiểm hơn súng đạn gấp trăm lần! :: Cận cảnh gốc nang lông của nhím gắn hờ hững vào lớp da, chỉ cần một va chạm nhẹ là gốc gai lập tức tách rời khỏi cơ thể con nhím; {NO_HERO}.
@ tram_bi_an
Gốc nang lông của chiếc gai gắn vào lớp da con nhím vô cùng lỏng lẻo, chỉ cần một va quẹt nhẹ như một cái phẩy tay là chiếc gai tự động rụng ra ngay lập tức. :: Hình vẽ giải phẫu gốc nang lông hình củ hành siêu nhỏ gắn hờ hững vào biểu bì da của chú nhím lông nhọn; {NO_HERO}.
Toàn bộ cơ thể của một con nhím lông nhọn Bắc Mỹ trưởng thành được bao bọc bởi hơn ba mươi ngàn chiếc lông gai sắc nhọn! :: {BOARD} bật sáng con số 30.000 chiếc gai rực rỡ bên cạnh hình ảnh đồ họa chiếc lông nhím; {NO_HERO}.
Mỗi chiếc gai thực chất là một sợi lông biến tính rỗng ruột bên trong, cực kỳ nhẹ nhưng lại cứng cáp phi thường nhờ cấu trúc vách xốp tổ ong. :: Bản vẽ cắt ngang sợi lông nhím hiển thị cấu trúc tổ ong xốp bên trong giúp tăng độ cứng và giảm trọng lượng tối đa; {NO_HERO}.
Và đây là bí mật khủng khiếp nhất khiến các bác sĩ ngoại khoa phải rùng mình kinh hãi: Cấu trúc vi cơ học ở phần chóp nhọn của mỗi chiếc gai! :: Kính hiển vi điện tử phóng đại chóp nhọn của chiếc gai nhím lên hàng nghìn lần, làm lộ ra một cấu trúc cơ học đáng sợ; {NO_HERO}.
Ở phần đầu của mỗi chiếc gai có chứa tới bảy trăm đến tám trăm chiếc vi ngạnh ngược siêu nhỏ xếp tầng tầng lớp lớp như vảy cá mập! :: Hàng trăm chiếc vảy ngạnh ngược sắc lẹm nhô ra hướng về phía sau như những chiếc lưỡi câu mini đan kết dày đặc; {NO_HERO}.
@ don_dap
Nghiên cứu của tiến sĩ Cho công bố trên tạp chí Viện Hàn Lâm Khoa Học Hoa Kỳ PNAS năm 2012 đã đo đạc chính xác lực tác động cơ học này: :: {DOCTOR} giơ bản đồ thị lực kéo và lực đâm của lông nhím lên trước mặt toàn thể y bác sĩ.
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

# ==============================================================================
# S10: KHOA TUẦN HOÀN ÁP SUẤT CAO: BỆNH NHÂN HƯƠU CAO CỔ
# ==============================================================================
s10 = """# scene10 | TUẦN HOÀN CAO ÁP | BỆNH NHÂN HƯƠU CAO CỔ | Khoa Tuần Hoàn: Huyết áp ba trăm mi-li-mét | TIM MƯỜI MỘT CÂN VÀ MẠNG LƯỚI VAN | mood=don_dap
@ don_dap
Cửa phòng khám Khoa Tuần Hoàn Áp Suất Cao bật mở, và toàn bộ hội đồng y khoa phải ngửa cổ lên tới góc chín mươi độ mới nhìn thấy mặt bệnh nhân! :: Căn phòng khám có trần nhà cao vút, {GIRAFFE} đang đứng thẳng tắp, chiếc cổ dài chạm sát trần nhà, mắt to tròn hiền từ nhìn xuống {DOCTOR} đang đứng bên cạnh chiếc máy đo huyết áp cỡ đại.
Đó là quý cô Hươu Cao Cổ kiều diễm đến từ thảo nguyên savanna châu Phi bao la bát ngát! :: Toàn cảnh chú {GIRAFFE} với bộ lông đốm hoa văn nâu vàng sang trọng, đôi chân dài miên man như những cây cột chống đỡ cả tòa nhà; {NO_HERO}.
Với chiều cao tổng thể lên tới năm mét rưỡi, bệnh nhân này sở hữu chiếc cổ dài hơn hai mét thẳng đứng như một ngọn tháp canh! :: Chiếc cổ hươu cao cổ vươn thẳng tắp lên sát dàn đèn trần nhà, các đốt sống cổ to lớn xếp chồng lên nhau hoàn mỹ; {NO_HERO}.
Chiếc cổ dài kỳ vĩ đó đặt ra một bài toán thủy tĩnh học làm đau đầu toàn bộ các kỹ sư cơ học chất lưu và bác sĩ tim mạch trên toàn thế giới! :: Sơ đồ cơ học thủy lực minh họa cột chất lỏng cao hai mét cần một áp suất cực lớn ở đáy cột để đẩy máu lên đỉnh cao; {NO_HERO}.
Để thắng được trọng lực của Trái Đất và bơm được dòng máu đỏ tươi lên tới bộ não nằm cách xa hai mét ở phía trên, :: Đồ họa mũi tên lực trọng trường màu đen kéo dòng máu xuống đáy cơ thể đối nghịch với mũi tên áp suất màu đỏ đẩy lên đỉnh đầu; {NO_HERO}.
trái tim của loài động vật này bắt buộc phải hoạt động như một chiếc máy bơm cao áp công nghiệp cực kỳ mạnh mẽ! :: {DOCTOR} quấn một dải băng đo huyết áp khổng lồ màu đỏ quanh cẳng chân trước của chú hươu, bắt đầu bóp bóng bơm khí liên hồi.
@ tram_bi_an
Tôi quấn dải băng đo huyết áp cỡ đại quanh cẳng chân trước của bệnh nhân rồi bắt đầu bơm căng khí. :: Cận cảnh bàn tay của {DOCTOR} bóp quả bóng cao su bơm khí vào dải băng đo huyết áp quấn quanh cẳng chân hươu; {NO_HERO}.
Đồng hồ đo huyết áp thủy ngân bắt đầu nhảy số vù vù như đồng hồ đo áp suất nồi hơi tàu thủy: :: Cột thủy ngân trong ống thủy tinh dâng cao vù vù qua các vạch chia độ màu đen; {NO_HERO}.
Một trăm năm mươi... hai trăm... hai trăm năm mươi... và kim dừng lại ở mốc ba trăm mi-li-mét thủy ngân! :: Cận cảnh cột thủy ngân của máy đo huyết áp dâng cao chót vót chạm mốc 300 mmHg, kim chỉ số rung bần bật; {NO_HERO}.
@cast co_tro_ly
Bác sĩ trưởng khoa ơi huyết áp của cô này lên tới ba trăm mi-li-mét thủy ngân! Cao gấp đôi người bình thường rồi! :: {NURSE} nhìn con số trên đồng hồ huyết áp mà mắt tròn mắt dẹt, tay run rẩy với lấy lọ thuốc hạ huyết áp trên khay.
Mạch máu não sắp nổ tung vì vỡ phình mạch mất thôi! Em chuẩn bị sẵn thuốc hạ áp khẩn cấp để tiêm tĩnh mạch ngay bây giờ nhé bác sĩ ơi! :: {NURSE} cầm ống tiêm thuốc hạ áp giơ lên ngực, vẻ mặt hoảng hốt tột độ như sắp xảy ra tai biến mạch máu não; {NO_HERO}.
@ hao_hung
Dừng tay lại ngay cô y tá! Tuyệt đối không được tiêm một giọt thuốc hạ áp nào vào cơ thể cô ấy! :: {DOCTOR} xua tay ngăn cản dứt khoát, mỉm cười giải thích bí ẩn sinh lý học vĩ đại nhất của loài động vật cao nhất Trái Đất.
Nếu cô hạ huyết áp của cô ấy xuống mức một trăm hai mươi như người bình thường, dòng máu sẽ không thể vượt qua nổi chiếc cổ hai mét! :: Hình ảnh mô phỏng dòng máu bị tụt áp suất không thể leo lên tới não, làm bộ não trên đỉnh đầu bị thiếu máu cục bộ; {NO_HERO}.
Bộ não trên đỉnh đầu kia sẽ chết ngạt vì thiếu oxy trong vòng chưa đầy ba giây đồng hồ và con vật sẽ ngã gục ngay lập tức! [laughter] :: Hình ảnh biếm họa chú hươu cao cổ bị tụt huyết áp hoa mắt chóng mặt ngã kềnh ra đất; {NO_HERO}.
Huyết áp tâm thu dao động từ hai trăm tám mươi đến ba trăm mi-li-mét thủy ngân là mức huyết áp hoàn toàn bình thường và bắt buộc phải có đối với hươu cao cổ! :: {BOARD} hiển thị con số 280-300 mmHg phát sáng đỏ rực bên cạnh hình vẽ trái tim khổng lồ đang co bóp mạnh mẽ; {NO_HERO}.
Động cơ thúc đẩy cỗ máy cao áp này là một trái tim phi thường nặng tới mười một ki-lô-gam với bề dày tâm thất trái lên tới bảy đến tám xăng-ti-mét! :: Bức vẽ giải phẫu quả tim khổng lồ của hươu cao cổ với các thớ cơ tim dày cộp đỏ sẫm có sức co bóp phi thường; {NO_HERO}.
Thành cơ tim dày gấp đôi tim con người, mỗi nhịp đập tống đi một lượng máu với áp lực kinh hoàng đủ để đưa dòng máu vọt lên đỉnh đầu cao ngất ngưởng! :: Đồ họa y tế mô phỏng dòng máu đỏ tươi chảy cuồn cuộn ngược chiều trọng lực dọc theo động mạch cổ tiến thẳng lên não bộ; {NO_HERO}.
@ don_dap
Nhưng một câu hỏi hóc búa được đặt ra: Với áp suất máu cao khủng khiếp như vậy ở đáy cơ thể, tại sao máu không bị ứ đọng và làm vỡ tung các mạch máu ở cẳng chân? :: {DOCTOR} cúi xuống dùng tay ấn nhẹ vào vùng da cẳng chân của hươu cao cổ để kiểm tra độ phù nề.
Nếu là con người với huyết áp ba trăm, hai bàn chân sẽ bị phù nề dữ dội và các mao mạch da sẽ vỡ nát ngay tức khắc! :: Hình ảnh so sánh chân người bị phù nề tĩnh mạch với cẳng chân thon gọn săn chắc của hươu cao cổ; {NO_HERO}.
Nghiên cứu của giáo sư Hargens công bố trên tạp chí Nature năm 1987 đã vén màn bí mật: :: Bản chụp vi cấu trúc da cẳng chân hươu cao cổ dưới kính hiển vi điện tử quét độ phân giải cao; {NO_HERO}.
Cẳng chân của hươu cao cổ được bao bọc bởi một lớp da và bao cân cơ cực kỳ dày và dai đặc biệt, có độ đàn hồi vô cùng hoàn hảo! :: Kính hiển vi mô học phóng to các sợi collagen đan kết chéo dày đặc trong lớp da cẳng chân hươu cao cổ tạo thành cấu trúc siêu đàn hồi; {NO_HERO}.
Lớp da này bó chặt cẳng chân giống hệt như một chiếc tất nén y tế chống giãn tĩnh mạch mà các phi hành gia vũ trụ sử dụng để chống tụ máu khi chịu gia tốc cao! :: Hình ảnh so sánh lớp da cẳng chân hươu với bộ đồ bay chống trọng lực G-suit của phi công chiến đấu phản lực; {NO_HERO}.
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

# ==============================================================================
# S11: KHOA DA LIỄU & DỊ HÓA SINH: BỆNH NHÂN NHÍM LÔNG NHỌN
# ==============================================================================
s11 = """# scene11 | KHOA DA LIỄU | BỆNH NHÂN NHÍM LÔNG NHỌN | Khoa Dị Hóa Sinh: Kháng sinh tự nhiên trên gai | VI NGẠNH NGƯỢC VÀ LỚP MỠ TỰ CHỮA | mood=hao_hung
@ hao_hung
Bệnh nhân số tám, mời bước vào phòng khám Khoa Da Liễu và Dị Hóa Sinh! Chú Nhím Lông Nhọn béo tròn đang chầm chậm bước vào với mùi tinh dầu thông ngào ngạt! :: {PORCUPINE} lặc lè bước vào phòng khám da liễu có kệ tủ chứa đầy các lọ cồn sát trùng và ống nghiệm hóa học, {DOCTOR} đang cầm một chiếc kính lúp soi nổi.
Tôi nhìn chú nhím đang ngơ ngác ngồi giữa phòng khám mà vừa thương vừa buồn cười trước sự vụng về của loài động vật này. :: {PORCUPINE} ngồi bệt xuống đất, ngửa mặt lên nhìn trần nhà rồi gãi đầu bằng chiếc chân sau ngắn cũn cỡn; {NO_HERO}.
Các đồng nghiệp có biết một nghịch lý trớ trêu nhất trong đời sống của loài nhím lông nhọn Bắc Mỹ là gì không? :: {DOCTOR} mỉm cười đặt câu hỏi, đưa tay chỉ vào bộ lông gai dựng đứng lởm chởm trên lưng bệnh nhân.
Trong khi cả khu rừng và cả phòng cấp cứu ai cũng khiếp sợ ba mươi ngàn chiếc gai sắc nhọn trên lưng nó, thì bản thân con nhím lại là... kẻ ngã cây nhiều nhất trong vương quốc động vật! [laughter] :: Cảnh một chú nhím đang bám vào cành cây thông cao mười mét gặm vỏ cây, bỗng nhiên cành cây gãy đánh rắc một cái; {NO_HERO}.
Nhím lông nhọn Bắc Mỹ là một loài gặm nhấm rất thích ăn vỏ cây thông, vỏ cây bạch dương và chồi non ngọt ngào trên các ngọn cây cao. :: Chú nhím dùng các móng vuốt cong khỏe khoắn bám vào thân cây thông phủ đầy tuyết trắng giữa mùa đông; {NO_HERO}.
Thế nhưng thân hình nó thì béo múp míp, bốn chân ngắn ngủn và không hề có đuôi cuốn linh hoạt như loài khỉ hay sóc! :: Cận cảnh bốn chiếc chân ngắn và chiếc bụng tròn xoe của chú nhím lắc lư chênh vênh trên cành cây khẳng khiu; {NO_HERO}.
Khi mải mê vươn người ra những cành cây nhỏ ngoài rìa tán lá để gặm chồi non, những cú trượt chân tai hại thường xuyên khiến con nhím rơi tự do từ độ cao mười mét xuống đất! :: Chú nhím rơi từ trên cành cây cao xuống đất rậm rạp bụi cây gai, lăn lông lốc mấy vòng dưới thảm cỏ rừng; {NO_HERO}.
@ tram_bi_an
Và khi rơi xuống mặt đất cứng ngắc từ độ cao của một tòa nhà ba tầng, điều không thể tránh khỏi là: :: Hình ảnh mô phỏng một vài chiếc gai nhọn cắm xuyên qua lớp da dày ở đùi và bụng của chính chú nhím sau cú ngã đau điếng; {NO_HERO}.
Hàng chục chiếc gai sắc nhọn trên lưng nó sẽ bị gãy vụn và cắm phập ngược vào chính các thớ cơ thịt ở đùi, bụng và chân của con nhím! :: Các mảnh gai nhọn cắm sâu vào lớp da thịt của chú nhím sau cú va đập mạnh với mặt đất; {NO_HERO}.
Các bạn hãy nhớ lại xem: những chiếc gai này chứa hàng trăm vi ngạnh ngược siêu nhỏ, găm chặt vào thớ thịt và cực kỳ khó rút ra ngoài! :: Kính hiển vi quang học phóng đại vi ngạnh ngược của gai nhím đang găm chặt vào mô cơ liên kết; {NO_HERO}.
Nếu là một con thú săn mồi bị dính gai nhím, vết thương sẽ nhanh chóng bị nhiễm trùng, mưng mủ hoại tử và thậm chí dẫn tới cái chết đau đớn. :: Hình ảnh vết thương nhiễm trùng mưng mủ trên mõm một chú chó sói sau khi bị nhím quẫy đuôi trúng; {NO_HERO}.
Vậy tại sao với hàng ngàn chiếc gai tự đâm vào thịt mình sau mỗi cú ngã cây như vậy, loài nhím lại không bao giờ bị nhiễm trùng máu hay chết vì hoại tử? :: {DOCTOR} dùng kẹp y tế gắp một sợi lông gai nhím đưa vào ống nghiệm chứa dung dịch hóa chất trong suốt để làm phản ứng phân tích.
@ don_dap
Nghiên cứu kinh điển của giáo sư Uldis Roze được đúc kết trong công trình về nhím Bắc Mỹ năm 2009 đã làm sáng tỏ một cơ chế dược lý phi thường: :: Bảng phân tích sắc ký chất béo hiển thị các đỉnh phổ phân tử của các axit béo tự do mạch tự nhiên; {NO_HERO}.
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
Và kết quả thu được hoàn toàn vô trùng một trăm phần trăm! Không có một khóm vi khuẩn gây hại nào có thể sống sót trên bộ lông gai này! :: Đĩa thạch trong veo không hề có một vết vẩn đục hay khuẩn lạc nào phát triển chứng minh hoạt tính kháng sinh tuyệt hảo; {NO_HERO}.
@ am_ap
Chẩn đoán Khoa Da Liễu của Phòng Cấp Cứu Tạo Hóa: Bệnh nhân sở hữu nhà máy sản xuất thuốc mỡ kháng sinh xịn nhất thế giới động vật! :: {DOCTOR} gật đầu hài lòng, xoa nhẹ cái mũi ươn ướt của chú nhím và ký tên vào hồ sơ bệnh án số tám.
Cho phép xuất viện! Nhưng dặn bệnh nhân lần sau leo trèo hái quả thì nhớ thắt dây an toàn cẩn thận nhé, ngã hoài làm bệnh viện tốn bông băng lắm đấy! [laughter] :: {DOCTOR} trao chiếc túi đựng vài củ cà rốt tươi ngon cho chú nhím làm quà xuất viện, chú nhím ôm chặt củ cà rốt mừng rỡ lon ton bước ra ngoài.
Giờ thì chuyển ngay sang phòng khám cuối cùng: Khoa Tâm Thần và Rối Loạn Hành Vi! Bệnh nhân số chín đang đứng như tượng đá ngoài hành lang! :: {DOCTOR} cởi chiếc áo găng tay da liễu, bước thẳng về phía cửa phòng khám tâm thần nơi chú cò mỏ giày đang đợi.
"""

save("s09.md", s09)
save("s10.md", s10)
save("s11.md", s11)
print("Part 3 finished!")

