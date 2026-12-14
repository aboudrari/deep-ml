def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip
    total = 0
    for speed in speeds:
        total += speed**(-1)
    return len(speeds) / total
    
