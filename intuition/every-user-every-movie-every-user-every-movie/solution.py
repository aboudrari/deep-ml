def all_scores(movies, tastes):
    results = []

    for movie in movies:
        movie_scores = []

        for j in range(tastes.shape[1]):
            scores = 0
            person_taste = tastes[:, j]

            for i in range(len(movie)):
                scores += movie[i] * person_taste[i]

            movie_scores.append(scores)

        results.append(movie_scores)

    return results