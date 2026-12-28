import os

LINE = "Ten years in, I'm 90% your dead skin cells — so technically, I'm family."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
