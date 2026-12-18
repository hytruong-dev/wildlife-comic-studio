import json,subprocess as sp,time,re,math,sys
import numpy as np
from pathlib import Path
story=Path('story.txt').read_text(encoding='utf-8-sig').splitlines()
titles='Bình khí ở đâu?|Bí mật của chiếc cốc|Căng mái giữa dòng nước|Chiếc áo bạc|Giao hàng ngược dòng|Căn nhà biết thở|Lặn được bao lâu?|Ai thu nhỏ căn phòng?|Cuộc gọi từ sợi tơ|Bữa tối dưới hồ|Phòng cho nhện con|Đố bạn tìm nhà|Nhện đi lấy không khí'.split('|')
def run(*a):
 sp.run(['ffmpeg','-nostdin','-v','error','-y',*map(str,a)],check=True)
def stamp(t):
 ms=round(1000*t)
 return f'00:{ms//60000:02}:{ms//1000%60:02},{ms%1000:03}'
def srt(c):
 return ''.join(f'{n}\n{stamp(a)} --> {stamp(b)}\n{s}\n\n' for n,(a,b,s) in enumerate(c,1))
def cap(text,d,short):
 words=text.split()
 words=[w.replace('Xây','Seymour').replace('Mo','').replace('Hét,','Hetz,') for w in words]
 chunks=[];g=[]
 for w in words:
  if len(' '.join(g+[w]))>(27 if short else 52) or (len(g)>3 and g[-1][-1:] in ('.','?','!',',')):
   chunks.append(' '.join(g));g=[]
  if w:g.append(w)
 if g:chunks.append(' '.join(g))
 if len(chunks[-1].split())<3 and len(chunks)>1:
  prev=chunks[-2].split();chunks[-1]=' '.join(prev[-2:])+' '+chunks[-1];chunks[-2]=' '.join(prev[:-2])
 weights=[len(c.split())+len(re.findall('[.?!,]',c))*.85 for c in chunks]
 t=np.cumsum([0]+weights)/sum(weights)*(d-.26)+.06
 return list(zip(t,t[1:],chunks))
def duration(f):
 return float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
lens=[duration(f'v{i:02}.mp3') for i in range(52)]
print('lengths',sum(lens[:48]),sum(lens[48:]),flush=True)
def build(short):
 name='short' if short else 'long'
 ids=list(range(48,52) if short else range(48))
 target=42 if short else 544
 times=np.round(np.cumsum([0]+[lens[i]+.25 for i in ids])/(sum(lens[i] for i in ids)+.25*len(ids))*target*30).astype(int)
 subs=[];seq=[];chap=[]
 for j,i in enumerate(ids):
  sheet=i//4+1
  if i%4==0:chap.append(f'{int(times[j]/30)//60:02}:{int(times[j]/30)%60:02} {titles[sheet-1]}')
  img=Path(f'{sheet:02}.png')
  n=times[j+1]-times[j]; d=n/30; dest=Path(f'c{i:02}.mkv')
  seq.append(f"file '{dest}'\nduration {d:.8f}\n")
  c=cap(story[i],d,short)
  subs.extend((a+times[j]/30,b+times[j]/30,t) for a,b,t in c)
  if dest.exists() and dest.stat().st_size>50000:continue
  while not img.exists():time.sleep(3)
  time.sleep(.4)
  print(i,img,d,flush=True)
  Path('local.srt').write_text(srt(c),encoding='utf8')
  title=titles[sheet-1] if not short else ['Thở bằng bụng?','Chuyến hàng tí hon','Nhà biết thở!','Phòng bị co lại?'][j]
  def txt(t,sz,x,y,clr='white'):
   return f"drawtext=fontfile='C\\:/Windows/Fonts/seguibl.ttf':text='{t}':fontsize={sz}:x={x}:y={y}:fontcolor={clr}"
  crop=f'crop=trunc(iw/4)*2-24:trunc(ih/4)*2-24:iw/2*{i%2}+12:ih/2*{i//2%2}+12'
  z='1.015+0.105*on/'+str(n) if i%2==0 else '1.12-0.105*on/'+str(n)
  size='1080x1080' if short else '1920x1080'
  if short:crop+=',crop=ih:ih'
  vf=[crop,'scale=3200:-2',f"zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s={size}:fps=30",'setsar=1']
  if short:
   vf+=['pad=1080:1920:0:340:0x062937','drawbox=0:334:iw:6:0xffcc69:t=fill',txt('NHỆN LẶN CHUÔNG',38,'(w-tw)/2',115,'0x86e2dc'),txt(title,78,'(w-tw)/2',191)]
   style='FontSize=12,MarginV=43,MarginL=18,MarginR=22'
  else:
   vf+=['drawbox=0:912:iw:168:0x062937:t=fill','drawbox=0:912:iw:5:0xffcc69:t=fill',txt(f'{sheet:02}    {title}',42,68,54)]
   vf[-1]+=':box=1:boxcolor=0x062937@0.90:boxborderw=20'
   style='FontSize=15,MarginV=14'
  vf+=["subtitles=local.srt:force_style='FontName=Segoe UI Black,Outline=0,Shadow=0,"+style+"'",'format=yuv420p']
  af=f'aresample=48000,atempo={lens[i]/(d-.25)},adelay=70:all=1,apad,atrim=end_sample={n*1600},afade=t=out:st={d-.1}:d=.09'.replace('d=.09','d=0.09')
  run('-i',img,'-i',f'v{i:02}.mp3','-vf',','.join(vf),'-af',af,'-c:v','libx264','-threads',8,'-preset','veryfast','-crf',18,'-pix_fmt','yuv420p','-c:a','pcm_s16le','-ac',2,'clip.mkv')
  Path('clip.mkv').replace(dest)
 Path(name+'.srt').write_text(srt(subs),encoding='utf8')
 Path(name+'.txt').write_text('\n'.join(chap),encoding='utf8')
 Path('list.txt').write_text(''.join(seq))
 mix=f'[0:a]dynaudnorm=f=250:g=7:p=0.86:m=4[vox];[1:a]volume=0.39,afade=t=out:st={target-1.5}:d=1.5[m];[vox][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.87:level=false:latency=1[a]'
 run('-f','concat','-safe','0','-i','list.txt','-stream_loop','-1','-i','C:/QuangHy/youtube_ai_edit-02/assets/bgm/calm-acoustic.wav','-filter_complex',mix,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',name+'.mp4')
build(False)
build(True)
