from graphics import *
from scipy.signal import resample_poly
from math import gcd
def shell(*args):
 sp.run(['ffmpeg','-nostdin','-v','error','-y',*map(str,args)],check=True)
def wav(f):
 a,s=sf.read(f,dtype='float32')
 if a.ndim==2:a=a.mean(1)
 if s!=48000:
  g=gcd(s,48000);a=resample_poly(a,48000//g,s//g)
 return a
def stamp(t):
 m=round(1000*t)
 return f'00:{m//60000:02}:{m//1000%60:02},{m%1000:03}'
def captions(words,short):
 groups=[];grp=[]
 for w in words:
  if grp and (len(grp)>=(4 if short else 5) or grp[-1]['w'][-1] in '.?!…' or w['s']-grp[-1]['e']>.44):
   groups.append(grp);grp=[]
  grp.append(w)
 if grp:groups.append(grp)
 result={};subs=[]
 for j,g in enumerate(groups):
  a=g[0]['s'];b=min(groups[j+1][0]['s'] if j+1<len(groups) else g[-1]['e']+.13,max(g[-1]['e']+.13,a+.24))
  if b<=a:continue
  s=' '.join(q['w'] for q in g)
  subs.append((a,b,s))
  for f in range(round(30*a),round(30*b)):
   k=sum(w['s']<=f/30 for w in g)-1
   result[f]=(tuple(w['w'] for w in g),max(k,0))
 return result,subs
def makevoice(i,n,short):
 f=Path(f'voice/{i:02}.wav')
 words=json.loads(f.with_suffix('.json').read_text(encoding='utf8'))['words']
 d=sf.info(f).duration
 # Allow space for the pen entrance and for the end of the phrase.
 pad=.24 if short else (.46 if i==0 else 1.12)
 speed=max(.90,d/(n/30-pad))
 a=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',f,'-af',f'atempo={speed}','-ar','48000','-ac','1','-f','f32le','-']),np.float32).copy()
 room=n*1600-len(a)
 if room<0:raise RuntimeError((i,room))
 lead=int(room*(.22 if i in [0,48] else .62))
 # Preserve natural changes in loudness within a take.
 rms=np.sqrt(np.mean(a*a));a*=min(.115/max(rms,.0001),.89/max(abs(a)))
 voice=np.pad(a,(lead,room-lead))
 for w in words:
  for k in ('s','e'):w[k]=min(len(a)/48000,w[k]/speed)+lead/48000
 return voice,words,speed
def chunk(ch):
 short=ch==12
 nums=[48,49,50,28,51] if short else list(range(ch*4,ch*4+4))
 total=1260 if short else 1360
 folder=Path('clips');folder.mkdir(exist_ok=True)
 output=folder/f'{ch:02}.mp4'
 if output.exists():return
 lens=np.array([sf.info(f'voice/{i:02}.wav').duration for i in nums])
 edges=np.rint(np.cumsum([0]+list(lens+(.45 if short else 1.3)))/(sum(lens)+len(lens)*(.45 if short else 1.3))*total).astype(int)
 allwords=[];snd=[];beats=[]
 for i,a,b in zip(nums,edges,edges[1:]):
  signal,words,speed=makevoice(i,b-a,short)
  print(ch,i,'seconds',round((b-a)/30,2),'tempo',round(speed,2),flush=True)
  snd.append(signal)
  for w in words:w['s']+=a/30;w['e']+=a/30
  allwords+=words
  if short:
   split=min(b-39,max(a+39,round(30*words[len(words)//2]['s'])))
   first,second={48:(48,49),49:(50,51),50:(52,53),28:(28,30),51:(54,55)}[i]
   beats.extend([(first,a,split),(second,split,b)])
  else:beats.append((i,a,b))
 cap,subs=captions(allwords,short)
 audio=np.concatenate(snd)
 pen=wav(root/'assets/sfx/marker-scribble-loop.wav')
 hand=sv.Hand(.83 if short else 1.)
 mod=sv if short else lv
 tmp=folder/f'temp{ch}.mp4'
 proc=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{mod.W}x{mod.H}','-r','15','-i','-','-an','-vf','fps=30','-c:v','libx264','-threads','4','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',tmp],stdin=sp.PIPE)
 cache={}
 for i,start,end in beats:
  bg,ill,x,y,callout,keyword,left=render_frame_setup(i,short)
  dur=(end-start)/30
  draw=0 if start==0 and ch in (0,12) else (min(.99,dur*.30) if short else 2.06)
  cue=next((w['s']-start/30 for w in allwords if start/30<=w['s']<end/30 and w['w'].lower().strip('.,?!…')==keyword),dur*.38)
  cue=max(draw+.06,min(cue-.22,dur-(1.22 if short else 2.36)))
  side=None if short else sv.Illustration(art(extra[i]),308,277)
  sx=1650 if left else 270;sy=530
  st=dur*.54
  base=bg.copy();old.stamp(base,ill.color,x,y)
  for a,n in [(0,draw),(st,1.35 if side else 0)]:
   if not n:continue
   idx=start*1600+round(a*48000);buf=pen[:round(n*48000)].copy()*.38
   buf[-1200:]*=np.linspace(1,0,1200)
   audio[idx:idx+len(buf)]+=buf
  cue0=start*1600+int((cue+.05)*48000)
  t=np.arange(6500)/48000
  audio[cue0:cue0+len(t)]+=.038*np.sin(2*np.pi*(520*t+1400*t*t))*np.exp(-30*t)
  drawn=set(); masks={};last=None
  for f in range(start+(start%2),end,2):
   now=(f-start)/30;elapsed=now-cue
   active=None
   if now<draw+.22 and draw:active=(ill,now,draw,x,y)
   elif side and st<=now<st+1.57:active=(side,now-st,1.35,sx,sy)
   elif side and now>=st+1.57 and 'side' not in drawn:
    old.stamp(base,side.color,sx,sy);drawn.add('side')
   entry=cap.get(f)
   state=(entry,f if active or 0<=elapsed<=1.82 else -1,elapsed>1.82,'side' in drawn)
   if last!=state:
    frame=(bg if active and active[0] is ill else base).copy()
    if active:
     obj,age,span,cx,cy=active
     k=min(len(obj.path),max(1,int(len(obj.path)*age/span)))
     mask,prev=masks.get(obj,(np.zeros((obj.h,obj.w),np.uint8),0))
     for px,py in obj.path[prev:k]:cv2.circle(mask,(int(px),int(py)),obj.reveal_r,255,-1)
     masks[obj]=(mask,k)
     x0=cx-obj.w//2;y0=cy-obj.h//2
     roi=frame[y0:y0+obj.h,x0:x0+obj.w]
     roi[cv2.bitwise_and(obj.ink_mask,mask)>0]=(40,40,40)
     if age<span:
      px,py=obj.path[k-1];hand.stamp(frame,x0+px,y0+py)
     else:sv.alpha_paste(frame,obj.color,x0,y0,min(1,(age-span)/.2))
    callout(frame,min(1.82,elapsed))
    if entry:
     if entry not in cache:cache[entry]=mod.render_caption(list(entry[0]),int(entry[1]),1.)
     old.stamp(frame,cache[entry],mod.W//2,1550 if short else 957)
    last=state
   proc.stdin.write(memoryview(frame))
 proc.stdin.close()
 if proc.wait():raise RuntimeError('encode')
 count=int(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',tmp]))
 if count!=total:raise RuntimeError(count)
 sf.write(output.with_suffix('.wav'),audio,48000)
 output.with_suffix('.json').write_text(json.dumps(subs,ensure_ascii=False),encoding='utf8')
 tmp.replace(output)
def finish(name,chs):
 listing=Path(name+'.txt')
 listing.write_text(''.join(f"file 'clips/{i:02}.mp4'\nduration {(42 if i==12 else 1360/30):.9f}\n" for i in chs))
 tracks=[];srt=[];offset=0
 for i in chs:
  f=Path(f'clips/{i:02}.wav');a=wav(f)
  for l,r,txt in json.loads(f.with_suffix('.json').read_text(encoding='utf8')):
   srt.append(f'{len(srt)+1}\n{stamp(offset+l)} --> {stamp(offset+r)}\n{txt}\n\n')
  tracks.append(a);offset+=len(a)/48000
 Path(name+'.srt').write_text(''.join(srt),encoding='utf8')
 sf.write(name+'_voice.wav',np.concatenate(tracks),48000)
 mix=f'[2:a]volume=.33,afade=t=out:st={offset-1.1}:d=1.1[m];[1:a][m]amix=inputs=2:normalize=0:duration=first,volume=4.4dB,alimiter=limit=.76:level=false:latency=1[out]'
 shell('-f','concat','-safe',0,'-i',listing,'-i',name+'_voice.wav','-stream_loop',-1,'-i',root/'assets/bgm/calm-acoustic.wav','-filter_complex',mix,'-map','0:v','-map','[out]','-c:v','copy','-c:a','aac','-ac',2,'-b:a','192k','-movflags','+faststart',name+'.mp4')
if __name__=='__main__':
 for ch in [*range(8),12,*range(8,12)]:
  need=[48,49,50,51,28] if ch==12 else range(ch*4,ch*4+4)
  for n in need:
   for _ in range(1800):
    if Path(f'voice/{n:02}.json').exists():break
    time.sleep(2)
  chunk(ch)
  if ch==0:finish('preview',[0])
  if ch==12:finish('short',[12])
 finish('long',range(12))
