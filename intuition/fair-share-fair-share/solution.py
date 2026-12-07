def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    result = 0 
    for value in values:
        result += value
    return result / len(values)
