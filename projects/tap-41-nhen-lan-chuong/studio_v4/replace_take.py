from pathlib import Path
import json,sys,shutil
sys.path.insert(0,str(Path('../../../src/episode').resolve()))
import pipeline as pl
from faster_whisper import WhisperModel
import produce
model=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3,local_files_only=True)
chap=set()
for j in json.loads(Path('fix.json').read_text(encoding='utf8')):
 f=Path(j['out'])
 wh=pl.whisper_words(model,f,'Nhện lặn chuông, thuyền trưởng, ô xi, ni tơ, bọt khí.')
 fixed,match=pl.align(j['text'].split(),wh)
 print(f,match,flush=True)
 dst=Path('voice')/f.name
 shutil.copy2(dst,Path('fix')/('previous'+dst.name))
 shutil.copy2(f,dst)
 dst.with_suffix('.json').write_text(json.dumps(dict(words=fixed,match=match,raw=wh),ensure_ascii=False),encoding='utf8')
 chap.add(int(f.stem)//4)
del model
for ch in chap:
 for ext in ['.mp4','.wav','.json']:
  f=Path(f'clips/{ch:02}'+ext)
  if f.exists():f.replace(Path('fix')/('chapter'+f.name))
 produce.chunk(ch)
