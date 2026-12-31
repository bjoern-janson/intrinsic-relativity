"""Follow-up. Compare against refitting a decoder per fixed environment."""
from adapt import GRID, LAGS, setup, data, states, np, select, json


def trial(seed, transferred):
    cues, labels = data(seed)
    y = np.column_stack((np.tile(np.indices((4,4)).reshape(2,-1).T,(16,1)),labels[:256]))
    labels = np.eye(4)[y[:64]].reshape(64,12)
    z = np.array([[states(cues[:256], setup(seed), g, t) for t in LAGS] for g in GRID])
    train = z[:,:,:64].reshape(len(GRID),128,256)
    targets = np.tile(labels,(2,1))
    # Shared model in primal form. Each specialist in dual form.
    allx = train.reshape(-1,256)
    shared = np.linalg.solve(allx.T @ allx + .001*np.eye(256),
                             allx.T @ np.tile(targets,(len(GRID),1)))
    def score(arr):
        guess = arr.reshape(32,2,192,3,4).argmax(-1)
        hits = guess == y[64:][None,None]
        return hits[:,:,:64].sum(2), hits[:,:,64:].sum(2)
    cal, test = score(z[:,:,64:] @ shared)
    spec = np.array([x.T @ np.linalg.solve(x@x.T+.001*np.eye(128), targets)
                     for x in train])
    local, held = score(z[:,:,64:] @ spec[:,None])
    def hits(table, choice):
        return int(np.take_along_axis(table, choice[None],axis=0).sum())
    return dict(seed=seed, context=hits(test,select(cal)), fixed=hits(test,select(cal,"global")),
                transferred=hits(test,transferred),
                specialist=hits(held,select(local,"global")),
                specialist_oracle=hits(held,select(held,"global")),
                fixed_oracle=hits(test,select(test,"global")))


def report():
    from pathlib import Path
    old = json.loads(Path(__file__).with_name("adapt.json").read_text())
    transfer = select(np.sum([x["calibration"] for x in old],axis=0))
    return dict(transfer=transfer.tolist(), rows=[trial(s,transfer) for s in range(160,176)])


if __name__ == "__main__":
    print(json.dumps(report(),indent=2))
