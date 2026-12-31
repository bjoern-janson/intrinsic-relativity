"""A post-census stress test, scored exactly on a common 168-state world."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import log2

# The target is a mismatch bit. Action 1 toggles a lamp. Each instrument
# returns the public mode and one bit. Both share the same hidden noise seed.
WORLD = tuple(product(range(7), range(12), (0, 1)))
FLIPS = {'steady': [3]*4+[4]*3, 'intermittent': [0]+[6]*6}


def evaluate(flips, penalty=4):
    def read(m, u, y):
        return m, y ^ int(u < flips[m])
    counts = Counter((read(*w), w[2]) for w in WORLD)
    likelihood = F(1)
    successes = 0
    score = 0
    for w in WORLD:
        key, y = read(*w), w[2]
        p = F(counts[key, 1], counts[key, 1]+counts[key, 0])
        likelihood *= (p if y else 1-p)
        hit = (p > F(1,2)) == y
        successes += int(hit)
        # Abstain for zero if acting has negative expected payoff.
        if max(p,1-p) >= F(penalty)/(1+penalty):
            score += 1 if hit else -penalty
    return likelihood, F(successes,len(WORLD)), F(score,len(WORLD))


def sharp_gap():
    # Binary calibrated forecasts, optimal forced choice, equal average log loss.
    p = 1/5
    h = -p*log2(p)-(1-p)*log2(1-p)
    return h, h/2-p


if __name__ == '__main__':
    for name, flips in FLIPS.items():
        likelihood, accuracy, reward = evaluate(flips)
        print(name, 'likelihood', likelihood, 'accuracy', accuracy, 'net reward', reward)
        print('bits', -log2(likelihood)/len(WORLD), 'perplexity', 2**(6/7))
    print('extremal entropy and gap', sharp_gap())
