# do_full_expansion.py
import re
from pathlib import Path

CONTENT = Path("projects/mega-05-phong-cap-cuu-tao-hoa/content")

def append_beats_to_scene(filename, new_parts_text):
    p = CONTENT / filename
    orig = p.read_text(encoding="utf-8").strip()
    updated = orig + "\n" + new_parts_text.strip() + "\n"
    # verify no digits in spoken text
    for i, line in enumerate(updated.splitlines(), 1):
        if "::" in line:
            spoken = line.split("::")[0]
            m = re.search(r'\d', spoken)
            if m:
                raise ValueError(f"{filename}:{i} has digit '{m.group()}' in: {spoken[:50]}")
    p.write_text(updated, encoding="utf-8")
    print(f"Expanded {filename}: now {len(updated)} chars")

print("Expansion helper ready.")

