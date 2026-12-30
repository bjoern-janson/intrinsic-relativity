# 08 · Theseus

[Evidence, limits and prior work](EVIDENCE.md)

**Can one history have two equally continuous successors?** In this model,
yes under several precise tests. An exact symmetry prevents any deterministic
rule that respects physical renaming from picking just one of them.

There is a catch. While the machine is dividing, even the answer to
“did feedback continue?” depends on what we are allowed to disturb.

## The machine

Two binary roles exchange their values each tick. An external bit u can
invert the value arriving at the first role. Thus (A,B) goes to (B XOR u,A).
With no input, 01 and 10 alternate forever. Two sites are the minimum for
reciprocal influence between distinct binary sites. This tiny machine has
no learned memories. The two initial bits are the entire history to recover.

A role is a position in this rule. A lowercase letter below names a persistent
physical site. For example, xb means new site x takes the first role and
old site b keeps the second. A replacement receives the incoming computed
value directly. Its former occupant stops participating. Every world starts
with ab at ticks 0 and 1.

| World | Tick 2 | Tick 3 | Ticks 4–6 |
|---|---|---|---|
| A · Control | ab | ab | ab |
| B · Gradual | xb | xy | xy |
| C · All at once | ab | xy | xy |
| D · Stop and restore | UV | xy | xy |
| E · Copy | ab | ab + xy | ab + xy |
| F · Replay | xy | xy | xy |
| G · Symmetric split | ay + az | ay + az | xy + wz |

D saves the tick-1 values in an inactive archive UV and restores them
unchanged at tick 3. It misses two updates. Information still travels through
storage. F plays a tape precomputed from the initial state and scheduled
inputs. The tape cannot see later surprises. In E the original continues
and the new pair gets the same update. In G there is only one a. At tick 2
it feeds two new copies y,z. At tick 3 their values must be combined into
one update to a. At tick 4 each pair updates separately and the last
original site retires. From then on neither successor can affect the other.

## What survived?

For each world use all four initial states and both possible pulses at
ticks 1 and 5, with other inputs zero. These 16 histories give the same
displayed values wherever the machine is active. The archive gap itself
is visible if an observer sees downtime. Each final pair distinguishes
all four initial states given the inputs, including the tape.

| Final pair | Original sites | Overlap every step | Early flips /32 | Local feedback /16 | Joint feedback /16 | Late flips /32 |
|---|---:|:---:|---:|---:|---:|---:|
| A | 2 | Yes | 32 | 16 | 16 | 32 |
| B | 0 | Yes | 32 | 16 | 16 | 32 |
| C | 0 | No | 32 | 16 | 16 | 32 |
| D | 0 | No | 32 | 0 | 0 | 32 |
| E original | 2 | Yes | 32 | 16 | 16 | 32 |
| E copy | 0 | No | 32 | 16 | 16 | 32 |
| F | 0 | No | 0 | 0 | 0 | 0 |
| G either, AND or OR | 0 | Yes | 32 | 8 | 16 | 32 |

- **Overlap** asks whether every consecutive pair on the indicated path
  shares a site. This relation need not carry through to the endpoints.
- **Early** flips one site at tick 1 after the tape was fixed. Count changes
  in that successor's final pair. This measures a causal path, including
  paths through storage. It does not require continuous operation.
- **Local feedback** requires both single-site flips at every tested tick
  (1 through 5) to affect the opposite role at the next tick on that path.
  These are separate trials. The score counts histories passing every trial.
- **Joint feedback** flips every current occupant of the chosen role together.
  A shared site is flipped once. All other scoring stays the same.
- **Late** flips one site of the final pair at tick 5 and checks the opposite
  role at tick 6. This tests response after the handoff.

**Stress test.** Sweep all 64 six-tick input strings and four initial states.
Every active schedule and the prepared replay match the control endpoint
256/256 times. D matches 64/256. Two missed swaps cancel, but each missed
pulse affects a different final bit. Only two zero pulses hide the pause.
A replay prepared separately for each input string has advance knowledge.
The early and late flips are withheld from it.

## Why the split costs local feedback

Exhaust all 16 deterministic binary rules m for merging y and z. Preserving
the undisturbed machine requires m(0,0)=0 and m(1,1)=1. Four rules remain.
The two projections always listen to one side. They give that side 16/16
local feedback and the other 0/16. Exchange symmetry leaves AND and OR.

At agreement, changing one copy produces a disagreement. A symmetric rule
gives the same answer c to either disagreement. That answer must equal
one of the two agreement values. So a lone flip is invisible at one
agreement value and decisive at the other. The balanced sweep visits each
equally. Flipping both copies always changes the result.

This is an obstruction for a **deterministic, memoryless, symmetric binary
merge**. It does not apply to every branching architecture. The choice of
which physical sites count as one role changes the measurement, as in
[Study 07](MIRROR.md). Joint probes assume the role grouping is supplied.

## Why there is no unique symmetric heir

Exchange y with z and x with w everywhere in G. The initial machine and
shared site a stay fixed. For AND and OR every update commutes with the
exchange, including on states where the copies disagree. The unperturbed
history is invariant and the two final pairs exchange places.

Let S select a single final pair from the complete history H and wiring.
Respecting renaming requires S(pH) = pS(H). For this exchange pH = H, so
S(H) must be fixed by p. Neither final pair is fixed. This is impossible.

A rule can return both, neither, or an equal lottery. A physical asymmetry
can also break the tie. E has one already because only one pair retains
the original sites. A label such as “first in the array” adds a convention.

The argument rules out a unique invariant selection under these assumptions.
Classical identity is transitive, so two distinct successors cannot both be
numerically identical to the predecessor. What branches here is causal
descent. Nothing in the model decides whether a perspective survives,
divides or was ever present.

## Reproduce

Run `python3 theseus.py` for the [results](theseus.json) and
`python3 -m unittest -v` for the full suite. The [tests](test_theseus.py)
check the [simulator](theseus.py) against alternating pulse parity, enumerate
the merger rules, check exchange symmetry on every local input, and intervene
after separation. The census covers these schedules and this rule family.
No claim of priority or inference about human consciousness is intended.
