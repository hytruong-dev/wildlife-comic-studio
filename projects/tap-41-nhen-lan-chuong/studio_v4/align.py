from pathlib import Path
import json,sys,time,os
sys.path.insert(0,str(Path('../../../src/episode').resolve()))
import pipeline as pl
from faster_whisper import WhisperModel
import soundfile as sf
model=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3,local_files_only=True)
jobs=json.loads(Path('jobs.json').read_text(encoding='utf8'))
for j in jobs:
 f=Path(j['out']); out=f.with_suffix('.json')
 if out.exists() and out.stat().st_mtime>f.stat().st_mtime:continue
 for _ in range(900):
  if f.exists():break
  time.sleep(2)
 wh=pl.whisper_words(model,f,'Nhện lặn chuông, thuyền trưởng, ô xi, ni tơ, bọt khí.')
 fixed,match=pl.align(pl.script_tokens(j['text'],{}),wh)
 print(f,round(match,2),' '.join(i['w'] for i in wh),flush=True)
 t=out.with_suffix('.new')
 t.write_text(json.dumps(dict(words=fixed,match=match,raw=wh),ensure_ascii=False),encoding='utf8');t.replace(out)
