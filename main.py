import os
LINE = "I'm not dying, I'm just entering power-saving mode forever—tell Wi-Fi I never got over her."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
