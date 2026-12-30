# 07 · What can I change?

[Study 06](FRAMES.md) supplied a physical notion of flipping one part. Remove
that map. Give a learner two buttons and a different opaque token for each
whole state. Can it discover a boundary through its choices?

**Yes for controllable differences. Even perfect control experiments through
those buttons can miss whether two parts feed back into one another.**

## A clock the learner never sees

Imagine arriving at a station at noon or midnight. You can visit both times
by waiting. Can you choose between them while keeping the travel time fixed?

For state x let E₀(x) = {x}. Replace each state in Eₜ by both of its successors
and take their union to obtain Eₜ₊₁. Two outcomes in the same set differ
through choices made over the same elapsed time. Join all such pairs from
all visited starts and take the equivalence closure. This is the finest
partition whose block at a given horizon is independent of the action word
for each fixed start. Every admissible partition must join each pair and
hence every chain of pairs. Closure can merge outcomes never jointly offered.

The learner explores in a single walk. It follows known edges to the nearest
untried action until none remain. Finite reversible moves guarantee a return
path because each inverse is a positive power of its move. Every exploration
round adds an edge. Once both moves are known everywhere reached, the
learner computes endpoint sets up to their first repetition. The set update
is deterministic, so this covers every horizon.

No reset, state count, bit layout, distinguished idle button or rule is
given. We supply stable recognition of whole states, two repeatable choices,
ticks, memory and deterministic reversible dynamics. The learner is an
external algorithm. We already gave it a way to distinguish choosing from
observing. It does not derive that distinction from scratch.

## Hidden simulator and result

A three-bit ring rotates one place per tick. One button additionally toggles
a fixed subset of ring positions after rotation. An independent clock bit
always toggles. The simulator scrambles all 16 names. The table starts at
ring 001 with clock zero. Each row describes a separate world.

| Positions toggled | States visited | Choices of endpoint at ticks 0, 1, 2, 3 | Blocks |
|---|---:|---|---|
| None | 6 | 1, 1, 1, 1 | Six of size 1 |
| One | 16 | 1, 2, 4, 8 | Two of size 8 |
| Two | 8 | 1, 2, 4, 4 | Two of size 4 |
| Three | 12 | 1, 2, 2, 2 | Six of size 2 |

With one position toggled, the two recovered blocks coincide exactly with
the clock phases up to exchange. The learner cannot give those phases a
unique physical interpretation. With all three toggled, every ring position
responds immediately, yet only one bit of variation is available. The
number of places affected can rise while independent choice falls.

**Proof.** Write R for rotation and m for the mask. After t ticks the ring
is Rᵗx XOR a sum of the last t rotated masks, each included or omitted
independently. The clock is fixed by t and its initial value. From tick
three onward the possible differences span m, Rm and R²m over GF(2).
Their ranks by mask weight are 0, 3, 2 and 1. Singletons rotate through a
basis, pairs span even parity, and the full mask stays fixed. At each clock
phase, every reached coset occurs in full since six more idle ticks restore
the baseline. These cosets give exactly the blocks. Renaming states transports
the partition and swapping the buttons preserves it.

## Two ways a mirror can fool us

**Replay.** Always pressing the idle button gives the same six-state history
in the first two worlds. Trying the other button once separates them.

**Common drive.** Now take two rings A and B. Let g be one ring's update
under the selected button. Both rings receive the same command.

| Wiring | Next A | Next B |
|---|---|---|
| Parallel | g(A) | g(B) |
| Crossed | g(B) | g(A) |

Start with A = B. The two updates agree there and preserve equality. By
induction every possible action sequence gives identical observations,
even with full access to both rings. This includes adaptive policies by
coupling their random choices. Yet a change confined to A stays in A in
the parallel world and travels to B and back in the crossed world.
A preparation with A unequal to B separates them in one tick because
g is injective. That preparation is unavailable through the shared buttons.

This is the limit of the mirror analogy. Even if I can change both reflections
at will, I may have no experiment that tells me whether either reflects the
other. A causal boundary requires specifying which differences can be made
independently. No inference about subjective unity follows.

## Reproduce

Run `python3 mirror.py` and `python3 -m unittest -v`. The [tests](test_mirror.py)
compare learned blocks to a separate rotated-mask calculation across 256
mask, start and button-order combinations, check overlapping endpoint sets,
and verify both mirror controls including every twin state and action.
This is a finite controllability example. No neural recordings were used.
