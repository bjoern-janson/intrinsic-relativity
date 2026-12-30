# 02 · Can a host tell whether there is a base?

[Intrinsic Relativity](README.md) · [Research framework](FRAMEWORK.md)

**Conditional proof and finite checks.** Here we relax the project’s base-reality assumption to ask whether a local record could establish it independently.

Suppose a simulator can inspect its world and the world it simulates. Grant it even more access. Let it inspect a finite stretch of the host chain in either direction, including the exact rules linking those levels. What would let it tell whether the chain ends?

## First, without bits

Imagine inspecting three distinct levels. The first is hosted by the second and the second by the third. We have no report about what hosts the third.

- The third could be a base.
- The chain could continue forever through distinct hosts.
- The first could host the third.

All three accounts preserve both links. This works for any finite path. A name for the last level on our page gives us no evidence that it is the last level in reality.

We assumed one immediate host per non-base level and allowed cycles. An inspection can recognize a repeated level. It can also report a confirmed end. **An unfinished inspection is different from a confirmed end.** The argument concerns only unfinished paths through distinct levels. We assume no resource bound, global map or law telling us how far the chain may extend. A base here is an unhosted ancestor of this path, without any claim about other paths.

## What if we know exactly how each host affects the next level?

Reuse [01](EYE.md). Let x_i be one binary quantity at level i. Index 0 is our starting level. The next index is its host. For each inspected link we know a rule

$$
x_i=f_i(x_{i+1}).
$$

Each rule is constant low, copy, invert or constant high. These are simultaneous constraints. The indices mark depth, never clock ticks. The bit is a probe of dependence. Neither value denotes seeing or its absence.

Take the record **0, 1, 0** with two inversion links. A base supplying 0, an infinite alternating chain, and a loop closed by one copy link all fit. The loop's final copy rule is outside the inspected record.

### Every valid open record admits all three completions

Write the record as x_0 through x_n, with all n links known and no information above x_n.

1. Declare x_n a base. If the boundary must itself be simulated, add a copy link and a base with the same value.
2. Extend forever with copy links and the same value on distinct new levels.
3. Add a link from level 0 as host of level n. Copy if the two endpoint values agree and invert otherwise.

The construction even works when every inspected and added rule must be sensitive. It relies on freedom to choose the uninspected rules. It establishes consistency of descriptions. It gives no mechanism for an infinite hierarchy or cycle to run.

### A closed record can reject a hypothesis

If we know the chain loops, its rules have to agree around the loop. A level that inverts its own bit would require a bit unequal to itself. Two levels that invert each other admit two assignments, 01 and 10. An infinite chain of inversions is consistent with either alternating phase. No outermost bit is needed to *describe* either assignment. The equations alone do not pick one.

For n positive links, composition gives one of the original four rules. Any constant link forces the inner bit, and closing the chain then gives one assignment. Among the remaining 2^n strings of copy and invert, exactly half have even inversion parity. An even number gives two assignments on closure, an odd number gives none. We count with level 0 distinguished. Each allowed boundary bit fixes all intervening values.

| Links | Forced inner bit, one closed assignment | Free inner bit, two closed assignments | Free inner bit, no closed assignment |
|---:|---:|---:|---:|
| 1 | 2 | 1 | 1 |
| 2 | 12 | 2 | 2 |
| 3 | 56 | 4 | 4 |
| 4 | 240 | 8 | 8 |
| 5 | 992 | 16 | 16 |
| 6 | 4,032 | 32 | 32 |

The table counts ordered strings of rules. It gives no probabilities for actual universes. A constant link can screen off the influence of everything beyond it on this bit while still having a host. Losing evidence of dependence is different from finding its end.

## What can a host infer?

Being observed by a simulator, being computed by it and having a value depend on it are three separate claims. Here we modeled only the last. A simulator can invert a bit without being assumed to experience anything. The existence of a first observer remains a separate question.

## Reproduce

Run `python3 hosts.py` and `python3 -m unittest -v` from the repository root. [The program](hosts.py) propagates two candidate boundary values. [The checks](test_hosts.py) independently enumerate assignments for all 5,460 ordered rule strings of lengths one through six and check finite extensions. The infinite case rests on the explicit construction above.
