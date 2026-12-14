"""Run with Python 3.11+. Keep the predictions you made before you run."""
from math import sqrt


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cosine(a, b):
    denominator = sqrt(dot(a, a) * dot(b, b))
    if denominator == 0:
        raise ValueError("A zero vector has no direction")
    return dot(a, b) / denominator


query = [2, 1]
anchors = {"river": [1, 0], "loan": [0, 1], "diagonal": [1, 1]}
for name, anchor in anchors.items():
    print(name, round(cosine(query, anchor), 4))
assert cosine([1, 0], [0, 1]) == 0
assert cosine([0, 2], [0, 1]) == 1
