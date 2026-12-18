from gtts import gTTS
from pathlib import Path
import time,subprocess
from concurrent.futures import ThreadPoolExecutor
def go(pair):
 i,t=pair
 f=Path(f'v{i:02}.mp3')
 for k in range(5):
  try:
   if not f.exists() or f.stat().st_size<20000:
    a=gTTS(t,lang='vi',timeout=16,lang_check=False)
    aud=b''.join(a.stream())
    if len(aud)<20000:raise ValueError('empty')
    f.write_bytes(aud)
   s=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
   print(i,round(s,2),len(t.split()),flush=True);return
  except Exception as e:print(i,str(e)[:80],flush=True);time.sleep(4+k*4)
with ThreadPoolExecutor(2) as pool:list(pool.map(go,enumerate(Path('story.txt').read_text(encoding='utf-8-sig').splitlines())))
