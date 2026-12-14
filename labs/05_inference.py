"""Synthetic repeated measures. A person is the independent unit here."""
import numpy as np

rng = np.random.default_rng(47)
offset = rng.normal(0.035, 0.11, size=(16, 1))
change = offset + rng.normal(0, 0.03, size=(16, 40))
units = change.mean(axis=1)
for name, sample in [("naive trials", change.ravel()), ("people", units)]:
    estimates = rng.choice(sample, size=(4000, len(sample)), replace=True).mean(axis=1)
    print(name, "mean", round(sample.mean(), 4), "95% percentile interval",
          np.round(np.quantile(estimates, [0.025, 0.975]), 4))
signs = rng.choice([-1, 1], size=(9999, len(units)))
null = abs((units * signs).mean(axis=1))
print("two-sided sign randomisation p", (1 + sum(null >= abs(units.mean()))) / (len(null) + 1))
