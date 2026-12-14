"""When does a contextual rotation outperform a single orthogonal fit?"""
import numpy as np


def rotation(a,b):
    u,_,vt = np.linalg.svd(a.T @ b)
    return u @ vt


rng = np.random.default_rng(27)
x = rng.normal(size=(300,2))
domain = np.arange(300) % 2
y = x.copy()
y[domain==1] = x[domain==1] @ np.array([[0.,-1.],[1.,0.]])
y += rng.normal(scale=.05,size=x.shape)
train = np.arange(200)
test = np.arange(200,300)
global_map = rotation(x[train], y[train])
for name, grouping in [("real",domain), ("random",rng.permutation(domain))]:
    local = []
    for k in range(2):
        idx = train[grouping[train]==k]
        local.append(rotation(x[idx],y[idx]))
    predicted = np.array([x[i] @ local[grouping[i]] for i in test])
    rmse = np.sqrt(np.mean((predicted-y[test])**2))
    discrepancy = np.mean(np.linalg.norm(x[test] @ (local[0]-local[1]),axis=1))
    print(name, "RMSE", round(rmse,4), "counterfactual map disagreement", round(discrepancy,4))
print("global RMSE", round(np.mean((x[test] @ global_map-y[test])**2)**0.5,4))
