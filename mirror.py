"""07. Learn which differences choices can make at equal elapsed time."""
from collections import deque
from random import Random


def explore(start, step):
    """Walk to the nearest untried action. The world supplies no reset."""
    here = start
    edges = {here: {}}
    while True:
        queue = deque([(here, ())])
        seen = {here}
        while queue:
            node, path = queue.popleft()
            if len(edges[node]) < 2:
                action = next(a for a in (0, 1) if a not in edges[node])
                break
            for a, dest in edges[node].items():
                if dest not in seen:
                    seen.add(dest)
                    queue.append((dest, path + (a,)))
        else:
            if len(seen) != len(edges):
                raise ValueError("lost access to an earlier state")
            return edges
        for a in path:
            dest = step(a)
            if dest != edges[here][a]:
                raise ValueError("inconsistent observation")
            here = dest
        dest = step(action)
        edges[here][action] = dest
        edges.setdefault(dest, {})
        here = dest


def horizons(edges, start):
    """Exact endpoint sets until the first repeated set, with cycle index."""
    visited = {}
    current = frozenset([start])
    while current not in visited:
        visited[current] = len(visited)
        current = frozenset(y for x in current for y in edges[x].values())
    return tuple(visited), visited[current]


def boundary(edges):
    """Join pairs achievable from a common start in the same time."""
    blocks = {x: frozenset([x]) for x in edges}
    for start in edges:
        for endpoints in horizons(edges, start)[0]:
            group = frozenset().union(*(blocks[x] for x in endpoints))
            for x in group:
                blocks[x] = group
    return frozenset(blocks.values())


# The simulator alone knows the encoding. Low bits rotate and the high bit ticks.
def advance(x, mask, action):
    ring = ((x & 3) << 1) | ((x >> 2) & 1)
    return ((x & 8) ^ 8) | (ring ^ (mask if action else 0))


def trial(mask, start=1, swap=False, seed=7):
    labels = list(range(16))
    Random(seed).shuffle(labels)
    x = start

    def step(action):
        nonlocal x
        x = advance(x, mask, action ^ swap)
        return labels[x]

    edges = explore(labels[start], step)
    return edges, labels


if __name__ == "__main__":
    print("mask  visited  endpoint counts from tick 0  cycle begins  block sizes")
    for mask in range(8):
        graph, names = trial(mask)
        sets, index = horizons(graph, names[1])
        print(f"{mask:03b}   {len(graph):>4}     {str(list(map(len, sets))):27}"
              f"{index:>5}         {sorted(map(len, boundary(graph)))}")


def twins(state, action, crossed):
    """Two rings, with a shared command. Crossing swaps the two sources."""
    a, b = state
    left, right = (b, a) if crossed else (a, b)
    return advance(left, 1, action) & 7, advance(right, 1, action) & 7
