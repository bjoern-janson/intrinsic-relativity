"""Read the same machine through two different views of its history."""

# The two entries in a row are the next states under inputs 0 and 1.
RULE = {"A": ("B", "B"), "B": ("B", "C"), "C": ("C", "B")}


def possible_inputs(after, before=None):
    """The reader knows that the machine has already left A."""
    if after not in ("B", "C") or before not in (None, "B", "C"):
        raise ValueError("This example considers only transitions after onset.")
    starts = ("B", "C") if before is None else (before,)
    return {bit for start in starts for bit, end in enumerate(RULE[start])
            if end == after}


if __name__ == "__main__":
    print("Final B alone allows inputs", sorted(possible_inputs("B")))
    print("C then B allows inputs", sorted(possible_inputs("B", "C")))
