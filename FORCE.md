# 24 · The force of understanding

How much more often can an agent bring about a requested physical state
when it understands what it sees? In this toy world, knowledge changes
which action the agent selects. Every agent has the same actuators.

With four bit flips, **163 of 256 goals are physically reachable** from
any source. A reader with the full display and the right model achieves
all 163. A reader with the same display and an unknown rule achieves
an average of 34. More flips cannot improve that second number here.

[Local plan](FORCE_PLAN.md) · [Code](force.py) · [Exact counts](force.json) · [Tests](test_force.py)

## An eight-site control problem

A source byte x is encoded into display y by one of the eight invertible
ring rules in [The blind copy](BLIND.md). The device then restores x.
A reader sees some sites of y and a goal g. Before restoration it must
commit to a mask of at most b flips to apply to x. It sees no intermediate
results. Success requires hitting g exactly. Sources, goals and rules
are independently uniform. Each budget covers 8 × 256 × 256 = 524,288
cases. No sampling or training is involved.

For any record, group possible sources by how many compatible worlds
produce them. A flip mask a succeeds exactly for x = g XOR a. Select
the most frequent source within b bits of g. This maximizes success,
including ties. The code counts goals by taking unions of reachable sets
in descending order of frequency. A second implementation scored each
goal by distance and gave identical counts.

With eight flips any guess can be acted on, so success there also gives
optimal whole-byte prediction accuracy before action. With zero flips,
everyone succeeds on the same 1/256 fraction, regardless of prediction.

| Reader | What it gets | Two flips | Four flips | Eight flips |
|---|---|---:|---:|---:|
| A | No sites | 0.39% | 0.39% | 0.39% |
| B | Site 0 | 0.39% | 0.39% | 0.39% |
| C | Sites 0–3 | 1.71% | 1.95% | 1.95% |
| D | Full display | 8.54% | 13.28% | 13.28% |
| E | Full display and rule | 14.45% | 63.67% | 100% |
| F | Full display, pays one unit to learn rule | 3.52% | 36.33% | 99.61% |

A–D know the family and prior. Every rule has a complementary partner,
making any single display site a fair coin conditional on the source
when the rule is hidden. Supply the rule and B's prediction accuracy
doubles to 0.78%, C's rises to 6.25%. These are consequences of this
prior. Ignorance of an arbitrary rule need not have this effect.

For E, the reachable count is the sum of binomial coefficients C(8,j)
for j from zero to b. Its exact-success probability first exceeds 50%
at four flips. F needs five. D never reaches 50%. The physical reachable
set depends only on the remaining flips. Access changes the fraction
of reachable goals an agent can intentionally hit.

## When should one spend an action to find out?

F can send byte 1 through a second, identical decoder. The eight possible
responses are distinct. One reference trial resolves the entire supplied
hypothesis class. F always spends one unit, even when skipping would help.
D skips. This compares two commitments before seeing a trial.

As a misinformation check, assume the display is already the source.
Flip toward the goal if this guess is feasible, otherwise do nothing.
On the seven rules where the assumption is false, this policy scores
0.70% at budget four. Replacing the wrong belief using the probe gives
36.33% on those same rules. Revision here is a prescribed lookup with a
trusted calibration device. The result says nothing about spontaneously
detecting mistakes or discovering laws outside the family.

### Follow-up · Charge for every reference bit

Choose the sites to buy before the episode. Each costs one flip. The
agent still has its original full display. Recompute the best action
given the partial reference answer. Three sites (1, 2, 7) already
distinguish all eight rules. Larger purchases cannot improve the score.
Enumerating the 93 subsets of size zero through three gives the table.
Ties favor fewer sites, then smaller bit masks.

| Budget | Skip | Buy whole answer for one unit | Best with per-site pricing | Sites purchased at per-site prices |
|---:|---:|---:|---:|---|
| 1 | 3.08% | 0.39% | 3.08% | none |
| 2 | 8.54% | 3.52% | 8.54% | none |
| 3 | 12.50% | 14.45% | 12.50% | none |
| 4 | 13.28% | 36.33% | 20.23% | 2 |
| 5 | 13.28% | 63.67% | 29.06% | 0, 4 |
| 6 | 13.28% | 85.55% | 42.95% | 0, 4 |
| 7 | 13.28% | 96.48% | 63.67% | 1, 2, 7 |
| 8 | 13.28% | 99.61% | 85.55% | 1, 2, 7 |

At budget four a complete three-bit diagnosis would leave one flip,
scoring 3.52%. Buying one well-chosen bit wins despite residual ambiguity.
Different prices, adaptive probes or reusable calibration change the question.

## G · Build the next reader

Separate task, different denominator. Rule 150 is known. Begin with site
zero of the display. Across eight independent source bytes the goal is
to set restored bit zero to a requested value on each trial. Before the
batch, permanent additional sensors cost one unit each. The same budget
pays for corrective flips across the batch. Compare all 128 sensor masks
including site zero with the restricted menu of prefixes starting at zero.
Placement and the ability to install sensors are supplied.

Study 22 gives x[0] as the parity of y at sites 0, 2, 3, 5 and 6. Omit
any required site and x[0] remains fair even conditional on the readings.
Acquire all five and prediction becomes exact. A prefix needs seven
sensors in total. With d mismatches and k flips left, the informed
agent corrects the first min(d,k) mismatches. Average over all 256
equiprobable mismatch strings. Feedback from one trial cannot predict
the next independent byte.

| Shared budget | No construction | Best prefix | Best placement |
|---:|---:|---:|---:|
| 4 | 50% | 50% | 50% |
| 5 | 50% | 50% | 62.45% |
| 8 | 50% | 74.51% | 93.16% |
| 12 | 50% | 99.61% | 100% |
| 14 | 50% | 100% | 100% |

At four units the reader *could* buy perfect prediction and have nothing
left to act with. The implementation breaks that tie in favor of spending
nothing. At five units it buys four sensors and saves one flip. This
threshold comes from parity, discrete prices and the actuator requirement.
It is no general law of intelligence growth.

## Scope and replay

These comparisons measure the value of information for a specified goal,
prior, instrument and cost schedule. The budget excludes computation and
the supplied hardware. Building additional read channels models a single
round of investment. No new conscious subject, recursive intelligence
explosion or extra physical interaction is inferred.

From the repository root with Python 3.10+ and the standard library:

```sh
python3 force.py > /tmp/force-replay.json
cmp force.json /tmp/force-replay.json
python3 -m unittest test_force
```

In the JSON, hidden and known keys are decimal sensor masks. Curves are
indexed by budget. Priced pairs give hits and mask. Construction pairs
give mask and hits out of 2,048 bit trials. The wrong-belief denominator
excludes identity. Probe prediction counts use 2,048 rule–source pairs.
