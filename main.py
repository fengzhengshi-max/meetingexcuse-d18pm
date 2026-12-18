import os

LINE = "Sorry, my calendar reminded me, I nodded at it like a colleague, and then we both did absolutely nothing."

assert len(LINE) <= 150
assert len(LINE.split()) <= 20

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
