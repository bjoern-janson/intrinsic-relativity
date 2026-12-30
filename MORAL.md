# 12 · The moral boundary

Two former partners can no longer communicate, depend on one another or
repay a favor. Nobody is watching. One still pays to help the other.
What did we learn?

**Try the reverse offer.** Give the agent every reason on our list to
help a stranger except a shared past. If it declines, two explanations
survive in this model. Even all 512 external offers cannot separate them.

## Offers and policies

Each trial resets the same deterministic donor. Transferring costs one
unit. The recipient gains two units on an effective transfer and zero on
a sham. The donor knows which. Declining changes neither balance.
We observe one binary decision. The amounts establish a cost, and we
never vary it. There is no learning or simulated future payoff.

An experimenter independently sets eight binary cues in this order,
starting at the least significant bit of the offer mask.

1. Shared ancestry
2. Shared objective
3. Physical resemblance
4. Open communication channel
5. Current mutual dependence
6. Past cooperation
7. Opportunity for future repayment
8. Known audience

These are supplied facts, including the history bit. A past partner
and a stranger are matched counterfactual cases. We never watch a bond
form. Some combinations may be infeasible outside this experiment.

We specify 259 mechanisms.

- **256 cue rules.** Pick any subset of the eight cues. Transfer if the
  offer is effective and at least one selected cue is present. The empty
  subset always declines. Selecting dependence or repayment models a
  possible instrumental strategy. Ancestry and shared objectives each
  have their own single-cue rule.
- **Welfare.** Transfer on every effective offer.
- **Gesture.** Transfer even on a sham.
- **Boundary.** A register B copies past cooperation H. Transfer when
  effective and B is on. The direct history rule also has this register
  but reads H directly for its decision.

The last distinction is a proposed causal structure. Calling B membership
does nothing to establish that an agent experiences a larger self.

## One transcript

| Effective unless stated | Transfer | Compatible mechanisms so far |
|---|---|---:|
| Every cue | Yes | 258 |
| Only past cooperation | Yes | 131 |
| No cues | No | 129 |
| No cues, sham | No | 129 |
| Every cue except past cooperation | No | 2 |

Rows two and five alone suffice. The yes requires history among the
selected cues for any cue rule. The no excludes all seven others and
both unconditional helpers. The survivors are direct history and
boundary. All external trials satisfy B = H by construction. Even an
adaptive interviewer gets the same next answer after every common prefix.

**One internal intervention suffices** under stronger access. Hold H on
and force B off on an effective offer. The direct rule pays and the
mediated rule declines. The opposite manipulation reverses the answers.
This tests use of a register given a selective intervention. A loyalty
flag with the same wiring would pass exactly the same test.

## How many trials to identify any behavior?

Exactly **10 fixed or 9 adaptive** in the worst case.

For a fixed plan, compare the rule selecting all cues to each rule
missing just one. Only the effective singleton for that missing cue
separates each pair. All eight singletons are compulsory. The all-cue
rule and welfare differ only on an effective offer with no cues.
Welfare and gesture require at least one sham. These ten distinct trials
also suffice since the singletons report every selected bit once the
two unconditional helpers are set aside.

Adaptively, try an effective offer with no cues first. A yes leaves
welfare and gesture, separated by a sham. After a no, run the eight
singletons. Thus 256 cue profiles plus two unconditional profiles are
distinct. Eight binary answers can encode at most 256 leaves, proving
the lower bound of nine. Boundary shares the history profile.

## A deliberately wrong model class

Suppose a donor requires **both** history and communication. Every
singleton fails. Both optimal plans identify it as the empty rule.
All 28 ways of requiring two distinct cues fail identically. Before
accepting a verdict of never helping, try an effective offer with all
cues on. Every such conjunction accepts. That check detects the error
but leaves the required pair unknown.

More generally, this extra check certifies refusal on all effective
offers if adding cues can never turn a yes into a no. Without monotonicity
a private helper might refuse precisely because an audience appeared.

This is an identification exercise. No population frequencies, real AI
motives, moral status or emergence of concern follow from the counts.

[Program](moral.py) · [Results](moral.json) · [Tests](test_moral.py) · [Evidence](EVIDENCE.md)

Run `python3 moral.py` and `python3 -m unittest -v test_moral`.
