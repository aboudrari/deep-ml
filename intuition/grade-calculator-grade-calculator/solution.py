def final_grade(scores, weights):
    # scores: one per piece of work, e.g. [80, 90, 70]
    # weights: how much each one counts, e.g. [20, 30, 50]
    # return one final grade
    grade = 0
    sum_of_weights = 0

    for i in range(len(scores)):
        grade += scores[i] * weights[i]
        sum_of_weights += weights[i]
    return grade / sum_of_weights
