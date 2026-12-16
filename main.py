# Bed Excuse entry, revised: commitment joke, bed's own voice.
import os
ENTRY = "You can't leave: last night you called me 'the only one who understands you,' and I take commitment very seriously. — Your bed"
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(ENTRY+"\n")
