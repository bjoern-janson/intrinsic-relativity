# 23 · The moving question

[Run the interactive example locally](moving.html) · [Census](moving.json) · [Study index](README.md)

Two instruments give the same answer to every question after decoding.
Can the choice of display still determine whether the reader learns the
whole table? **Yes, if the display also influences the next question.**
Inverting the science display exchanges all 32 successes with all 32
failures. Decoding before both updates restores every original trajectory.

## Try two histories

Set the hidden table to 000. Read histories from oldest to newest.
Both observers begin with two ones and one zero, so both favor B.

| History | After receiving key 0 | Probes until the choice state repeats | Entries known |
|---|---|---|---|
| 011 | 110 | B, A, A | 000 |
| 101 | 010 | A, A | 00? |

The first B returns 0. The register becomes 100, shifting the majority to
A. The second reader never tries B. Its observations fit both 000 and 001.
The difference comes from the order of earlier inputs.

## What changes during the experiment?

Each world fixes three bits (K, A, B). The calibration pulse reveals K.
A matching dial enables probes 0 and 1, returning A and B respectively.
A wrong dial yields no science answers. Calibration and the dial rule
are supplied. The reader copies K to its dial unless the control fixes it.

The knowledge record stores decoded entries permanently. The preference
register drops its oldest bit on every pulse and appends the incoming
signal. The majority selects the next probe. Each reader starts with a
supplied three-bit history independent of the table. All eight histories
cross all eight worlds with equal weight. Recovery means only one table
fits the record. An unseen answer always leaves two possibilities.

| Policy | One possible table | Two | Four |
|---|---:|---:|---:|
| Frozen pre-calibration favorite | 0 | 64 | 0 |
| Update after each signal | 32 | 32 | 0 |
| Prefer an unseen probe over a repeat | 64 | 0 | 0 |
| Invert science display, decode for record only | 32 | 32 | 0 |
| Invert science display, decode for both | 32 | 32 | 0 |
| Fix dial at zero | 16 | 16 | 32 |

The last control still records K. A failed calibration leaves four tables.
The exploration control consults the record when choosing probes. The
other policies ignore it. We stop when the state determining subsequent
choices repeats in a fixed world. Future repeats cannot reveal a new entry.

## Proof for every positive odd register length

Let J be the first probe after calibration and X its answer. If X equals J,
appending J while deleting any one bit preserves the majority. The reader
keeps choosing J forever. If X differs from J, each repeat appends the
opposite bit. Within at most (n+1)/2 such appends the majority flips,
so the next probe supplies the missing entry. Thus full recovery occurs
exactly when X differs from J.

Under independent fair answers, X is fair conditional on J. This gives
one half at every odd length. More generally the fraction is the
probability of disagreement with the first choice. A world distribution
with A=0 and B=1 always traps the ordinary reader.

The raw inverted signal changes X to 1−X in the update, leaving J fixed.
Exactly one of the paired policies recovers both answers in **each**
case, even with biased worlds. The equal totals depend on the distribution.
When the register also decodes, induction gives identical registers, choices
and records at every step. Only the displayed symbols differ.

## Reproduce

Run these commands from the repository root with Python 3.10+.

```sh
python3 moving.py
python3 -m unittest -v test_moving
```

The [tests](test_moving.py) compare the [cycle simulation](moving.py)
with an integer shift register run for a fixed horizon at lengths 1, 3,
5, 7 and 9. Open moving.html offline to change the world or export a
policy’s 64 trajectories. Its JavaScript implementation runs its own checks.

[Study 15](PASSAGE.md) asks what an encounter leaves behind. Here that
trace selects the next encounter. [Study 22](BLIND.md) asks whether a
pattern survives copying. Here the record decodes perfectly on every
probe made, yet the set of probes can change.

The hypotheses, update rule, instrument and questions were supplied.
Recovery concerns this response table alone. The observer never invents
a new question or measures subjective experience. See the [open questions](FRAMEWORK.md#when-the-reader-selects-the-next-probe).
