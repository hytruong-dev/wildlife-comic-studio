from pathlib import Path
import re,json
logs=[]
for name in ['long','short']:
 s=Path(name+'.qa').read_text(encoding='utf8',errors='replace')
 level=float(re.findall(r'I:\s+(-[\d.]+) LUFS',s)[-1])
 peak=float(re.findall(r'Peak:\s+(-[\d.]+) dBFS',s)[-1])
 frozen=s.count('freeze_start')
 logs.append(f'{name} {level} LUFS, đỉnh {peak} dBTP, {frozen} đoạn đứng hình từ 3 giây')
 print(logs[-1])
 assert -15.5<=level<=-12.5 and peak<=-1 and frozen==0
log=Path('../../../.agent_memory/production_log.md')
if 'tap-41-nhen-lan-chuong/studio_v4' not in log.read_text(encoding='utf8'):
 with log.open('a',encoding='utf8') as f:
  f.write('\n### Video tap-41-nhen-lan-chuong/studio_v4 (17/12/2026)\n- Dài 09:04 1920×1080, Short 00:42 1080×1920, 30 fps. Chưa đăng.\n- '+'. '.join(logs)+'.\n- Khi thay giọng, căn theo từng tranh và nghe lại từ Whisper báo lệch. Giữ riêng WAV để phối lại âm lượng mà không cần vẽ lại. Dùng banner Gemini và thẻ chú thích có từ kích hoạt, tọa độ tương đối và mũi tên trên nền trắng.\n')
