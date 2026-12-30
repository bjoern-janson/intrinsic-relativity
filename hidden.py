"""05. Construct indistinguishable delayed systems and recover by timed writes."""
from itertools import combinations


def system(n, pair, *, keep_background=False):
    """Cyclic order of coordinates with the requested pair first, then the rest."""
    if n < 4 or len(set(pair)) != 2 or not set(pair) <= set(range(n)):
        raise ValueError("need n >= 4 and two different valid coordinates")
    full = (1 << n) - 1
    order = list(pair) + [i for i in range(n) if i not in pair]
    table = [full] * (1 << n)
    if keep_background:
        # Keep every state outside the baseline, probe shells and their images.
        for x in range(1, full):
            if x.bit_count() not in (1, n-2, n-1):
                table[x] = x
    for i in range(n):
        mask = (1 << i) | (1 << ((i+1) % n))
        table[1 << i] = full ^ mask
    for j, i in enumerate(order):
        second = order[0] if j == 1 else i
        mask = (1 << second) | (1 << order[(j+1) % n])
        table[full ^ (1 << i)] = full ^ mask
    return tuple(table)


def device(table):
    """A two-tick black box. The only intermediate action is set-one."""
    def query(start, set_high):
        return table[table[start] | (1 << set_high)]
    return query


def recover(n, query):
    """Recover one-step response masks at the all-ones baseline without reading t=1."""
    full = (1 << n) - 1
    return tuple(sum(1 << j for j in range(n)
                     if query(full ^ (1 << i), j) != full)
                 for i in range(n))


if __name__ == "__main__":
    from boundary import components
    for pair in combinations(range(4), 2):
        f = system(4, pair)
        print(pair, 'two-tick outputs', set(f[f[x]] for x in range(16)),
              'recovered subsets (bit masks)', components(recover(4, device(f))))
