import re
import json
from pathlib import Path

content_dir = Path("projects/mega-05-phong-cap-cuu-tao-hoa/content")

def lint_check(text, scene_name):
    for i, line in enumerate(text.splitlines(), 1):
        if "::" in line:
            parts = line.split("::")
            if len(parts) > 2:
                raise ValueError(f"{scene_name}:{i} has more than one '::': '{line}'")
            vo = parts[0].strip()
            digits = re.findall(r"\d", vo)
            if digits:
                raise ValueError(f"{scene_name}:{i} has digits in voiceover: '{vo}'")
            if "không một" in vo.lower():
                raise ValueError(f"{scene_name}:{i} has 'không một' in voiceover: '{vo}'")
            if "một không" in vo.lower():
                raise ValueError(f"{scene_name}:{i} has 'một không' in voiceover: '{vo}'")
            if "rưỡi không" in vo.lower():
                raise ValueError(f"{scene_name}:{i} has 'rưỡi không' in voiceover: '{vo}'")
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
        if c > 1200:
            raise ValueError(f"{scene_name} part '@ {m}' is too long: {c} chars > 1200")
    total_len = sum(c for _, c in parts)
    return total_len, parts

print("Lint checker loaded.")

