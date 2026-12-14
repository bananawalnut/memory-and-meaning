"""Paired anchor alignment with a fresh test set and a shuffled correspondence."""
import numpy as np


def fit(source, target):
    u, _, vt = np.linalg.svd(source.T @ target, full_matrices=False)
    return u @ vt


def distances(x):
    return np.linalg.norm(x[:, None, :] - x[None, :, :], axis=-1)


rng = np.random.default_rng(73)
a = rng.normal(size=(90, 5))
q, _ = np.linalg.qr(rng.normal(size=(5, 5)))
b = a @ q
train = np.arange(60)
test = np.arange(60, 90)
for name, target in [("rotation", b), ("stretch", b * [1, 1, 1, 1, 3]),
                     ("loss", b * [1, 1, 1, 1, 0])]:
    truth = target[test]
    for label, pairs in [("paired", train), ("shuffled", rng.permutation(train))]:
        estimated = fit(a[train], target[pairs])
        predicted = a[test] @ estimated
        rmse = np.mean((truth - predicted) ** 2) ** 0.5
        upper = np.triu_indices(len(test), 1)
        rsa = np.corrcoef(distances(truth)[upper], distances(predicted)[upper])[0, 1]
        print(name, label, "RMSE %.4f  distance correlation %.4f" % (rmse, rsa))
        if name == "rotation" and label == "paired":
            assert rmse < 1e-10
