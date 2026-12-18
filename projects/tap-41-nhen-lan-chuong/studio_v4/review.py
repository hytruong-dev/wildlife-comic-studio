from pathlib import Path
import sys,json,difflib,re
sys.path.insert(0,str(Path('../../../src/episode').resolve()))
import pipeline as p
def replace(i,t):
 f=Path(f'voice/{i:02}.json')
 data=json.loads(f.read_text(encoding='utf8'))
 data['words'],data['match']=p.align(t.split(),data['raw'])
 f.write_text(json.dumps(data,ensure_ascii=False),encoding='utf8')
if __name__=='__main__':
 for f in sorted(Path('voice').glob('*.json')):
  x=json.loads(f.read_text(encoding='utf8'))
  a=[p.norm(w['w']) for w in x['words']];b=[p.norm(w['w']) for w in x['raw']]
  for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
   if op!='equal' and (max(j-i,l-k)>=2 or x['match']<.8):print(f.stem,round(x['match'],2),op,' '.join(a[i:j]),'->',' '.join(b[k:l]))
