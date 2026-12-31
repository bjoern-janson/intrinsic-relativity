# 16 · Can everyone find the same optimum?

Four whirlpools occupy a common medium. Suppose there is a configuration
in which the whole remains viable and every individual does as well as
it possibly can. Is that configuration an attractor under private choice?

**Sometimes.** Even when the final rewards are identical, the rewards
available on the way can decide whether anyone takes the first step.

## Two worlds with the same destination

Four agents can each pay two units to contribute. The shared system
passes its viability test when all four contribute. Compare two ways of
delivering twelve units to each person at completion.

- **All at once.** Each receives twelve only when the fourth joins.
  Starting from zero, the first mover would lose two. Nobody moves.
  Starting from three, the fourth may join or one of the three may
  withdraw first, after which the remaining contributions unravel.
- **In stages.** Each contribution immediately gives everyone three.
  Adding one's own contribution always gains one net. Every starting
  state reaches four and a single withdrawal repairs itself.

In both cases everyone gets ten at completion, their individual maximum.
The first example uses a bonus outside the census range to match final
returns exactly. Both start from the same zero payoff. Intermediate
returns change the game. Neither agent population needs a collective
objective. The model supplies the shared consequences.

## Rules and commitments

Each of four labeled agents chooses 0 or 1. Let n be the number of
contributors. Each agent i receives

    u_i(x) = m n + B [n ≥ k] − c_i x_i.

The collective score is binary, viability at n ≥ k. Each agent compares
only its current payoff with its payoff after flipping its own bit,
holding others fixed. One strictly profitable switch occurs at a time.
Ties stay put. Enumerate every order of eligible moves until none remain.
The agents have exact private counterfactual access. There is no learning,
bargaining, anticipation, adaptation of preferences or representation of
the collective score in the decision rule.

**Balance** requires viability and strictly positive payoff for every
agent relative to all off. **Joint optimum** additionally requires each
agent's maximum across all 16 configurations, with no averaging or
compensation. The binary viability threshold is our chosen proxy for the
whole's interest. Other choices can change the results.

## Census

Costs independently range over 1, 2, 3. Marginal benefits range from
0 to 4, bonuses from 0 to 5 and thresholds from 1 to 4, all integers.
Count each labeled parameter tuple once, including payoff duplicates.
These counts describe this grid. They are no estimate of real societies.

| Property of a world | Out of 9,720 |
|---|---:|
| Some balanced configuration exists | 8,748 |
| Some balanced configuration permits no profitable switch | 8,263 |
| Some stable balance recovers balance after every single flip, every order | 5,909 |
| Some stable balance always recovers the identical configuration | 3,073 |
| Balance reached from zero | 5,293 |
| Balance reached from every start under every order | 5,051 |
| Joint optimum exists | 5,135 |
| Joint optimum reached from every start under every order | 2,548 |

These rows answer separate questions. In 2,558 worlds at least one
starting state can lead to either balance or failure depending on order.
No such ambiguity occurs at zero under these rules.

Recovery allows a change of roles. For example, with costs two, m = 0,
B = 4 and k = 1, any single contributor is a stable balance. After
forcing the contributor off, any of the four can fill the role. The
function returns reliably while the individual assignment can change.

## An exact test from zero

Order costs from smallest to largest, starting at index one. For any
number of agents with positive costs, nonnegative m and B, and a
threshold k between one and the population size, balance from zero
under every allowed order occurs exactly when

1. At least k−1 agents have cost strictly below m.
2. At least k agents have cost strictly below m+B.

Before the pivotal contribution each entrant must gain from m alone.
Those entrants never want to leave. If condition one fails, no order
reaches the threshold. At k−1 any remaining agent below m+B can cross.
If none exists the threshold is unreachable. The pivotal entrant gains
strictly and will stay while pivotal. Later entrants must cost less than
m. If the pivotal entrant then leaves, at least k profitable contributors
remain. All agents finish strictly above zero. The same proof covers
k = 1 with no preliminary entrants.

In the 1,458 grid worlds with m = 0 and k > 1, **665 have stable balance
and zero reach it from zero**. None guarantees recovery after every
single flip. At a stable balance exactly k pay because excess contributors
would leave. Remove one and another can leave before the loss is repaired.
This gives a path to zero even if a repair was available.

## Verification and limits

The exact potential is m n + B [n ≥ k] minus total costs. A unilateral
change shifts it by exactly the moving agent's gain. Every allowed path
therefore terminates within 15 moves. This is the standard
[potential game](https://doi.org/10.1006/game.1996.0044) argument.
The potential is a proof device. It need not equal total welfare.

The program propagates reachable stable endpoints along payoff-improving
edges. Tests independently compute endpoints in descending potential
order, verify individual maxima and check the zero-start criterion on
every parameter tuple. A forced flip changes one action once, then
ordinary dynamics resume. Repeated shocks, simultaneous moves and
coordination are outside the guarantee.

This tests a fixed-interest version of the whirlpool proposal.
No conclusion follows about whether unity creates moral obligation,
whether a state good for all exists in nature, or whether agents would
discover the payoff structure on their own.

[Program](balance.py) · [Counts](balance.json) · [Checks](test_balance.py)

Run `python3 balance.py` and `python3 -m unittest -v test_balance`.
