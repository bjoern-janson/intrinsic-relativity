# 05 · Can you recover a boundary you never saw?

[Framework](FRAMEWORK.md) · [Study 04](BOUNDARY.md) · [Decision tree and certificate](plan.json) · [Checks](test_delayed.py)

Suppose a leaf develops a feedback loop within a larger tree. Your instrument misses the first tick of every experiment. Can you still identify which part acquired feedback?

**With three bits, yes under the exact Study 04 assumptions. With four bits, even perfect knowledge of every later transition map can leave all six pairs possible.** A timed write recovers the answer in the constructed family. The targets are local causal effects in Boolean systems. Nothing here identifies an experiencing subject.

## What is hidden?

The unknown deterministic rule F sends all zeros to all ones and leaves all ones fixed. At each of these two states we flip one bit at a time and compare the next output against the unperturbed output. Draw i → j when flipping i changes j. Ignore self-loops when counting reciprocal pairs.

The promise is that the full graph is strongly connected at both states. At all zeros there are no reciprocal pairs. At all ones exactly one pair exchanges arrows. **Which pair?** Its identity refers to one update after perturbing the all-ones state. That state stays fixed if left alone. Its local structure can persist even when its *response to a pulse* vanishes after one tick.

## Three bits · An invisible pair can still be inferred

Take all 768 labelled tables satisfying the promise. In each trial reset to 111, flip A, B or C, wait any integer h ≥ 2 without further intervention, then read the full endpoint once. A is the rightmost bit. Cost is the number of reset trials. Waiting, computation and setup are free. The observer knows the promise and coordinate labels.

| Question | Exact answer |
|---|---:|
| Original pair is present in the response graph at every positive delay | 0 of 768 |
| Full triple is strongly connected at every positive delay | 12 of 768 |
| Minimum number of distinct delays for guaranteed recovery | 2 |
| Minimum trials with all probes fixed in advance | 5 |
| Minimum worst-case trials with adaptive choice | 3 |

The first two counts follow the triple of perturbed states until it repeats. The last three answers concern identifying the original pair from records. Seeing a pair in a later graph and inferring which pair was present initially are different tasks.

### If naming one member is enough

[Partial identification](IDENTIFIABILITY.md#how-much-does-a-partial-answer-cost) requires exactly two trials. A@2 and A@3 suffice. The answer can depend on the transcript. A single A@2 reading already certifies A in 192 of the 768 rules.

### Upper bounds

**Fixed.** Read all three flips at delay 2, then flips A and B at delay 3. Across the 768 tables there are 284 distinct five-answer records. Every table in a given record class has the same target. Use [identify](delayed.py) to construct the decoder.

**Adaptive.** Start by flipping A and reading at delay 2. Look up the three-bit answer in [the tree](plan.json) under `adaptive_plan`. A probe such as `B@3` means reset, flip B and read after three ticks. A leaf names the target. No branch uses more than three trials or a delay beyond 4. If the instrument supports only delays 2 and 3, three trials no longer suffice.

### Why longer waits cannot improve either lower bound

There are eight states. A path has entered a cycle after seven steps. A nontrivial cycle excludes 000 and 111, so its length is at most six and divides 60. Thus F raised to step 67 equals F raised to step 7 on every state. Delays 2 through 66 cover every possible response. That gives 195 candidate probes. The calculation never truncates an unexamined tail.

**Fixed lower bound.** The certificate lists 15 pairs of tables by zero-based index in [nested_rules](boundary.py). The two members of each conflict have different targets. Mark each probe with the conflicts its answers distinguish. Four probes would need to cover all 15. The verifier forms every union of two coverage masks, then checks that no two such unions cover all 15. This rules out four probes even if chosen from arbitrarily long delays. In particular one delay cannot suffice since only three distinct flips exist at that delay.

**Adaptive lower bound.** For every possible first probe, at least one reachable answer leaves a set of tables on which every second probe has a collision between different targets. The tests verify this directly, separately from the recursive decision-tree search. They also execute the saved tree on every table.

## The assumption that makes three bits work

Remove just the requirement that the initial graph have no reciprocal pair. These tables have identical initial graphs with pair AB, identical passive histories and distinct final pairs. Entries are decimal outputs in order of inputs 000 through 111.

| Final pair | F |
|---|---|
| AB | 7, 4, 2, 2, 2, 2, 4, 7 |
| AC | 7, 4, 2, 4, 2, 4, 2, 7 |
| BC | 7, 4, 2, 5, 2, 2, 2, 7 |

Every power from 2 onward is the same table **7, 2, 2, 2, 2, 2, 2, 7**. Even arbitrary initial preparations cannot separate them at those delays. The history constraint on the formation of a boundary carries real identifying information.

## Four or more bits · A construction hiding any chosen pair

For every n ≥ 4, construct one rule per unordered pair. They share the initial graph, both baseline states and **all** maps at every delay h ≥ 2 on **every** input. Each has a different unique reciprocal pair at all ones.

Here is [the construction](hidden.py). Let U be all ones. Specify an output by the set of bits missing from U.

1. For a state with only i set, omit i and its successor on a fixed directed ring of all coordinates. This sets the initial response graph to a ring with self-loops.
2. For U with only i cleared, use a second ring ordered with the desired pair a,b first. Omit i and its successor, except for row b. There omit a and the successor of b. This replaces b's self-loop with b → a. The ring still contains a → b and remains strongly connected. Only a,b are reciprocal.
3. Otherwise return U.

The two kinds of probe inputs have weights 1 and n−1. Every special output has weight n−2. For n ≥ 4 this is neither kind of probe input. Every trajectory therefore reaches U by tick two. Repeated, adaptive or arbitrarily delayed endpoint experiments cannot distinguish the rules, since even their complete two-step maps agree.

This makes four the smallest dimension for ambiguity under this promise and access to all later maps. Three works by the fixed decoder. With two bits a strongly connected initial graph already requires a reciprocal pair.

**Control for collapse.** Instead of returning U on all other states, preserve each input outside weights 0, 1, n−2 and n−1. The proof on the probe states is unchanged. For n ≥ 5 the resulting later maps are nonconstant and identical across target choices. Most states remain fixed as n grows. The information loss still occurs on the probed trajectories.

## Recover the hidden graph without reading tick one

Add one operation between the two updates. In each trial start from U with i cleared. After the first update set bit j high without looking, advance once more and read only whether the output differs from U.

- If j was already high, two bits remain missing. The next state is U.
- If j was missing, exactly one bit is now missing. This is a probe input. The next state differs from U.

Thus the final yes/no answer is exactly the missing edge indicator i → j. At most n² reset trials recover the entire one-step graph, including self-loops. This is an upper bound for this family. No optimality claim is made for writes. The intervention channel has finer timing than the reader. A shared limit on both would remove this option.

## Relation to previous work

[Richard](https://webusers.i3s.unice.fr/~richard/PUBLICATIONS/JOURNALS/2011_NonExpansive_DAM.pdf) studies local interaction graphs of Boolean networks. We use the unsigned graph at a specified state. [Simple dynamics on graphs](https://arxiv.org/abs/1503.04688) considers graph constraints and convergence to a fixed point. [Solovyeva et al.](https://proceedings.mlr.press/v213/solovyeva23a.html) study what additional sampling rates can reveal in causal discovery. The broad ideas of local Boolean influence, fast collapse and sampling ambiguity have precedents.

The specific results to compare against further literature are the exact probe costs for this promise, the dimension threshold, and the timed-write decoder. No priority claim is made. The all-delay construction deliberately erases transient differences. Whether similarly sharp ambiguity survives stronger constraints on information loss is open here. For a bijective rule with access to full maps at delays two and three, F can be recovered by composing the third power with the inverse of the second.

## Reproduce

Run from the root with Python 3.10+ and the standard library.

```sh
python3 delayed.py
python3 hidden.py
python3 -m unittest -v
```

[delayed.py](delayed.py) regenerates [plan.json](plan.json) on stdout. [hidden.py](hidden.py) runs the six four-bit cases. [test_delayed.py](test_delayed.py) verifies both constructions for every target pair from four through ten bits, independently checks the lower bounds and replays the upper bounds. The all-size claim uses the proof above.
