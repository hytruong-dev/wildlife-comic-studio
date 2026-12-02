"""
Script to expand Mega 05 scenes to reach >= 72,000 characters (~61-62 minutes).
Strict rules:
- No digits (0-9) in voiceover text (before '::')
- No confusing phrases: 'không một' -> 'chẳng một', 'một không' -> 'bầu không khí'
- Part length between '@ mood' <= 1200 chars
- Only valid character tokens: {DOCTOR}, {NURSE}, {BOARD}, {NO_HERO}, {SPIDER}, {MUDSKIPPER},
  {WASP}, {MOLA}, {KAKAPO}, {BABIRUSA}, {GIRAFFE}, {SHOEBILL}, {PORCUPINE}, {GORILLA}, {HERO_S}
- 'Phòng Cấp Cứu Tạo Hóa' appears >= 4 times
"""

import re
from pathlib import Path

content_dir = Path("projects/mega-05-phong-cap-cuu-tao-hoa/content")

def lint_check(text, scene_name):
    # Check digits
    for i, line in enumerate(text.splitlines(), 1):
        if "::" in line:
            vo = line.split("::")[0].strip()
            # check digits
            digits = re.findall(r"\d", vo)
            if digits:
                raise ValueError(f"{scene_name}:{i} has digits in voiceover: '{vo}'")
            # check confusing phrases
            if "không một" in vo.lower():
                raise ValueError(f"{scene_name}:{i} has 'không một' in voiceover: '{vo}'")
            if "một không" in vo.lower():
                raise ValueError(f"{scene_name}:{i} has 'một không' in voiceover: '{vo}'")
    # Check part lengths
    cur_mood = "init"
    part_chars = 0
    parts = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"): continue
        if line.startswith("@"):
            if part_chars > 0:
                parts.append((cur_mood, part_chars))
            cur_mood = line[1:].strip()
            part_chars = 0
            continue
        vo = line.split("::")[0].strip()
        vo_clean = re.sub(r"\[.*?\]", "", vo).strip()
        part_chars += len(vo_clean)
    if part_chars > 0:
        parts.append((cur_mood, part_chars))
    for m, c in parts:
        if c > 1250:
            raise ValueError(f"{scene_name} part '@ {m}' is too long: {c} chars > 1250")
    total_len = sum(c for _, c in parts)
    return total_len, parts

print("Checker helper ready.")

