# refine_and_expand_mega05.py
# Expands scenes 1-14 to reach >= 71,500 spoken chars (>= 60 mins)
# Fixes all digit issues (removes 4-digit years from spoken text, changes 'không một' -> 'chẳng có ai', 'một không' -> 'bầu không khí')
import re
from pathlib import Path

CONTENT = Path("projects/mega-05-phong-cap-cuu-tao-hoa/content")

print("Refinement script initialized.")

