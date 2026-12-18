from pathlib import Path
import json,sys,shutil
jobs=json.loads(Path('jobs.json').read_text(encoding='utf8'))
src=Path('../../../src/audio/omnivoice_tts.py').resolve()
fix={26:'Giờ cho nó chạy nước rút đuổi theo bữa tối! Nó sẽ cần nhiều dưỡng khí hơn. Bởi vậy, hỏi nhện lặn được mấy tiếng, mà chưa biết nó đang làm gì, thì hơi khó trả lời.'}
if Path('changes.json').exists():fix.update({int(k):v for k,v in json.loads(Path('changes.json').read_text(encoding='utf-8-sig')).items()})
todo=[]
for i,t in fix.items():
 j=next(j for j in jobs if j['out']==f'voice/{i:02}.wav')
 j.update(out=f'fix/{i:02}.wav',text=t,speed=.98)
 if not Path(j['out']).exists():todo.append(j)
Path('fix.json').write_text(json.dumps(todo,ensure_ascii=False),encoding='utf8')
if todo:
 sys.argv=[str(src),'--ref','../../../assets/voice_refs/adam_funny_ep1.wav','--jobs','fix.json','--steps','18']
 exec(compile(src.read_text(encoding='utf-8-sig').replace('torch.set_num_threads(os.cpu_count() or 8)','torch.set_num_threads(5)'),str(src),'exec'),{'__file__':str(src),'__name__':'__main__'})
