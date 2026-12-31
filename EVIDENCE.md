# Evidence and attribution

[Study index](README.md) · [Assumptions and limits](studies.json) · [Study 11 replication](preparation/AUDIT.md)

This is a collection of finite examples, proofs and simulations. The claims
below describe what is checked here. Historical priority remains unassessed.
The references are selected comparisons, not a systematic literature review.

## Which results could fail?

The [common framework](IDENTIFIABILITY.md) connects the twenty-eight studies. The
two-probe guarantee would fail if any compatible A@2, A@3 record allowed
all three pairs, or lose minimality if any one allowed probe always
certified a member. The separate-reader claim would fail if a third
nonconstant binary question besides the displayed question and its
complement could be answered from either endpoint alone. See the
[independent enumeration](test_identifiability.py).

| Studies | Claim under test | What would overturn or narrow it? |
|---|---|---|
| [00](SOUP.md)–[02](HOSTS.md) | Translation on a singleton, binary decoding, consistent extensions of open records | Show incompatible assignments under the stated rules. Host resource limits would change the problem. |
| [03](GENESIS.md) | Three states for uninterrupted sensitivity after onset on **every** continuation | A two-state rule meeting that guarantee. Repeated recovery after interruptions is a weaker requirement. |
| [04](BOUNDARY.md)–[05](DELAYED.md) | Local feedback census, fixed versus adaptive probe costs and a higher-dimensional obstruction | A four-probe fixed decoder or a two-probe adaptive decoder under the formation promise, or a later map separating the constructed pair choices. |
| [06](FRAMES.md) | Distinct physical cycle partitions with identical displayed dynamics | A display-only distinction inside the family, or a cheaper calibration scheme using the specified instruments. |
| [07](MIRROR.md) | Equal-time choices recover a partition. Shared inputs can hide crossed wiring. | A separating shared input from equal starts. Independently disturbing one ring adds an instrument. |
| [08](THESEUS.md) | No deterministic, renaming-invariant choice of one heir in the symmetric history | A unique choice fixed by the branch exchange. Naming a preferred branch breaks symmetry. |
| [09](WAKING.md) | Message and activity bounds for a finite reader | More distinct messages with zero errors at the same horizon and state budget. An external clock changes the record. |
| [10](DISTANCE.md) | Serial and overlapping request schedules reverse the ranking in a constructed example | A shorter permitted strategy. Equalizing the question menus already removes the reversal. |
| [11](preparation/README.md) | Empirical scores from a specified finite training procedure | Reproduction failure on the specified setup, or sensitivity to other seeds and lesson splits. The latter is observed in the [extension](preparation/AUDIT.md). |
| [12](MORAL.md) | Exact trial costs for 258 behaviors | A shorter separating plan or a collision across classes defeats the bound. Two-cue conjunctions defeat generalization beyond the family. |
| [13](SEVERANCE.md) | Exact weighted histories for two supplied representations | A mismatched replay choice or a stopping time other than max(0, 3k − 6) under the stated update defeats the calculation. |
| [14](FORECAST.md) | Exact census of minimum sensor subsets and a supplied decision rule | A shorter sufficient subset or different count of unanimous misses under the same channel challenges the result. The decision weight controls payment. |
| [15](PASSAGE.md) | Exact reachability of a visible difference after an assumed encounter | A future display difference from an erased pair or an erasing path in a persistent case defeats the classification. Material retention and subjectivity are untested. |
| [16](BALANCE.md) | Exact improvement paths and a threshold criterion from zero | A violating path under strict unilateral gains would refute the criterion. Changing the viability score or update rule changes the question. |
| [17](EXPLORATION.md) | Exact schedules over 810 search worlds | A conflicting trajectory or incorrect crossover challenges the counts. Monitoring was added after the initial census. No human test of the numerical predictions. |
| [18](SPIN.md) | Exploratory paired comparisons of fixed reservoirs | The ranking reverses with loop count. Delay results depend on coupling and refitting. No replication of a language benchmark. |
| [19](VORTEX.md) | Synthetic paired-cue test with known delays | Uniform-speed exchange reproduces the rebound. Individual decoding is a follow-up. Joint access or nonlinear readouts change the question. |
| [20](PLANET.md) | Rotating binary exposure mask with fixed or internally rotating memories | A full-turn return is imposed for fixed vectors. Separate delay fits can conceal failure on unseen phases. |
| [21](ADAPT.md) | Full calibration feedback across 32 settings, known task and delay, shared frozen decoder | A nonpositive paired gain defeats the primary prediction. A fixed specialist wins all 16 follow-up worlds, limiting the claim to the shared decoder. |
| [22](BLIND.md) | Exhaustive local truth tables on an eight-site ring, uniform sources, fixed wiring and noiseless gates | Any collision would defeat full recovery for Rule 150 here. Multiples of three do collide. No test of subjective continuity. |
| [23](MOVING.md) | Independent fair answer bits, odd majority register, one irreversible update per encounter | Biased answers can break the half rate. Decoding the display before both updates removes the reversal. |
| [24](FORCE.md) | Exhaustive control under eight invertible encoders, uniform inputs and goals, fixed prices | A better feasible decision refutes the optimum for its stated menu. Charging per calibration site moves the crossover. No additional force is modeled. |
| [25](COMPOUND.md) | Four independent comparisons, fair lamps, exact parity targets and prescribed monitor access | The static tie follows from rank. Changing the query mix reverses the ranking. Allowing shared monitor endpoints removes the primary gap. |
| [26](POTENTIAL.md) | Free toggles, unit-cost noiseless comparisons between any two lamps, exact optimal advance counts | Immediate pair coverage alone admits a collision at nine lamps. The inverse needs the full curve up to first saturation. |
| [27](PERPLEXITY.md) | Exact binary posteriors, fixed channels, known costs and optimal actions | Scoring the pair itself closes the first gap. The noisy example separates equal average loss from equal posteriors. No language models were evaluated. |

A proof for all sizes and a test at a handful of sizes carry different
weight. The all-size arguments in 05, 06 and 09 are in their documents.
The code checks instances. Study 11 reports counts from sampled worlds.
The 64-world extension is a follow-up by the same project using the same
generator. It is neither independent peer review nor a preregistered study.

## Where the ideas come from

**00–03.** The [framework](FRAMEWORK.md#intellectual-neighbors) separates
the philosophical premise from the elementary decoder criterion. If two
histories have the same record, any function of that record returns the
same answer. The early studies illustrate this fact. They supply no
experimental test for the existence of experience.

**04–07.** [Study 05](DELAYED.md#relation-to-previous-work) cites Boolean
interaction graphs and causal undersampling. Lee and Yannakakis,
[Testing Finite-State Machines](https://doi.org/10.1109/12.272431) (1994),
give context for distinguishing states by experiments. Here the unknown
in 05 is a rule's feedback pair, and every trial resets. [Study 06](FRAMES.md#prior-work-and-verification)
credits prior work on isomorphic Boolean networks and separating systems.
The specific objects to check here are the restricted probe costs and the
weight-preserving construction. Study 07 uses reachability in a finite
controlled graph with state recognition supplied.

**08.** See Parfit's [Personal Identity](https://www.jstor.org/stable/2184309)
(1971) and the [overview of fission](https://plato.stanford.edu/entries/identity-personal/).
Deterministic selection in a symmetric setting has a mathematical parallel
in [anonymous leader election](https://arxiv.org/abs/1604.05023). Our
selector sees the entire history. The calculation compares joint and
individual interventions on a two-input merge. It cannot settle whether
there is one experiencing subject.

**09.** The proof uses elementary permutation cycles and disjoint decoder
records. Bennett's [Logical Reversibility of Computation](https://ieeexplore.ieee.org/document/5391327)
(1973) gives context for preserving information during computation. Our
hidden-phase example is a finite marker, with no thermodynamic claim.

**10.** [RFC 2681](https://www.rfc-editor.org/rfc/rfc2681.html#section-1.1)
discusses directional asymmetry in round-trip measurement. [Study 10](DISTANCE.md)
links the exact MATRIX snapshot used for the distinction between pairwise
and joint correction. Here we vary the request schedule and the question menu.

**11.** Sutton's [Dyna](https://doi.org/10.1145/122344.122377) (1991)
connects learning and planning through a model. Rusu et al.,
[Policy Distillation](https://arxiv.org/abs/1511.06295), transfer behavior
from a teacher to a student. Anthony, Tian and Barber's
[Expert Iteration](https://proceedings.neurips.cc/paper/2017/hash/d8e1344e27a5b08cdfd5d027d9b8d6de-Abstract.html)
(2017) trains a policy on search decisions and uses it to improve search.
Our experiment runs one round of exhaustive three-step search followed by
supervised fitting to hard labels. It does not implement that iterative
algorithm. The question here is what survives when the student's own
lesson for the tested pair is removed along with half the other lessons.

**12.** [Skalse et al.](https://arxiv.org/abs/2203.07475) study partial identification of rewards from behavior. Here the unknown is a decision rule or its causal implementation. The finite family and trial counts are local to this study.

**13–14 · What transfers after training?** Langosco et al. study
[goal misgeneralization](https://proceedings.mlr.press/v162/langosco22a.html)
in reinforcement learning. A related diagnostic here is to change the
recipient's request after the donor has learned a profitable response.
Study 13 supplies alternative features. Study 14 changes the sensor
record and tests which action follows. These controls can reveal a
failure to generalize without identifying a motive.

**15–17 · History and coordination.** Keim et al. review
[memory formation in matter](https://arxiv.org/abs/1810.08587).
Study 15 assumes an initial difference and tests its later accessibility.
Study 16 uses the improvement-path reasoning of
[potential games](https://doi.org/10.1006/game.1996.0044).
Bernstein, Shore and Lazer studied
[intermittent interaction](https://pubmed.ncbi.nlm.nih.gov/30104371/)
in human groups. Study 17 isolates the cost and timing of communication
in a supplied search problem. Its single-scheduler control limits what
we can infer about the number of independent decision makers.

**18–21 · Where the memory lives.** [Study 18](SPIN.md#scope) identifies
the spinor draft and equations used for its update. The
[reservoir computing](https://www.scholarpedia.org/article/Echo_state_network)
comparison matters because a trained readout can improve while the
recurrent rule stays fixed. Studies 19 and 20 vary signal contact and
which delays enter training. Study 21 calibrates the environment around
a frozen decoder. Its separately trained specialist wins the follow-up.
These are synthetic cue tasks.

**22 · Copying.** [Formal Languages and Finite Cellular Automata](https://content.wolfram.com/sites/13/2018/02/03-1-5.pdf)
gives prior context for the dependence of Rule 150 on ring length.
The [copy experiment](BLIND.md) compares individual statistical clues,
interventions on individual bits and recovery from several sites together.

**23–24 · Choosing and buying evidence.** The
[active learning survey](https://minds.wisc.edu/items/37538f44-36ae-413e-8967-e6c831e17a8e)
by Settles describes learners choosing which examples to query.
Study 23 asks how a display influences which questions get asked.
Blackwell's [comparison of experiments](https://doi.org/10.1214/aoms/1177729032)
asks when one information source is at least as useful as another
across decision problems. Study 24 fixes a task and charges the reader
for information from the same budget it spends on control. A reader
free to ignore a free signal has a different decision problem.

**25–26 · Marginal gains.** Golovin and Krause study
[adaptive submodularity](https://ocs.aaai.org/Library/JAIR/Vol42/jair42-012.php),
a diminishing-returns condition for sequential decisions. Check the
condition before appealing to it here. A comparison between two isolated
lamps adds one known pair. First link one of them to a third lamp and
the very same comparison adds two. Study 26 proves the optimal merging
rule for advance pair coverage directly by majorization. Its inverse
requires exact optimal counts, a stronger assumption than observing a
learner's realized scores.

**27 · Prediction and action.** Feder and Merhav give
[tight entropy and error bounds](https://cris.tau.ac.il/en/publications/relations-between-entropy-and-error-probability-2/).
Chow studies the [tradeoff between errors and rejection](https://cir.nii.ac.jp/crid/1362825895557187200?lang=en).
Study 27 first shows when pair perplexity determines accuracy, then
constructs two calibrated channels whose average losses agree while
their optimal decisions differ. Their payoff curves cross. Neither
channel dominates the other across all decision problems. No frontier
model is evaluated.

## Interpretation

An internal value trace is an observation available to a modelled reader.
It is not a measurement of subjective experience. Identical traces are
compatible with multiple accounts of persistence. A successful prediction
does not by itself establish contact with another person. A network call
counts an operation and says little about biological preparation time.

The accompanying interpretations of flow, brain interfaces and simulated
worlds motivated questions. No human, animal or brain recording appears in
these studies. No model result establishes universal witnessing.
