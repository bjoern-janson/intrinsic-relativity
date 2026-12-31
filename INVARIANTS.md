# What survives a change of display?

[Study 06](FRAMES.md) · [Code](invariants.py) · [Checks](test_invariants.py)

A passive change of coordinates translates dynamics, observations and
available interventions together. An alternative device can share the
same visible dynamics while assigning different physical meanings to the
buttons. These are different comparisons.

A numerical verdict about a specified structure should be invariant under
isomorphisms of that structure. A verdict naming parts should be
equivariant, meaning its names move with the relabeling. A reader can
recover a verdict only if it also agrees across all structures compatible
with its record. Removing access can merge distinct isomorphism classes.
That is an additional loss of information. Calling both operations a
change of gauge would obscure it.

## A complete invariant for reversible tables

Fix n and allow any bijective display preserving Hamming weight and
fixing every singleton preparation individually. For a state x use its
weight as color, except that each singleton has its own private color.
Write these colors around each directed cycle of the update permutation.
Keep the multiset of circular words, including multiplicity. Identify
rotations within a word. Keep the direction.

**Claim.** Two reversible tables are conjugate by an allowed display
exactly when these multisets agree.

A conjugacy takes a cycle to a cycle, preserves successor order and
respects colors. Conversely, pair cycles with equal circular words and
choose a matching rotation for each pair. Mapping corresponding positions
gives a bijection on all states. It preserves colors, so it fixes the
singletons and preserves weight. It intertwines successors on each cycle,
hence everywhere. This proof assumes reversibility. For a general map,
trees feeding into cycles can also carry information.

For example, swapping 000 with 001 versus swapping 000 with 010 yields
the same cycle lengths and weight sequences. The singleton names separate
the two. On three bits the 40,320 reversible rules yield **7,560 classes**.
The tests compare every class to direct enumeration of the six permitted
displays. A second count uses orbit counting. The identity fixes 8!
tables. Each of three transpositions commutes with 2 × 6! tables and
each of two three-cycles with 3 × 5!, since a commuting permutation
rotates the moved cycle and freely permutes the rest. Divide the sum by six.

## What the family hides

In Study 06 every physical rule is conjugate to complement by an allowed
display. There is exactly one class at each fixed n. No invariant of this
table under this group can distinguish **any** two of its physical channel
partitions. The cycles of the state update and the cycles of the one-step
channel response are different objects.

With the complete named flip operators and zero supplied, any isomorphism
fixing zero and commuting with each flip fixes all states. Every state is
reachable by a sequence of named flips. Here the channel partition is
recoverable. The difference is which structure we supply.

## Between those extremes

Calibrate k different physical flips at the upper baseline in Study 06.
Each answer fixes one arrow of the hidden channel permutation. The known
arrows form closed cycles and disjoint directed paths, counting an
isolated vertex as a path. There are exactly n−k paths because each path
has one more vertex than edge and cycles have equally many.

**Complete set of compatible partitions.** Keep every closed cycle as
one block. Group the paths arbitrarily, keeping each path intact.
Every grouping occurs. In each group put the paths in any cyclic order
and connect each end to the next start. Conversely a permutation
completion must join ends to starts, so it cannot split a path or enter
a closed cycle. Thus the number of compatible partitions is exactly the
Bell number B(n−k), including B(0) = 1. This counts partitions, not
permutations. The latter number is (n−k)!.

For example, learning A → B and B → A on four channels fixes AB as a
whole block. C and D can be separate or together. Learning A → B and
B → C instead certifies that ABC belong together, with D either inside
or outside. Equally many partitions remain, but the certified facts differ.

This gives a positive answer before full calibration. The tests group
all permutations and subsets of known arrows through n = 6 and compare
the predictions to their actual partitions. The proof covers every n ≥ 3.

Run `python3 invariants.py` and `python3 -m unittest -v test_invariants`.
These are elementary applications of cycle decomposition and permutation
completion. The channel criterion is specified in advance. No proof here
assigns an experiential subject to a block.
