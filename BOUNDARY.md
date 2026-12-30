# 04 · When does a leaf become a unit within a tree?

[Intrinsic Relativity](README.md) · [Framework](FRAMEWORK.md) · [Code](boundary.py) · [Tests](test_boundary.py)

A leaf can acquire internal organization while remaining part of the tree. Can a rule for finding units recognize both at once? The relevant comparison is between a leaf and the *rest* of the tree. Counting a leaf and the tree as disjoint things would assume the wrong geometry from the start.

In a plant, a boundary region forms as a lateral organ develops at the shoot apex. See [Beyond the Divide](https://pmc.ncbi.nlm.nih.gov/articles/PMC4673312/). We borrow the question of nested organization. The systems below are Boolean thought experiments. They make no predictions about plant development or experience.

## A boundary appears without a change of law

Consider a fixed update rule on three bits. Read each state as CBA, with A on the right. Every input state has exactly one successor.

| Current | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
|---|---|---|---|---|---|---|---|---|
| Next | 111 | 101 | 011 | 110 | 110 | 010 | 101 | 111 |

The undisturbed system goes from 000 to 111 and stays there. We test every pair and the triple at each state. No pair is designated in advance.

**Test for internal feedback.** Start two copies at the same state. Flip just bit i in one copy. Draw an arrow from i to j if, after one tick, bit j differs between the copies. Repeat from the original baseline for each i. Accept a group of at least two bits when each member can reach every other along arrows within the group. In graph terms we keep all strongly connected induced subgraphs, including nonmaximal ones.

| Baseline | Flip A affects | Flip B affects | Flip C affects | Accepted groups |
|---|---|---|---|---|
| 000 | B | C | A | ABC |
| 111 | B | A and C | A | AB, ABC |

At the first update B gains an effect on A. The original three-way loop survives. The smaller loop is now visible within it and persists on the unperturbed trajectory. Permuting the bit names carries the selected pair along with it.

The arrows summarize separate interventions around one baseline. Composing arrows need not predict a perturbation's actual path through a nonlinear system. Here a separate intervention confirms a working loop. Hold C at 1 after every tick and flip A at 111. The state alternates between 110 and 101. The disturbance travels back and forth inside AB.

**Test for autonomy.** Can we predict the next AB from the current AB alone across all preparations? No. Compare 111 with 011. Both have AB = 11, yet the next AB is 11 in one case and 10 in the other. In the language of [recoverability](FRAMEWORK.md#what-relative-means-mathematically), the same local record requires different answers.

Thus a candidate principle that counts every internal feedback group admits AB. A principle that also requires autonomy excludes it. In fact, a proper subgroup of a strongly connected whole must have an incoming edge across its boundary. The flip establishing that edge immediately defeats exact autonomy at that horizon. Demanding both would rule out every such nested case by definition.

## Which pair depends on when we look

Reset to 111, flip once, evolve freely, and read only the endpoint after h ticks. No repeated interventions or intermediate observations enter each comparison.

| Delay h | Feedback groups detected |
|---:|---|
| 1 | AB, ABC |
| 2 | BC |
| 3 | AC |
| 4 | None |

At four ticks the baseline and all three single-bit perturbations return to their own starting states. The response is purely diagonal. A reader sampling only at that delay misses every cross-effect. A reader retaining the intermediate trajectory still has the one-tick evidence. This is a failure of invariance under temporal sampling. It does not show that the underlying system disintegrates or that experience moves between pairs.

## Exhaustive comparison

Hold the *entire passive trajectory* fixed at 000 → 111 → 111 → … . Each of the six remaining rows independently chooses one of eight outputs. There are 262,144 labelled rules.

The three single-flip neighbors of 000 and the three of 111 are disjoint and cover the six free rows. Since the baseline output at both points is 111, each response mask uniquely fixes its row by XOR with 111. Therefore all 512 response graphs at each baseline can be paired freely.

| Reciprocal pairs inside a strongly connected triple | Graphs per baseline |
|---|---:|
| Triple fails | 368 |
| Zero | 16 |
| One | 48 |
| Two | 72 |
| Three | 8 |

Exactly 16 × 48 = **768** rules go from no reciprocal pair to exactly one while retaining the whole. The 72 graphs with two pairs allow overlapping assignments. For example, AB and BC can each qualify while sharing B. The criterion allows this overlap without deciding whether it has experiential meaning.

Among the 768 selected rules, repeat the endpoint test at 111. Count whether the original pair and the triple still qualify. Other pairs may also qualify.

| Delay | Both | Only original pair | Only triple | Neither |
|---:|---:|---:|---:|---:|
| 1 | 768 | 0 | 0 | 0 |
| 2 | 48 | 48 | 96 | 576 |
| 3 | 48 | 24 | 60 | 636 |
| 4 | 180 | 12 | 6 | 570 |

These are counts under a declared enumeration. They give no frequencies for physical systems.

## Control · One register or two?

Before treating a variable as a part, check whether it can be perturbed separately. Five devices show the same repeating 00, 11 sequence if left alone. At 00, set the indicated channels high. Read immediately and again one tick later. Each column starts fresh.

| Device | Raise right | Raise both |
|---|---|---|
| Two names for one toggling bit | 11 → 00 | 11 → 00 |
| Two separate inverters | 01 → 10 | 11 → 00 |
| Two registers overwritten by a shared alternating clock | 01 → 11 | 11 → 11 |
| Exchange the two values and invert both | 01 → 01 | 11 → 00 |
| Both outputs equal NAND of the two inputs | 01 → 11 | 11 → 00 |

The clock supplies an external phase that the writes cannot alter. Raising either alias sets the same register. The script also checks no write and raising only the left channel. A single write separates the alias under this interface, but the clock and NAND still agree. A joint write separates those two. Under a different interface two registers could be forced to accept identical writes. Failure to separate them would then be inconclusive.

For comparison the two-bit census fixes 00 → 11 → 00 and varies the remaining two rows over all 16 choices. Here dependence is **global**. Each direction may be demonstrated at a different starting state. Nine rules exhibit mutual dependence at one tick. Only four still exhibit it at two ticks. The exchange-and-invert rule becomes the identity after two ticks.

## Scope and reproduction

Three questions gave different answers. Can the parts be written separately? Do they participate in a feedback loop? Does their next state depend on their surroundings? None supplies an independent observation of a witness. Any proposed link from feedback to subjective unity now has to explain the choice of timescale, allowed interventions and treatment of overlap.

The model supplies the bits, the clock and the allowed flips. It discovers a grouping relative to those choices. It does not derive elementary parts from an undivided substrate.

Run `python3 boundary.py` and `python3 -m unittest -v`. The main census factors the search by response graph. The independent test enumerates all 262,144 tables directly and checks every internal cut for an outgoing edge. It compares the exact selected rule set and all four delay counts. Further checks cover all six coordinate permutations, clamping, alias controls and the two-bit census.
