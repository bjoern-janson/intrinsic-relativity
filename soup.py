"""00. Count descriptions of one stipulated occurrence, without a clock."""
from itertools import product


def readings(*, same_fact=False, exhaustive=False, requires_change=False):
    """Neither flag below switches seeing off. They classify one given see."""
    for is_property, is_activity in product((False, True), repeat=2):
        if same_fact and is_property != is_activity:
            continue
        if exhaustive and not (is_property or is_activity):
            continue
        if requires_change and is_activity:
            # There is no pair of distinct states in a singleton.
            continue
        yield is_property, is_activity


def as_relation(properties):
    return {(x, x) for x in properties}


def as_property(relation):
    return {x for x, y in relation if x == y}


if __name__ == "__main__":
    names = {(False, False): "neither", (False, True): "does only",
             (True, False): "is only", (True, True): "both"}
    for label, assumptions in [
        ("No link assumed", {}),
        ("At least one description must apply", dict(exhaustive=True)),
        ("Same fact in two forms", dict(same_fact=True, exhaustive=True)),
        ("Activity requires distinct states", dict(requires_change=True)),
    ]:
        print(label, "->", ", ".join(names[r] for r in readings(**assumptions)))
