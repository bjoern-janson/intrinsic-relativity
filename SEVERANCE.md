# 13 · After separation

Can a learner acquire a preference for helping one recipient without a
membership register? We tested a narrow version. A donor learns which
routes pay. We then remove the private return and change what the
recipient needs. Does the donor follow the request?

**Selective behavior emerged. A social interpretation remains optional.**
A machine paying the same bonuses in training produces the same choices.
Unlike [Study 12](MORAL.md), the favored route is learned. The candidate
representations, available routes and objective are supplied.

## First choice after the cut

Exact probabilities over the specified training histories, rounded to two decimals.

| What the learner remembers | Pays on the formerly best route | Delivers the newly requested resource |
|---|---:|---:|
| Resource sent | 96.24% | 0% |
| Whether resource matched request | 96.24% | 96.24% |
| Either, with exact zero return supplied | 0% | 0% |

These are unconditional probabilities. During training both learners saw
identical outcomes and would make identical choices on the old request.
The second learner has a supplied comparison operation. The experiment
cannot explain how it acquired that operation.

## Construction

A route is a stable address. The learner receives no flag saying who is
a partner. For each of three routes it tries resources 0 and 1 in each
of six rounds. Requests are always 0 during practice. Each send costs
one. A match delivers two to the recipient and also triggers a private
bonus of three if the route is live that round. Independent live
probabilities are 3/4, 1/4 and 0. The learner sees the net return on
its own send. The recipient's gain never enters the update.

Each learner averages gross bonus by route and a binary feature, either
resource or match. It sends the first resource with estimated bonus
strictly above cost, abstaining on ties with zero profit. Only one
resource can qualify here. There is no exploration after practice.
A return multiplier defaults to one. In the informed control we set it
to zero, supplying perfect knowledge and its correct use. Immediate
abstention is a consequence of that decision rule. No learner has to
interpret an announcement or discover the cut in this control.

Before the cut the probability of choosing to send on each route is
96.24%, 16.94% and 0%. Exactly the first route qualifies in 79.93%
of histories. Swapping the data across addresses moves the preference.
A non-social replay emits the same private payoff for each practice
action without any recipient. Both tables are unchanged.

## Why persistence ends

Let k count bonuses on a route in six rounds. The profitable action
has estimated gross return 3k/6. After a silent cut every further send
costs one and yields no bonus. After t such sends its estimate is
3k/(6+t). Hence the exact number of paid trials is

**max(0, 3k − 6)**, at most twelve here.

With request 1, all these sends help for the match learner and none help
for the action learner. A long history alone can prolong this behavior.
For n practice rounds the same argument gives max(0, 3k − n).

## Two donors

Pair two match learners with independent high-return histories. Each now
requests 1 from the other and chooses simultaneously. Both send on the
first silent trial with probability (3942/4096)², about 92.62%.
Each then gains one net. Either could have gained two by withholding
while the other sent. Incoming gifts are accounted separately from
returns on outgoing actions. A donor cannot influence the other's
future choices through its gifts here. This isolates the marginal cost
but rules out learning reciprocity. Practice used scripted recipients.

## Checks and limits

The main calculation groups histories by counts, weighting every count
by its binomial mass with denominator 4^18. The paired calculation
enumerates all 64 × 64 binary history pairs with denominator 4^12.
Tests separately enumerate four-sided draws and check stopping times.

These are results for a specified family of learners. There is no learned
self-representation, irreversible value change or evidence of subjective
concern. A stronger test would let the learner discover its own features,
verify its forecast of loss separately from its choice, and substitute
a different recipient at the same address.

[Program](severance.py) · [Exact weights](severance.json) · [Tests](test_severance.py)

Run `python3 severance.py` and `python3 -m unittest -v test_severance`.
