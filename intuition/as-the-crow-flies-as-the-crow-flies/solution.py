import numpy as np 

def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    result = 0
    for point in range(len(b)):

        result += np.sum((b[point] - a[point])**2)

    return np.sqrt(result)
 