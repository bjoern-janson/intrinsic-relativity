"""Study 19. Four annuli, 16 sectors, four coordinates per site."""
import json
import numpy as np
from spin import boost, norm, rotate, unit, data

MODES = ("still", "rigid", "shear", "exchange", "vortex", "mix")
GAPS = (0, 1, 2, 4, 8, 16, 32, 64)
GATES = (0, 2, 5)


def routing(mode):
    """Return source site for every destination. Outer ring first."""
    if mode not in MODES:
        raise ValueError(mode)
    speeds = (1, 1, 3, 3) if mode in ("shear", "vortex", "mix") else (1,)*4
    if mode == "still":
        speeds = (0,)*4
    src = np.array([np.roll(np.arange(16)+16*r, speed)
                    for r, speed in enumerate(speeds)])
    if mode in ("exchange", "vortex", "mix"):
        for r, j in enumerate(GATES):
            src[[r,r+1], j] = src[[r+1,r], j]
    return src.ravel()


def setup(seed):
    rng = np.random.default_rng(seed+20000)
    return (unit(rng.normal(size=(64,4))), rng.normal(size=(8,64,4))/np.sqrt(8),
            rng.uniform(-.6,.6,(64,2)))


def travel(x, mode, angle):
    y = rotate(x[:, routing(mode)], angle)
    if mode == "mix":
        z = y.reshape(-1,4,16,4)
        y = unit(z + .2*np.roll(z, 1, axis=2)).reshape(y.shape)
    return y


def inject(x, cue, matrix, outer=False):
    f = (cue @ matrix.reshape(8,256)).reshape(-1,64,4)
    if outer:
        f[:,16:] = 0
    return boost(x, .4*np.tanh(.5*norm(f)/.8)*unit(f))


def scores(seed, mode, outer=False):
    cues, labels = data(seed)
    cues = cues[:256]
    start, matrix, angle = setup(seed)
    x = inject(start[None], cues[:,0], matrix, outer)
    hits = []
    for gap in range(max(GAPS)+1):
        if gap in GAPS:
            z = inject(x, cues[:,1], matrix, outer).reshape(256,256)/8
            gram = z[:128] @ z[:128].T
            alpha = np.linalg.solve(gram+.001*np.eye(128), np.eye(4)[labels[:128]])
            pred = (z[128:] @ z[:128].T @ alpha).argmax(1)
            hits.append(int((pred == labels[128:256]).sum()))
        if gap < max(GAPS):
            x = travel(x, mode, angle)
    return hits


def report():
    return dict(gaps=GAPS, seeds=list(range(96,112)), per_seed=128,
                hits={name:{m:[scores(s,m,outer) for s in range(96,112)] for m in MODES}
                      for name,outer in (("all",False),("rim",True))})


if __name__ == "__main__":
    print(json.dumps(report(),separators=(",",":")))
