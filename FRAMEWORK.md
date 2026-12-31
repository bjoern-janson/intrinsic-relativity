# From one physical reality to many perspectives

[Evidence, limits and prior work](EVIDENCE.md) · [Arguments and counterexamples](ARGUMENTS.md)

[Intrinsic Relativity](README.md) · [Studies](studies.json)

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

- **Demonstrated in this controller.** An observation can change the
  preference that selects the next probe. The update rule stays fixed.
- **Open.** Which comparisons of scientific competence survive changes
  in available probes, task weights and tolerances?
- **Open.** At fixed resources, how much does acquiring a better model
  change which physical outcomes a system can bring about?

## Intellectual neighbors

- [Whitehead’s process philosophy](https://plato.stanford.edu/entries/whitehead/) offers a precedent for treating elementary events as experiential.
- [Russellian monism](https://plato.stanford.edu/entries/russellian-monism/) asks how the intrinsic nature of reality relates to the structure described by physics.
- [Panpsychism and the combination problem](https://plato.stanford.edu/entries/panpsychism/) provide context for the difficulty of explaining one perspective in terms of many experiential constituents.

These are starting points for comparison. No historical priority or empirical confirmation of universal witnessing is claimed.
