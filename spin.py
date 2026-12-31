"""Small spherical reservoir experiment. NumPy, CPU, no external data."""
import json
import numpy as np


def norm(x):
    return np.linalg.norm(x, axis=-1, keepdims=True)


def unit(x):
    return x / np.maximum(norm(x), 1e-15)


def boost(x, p):
    """Normalized rapidity form, p is p-tilde in section 3.3."""
    q = (p*p).sum(-1, keepdims=True)
    z = (x*p).sum(-1, keepdims=True)
    return ((1-q)*x + 2*(1+z)*p) / (1+2*z+q)


def rotate(x, angle):
    u, v = x[..., ::2], x[..., 1::2]
    c, s = np.cos(angle), np.sin(angle)
    return np.stack((c*u-s*v, s*u+c*v), axis=-1).reshape(x.shape)


def data(seed):
    rng = np.random.default_rng(seed)
    cues, labels = [], []
    for _ in range(2):
        codes = np.linalg.qr(rng.normal(size=(8, 8)))[0][:4]
        table = rng.permutation(4)[(rng.permutation(4)[:, None]+rng.permutation(4)) % 4]
        pairs = np.tile(np.indices((4, 4)).reshape(2, -1).T, (16, 1))
        cues.append(unit(codes[pairs]+rng.normal(0, .12, (256, 2, 8))))
        labels.append(table[tuple(pairs.T)])
    return np.vstack(cues), np.concatenate(labels)


def features(cues, seed, mode="spin", loops=1, gain=1.0):
    if mode == "product":
        return (cues[:, 0, :, None]*cues[:, 1, None, :]).reshape(len(cues), 64)
    if mode == "last":
        return cues[:, 1]
    rng = np.random.default_rng(seed+10000)
    start = unit(rng.normal(size=(8, 8)))
    mix = rng.normal(size=(8, 8, 8))/np.sqrt(8)
    angle = rng.uniform(-1, 1, (8, 4))
    if mode == "no_rotation":
        angle *= 0
    x = np.broadcast_to(start, (len(cues), 8, 8))
    for cue in cues.transpose(1, 0, 2):
        drive = (cue @ mix.reshape(8, 64)).reshape(-1, 8, 8)
        for _ in range(loops):
            field = drive
            if mode != "uncoupled":
                field = drive + .4*np.roll(x, 1, axis=1) - .2*np.roll(x, -1, axis=1)
            p = .4*np.tanh(gain*norm(field)/.8)*unit(field)
            y = rotate(x, angle/2)
            x = unit(y+2*p) if mode == "normalized" else boost(y, p)
            x = rotate(x, angle/2)
    return x.reshape(len(cues), -1)


def evaluate(x, y, ridge=.01):
    # Each example starts from a fresh fast state. Only these statistics persist.
    x = unit(x)
    gram = np.eye(x.shape[1])*ridge
    cross = np.zeros((x.shape[1], 4))

    def learn(rows):
        gram[:] += x[rows].T @ x[rows]
        cross[:] += x[rows].T @ np.eye(4)[y[rows]]

    def hits(rows):
        pred = (x[rows] @ np.linalg.solve(gram, cross)).argmax(1)
        return int((pred == y[rows]).sum())

    a, b = slice(128, 256), slice(384, 512)
    result = [hits(a)]
    for left, right in ((0,16), (16,64), (64,128)):
        learn(slice(left, right))
        result.append(hits(a))
    result.append(hits(b))
    learn(slice(256,384))
    return result + [hits(a), hits(b)]


def report():
    scores = {}
    for seed in range(32):
        cues, y = data(seed)
        for mode in ("last", "product", "spin", "normalized", "no_rotation", "uncoupled"):
            for loops in ((1, 2, 4) if mode in ("spin", "normalized") else (1,)):
                x = features(cues, seed, mode, loops)
                scores.setdefault(f"{mode}_{loops}", []).append(evaluate(x, y))
    return dict(columns=["reset", "a16", "a64", "a128", "b_before", "a_after", "b_after"],
                per_test=128, seeds=list(range(32)), hits=scores)


if __name__ == "__main__":
    print(json.dumps(report(), separators=(",", ":")))
