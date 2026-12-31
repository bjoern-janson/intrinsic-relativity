# Intrinsic Relativity

Liquid Wood Labs · [Identifiability](IDENTIFIABILITY.md) · [Research framework](FRAMEWORK.md) · [Evidence and attribution](EVIDENCE.md) · [Study index (JSON)](studies.json)

**What can a reader establish from a record, and what can it do with what it knows?**

Take two lamps behind a screen. A meter says they differ. You still don't know which lamp is on. To make them agree, flip the left one. To make them both dark, you need more evidence. The same record settles one decision and leaves the other open.

- [Identifying a unit](IDENTIFIABILITY.md) starts with hidden feedback in a three-bit machine. How much of a boundary survives a change of instrument?
- [Acting under uncertainty](FRAMEWORK.md#from-recovery-to-control) asks when a reader should spend its next move on learning. [Try the nine-lamp example](#what-is-the-next-measurement-worth).
- [The philosophical argument](ARGUMENTS.md) asks what would justify counting a pattern of interactions as one point of view.

## What can a reader establish?

In the 768 three-bit machines allowed by Study 05, two experiments always identify at least one member of a hidden feedback pair. Naming the whole pair takes three adaptive experiments or five fixed ones. [Start with the argument](IDENTIFIABILITY.md) or run `python3 identifiability.py` for the decoder and counts.

We evaluate proposed ways of identifying units. [What survives a change of display?](INVARIANTS.md) gives a complete classification for reversible rules under Study 06's display constraints and describes exactly which channel groupings remain after partial calibration.

The motivating question is philosophical. If every physical interaction has an experiential aspect, what makes some interactions belong to the same point of view?

Imagine a computer running a universe in which another computer runs a second universe. We can describe one physical process at three levels. How many witnesses have we described? What would justify counting them separately?

**Intrinsic** names a hypothesis. We call the experiential aspect of physical interaction *witnessing*. A *witness* would be a distinct, unified perspective. Whether witnessing requires a witness is open.

**Relative** names a question we can test. Which distinctions survive a change in what an observer can access? Here an observer can be as simple as a readout function. No experience is attributed to it by the code.

The studies test which distinctions a reader can recover and how they affect its choices. None measures subjective experience. The [evidence guide](EVIDENCE.md) lists assumptions, possible counterexamples and earlier work.

**New to Liquid Wood Labs?** [What passes through, what stays?](reader/guide.md) follows one idea from a whirlpool to a listening experiment, a shared language and a rotating memory. [See how two fresh readers did](reader/README.md) on an unfamiliar case.

## One machine, two readers

A machine starts in A. Each row says where it goes next.

| Current state | Input 0 | Input 1 |
|:---:|:---:|:---:|
| A | B | B |
| B | B | C |
| C | C | B |

Both readers know the rule. They want to recover the last input after the machine has left A.

- **Reader 1 sees the final state B.** The input could have been 0 from B or 1 from C.
- **Reader 2 sees the transition C → B.** The input had to be 1.

The machine responded differently to the two possible inputs in either starting state. What changed between readers was access to history. An observer can miss a distinction the machine is sensitive to.

Run from the repository root with Python 3.10+. Studies 00–10, 12–17 and 22–27 use the standard library. Studies 11 and 18–21 require NumPy and their tests skip when NumPy is absent. Study 11’s [recorded training runs](preparation/AUDIT.md#reproduce) used Python 3.12.16 and NumPy 2.3.5. Exact replay can depend on the numerical platform.

```sh
python3 example.py
python3 -m unittest -v
```

[Study 03](GENESIS.md) gives the proof and census. Of 729 three-state rules with a fixed start, eight gain permanent sensitivity after an insensitive start. Only four of those eight let a reader recover the latest input from the resulting state alone after onset.

## When does a leaf become a unit within a tree?

[Study 04](BOUNDARY.md) tests whether the same system can sustain a smaller feedback loop inside a larger one. In one three-bit system, a pair gains internal feedback while the whole stays connected. The pair still depends on the third bit. Changing the observation delay selects a different pair.

Run `python3 boundary.py` to reproduce the comparison.

## Can you recover a boundary you never saw?

[Study 05](DELAYED.md) asks what happens when an instrument misses the first tick. Within the 768 three-bit rules from Study 04, an adaptive reader needs exactly three trials to recover the original feedback pair. A fixed plan needs five. At four bits, six different pairs can produce identical observations at **every later delay**, even from every possible initial state. A timed write makes the hidden pair recoverable in that construction.

[Decision tree](plan.json) · [Probe search](delayed.py) · [Hidden pairs](hidden.py) · [Verification](test_delayed.py)

## Does knowing every transition identify the parts?

[Study 06](FRAMES.md) gives the reader every tick in a reversible world. Three bits appear to invert independently. The same complete display fits a physical feedback cycle A → B → C → A. The ambiguity concerns which physical channel a displayed bit refers to across states. At seven bits all 877 partitions fit, even with correct labels for every single flip at the start.

[Construction and calibration](frames.py) · [Census](frames.json) · [Tests](test_frames.py)

## Can a system discover what it can change?

[Study 07](MIRROR.md) gives a learner two buttons and scrambled names for whole states. It visits all 16 states and recovers a hidden clock split by comparing choices at equal elapsed time. In a second world, every possible button sequence fails to distinguish reciprocal feedback from a shared input.

[Single-walk learner](mirror.py) · [Tests](test_mirror.py)

## Which successor is the original?

[Study 08](THESEUS.md) replaces two sites one at a time, then tests a separate world where one machine gradually divides. Both descendants retain every early perturbation. During the split, testing one copy at a time gives a different verdict on uninterrupted feedback than testing both together.

[Seven worlds](theseus.py) · [Results](theseus.json) · [Tests](test_theseus.py)

## Could I tell if I had been replaced?

[Study 09](WAKING.md) puts the reader inside the machine. All 64 six-tick replacement schedules give it the same value history for each start and input. A prepared memory can still tell whether any updates ran. We calculate how much room that signal leaves for a personal message.

[Internal reader](waking.py) · [Census](waking.json) · [Tests](test_waking.py)

## Who is closer in a shared simulation?

[Study 10](DISTANCE.md) borrows MATRIX's test of whether one strategy can resolve every remaining possibility. With different question menus, the partner who answers first can take longer to identify a gesture. Overlapping the same requests reverses the order.

[Timed policies](distance.py) · [Results](distance.json) · [Tests](test_distance.py)

## Can practice move planning into a single response?

[Study 11](preparation/README.md) trains a policy on routes imagined by a learned simulator. On 64 additional worlds at high coverage, the student solved 3,601 of 3,651 tasks absent from external practice. In a separate comparison, students solved 3,601 of 3,612 tasks when given the corresponding synthetic lesson and just **one** when trained on the opposite half. The student copied every included label, including mistakes.

[Replication and rehearsal test](preparation/AUDIT.md) · [Experiment](preparation/run.py) · [Original results](preparation/results.json) · [Tests](test_preparation.py)

## What changes after an encounter?

A learner keeps helping a former partner. Is it following the partner's request or repeating an old action? [Study 12](MORAL.md) varies the reasons to help. [Study 13](SEVERANCE.md) changes the request. [Study 14](FORECAST.md) shows how a donor can correctly anticipate its own cost and still deliver the wrong resource.

[Passage](PASSAGE.md) asks which later encounters reveal or erase a trace. [Balance](BALANCE.md) and [Exploration](EXPLORATION.md) move to groups. Agreement on a desirable outcome leaves open how to reach it, and one scheduler can reproduce the behavior of several explorers.

## Can the reader arrange a better record?

[Study 18](SPIN.md) separates memory inside a trial from learning across trials. In [19](VORTEX.md), a linear reader can recover either cue while struggling with their joint label. [20](PLANET.md) changes where the cues land. [21](ADAPT.md) lets a controller choose the conditions. Its advantage depends on which decoder we compare it with.

In [The blind copy](BLIND.md), every single output bit can be statistically independent of every single input bit while the complete output preserves the input. [The moving question](MOVING.md) adds feedback. Two readers can decode each answer correctly and then choose different questions.

## What is the next measurement worth?

On nine lamps, six comparisons have already established which lamps agree within each group. One reader has groups of sizes 5, 2 and 2. Another has groups of sizes 4, 4 and 1. Both can make **12 of 36 pairs** agree for certain without another comparison.

Give each reader one comparison before naming the target. Joining two groups reveals every relationship across them. The first reader adds 5 × 2 = 10 pairs. The second adds 4 × 4 = 16. **Reveal the target first** and both can solve every pair with that same budget. [Study 26](POTENTIAL.md) proves the general result and works backward from performance to group sizes.

Three variations explain why a single score can mislead.

- [24 · Price](FORCE.md) charges for learning and acting from one budget. Complete diagnosis can leave too few moves to use it.
- [25 · Maintenance](COMPOUND.md) lets the lamps change. Whether sensors can share lamps affects which knowledge survives.
- [27 · Consequences](PERPLEXITY.md) holds average prediction loss fixed. Changing the penalty for a mistake reverses which reader earns more when abstention is available.

## Twenty-eight studies

[Machine-readable reading paths](studies.json) · [Index checks](test_index.py)

| Study | Question | Result within the model |
|---|---|---|
| [00 · One substrate](SOUP.md) | Does calling experience an activity add information? | On a singleton, a property and a self-relation translate losslessly. Their interpretation remains open. |
| [01 · A difference](EYE.md) | What can one bit tell us? | Two of four binary rules respond to the input. Reading the bit requires knowing the convention. |
| [02 · A chain of hosts](HOSTS.md) | Can a simulator infer a base reality? | An unfinished finite path admits a base, an infinite extension or a loop when unseen links are unrestricted. |
| [03 · The first response](GENESIS.md) | How little structure can sustain a new response? | Three states are necessary and sufficient for sensitivity on every continuation after onset. |
| [04 · Leaf and tree](BOUNDARY.md) | Can a part and its whole both qualify? | Among 262,144 rules with identical passive histories, 768 gain exactly one reciprocal pair from zero while retaining feedback across the whole. |
| [05 · Delayed observation](DELAYED.md) | When is a missed boundary recoverable? | Exact fixed and adaptive costs at three bits. A family with identical delayed maps and different feedback pairs from four bits onward. |
| [06 · Reversible frames](FRAMES.md) | What makes a part the same part a tick later? | One displayed rule admits every cycle partition. Resolving even the single-cycle question costs as much as full calibration in this family. |
| [07 · Mirror](MIRROR.md) | Can choices reveal a boundary without a body map? | Equal-time alternatives recover a clock split. Shared control can hide whether two parts affect each other. |
| [08 · Theseus](THESEUS.md) | Can a history single out one successor? | An exchange symmetry forbids a unique invariant choice. Local and joint feedback tests disagree during division. |
| [09 · Waking up](WAKING.md) | What can memory certify? | A finite reversible reader eventually loses a guaranteed activity signal. Fresh carriers inherit it exactly while it lasts. |
| [10 · Distance](DISTANCE.md) | Does faster contact imply faster correction? | With unequal menus, serial and overlapping questions can rank partners differently. Reversing all links preserves every round-trip time. |
| [11 · Preparation](preparation/README.md) | Can internal rehearsal substitute for acting? | Rehearsed routes transfer well to action. The student rarely solved goals omitted from rehearsal. Table search remained competitive. |
| [12 · The moral boundary](MORAL.md) | Why help a former partner? | 10 fixed or 9 adaptive offers identify behavior. Direct history and a mediated decision still agree on every external offer. |
| [13 · After separation](SEVERANCE.md) | Does helping persist after private returns stop? | Two learners pay equally often after a silent cut. Only one follows a changed request. Machine replay duplicates the training effect. |
| [14 · Paying a predicted cost](FORECAST.md) | Does accurate loss prediction imply effective help? | In 576 probes with a unique source under one bit flip, every shortest sensor subset leads to the wrong costly action. |
| [15 · Passage through a whirlpool](PASSAGE.md) | What survives when a visitor leaves? | Of 65,536 map pairs, 5,884 preserve some way to reveal an initial difference after every finite continuation. |
| [16 · Balance](BALANCE.md) | Can private choices reach a joint optimum? | 5,135 worlds allow it. In 2,548 every starting configuration and improvement order reaches one. |
| [17 · Exploration](EXPLORATION.md) | When should a shared lead redirect everyone? | At a four-round deadline, monitoring beats one meeting when free and loses when each report costs one unit. |
| [18 · Spherical memory](SPIN.md) | Where does memory persist? | A spherical reservoir beats one normalized control on noisy pairs. Explicit two-cue products win. Readout statistics persist across resets. |
| [19 · Vortex](VORTEX.md) | Can a cue remain readable while its interaction disappears? | Both identities decode perfectly at 32 ticks, yet pair accuracy is 24.22%. Reuniting them on the rim at 64 ticks restores 98.19%. |
| [20 · Daylight](PLANET.md) | Can a spinning sphere keep two cues in contact? | Tilting the axis from 0° to 30° leaves ten shared sites at half a turn. Pair accuracy rises from 25.83% to 93.80%. |
| [21 · Environmental intelligence](ADAPT.md) | Can a controller improve a frozen reader by changing how cues arrive? | Task and delay selection raises accuracy from 94.82% to 96.36%. A separately trained fixed specialist wins the follow-up. |
| [22 · The blind copy](BLIND.md) | Can a copier preserve an entire pattern while every single-site comparison looks independent? | Rule 150 preserves all 256 sources on eight sites. Any four output sites leave the first source bit unpredictable under uniform inputs. |
| [23 · The moving question](MOVING.md) | Can a display change what a reader learns? | Inverting the signal to preferences reverses all 64 outcomes while both readers recover 32 tables. Decoding before both updates restores every trajectory. |
| [24 · The force of understanding](FORCE.md) | When is it worth spending an action to learn the rule? | At four units a full display wins 13.28% of trials. Buying one reference bit raises this to 20.23%. Buying three at that price leaves too little control. |
| [25 · The compounding value of understanding](COMPOUND.md) | Which four comparisons best prepare a reader for a hidden goal? | All strategies tie on uniform static parity tasks. After a change, disjoint monitoring favors distributed measurements. Sharing endpoints removes that aggregate advantage. |
| [26 · The next measurement](POTENTIAL.md) | What does the gain from another comparison reveal? | Two readers start with 12 of 36 pairs and reach 22 or 28. The complete optimal advance curve determines the group sizes. |
| [27 · Equal perplexity, unequal control](PERPLEXITY.md) | Does equal average log loss imply equal decision value? | At 6/7 bits each, two instruments get 120 and 96 of 168 decisions right. Allowing abstention reverses the ranking when errors cost more than two wins. |

[Which claims survive the whirlpool analogy?](ARGUMENTS.md) compares the philosophical proposals with prior work, counterexamples and the limits of these experiments.

## Where the evidence ends

Every calculation above would give the same answer if physical interaction had no experiential aspect. These models test sensitivity, access and inference. **The link between those properties and subjective experience is the research problem.**

The project began as *One-bit eye* with a broader question. [How do you make something new out of nothing?](FRAMEWORK.md#what-counts-as-new) Here the candidate novelty is an individual perspective within one physical reality. The title refers to that problem. We propose no modification to Einstein's theories of relativity.
