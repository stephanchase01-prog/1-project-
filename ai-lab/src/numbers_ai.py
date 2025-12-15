import csv
from statistics import mean

path = "ai-lab/data/numbers/sample.csv"

values = []
with open(path, newline="", encoding="utf-8") as f:
    r = csv.DictReader(f)
    for row in r:
        values.append(float(row["value"]))

print("=== Numbers AI: quick stats ===")
print("count:", len(values))
print("min  :", min(values))
print("max  :", max(values))
print("avg  :", round(mean(values), 2))
print("last :", values[-1])
