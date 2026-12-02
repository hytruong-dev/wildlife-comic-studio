# write_mega05_part2.py: Scenes 5 to 8
from pathlib import Path

CONTENT = Path("projects/mega-05-phong-cap-cuu-tao-hoa/content")

def save(fname, txt):
    p = CONTENT / fname
    p.write_text(txt.strip() + "\n", encoding="utf-8")
    print(f"Saved {fname}: {len(txt)} chars")

# ==============================================================================
# S05: PHÒNG CHỜ CẤP CỨU HỖN LOẠN #1 (INTERLUDE HÀI)
# ==============================================================================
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

# ==============================================================================
# S06: KHOA PHẪU THUẬT NÃO: BÁC SĨ THỰC TẬP ONG BẮP CÀY NGỌC
# ==============================================================================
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
@ don_dap
Để khuất phục gã khổng lồ này, ong bắp cày ngọc đã phát minh ra một quy trình đại phẫu hai bước chuẩn xác đến từng phần nghìn mi-li-mét! :: Sơ đồ giải phẫu hệ thần kinh của gián với các hạch thần kinh ngực và hạch não bộ phát sáng màu vàng cam; {NO_HERO}.
Bước thứ nhất trong ca mổ: ong lao xuống chớp nhoáng như một tia chớp xanh, dùng hàm kẹp chặt lấy khớp cổ con gián rồi uốn cong chiếc đuôi sắc nhọn. :: {WASP} bổ nhào xuống lưng gián, cong đuôi chích chính xác mũi kim đầu tiên vào khớp ngực trước của con mồi; {NO_HERO}.
Mũi tiêm đầu tiên này găm thẳng vào hạch thần kinh ngực, bơm vào một lượng độc tố làm tê liệt hoàn toàn hai chân trước của con gián trong vòng hai đến ba phút! :: Con gián ngã quỵ xuống đất, hai chân trước mềm oặt co giật nhẹ nhưng các chân sau vẫn còn cử động được; {NO_HERO}.
Hai chân trước bị liệt khiến con gián mất hoàn toàn khả năng vung chân karate để hất văng kẻ tấn công ra ngoài! :: Chiếc chân trước của gián mềm nhũn buông xuôi, tạo điều kiện thuận lợi cho con ong chuẩn bị cho bước phẫu thuật quyết định tiếp theo; {NO_HERO}.
@ tram_bi_an
Và đây mới là đỉnh cao rùng rợn của nghệ thuật phẫu thuật thần kinh côn trùng: Bước thứ hai trong ca đại phẫu! :: {DOCTOR} chỉ tay lên màn hình phóng đại cấu trúc não bộ côn trùng đang hiển thị trên tường phòng mổ.
Khi con gián đã bị vô hiệu hóa hai chân trước, con ong từ từ leo lên đầu con mồi một cách bình thản đến lạnh lùng. :: {WASP} trèo lên đỉnh đầu gián, dùng các chân mảnh khảnh giữ chặt hai bên hộp sọ của con mồi bất lực; {NO_HERO}.
Nó luồn chiếc vòi chích nọc dài xuyên qua lớp màng mềm ở khớp cổ, đâm thẳng vào bên trong hộp sọ cứng ngắc của con gián! :: Cận cảnh chiếc kim nọc của ong đâm xuyên qua khớp cổ đi thẳng vào trong hộp sọ tí hon của gián; {NO_HERO}.
Nghiên cứu kinh điển của giáo sư Frederic Libersat năm 2010 đã làm chấn động toàn bộ giới thần kinh học thế giới: :: Bản quét kính hiển vi điện tử hiển thị đầu kim nọc của ong có chứa hàng chục cảm biến cơ học và thụ thể hóa học siêu tinh vi; {NO_HERO}.
Đầu chiếc kim nọc của ong chứa các thụ thể xúc giác và hóa học tinh vi giúp nó tự cảm nhận được cấu trúc mô não và dò đường chuẩn xác trong bóng tối hộp sọ! :: Đồ họa hiển vi 3D mô phỏng đầu kim nọc của ong rẽ qua các mô não, phát hiện đúng vị trí hạch não dưới thực quản; {NO_HERO}.
Nó bỏ qua toàn bộ các vùng não khác, đâm trúng phóc vào hạch não dưới thực quản, nơi kiểm soát động lực vận động chủ động của con gián! :: Dòng nọc độc màu xanh ngọc bích tỏa ra phong tỏa các thụ thể dopamine và octopamine trong hạch não gián; {NO_HERO}.
@ hao_hung
Một lượng nọc độc chứa chất ức chế dẫn truyền thần kinh được bơm thẳng vào hạch não, lập tức khóa chặt các thụ thể dopamine của con mồi! :: Các phân tử độc tố bám chặt vào các thụ thể thần kinh, cắt đứt hoàn toàn tín hiệu phát động bước đi tự chủ từ não bộ; {NO_HERO}.
Kết quả của ca đại phẫu não bộ này kỳ diệu đến mức không tưởng: Con gián hoàn toàn không bị bại liệt cơ bắp! :: Con gián đứng dậy trên sáu chân, thân thể nguyên vẹn nhưng hai mắt mờ đục vô hồn như một cái xác không hồn; {NO_HERO}.
Toàn bộ hệ thống cơ quan nội tạng và các bó cơ bắp chân của nó vẫn khỏe mạnh và hoạt động hoàn hảo một trăm phần trăm! :: Đồ họa nhịp tim và phản xạ thần kinh tủy sống của con gián vẫn đập đều đặn, cơ thể hoàn toàn tươi sống nguyên vẹn; {NO_HERO}.
Nếu bạn ném nó xuống một vũng nước, bản năng tủy sống vẫn giúp nó bơi thoăn thoắt vào bờ để thoát thân! :: Hình ảnh con gián bơi lội trong nước khi bị rơi xuống hồ nước thí nghiệm của các nhà khoa học; {NO_HERO}.
Thế nhưng ở trên cạn, nó đã bị tước đoạt hoàn toàn ý chí sinh tồn! Nó mất sạch phản xạ tháo chạy và không còn chút động lực nào để tự mình bước đi! :: Hình ảnh con gián đứng yên ngoan ngoãn cúi đầu, để mặc chú {WASP} cắn đứt một nửa sợi râu dài rồi nắm lấy râu dắt đi như dắt một chú cún cưng! [laughter]
@ bi_hai
[sigh] Con gián đã chính thức biến thành một thây ma sống, một zombie ngoan ngoãn để con ong dắt đi hàng trăm mét vào chiếc hang tối dưới lòng đất! :: {WASP} dắt con gián bước vào một chiếc hang ngầm dưới lòng đất, bên cạnh là một quả trứng nhỏ xíu được đẻ dính chặt trên chân gián; {NO_HERO}.
Tại đó, con ong đẻ một quả trứng duy nhất dính chặt lên đùi con gián rồi dùng đất đá lấp kín miệng hang lại. :: Con gián zombie đứng yên bất động trong bóng tối hang ngầm, làm chiếc tủ lạnh chứa thịt tươi sống hoàn hảo cho ấu trùng ong; {NO_HERO}.
Khi ấu trùng nở ra, nó sẽ ăn các mô mỡ không thiết yếu trước, giữ cho con gián sống tươi ngon suốt mười ngày đêm cho tới khi hóa nhộng! :: Bản vẽ mô học cho thấy ấu trùng ong khéo léo tránh các cơ quan trọng yếu của gián để giữ vật chủ luôn sống sót; {NO_HERO}.
@ am_ap
Báo cáo Khoa Ngoại Thần Kinh của Phòng Cấp Cứu Tạo Hóa: Bệnh nhân sở hữu kỹ thuật mổ não đạt cấp bậc giáo sư tối cao của tự nhiên! :: {DOCTOR} vỗ tay khen ngợi, cẩn thận thu lại bộ dao kéo y tế và đưa cho cô ong một ống mật hoa ngọt ngào làm phần thưởng.
Tôi đề nghị cấp chứng chỉ hành nghề vi phẫu thuật danh dự cho cô nàng này ngay sau ca trực đêm hôm nay! :: {DOCTOR} mỉm cười ký tên vào hồ sơ bệnh án số sáu, vẫy tay chào cô ong ngọc đang say sưa nhấm nháp mật hoa.
Giờ thì mời toàn đội di chuyển khẩn cấp sang Khoa Tim Mạch và Hồi Sức Cấp Cứu! Một ca ngừng tim khổng lồ hai tấn đang báo động đỏ trên máy monitor điện tâm đồ! :: {DOCTOR} bước nhanh ra khỏi phòng mổ, hướng thẳng về phía phòng hồi sức tích cực ICU đang réo chuông liên hồi.
"""

# ==============================================================================
# S07: KHOA TIM MẠCH & HỒI SỨC: BỆNH NHÂN CÁ MẶT TRĂNG
# ==============================================================================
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
Đây chính là nhiệt độ đặc trưng của vùng biển sâu tám trăm mét dưới đáy đại dương thăm thẳm, nơi ánh sáng mặt trời không bao giờ rọi tới được! :: Đồ thị độ sâu đại dương hiển thị hành trình lặn thẳng đứng của cá mặt trăng từ mặt biển xuống vùng nước sâu thăm thẳm tám trăm mét; {NO_HERO}.
@ hao_hung
Mặc dù trông bề ngoài như một khối thịt lười biếng trôi nổi vô phương hướng, nhưng Cá Mặt Trăng thực chất là một thợ lặn đại dương vô cùng dũng mãnh! :: {MOLA} bơi giữa làn nước biển sâu tối đen, hai chiếc vây lưng và vây hậu môn dài ngoằng quạt nhịp nhàng đẩy khối thân hai tấn tiến về phía trước; {NO_HERO}.
Món ăn ưa thích duy nhất của nó là sứa biển, một loài thức ăn chứa tới chín mươi tám phần trăm là nước và cực kỳ nghèo nàn calo. :: Hàng đàn sứa biển trong suốt phát sáng lơ lửng dưới tầng nước sâu, {MOLA} mở chiếc miệng tròn nhỏ như chiếc mỏ chim hút từng con sứa vào bụng; {NO_HERO}.
Để duy trì được khối cơ thể hai tấn khổng lồ này, mỗi ngày chú cá phải lặn xuống vùng nước sâu băng giá bốn độ C hàng chục lần, nuốt chửng hàng trăm cân sứa biển! :: Dạ dày khổng lồ của cá mặt trăng chứa đầy dịch nhầy và các mảnh sứa biển đang được co bóp tiêu hóa chậm rãi; {NO_HERO}.
Và hai chiếc vây lưng vây bụng dài ngoằng kia hoạt động y hệt như hai chiếc cánh chim bay lượn trong lòng nước, đẩy khối thân hai tấn lướt đi ở tốc độ ba phẩy hai cây số một giờ! :: Mô phỏng động lực học chất lưu của dòng nước chảy mượt mà quanh cơ thể dẹt của cá mặt trăng lướt đi trong lòng đại dương; {NO_HERO}.
@ tram_bi_an
Nghiên cứu gắn chip vệ tinh theo dõi của tiến sĩ Nakamura năm 2015 đã hé lộ một hành vi sinh tồn phi thường của gã khổng lồ này: :: {DOCTOR} kẹp bản báo cáo vệ tinh đại dương lên bảng kẹp bệnh án, chỉ vào đường biểu diễn thân nhiệt của cá mặt trăng.
Sau nhiều giờ đồng hồ liên tục ngâm mình săn mồi dưới đáy biển sâu lạnh giá, thân nhiệt của con cá giảm sâu xuống mức nguy hiểm, làm tê liệt các phản xạ thần kinh. :: Hình ảnh đồ họa mô phỏng dòng máu lạnh ngắt chảy chậm chạp qua các mạch máu lớn của cá mặt trăng; {NO_HERO}.
Để không bị đông cứng và tử vong vì hạ thân nhiệt, nó buộc phải bơi thật nhanh ngược lên tầng mặt biển chan hòa ánh nắng ấm áp! :: Chú {MOLA} quạt mạnh hai vây rẽ nước lao vút từ tầng sâu tối tăm lên mặt biển ngập tràn ánh nắng rực rỡ; {NO_HERO}.
Lên tới mặt nước, nó nghiêng toàn bộ cơ thể dẹt hai tấn nằm phẳng lì nổi bồng bềnh trên mặt biển như một chiếc đĩa khổng lồ! :: Trên mặt biển xanh ngắt đầy nắng ấm, chú {MOLA} nằm ngửa một bên sườn phơi mình dưới ánh mặt trời rực rỡ; {NO_HERO}.
Diện tích bề mặt khổng lồ giúp nó hấp thu tối đa năng lượng mặt trời, nhanh chóng sưởi ấm lại dòng máu lạnh giá trước khi bắt đầu chuyến lặn tiếp theo! :: Các tia nắng mặt trời màu vàng ấm áp chiếu rọi làm tăng nhiệt độ lớp mỡ dưới da cá mặt trăng, nhịp tim trên monitor bắt đầu tăng dần lên; {NO_HERO}.
Đồng thời, tư thế nằm phơi nắng này còn là lời mời gọi chim mòng biển và các loài cá nhỏ kéo tới rỉa sạch hơn bốn mươi loài ký sinh trùng bám trên da nó! :: Đàn chim mòng biển đậu trên lưng cá mặt trăng nhặt từng con ký sinh trùng nhỏ xíu làm vệ sinh da miễn phí cho gã khổng lồ; {NO_HERO}.
@ hao_hung
Và chưa dừng lại ở đó! Bệnh nhân này còn nắm giữ một kỷ lục vô tiền khoáng hậu trong toàn bộ giới động vật có xương sống trên Trái Đất! :: {BOARD} bật sáng con số 300 triệu trứng rực rỡ bên cạnh biểu tượng sinh sản đại dương; {NO_HERO}.
Một con cá mặt trăng cái trưởng thành có thể đẻ tới ba trăm triệu quả trứng trong một mùa sinh sản duy nhất! Không một loài vật có xương sống nào trên hành tinh sánh kịp! :: Hàng triệu hạt trứng li ti lấp lánh như bụi sao trôi dạt trong làn nước biển bao la; {NO_HERO}.
Khi mới nở, ấu trùng cá mặt trăng bé xíu xiu chỉ dài vẻn vẹn hai mi-li-mét, thân hình có nhiều gai nhọn trông giống hệt như một chú cá nóc tí hon! :: Hình ảnh ấu trùng cá mặt trăng nhỏ xíu có gai nhọn xung quanh bơi lội giữa đàn sinh vật phù du; {NO_HERO}.
Từ một chấm nhỏ hai mi-li-mét đó, nó đã tăng trưởng khối lượng cơ thể lên tới hơn sáu mươi triệu lần để đạt mốc hai tấn như ngày hôm nay! :: Hình ảnh ấu trùng cá mặt trăng nhỏ xíu biến đổi dần thành khối đĩa khổng lồ hai tấn; {NO_HERO}.
Đó là sự bùng nổ sinh học vĩ đại nhất từng được ghi nhận trong toàn bộ lịch sử tiến hóa của giới động vật! :: Biểu đồ tăng trưởng thể tích nhảy vọt gấp sáu mươi triệu lần làm toàn bộ hội đồng y khoa phải trầm trồ kinh ngạc; {NO_HERO}.
@ am_ap
[laughter] Chẩn đoán của Phòng Cấp Cứu Tạo Hóa: Bệnh nhân hoàn toàn khỏe mạnh, chỉ bị hạ thân nhiệt sinh lý sau ca làm việc cật lực dưới đáy đại dương! :: {DOCTOR} xé một tờ đơn thuốc dặn y tá: Bật đèn sưởi hồng ngoại công suất lớn trong phòng khám và cho bệnh nhân nghỉ ngơi phơi nắng ấm áp!
Được sưởi ấm dưới dàn đèn hồng ngoại ấm áp, đôi mắt chú cá tròn xoe chớp chớp vẻ khoan khoái, nhịp tim trên máy monitor bắt đầu tăng đều đặn trở lại. :: Chú {MOLA} thở từng nhịp êm dịu, đường sóng điện tim ECG trên màn hình nhảy nhót những nhịp đập khỏe khoắn bình thường.
Ca cấp cứu tim mạch hoàn thành mỹ mãn! Giờ thì mời toàn đội di chuyển sang Khoa Hộp Sọ và Nha Khoa Dị Tật! Một ca bệnh răng nanh kinh hoàng đang đợi chúng ta! :: {DOCTOR} tắt tiếng chuông báo động của máy monitor, mỉm cười gật đầu chào bệnh nhân hai tấn rồi rảo bước sang phòng nha khoa.
"""

# ==============================================================================
# S08: KHOA HỘP SỌ & NHA KHOA DỊ TẬT: BỆNH NHÂN LỢN BABIRUSA
# ==============================================================================
s08 = """# scene08 | NHA KHOA DỊ TẬT | BỆNH NHÂN LỢN BABIRUSA | Khoa Hộp Sọ: Nanh dài tự đâm thủng trán | BỐN CHIẾC NANH CONG BỐN MƯƠI PHÂN | mood=hao_hung
@ hao_hung
Mời bệnh nhân số năm bước vào ghế nha khoa chuyên dụng! Một ca bệnh răng hàm mặt dị thường đến mức làm các nha sĩ lành nghề nhất cũng phải toát mồ hôi hột! :: {DOCTOR} đứng bên cạnh chiếc ghế nha khoa chuyên dụng có đèn rọi sáng rực rỡ, {BABIRUSA} đang ngượng ngùng bước vào phòng khám.
Đó là Lợn Hươu Babirusa đến từ những cánh rừng nhiệt đới ẩm ướt trên đảo Sulawesi hoang sơ thuộc đất nước Indonesia! :: Cận cảnh gương mặt da xám nhăn nheo của {BABIRUSA}, nổi bật là bốn chiếc răng nanh khổng lồ cong vút dị thường nhô ra ngoài; {NO_HERO}.
Chú lợn rụt rè ngồi lên chiếc ghế nha khoa bọc da êm ái, đưa hai móng trước lên xoa xoa vầng trán nhăn nheo với vẻ mặt đầy lo lắng. :: {BABIRUSA} ngồi ngay ngắn trên ghế nha khoa, bốn chiếc nanh nhô cao chĩa thẳng vào bóng đèn soi sáng; {NO_HERO}.
Hãy nhìn vào bộ hàm của anh chàng này mà xem! Đây không phải là răng nanh mọc bình thường, mà là một sự nổi loạn giải phẫu hoàn toàn đi ngược lại mọi quy luật tự nhiên! :: {DOCTOR} dùng kẹp nha khoa nhẹ nhàng nâng môi trên của bệnh nhân để kiểm tra chân răng.
Hai chiếc răng nanh hàm dưới mọc chìa ra ngoài mép môi nhọn hoắt như hai lưỡi gươm ngắn đã đủ làm kẻ thù khiếp vía rồi. :: Bản chụp X-quang xương hàm dưới của lợn babirusa với hai chiếc răng nanh cắm sâu vào xương hàm vững chắc; {NO_HERO}.
Hai chiếc nanh dưới này sắc như dao cạo, dùng để tự vệ và gạt phăng các đòn tấn công của đối thủ trong những cuộc chiến tranh giành lãnh thổ. :: Cận cảnh cạnh sắc của chiếc nanh hàm dưới mài mòn tự nhiên tạo thành mép cắt sắc bén; {NO_HERO}.
@ tram_bi_an
Nhưng điều làm cả giới y học kinh ngạc tột cùng lại nằm ở hai chiếc răng nanh của hàm trên! :: {DOCTOR} chỉ đầu kẹp y tế vào phần sống mũi của chú lợn, nơi hai chiếc nanh trên đâm xuyên qua lớp da mặt.
Thay vì mọc chúc xuống dưới để cắn xé thức ăn như loài lợn rừng hay hổ báo, hai chiếc răng nanh trên này lại mọc ngược hướng lên trời! :: Sơ đồ giải phẫu 3D hiển thị mầm răng nanh hàm trên xoay ngược một trăm tám mươi độ trong xương hàm; {NO_HERO}.
Khi bắt đầu phát triển ở độ tuổi trưởng thành, chúng đâm xuyên thẳng qua vòm miệng, xuyên thủng lớp da sống mũi của chính con lợn rồi uốn cong ngược về phía sau trán! :: Hình ảnh mô phỏng quá trình hai chiếc nanh nhọn hoắt xuyên thủng lớp da thịt sống mũi mọc trồi lên không trung; {NO_HERO}.
Chiếc nanh cong vút này có thể đạt chiều dài kỷ lục lên tới bốn mươi xăng-ti-mét, tạo thành một vòng cung hoàn mỹ ngay trước trán hộp sọ! :: {BOARD} hiển thị con số 40 cm cùng hình vẽ chiếc nanh cong vút phát sáng vàng kim; {NO_HERO}.
Không hề có men răng bao bọc bên ngoài, chiếc nanh này là ngà răng đặc quánh, tiếp tục mọc dài ra liên tục trong suốt toàn bộ cuộc đời của con vật! :: Kính hiển vi soi cấu trúc vi mô của ngà răng lợn babirusa với các ống ngà xếp khít nhau bền vững; {NO_HERO}.
@cast co_tro_ly
Bác sĩ trưởng khoa ơi em chụp CT cắt lớp sọ não cho nó mà hai tay em run bần bật! :: {NURSE} cầm tấm phim chụp cắt lớp vi tính CT hộp sọ giơ lên trước hộp đèn sáng, vẻ mặt đầy lo âu sợ hãi.
Đầu nhọn của cái nanh hàm trên nó cong sát sạt vào xương trán rồi! Chỉ cần nó gật đầu mạnh một cái là cái nanh tự cắm phập vào hộp sọ tự sát mất thôi bác sĩ ơi! :: {NURSE} dùng ngón tay chỉ vào khoảng cách hẹp nghèo nàn giữa chóp nanh nhọn hoắt và bề mặt xương trán của chú lợn; {NO_HERO}.
@ don_dap
Mối lo ngại của cô y tá hoàn toàn có cơ sở khoa học đàng hoàng! Nghiên cứu của nhà nhân chủng học Colin Groves năm 1980 đã ghi nhận những trường hợp cá biệt ngoài tự nhiên: :: {DOCTOR} kẹp tấm phim CT sọ não lên bảng đèn, dùng bút dạ đỏ khoanh tròn khoảng cách giữa đầu nanh và xương trán.
Ở những con lợn hươu đực sống quá thọ trong điều kiện nuôi nhốt hoặc hoang dã, răng nanh của chúng không ngừng mọc dài ra mỗi ngày. :: Bản vẽ giải phẫu hộp sọ lợn babirusa cổ đại cho thấy đầu răng nanh cong chạm vào bề mặt xương trán; {NO_HERO}.
Nếu độ cong của nanh quá hẹp, chóp nanh sắc nhọn có thể chạm vào xương trán, chèn ép mô sọ và thậm chí xuyên thủng hộp sọ gây tổn thương não bộ nghiêm trọng! :: Hình ảnh quét 3D hộp sọ hiển thị áp lực tiếp xúc giữa chóp răng nanh và bản xương ngoài của hộp sọ; {NO_HERO}.
Đó là lý do nhiều nhà khoa học thế kỷ trước từng gọi loài lợn này là sinh vật sở hữu vũ khí tự sát ngớ ngẩn nhất của tự nhiên! :: Hình vẽ minh họa biếm họa chú lợn tự đâm nanh vào trán bị gạch dấu hỏi chấm to tướng; {NO_HERO}.
@ hao_hung
Vậy tại sao tiến hóa lại ban tặng cho loài lợn này một bộ răng nanh nguy hiểm đến mức độ như thế này? :: {DOCTOR} khoanh tay trước ngực, đặt câu hỏi tu từ nhìn thẳng về phía các bác sĩ nội trú đang lắng nghe say mê.
Câu trả lời nằm ở quy luật chọn lọc giới tính khốc liệt suốt hàng triệu năm qua! :: Cảnh hai chú lợn babirusa đực đứng thẳng bằng hai chân sau giữa rừng nhiệt đới, dùng mõm và nanh gạt nhau trong cuộc chiến giành bạn tình; {NO_HERO}.
Các nghiên cứu thực địa gần đây đã chứng minh: lợn babirusa không hề dùng nanh trên để cắn hay đào bới thức ăn dưới đất! :: Chú lợn dùng mõm dẻo ủi nhẹ lớp lá mục tìm củ rễ cây chứ tuyệt đối không dùng nanh cày xới; {NO_HERO}.
Khi hai con đực giao đấu giành bạn tình, chúng đứng thẳng bằng hai chân sau như hai võ sĩ quyền anh, dùng mõm tì đè và gạt đòn của đối phương! :: Hai chú lợn đứng bằng hai chân sau giằng co quyết liệt giữa bụi cây rậm rạp; {NO_HERO}.
Cặp nanh cong vút trên mặt đóng vai trò như một chiếc khiên chắn bảo vệ đôi mắt và cổ họng của con đực trước những cú cắn hiểm ác của đối thủ! :: Đồ họa chuyển động chậm mô phỏng chiếc nanh trên gạt phăng cú đâm từ nanh dưới của đối thủ bảo vệ vùng mắt nhạy cảm; {NO_HERO}.
Đồng thời, con đực nào sở hữu cặp nanh dài và cong hoàn mỹ nhất sẽ chứng minh cho con cái thấy nó có bộ gen kiên cường và sức sống bền bỉ phi thường! :: Chú {BABIRUSA} đực kiêu hãnh ngẩng cao đầu khoe cặp nanh uốn lượn dưới ánh hoàng hôn rừng nhiệt đới; {NO_HERO}.
@ am_ap
[laughter] May mắn thay cho bệnh nhân của chúng ta hôm nay: chóp nanh vẫn cách xương trán tận hai xăng-ti-mét rưỡi, hoàn toàn an toàn và chưa cần phải mài bớt một mi-li-mét nào! :: {DOCTOR} mỉm cười dùng thước đo y tế kiểm tra khoảng cách, vỗ nhẹ vào bờ vai dày dặn của chú {BABIRUSA}.
Chẩn đoán của Phòng Cấp Cứu Tạo Hóa: Hàm răng kỳ dị nhưng là biểu tượng kiêu hãnh của tình yêu và lòng dũng cảm thảo nguyên nhiệt đới! :: {DOCTOR} đóng dấu ĐẠT CHUẨN lên bệnh án số năm, đưa cho chú lợn một túi quả ngọt tráng miệng.
Tôi chỉ cần vệ sinh sạch sẽ vùng chân răng xuyên qua sống mũi và bôi một lớp thuốc sát trùng nhẹ là anh chàng có thể tự tin đi tìm bạn gái được rồi! :: {DOCTOR} dùng tăm bông thấm thuốc sát trùng màu vàng lau nhẹ chân răng cho chú lợn, chú lợn híp mắt kêu ụt ịt tỏ vẻ hài lòng.
Hồ sơ Khoa Nha Khoa Dị Tật hoàn tất mỹ mãn! Giờ thì nghe kìa, tiếng la hét ngoài sảnh báo hiệu đợt náo loạn thứ hai vừa nổ ra! :: {DOCTOR} cất chiếc panh nha khoa, chạy vội ra hành lang xem chuyện gì đang xảy ra tiếp theo.
"""

save("s05.md", s05)
save("s06.md", s06)
save("s07.md", s07)
save("s08.md", s08)
print("Part 2 finished!")

