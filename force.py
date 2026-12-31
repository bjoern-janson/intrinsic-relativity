"""Study 24. Exact value of access, calibration and sensor construction."""
from collections import Counter, defaultdict
from math import comb
import json
from blind import X, local

RULES = (15, 51, 85, 105, 150, 170, 204, 240)
BALL = [sum(comb(8,i) for i in range(k+1)) for k in range(9)]
MASKS = (0, 1, 15, 255)


def inverse(rule):
    table = {local(rule,x):x for x in X}
    return tuple(table[y] for y in X)


DEC = {r:inverse(r) for r in RULES}


def groups(mask, known):
    cells = defaultdict(Counter)
    for r in RULES:
        for y,x in enumerate(DEC[r]):
            cells[(r if known else None,y & mask)][x] += 1
    return cells.values()


def neighborhoods():
    # A 256-bit set of attainable goals at each radius for each source.
    out = []
    for x in X:
        layers = [0]*9
        for g in X:
            layers[(x^g).bit_count()] |= 1<<g
        for k in range(1,9):
            layers[k] |= layers[k-1]
        out.append(layers)
    return out


REACH = neighborhoods()


def score(cells):
    # First cover each goal with its most frequent feasible source.
    curve = [0]*9
    for cell in cells:
        seen = [0]*9
        for x,n in cell.most_common():
            for k,reachable in enumerate(REACH[x]):
                curve[k] += n*(reachable & ~seen[k]).bit_count()
                seen[k] |= reachable
    return curve


def wrong():
    # Believe the display is the source. If that guess is infeasible,
    # abstain from flipping. Average only over genuinely wrong laws.
    curve = [0]*9
    for r in RULES:
        if r == 204:
            continue
        for y,x in enumerate(DEC[r]):
            for goal in X:
                k = (goal^y).bit_count()
                if x == goal:
                    for b in range(k):
                        curve[b] += 1
                if x == y:
                    for b in range(k,9):
                        curve[b] += 1
    return curve


def calibration():
    # One known single-bit input to the decoder on a reference device.
    answers = {r:DEC[r][1] for r in RULES}
    hits = 0
    for r in RULES:
        candidates = [s for s in RULES if DEC[s][1] == answers[r]]
        inferred = candidates[0]
        hits += sum(x == DEC[inferred][y] for y,x in enumerate(DEC[r]))
    return dict(reference_outputs=answers, correct_predictions=hits,
                success=[None]+[hits*n for n in BALL[:-1]])


def support(table):
    return sum(1<<i for i in range(8)
               if any((table[y]^table[y^(1<<i)])&1 for y in X))


def built(mask, budget, horizon=8):
    # Expected number of correct bits, in units of 1/2**horizon.
    remaining = budget - (mask.bit_count()-1)
    if remaining < 0 or not mask&1:
        raise ValueError(mask)
    if mask & NEED != NEED:
        return horizon * (1<<(horizon-1))
    return sum(comb(horizon,d)*(horizon-max(0,d-remaining))
               for d in range(horizon+1))


NEED = support(DEC[150])


def construction():
    result = []
    for b in range(16):
        options = [m for m in X if m&1 and m.bit_count() <= b+1]
        def choose(menu):
            m = max(menu,key=lambda x:(built(x,b),-x.bit_count(),-x))
            return [m,built(m,b)]
        result.append(dict(budget=b, fixed=built(1,b),
                           informed=choose(options),
                           prefix=choose(m for m in options if m&(m+1)==0)))
    return result


def priced():
    """Follow-up: pay per output site on the same reference device."""
    rows = []
    cache = {}
    for mask in X:
        cost = mask.bit_count()
        if cost > 3:
            continue
        labels = [DEC[r][1] & mask for r in RULES]
        partition = tuple(labels.index(label) for label in labels)
        if partition not in cache:
            cells = defaultdict(Counter)
            for label,r in zip(partition,RULES):
                for y,x in enumerate(DEC[r]):
                    cells[label,y][x] += 1
            cache[partition] = score(cells.values())
        rows.append((mask,cache[partition]))
    return [max(([v[b-m.bit_count()],m] for m,v in rows if m.bit_count() <= b),
                key=lambda pair:(pair[0],-pair[1].bit_count(),-pair[1])) for b in range(9)]


def report():
    return dict(denominator=8*256*256, physical_reach=BALL,
                hidden={m:score(groups(m,False)) for m in MASKS},
                known={m:score(groups(m,True)) for m in MASKS},
                probe=calibration(), priced=priced(), wrong_denominator=7*256*256,
                wrong_identity=wrong(), support=NEED, build=construction())


if __name__ == '__main__':
    print(json.dumps(report(),indent=2))
