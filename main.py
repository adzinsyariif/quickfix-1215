import os

LINE = "Quick fix complete ✅ Fixed the off-by-one — it only required a new schema, 47 files, and three days. The 'one' is now correct in all 12 time zones."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
