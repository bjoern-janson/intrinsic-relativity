# 06 · Who says it is the same part a tick later?

[Framework](FRAMEWORK.md) · [Code](frames.py) · [Results](frames.json) · [Checks](test_frames.py)

**Give a reader the entire reversible transition table, every trajectory, and a correct name for each one-bit intervention at the starting state. Can the reader tell whether the parts form one feedback group?**

No, if the state display is lossless but its alignment with physical channels away from the start is unknown. We can make every partition of n labelled channels compatible with exactly the same displayed dynamics, for n ≥ 3. This is a result about the local graph from [Study 04](BOUNDARY.md). A graph group is a candidate unit, never an observed subject.

## First rule out the old explanation

[Study 05](DELAYED.md) erased a transient. Its baseline 000 → 111 → 111 cannot occur under a permutation because two different states have the same successor. Use 000 ↔ 111 instead. Keep the requirements of a strongly connected graph at both states, zero reciprocal pairs at 000 and one at 111.

Of the 720 permutations of the other six states, six qualify. They all have period ten and distinct two-step tables. In this small class the full two-step map in calibrated coordinates even identifies the rule. More generally, if F is bijective, the complete maps at delays two and three in the same coordinates give F by composing the third power with the inverse of the second.

We therefore change the question. Give the reader *every* delay, including tick one. Withdraw just the guarantee that a bit in one region of state space refers to the same physical part in another. The family below drops Study 05's formation promise. Its target is the grouping at a specified state.

## A machine you can check by hand

Use three bits CBA, with A on the right. The reader always sees every bit invert. In both implementations the baseline jumps between 000 and 111. Flip A at 000 and both displays show 001 → 110.

| Preparation | Physical next state, machine I | Physical next state, machine II | Displayed next state, either |
|---|---|---|---|
| 000 | 111 | 111 | 111 |
| 001 | 110 | 101 | 110 |
| 010 | 101 | 011 | 101 |
| 100 | 011 | 110 | 011 |

Machine I displays physical states directly. Machine II displays 101 as 110, 011 as 101, and 110 as 011, leaving every other state alone. Reverse the four physical transitions in the table to obtain the other four. Both machines undo themselves in two ticks.

Compare each perturbed output with 111. In I a flip of A affects A, and similarly for B and C. In II a flip of A affects B, B affects C, and C affects A. The local graphs give three singleton groups versus one cycle. The complete **displayed** transition table is identical. A physical flip of A at 111 exposes the difference immediately, since I displays 110 and II displays 011.

## Construction for any partition

The substrate in this model includes a privileged set of physical bit flips. We supply that structure to the experimenter and withhold part of it from the reader. A display is a passive bijection of state descriptions. Its implementation is outside the system being classified.

Write U for all ones, eᵢ for a single one at i, and D(x) = U XOR x. Pick any permutation σ of the n channels. Define the display P by

- P(U XOR e_{σ(i)}) = U XOR eᵢ for each i,
- P(x) = x everywhere else.

The physical update is F = P⁻¹ ∘ D ∘ P. Consequently P ∘ F = D ∘ P and F² is the identity. Even an observer allowed to prepare every *displayed* state and inspect the full output never sees a difference across σ. An observer allowed to prepare arbitrary *physically labelled* states has a stronger instrument.

For n ≥ 3 no state with a single one can also have a single zero. The display fixes 0, U and every eᵢ. It preserves the number of ones everywhere, hence distances to both baselines. Yet

$$
F(0) = U, \qquad F(e_i) = U \oplus e_{\sigma(i)}.
$$

Draw an edge i → j when flipping i changes output j. At zero this gives exactly σ. At U it gives the inverse permutation, with the same cycle blocks. Take the strongly connected components including isolated self-loops. To realize any partition, arrange each block in a cycle. For n ≤ 2, fixing both baselines and every eᵢ already fixes every state, making three minimal for this display ambiguity.

**How small a recoding?** For a single n-cycle only n of the 2^n state names move. For a transposition only two move, the minimum for a nonidentity bijection. The fraction of renamed states can approach zero even when the inferred grouping goes from all singletons to one block.

| Bits | Displays checked | Distinct partitions | One cycle | Individual flips | Reference vectors |
|---:|---:|---:|---:|---:|---:|
| 3 | 6 | 5 | 2 | 2 | 2 |
| 4 | 24 | 15 | 6 | 3 | 2 |
| 5 | 120 | 52 | 24 | 4 | 3 |
| 6 | 720 | 203 | 120 | 5 | 3 |
| 7 | 5,040 | 877 | 720 | 6 | 3 |

## The cost of identifying even one bit of the answer

Consider just the yes/no question “Is the local graph a single cycle?” Within this family the exact deterministic worst-case cost is the same as for recovering all of σ, even if queries are adaptive. The two instruments below provide different amounts of information per query.

### Individual physical flips · n − 1 trials

Reset to U, flip physical channel j and read the display immediately. The missing displayed index is σ⁻¹(j). After n − 1 distinct flips the remaining match follows by elimination.

For necessity, follow any strategy on a single n-cycle. If two physical indices j and k are unqueried, exchange these two output labels of σ. All answers so far remain unchanged, so the adaptive strategy follows the same path. Exchanging the destinations of two incoming edges of a cycle cuts it into two cycles. The yes/no answer has changed.

### Physical distance references · ceil(log₂ n) vectors

Choose a physically labelled reference mask. The instrument returns the vector of physical Hamming distances from that reference to all n states displayed with one zero, in display order. This requires an external distance standard. One vector contains n readings.

If the mask has weight w, its distance to a state missing j is n − w + 1 when the mask contains j, and n − w − 1 otherwise. Use one mask per binary digit of the physical index. The vector entries then reveal σ(i) bit by bit for all i simultaneously.

With fewer masks, two physical indices have identical membership signatures. Swap their destinations as above on a single-cycle transcript. All vectors remain identical and the cycle splits. This is the separating-system argument, applied to this instrument.

## What survives a change of description?

A passive recoding of one device cannot physically join its parts. If the physical flip operations travel with the recoding, their displayed versions become P ∘ flipᵢ ∘ P⁻¹. Treating them as ordinary visible bit flips everywhere silently changes the experiment. Two differently wired devices can then fit the same observations.

There is a positive control. A bijection preserving all one-bit adjacencies preserves all shortest-path distances on the finite cube. After offsetting the image of zero, it permutes the unit vectors. Distances to zero and those vectors determine every coordinate, so this one permutation applies globally. Local feedback groups then agree up to that global renaming.

There is also a temporal limitation. The arrows at zero come from separate trials. At U their direction reverses. A pulse returns to its own channel after two ticks, even when the one-step graph is a long cycle. A cycle in this graph alone cannot establish sustained circulation.

**Consequence for witnessing.** A proposal cannot both infer a unique partition from the abstract reversible state transitions alone and always agree with physical one-step cycle groups. It must specify what makes a channel the same part across contexts, give up agreement with that criterion, or leave multiple assignments open. The argument does not force any particular number of experiences. It also leaves open whether the physically privileged bit decomposition can itself be justified.

[Complete invariant and partial calibration](INVARIANTS.md) gives the general reversible classification and the exact set of compatible partitions after any subset of individual flip queries.

## Prior work and verification

[Isomorphic Boolean networks and dense interaction graphs](https://arxiv.org/abs/2105.01914) studies the variation of interaction graphs under state isomorphism. [Integrated Information Theory and Isomorphic Feed-Forward Philosophical Zombies](https://arxiv.org/abs/1908.09621) discusses relabelling and feedback in a consciousness context. [On separating systems of a finite set](https://www.sciencedirect.com/science/article/pii/S0021980066800248) concerns the combinatorial calibration problem. The broad objection to representation-dependent feedback has precedents. The specific comparison here joins fixed starting interventions, weight preservation, all cycle partitions and two exact calibration costs. No priority claim is made.

Run `python3 frames.py` and `python3 -m unittest -v` at the repository root. The program regenerates [frames.json](frames.json). Tests enumerate the family through seven bits, compare both local graphs with an independent cycle decomposition, check the two-tick identity on every state, and verify swap obstructions and the three-bit adjacency control. The general claims use the proofs above.
