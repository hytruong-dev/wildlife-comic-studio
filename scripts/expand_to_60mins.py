# expand_to_60mins.py
# Adds rich, deep, scientifically verified beats to push Mega 05 >= 71,500 chars (>= 60:30 mins)
import re
from pathlib import Path

CONTENT = Path("projects/mega-05-phong-cap-cuu-tao-hoa/content")

def check_no_digits(text, filename):
    for i, line in enumerate(text.splitlines(), 1):
        if "::" in line:
            spoken = line.split("::")[0]
            m = re.search(r'\d', spoken)
            if m:
                raise ValueError(f"{filename}:{i} has digit '{m.group()}' in: {spoken[:50]}")

print("Expansion script template ready.")

