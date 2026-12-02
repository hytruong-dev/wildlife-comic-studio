import json
from pathlib import Path

p = Path("projects/mega-05-phong-cap-cuu-tao-hoa/specs/longform_plan.json")
plan = json.loads(p.read_text(encoding="utf-8"))
sc14 = plan["scenes"]["scene14"]

words_p = Path("projects/mega-05-phong-cap-cuu-tao-hoa/audio/long_words_fixed.json")
words = json.loads(words_p.read_text(encoding="utf-8")).get("scene14", [])

print(f"scene14 beats count: {len(sc14['beats'])}")
for idx, b in enumerate(sc14["beats"], 1):
    c = b.get("cue", "")
    t = b.get("text", "")[:40]
    print(f"b{idx:02d}: cue={c} | {t}")

print("\n--- Check cue matches in words ---")
import re
def norm(w):
    import unicodedata
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn").replace("đ", "d")
    return re.sub(r"[^a-z0-9]", "", w)

norm_words = [norm(w["w"]) for w in words]
for idx, b in enumerate(sc14["beats"], 1):
    cue = norm(b.get("cue", ""))
    matches = [i for i, nw in enumerate(norm_words) if nw == cue]
    print(f"b{idx:02d} cue '{cue}': matches at indices {matches[:5]}")
