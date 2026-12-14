"""Exact overlap of three closed regions on a simplex and parity of a signed graph."""
from itertools import product


def nerve(cut):
    edges = 3 if 2*cut <= 100 else 0
    faces = int(3*cut <= 100)
    components = 3 if edges == 0 else 1
    cycles = components - (3-edges+faces)
    return components, cycles


for percent in [60, 50, 45, 34, 33, 30]:
    print(percent, "components, holes", nerve(percent))
for signs in [(1,1,1),(-1,-1,1),(-1,-1,-1)]:
    costs = []
    for a,b,c in product([-1,1], repeat=3):
        costs.append(sum(x != y for x,y in zip((a*b,b*c,c*a), signs, strict=True)))
    print("edge signs", signs, "minimum conflicts", min(costs))
