# 27 · Equal perplexity, unequal control

Two instruments score exactly the same average log loss on the same
binary target. One wins when both must act. The other wins when a mistake
costs more than two successes and both can abstain.

[Study 25](COMPOUND.md) compares connected and distributed measurements
under changing conditions. [Study 26](POTENTIAL.md) varies the budget.
Here we vary which predictions get scored and what a mistake costs.
The experiments use explicit finite populations. No language model or
physical apparatus was tested.

[Design note](PERPLEXITY_PLAN.md) · [Lamp code](lamps.py) · [Census](perplexity.json) · [Noisy channels](same_target.py) · [Tests](test_perplexity.py)

## Reproduce

Run from this directory with Python 3.10+ and the standard library.

    python3 lamps.py
    python3 same_target.py
    python3 -m unittest -v test_perplexity

The design note records the local pre-run design for the lamps. The larger census, same-degree comparison, particular price rule and second experiment are exploratory. `perplexity.json` records the lamp outputs. `same_target.py` computes the second test directly with fractions. Tests check all census entries and use a separate direct action oracle at four and six lamps.

## 1. Measure the reach of a set of observations

A probe says whether two hidden binary lamps agree. Independent fair initial states. A controller chooses a fixed list of probes, sees the answers and then receives a uniformly random unordered pair, including previously measured pairs. It must leave the pair alone or flip one lamp to make them match. Both controllers use optimal decisions and count only probes against the budget.

Compare a chain and disjoint pairs, each with k probes on 2k lamps. With six lamps the chain probes 01, 12, 23. The matching probes 01, 23, 45.

Each connected component can be complemented independently without changing the report. Relative states within a component follow by traversing the measured edges. Thus c components leave exactly 2^c worlds. Every lamp remains fair. A target within one component is solved exactly. Across components both relative states remain equally likely. The number of guaranteed targets is the sum of s(s−1)/2 over component sizes s.

Both designs are forests. They yield k independent fair answers and leave k bits of joint uncertainty. Each has perplexity 2 per probe answer and per individual lamp. The joint distributions differ even though their entropies agree.

| Lamps | Guaranteed, chain | Guaranteed, matching | Expected success, chain vs matching |
|---|---:|---:|---:|
| 4 | 3/6 | 2/6 | 75% vs 66.67% |
| 6 | 6/15 | 3/15 | 70% vs 60% |
| 8 | 10/28 | 4/28 | 67.86% vs 57.14% |

The chain guarantees k(k+1)/2 pairs and the matching k. Their ratio (k+1)/2 grows without bound, while the expected accuracy difference (k−1)/(4(2k−1)) approaches only 1/8. The unit matters. The six-lamp result includes three extra relations versus zero beyond those measured.

The census covers 15 + 455 + 20,475 distinct probe sets across every world of sizes 4, 6 and 8. It includes cycles. At eight lamps, two five-probe forests with identical per-lamp degrees guarantee 11 versus 9 pairs. Their component sizes are (5,2,1) and (4,3,1).

### Where the advantage disappears

* Score pair prediction directly. For guaranteed fraction r, average binary log loss is 1−r bits and perplexity is 2^(1−r). Therefore success is 1−log2(PPL)/2. Here the task-aligned metric predicts success exactly.
* Request only pair 45 on six lamps. Matching wins 100% to 50%.
* Charge one extra unit for each repeated endpoint use. With budget three the chain prefix can afford two probes and the matching three. Both win 60%. This compares the two fixed lists, without optimizing over redesigns.

## 2. Make the prediction target identical to the action target

The harder follow-up uses 168 equally weighted worlds. Each has an independent fair mismatch bit Y, a visible mode (seven options), and a hidden noise seed (twelve options). An instrument reports the mode and a noisy copy of Y. Both get one reading, know their own error rates, and use exact conditional probabilities. Each is evaluated on Y in every world. A decision of 1 toggles one lamp, correcting a mismatch. A decision of 0 leaves the lamps alone. Their evidence differs. There is no separate training sample.

* Steady flips the bit for 3 of 12 seeds in four modes and 4 of 12 in three modes.
* Intermittent is exact in one mode and flips for 6 of 12 seeds in six modes.

Write h for binary entropy in bits. Steady's loss is (4h(1/4)+3h(1/3))/7 = 6/7. Intermittent's is (0+6)/7. Both give the observed sequence a product of correct-label probabilities of exactly 2^(−144). Perplexity is 2^(6/7). Counting exact fractions avoids a floating-point tie.

Choosing the most likely answer gives 120 versus 96 correct decisions out of 168. Now allow abstention for 0 and pay +1 for success and −c for error. Let [z]+ mean max(z,0). Average net values for c ≥ 0 are

    steady        ([3−c]+ + [2−c]+) / 7
    intermittent  (1 + 3[1−c]+) / 7

They tie at c=2. Steady wins for 0≤c<2. Intermittent wins for c>2. The code checks the full formulas at 101 prices. The exact equality at c=2 is separate from the identical log losses.

## 3. How large could the binary accuracy gap be?

For exact posteriors, let p in [0,1/2] be the smaller conditional probability. The optimal error is e=E[p] and log loss is H=E[h(p)]. The chord bound and concavity give 2e ≤ H ≤ h(e). Hence two such observers at equal H differ in accuracy by at most H/2 − h_inverse(H), using the lower branch. Put H=h(p). Differentiating h(p)/2−p gives a maximum at p=1/5, or 0.1609640474. This is attainable in a probability model by comparing constant error 1/5 with perfect revelation mixed with fair uncertainty of weight h(1/5). The latter uses a real mixing weight. The finite example reaches 1/7.

These are applications of known entropy–error bounds. See [Feder and Merhav (1994)](https://cris.tau.ac.il/en/publications/relations-between-entropy-and-error-probability-2/). No priority claim. The bound assumes binary exact posterior forecasts and optimal forced decisions. It does not bound arbitrary model scores, long-horizon tasks, or physical intelligence.

## Interpretation

An average loss can hide the distribution of confidence. Preserve conditional forecasts and report a reward curve when the cost of error varies. With identical posterior probabilities for every case and the same actions and utilities, the optimal one-step expected value must agree. These experiments answer a narrower question than whether perplexity tracks language-model progress. They leave the laws, utility, channels and prior supplied.
