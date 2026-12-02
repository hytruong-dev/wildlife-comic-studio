# expand_mega05_all.py
# Comprehensive script to expand and polish all 14 scenes for Mega 05
import re
from pathlib import Path

CONTENT = Path("projects/mega-05-phong-cap-cuu-tao-hoa/content")

def check_no_digits(text, filename):
    for i, line in enumerate(text.splitlines(), 1):
        if "::" in line:
            spoken = line.split("::")[0]
            m = re.search(r'\d', spoken)
            if m:
                print(f"WARNING: {filename}:{i} has digit '{m.group()}' in spoken text: {spoken[:60]}")

print("Check helper ready.")

