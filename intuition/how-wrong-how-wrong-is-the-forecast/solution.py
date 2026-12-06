def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)

    result = []

    for i in range(len(forecast)):
        result.append((forecast[i] - actual[i]) ** 2)

    mean_error = sum(result) / len(result)

    return mean_error