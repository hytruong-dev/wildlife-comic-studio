from pathlib import Path
import json
root=Path('../../..').resolve()
moods=json.loads((root/'config/voice_personas.json').read_text(encoding='utf8'))['moods']
story=Path('../gemini_v2/story.txt').read_text(encoding='utf-8-sig').splitlines()
story[0]='Một con nhện đang chìm xuống đáy hồ… Khoan! Đừng cứu! Thấy cái túi bạc bên bụng kia không? Nó vừa đi lấy không khí về. Và nó sắp mở cửa nhà!'
story[1]='Ủa? Hàng xóm mới nhà tôi có tám chân, chẳng có mang… mà lại dám chuyển cả phòng ngủ xuống dưới nước! Thế thì, thở kiểu gì đây?'
story[48]='Con nhện này vừa lấy không khí… bằng bụng! Nó sống dưới nước, nhưng vẫn phải thở khí trời. Ủa, vậy sao nó không bị ngạt?'
story[50]='Bất ngờ nhất là lúc nó nghỉ. Ô xi hòa tan trong nước có thể đi vào bóng khí, bù cho phần nhện vừa dùng. Căn nhà này… biết thở!'
story[51]='Nhưng khí ni tơ lại dần thoát ra ngoài. Căn phòng cứ nhỏ đi, nhỏ đi… Thế là tám chân lại phải bơi lên. Đi lấy thêm… phòng khách!'
story[27]='Hai nhà nghiên cứu đã dùng cảm biến nhỏ để đo lượng ô xi trong chuông. Kết quả? Trong điều kiện phù hợp, nhện có thể ở dưới nước hơn một ngày!'
story[4]='Muốn nhìn thấy bí mật đầu tiên, bạn chỉ cần tưởng tượng một cái cốc trong suốt. Chẳng có gì cả, đúng không? Chủ nhà của chúng ta phản đối!'
story[26]='Giờ cho nó chạy nước rút đuổi theo bữa tối! Nó sẽ cần nhiều dưỡng khí hơn. Bởi vậy, hỏi nhện lặn được mấy tiếng, mà chưa biết nó đang làm gì, thì hơi khó trả lời.'
jobs=[]
for i in [48,49,50,51,*range(48)]:
 t=story[i].replace('ô xy','ô xi').replace('Ô xy','Ô xi')
 mood='hao_hung'
 if i in [3,7,11,14,19,21,23,25,27,28,30,32,34,38,44,47,50]:mood='tram_bi_an'
 if i in [2,6,12,16,17,26,33,35,36]:mood='don_dap'
 if i in [39,40,41,42,43]:mood='am_ap'
 if i in [18,31,37,51]:mood='bi_hai'
 r=moods[mood]
 ref={1:'cast_chu_ngo_ngac',45:'cast_chu_ngo_ngac'}.get(i)
 jobs.append(dict(text=t,ref=str(root/(f'assets/voice_refs/{ref}.wav' if ref else r['ref'])),speed=.98 if i==26 else r['speed']*.94,mood=mood,out=f'voice/{i:02}.wav'))
Path('jobs.json').write_text(json.dumps(jobs,ensure_ascii=False,indent=1),encoding='utf8')
