# Alarm clock excuse note: one line, written to /output/entry.txt.
import os
LINE = "Dear Boss, please excuse him: I rang at 6:00, 6:09 and 6:18 \u2014 by 6:27 he had promoted Snooze to manager, demoted me to furniture, and slept under new leadership."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
