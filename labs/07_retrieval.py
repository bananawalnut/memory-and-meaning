"""Tied dot-product retrieval. Row vectors. The energy assumes unit pattern scale."""
import numpy as np


def recall(x, m, beta):
    logits = beta * x @ m.T
    mass = np.exp(logits - logits.max(axis=-1, keepdims=True))
    weights = mass / mass.sum(axis=-1, keepdims=True)
    return weights @ m, weights


def energy(x, m, beta):
    return (x*x).sum(axis=-1)/2 - np.logaddexp.reduce(beta*x @ m.T, axis=-1)/beta


rng = np.random.default_rng(51)
m = np.array([[1., 0.], [-1., 0.], [0., 1.], [0., -1.]])
cues = m + rng.normal(0, 0.18, size=m.shape)
q = np.array([[0.6, -0.8], [0.8, 0.6]])
for t in [q, q @ np.diag([2., 1.])]:
    predicted, weights = recall(cues, m, 4)
    target, target_weights = recall(cues @ t, m @ t, 4)
    print("map residual", round(np.linalg.norm(predicted @ t - target), 7),
          "max weight change", round(abs(weights-target_weights).max(), 7))
    if np.allclose(t.T @ t, np.eye(2)):
        assert np.allclose(predicted @ t, target)
for beta in [0.5, 2, 6]:
    x = cues.copy()
    for step in range(12):
        y, _ = recall(x, m, beta)
        assert np.all(energy(y, m, beta) <= energy(x, m, beta) + 1e-10)
        x = y
    print("beta", beta, "mean final norm", round(np.linalg.norm(x, axis=1).mean(), 4))
