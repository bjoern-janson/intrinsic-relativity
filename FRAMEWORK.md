# From one physical reality to many perspectives

[Evidence, limits and prior work](EVIDENCE.md) · [Arguments and counterexamples](ARGUMENTS.md)

[Intrinsic Relativity](README.md) · [Studies](studies.json)

[How to identify a unit](#from-records-to-physical-units) · [When knowledge changes an action](#from-recovery-to-control)

## The proposal

Take a whirlpool. It has a location and a history. Water moves through it. A second whirlpool can form in the same water. The fact that there is one ocean settles very little about how many whirlpools exist.

The analogy gives us a question about individuation. It gives us no test for whether a whirlpool experiences anything.

We call the underlying physical reality the **base substrate**. A local world can have its own apparent laws and boundaries while sharing that substrate with its host. The motivating thought experiment places us inside such a simulation. The finite proofs also apply to ordinary devices.

**Working hypothesis.** Witnessing is intrinsic to physical interaction. In the strongest reading every interaction has an experiential aspect. Intelligence, verbal report and a model of oneself are unnecessary on this account. Whether a rock, a person or a running simulation forms one unified witness is a further question. Counting interactions alone supplies no rule for grouping them.

## What stays after an encounter?

Imagine an object passing through the whirlpool. It participates in the flow while present. A fragment might remain in circulation for the life of the whirlpool. Even after all its material leaves, the changed current might steer the next object differently.

**Historical organization hypothesis.** A process may remain recognizable partly through the consequences of its encounters that still shape what it does next. [Study 15](PASSAGE.md) separates participation, material retention and changed future response. It asks which later encounters reveal or erase a difference. Membership in a self remains a separate question.

## Terms that do different jobs

| Term | Meaning here | How we use it |
|---|---|---|
| Witnessing | The hypothesized experiential aspect of interaction, originally called *seeing* | Philosophical premise |
| Witness | A unified point of view | What would individuate one remains open |
| Observer | A specified way of reading a system | Determines which histories look identical |
| Sensitivity | Changing a controlled input can change a response with the starting state fixed | Compare two trials |
| Recoverability | The available record determines the answer to a specified question | Look for two compatible histories with different answers |
| Instantiation | A particular realization of a structure in a host | A description by itself does not establish a separate realization |

In Study 03 the host witnesses a system at its inception by stipulation. A passive read changes no modeled state. The study also allows the system to change without discriminating its inputs. These assumptions play different roles. Neither establishes that the host's observation brought the system into existence.

## What relative means mathematically

Fix a nonempty set H of allowed histories. A reader gets a record r(h) of history h and wants to answer q(h). Exact recovery is possible precisely when

$$
r(h)=r(h') \implies q(h)=q(h') \qquad \text{for all } h,h' \in H.
$$

A decoder must return one answer per record. Conversely, when every compatible history agrees, assign that common answer to the record. This proves both directions.

The [example](example.py) uses one transition as a history. The question is the last input. A final-state reader merges two histories with different inputs. A transition reader separates them. If we include the initial step from A, even that richer reader fails because both inputs lead to B. Changing the allowed histories matters as much as changing the reader.

The same test explains why [Study 02](HOSTS.md) cannot identify a base. The question concerns the whole chain. The record contains only an open segment. Different completions agree on every inspected link.

## From records to physical units

The [identifiability framework](IDENTIFIABILITY.md) lifts the decoder test to whole experimental protocols. It keeps all answers compatible with a record, so a reader can identify part of a boundary even when its full extent remains open. It distinguishes answers that several readers can each establish independently from answers they can establish by pooling observations.

An interaction occurrence is an event in one history. A response graph summarizes comparisons across alternative histories. A witness is a proposed subject of experience. The calculations concern the first two. Assigning a subject requires a further principle.

## What counts as new?

Fold a sheet of paper and open it again. The crease is new to the sheet. The ability to hold a crease was there before the fold. A reader who first notices an old crease has acquired something else again.

The original question was *How do you make something new out of nothing?* Any executable model already supplies rules. We can investigate **local absence** by naming what was missing, the conditions under which it can appear and the resources supplied to make that happen.

In [Study 03](GENESIS.md), the first response is new in the machine's history. The ability is already encoded in rows B and C before the machine reaches them. The open question is which sense of novelty, if any, describes the formation of a witness.

## What could make a part a unit?

A [separate control in Study 04](BOUNDARY.md#control--one-register-or-two) compares two names for one register with two independently writable registers. Their passive histories can agree forever. A write to one channel separates them under the stated interface. That intervention identifies a difference in storage. Equating it with a difference in experience would require another premise.

Consider two candidate principles. One accepts every group with internal feedback. The other requires such a group to determine its own next state as well. In the leaf example a pair qualifies under the first and fails under the second. Requiring exact autonomy would exclude every proper subgroup of a strongly connected whole at the same timescale. This matters if a leaf and its tree can both be units.

Both principles also need a choice of observation delay. With the full dynamics held fixed, the example yields three different pairs across three delays. A proposal for an intrinsic witness boundary must justify its preferred scale or explain how it combines evidence across scales.

## Is a missing boundary gone or hidden?

[Study 05](DELAYED.md) separates three claims. A pair can be absent from a delayed response graph, inferable from a collection of delayed experiments, or impossible to recover without a different intervention. All three are relative to a target, a class of possible mechanisms and a specified instrument.

For the three-bit promise, no original pair appears at every delay, yet every original pair is identifiable. In the larger construction any rule for counting units that depends on which coordinates form the pair needs more evidence than the entire collection of delayed maps can provide. This limits a reader's ability to locate a proposed unit. It leaves the experiential interpretation undecided.

## Can the reader identify the parts themselves?

In [Study 06](FRAMES.md), even a complete reversible transition table leaves every cycle partition possible when the reader lacks a calibrated map between displayed and physical channels. This differs from a missing tick. The entire displayed history agrees. What differs is the intervention that counts as changing the same physical part in two contexts.

A candidate criterion should specify which changes in description must preserve its answer. If a reader renames states, the intervention operators must be translated too. Otherwise the reader can manufacture a feedback group by changing the display. This constraint can reject a proposed inference without identifying the correct witness boundary.

## Invariance and access

A scalar criterion should agree on isomorphic descriptions of the
dynamics and the specified interventions. A partition of named parts
should move with those names. Recoverability then asks a second question.
Could physically different structures fit the same observations and
give different answers? [The reversible case](INVARIANTS.md) shows how
to compute both the display invariant and the partial information about
channel groups. This program evaluates criteria. It leaves open which
criterion, if any, individuates a witness.

## When the reader selects the next probe

[Study 23](MOVING.md) separates the record used to identify a world from
the history used to choose the next experiment. Evaluate both the final
fraction of successes and which individual cases succeeded.

An observation can change the preference that selects the next probe.
The controller's update rule stays fixed.

## From recovery to control

Fix a goal $g$, a remaining budget $b$ and a record $r$ that includes
everything the reader knows, including the goal. Let $H(r)$ be the
nonempty set of histories compatible with that record.
Let $W(h,g,b)$ be the set of affordable actions that would achieve the
goal in history $h$. A reader can guarantee success from this record
with one decision exactly when

$$
\bigcap_{h\in H(r)} W(h,g,b) \ne \varnothing.
$$

The reader must choose the same action whenever it sees the same record.
That action must work in every compatible history. Conversely, any member
of the intersection does the job. For a fixed finite protocol the action
can be a whole contingent plan, provided it branches only on available
observations and meets the budget on every branch.

This includes exact recovery as a special case. Let the action be reporting
an answer and the only winning report be $q(h)$. The intersection is nonempty
precisely when all compatible histories agree on that answer.

For an example in the other direction, the record “these lamps differ”
leaves two states, 01 and 10. Flipping the first lamp makes them agree
in both states. Making both dark requires opposite choices. Even perfect
state information would fail to make 11 dark with a single lamp flip.
These are three separate questions about evidence, a common action and
physical feasibility.

### When certainty is too demanding

Fix probabilities over histories and a payoff. For one decision with a
known goal and a finite menu $A_b$ of affordable actions, write

$$
V(r,g,b) = \max_{a\in A_b} \mathbb E[u(h,g,a)\mid r,g].
$$

A free passive reading cannot reduce optimal expected value on average
when the reader can ignore it. The old policy is still available.
A purchased reading changes the budget. For a fixed-price probe $e$
with outcome $Y$ and price $c\le b$, compare

$$
\mathbb E[V((r,Y),g,b-c)\mid r,g,e] - V(r,g,b).
$$

Here $V((r,Y),g,b-c)$ uses the posterior for the chosen probe $e$. This expression
assumes a passive probe apart from its cost. If the probe changes the
world, include the transition in the model. If the goal is revealed
later, choose the probe without conditioning on the hidden goal.

### What the studies resolve

| Change just one condition | Consequence in the model |
|---|---|
| Price of a reference reading, [24](FORCE.md) | With four units, the full display alone scores 13.28%. Purchasing one reference bit raises success to 20.23%. Buying three identifying bits leaves one flip and scores 3.52%. |
| Wiring of the monitors, [25](COMPOUND.md) | After one random change, four disjoint pairs beat a five-lamp cluster on uniform even parity tasks. Let monitors share endpoints and both score 71/127. |
| Timing of the goal, [26](POTENTIAL.md) | Two groupings tie under every reactive pair budget. A single advance comparison separates them. The complete optimal advance curve identifies the group sizes. |
| Penalty for an error, [27](PERPLEXITY.md) | At the same average log loss, two readers exchange rank as the error cost passes two, with one unit for success and zero for abstention. |

The examples use different goals. Study 25 asks for even parity, whereas
Study 26 asks for agreement of all selected lamps. The goals coincide on
pairs. Four lamps in state 0011 already have even parity and still disagree.

### What remains open

Can a reader learn which observations to maintain when the task mix and
the observation costs both change? A useful test would hide the change
schedule, charge for monitoring, compare against a fixed policy with the
same budget, and report losses during adaptation as well as final success.
The current models supply their menus and evaluation rules. Extending
their results to historical science or a theory of experience requires
independent evidence.

## Intellectual neighbors

- [Whitehead’s process philosophy](https://plato.stanford.edu/entries/whitehead/) offers a precedent for treating elementary events as experiential.
- [Russellian monism](https://plato.stanford.edu/entries/russellian-monism/) asks how the intrinsic nature of reality relates to the structure described by physics.
- [Panpsychism and the combination problem](https://plato.stanford.edu/entries/panpsychism/) provide context for the difficulty of explaining one perspective in terms of many experiential constituents.

These are starting points for comparison. No historical priority or empirical confirmation of universal witnessing is claimed.
