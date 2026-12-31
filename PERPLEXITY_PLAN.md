# Design note · matched prediction and control

Written before running the census. This is a local design note, not a public preregistration.

Give each observer n = 2k independent fair two-state lamps. A unit probe reveals whether two lamps agree. Fix the probes before seeing results. Compare a chain on k+1 lamps and k disjoint pairs. Both observe k binary outcomes. Use the same exact conditional predictor and give both a fresh uniformly selected unordered target pair from the full common set. They may toggle one of those lamps or do nothing. The objective is agreement. Score both guaranteed success and expected success with fair guessing when uncertain. Also count relations recovered beyond the probes. Charge no extra for inference.

Predictions: both have perplexity 2 per measured answer, 2 per individual lamp after probing, and equal joint uncertainty about all lamps. The chain unlocks k(k−1)/2 extra pair answers. Disjoint pairs unlock none. At k=3 expect 6 versus 3 guaranteed targets of 15, with 70% versus 60% expected success. A fixed target from a disjoint pair outside the chain should reverse the ranking.

Check every three-probe subset on six lamps by enumerating complete worlds, including redundant cycles. Derive a component formula. Compare predictions against enumeration on the fresh size k=4 for both designs. Include a scoring control on the same pair targets and an observation-cost control. Reject the equal-score claim for any benchmark that separates the two. No claims about subjective experience or language models.
