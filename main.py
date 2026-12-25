line = "Charger, save me at 1% and I'll bury your 3 a.m. screenshots forever; hesitate, and your 7 a.m. alarm dies dramatically with me."
try:
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")
except Exception:
    pass
print(line)
