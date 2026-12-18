from pathlib import Path
import json,re,subprocess as sp,shutil
out=Path('C:/Users/PC/Documents/Codex/2026-12-16/t-i-c-n-b-n/outputs/Tap-41-VoiceStudio-Nhip-nhanh')
out.mkdir(exist_ok=True)
report=[]
for name in ['short','long']:
 f=name+'.mp4'
 data=json.loads(Path(name+'.json').read_text(encoding='utf8'))
 d=data['duration']
 streams=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
 print(name,d,[(s['duration'],s['nb_frames']) for s in streams],flush=True)
 assert all(abs(float(s['duration'])-d)<.034 for s in streams)
 assert all(0<=a<b<=d+.02 for a,b,t in data['subs'])
 r=sp.run(['ffmpeg','-hide_banner','-nostats','-xerror','-i',f,'-af','ebur128=peak=true:framelog=verbose','-f','null','-'],stderr=sp.PIPE,check=True).stderr.decode(errors='replace')
 level=float(re.findall(r'I:\s+(-[\d.]+) LUFS',r)[-1])
 peak=float(re.findall(r'Peak:\s+(-[\d.]+) dBFS',r)[-1])
 print(level,peak,flush=True)
 report.append(f"{name} {d:.2f}s, {len(data['cuts'])} khoảng nghỉ được rút ngắn, {level} LUFS, {peak} dBTP")
 for ext in ['.mp4','.srt']:shutil.copy2(name+ext,out/(name+ext))
for file in ['EPISODE_SPEC.md','Dang-YouTube.md']:
 s=Path('../studio_v4',file).read_text(encoding='utf8')
 times=iter(data['chapters'])
 def fmt(m):
  t=int(next(times))
  return m[1]+f'{t//60:02}:{t%60:02}'
 s=re.sub(r'(?m)^(### |)\d\d:\d\d',fmt,s.replace('09:04','07:23,5').replace('00:42','00:40'))
 Path(file).write_text(s,encoding='utf8')
 shutil.copy2(file,out/file)
sp.run(['ffmpeg','-y','-v','error','-i','long.mp4','-t','34','-vf','scale=1280:720','-preset','veryfast','-c:a','aac',out/'preview.mp4'],check=True)
p=Path('../../../.agent_memory/production_log.md')
if 'tap-41-nhen-lan-chuong/studio_v5' not in p.read_text(encoding='utf8'):
 with p.open('a',encoding='utf8') as f:f.write('\n### tap-41-nhen-lan-chuong/studio_v5 (18/12/2026)\n- '+'\n- '.join(report)+'\n- Đo trên giọng riêng để tiếng bút không làm sai thời gian ngắt. Giữ nguyên nhịp nói. Thời lượng ngắn hơn mốc 8:30 do bỏ khoảng chờ, bản v4 giữ nguyên.\n')
