"""Step 01. One controlled input, one response, no previous state."""
from itertools import product


def probe(respond):
    """Run two separate trials under the same deterministic rule."""
    return respond(0), respond(1)


def sensitive(pair):
    low, high = pair
    return low != high


def census():
    """Each tuple lists the response to 0 followed by the response to 1."""
    for rule in product((0, 1), repeat=2):
        pair = probe(rule.__getitem__)
        yield pair, sensitive(pair)


if __name__ == "__main__":
    print("r(0)  r(1)  sensitive")
    for (low, high), result in census():
        print(f"{low:4}  {high:4}  {'yes' if result else 'no'}")
