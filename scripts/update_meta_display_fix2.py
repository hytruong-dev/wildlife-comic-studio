import json
from pathlib import Path

p = Path("projects/mega-05-phong-cap-cuu-tao-hoa/content/meta.json")
meta = json.loads(p.read_text(encoding="utf-8"))
df = meta.setdefault("display_fix", {})

extra = {
    "mươi lăm": "mươi lăm",
    "ba mươi lăm": "35",
    "ba mươi lăm đến hơn bốn mươi giờ": "35-40 giờ",
    "ba mươi lăm đến bốn mươi giờ": "35-40 giờ",
    "bốn mét rưỡi": "4,5 m",
    "hai mươi đến ba mươi": "20-30",
    "ba mươi nhịp": "30 nhịp",
    "hai mươi nhịp": "20 nhịp",
    "sáu giờ": "6 giờ",
    "năm giờ": "5 giờ",
    "bốn giờ": "4 giờ",
    "ba giờ": "3 giờ",
    "hai giờ": "2 giờ",
    "một giờ": "1 giờ",
    "mười hai giờ": "12 giờ",
    "ba mươi phút": "30 phút",
    "bốn mươi phút": "40 phút",
    "sáu tiếng": "6 tiếng",
    "mười sáu": "16",
    "chín mươi lăm phần trăm": "95%"
}

df.update(extra)
p.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
print("Updated meta.json display_fix. Total keys:", len(df))

