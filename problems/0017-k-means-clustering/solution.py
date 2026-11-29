
import math

def k_means_clustering(
    points: list[tuple[float, ...]],
    k: int,
    initial_centroids: list[tuple[float, ...]],
    max_iterations: int
) -> list[tuple[float, ...]]:

    def euclidean_distance(point1, point2):
        return math.sqrt(
            sum((a - b) ** 2 for a, b in zip(point1, point2))
        )

    centroids = list(initial_centroids)

    for _ in range(max_iterations):

        # Assignment Step
        clusters = [[] for _ in range(k)]

        for point in points:

            distances = [
                euclidean_distance(point, centroid)
                for centroid in centroids
            ]

            closest_centroid = distances.index(min(distances))

            clusters[closest_centroid].append(point)

        # Update Step
        new_centroids = []

        for i in range(k):

            if len(clusters[i]) == 0:
                new_centroids.append(centroids[i])
                continue

            mean = tuple(
                sum(coordinates) / len(clusters[i])
                for coordinates in zip(*clusters[i])
            )

            new_centroids.append(mean)

        centroids = new_centroids

    # Round each coordinate to 4 decimal places
    final_centroids = [
        tuple(round(coordinate, 4) for coordinate in centroid)
        for centroid in centroids
    ]

    return final_centroids
