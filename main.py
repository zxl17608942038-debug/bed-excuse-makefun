# Bed excuse entry: commitment joke in the bed's voice.
from pathlib import Path

line = "You can't leave: last night you called me 'the only one who understands you,' and I take commitment very seriously. — Your bed"
target = Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(line + "\n", encoding="utf-8")
