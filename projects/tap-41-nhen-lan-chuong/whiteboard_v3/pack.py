from pathlib import Path
import zipfile,shutil
out=Path('C:/Users/PC/Documents/Codex/2026-12-16/t-i-c-n-b-n/outputs/Tap-41-Bang-Trang')
out.mkdir(exist_ok=True,parents=True)
src=Path('../gemini_v2')
pub=(src/'Dang-YouTube.md').read_text(encoding='utf8').replace('qua những bức tranh màu nước','qua từng nét vẽ trên bảng trắng').replace('Minh họa bằng Gemini','Tranh minh họa từ Gemini và bộ tranh của Vẽ Chuyện Hoang Dã')
Path('Dang-YouTube.md').write_text(pub,encoding='utf8')
for f in ['short.mp4','long.mp4','short.srt','long.srt','thumbnail.jpg','Dang-YouTube.md','preview.mp4']:
 if Path(f).is_file():shutil.copy2(f,out/f)
shutil.copy2(src/'Kich-ban.md',out)
with zipfile.ZipFile(out/'Tranh-va-prompt.zip','w') as z:
 for f in [*Path('.').glob('G??.png'),*Path('.').glob('0?.png'),Path('prompts.txt'),Path('thumb-prompt.txt'),Path('thumbnail.png')]:
  if f.exists():z.write(f)
print([(x.name,x.stat().st_size) for x in out.iterdir()])
