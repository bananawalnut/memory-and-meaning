"""Synthetic cue conflict. A scalar trace is a generic memory proxy, with no cell identity."""
import numpy as np


def episodes(seed, n=240):
    rng = np.random.default_rng(seed)
    old = rng.choice([-1, 1], n)
    cue = rng.choice([-1, 1], n)
    switch = rng.random(n) < 0.3
    context = np.where(switch, -old, old)
    target = cue * context
    current = 0.35*context + rng.normal(size=n)
    prior = old + rng.normal(0, 0.5, size=n)
    return cue, target, current, prior, switch


def score(features, test, target):
    w = np.linalg.solve(features.T @ features + np.eye(features.shape[1]), features.T @ target)
    return np.sign(test @ w)


def designs(seed):
    cue, y, now, prior, switched = episodes(seed)
    rng = np.random.default_rng(seed+300)
    x = cue * now
    history = cue * prior
    smooth = cue * (0.7*now+0.3*prior)
    return {
        "current": x[:,None],
        "extra noise": np.c_[x,rng.normal(size=len(x))],
        "history": np.c_[x,history],
        "trace": np.c_[x,smooth],
        "shuffled trace": np.c_[x,cue*rng.permutation(prior)]}, y, switched


train, y_train, _ = designs(11)
test, y_test, switch = designs(22)
for name in train:
    predicted = score(train[name], test[name], y_train)
    correct = predicted == y_test
    print(name, "overall, switch, repeat", np.round(
        [correct.mean(), correct[switch].mean(), correct[~switch].mean()], 3))
