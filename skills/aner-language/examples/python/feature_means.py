from statistics import mean

values = [(1.0, 4.0), (3.0, 8.0)]
means = [mean(column) for column in zip(*values)]
# Aner's axis reduction keeps extent one. Render the same shape for comparison.
print(f"List(1, {len(means)})")
for value in means:
    print(value)
print(values[0][1] - means[1])
