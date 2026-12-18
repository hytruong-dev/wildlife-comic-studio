import numpy as np, soundfile as sf, json,re,subprocess as sp
from pathlib import Path
v=Path('../studio_v4')
def stamp(t):
 m=round(t*1000)
 return f'00:{m//60000:02}:{m//1000%60:02},{m%1000:03}'
def keep_expr(gs):
 if not gs:return '1'
 j=len(gs)//2
 a,b,k=gs[j]
 return f'if(lt(n,{a}),{keep_expr(gs[:j])},if(gt(n,{b-1}),{keep_expr(gs[j+1:])},gt(mod((n-{a})*{k},{b-a}),{k-1})))'
import sys
for name in (sys.argv[1:] or ['short','long']):
 short=name=='short'
 x=np.load(name+'.npy')
 audio,sr=sf.read(v/(name+'_voice.wav'),dtype='float32')
 quiet=np.sqrt(np.mean(x.reshape(-1,480)**2,axis=1))<.006
 gaps=np.where(np.diff(np.r_[0,quiet,0]))[0].reshape(-1,2)/100
 parts=[];cuts=[];last=0
 for l,r in gaps:
  target=(.16 if l==0 else .46 if short else .37 if r-l<1.4 else .435)
  if r-l<target+.052:continue
  a,b=round(l*30),round(r*30)
  k=round((r-l-target)*30)
  if k<1:continue
  cuts.append((a,b,k))
  mid=round((l+r-k/30)*24000)
  end=mid+k*1600
  ramp=np.linspace(0,1,480)
  audio[mid-480:mid]*=1-ramp
  audio[end:end+480]*=ramp
  parts.append(audio[last:mid]);last=end
 parts.append(audio[last:])
 y=np.concatenate(parts)
 dur=len(y)/sr
 assert len(y)==len(x)-sum(g[2] for g in cuts)*1600
 print(name,dur,len(cuts),flush=True)
 sf.write(name+'.wav',y,sr)
 def at(t):
  return t-sum(k*max(0,min(1,(30*t-a)/(b-a))) for a,b,k in cuts)/30
 chapters=[at(i*1360/30) for i in range(12)] if not short else [0]
 data=[];subs=[]
 for i in ([12] if short else range(12)):
  for l,r,s in json.loads((v/f'clips/{i:02}.json').read_text(encoding='utf8')):
   offset=0 if short else i*1360/30
   a=at(l+offset);b=at(r+offset)
   data.append([a,b,s])
   subs.append(f'{len(data)}\n{stamp(a)} --> {stamp(b)}\n{s}\n\n')
 Path(name+'.srt').write_text(''.join(subs),encoding='utf8')
 Path(name+'.json').write_text(json.dumps(dict(chapters=chapters,cuts=cuts,duration=dur,subs=data),ensure_ascii=False),encoding='utf8')
 mix=f"[0:v]select='{keep_expr(cuts)}',setpts=N/(30*TB)[vid];[2:a]volume=.33,afade=t=out:st={dur-1.1}:d=1.1[m];[1:a][m]amix=inputs=2:normalize=0:duration=first,volume=4.4dB,alimiter=limit=.76:level=false:latency=1[out]"
 Path(name+'.filter').write_text(mix)
 sp.run(['ffmpeg','-y','-v','error','-threads','4','-i',v/(name+'.mp4'),'-i',name+'.wav','-stream_loop','-1','-i','../../../assets/bgm/calm-acoustic.wav','-/filter_complex',name+'.filter','-map','[vid]','-map','[out]','-c:v','libx264','-threads','5','-preset','veryfast','-crf','16','-c:a','aac','-ac','2','-b:a','192k','-movflags','+faststart',name+'.mp4'],check=True)

