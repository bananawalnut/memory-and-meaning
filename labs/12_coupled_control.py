"""A synthetic positive control for structured pooling, not an identification of glia.

An initial noisy observation encodes the old mappings of four local domains. A delay
and sometimes an unannounced switch precede an ambiguous two-choice query. The
index of the queried domain is revealed only at readout. There is no label feedback.
"""
import numpy as np

DOMAINS = 4
CHANNELS = 6
DIM = DOMAINS * CHANNELS
pool = np.repeat(np.eye(DOMAINS), CHANNELS, axis=1) / CHANNELS
mix = np.random.default_rng(71)
scrambled = pool[:, mix.permutation(DIM)]
generic = np.linalg.qr(mix.normal(size=(DIM, DOMAINS)))[0].T / np.sqrt(CHANNELS)


def trace(observations, projection, rate=0.8, persistence=0.91):
    synaptic = np.zeros_like(observations[0])
    local = np.zeros((len(synaptic), DOMAINS))
    for sample in observations:
        local = persistence * local + (1-persistence) * (synaptic @ projection.T)
        synaptic = rate * synaptic + (1-rate) * sample
    return local


def episodes(seed, delay, n=400):
    rng = np.random.default_rng(seed)
    old = rng.choice([-1, 1], (n, DOMAINS))
    switched = rng.integers(0, 2, n).astype(bool)
    domain = rng.integers(0, DOMAINS, n)
    key = rng.choice([-1, 1], n)
    index = (np.arange(n), domain)
    context = old[index] * np.where(switched, -1, 1)
    target = key * context
    initial = np.repeat(old, CHANNELS, axis=1) + rng.normal(size=(n, DIM))
    blanks = rng.normal(0, .15, (delay, n, DIM))
    samples = [initial, *blanks]
    present = key * (.45 * context + rng.normal(size=n))
    def correct(state):
        return np.sign(present + key*state) == target
    direct = (initial @ pool.T)[index]
    solutions = {"present or reset": correct(0), "direct history": correct(direct)}
    for name,projection in [("local",pool),("scrambled",scrambled),("generic",generic)]:
        # Divide by the fixed response to a single initial unit pulse at delay 1.
        # No tuning on accuracy or test-time context, even at longer delays.
        signal = trace(samples, projection)[index] / (.2 * .09)
        solutions[name] = correct(signal)
    if delay == 1:
        assert np.allclose(trace(samples, pool)[index] / (.2 * .09), direct)
    for name,outcome in solutions.items():
        yield name, outcome[switched].mean(), outcome[~switched].mean()


if __name__ == "__main__":
    for delay in [1, 8, 32]:
        by_method = {}
        for seed in range(5):
            for name,changed,repeated in episodes(seed, delay):
                by_method.setdefault(name, []).append([changed, repeated])
        print("Delay",delay,"switch, repeat")
        for name,values in by_method.items():
            print(name, np.round(np.mean(values, axis=0), 3))
