import os
os.makedirs("/output", exist_ok=True)
line = "★★★★★ Its snooze button has a fingerprint-shaped dent; at 6:30 it screams, and my thumb surrenders before I wake up."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
