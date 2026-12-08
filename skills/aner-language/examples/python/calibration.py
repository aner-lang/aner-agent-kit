def corrected_total(raw, offset):
    return sum((value - offset for value in raw), 0.0)


for readings in ([3.5, 2.0, 5.75], []):
    print(corrected_total(readings, 0.5))
