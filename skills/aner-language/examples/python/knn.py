training = [(0.0, 10.0), (2.0, 10.0), (8.0, 30.0), (10.0, 30.0)]
for query in (1.0, 9.0):
    nearest = min(training, key=lambda row: abs(row[0] - query))
    print(nearest[1])
