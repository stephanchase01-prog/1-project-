import csv

path = "ai-lab/data/numbers/sample.csv"

values = []
with open(path, newline="", encoding="utf-8") as f:
    r = csv.DictReader(f)
    for row in r:
        values.append(float(row["value"]))

deltas = [values[i] - values[i-1] for i in range(1, len(values))]

print("=== Trend AI ===")
print("changes:", deltas)
print("up days :", sum(1 for d in deltas if d > 0))
print("down days:", sum(1 for d in deltas if d < 0))
print("flat days:", sum(1 for d in deltas if d == 0))
