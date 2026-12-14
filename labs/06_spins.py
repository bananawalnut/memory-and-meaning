"""Enumerate the three-spin classical Hebb example. Keep the old sign on ties."""
from itertools import product

patterns = [(-1, 1, 1), (1, -1, 1), (1, 1, -1)]


def coupling(memories):
    return [[sum(p[i]*p[j] for p in memories)/3 if i != j else 0
             for j in range(3)] for i in range(3)]


def energy(s, w):
    return -sum(w[i][j]*s[i]*s[j] for i in range(3) for j in range(i))


def sweep(s, w):
    current = list(s)
    for i, row in enumerate(w):
        before = energy(current, w)
        field = sum(a*b for a,b in zip(row, current, strict=True))
        if field != 0:
            current[i] = 1 if field > 0 else -1
        assert energy(current, w) <= before + 1e-12
    return tuple(current)


for count in [1, 3]:
    w = coupling(patterns[:count])
    print("patterns", count)
    for initial in product([-1, 1], repeat=3):
        final = sweep(initial, w)
        print(initial, round(energy(initial, w), 3), "after one sweep", final)
