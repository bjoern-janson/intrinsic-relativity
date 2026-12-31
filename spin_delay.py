"""Insert blank time between the two signals, refitting at each delay."""
import json
from pathlib import Path
from spin import np, features, unit, data


def delays():
    settings = json.loads(Path(__file__).with_name("spin_check.json").read_text())
    out = {}
    for mode in ("spin", "normalized", "uncoupled", "no_rotation", "normalized_matched"):
        loops, gain, ridge = settings["spin" if mode == "normalized_matched" else mode]["chosen"]
        out[mode] = {}
        for gap in (0, 2, 8, 32):
            scores = []
            for seed in range(80, 96):
                cues, y = data(seed)
                x = np.zeros((256, gap+2, 8))
                x[:, [0,-1]] = cues[:256]
                f = unit(features(x, seed, mode.removesuffix("_matched"), loops, gain))
                train = f[:128]
                weight = np.linalg.solve(train.T @ train + ridge*np.eye(64),
                                         train.T @ np.eye(4)[y[:128]])
                scores.append(int(((f[128:] @ weight).argmax(1) == y[128:256]).sum()))
            out[mode][str(gap)] = scores
    return out


if __name__ == "__main__":
    print(json.dumps(delays(), separators=(",", ":")))
