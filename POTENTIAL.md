# 26 · The next measurement

Two observers each know six relationships and can guarantee agreement on
12 of 36 possible pairs. One advance comparison takes the first to 22 and
the second to 28. **The complete sequence of optimal pair counts recovers
the group sizes.**

[Study 25](COMPOUND.md) tests maintenance after a disturbance. Here the
lamps stay fixed and the timing of the next measurement varies.
[Study 27](PERPLEXITY.md) asks what a prediction score captures in this setting.

[Design note](POTENTIAL_PLAN.md) · [Code](potential.py) · [Census](potential.json) · [Control tests](test_potential.py) · [Inverse tests](test_frontier.py)

The design note preceded the census. The scaled family and inverse problem below were developed after the initial census. No historical priority claim is made.

## Run

Python 3.10+ with the standard library. Run in this directory.

    python3 potential.py
    python3 -m unittest -v test_potential test_frontier

The first command prints the census stored in `potential.json`. Counts in the JSON are integers. Divide each curve entry and saved_total by total to obtain a probability and mean comparisons saved respectively. The search counts each unordered size profile once, without weighting by the number of labeled realizations. It does not estimate how frequent these profiles are in an external population.

## Model

There are n hidden, independent, fair binary lamps. A comparison reports whether two lamps agree. Every pair can be compared noiselessly for the same cost. A forest of prior comparisons partitions the lamps into connected groups. Within a group every relative orientation follows by traversing known edges. Complementing a whole group leaves every past observation intact. Thus c groups give 2^c compatible worlds, and a forest recorded n−c independent bits. All individual lamps remain fair.

A uniformly random set of m distinct lamps must be made equal with certainty. After measurements the controller chooses any subset to toggle for free. Only comparisons are charged. Every guarantee counts all compatible worlds and all possible answers. This is a question about the cost of information, with no energy or computation cost. The controller knows the protocol. It is not learning new physical laws.

## Timing matters

* Reactive budget. Reveal the target, then allow b fresh comparisons optimized for it.
* Advance budget. Spend b fresh comparisons before learning the target. Then act with no more observations. Optimize the number of target sets that can be solved for certain.

A target touching r groups needs exactly r−1 reactive comparisons. Connecting representatives suffices. Fewer comparisons leave at least two target groups disconnected on any decision path. Flipping one remaining component preserves every observation on that path but switches a required relative orientation, defeating a common action. This lower bound also covers adaptive probes and probes to outside lamps.

Let F(b) be the fraction of targets guaranteed with reactive budget b. With no prior record each target costs m−1. For a particular target of cost d, the budgets d through m−2 yield exactly m−1−d successes. Summing and taking means proves

    expected comparisons saved = sum of F(b) for b = 0,...,m−2
                               = m − E[number of groups touched]
                               = m − c + sum_i C(n−s_i,m)/C(n,m).

Here C is the binomial coefficient and s_i are group sizes. The last line counts absent groups. This links saved interventions and reachability under a fixed target distribution. It also shows why the area alone can lose budget-specific rankings.

## Minimal collision

Six comparisons on nine lamps can produce A = (5,2,2) or B = (4,4,1). Both leave eight possible worlds. Both solve 12/36 pairs immediately and 36/36 with one reactive probe. Joining groups a and b adds ab guaranteed pairs. The missing information in either join is exactly one fair bit. A can add at most 10 pairs and B can add 16. The gain counts logical consequences, not independent bits.

| Quantity | A | B |
|---|---:|---:|
| Pair targets after 0, 1, 2 optimal advance probes | 12, 22, 36 | 12, 28, 36 |
| Triple targets with 0, 1, 2 reactive probes | 10, 64, 84 | 8, 68, 84 |
| Mean probes saved per triple | 74/84 | 76/84 |
| Triples after one optimal advance probe | 35/84 | 56/84 |

For triples A leads now, B leads when another measurement is available. The comparison does not imply B is universally better. Multiply all group sizes by any positive integer t. Both profiles have the same number of groups and equal sums of squares, hence equal pair coverage. The one-step difference becomes 6t². Its fraction of all pairs tends to 4/27.

## Inverse result for pairs

Sort sizes s1 ≥ ... ≥ sc. Let R(b) be the optimal number of pair targets guaranteed after b advance comparisons. Define S_j as the sum of the j largest sizes. For 0 ≤ b < c,

    R(b) = C(S_(b+1),2) + sum over i>b+1 of C(s_i,2).

Proof. Each useful probe merges two components. Which components merge determines the coverage independently of the answer, so adaptivity cannot improve the maximum count. After b merges the largest j resulting groups can contain at most j+b original groups. Their combined size is bounded by the sum of the largest j+b original sizes. Merging the largest b+1 achieves all these prefix bounds simultaneously. This sorted vector therefore majorizes every competitor. The convex sum of C(size,2) is maximal there. Equivalently, moving a unit from a smaller positive group to a larger one strictly increases that sum.

For inversion, start at the first saturation R(c−1)=C(n,2), with S_c=n. For j=c down to 2,

    delta = R(j−1) − R(j−2) = s_j (S_j − s_j)
    s_j = (S_j − sqrt(S_j² − 4 delta)) / 2
    S_(j−1) = S_j − s_j.

The smaller root is forced because s_j ≤ S_j/2. The residual is s1. For A the last gain 14 recovers 2 from 9. The preceding gain 10 recovers 2 from 7, leaving 5. For B the last gain 8 recovers 1 from 9, then gain 16 splits 8 into 4 and 4.

This exact count curve determines sizes up to order. It cannot identify lamp labels, observed values, the original measurement tree, or subjective experience. Exact optimal performance at each budget is essential. No robustness to noisy estimates is claimed.

## Checks and boundaries

* The main census runs from 2 through 12 lamps. There are 270 profiles, 2,375 profile and target-size combinations and 7,557 comparisons matched on n, m and prior bits. Thirteen matched pairs of profiles have the same full reactive curve and different one-step advance gains. Seventy-nine have strict opposite rankings for immediate coverage and mean savings. The earliest of both types occurs at nine lamps. Minimality is within this setup.
* test_potential.py checks subset counts and useful bridges directly. It also examines labeled forests through six lamps. For the two nine-lamp examples it groups all 512 worlds by each initial record and searches the available binary probes and winning flip masks for pair and triple goals, independently of the component formula.
* test_frontier.py separately optimizes over all possible first merges by recursion and checks exact inversion on all 2,712 profiles from 2 to 20 lamps.
* If only the pair goal matters after the target is revealed, the equal reactive curves give equal operational value at every budget. If every target must be solved immediately, neither profile succeeds on every target. Changing costs, accessibility, noise, allowed actions or the target distribution can remove the stated comparisons.

The result concerns the organization of known relations under a supplied intervention menu. It does not measure a fundamental force, general intelligence, empirical LLM performance, or historical progress in physics.
