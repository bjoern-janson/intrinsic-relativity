# 03 · From being seen to being sensitive

[Intrinsic Relativity](README.md) · [Research framework](FRAMEWORK.md)

**Minimum and exhaustive check.** A fixed rule can first display sensitivity after an insensitive start. The minimum depends on what counts as a lasting ability.

At conception the simulator sees the system. Leave later observation unspecified. What, if anything, can follow from the first observation alone?

We use **seeing** in the sense of witnessing, the proposed experiential aspect of interaction, as in [00](SOUP.md). The simulator's seeing is a premise. The system's seeing remains an open question. The measurable property below is **sensitivity** from [01](EYE.md).

## A read leaves no cause unless something carries it forward

Compare two descriptions differing only in whether the host looks. Suppose the complete initial state is identical, the rule stays fixed, and the same inputs arrive. At every update equal arguments give equal next states. Induction gives identical histories, regardless of how often the host looks.

This is conditional on a passive read. The comparison isolates the assumption, even if a world without the first observation is excluded by our premise. If looking changes a state, a law or a later input, the argument no longer applies. If being seen is required for existence itself, there may be no second running system to compare.

## What must we add?

With one unchanging configuration, the only possible successor is itself. Even with many possible states, if the initial state always returns to itself, the system stays there. No number of passive observations changes that.

Now allow a weaker interpretation of “zero abilities” at the start. The system cannot yet discriminate the two inputs, but it can undergo an unconditional change. This adds an order of updates, a state that can persist, and two possible probes. No external clock value, observer flag or rule change enters the transition table. The probe is a controlled difference in conditions. Its two values have no assigned experiential meaning.

At state s, compare two copies with the same past. Give one input 0 and the other input 1. Write the two possible next states as a row. A row is sensitive if its entries differ. There is no separate output channel.

**Question.** Can a fixed rule start insensitive, become sensitive, and then remain sensitive for every possible continuation?

## Smallest sustained example

| Current state | Next under 0 | Next under 1 | Sensitive here? |
|---|---|---|---|
| A, initial | B | B | No |
| B | B | C | Yes |
| C | B | C | Yes |

The first input makes no difference. Both trials reach B. The next input can make a difference, and neither choice ever returns the system to A. This is a fixed rule with a dormant ability. The first observation supplies no training signal.

**Why three states are necessary.** A sensitive state needs two distinct successors. To guarantee uninterrupted sensitivity, both must themselves be sensitive. Neither can be the insensitive starting state. The table attains that lower bound. With two states, a sensitive row must offer the starting state as one successor. A suitable input can always switch sensitivity off again.

The minimum concerns internal states under this specific guarantee. An external initialization switch, a changing rule or a separate output would change the accounting.

## Exhaustive check

With n named states, a fixed start at state 0 and two input values, there are n^(2n) tables. The counts give equal weight to labelled tables, without assigning probabilities to real systems.

| States | Tables | Sensitive at start | Never sensitive | Gains it, can lose it | Gains it and keeps it |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 1 | 0 | 0 |
| 2 | 16 | 8 | 6 | 2 | 0 |
| 3 | 729 | 486 | 123 | 112 | 8 |

Before the first sensitive row the trajectory is forced. A repeated state there means no onset. After onset, search all reachable states for any insensitive row. This settles unrestricted future time in a finite graph.

The eight sustained tables have two choices of initial successor and two ways to order B and C in each sensitive row, giving 2 × 2 × 2. In four tables the last two rows agree. In the other four they reverse each other. In those four a host reading only the resulting state cannot always recover the input without knowing the prior state. The same outcome can mean opposite things. All eight remain sensitive.

## What this leaves open

The first distinction in this model is between A and B, before any input is distinguished. We supplied that transition. If we withdraw even the ability to change unconditionally, nothing starts under these rules. The experiment gives no criterion for whether A, B or C experiences anything.

Run `python3 genesis.py` and `python3 -m unittest -v` from the repository root. [The census](genesis.py) uses reachability. [The independent check](test_genesis.py) tries all input strings of length 2(n−1) for each table. A shortest path to sensitivity and a shortest path back to insensitivity each use at most n−1 edges, so this horizon suffices.
