# What can a reader establish about a physical unit?

[Research question](FRAMEWORK.md) · [Evidence and attribution](EVIDENCE.md) · [Decoder](identifiability.py) · [Certificate](identification.json) · [Tests](test_identifiability.py)

Suppose a leaf is part of a feedback loop. You can establish that the leaf
belongs to it, yet still be unable to say where the loop ends. What would
count as enough evidence to make that first claim?

In the three-bit family of [Study 05](DELAYED.md), two fixed probes always
suffice to name **at least one member** of a hidden pair. No single probe
guarantees this. Naming **both** takes three adaptive probes or five fixed
ones. The successful member may depend on the answers.

## One observation, two questions

Call the bits A, B and C. The physical rule has exactly one reciprocal
pair at 111, and the reader misses the first tick. Reset to 111, flip A,
then read at tick two. Suppose the screen shows 000. Of the 768 allowed
rules, 64 fit. Under 32 the pair is AB and under 32 it is AC.

| Question | What the reader can establish |
|---|---|
| Which complete pairs remain possible? | AB or AC |
| Which pair is excluded? | BC |
| Which bit is definitely a member? | A |
| Which bits could belong? | A, B and C |

Keep the alternatives. Their union ABC is neither a third possible pair
nor evidence that all three bits are in the same pair. This distinction
matters even more when a model admits nested or overlapping groups.

## Specify the experiment before counting units

For a deterministic experiment, fix the following.

- **Models** M. Include allowed mechanisms, initial conditions, histories
  and unknown alignments between displayed variables and physical sites.
- **Access** E. State what can be prepared, reset, perturbed and read, at
  which times, with which calibration and cost. Identify who has that
  access. An external auditor can have more access than an embedded reader.
- **Protocols** P. A policy chooses operations from the transcript so far.
  It cannot branch on the hidden model. A fixed schedule is a special case.
- **Target** Q. Choose the structural fact or family of facts in advance.
  For example, the target can be membership in the one-tick pair even if
  the instrument only resolves two ticks.

Write T(p,m) for the complete transcript accessible under policy p in model
m, including action choices and any visible timing. After a feasible record
r the compatible models are

$$
C(p,r)=\{m\in M:T(p,m)=r\}.
$$

An empty set signals incompatible premises or data. It never certifies
every fact. Two models are experimentally equivalent at access E when
their transcripts agree for every allowed p. A target is determined by
this full response profile iff it is constant on every equivalence class.
Necessity follows because equal records give a decoder the same input.
For sufficiency assign the common target to each profile.

That statement can require many experiments. Identification within budget
B requires **one executable policy** costing at most B on every model,
with a decoder correct on every resulting transcript. Being able to
separate each pair with a different experiment is weaker. With independent
resets and a finite model class, one can concatenate finitely many
distinguishing tests if the budget permits. Irreversible choices can
prevent that construction.

## Necessary, possible and excluded

Declare a fact vocabulary V. Each compatible model supplies a set of true
facts Q(m) within V. Retain the joint alternatives and calculate

$$
\mathcal A=\{Q(m):m\in C\},\qquad
N=\bigcap\mathcal A,\quad P=\bigcup\mathcal A,\quad X=V\setminus P.
$$

N is necessary, P is possible **including N**, and X is excluded. The
undecided facts are P minus N. For exact recovery of the complete set,
N and P must agree. Each bound is sharp relative to M. For every undecided
fact one compatible model affirms it and another denies it.

The vocabulary determines what the answer means. Use whole groups as
facts to ask which groups must occur. Use members as facts to ask who
must belong to a specified group. Keep the grouped alternatives when
asking whether two members occur together. A membership list alone can
lose that relation.

**Refinement.** If the new evidence retains the old record and rules out
some models, C shrinks. Every previously necessary fact remains necessary,
while possible facts can only disappear. This follows by intersection and
union over fewer alternatives. It requires a fixed target, model class
and reference frame. Replacing the old sample with a different delay may
discard evidence. Measuring feedback at another horizon changes Q itself.

## Which changes should preserve a verdict?

1. **Renaming.** Translate the interventions, readouts, physical facts and
   models together by bijections. Each compatible model then has one
   translated counterpart. Intersection and union commute with this
   renaming. Named outputs follow the names and counts stay unchanged.
2. **Losing access.** Removing interventions or hiding a clock can merge
   transcript classes. Demand sound bounds even if some answers become
   undecided. A blank display cannot identify an arbitrary nonconstant
   target.
3. **Changing the system.** Rewiring, replacing a carrier or branching
   changes the physical history. Ask which specified facts survive.
   Shared values, shared causes and numerical identity are separate claims.
4. **Symmetry.** A unique physical choice that respects renaming must be
   fixed by every symmetry of the supplied history. In [08](THESEUS.md)
   exchange fixes the history but moves both heirs. A set of both can
   respect the symmetry.

There is an exact test for a common invariant across several instruments
on the **same aligned model class**. Connect m and m′ whenever any one
instrument makes them equivalent under its full response profile. A target
is identifiable separately with every instrument iff it is constant on
each connected component. It must agree across each edge, hence across
chains. Conversely each instrument's classes lie inside components. The
component label is therefore the finest common answer, up to renaming.
It can be trivial. If instead readers pool their profiles, ambiguity is
the intersection of their equivalence relations. These two questions
can have very different answers.

### What two readers can agree on without talking

Give one reader just A@2 and another just A@3. Each gets one endpoint
from the same rule and the same reset and flip. Across the 768 models,

**A@2 is 000 or 111 if and only if A@3 is 111.**

The readers independently distinguish the same 192 rules from the other
576. A yes certifies membership of A. A no leaves membership open. This
is the only nonconstant binary distinction they share, up to reversing
yes and no. The graph above has exactly two components. Add a third
reader who sees only A@4 and the graph becomes connected. No nonconstant
answer is now common to all three. This says nothing against keeping and
combining the three readings. Pooling cannot erase the earlier evidence.

The [tests](test_identifiability.py) independently enumerate all 256
binary questions on the eight possible tick-two outputs. Four can also
be answered at tick three, including two constants. Only the constants
also work at tick four.

## How much does a partial answer cost?

Use the exact [formation promise and reset model](DELAYED.md#what-is-hidden)
of Study 05. A@h means reset to 111, flip A, wait h ticks and read once.
Every row counts labelled rules, without a prior over physical systems.

| Fixed probes | Whole pair known | One member only | No guaranteed member |
|---|---:|---:|---:|
| None | 0 | 0 | 768 |
| A@2 | 0 | 192 | 576 |
| A@2, B@2 | 384 | 344 | 40 |
| A@2, A@3 | 32 | 736 | 0 |
| A@2, A@63 | 50 | 718 | 0 |
| A@2, B@2, C@2 | 696 | 72 | 0 |
| Add A@3 to the preceding three | 752 | 16 | 0 |
| Add B@3 to the preceding four | 768 | 0 | 0 |

**Lower bound.** The [delay argument](DELAYED.md#why-longer-waits-cannot-improve-either-lower-bound)
reduces every allowed delay to 2 through 66. Across all 195 single probes
the best identifies at least one member on only 256 rules. A@2 alone
certifies A on outputs 000 and 111, covering 64 + 128 = 192 rules.

**Upper bound.** For A@2 and A@3, group the rules by their two replies.
Every one of the 28 realized records allows at most two of AB, AC, BC.
Any two of those pairs share a member. Return the first common member in
alphabetical order if just one name is requested. The [full decoder](identification.json)
retains all possible pairs. This proves an exact worst-case cost of two
trials even allowing adaptive choice, since the first choice has no data.

**Secondary objective.** Of 18,915 unordered pairs of distinct representative
probes, 12 guarantee a member. Among those, the best exact-pair coverage is
50 rules, attained for example by A@2 and A@63. Repeated identical probes
add nothing here. Waiting is free in the model. The long delay buys just
18 additional exact cases over the short guarantee. If waiting matters,
specify a different cost.

For the [four-bit hidden family](DELAYED.md),
every pair survives every allowed delayed map. No member is common to all
six pairs. The guarantee depends on the family and the available writes.

## How the twenty-eight studies fit

| Study | Question or stress test | What is supplied or withheld |
|---|---|---|
| [00](SOUP.md) | Does an occurrence fix its description? | One occurrence is stipulated. Labels are free. |
| [01](EYE.md) | Which input produced this bit? | Knowing the response convention can resolve opposite readings. |
| [02](HOSTS.md) | Is there an outermost host? | An unfinished finite record leaves uninspected links free. |
| [03](GENESIS.md) | Can sensitivity persist? | All continuations count. A host may lack the prior state needed for decoding. |
| [04](BOUNDARY.md) | Which feedback groups exist? | Site flips and horizon define the graph. The alias control tests independent storage. |
| [05](DELAYED.md) | Who belongs to the original pair? | Delayed resets give the partial decoder above. |
| [06](FRAMES.md) | Which physical sites share a cycle? | A complete display can leave the physical alignment open. |
| [07](MIRROR.md) | Which effects are independently controllable? | Shared commands can conceal crossed wiring. |
| [08](THESEUS.md) | Is there a uniquely distinguished successor? | Even an informed auditor faces an exchange symmetry. |
| [09](WAKING.md) | Did the carrier persist? | Internal values omit the carrier labels available to the auditor. |
| [10](DISTANCE.md) | When is correction guaranteed? | The ranking reversal requires unequal question menus and depends on scheduling. |
| [11](preparation/AUDIT.md) | What does a successful response establish? | An empirical stress test. Removing synthetic lessons changes performance. No exact equivalence theorem follows. |
| [12](MORAL.md) | Does costly help reveal a mechanism? | Two distinct causal paths agree on every external offer. A selective register intervention separates them. |
| [13](SEVERANCE.md) | Does persistence identify what was learned? | Reversing the request separates action and match estimates. Replaying payoffs reproduces both without a recipient. |
| [14](FORECAST.md) | Can all shortest representations agree and still fail? | A single bit flip can leave the source identifiable to a full reader while every minimum training projection selects the wrong action. |
| [15](PASSAGE.md) | Can a later encounter erase access to an earlier one? | The same two maps in opposite orders can reveal a hidden difference or merge the states permanently. |
| [16](BALANCE.md) | Does a joint optimum imply attraction? | Matching individual maxima can conceal different private incentives along the path. Recovery of a viable configuration need not restore the same roles. |
| [17](EXPLORATION.md) | Does search diversity reveal separate controllers? | Three queues maintained by one scheduler reproduce the entire independent search trace under equal costs. |
| [18](SPIN.md) | Does improved prediction locate the memory? | Resetting fast state leaves learned readout statistics intact. The boost inverse assumes a fixed field. |
| [19](VORTEX.md) | Is separate readability sufficient for a joint decision? | A linear head can recover each identity but cannot strictly solve the full noiseless Latin square from disjoint additive features. |
| [20](PLANET.md) | Does recoverability at every sampled delay imply a shared linear reader generalizes? | At 90° with internal rotation, delay-specific fits score 99.79% versus 26.04% at unseen delays for a shared reader. |
| [21](ADAPT.md) | Can the requested distinction guide the intervention before a record forms? | Choosing exposure and memory settings by task and delay improves a frozen reader by 1.54 percentage points. The task is supplied. |
| [22](BLIND.md) | How much of a copy must a reader inspect? | In the eight-site Rule 150 channel five outputs suffice and are necessary to decode a given source bit. All single-site pairs are independent under uniform inputs. |
| [23](MOVING.md) | Can two readers decode equally well yet identify different tables? | Both decode each probe exactly. The display can change which probe comes next and whether the record identifies a unique table. |
| [24](FORCE.md) | Is identifying the rule worth its cost? | At budget four and one flip per reference bit, buying one bit outperforms full identification. The remaining actions matter. |
| [25](COMPOUND.md) | Does equal information preserve equal control? | Four independent comparisons identify 15 nonempty parities regardless of layout. The identities of those parities and the cost of refreshing them can differ. |
| [26](POTENTIAL.md) | Can performance reveal the structure of the record? | From the exact optimal pair counts at every advance budget, recover the multiset of group sizes. Lamp identities remain hidden. |
| [27](PERPLEXITY.md) | Can average log loss identify optimal action value? | It fixes accuracy in the pair task with certain or fair answers. A seven-mode noisy example breaks that implication on the same prediction target. |

## When the record is a performance curve

[Study 26](POTENTIAL.md) reverses the direction of inference. The reader
now observes the optimal count of solvable pairs at successive budgets.
The unknown is the grouping of the lamps. With nine lamps the count 12
admits both (5,2,2) and (4,4,1). A second count of 22 excludes the latter.
The inverse proof recovers the full size profile from the exact advance
curve through first saturation. Permuting lamp names still leaves every
count unchanged.

This is the same record test as in Study 05. Specify what a reader sees
and ask which claims agree across every compatible mechanism. For the
reverse question of which actions work across those mechanisms, see
[From recovery to control](FRAMEWORK.md#from-recovery-to-control).

## Scope and reproduction

An occurrence is a specific event. A response graph summarizes several
counterfactual trials. A witness is a proposed unified subject. Connecting
the first two to the third would require an independently justified
principle. Ambiguity about a boundary does not show the boundary is absent.

For background see [Pawlak on rough sets](https://doi.org/10.1007/BF01001956)
and [Tamer on partial identification](https://doi.org/10.1146/annurev.economics.050708.143401).
The intersection and union logic is standard. The two-probe comparison
is a calculation for this repository's finite family. No priority claim
is made.

Run `python3 identifiability.py` and `python3 -m unittest -v test_identifiability`.
The [tests](test_identifiability.py) reconstruct the eligible rules from
all 262,144 raw tables, check the two-probe census by direct transcript
counts, test refinement and connect the other studies to this vocabulary.
