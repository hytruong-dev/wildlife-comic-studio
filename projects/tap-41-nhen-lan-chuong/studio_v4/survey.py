from pathlib import Path
import json,collections,hashlib,subprocess
root=Path('../../..').resolve()
paths=subprocess.check_output(['git','ls-files','-z'],cwd=root).decode().split('\0')
stats=collections.Counter(); keys=collections.Counter(); records={};episodes=[]
for path in paths:
 f=root/path
 if f.suffix.lower() not in ['.md','.py','.ts','.cjs','.mjs','.js','.txt','.json','.html','.ps1','.yaml','.toml'] or not f.is_file():continue
 raw=f.read_bytes()
 t=raw.decode('utf-8-sig',errors='replace')
 stats[path.split('/')[0]]+=1
 records[path]=[len(t),hashlib.sha256(raw).hexdigest()]
 for term in ('VoiceStudio','OmniVoice','ElevenLabs','banner','sticker','target','mũi tên','Shorts','Whisper','TASTE-','LESSON-'):
  if term.lower() in t.lower():keys[term]+=1
 if f.name=='episode.json':
  try:
   x=json.loads(t);episodes.append([path,x.get('format'),x.get('persona'),len(x.get('longform',{}).get('scenes',[]))])
  except Exception:pass
print(len(records),stats.most_common(10),keys,len(episodes),collections.Counter(x[1] for x in episodes))
Path('inventory.json').write_text(json.dumps(dict(files=records,episodes=episodes),ensure_ascii=False),encoding='utf8')
