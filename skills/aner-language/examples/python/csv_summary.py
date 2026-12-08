import csv
from statistics import mean

with open("examples/fixtures/readings.csv", newline="", encoding="utf-8") as source:
    rows = list(csv.DictReader(source))
included = [row["reading"] for row in rows if row["selected"] == "true"]
observed = [float(value) for value in included if value != "NA"]
print(len(rows))
print(len(included))
print(len(observed))
print(len(included) - len(observed))
print(mean(observed) if observed else "no observed readings")
