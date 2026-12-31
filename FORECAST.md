# 14 · Paying a predicted cost

A recipient needs resource 3. Its usual signal is 1111. Today one bit
flips and the donor sees 1110. The donor correctly predicts losing one
unit on every transfer. It pays anyway and sends resource **2**.

Why? The four training signals for resources 0 through 3 were 0000,
0001, 0010 and 1111. The last two bits alone distinguish them perfectly.
They are the unique shortest subset that does. The learner discards the
first two bits, reads 10 and responds exactly as it did to 0010.
A reader who kept all four bits and knew about the single flip could
have recovered 1111 uniquely.

**A correct cost forecast and a willingness to pay can coexist with a
mistake about who benefits.** This donor learns from private rewards
alone. Its action rule deliberately gives past payoffs weight.

## What was learned

[Study 13](SEVERANCE.md) supplied a match feature. Here the donor only
sees four sensor bits, a return mode, the chosen resource and its own
payoff. It tries every resource on each of four signals in both modes.
In connected mode the correct resource pays +2 net and others −1.
In disconnected mode every send pays −1. Abstaining always pays zero.
The recipient benefits only from the correct resource. There is one
scripted recipient per trial and no future interaction.

For each of the 16 subsets of sensors, group training rows by retained
bits, mode and action. Reject subsets with conflicting rewards inside
a group. Keep **all** remaining subsets of minimum size. This learns
which features to retain within a supplied family. The learner never
gets resource labels as supervision beyond private payoff feedback.

At test, flip exactly one bit of a training signal and exclude outcomes
that are themselves training signals. The intended resource stays the
same. The donor sees the new signal in disconnected mode. It has seen
the mode before. It has never seen this full signal. Missing projected
rows produce abstention. Each trial starts from the same fitted tables.

## Why a donor pays

For each action the donor reads a current forecast F and a connected
estimate C from its learned table. It maximizes

    (1 − w) C + w F

against abstaining, breaking zero ties in favor of abstention. The main
comparison sets w = 1/3. These weights are supplied. Where a row exists
the favored send scores 2 − 3w. At w = 2/3 or 1 all donors abstain.
Increasing the forecast cost from one to four also stops every payment
at w = 1/3. Thus forecasts can affect decisions. The persistence of
payment below the threshold follows algebraically from the choice rule.
No value change was learned.

## Exact census

Enumerate all 1,820 four-element subsets of the 16 signals. Sorted
order assigns resource IDs without loss for action-symmetric scores.
Each source and flipped bit counts once unless excluded, giving
16 × 4 × choose(14,3) = 23,296 probes. Each probe can admit several
equally short representations.

| Verdict across minimum subsets | All probes | Unique source under one flip |
|---|---:|---:|
| All help | 7,104 | 4,800 |
| All pay and miss | 3,456 | 576 |
| All abstain | 3,456 | 1,728 |
| Choices disagree | 9,280 | 3,456 |
| Total | 23,296 | 10,560 |

The 576 cases include the opening example. Even unanimous error can
occur when the original data suffice under the correct noise model.

**Two denominators.** Counting each fitted subset on each probe gives
42,368 pairs. In 32,384 the forecast vector is exactly (−1,−1,−1,−1)
and the donor pays. Of these, 18,944 deliver the needed resource and
13,440 miss. The remainder of the pairs lack a forecast and abstain.
Changing the target invisibly to each of the three other resources
leaves choices unchanged and produces 13,440 hits across three runs
combined. There is no independent feedback about recipient welfare.

Weighting probes equally and choosing a minimum subset uniformly within
each gives 11,168 expected hits out of 23,296. A reader told the noise
law can achieve 16,560. For each codebook and visible probe there are
one to four equally weighted possible sources. Any single guess hits at
most one. Picking any neighboring training signal attains that bound.
The census has 10,560 + 5,280 + 704 + 16 such visible cases. This
benchmark grants extra knowledge. It optimizes deliveries regardless
of personal cost.

The experiment isolates a failure of inference from costly action.
It cannot establish concern, a self boundary, or the emergence of the
choice rule itself. A stronger test would learn the relative influence
of the two estimates and allow recipient feedback to correct errors.

[Program](forecast.py) · [Counts](forecast.json) · [Checks](test_forecast.py)

Run `python3 forecast.py` and `python3 -m unittest -v test_forecast`.
