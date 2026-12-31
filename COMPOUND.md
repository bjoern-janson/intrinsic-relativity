# 25 · The compounding value of understanding

Four bits of knowledge. Eight lamps. You get to choose which relationships
to learn before finding out what you will need to control.

**Linking five lamps wins on pairs. Making four separate pairs wins on
larger groups. Across all nonempty even subsets the two tie exactly until
we change what the reader can keep track of.** The way observations are
organized matters through the task distribution and the hardware.

[Design before scoring](COMPOUND_PLAN.md) · [Code](compound.py) · [Exact fractions](compound.json) · [Checks](test_compound.py)

## What the agent gets to choose

Eight independent fair bits sit on a ring. A comparison reports whether
two lamps differ. Each strategy picks four independent comparisons before
it sees their answers or the target. A comparison inside an existing
connected component is redundant, since XOR along a path gives its answer.
The permitted graphs are forests with four components. Every record leaves
16 possible worlds, one free orientation per component.

We enumerate all 1,701 distinct labeled partitions, scoring equivalent
trees once. For each policy we average uniformly over all maximizing
partitions. Equal weighting of trees would give different tie weights.
The strategies are supplied optimization criteria. No learner is trained.

| Strategy | Optimize before seeing the target | Tied partitions |
|---|---|---:|
| Information | Independent bits learned | 1,701 |
| Prediction | Predictable adjacent pair differences on the ring | 70 |
| Immediate control | Opposite pairs that can be made equal for sure | 1 |
| Composition | Number of predictable pairs anywhere | 56 |
| Next comparison | Largest increase in predictable pairs from one further comparison | 280 |
| Monitor construction | Number of disjoint predictable pairs | 105 |

Merging groups of sizes a and b exposes ab new pair answers for one bit.
The next-comparison policy seeks this downstream gain. Every allowed
fifth comparison carries exactly one new bit. In a separate run every
policy gets that fifth comparison and joins its two largest groups
before installing monitors. Maximizing the next gain starts at 6 pairs
and adds 9. Composition starts at 10 and adds 5. Both reach 15.

## What gets tested

After learning, exactly zero, one or two distinct uniformly chosen lamps
flip, independently of the starting state. The count is known. A monitor
can recheck a pair whose original parity was known, reporting whether it
changed. Install as many disjoint monitors as possible within each group
before the change. All readers have four sockets. An individual lamp
can serve at most one monitor in the main experiment. Without monitors
the reader gets no update.

Only now reveal a uniformly drawn nonempty even subset of lamps. The
agent must make its parity even with at most one flip. Predicting current
parity and flipping any selected lamp if guessed odd is optimal. The
task family is supplied by the experimenter. A drawn pair can coincide
with a practiced pair. We also evaluate only groups of four or more,
which were never directly measured.

Site names can be permuted without affecting the transfer scores because
both disturbances and targets are uniform within size. We evaluate one
representative of each component-size pattern. Pairing choices within
a component are equivalent under these permutations. Weights over
patterns come from labeled partitions, including the ring criteria.

## Results

Uniform even targets weight sizes 2, 4, 6, 8 by 28, 70, 28, 1 respectively.
All figures are optimal success percentages, with chance at 50%.

| Strategy | Static pairs | Static all even | One change, no monitors | One change, monitors | Two changes, monitors |
|---|---:|---:|---:|---:|---:|
| Information | 60.29 | 55.91 | 51.55 | 54.14 | 53.11 |
| Prediction | 61.43 | 55.91 | 51.56 | 54.02 | 52.90 |
| Immediate control | 57.14 | 55.91 | 51.97 | 55.91 | 55.91 |
| Composition | 67.86 | 55.91 | 51.97 | 53.54 | 51.86 |
| Next comparison | 60.71 | 55.91 | 51.18 | 52.76 | 51.86 |
| Monitor construction | 57.14 | 55.91 | 51.97 | 55.91 | 55.91 |

Immediate control and monitor construction both yield four disjoint
pairs. Their agreement follows from the menu and the symmetric test.

### Why the static tie is exact

A subset parity is known exactly when it selects an even number of sites
in every component. Otherwise reversing one component changes the answer
without changing any measurement. A block of size s has 2^(s−1) even
subsets. Multiplying across blocks gives 2^4 choices, including the
empty set. Every reader knows exactly 15 of 127 answers and guesses the
other 112, scoring 71/127. Any odd-sized question stays at chance.

More generally, r independent pair comparisons on n fair lamps give

    success = 1/2 + (2^r − 1) / (2 (2^(n−1) − 1))

under uniform nonempty even queries with no changes. The fifth bit
raises the score to 79/127 for every policy. It adds 16 known answers,
twice the gain from the fourth bit. This is a count of inferable
parities, with no free increase in independent information.

### Why the ranking changes

Unknown initial parities remain fair because change signals depend only
on the disturbance. For a known initial parity, group all allowed changes
by observed monitor signal. In each group, choose the more frequent
parity change. The independent test reconstructs the same scores directly
from the 256 original worlds, their readings and all disturbances.

Under one change, the four pairs keep every original answer accessible.
The five-lamp cluster can track two disjoint pairs, leaving one member
uncovered. The primary comparison favors monitor construction by
3/127, about 2.36 percentage points. Neither strategy has an advantage
over the other on this aggregate without monitors.

| One change with disjoint monitors | Composition | Monitor construction |
|---|---:|---:|
| Random pair | 17/28 | 16/28 |
| Random even subset of size at least four | 51/99 | 55/99 |

If a pair is requested with probability p and otherwise a uniformly random
larger even subset is requested, composition wins when
p/28 > (1−p)4/99, or **p > 112/211**. This boundary is derived after
scoring. It depends on the specified menu.

### Follow-up controls on construction

With exactly two disjoint monitors each, the distributed score falls
to 69/127, still above 68/127 for composition. Allow four monitors to
share endpoints and both reach 71/127. A spanning tree can then refresh
all original relationships. The overall advantage depends on the wiring
constraint. Pair-specific advantages can remain.

This extends [The force of understanding](FORCE.md) by varying which
knowledge an agent acquires. The monitor hardware, allowed plans, costs
and goals are supplied. No strategy learns how to build a new kind of
sensor. The task measures neither subjective experience nor general
intelligence.

## Follow-ups

[Study 26](POTENTIAL.md) keeps the lamps static and asks what can be
reconstructed by varying the measurement budget. It requires the selected
lamps to agree, a different goal from controlling one parity on a larger set.
[Study 27](PERPLEXITY.md) uses the pair task to compare prediction with
action, then changes the observation channel.

## Replay

Python 3.10+ and the standard library, from the repository root.

```sh
python3 compound.py > /tmp/compound-replay.json
cmp compound.json /tmp/compound-replay.json
python3 -m unittest test_compound
```

In the results, shape 5111 means a group of five plus three singletons.
Meters 0 disables updates and 1 enables the full disjoint set. The
follow-up keys two and shared denote the two construction controls.
