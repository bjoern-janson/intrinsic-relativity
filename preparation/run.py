"""Study 11. Compare policies trained from identical three-step trajectories."""
from collections import Counter
from itertools import product
import json
import numpy as np

N, WIDTH, EPOCHS = 16, 48, 180
WORDS = tuple(product(range(2), repeat=3))


def world(seed):
    rng = np.random.default_rng(seed)
    edges = np.stack([rng.permutation(N) for _ in range(2)], axis=1)
    order = [rng.permutation(8).tolist() for _ in range(N)]
    return edges.tolist(), order


def walk(edges, s, word):
    for a in word:
        s = edges[s][a]
    return s


def dataset(edges, order, count):
    steps, paths = [], []
    for start, choices in enumerate(order):
        for i in choices[:count]:
            x = start
            for a in WORDS[i]:
                y = edges[x][a]
                steps.append((x, a, y))
                x = y
            paths.append((start, x, i))
    return steps, paths


def fit(rows, second, outputs, seed):
    """Two one-hot inputs, tanh hidden layer, softmax loss, full-batch Adam."""
    rng = np.random.default_rng(seed)
    states, context, labels = np.array(rows).T
    x = np.column_stack((np.eye(N)[states], np.eye(second)[context]))
    y = np.eye(outputs)[labels]
    params = [rng.normal(0, .2, (N+second, WIDTH)), np.zeros(WIDTH),
              rng.normal(0, .2, (WIDTH, outputs)), np.zeros(outputs)]
    m, v = [0]*4, [0]*4
    for t in range(1, EPOCHS+1):
        w, b, u, c = params
        h = np.tanh(x @ w + b)
        logits = h @ u + c
        prob = np.exp(logits - logits.max(axis=1, keepdims=True))
        err = (prob / prob.sum(axis=1, keepdims=True) - y) / len(x)
        delta = (err @ u.T) * (1 - h*h)
        grads = (x.T @ delta, delta.sum(axis=0), h.T @ err, err.sum(axis=0))
        for i, g in enumerate(grads):
            m[i] = .9*m[i] + .1*g
            v[i] = .999*v[i] + .001*g*g
            params[i] -= .03*(m[i]/(1-.9**t))/(np.sqrt(v[i]/(1-.999**t))+1e-8)

    def predict(s, a, exclude=()):
        scores = np.tanh(w[s] + w[N+a] + b) @ u + c
        for index in exclude:
            scores[index] = -np.inf
        return int(scores.argmax())
    return predict


def choose(step, s, goal, depth=3):
    """Expand prefixes once, left before right. Unknown paths cannot win."""
    layer = [((), s)]
    for _ in range(depth):
        layer = [(prefix+(a,), step(x, a) if x is not None else None)
                 for prefix, x in layer for a in (0, 1)]
    return next((word for word, x in layer if x == goal), (0,)*depth)


def imagined(step):
    """Generate one training example per predicted reachable start-goal."""
    for start in range(N):
        layer = [start]
        for _ in range(3):
            layer = [step(x, a) for x in layer for a in (0, 1)]
        for goal in sorted(set(layer)):
            yield start, goal, layer.index(goal)


def trial(seed, count):
    edges, order = world(seed)
    steps, paths = dataset(edges, order, count)
    memory = {(x, a): y for x, a, y in steps}
    lookup = lambda s, a: memory.get((s, a))
    model = fit(steps, 2, N, seed+1000)

    def guarded(s, a):
        return model(s, a) if (s, a) in memory else None

    direct = fit(paths, N, 8, seed+2000)
    synthetic = list(imagined(model))
    student = fit(synthetic, N, 8, seed+2000)
    # Privileged control knows every word acts as a permutation. If the
    # start or goal matches a demo but the other endpoint differs, exclude it.
    def filtered(s, g):
        forbidden = {i for x, y, i in paths if (s == x) != (g == y)}
        return WORDS[direct(s, g, forbidden)]

    # Evaluation only. No step below updates weights or memory.
    _, largest = dataset(edges, order, 3)
    exposed = {(s, g) for s, g, _ in largest}
    stats = Counter(worlds=1, practice_steps=len(steps), edges_seen=len(memory),
                    learned_edges=sum(model(s, a) == y for (s, a), y in memory.items()),
                    imagined_examples=len(synthetic))
    for s in range(N):
        for depth in (1, 2, 3):
            for word in product((0, 1), repeat=depth):
                y = s
                for a in word:
                    y = model(y, a)
                stats[f"depth_{depth}"] += y == walk(edges, s, word)
        for g in sorted({walk(edges, s, word) for word in WORDS}):
            plan = choose(model, s, g)
            actions = dict(direct=WORDS[direct(s, g)], filtered=filtered(s, g),
                           planner=plan, guarded=choose(guarded, s, g),
                           table=choose(lookup, s, g), student=WORDS[student(s, g)])
            for group in ("all", "seen_at_max" if (s, g) in exposed else "held_out"):
                stats[group] += 1
                valid = {w for w in WORDS if walk(edges, s, w) == g}
                stats[group+"_valid_words"] += len(valid)
                stats[group+"_reset_search_steps"] += 3*(WORDS.index(min(valid))+1)
                for policy, word in actions.items():
                    stats[group+"_"+policy] += word in valid
            stats["student_agrees"] += actions["student"] == plan
            # Unexpected reversal of the first command. Both policies have
            # the same planned move, changed outcome and two moves remaining.
            x = edges[s][1-plan[0]]
            revised = choose(model, x, g, 2)
            blind = walk(edges, x, plan[1:]) == g
            feedback = walk(edges, x, revised) == g
            stats["blind"] += blind
            stats["feedback"] += feedback
            stats["rescued"] += feedback and not blind
            stats["spoiled"] += blind and not feedback
            stats["reachable_after_slip"] += any(walk(edges, x, tail) == g
                                                  for tail in product((0, 1), repeat=2))
    return stats


def report():
    result = {}
    for count in (1, 3):
        total = Counter()
        for seed in range(16):
            total.update(trial(seed, count))
        result[str(count)] = dict(sorted(total.items()))
    return result


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
