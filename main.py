# Bed Excuse entry: one line, bed's own voice.
import os
ENTRY = "I'm not holding you hostage; I'm enforcing the contract you signed at 2 a.m. when you whispered 'just five more minutes' and promoted me from furniture to emotional support. — Your bed"
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(ENTRY+"\n")
