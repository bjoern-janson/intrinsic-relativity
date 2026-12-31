# What did the student learn?

The original student could solve tasks missing from its **external practice**.
Did it also solve tasks missing from its **synthetic lessons**? On the
additional worlds, performance depended heavily on seeing the exact pair
during rehearsal.

[Original study](README.md) · [Audit code](audit.py) · [Totals and per-world counts](audit.json)

## 1. Repeat the original experiment

The [original snapshot](https://github.com/bjoern-janson/intrinsic-relativity/tree/ee9702ada77acb1545b8fc54b808677a66344584/preparation)
uses seeds 0–15. We ran its unchanged trainer and evaluator on seeds
16–79. Each seed gets fresh models trained in that world. This checks how
often the training procedure succeeds on other draws from the same
generator. It does not test a single model transferred between worlds.

| Correct on 3,651 start-goal pairs absent from external practice | One practice route per start | Three routes |
|---|---:|---:|
| Direct policy | 0 | 0 |
| Direct with permutation filter | 757 | 1,214 |
| Planner | 1,935 | 3,606 |
| Student | 1,828 | 3,601 |
| Recorded transitions | 2,377 | 3,617 |
| Predicted transitions restricted to observed moves | 2,377 | 3,617 |

At the larger budget, the student went from 875/875 in the original sample
to **3,601/3,651 (98.6%)**. It solved every held-out task in 59 of 64
additional worlds. Practice covered 2,043 of 2,048 one-step transitions.
The predictor missed all five unseen transitions. The table remained
competitive without neural training. These counts pool tasks. Tasks within
one world share the same training data and are statistically dependent.

## 2. Compare students with and without the exact rehearsal

This exploratory follow-up used the same 64 worlds after we saw the
replication results. We kept the predictor and generated one example per
predicted reachable pair. We shuffled these examples with seed 3000 plus
the world seed and dealt alternating examples into two disjoint sets.
We trained two fresh students with the same initialization, architecture
and update count, each on one half. Neither saw the other's labels.

For each externally held-out task that appeared in the synthetic lessons,
we scored both students against the true environment. One had rehearsed
that task, the other had not. Any valid route counted. These students
are separate from the full-data student above.

| Paired comparison | One route | Three routes |
|---|---:|---:|
| Eligible external tasks | 3,651 | 3,651 |
| Absent from both synthetic halves, excluded from comparison | 1,450 | 39 |
| Paired tasks | 2,201 | 3,612 |
| Correct when rehearsed | 1,751 | **3,601** |
| Correct when omitted | 47 | **1** |
| Reproduced teacher's exact label when rehearsed | 2,201 | 3,612 |
| Expected correct under uniform random choice of eight routes | 321 | 517.625 |

The students copied every included label, including the 11 wrong ones at
the larger budget. The two counts of 3,601 in the tables come from
different experiments with different denominators. The split changes
other lessons too. It is not a single-example causal effect. One split
per world and the selection of teacher-generated targets limit the result.

## Why below chance?

Each route is a composition of permutations and therefore a bijection.
Suppose a student's correct lesson says that route R takes A to B.
Choosing R for A to C must fail if C differs from B. Choosing R for D to B
must also fail if D differs from A. The latter follows from injectivity.

After seeing the low score we checked this implication against the other
lessons available to each student. We verified each conflicting lesson in
the true world first, so an incorrect teacher label cannot establish a
contradiction. Ground truth enters this diagnostic only after training.
At the larger budget **3,606 of 3,612** predictions on omitted examples
conflicted with at least one such lesson. The check accounts for all but
five errors. At the smaller budget it accounts for 1,951 of 2,154 errors.
It identifies incompatible choices without explaining the network's
internal reason for making them.

## What survives

The planner combines learned transitions. A student can store its answers
for fast reuse, including mistakes. These experiments give little evidence
for the student's ability to construct routes for unrehearsed goals. They
also do not establish an energy saving, a theory of human flow or a
general advantage over a lookup table. A stronger test would vary the
world generator, decouple training initializations from world seeds and
compare with a direct policy that can exploit the same transition labels.

## Reproduce

From the repository root, using Python 3.12.16 and NumPy 2.3.5 for the
recorded run, with no external data.

```sh
OPENBLAS_NUM_THREADS=1 python3 -m preparation.audit > /tmp/ir-replay.json
cmp /tmp/ir-replay.json preparation/audit.json
OPENBLAS_NUM_THREADS=1 python3 -m unittest -v test_preparation
```

[Tests](../test_preparation.py) regenerate both result sets, check disjoint
splits, reconcile totals and exercise the conflict diagnostic with a wrong
teacher. Exact training outputs may differ across numerical platforms.

## Follow-up · Do the lessons flag mistakes without an oracle?

The earlier diagnostic uses verified labels. This makes a conflict a
proof of failure. It also guarantees that **every success is unflagged**.
Among one-route predictions passing this check, only 47 of 250 were
correct. At three routes it was one of six. Neither fraction establishes
what the network computed.

We repeated the one-route split using every training label as written,
including teacher mistakes. Mark a chosen route if a lesson for that route
shares exactly one endpoint with the query. The flag sees no true edges.
The evaluator still uses them to define eligible tasks and score answers.
We also ran 64 additional seeds from the same generator.

| World seeds | Flagged choices | Hits among flagged | Hits among clear | Expected flags under uniform route choice |
|---|---:|---:|---:|---:|
| 16–79 | 2,192 / 2,201 | 44 / 2,192 | 3 / 9 | 987 |
| 80–143 | 2,189 / 2,211 | 66 / 2,189 | 4 / 22 | 994.5 |

The uniform expectation sums the number of distinct flagged routes per
query and divides by eight. The earlier cohort has 7,896 such options,
the additional cohort 7,956. These are pooled descriptive comparisons.
The clear group is small and tasks within each world share training.

The student overwhelmingly **selects** routes with endpoint conflicts.
An unverified flag catches many errors partly because it flags almost
everything. Rejecting flagged predictions would also discard 44 of 47
and 66 of 70 successes. A correct answer with a flag proves at least
one conflicting teacher label is wrong. One possible explanation for
the pattern is reuse of labels associated with either endpoint. Testing
that mechanism would require intervening on the training associations.

[Code](conflicts.py) · [Per-world counts](conflicts.json) · [Checks](../test_conflicts.py)

Run `OPENBLAS_NUM_THREADS=1 python3 -m preparation.conflicts` from the root.
The original audit and trainer are unchanged.
