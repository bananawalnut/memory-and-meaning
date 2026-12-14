"""Numerical leakage, discretisation and fixed points. Time is in arbitrary units."""
import math


def decay(step, duration):
    state = 1.0
    for _ in range(round(duration / step)):
        state += step * (-state)
    return state


for dt in [2.5, 1, 0.5, 0.1, 0.01]:
    estimate = decay(dt, 5)
    print("step", dt, "x(5)", round(estimate, 6), "error", round(abs(estimate-math.exp(-5)), 6))
assert abs(decay(0.01, 5) - math.exp(-5)) < 0.001
for gain in [0.5, 1.5]:
    for x in [-0.1, 0, 0.1]:
        start = x
        for _ in range(60):
            x = math.tanh(gain*x)
        print("gain", gain, "start", start, "end", round(x, 5))
