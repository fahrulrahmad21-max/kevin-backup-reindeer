LINE = "Meet Blitzen's understudy, Kevin — no glowing antlers, just a headlamp, strong opinions, and a union card for Christmas Eve overtime."

import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
