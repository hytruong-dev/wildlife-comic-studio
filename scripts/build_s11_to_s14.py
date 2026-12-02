# build_s11_to_s14.py
from pathlib import Path

CONTENT = Path("projects/mega-05-phong-cap-cuu-tao-hoa/content")

def write_file(filename, content):
    p = CONTENT / filename
    p.write_text(content.strip() + "\n", encoding="utf-8")
    print(f"Generated {filename}: {len(content)} chars")

# ==============================================================================
# S11: KHOA DA LIỄU & DỊ HÓA SINH: BỆNH NHÂN NHÍM LÔNG NHỌN
# ==============================================================================
s11 = """# scene11 | KHOA DA LIỄU | BỆNH NHÂN NHÍM LÔNG NHỌN | Khoa Dị Hóa Sinh: Kháng sinh tự nhiên trên gai | VI NGẠNH NGƯỢC VÀ LỚP MỠ TỰ CHỮA | mood=hao_hung
@ hao_hung
Bệnh nhân số tám, mời bước vào phòng khám Khoa Da Liễu và Dị Hóa Sinh! Chú Nhím Lông Nhọn béo tròn đang chầm chậm bước vào với mùi tinh dầu thông ngào ngạt! :: {PORCUPINE} lặc lè bước vào phòng khám da liễu có kệ tủ chứa đầy các lọ cồn sát trùng và ống nghiệm hóa học, {DOCTOR} đang cầm một chiếc kính lúp soi nổi.
Các đồng nghiệp có thấy điều gì kỳ lạ không? Trong khi cả phòng cấp cứu ai cũng sợ những chiếc gai nhọn trên lưng anh chàng này, thì bản thân con nhím lại có một thói quen vô cùng vụng về! :: {PORCUPINE} ngồi bệt xuống đất, ngửa mặt lên nhìn trần nhà rồi gãi đầu bằng chiếc chân sau ngắn cũn cỡn; {NO_HERO}.
Nhím lông nhọn Bắc Mỹ là một trong những loài gặm nhấm leo cây cừ khôi, nhưng đồng thời cũng là... kẻ ngã cây nhiều nhất trong vương quốc động vật! [laughter] :: Cảnh một chú nhím đang bám vào cành cây thông cao mười mét gặm vỏ cây, bỗng nhiên cành cây gãy đánh rắc một cái; {NO_HERO}.
Khi mải mê trèo lên những cành cây khẳng khiu để ăn vỏ cây và chồi non, những cú trượt chân tai hại thường xuyên khiến con nhím rơi tự do từ độ cao mười mét xuống đất! :: Chú nhím rơi từ trên cành cây cao xuống đất rậm rạp bụi cây gai, lăn lông lốc mấy vòng dưới thảm cỏ rừng; {NO_HERO}.
@ tram_bi_an
Và khi rơi xuống đất, điều không thể tránh khỏi là: hàng chục chiếc gai sắc nhọn trên lưng nó sẽ bị gãy và cắm phập ngược vào chính cơ thể của con nhím! :: Hình ảnh mô phỏng một vài chiếc gai nhọn cắm xuyên qua lớp da dày ở đùi và bụng của chính chú nhím sau cú ngã đau điếng; {NO_HERO}.
Vậy tại sao với hàng ngàn chiếc gai có vi ngạnh găm vào thịt như vậy, loài nhím lại không bao giờ bị nhiễm trùng máu hay chết vì hoại tử vết thương? :: {DOCTOR} dùng kẹp y tế gắp một sợi lông gai nhím đưa vào ống nghiệm chứa dung dịch hóa chất trong suốt để làm phản ứng phân tích.
Nghiên cứu kinh điển của giáo sư Uldis Roze được đúc kết trong cuốn sách về nhím Bắc Mỹ năm 2009 đã làm sáng tỏ một cơ chế dược lý phi thường: :: Bảng phân tích sắc ký chất béo hiển thị các đỉnh phổ phân tử của các axit béo tự do mạch tự nhiên; {NO_HERO}.
Toàn bộ bề mặt ngoài của ba mươi ngàn chiếc lông gai nhím được bao phủ bởi một lớp màng chất béo mỏng chứa đầy các axit béo tự do có tính kháng sinh cực mạnh! :: Kính hiển vi quang học soi lớp màng mỡ mỏng màu vàng óng ánh bao bọc quanh thân sợi gai nhím; {NO_HERO}.
@ don_dap
Các axit béo này có khả năng tiêu diệt và ức chế sự phát triển của vi khuẩn Gram dương, đặc biệt là tụ cầu vàng Staphylococcus aureus nguy hiểm! :: Đồ họa vi sinh vật hiển thị các tế bào vi khuẩn tụ cầu vàng bị lớp axit béo trên gai nhím phá hủy màng tế bào vỡ vụn; {NO_HERO}.
Đây thực chất là một lớp kem bôi kháng sinh tự nhiên mà tạo hóa đã hào phóng bôi sẵn lên từng chiếc mũi kim tiêm trên lưng con nhím! :: Hình ảnh minh họa sợi gai nhím được nhúng vào một lớp sáp kháng khuẩn tự nhiên trước khi mọc ra ngoài lớp da; {NO_HERO}.
Mỗi khi con nhím trượt chân ngã cây và tự đâm trúng gai của chính mình, lớp kháng sinh này sẽ lập tức khử trùng vết thương ngay tại chỗ! :: Vết đâm trên da nhím không hề bị sưng tấy mưng mủ, các tế bào biểu bì mau chóng phục hồi và lành lặn thần tốc; {NO_HERO}.
Nó hoạt động như một hệ thống an toàn tự động, đảm bảo rằng nếu vũ khí tự vệ phản chủ thì chủ nhân của nó vẫn bình an vô sự! :: {PORCUPINE} thản nhiên rũ lông một cái đánh xào xạc, không hề tỏ ra đau đớn hay khó chịu trước vết gai cũ; {NO_HERO}.
@ hao_hung
Chưa hết đâu nhé! Lớp mỡ kháng sinh này còn phát tán một mùi hương đặc trưng vào không khí mỗi khi nhím dựng đứng các sợi gai lên cảnh cáo kẻ thù! :: Luồng phân tử mùi hương màu tím nhạt tỏa ra từ các sợi gai dựng đứng cảnh báo các loài thú ăn thịt xung quanh; {NO_HERO}.
Đó là lời nhắn nhủ rõ ràng của tự nhiên: Tránh xa ra! Ở đây có ba mươi ngàn mũi kim tiêm tẩm thuốc tê và kháng sinh sẵn sàng phục vụ các bạn đấy! [laughter] :: {DOCTOR} nháy mắt mỉm cười nhìn chú {PORCUPINE} đang tò mò ngửi chiếc ống nghe trên bàn khám.
Tôi đã lấy mẫu chất béo trên lưng bệnh nhân để nuôi cấy vi sinh vật, và kết quả hoàn toàn vô trùng một trăm phần trăm! :: Bác sĩ giơ đĩa thạch thí nghiệm trong suốt không hề có một vết khuẩn lạc nào phát triển lên trước đèn soi.
@ am_ap
Chẩn đoán Khoa Da Liễu: Bệnh nhân sở hữu nhà máy sản xuất thuốc mỡ kháng sinh xịn nhất thế giới động vật! :: {DOCTOR} gật đầu hài lòng, xoa nhẹ cái mũi ươn ướt của chú nhím và ký tên vào hồ sơ bệnh án số tám.
Cho phép xuất viện! Nhưng dặn bệnh nhân lần sau leo trèo hái quả thì nhớ thắt dây an toàn cẩn thận nhé, ngã hoài làm bệnh viện tốn bông băng lắm đấy! [laughter] :: {DOCTOR} trao chiếc túi đựng vài củ cà rốt tươi ngon cho chú nhím làm quà xuất viện, chú nhím ôm chặt củ cà rốt mừng rỡ lon ton bước ra ngoài.
Giờ thì chuyển ngay sang phòng khám cuối cùng: Khoa Tâm Thần và Rối Loạn Hành Vi! Bệnh nhân số chín đang đứng như tượng đá ngoài hành lang! :: {DOCTOR} cởi chiếc áo găng tay da liễu, bước thẳng về phía cửa phòng khám tâm thần nơi chú cò mỏ giày đang đợi.
"""

# ==============================================================================
# S12: KHOA TÂM THẦN & RỐI LOẠN HÀNH VI: BỆNH NHÂN CÒ MỎ GIÀY
# ==============================================================================
s12 = """# scene12 | TÂM THẦN HỌC | BỆNH NHÂN CÒ MỎ GIÀY | Khoa Rối Loạn Hành Vi: Tượng đá biết xả súng | TIẾNG GÕ MỎ MỘT TRĂM MƯỜI LĂM ĐB | mood=tram_bi_an
@ tram_bi_an
Bốn giờ sáng. Căn phòng Khoa Tâm Thần và Rối Loạn Hành Vi chìm trong không gian yên ắng đến rợn người. :: Căn phòng khám có ánh sáng mờ ảo, {SHOEBILL} đứng sừng sững giữa phòng như một bức tượng điêu khắc bằng đá hoa cương xám, {DOCTOR} ngồi đối diện trên chiếc ghế xoay.
Bệnh nhân số chín: Cò Mỏ Giày, sinh vật thời tiền sử còn sót lại giữa những đầm lầy hoang sơ miền Trung châu Phi. :: Toàn cảnh chú {SHOEBILL} cao một mét hai, sải cánh dài hơn hai mét rưỡi, bộ lông màu xám tro cổ kính như một con khủng long bay bước ra từ kỷ Phấn Trắng; {NO_HERO}.
Từ lúc nhập viện lúc mười hai giờ đêm cho tới tận bây giờ, bệnh nhân này không hề nhấc chân lên một lần nào! :: Cận cảnh đôi chân dài khẳng khiu với những chiếc ngón chân xòe rộng bám chặt xuống sàn gạch men không hề lay chuyển một mi-li-mét; {NO_HERO}.
Hai mắt màu vàng nhạt nhìn trừng trừng vào một điểm vô định trên tường, mi mắt hoàn toàn không chớp, nhịp thở chậm đến mức mắt thường không thể nhận biết được! :: Cận cảnh đôi mắt lạnh lùng không chút cảm xúc của cò mỏ giày, chiếc mỏ guốc khổng lồ dài hai mươi tư xăng-ti-mét chúc xuống đầy uy nghi; {NO_HERO}.
@cast co_tro_ly
Bác sĩ ơi em mang hồ sơ vào mà em toát hết mồ hôi hột! Có phải con chim này bị trầm cảm giai đoạn cuối hay bị đông cứng cơ thể kiểu mèo liệt cứng không bác sĩ? :: {NURSE} rón rén bước vào phòng, tay ôm tập hồ sơ nép sát vào lưng bác sĩ thì thầm lo sợ.
@ don_dap
Không hề có chứng liệt cứng hay trầm cảm nào ở đây cả! Đây là trạng thái thiền định săn mồi đỉnh cao của kẻ săn mồi kiên nhẫn nhất thế giới tự nhiên! :: {DOCTOR} đứng dậy bước chậm rãi quanh chú chim, quan sát kỹ từng đường nét giải phẫu trên chiếc đầu to lớn khác thường.
Và khi tôi vừa bước tới trước mặt nó cách nửa mét... Cạch! Cạch! Cạch! Tách tách tách tách tách! :: Đột nhiên {SHOEBILL} ngửa cổ lên trời rồi đập liên hồi hai hàm mỏ vào nhau với tốc độ chóng mặt, tạo nên một chuỗi âm thanh đanh thép rền vang khắp phòng khám!
Tiếng va đập của hai hàm mỏ guốc khổng lồ vang lên rầm rầm như một khẩu súng máy AK-47 đang xả đạn liên thanh giữa chiến hào! [laughter] :: Sóng âm thanh cực mạnh phát ra từ chiếc mỏ làm rung chuyển cửa kính phòng khám, các y tá giật bắn người bịt chặt hai tai; {NO_HERO}.
@ tram_bi_an
Đó chính là nghi thức gõ mỏ bill-clattering độc nhất vô nhị của loài cò mỏ giày! :: {DOCTOR} bình tĩnh giơ chiếc máy đo độ ồn decibel lên đo cường độ âm thanh của tràng gõ mỏ vừa dứt.
Nghiên cứu của tiến sĩ Tomita năm 2014 đã đo được cường độ âm thanh của tràng gõ mỏ này lên tới một trăm mười lăm đê-xi-ben! :: {BOARD} bật sáng con số 115 dB cùng biểu tượng khẩu súng máy phát ra sóng âm thanh nhấp nháy đỏ rực; {NO_HERO}.
Tiếng gõ mỏ đanh thép này có thể truyền xa hàng cây số qua những thảm cói đầm lầy rậm rạp, dùng để chào hỏi bạn tình và xua đuổi các đối thủ xâm phạm lãnh thổ! :: Cảnh đầm lầy châu Phi mênh mông lúc rạng đông, tiếng gõ mỏ vang rền làm bầy linh dương và chim nước bay toán loạn; {NO_HERO}.
Chiếc mỏ khổng lồ dài tới hai mươi tư xăng-ti-mét của nó kết thúc bằng một chiếc móc câu sắc lẹm như mũi mác thép! :: Hình ảnh phóng to chóp mỏ của cò mỏ giày với chiếc móc cong nhọn hoắt có thể chém đứt đôi một con cá phổi dài một mét; {NO_HERO}.
@ bi_hai
[sigh] Nhưng phía sau sự kiên nhẫn và uy lực đáng sợ đó là một hiện tượng sinh học khốc liệt làm xót xa lòng người: Hiện tượng sát hại con thứ Cainism! :: {DOCTOR} trầm giọng, ánh mắt thoáng buồn khi lật giở trang tài liệu sinh thái học của loài chim này.
Nghiên cứu của Mullers và Amar năm 2015 đã ghi nhận: Cò mỏ giày mẹ thường đẻ hai quả trứng trong mỗi mùa sinh sản để dự phòng rủi ro. :: Chiếc tổ chim khổng lồ bằng cỏ khô nổi giữa đầm lầy, bên trong có hai chú chim non lông tơ màu xám vừa nở; {NO_HERO}.
Nhưng khi thức ăn khan hiếm ở đầm lầy nhiệt đới, chim mẹ chỉ đủ sức nuôi dưỡng một đứa con duy nhất. :: Con non đầu lòng to lớn hơn liên tục mổ và xua đuổi đứa em nhỏ yếu ớt ra khỏi tổ cho tới khi con thứ chết đói trong sự bất lực của chim mẹ; {NO_HERO}.
Đó là sự tàn nhẫn đến lạnh lùng của quy luật chọn lọc tự nhiên: thà bảo toàn một cá thể khỏe mạnh nhất còn hơn để cả hai cùng chết đói giữa vùng đầm lầy khắc nghiệt! :: Cảnh chim non đầu lòng giương đôi cánh xám đứng kiêu hãnh trên tổ dưới ánh hoàng hôn đầm lầy; {NO_HERO}.
@ am_ap
Bệnh nhân Cò Mỏ Giày không hề có rối loạn tâm thần! Mọi hành vi bất động và tiếng gõ mỏ súng máy đều là bản năng sinh tồn hoàn mỹ của kẻ thống trị đầm lầy! :: {DOCTOR} khẽ cúi đầu chào theo nghi thức cúi chào bill-bobbing của loài chim này, chú {SHOEBILL} cũng từ từ gật đầu đáp lễ một cách lịch thiệp lạ kỳ.
Hồ sơ Khoa Tâm Thần và Rối Loạn Hành Vi đóng lại! Mười ca bệnh nhân dị thường của ca trực đêm đã được khám nghiệm toàn diện và chuẩn xác một trăm phần trăm! :: {DOCTOR} gấp lại tập hồ sơ bệnh án cuối cùng, nhìn qua cửa sổ thấy chân trời phía đông bắt đầu ửng hồng ánh bình minh.
Chuông giao ban toàn viện chuẩn bị điểm năm giờ sáng! Đã đến lúc toàn thể y bác sĩ tập hợp tại hội trường lớn cho buổi giao ban kịch tính nhất lịch sử! :: {DOCTOR} tháo ống nghe, cùng y tá sải bước về phía hội trường trung tâm của bệnh viện.
"""

# ==============================================================================
# S13: BUỔI GIAO BAN TOÀN VIỆN LÚC BÌNH MINH (PLOT TWIST)
# ==============================================================================
s13 = """# scene13 | GIAO BAN BÌNH MINH | HỘI CHẨN TOÀN VIỆN | Buổi Giao Ban Plot Twist: Đỉnh cao tiến hóa | LỖI THIẾT KẾ HAY TUYỆT TÁC TỰ NHIÊN | mood=nghiem_trang_gia
@ nghiem_trang_gia
Năm giờ sáng. Những tia nắng bình minh đầu tiên của ngày mới bắt đầu chiếu xuyên qua khung cửa kính lớn của Hội Trường Giao Ban Toàn Viện. :: Ánh nắng ban mai màu vàng cam rực rỡ tràn ngập hội trường bệnh viện, các dãy ghế gỗ chật kín các bác sĩ, y tá và chuyên gia sinh học mặc áo blouse trắng.
Trên bục trung tâm, mười tập hồ sơ bệnh án dày cộp được xếp ngay ngắn thành hàng trước mặt tôi. :: {DOCTOR} đứng trên bục giảng gỗ cổ điển, hai tay chống xuống mặt bàn, ánh mắt sắc sảo nhìn bao quát toàn bộ hội trường đang im phăng phắc.
Phía sau lưng tôi, bảng điện tử khổng lồ đang chiếu sáng hình ảnh chân dung của toàn bộ mười bệnh nhân quái kiệt vừa trải qua ca trực đêm sinh tử! :: {BOARD} sáng rực rỡ với mười bức chân dung sống động: Khỉ Đột, Nhện Lặn, Cá Thòi Lòi, Ong Ngọc, Cá Mặt Trăng, Vẹt Kakapo, Lợn Babirusa, Hươu Cao Cổ, Nhím Lông Nhọn và Cò Mỏ Giày.
Các đồng nghiệp thân mến! Suốt năm tiếng đồng hồ vừa qua, chúng ta đã tiếp nhận mười ca bệnh được người đời coi là những lỗi thiết kế ngớ ngẩn nhất của tạo hóa! :: {DOCTOR} chỉ tay lần lượt vào từng bức chân dung trên bảng chiếu.
@ bi_hai
[sigh] Hãy nghe những lời chê bai mà người ta từng gán cho mười sinh vật này mà xem: :: {DOCTOR} lật giở một tập tài liệu có in các dòng chữ mỉa mai và các định kiến sai lệch trong dư luận.
Một con chim vẹt nặng bốn cân không biết bay, mỗi lần xuống đất thì nhảy dù úp bụng ngã lăn quay! :: Hình ảnh biếm họa chú vẹt kakapo béo tròn rơi tự do cắm đầu xuống đất trong tiếng cười nhạo; {NO_HERO}.
Một con cá hai tấn không có đuôi bơi lờ đờ giả chết trên mặt biển, để cho ký sinh trùng bu kín người! :: Hình ảnh chú cá mặt trăng dẹt mỏng trôi nổi vô định như một chiếc đĩa vỡ trên đại dương; {NO_HERO}.
Một con lợn rừng mọc răng nanh đâm ngược vào trán tự sát, một con cá bỏ bơi dưới nước đòi đi bộ trên cạn, và một con khỉ đột cơ bắp lực sĩ nhưng bụng chứa toàn khí gas! :: Hình vẽ minh họa hài hước các dị tật giải phẫu của lợn babirusa, cá thòi lòi và khỉ đột; {NO_HERO}.
@ don_dap
Liệu đây có phải là những sai lầm ngớ ngẩn của quá trình tiến hóa sinh học như nhiều người vẫn thường lầm tưởng không? :: {DOCTOR} gõ mạnh chiếc bút bi xuống mặt bục giảng, giọng nói đanh thép vang vọng khắp hội trường lớn.
Câu trả lời của tôi, với tư cách là Bác Sĩ Trưởng Khoa, là: HOÀN TOÀN KHÔNG! [surprise-wa] :: Cận cảnh {DOCTOR} lắc đầu dứt khoát, ánh mắt rực sáng niềm tự hào và thán phục vô bờ bến đối với thiên nhiên diệu kỳ.
Đây không phải là lỗi thiết kế! Mà đây chính là những tuyệt tác thích nghi tối thượng vượt qua mọi giới hạn tưởng tượng của con người! :: Toàn bộ các bác sĩ nội trú dưới hội trường đồng loạt ngẩng đầu lên chăm chú lắng nghe, tiếng xì xào bàn tán im bặt; {NO_HERO}.
@ hao_hung
Hãy nhìn vào bản đồ thời gian tiến hóa hàng trăm triệu năm mà xem! :: Màn hình máy chiếu bật sáng sơ đồ cây phả hệ sinh học từ kỷ Cambri đến hiện đại với hàng triệu nhánh tiến hóa rực rỡ sắc màu; {NO_HERO}.
Vẹt Kakapo không cần bay vì suốt hàng triệu năm trên đảo New Zealand không hề có một loài thú ăn thịt nào săn đuổi nó! :: Cảnh bầy vẹt kakapo cổ đại sống yên bình giữa rừng dương xỉ nguyên sinh trù phú, cơ thể béo mập giúp chúng tích trữ năng lượng sống thọ tới sáu mươi năm; {NO_HERO}.
Nó đã đánh đổi năng lượng tốn kém của đôi cánh để đổi lấy tuổi thọ phi thường và trí nhớ không gian tuyệt đỉnh có thể nhớ từng gốc cây rừng! :: Biểu đồ sinh học so sánh mức tiêu hao năng lượng cực thấp của vẹt kakapo với các loài chim bay thông thường; {NO_HERO}.
Cá Mặt Trăng tiêu biến cuống đuôi vì hai chiếc vây lưng và vây hậu môn hoạt động như hai chiếc cánh chim bay dưới nước, đẩy nó lặn sâu tám trăm mét săn mồi ở tốc độ ba phẩy hai cây số một giờ! :: Mô phỏng động lực học chất lưu của dòng nước chảy mượt mà quanh cơ thể dẹt của cá mặt trăng lướt đi trong lòng đại dương; {NO_HERO}.
@ don_dap
Cá Thòi Lòi rời khỏi nước để chiếm lĩnh toàn bộ vùng bãi bùn ngập mặn trù phú, nơi không một loài cá nào dưới nước có thể cạnh tranh nguồn thức ăn với nó! :: Bãi bùn ngập mặn Cà Mau bạt ngàn thức ăn tươi ngon, nơi bầy cá thòi lòi tự do tung tăng săn mồi không sợ cá lớn đe dọa; {NO_HERO}.
Nhện Lặn Chuông chinh phục đáy hồ nước ngọt bằng lá phổi vật lý trao đổi oxy suốt hai mươi tư giờ, biến môi trường tử thần thành pháo đài sinh sản an toàn tuyệt đối! :: Chiếc chuông lặn dưới đáy hồ phát sáng lung linh, nơi những chú nhện non an toàn nở ra mà không sợ chim săn mồi; {NO_HERO}.
Hươu Cao Cổ đẩy huyết áp lên ba trăm mi-li-mét thủy ngân và trang bị mạng lưới Rete Mirabile để độc quyền nguồn lá non trên ngọn cây cao năm mét mà không loài ăn cỏ nào với tới được! :: Chú hươu cao cổ vươn cổ thưởng thức những chồi non tươi mọng nhất trên đỉnh ngọn cây keo thảo nguyên châu Phi; {NO_HERO}.
@ am_ap
Mỗi một nét giải phẫu mà chúng ta coi là dị thường hay khiếm khuyết thực chất là một lời giải đáp thiên tài của tự nhiên trước những thử thách sinh tồn nghiệt ngã nhất! :: {DOCTOR} đặt tay lên ngực áo, xúc động nhìn về phía mười bức chân dung bệnh nhân đang tỏa sáng rực rỡ.
Tạo hóa không hề tạo ra những cỗ máy hoàn hảo theo quy chuẩn cứng nhắc của con người. Tự nhiên tạo ra sự đa dạng muôn màu muôn vẻ để sự sống có thể đâm chồi ở bất kỳ ngóc ngách nào trên Trái Đất! :: Toàn bộ hội trường đứng dậy vỗ tay vang dội, tiếng vỗ tay rộn rã xua tan đi màn đêm lạnh giá của ca trực bão táp; {NO_HERO}.
Hội Chẩn Toàn Viện tuyên bố: Toàn bộ mười bệnh nhân đều đạt chuẩn sức khỏe sinh tồn xuất sắc! Chuẩn bị làm thủ tục xuất viện trong vinh quang! :: {DOCTOR} mỉm cười rạng rỡ, ký tên vào tấm biên bản hội chẩn toàn viện rồi bước xuống bục giảng trong tiếng hoan hô.
"""

# ==============================================================================
# S14: KẾT THÚC CA TRỰC & BÀN GIAO (FINALE)
# ==============================================================================
s14 = """# scene14 | XUẤT VIỆN | KẾT THÚC CA TRỰC | Bàn Giao Ca Trực: Tạm biệt 10 quái kiệt | HỒ SƠ MẬT CHUYẾN TÀU TỐC HÀNH | mood=am_ap
@ am_ap
Sáu giờ sáng. Bầu trời ngoài kia đã trong xanh trở lại, những giọt sương mai đọng lấp lánh trên những chiếc lá cây ngoài sân bệnh viện. :: Khung cảnh sân bệnh viện buổi sáng sớm trong lành, chim hót líu lo trên cành cây, những vạt nắng vàng tươi chiếu rọi lên các bậc thềm đá hoa cương; {NO_HERO}.
Cửa sảnh lớn của Bệnh Viện Đa Khoa Tiến Hóa mở toang đón gió sớm. Và giờ phút chia tay đầy xúc động đã chính thức điểm. :: {DOCTOR} trong chiếc áo blouse trắng tinh tươm cùng {NURSE} đứng ở bậc thềm sảnh lớn, trên tay cầm mười tấm giấy chứng nhận xuất viện danh dự.
Mười bệnh nhân quái kiệt của chúng ta đã xếp thành hàng ngay ngắn trước sảnh lớn, mỗi người mang một vẻ mặt rạng rỡ và tự tin hơn bao giờ hết! :: Toàn cảnh {HERO_S} đứng tề tựu đông đủ bên nhau trên sân cỏ xanh mướt của bệnh viện, ánh ban mai chiếu rực rỡ lên từng gương mặt ngộ nghĩnh.
Chú Khỉ Đột Lưng Bạc ôm một giỏ táo tươi, bụng vẫn to tròn nhưng đã hết đau, vẫy cánh tay cơ bắp lực sĩ chào tạm biệt các bác sĩ! :: {GORILLA} đứng thẳng người, một tay xách giỏ táo, tay kia vẫy chào vui vẻ với nụ cười thân thiện; {NO_HERO}.
@ hao_hung
Chú Cá Thòi Lòi nhảy chồm chồm trên khay bùn tạm biệt, nháy đôi mắt lồi tinh nghịch rồi lặn tọt vào chiếc xe bồn nước chuyên dụng để về lại rừng Cà Mau! :: {MUDSKIPPER} nhảy một cú ngoạn mục lên mép bồn xe nước cứu hộ, vẫy vây ngực chào tạm biệt mọi người; {NO_HERO}.
Cô Ong Bắp Cày Ngọc bay lượn một vòng quanh đầu tôi như một lời cảm ơn duyên dáng, chiếc thân xanh ngọc bích lấp lánh dưới ánh bình minh trước khi bay vút lên bầu trời! :: {WASP} chao lượn trên nền trời xanh biếc, để lại một vệt sáng lung linh trong không trung; {NO_HERO}.
Chú Cá Mặt Trăng hai tấn được cần cẩu nhẹ nhàng nâng bổng lên xe chuyên dụng chuyển thẳng ra vịnh biển để tiếp tục những chuyến lặn sâu tám trăm mét! :: {MOLA} nằm trên võng bạt cứu hộ của cần cẩu, đôi mắt to tròn chớp chớp ngơ ngác chào khán giả trước khi xe khởi hành; {NO_HERO}.
Chú Vẹt Kakapo béo tròn được tặng một chiếc ba-lô nhỏ chứa đầy hạt thông, lon ton đi bộ theo các nhân viên bảo tồn New Zealand với nụ cười mãn nguyện! :: {KAKAPO} đeo chiếc ba-lô mini màu đỏ, đi lạch bạch từng bước vững chãi trên thảm cỏ, thỉnh thoảng quay đầu lại vẫy cánh; {NO_HERO}.
@ am_ap
Chú Lợn Hươu Babirusa kiêu hãnh khoe bốn chiếc răng nanh cong vút đã được làm sạch sáng bóng, bước đi tự tin về lại hòn đảo nhiệt đới hoang dã! :: {BABIRUSA} ngẩng cao đầu sải bước dũng mãnh, ánh sáng phản chiếu lấp lánh trên cặp nanh cong hoàn mỹ; {NO_HERO}.
Quý cô Hươu Cao Cổ sải những bước chân thanh tao qua cổng bệnh viện, chiếc cổ dài hai mét vươn cao đón những làn gió mát lành của thảo nguyên! :: {GIRAFFE} bước đi uyển chuyển trong nắng mai, bóng dáng cao lều nghều in dài trên con đường rợp bóng cây; {NO_HERO}.
Chú Cò Mỏ Giày khẽ cúi đầu chào lịch thiệp, rồi đột ngột xòe đôi cánh rộng hai mét rưỡi bay vút lên không trung xé toạc làn sương sớm! :: {SHOEBILL} dang rộng đôi cánh khổng lồ màu xám tro, bay lượn uy nghi trên nền trời bình minh rực rỡ; {NO_HERO}.
Và chú Nhím Lông Nhọn cùng chú Nhện Lặn Chuông tí hon cũng đã yên vị trong những chiếc lồng sinh thái an toàn để trở về với thiên nhiên hoang dã! :: {PORCUPINE} và {SPIDER} trong bể thủy tinh mini được các tình nguyện viên cẩn thận đưa lên xe chuyên dụng; {NO_HERO}.
@ nghiem_trang_gia
[sigh] Tôi hít một hơi thật sâu làn không khí trong lành của buổi sớm mai, cất chiếc ống nghe y tế vào túi áo khoác. :: {DOCTOR} đứng trên bậc thềm nhìn theo đoàn xe khuất dần sau rặng cây xanh, một nụ cười ấm áp nở trên môi.
Ca trực đêm kinh hoàng nhất cuộc đời làm bác sĩ của tôi đã kết thúc. Nhưng bài học mà mười sinh vật kỳ dị này để lại sẽ mãi mãi in đậm trong trái tim của chúng ta: :: Cận cảnh gương mặt đôn hậu và ánh mắt tràn đầy cảm xúc của {DOCTOR} nhìn thẳng vào ống kính máy quay.
Trong thế giới tự nhiên kỳ diệu này, không có sinh vật nào là sai sót, không có lỗi thiết kế nào là vô nghĩa. Mọi sự sống đều là một kiệt tác hoàn mỹ của mẹ Trái Đất! :: Bức tranh toàn cảnh thiên nhiên bao la với rừng rậm, đại dương, thảo nguyên và bầu trời xanh ngắt nơi muôn loài cùng chung sống hòa hợp; {NO_HERO}.
@ tram_bi_an
Tu... tu... tuuuu! Bất thình lình, một tiếng còi tàu hơi nước trầm đục và ma mị từ đâu vang vọng lại qua thung lũng sương mù dày đặc! :: Xa xa nơi đường ray xe lửa cổ uốn lượn quanh chân núi, một vệt khói trắng bốc lên cuồn cuộn giữa màn sương sớm bảng lảng; {NO_HERO}.
Tiếng còi tàu hú lên từng hồi dồn dập, báo hiệu chuyến tàu tốc hành xuyên đêm chở mười hành khách bí ẩn nhất hành tinh sắp lăn bánh vào ga! :: Cận cảnh đầu máy xe lửa hơi nước khổng lồ màu đen tuyền phong cách Art Deco thập niên 1930 với đèn pha vàng rực chiếu sáng đường ray; {NO_HERO}.
Một vụ án mất tích bí ẩn vừa xảy ra trên chuyến tàu tốc hành vượt bão tuyết! Và thám tử tài ba sẽ phải vào cuộc để vén màn mười bí mật sinh học gây sốc tiếp theo! :: Tấm vé tàu hỏa cổ điển đục lỗ mang dòng chữ HỒ SƠ MẬT MEGA 06: CHUYẾN TÀU TỐC HÀNH XUYÊN ĐÊM hiện lên trên màn hình trước khi khép lại; {NO_HERO}.
@ hao_hung
Cảm ơn toàn thể các đồng nghiệp và quý khán giả đã đồng hành cùng tôi qua ca trực đêm đáng nhớ này! Hẹn gặp lại các bạn trên Chuyến Tàu Tốc Hành Bí Ẩn của phần Mega tiếp theo! :: {DOCTOR} mỉm cười giơ tay vẫy chào tạm biệt khán giả trong khi nền nhạc tươi vui vang lên khép lại tập phim.
"""

# ==============================================================================
# SHORTS.MD
# ==============================================================================
shorts = """## PHÒNG CẤP CỨU TẠO HÓA | 10 BỆNH NHÂN DỊ THƯỜNG
@ don_dap
Mười hai giờ đêm tại Phòng Cấp Cứu Tạo Hóa! Còi báo động đỏ réo vang khi mười ca bệnh kỳ dị nhất hành tinh cùng lúc ùa vào viện! :: Còi báo động đỏ chớp nháy liên hồi, {DOCTOR} quàng vội ống nghe lao ra sảnh cấp cứu đón mười cáng bệnh nhân xếp hàng chen chúc.
Anh Khỉ Đột Lưng Bạc nặng hai trăm cân, đấm bẹp cả đầu xe hơi nhưng đang nằm khóc ròng vì... bụng đầy khí gas! :: {GORILLA} ôm cái bụng tròn ủng như quả bóng bay rên rỉ, bên cạnh là tấm phim X-quang chụp ổ bụng chứa toàn bọt khí lên men; {NO_HERO}.
Chú Cá Thòi Lòi nhảy chồm chồm kiên quyết không thở dưới nước, đòi đi bộ bằng hai cái vây ngực và leo tót lên rèm cửa sổ! :: {MUDSKIPPER} dùng hai vây ngực chống nạng nhảy lóc chóc quanh chân bác sĩ rồi leo tót lên mép rèm cửa trố mắt nhìn; {NO_HERO}.
Cô Ong Bắp Cày Ngọc vừa vào đã giật dao mổ, đòi chích nọc vào não gián để biến nạn nhân thành zombie dắt đi như cún cưng! :: {WASP} cầm dao vi phẫu thuật bay lượn tự tin, phía dưới là chú gián ngoan ngoãn cúi đầu bước theo sau; {NO_HERO}.
Khối thịt hai tấn Cá Mặt Trăng nằm bẹp dí làm máy đo tim báo lỗi, hóa ra chỉ đang nằm nghiêng phơi nắng sau chuyến lặn tám trăm mét săn sứa! :: {MOLA} khổng lồ nằm ngửa trên cáng cứu thương mắt to tròn ngơ ngác, monitor ECG bên cạnh nhảy số nhịp tim chậm rì; {NO_HERO}.
Vẹt Kakapo béo tròn bốn cân trèo lên nóc tủ thuốc biểu diễn màn nhảy dù úp bụng xuống đống gối bông của y tá! :: {KAKAPO} xòe hai cánh ngắn cũn rơi tự do úp nguyên cái bụng mỡ tròn vo xuống đống gối y tế trắng tinh; {NO_HERO}.
Lợn Babirusa với bốn chiếc nanh cong vút đâm xuyên qua sống mũi uốn ngược về trán, suýt nữa thì tự đâm thủng sọ não! :: {BABIRUSA} giơ móng vuốt ve hai chiếc nanh hàm trên mọc ngược uốn cong chạm sát xương trán chụp trên phim CT; {NO_HERO}.
Hươu Cao Cổ đo huyết áp nhảy vọt lên ba trăm mi-li-mét thủy ngân, tim nặng mười một cân bơm máu ngược chiều trọng lực lên chiếc cổ hai mét! :: {GIRAFFE} quấn dải băng đo huyết áp đỏ quanh cổ dài, đồng hồ áp suất nhảy mốc ba trăm mi-li-mét thủy ngân rung bần bật; {NO_HERO}.
Nhím Lông Nhọn cọ tường rụng lả tả ba mươi ngàn chiếc gai có ngạnh ngược, nhưng trên gai tẩm sẵn lớp mỡ kháng sinh tự chữa lành thần tốc! :: {PORCUPINE} xù ba mươi ngàn chiếc gai nhọn trắng đen, một sợi gai phóng to dưới kính hiển vi lộ rõ lớp màng mỡ kháng khuẩn; {NO_HERO}.
Và Cò Mỏ Giày đứng bất động như tượng đá suốt hai tiếng rồi bất thình lình gõ mỏ vang rền một trăm mười lăm đê-xi-ben như súng máy AK! :: {SHOEBILL} ngửa cổ đập hai hàm mỏ guốc khổng lồ vào nhau phát ra tia lửa và âm thanh súng máy làm y tá giật bắn người; {NO_HERO}.
Liệu đây là mười lỗi thiết kế ngớ ngẩn của tự nhiên hay đỉnh cao thích nghi sinh tồn của tạo hóa? Bấm ngay vào video dài để cùng Bác Sĩ Trưởng Khoa giải phẫu ca trực đêm kinh hoàng này nhé! :: {DOCTOR} giơ bảng kẹp bệnh án da đen chỉ tay vào liên kết video dài với nụ cười sắc sảo đầy lôi cuốn.
"""

write_file("s11.md", s11)
write_file("s12.md", s12)
write_file("s13.md", s13)
write_file("s14.md", s14)
write_file("shorts.md", shorts)
print("Scenes 11 to 14 and shorts written successfully!")

