# write_mega05_part4.py: Scenes 12 to 14 and shorts.md
from pathlib import Path

CONTENT = Path("projects/mega-05-phong-cap-cuu-tao-hoa/content")

def save(fname, txt):
    p = CONTENT / fname
    p.write_text(txt.strip() + "\n", encoding="utf-8")
    print(f"Saved {fname}: {len(txt)} chars")

# ==============================================================================
# S12: KHOA TÂM THẦN & RỐI LOẠN HÀNH VI: BỆNH NHÂN CÒ MỎ GIÀY
# ==============================================================================
s12 = """# scene12 | TÂM THẦN HỌC | BỆNH NHÂN CÒ MỎ GIÀY | Khoa Rối Loạn Hành Vi: Tượng đá biết xả súng | TIẾNG GÕ MỎ MỘT TRĂM MƯỜI LĂM ĐB | mood=tram_bi_an
@ tram_bi_an
Bốn giờ ba mươi phút sáng. Căn phòng khám Khoa Tâm Thần và Rối Loạn Hành Vi chìm trong một không gian yên ắng đến rợn người. :: Căn phòng khám có ánh sáng mờ ảo, {SHOEBILL} đứng sừng sững giữa phòng như một bức tượng điêu khắc bằng đá hoa cương xám, {DOCTOR} ngồi đối diện trên chiếc ghế xoay.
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
Nghiên cứu của tiến sĩ Tomita năm 2014 công bố trên Tạp Chí Tập Tính Học Động Vật đã đo được: :: Máy đo âm thanh kỹ thuật số hiển thị các đỉnh sóng âm thanh hình gai nhọn chạm ngưỡng cảnh báo độ ồn cực đại; {NO_HERO}.
Cường độ âm thanh của tràng gõ mỏ này có thể đạt ngưỡng lên tới một trăm mười lăm đê-xi-ben! Ngang ngửa với tiếng còi xe cứu thương hụ còi ở cự ly gần! :: {BOARD} bật sáng con số 115 dB cùng biểu tượng khẩu súng máy phát ra sóng âm thanh nhấp nháy đỏ rực; {NO_HERO}.
Tiếng gõ mỏ đanh thép này có thể truyền xa hàng cây số qua những thảm cói đầm lầy rậm rạp, dùng để chào hỏi bạn tình và xua đuổi các đối thủ xâm phạm lãnh thổ! :: Cảnh đầm lầy châu Phi mênh mông lúc rạng đông, tiếng gõ mỏ vang rền làm bầy linh dương và chim nước bay toán loạn; {NO_HERO}.
Chiếc mỏ khổng lồ dài tới hai mươi tư xăng-ti-mét của nó kết thúc bằng một chiếc móc câu sắc lẹm như mũi mác thép! :: Hình ảnh phóng to chóp mỏ của cò mỏ giày với chiếc móc cong nhọn hoắt có thể chém đứt đôi một con cá phổi dài một mét; {NO_HERO}.
Khi kẹp chặt lại, lực ép cơ hàm của nó thừa sức nghiền nát lớp vảy giáp cứng như đá của loài cá phổi châu Phi và rùa đầm lầy trong nháy mắt! :: Bản vẽ cơ hàm của cò mỏ giày với các bó cơ nhai khổng lồ gắn vào gờ xương hộp sọ tạo lực kẹp nghiền nát con mồi; {NO_HERO}.
@ bi_hai
[sigh] Nhưng phía sau sự kiên nhẫn và uy lực đáng sợ đó là một hiện tượng sinh học khốc liệt làm xót xa lòng người: Hiện tượng sát hại con thứ Cainism! :: {DOCTOR} trầm giọng, ánh mắt thoáng buồn khi lật giở trang tài liệu sinh thái học của loài chim này.
Nghiên cứu thực địa của Mullers và Amar năm 2015 trên Tạp Chí Điểu Học The Ostrich đã ghi nhận: :: Hình ảnh tư liệu trắng đen về chiếc tổ chim khổng lồ nằm cô độc giữa đầm lầy Bangweulu hoang vắng; {NO_HERO}.
Cò mỏ giày mẹ thường đẻ hai quả trứng trong mỗi mùa sinh sản để dự phòng trường hợp quả trứng đầu tiên bị hỏng hoặc con non bị chết yểu. :: Chiếc tổ chim khổng lồ bằng cỏ khô nổi giữa đầm lầy, bên trong có hai chú chim non lông tơ màu xám vừa nở; {NO_HERO}.
Thế nhưng nguồn thức ăn ở các đầm lầy nhiệt đới luôn biến động vô cùng khan hiếm, chim bố mẹ chỉ đủ sức kiếm mồi nuôi sống một đứa con duy nhất. :: Chim bố mẹ bay về tổ ngậm một con cá nhỏ, hai chú chim non há mỏ tranh giành thức ăn quyết liệt; {NO_HERO}.
Con non đầu lòng to lớn hơn sẽ liên tục dùng chiếc mỏ nhọn mổ và xua đuổi đứa em nhỏ yếu ớt ra khỏi tổ cho tới khi con thứ chết đói trong sự bất lực của chim mẹ! :: Con non đầu lòng to lớn hơn liên tục mổ và xua đuổi đứa em nhỏ yếu ớt ra khỏi tổ cho tới khi con thứ chết đói trong sự bất lực của chim mẹ; {NO_HERO}.
Đó là sự tàn nhẫn đến lạnh lùng của quy luật chọn lọc tự nhiên: thà bảo toàn một cá thể khỏe mạnh nhất còn hơn để cả hai cùng chết đói giữa vùng đầm lầy khắc nghiệt! :: Cảnh chim non đầu lòng giương đôi cánh xám đứng kiêu hãnh trên tổ dưới ánh hoàng hôn đầm lầy; {NO_HERO}.
@ am_ap
Bệnh nhân Cò Mỏ Giày không hề có bất kỳ rối loạn tâm thần nào! Mọi hành vi bất động và tiếng gõ mỏ súng máy đều là bản năng sinh tồn hoàn mỹ của kẻ thống trị đầm lầy! :: {DOCTOR} khẽ cúi đầu chào theo nghi thức cúi chào bill-bobbing của loài chim này, chú {SHOEBILL} cũng từ từ gật đầu đáp lễ một cách lịch thiệp lạ kỳ.
Chẩn đoán của Phòng Cấp Cứu Tạo Hóa: Tinh thần thép, sự kiên nhẫn vô địch và phản xạ săn mồi đạt cấp độ sát thủ hoàn hảo! :: {DOCTOR} ký tên đóng dấu xuất viện vào hồ sơ bệnh án số chín, khẽ mỉm cười nhìn chú chim cúi đầu chào từ biệt.
Toàn bộ mười ca bệnh nhân dị thường của ca trực đêm đã được khám nghiệm toàn diện và chuẩn xác một trăm phần trăm! :: Mười tập hồ sơ bệnh án dày cộp được xếp ngay ngắn trong chiếc cặp da màu nâu của Bác Sĩ Trưởng Khoa; {NO_HERO}.
Đồng hồ điểm đúng năm giờ sáng! Đã đến lúc toàn thể y bác sĩ tập hợp tại hội trường lớn cho buổi giao ban kịch tính nhất lịch sử! :: {DOCTOR} tháo ống nghe, cùng y tá sải bước về phía hội trường trung tâm của bệnh viện.
"""

# ==============================================================================
# S13: BUỔI GIAO BAN TOÀN VIỆN LÚC BÌNH MINH (PLOT TWIST)
# ==============================================================================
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
Vẹt Kakapo không cần bay vì suốt hàng triệu năm trên đảo New Zealand không hề có một loài thú ăn thịt nào săn đuổi nó! :: Cảnh bầy vẹt kakapo cổ đại sống yên bình giữa rừng dương xỉ nguyên sinh trù phú, cơ thể béo mập giúp chúng tích trữ năng lượng sống thọ tới sáu mươi năm; {NO_HERO}.
Nó đã đánh đổi năng lượng tốn kém của đôi cánh để đổi lấy tuổi thọ phi thường và trí nhớ không gian tuyệt đỉnh có thể nhớ từng gốc cây rừng! :: Biểu đồ sinh học so sánh mức tiêu hao năng lượng cực thấp của vẹt kakapo với các loài chim bay thông thường; {NO_HERO}.
Cá Mặt Trăng tiêu biến cuống đuôi vì hai chiếc vây lưng và vây hậu môn hoạt động như hai chiếc cánh chim bay dưới nước, đẩy nó lặn sâu tám trăm mét săn mồi ở tốc độ ba phẩy hai cây số một giờ! :: Mô phỏng động lực học chất lưu của dòng nước chảy mượt mà quanh cơ thể dẹt của cá mặt trăng lướt đi trong lòng đại dương; {NO_HERO}.
Cá Thòi Lòi rời khỏi nước để chiếm lĩnh toàn bộ vùng bãi bùn ngập mặn trù phú, nơi không một loài cá nào dưới nước có thể cạnh tranh nguồn thức ăn với nó! :: Bãi bùn ngập mặn Cà Mau bạt ngàn thức ăn tươi ngon, nơi bầy cá thòi lòi tự do tung tăng săn mồi không sợ cá lớn đe dọa; {NO_HERO}.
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

# ==============================================================================
# S14: KẾT THÚC CA TRỰC & BÀN GIAO (FINALE)
# ==============================================================================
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

# ==============================================================================
# SHORTS.MD
# ==============================================================================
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

save("s12.md", s12)
save("s13.md", s13)
save("s14.md", s14)
save("shorts.md", shorts)
print("Part 4 finished!")

