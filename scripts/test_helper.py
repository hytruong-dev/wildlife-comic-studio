import re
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

# We will define precise text for scenes 04 to 14
# Scene 04:
s04_extra = """
Cá thòi lòi còn có một tập tính kỳ lạ là trèo lên các thân cây đước cao để phơi nắng và tránh thủy triều dâng cao! :: Chú cá thòi lòi dùng vây ngực khỏe khoắn bám chặt vào thân cây đước, leo thoăn thoắt lên cao như một chú thằn lằn; {NO_HERO}.
Các nhà cổ sinh vật học coi cá thòi lòi như một hóa thạch sống phản chiếu chính xác bước chuyển mình vĩ đại của sinh giới từ đại dương lên đất liền! :: Mô hình hóa thạch loài cá cổ đại Tiktaalik đặt cạnh chú cá thòi lòi hiện đại cho thấy sự tương đồng kỳ diệu về cấu trúc xương chi; {NO_HERO}.
"""

# Let's inspect the exact lines of each scene and insert extra lines safely
print("Helper loaded.")

