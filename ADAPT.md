# Study 21 · Environmental intelligence

Can a system make an answer easier to read by changing how the evidence arrives?

In [Daylight](PLANET.md), the same two signals can land on opposite sides of a
sphere or return to the same sites. Here the controller knows the question
before the first signal. It can change the sphere, while the decoder stays
frozen. In 32 synthetic worlds, conditioning on question and delay improves
accuracy by **1.54 percentage points**. A fixed environment with a decoder
trained specifically for it wins a separate follow-up in all 16 worlds.

## What the controller learned

At 32 ticks, normal speed gives half a turn and double speed gives a full
turn. When asked for the first cue, the controller picked double speed in
2 of 32 worlds. For the second cue it did so in 0 of 32. For the joint
label it did so in **28 of 32**. A full turn brings the second write back to
the first footprint. This pattern fits a tradeoff between keeping signals
separate and combining them. Ties favor earlier grid entries, and several
controls change together, so choice frequencies alone cannot establish why.

## Design

[Working plan](ADAPT_PLAN.md) recorded locally before the main run.
Each seed 128–159 supplies a codebook, noise, a randomized Latin square
mapping two cue identities to one label, and a spherical memory. The three
questions ask for the first identity, second identity or joint label.
Each has four balanced answers. Delays are 16 and 32 ticks. The six
contexts carry equal weight and reuse the same examples.

The 64 sites hold four-dimensional unit vectors. Each cue writes to the
illuminated hemisphere. [Code](adapt.py) enumerates these choices in order.

| Control | Alternatives |
|---|---|
| Tilt | 0° or 60° |
| Speed | One turn per 64 or 32 ticks |
| Interaction | Keep displacement local or add half the nearest neighbor's displacement once |
| Retention | Keep displacement or halve it every 16 ticks before renormalizing |
| Allocation | Spend one or two of three writes on the first cue, the rest on the second |

Internal vector rotation stays off. Each example starts fresh. For each
world, fit a single ridge decoder (penalty 0.001, three four-way outputs)
on 64 noisy pairs replayed at every setting and both delays. Freeze it.
Use the next 64 pairs for full feedback on every option, costing 4,096
sphere evaluations per world. Pick the setting with the most correct answers
in each allowed group, breaking ties by first grid index. At inference
only one setting runs per request. Score on 128 new noise draws covering
the same 16 ordered pairs. This measures supervised calibration on known
contexts. No task discovery, online exploration or unseen pairs are tested.

## Main comparison

| Setting selection | Held-out accuracy |
|---|---:|
| Uniform over settings, expected | 84.52% |
| One setting per world | 94.82% |
| By delay | 95.35% |
| By question | 95.81% |
| By question and delay | **96.36%** |
| Hindsight best single setting | 95.34% |
| Hindsight best by question and delay | 97.49% |

The primary comparison uses paired differences between world accuracies.
The controller wins 30, ties one and loses one against a single calibrated
setting. The standard error across 32 seeds is 0.19 percentage points.
Against the best single setting selected using test labels it wins 29 and
loses three. Both hindsight rows are diagnostics.

With 16, 32, 48 and 64 calibration pairs the respective gains are 0.14,
1.12, 1.42 and 1.54 points. Cycling the selected settings to the wrong
questions at the correct delay drops accuracy to 81.80%.

Constraining one control at a time to the best shared value on calibration,
while adapting the rest, gives 96.12% for tilt, 95.65% for speed, 96.36%
for interaction, 96.05% for retention and 95.68% for allocation. This gives
little evidence for adapting neighbor exchange. The effects need not add.

## Follow-up · Can a specialist do better?

[Exploratory comparison](adapt_check.py) on fresh seeds 160–175.
Each world still trains its own reader. Transfer uses a single six-entry
table chosen by pooling calibration counts from the original 32 worlds.
It receives zero local controller feedback.

| Policy | Mean accuracy |
|---|---:|
| Shared decoder, fixed setting | 94.56% |
| Shared decoder, locally calibrated by context | 96.08% |
| Shared decoder, transferred table | 96.61% |
| Fixed setting with its own decoder | **98.69%** |

Transfer beats local selection in 14 worlds. For the specialist comparison
we fit 32 separate decoders, each on one setting at both delays, and choose
one setting and decoder by calibration accuracy across all six contexts.
It beats local adaptation in all 16 worlds. Each specialist sees the same
unique pairs but 128 training rows versus 4,096 for the pooled fit. Holding
the ridge coefficient constant changes effective regularization. Training
cost and regularization are therefore potential confounds.

The gain is real for a reader required to handle many environments.
When free to train for one environment, the evidence here favors specialization.
A useful next test would force the deployment environment to change after
training and measure where the fixed specialist loses its advantage.

## Reproduce

Run from the repository root with NumPy. [Main data](adapt.json) retain
calibration and test counts for every setting. [Follow-up data](adapt_check.json)
include the transferred table and scores out of 768 per world.

```sh
export OPENBLAS_NUM_THREADS=1
python adapt.py > /tmp/adapt-replay.json
cmp adapt.json /tmp/adapt-replay.json
python adapt_check.py > /tmp/adapt-check-replay.json
cmp adapt_check.json /tmp/adapt-check-replay.json
python -m unittest test_adapt
```
