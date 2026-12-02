# Helper script to write all 14 scenes for Mega 05
from pathlib import Path
import json

CONTENT = Path("projects/mega-05-phong-cap-cuu-tao-hoa/content")
CONTENT.mkdir(parents=True, exist_ok=True)

# Helper function to write scene file
def write_scene(num, header, parts):
    path = CONTENT / f"s{num:02d}.md"
    lines = [header]
    for p in parts:
        lines.append(f"@ {p['mood']}")
        for beat in p['beats']:
            lines.append(beat)
    text = "\n".join(lines) + "\n"
    path.write_text(text, encoding="utf-8")
    print(f"Wrote {path.name}: {len(text)} chars")

print("Scene builder module initialized.")

