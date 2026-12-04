import os
TEXT = "I'm not late because I'm careless; I'm late because the 1% own the clocks and I'm still renting time."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
