"""Frozen synthetic system with a known readout. Compare transfer and editing."""
import numpy as np

rng = np.random.default_rng(201)
x = rng.normal(size=(300, 6))
q, _ = np.linalg.qr(rng.normal(size=(6, 6)))
y = x @ q
target_axis = q[0]
readout = y[200:] @ target_axis
for name, pairs in [("matched", np.arange(200)), ("shuffled", rng.permutation(200))]:
    fitted = np.linalg.lstsq(x[:200],y[pairs],rcond=None)[0]
    transferred = (x[200:] @ fitted) @ target_axis
    print(name, "transfer RMSE", round(np.mean((transferred-readout)**2)**0.5, 5))
    for axis in [0,1]:
        edited = (y[200:]+fitted[axis]) @ target_axis
        print("axis", axis, "mean logit change", round((edited-readout).mean(), 5))
