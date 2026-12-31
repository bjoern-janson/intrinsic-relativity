"""Follow-up. Decode the first cue at the same time as the pair label."""
import json
from vortex import np, data, setup, inject, GAPS, travel


def probe(seed):
    cues, labels = data(seed)
    start, matrix, angle = setup(seed)
    x = inject(start[None], cues[:256,0], matrix, True)
    ids = np.indices((4,4)).reshape(2,-1).T
    answers = np.column_stack((np.tile(ids,(16,1)), labels[:256]))
    targets = np.eye(4)[answers].reshape(256,12)
    out = {}
    for t in range(65):
        if t in GAPS:
            z = inject(x, cues[:256,1], matrix, True).reshape(256,256)/8
            alpha = np.linalg.solve(z[:128] @ z[:128].T+.001*np.eye(128), targets[:128])
            pred = (z[128:] @ z[:128].T @ alpha).reshape(128,3,4).argmax(-1)
            out[str(t)] = (pred == answers[128:]).sum(0).tolist()
        x = travel(x, 'vortex', angle)
    return out


if __name__ == '__main__':
    print(json.dumps([probe(i) for i in range(96,112)],separators=(',',':')))
