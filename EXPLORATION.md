# 17 · When should everyone follow the same lead?

Three explorers hear about a promising path. A common ranking can send
all three down it. How long should the other paths remain open?

**In this model, the reason to wait is the prospect of evidence that
could change the decision.** With no such evidence, waiting and then
following the same misleading hint recovers zero targets. Giving one
controller three independent queues reproduces the separate workers'
trajectory exactly. The experiment provides no reason to infer how many
subjects are doing the exploring.

[Initial design](EXPLORATION_PLAN.md) · [Code](exploration.py) · [Full counts](exploration.json) · [Tests](test_exploration.py)

## What is supplied

There are three lanes. Work in a lane uncovers one more cell. The target
lies at depth 7–21 in one lane. A first-cell hint names a lane. A reliable
marker in the target lane appears at depth 2–6 or is absent. Cross all
three target lanes, three hint lanes, fifteen depths and six marker
settings. There are 810 worlds. The hint is correct in 270 by construction.

Spend 24 units. Search each lane once per round for r rounds, then pay
one unit to compare observations. If anyone saw the marker, follow it.
Otherwise follow the hint. Committing gives all remaining work to the
chosen lane. The protected policy alternates between that lane and the
next worker in round-robin order. Isolated workers split work equally.
The ignore control pays for information but keeps splitting equally.

These are schedules, with no autonomous learning. The count of rare
discoveries uses an evaluator-selected prize. The schedules never receive
a signal for finding it. They still have supplied priorities. This leaves
open whether exploration would arise without a supplied motive.

## One meeting, one unit of cost

| Rounds before commitment | Hits with correct hint /270 | Hits with wrong hint /540 | Total /810 |
|---:|---:|---:|---:|
| 1 | 270 | 0 | 270 |
| 2 | 234 | 78 | 312 |
| 3 | 198 | 132 | 330 |
| 4 | 162 | 162 | 324 |
| 5 | 126 | 168 | 294 |
| 6 | 90 | 150 | 240 |

**A prediction for a changed mix of worlds.** Keep depth and marker
distributions fixed. Let p be the probability of a correct hint. The
committed lane reaches depth 23 − 2r. Other lanes cannot reach depth 7.
Of fifteen possible depths, 17 − 2r are reachable. A wrong hint is
corrected with probability (r − 1)/6. Thus success is

    (17 − 2r)/15 × [p + (1 − p)(r − 1)/6].

Equating neighboring lines gives the best of these six schedules.

| Hint accuracy p, adjacent rows tie at endpoints | Best r |
|---|---:|
| 0 through 1/13 | 5 |
| 1/13 through 5/17 | 4 |
| 5/17 through 3/7 | 3 |
| 3/7 through 13/25 | 2 |
| 13/25 through 1 | 1 |

Round six loses to round five at both extremes, hence throughout.
The 52% crossover belongs to this budget and evidence model. The earliest
session precedes every reliable marker by design. With no markers,
an early commitment weakly dominates a later commitment. Neither can
recover from a false hint in that subset.

## Where the proposal failed

- **Preserving half the work for local search** wins fewer targets than
  full commitment at each matched one-unit meeting time on this grid.
  Yet at six rounds it rescues 4 of 90 wrong-hint, absent-marker cases.
  Commitment rescues none there and isolated queues rescue 12. A policy
  selected for average performance can discard a real fallback.
- **Counting discoveries changes the verdict.** Meeting after one round
  and committing visits 23 cells, reaches depth four in one lane and
  reaches 21 distinct depths. Isolation visits 24 cells, reaches depth
  four in all three lanes and reaches eight distinct depths. The metrics
  reward different things.
- **Controller count is unidentifiable here.** One worker per lane and
  one scheduler serving the largest remaining quota both implement the
  same 24 steps. This is a constructive equivalence by design. Differences
  in local knowledge, veto power or hardware costs would need new tests.

## Follow-up after inspecting the first results

The initial design linked the time of communication to the time of
commitment. We added monitoring. Share after every round but keep the
queues separate until the first reliable marker or the chosen deadline.
Charge every meeting. Hold the deadline at round four for illustration.
The raw file includes all six deadlines.

| Fee per meeting | Meet once at round four | Monitor from round one |
|---|---:|---:|
| 0 | 360/810 | 414/810 |
| 1 | 324/810 | 297/810 |

With free exchange, early information and delayed commitment can coexist.
With a fee, monitoring consumes search time. This reversal defeats the
simple recommendation to isolate explorers. The free case is especially
direct. Earlier access can reproduce the late policy by ignoring reports,
then improve it on worlds with early reliable evidence.

## Comparison with evidence

[Lazer and Friedman](https://ndg.asc.upenn.edu/wp-content/uploads/2016/04/Lazer-Friedman-2007-ASQ.pdf)
model a network tradeoff between exploration and exploitation.
[Barkoczi and Galesic](https://www.nature.com/articles/ncomms13109)
show why the rule for using others' information matters. Our comparison
holds the announcement fixed while varying how much work it can redirect.

In [Bernstein, Shore and Lazer](https://pubmed.ncbi.nlm.nih.gov/30104371/),
human groups solving a routing task sometimes worked apart and sometimes
saw one another's work. Intermittent influence combined frequent optimal
solutions with high average performance. [Derex and Boyd](https://pmc.ncbi.nlm.nih.gov/articles/PMC4801235/)
found both advanced innovations in 58.3% of partially connected groups
and none of the fully connected groups in their experiment. Their task
rewarded recombination. Our lanes cannot recombine, which may explain
why keeping independent paths open looks less attractive here.

An empirical test would cross report frequency with permission to
redirect effort, track time spent communicating, and vary hint reliability
independently. Measure discoveries and fallback performance separately.
A timing effect with no differences in allocation, information or costs
would require a mechanism outside this model. The human studies do not
validate our numerical cutoffs. No participants were recruited.

Run `python3 exploration.py` and `python3 -m unittest -v test_exploration`.
The tests rebuild observed markers from individual cells, check allocations
and verify the closed form, crossings and saved counts.
