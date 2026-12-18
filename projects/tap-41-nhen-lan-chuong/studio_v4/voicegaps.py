from produce import makevoice
import numpy as np,soundfile as sf
from pathlib import Path
p=Path('../studio_v5');p.mkdir(exist_ok=True)
for name in ['short','long']:
 parts=[]
 for ch in ([12] if name=='short' else range(12)):
  ids=[48,49,50,28,51] if ch==12 else range(ch*4,ch*4+4)
  d=np.array([sf.info(f'voice/{i:02}.wav').duration for i in ids])+(.45 if ch==12 else 1.3)
  edges=np.rint(np.cumsum([0]+list(d))/sum(d)*(1260 if ch==12 else 1360)).astype(int)
  parts.extend(makevoice(i,b-a,ch==12)[0] for i,a,b in zip(ids,edges,edges[1:]))
 x=np.concatenate(parts)
 a=sf.read(name+'_voice.wav')[0]
 print(name,len(x),np.corrcoef(a,x)[0,1],flush=True)
 np.save(p/(name+'.npy'),x)
 quiet=np.sqrt(np.mean(x.reshape(-1,480)**2,axis=1))<.006
 gaps=np.where(np.diff(np.r_[0,quiet,0]))[0].reshape(-1,2)/100
 g=np.diff(gaps).flatten()
 print(gaps[g>.45][:8],len(g[g>.45]),np.percentile(g[g>.45],[25,50,75,100]),sum(np.maximum(0,g-.36)),flush=True)
