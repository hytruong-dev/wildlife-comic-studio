from pathlib import Path
import json,re,zipfile,shutil
out=Path('C:/Users/PC/Documents/Codex/2026-12-16/t-i-c-n-b-n/outputs/Tap-41-VoiceStudio')
def read(p):return Path(p).read_text(encoding='utf-8-sig')
def script(i):
 return ' '.join(w['w'] for w in json.loads(read(f'voice/{i:02}.json'))['words']).replace('ô xi','oxy').replace('Ô xi','Oxy').replace('ni tơ','nitơ')
def time(i):
 t=i*1360//30
 return f'{t//60:02}:{t%60:02}'
doc=['# Tập 41 • Nhện lặn chuông','Bản dài 09:04, 1920 × 1080. Short 00:42, 1080 × 1920. Cả hai dùng 30 hình/giây. Giọng Adam và cá vàng được tạo bằng VoiceStudio trên máy. Tốc độ được căn riêng cho từng đoạn theo thời lượng tranh.','## Kịch bản bản dài']
titles=read('../gemini_v2/long.txt').splitlines()
for i in range(12):
 doc.append('### '+time(i)+' '+titles[i][6:])
 for k in range(4*i,4*i+4):
  doc.append(('**Cá vàng** ' if k in [1,45] else '')+script(k))
doc+=['## Short']+[script(k) for k in [48,49,50,28,51]]
Path('EPISODE_SPEC.md').write_text('\n\n'.join(doc),encoding='utf8')
seo=read('../whiteboard_v3/Dang-YouTube.md')
it=iter(range(12))
seo=re.sub(r'(?m)^\d\d:\d\d',lambda m:time(next(it)),seo)
seo=re.sub('Tranh minh họa từ Gemini.*','Tranh minh họa và bảng tiêu đề dùng Gemini cùng thư viện của Vẽ Chuyện Hoang Dã. Giọng kể được tổng hợp bằng VoiceStudio. Nhân vật đội mũ là hình ảnh nhân hóa.',seo)
Path('Dang-YouTube.md').write_text(seo,encoding='utf8')
for name,files in [('Banner-va-the.zip',[*Path('banners').glob('*.*'),Path('cards.txt'),Path('README.md')]),('VoiceStudio-52-doan.zip',sorted(Path('voice').glob('??.wav')))]:
 with zipfile.ZipFile(out/name,'w',zipfile.ZIP_DEFLATED,compresslevel=1) as z:
  for f in files:z.write(f)
 with zipfile.ZipFile(out/name) as z:print(name,len(z.namelist()),z.testzip())
for f in ['EPISODE_SPEC.md','Dang-YouTube.md','viewall.jpg','long.srt','short.srt','sample0.jpg','preview.mp4','short.mp4','long.mp4']:
 shutil.copy2(f,out/f)
for f in ['long.srt','short.srt']:
 times=[int(h)*3600000+int(m)*60000+int(s)*1000+int(ms) for h,m,s,ms in re.findall(r'(\d\d):(\d\d):(\d\d),(\d{3})',read(f))]
 print(f,len(times)//2,times[-1],len([1 for a,b in zip(times,times[1:]) if b<a]))
