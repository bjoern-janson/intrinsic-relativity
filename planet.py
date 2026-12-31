"""Study 20. A fixed source and a rotating spherical receiver."""
import json
import numpy as np
from spin import data, rotate
from vortex import setup, inject

TILTS = (0, 30, 60, 90)
TICKS = tuple(range(0, 65, 4))
SEEDS = tuple(range(112, 128))


def sites():
    # 32 upper-hemisphere sites plus their antipodes. z is the spin axis.
    i = np.arange(32)
    z = (i+.5)/32
    phi = np.pi*(3-np.sqrt(5))*i + .13
    radius = np.sqrt(1-z*z)
    upper = np.column_stack((radius*np.cos(phi), radius*np.sin(phi), z))
    return np.vstack((upper, -upper))


def lit(tick, tilt):
    theta, a = tick*2*np.pi/64, np.deg2rad(tilt)
    sun = [np.cos(a)*np.cos(theta), -np.cos(a)*np.sin(theta), np.sin(a)]
    return sites() @ sun > 0


def read(train, answers):
    return np.linalg.solve(train.T @ train + .001*np.eye(train.shape[1]),
                           train.T @ answers)


def trial(seed, tilt, precess=False):
    cues, labels = data(seed)
    cues = cues[:256]
    start, mix, angle = setup(seed)
    first = inject(start[None], cues[:,0], mix*lit(0, tilt)[None,:,None])
    targets = np.column_stack((np.tile(np.indices((4,4)).reshape(2,-1).T,(16,1)),
                               labels[:256]))
    y = np.eye(4)[targets].reshape(256,12)
    states = []
    for t in TICKS:
        x = rotate(first, angle*t) if precess else first
        z = inject(x, cues[:,1], mix*lit(t, tilt)[None,:,None])
        states.append(z.reshape(256,256)/8)
    # Pooled decoder sees all training examples at eight phases, no clock.
    pooled = read(np.vstack([x[:128] for x in states[:16:2]]), np.tile(y[:128],(8,1)))
    results = []
    for z in states:
        def score(w):
            guess = (z[128:] @ w).reshape(128,3,4).argmax(-1)
            return (guess == targets[128:]).sum(0).tolist()
        results.append([score(read(z[:128], y[:128])), score(pooled)])
    return results


def report():
    return dict(ticks=TICKS, seeds=SEEDS,
                overlap={a:[int(sum(lit(0,a)&lit(t,a))) for t in TICKS] for a in TILTS},
                hits={str(a)+suffix:[trial(s,a,bool(suffix)) for s in SEEDS]
                      for a in TILTS for suffix in ("","_precession")})


if __name__ == "__main__":
    print(json.dumps(report(),separators=(",",":")))
