# 11 · Preparation

Can a network learn a fast response by rehearsing possible outcomes before
it acts? We separate three stages in a toy navigation task. Predict each
move's consequence, search those predictions, then train a new network on
the resulting plans. The last stage moves computation into training.

**[Follow-up on 64 additional worlds](AUDIT.md).** The student scored
3,601/3,651 with extensive practice. A separate paired test found a sharp
distinction between tasks missing from external practice and tasks missing
from the student's own synthetic training. Students copied every included
label and solved just 1/3,612 omitted tasks at the higher budget. These
counts measure different training conditions. All tables below retain
the original 16-world results.

**Original result.** With extensive coverage, the new network picked the same plan
as the search on all 1,588 reachable tasks. With sparse coverage, simply
refusing to plan through unobserved transitions helped more than guessing
what they did. A table matched that cautious strategy at both budgets.

## Prior work

The use of a learned simulator follows the idea behind Sutton’s
[Dyna](https://doi.org/10.1145/122344.122377). Training on another
policy’s outputs is related to [policy distillation](https://arxiv.org/abs/1511.06295).
[Expert Iteration](https://arxiv.org/abs/1705.08439) also uses search to
teach a policy. Here we fit the student once, with a single label per
predicted reachable pair. We do not feed it back into search. The
[attribution guide](../EVIDENCE.md) explains the scope of the comparison.

## What was hidden

Each of 16 seeded worlds has 16 anonymous sites. Each of two commands
applies an independently drawn permutation. From a given start, reach
a requested destination in exactly three moves. There are eight possible
command strings. The learner sees labelled states during practice and
knows the action and state alphabets. It never gets a transition matrix.

Each start supplies one or three randomly selected strings without
replacement. The small set is nested in the larger. At evaluation the
auditor enumerates all reachable start-goal pairs, weighting each once.
The same 875 pairs never demonstrated even at the larger budget form the
test set for both comparisons. The other 713 include pairs absent at the
smaller budget. Weights and stored transitions freeze before evaluation.

## First-attempt successes on 875 externally undemonstrated tasks

| Policy | One route per start | Three routes per start |
|---|---:|---:|
| Direct neural policy | 0 | 0 |
| Direct with impossible choices removed | 210 | 306 |
| Search learned predictions | 432 | 875 |
| Student trained on imagined routes | 412 | 875 |
| Search recorded transitions | 541 | 875 |
| Search learned predictions only on observed moves | 541 | 875 |

The direct network maps (start, goal) to one of eight strings. It sees
endpoints and action strings. The predictor maps (state, action) to next
state. It uses intermediate observations from those same runs, hence three
labels per route. Equal practice cost does not equalize supervision.
Both use one-hot inputs, a 48-unit tanh layer, softmax cross-entropy and
180 full-batch Adam updates. The direct and student policies share an
initialization within a world.

The direct policy is a weak baseline here. Reusing an action string seen
from the same start to a different goal must fail. Because each string is
a permutation, reusing one that reached this goal from a different start
also fails. After observing the zeros we added a control that masks both
kinds of impossible choices using that extra structural knowledge. The
raw zero is empirical. Uniform random choice would average 1,047/8 =
130.875 successes on this set. These are exploratory experiments.

Both searches expand prefixes in binary order and choose the first route
predicted to end at the goal. The recorded and guarded versions discard
unknown edges. Every search defaults to 000 if it finds no route, so
scores can include lucky defaults. The guarded version was added after
seeing the table win. It reproduces the table because the model fits every
observed edge here.

The student trains exclusively on the first route to each goal predicted
reachable from each start. This is a different training set. It can contain
the externally held-out problems as internally generated examples. We
measure transfer from limited external practice, not generalization to
goals withheld from rehearsal. A precomputed dictionary could also store
these answers.

## When imagination fails

| Measured quantity | Smaller budget | Larger budget |
|---|---:|---:|
| Observed distinct edges / 512 | 419 | 511 |
| Correct next states / 512 | 423 | 512 |
| Correct two-step endpoints / 1,024 | 730 | 1,024 |
| Correct three-step endpoints / 2,048 | 1,271 | 2,048 |
| Student agrees with planner / 1,588 | 1,218 | 1,588 |

In the sparse case the model gets only 4 of 93 unseen edges right.
At the larger budget it guesses the sole unseen edge correctly. The worlds
are nearly memorized. Neither outcome supports a general neural advantage.

## What can feedback correct after motion starts?

Invert the planner's first command without warning. Compare continuing its
chosen suffix with observing the resulting state and planning the last
two moves again. No weight update occurs. For each task both arms begin
from the same disturbed state.

| All 1,588 tasks | Smaller budget | Larger budget |
|---|---:|---:|
| Still solvable with two moves | 603 | 242 |
| Succeeded following original plan | 228 | 61 |
| Succeeded after replanning | 325 | 242 |
| Rescued / spoiled by replanning | 98 / 1 | 181 / 0 |

Compare arms within each column. The learned first move varies between
budgets, changing which mistakes are recoverable. The ceiling is computed
by trying all four suffixes in the evaluator. Feedback helps even when
the unperturbed plan is perfect. It cannot undo every first move.

## Cost ledger

Across all worlds, count practice and execution in simulated moves.
Count internal calls separately. Both are physically computations here.

| Cost | Smaller budget | Larger budget |
|---|---:|---:|
| Practice moves | 768 | 2,304 |
| Three committed moves × 875 test tasks | 2,625 | 2,625 |
| Predictor training rows before 180 epochs | 768 | 2,304 |
| Direct training rows before 180 epochs | 256 | 768 |
| Predictor calls to produce all student examples | 3,584 | 3,584 |
| Student training rows before 180 epochs | 1,054 | 1,588 |

An uncached planner uses 2 + 4 + 8 = 14 model calls per decision over
three sequential levels. Replanning costs six more calls. Direct and
student policies each use one call per task, with different output
dimensions from the predictor. These are work counts, not measured latency,
energy or neural timing. Caching, batching and training cost matter.

At the larger budget, practice plus one successful attempt per test task
costs 4,929 external moves. A naive resettable search trying complete strings
in binary order until success costs 11,058 moves with free resets and no
reuse across tasks. The transition table also achieves 4,929. The savings
against repeated trial and error do not require a neural net.

## Reproduce

From the repository root with Python 3.10+ and NumPy (tested with 2.3.5):

```sh
OPENBLAS_NUM_THREADS=1 python3 preparation/run.py
python3 -m unittest -v test_preparation
```

[Code](run.py) · [Results](results.json) · [Tests](../test_preparation.py)

The tests regenerate integer results and independently enumerate routes.
Floating-point training can vary with platform. This is a construction in
small deterministic worlds. It does not show that an LLM precomputes its
answers, explain human flow, or establish a universal scaling law.
