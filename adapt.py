"""Study 21. Change input conditions around a frozen ridge decoder."""
from itertools import product
import json
import numpy as np
from planet import sites, lit, read
from spin import data, unit
from vortex import inject, setup

GRID = tuple(product((0,60), (1,2), (0,.5), (0,16), (1,2)))
LAGS = (16,32)
SEEDS = range(128,160)
NEAR = np.argsort(-(sites() @ sites().T), axis=1)[:,1]


def states(cues, params, setting, lag):
    tilt, speed, link, life, early = setting
    start, mix, _ = params
    x = start[None]
    for _ in range(early):
        x = inject(x, cues[:,0], mix*lit(0,tilt)[None,:,None])
    delta = x - start
    if link:
        delta = delta + link*delta[:,NEAR]
    keep = 2**(-lag/life) if life else 1
    x = unit(start + keep*delta)
    for _ in range(3-early):
        x = inject(x, cues[:,1], mix*lit(lag*speed,tilt)[None,:,None])
    return x.reshape(len(cues),256)/8


def outcomes(seed):
    cues, labels = data(seed)
    cues = cues[:256]
    params = setup(seed)
    ids = np.tile(np.indices((4,4)).reshape(2,-1).T, (16,1))
    y = np.column_stack((ids,labels[:256]))
    z = np.array([[states(cues, params, g, t) for t in LAGS] for g in GRID])
    w = read(z[:,:,:64].reshape(-1,256),
             np.tile(np.eye(4)[y[:64]].reshape(64,12), (len(GRID)*2,1)))
    # Axes: setting, delay, requested answer, example. Never fit again.
    pred = (z[:,:,64:] @ w).reshape(len(GRID),2,192,3,4).argmax(-1)
    return (pred == y[64:]).transpose(0,1,3,2)


def select(counts, mode="context"):
    if mode == "context":
        return counts.argmax(0)
    if mode == "global":
        return np.full((2,3), counts.sum((1,2)).argmax())
    if mode == "task":
        return np.tile(counts.sum(1).argmax(0), (2,1))
    if mode == "delay":
        return np.repeat(counts.sum(2).argmax(0)[:,None], 3, 1)
    raise ValueError(mode)


def assess(cal, test):
    result = {}
    def record(name, chosen):
        hits = np.take_along_axis(test,chosen[None],axis=0)[0]
        result[name] = dict(choice=chosen.tolist(), hits=hits.tolist())
    for name in ("global","context","task","delay"):
        record(name,select(cal,name))
    record("hindsight_fixed",select(test,"global"))
    record("hindsight_context",select(test))
    record("wrong_task", np.roll(select(cal),1,axis=1))
    # Restrict one knob to one shared value across all six contexts.
    for j in range(5):
        choices = []
        for v in sorted({g[j] for g in GRID}):
            masked = np.where(np.array([g[j]==v for g in GRID])[:,None,None], cal,-1)
            choices.append((masked.max(0).sum(),select(masked)))
        record(f"lock{j}",max(choices,key=lambda p:p[0])[1])
    return result


def world(seed):
    hits = outcomes(seed)
    test = hits[:,:,:,64:].sum(3)
    cal = hits[:,:,:,:64].sum(3)
    return dict(seed=seed, calibration=cal.tolist(), test=test.tolist(),
                policies=assess(cal,test),
                learning={str(n):[int(np.take_along_axis(test,select(
                    hits[:,:,:,:n].sum(3),mode)[None],0).sum())
                    for mode in ("global","context")] for n in (16,32,48,64)})


if __name__ == "__main__":
    print(json.dumps([world(s) for s in SEEDS],separators=(",",":")))
