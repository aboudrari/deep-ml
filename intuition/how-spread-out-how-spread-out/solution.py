def spread(values):
    centre = sum(values) / len(values)

    total = 0
    for value in values:
        total += (value - centre) ** 2

    variance = total / len(values)

    return variance ** 0.5