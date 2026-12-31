# 15 · Passage through a whirlpool

An object enters a whirlpool. For a while it moves with the current
and helps shape it. Most of it leaves. A small part may circulate for
as long as the whirlpool lasts. Even if every fragment leaves, the
altered flow may steer the next object differently.

**Working hypothesis.** Part of what makes a process recognizable over
time may be the way past encounters change its response to future ones.
An encounter can end before this influence ends. The process may lose
access to the source of the change while retaining its consequences.

This is a proposal about historical organization. A cause of my present
state need not be a constituent of me. A song, a former partner and an
injury could all affect future choices. Causal influence alone gives no
principled reason to count any of them as part of a person.

## Three questions that can have different answers

| Question | Comparison that would help answer it |
|---|---|
| Transit. Did the visitor participate while present? | Perturb the visitor during contact and measure changes in the host. Test the reverse direction separately. |
| Retention. Did anything from it stay? | Track independently marked material across the boundary after departure. Test source recognition separately from physical provenance. |
| Reorganization. Did it change how the host responds later? | Compare matched histories with and without the encounter, remove the visitor, then deliver identical later inputs. |

These can coexist. An unchanged response on one probe leaves the third
question open. If all relevant state really returns to the same value,
identical future inputs under a fixed deterministic rule give identical
responses by induction. A lasting effect needs some physical difference
somewhere in the causal system. The original visitor need not supply
the matter that carries it.

## A minimal question about later encounters

We isolate the third question. The exposure and control histories leave
a machine in states 1 and 0 respectively. This initial difference is
**assumed**. We do not model its formation, tag material, or test whether
the visitor can be identified. States 0 and 1 display low, 2 and 3 high.
Two later encounters A and B are arbitrary deterministic maps on these
four states. Waiting without an input leaves state fixed by assumption.

| State | A | B | Display |
|---|---:|---:|---|
| 0 | 2 | 0 | Low |
| 1 | 3 | 0 | Low |
| 2 | 0 | 0 | High |
| 3 | 0 | 2 | High |

Start with the two histories side by side. Neither first encounter
alone makes the displays disagree.

- **A then B** takes the pair from (0,1) to (2,3) to (0,2). The second
  encounter reveals a difference that the first left invisible.
- **B then A** takes it to (0,0) to (2,2). The first encounter removes
  every possibility of later distinguishing those histories here.

The same collection of experiences can reveal or destroy a trace.
A test can itself be the event that makes the question unanswerable
to a later reader. An earlier reader may still have a saved record.

## Exact census

For a pair of states call the difference **accessible** if some finite
common continuation produces different displays, including the empty
continuation. Call it **erased** at the first point where no such
continuation remains. Distinct states can be observationally equivalent.
Erasure here concerns future access through this display.

| Initial difference across all 4⁸ ordered map pairs | Count |
|---|---:|
| Inaccessible from the start | 11,008 |
| Accessible, with some continuation that erases it | 48,644 |
| Accessible after every finite continuation | 5,884 |

Persistence means a distinguishing experiment always remains available.
A particular input stream could still conceal the difference forever.
These are counts of labeled tables under fixed initial conditions.
They estimate no frequencies in minds, music or fluids.

Of the accessible cases, 49,152 need one encounter to reveal the
difference and 5,376 need two. In 28,160 tables AB and BA differ in
whether the **final** displays disagree. That statistic alone says
nothing about permanent erasure.

**Checks.** Search the graph of unordered state pairs from (0,1).
Mark pairs with differing displays, then repeatedly mark predecessors.
By induction the marked set after k rounds consists exactly of pairs
distinguishable within k steps. At closure unmarked pairs cannot escape.
Breadth-first paths give shortest revealing and erasing words.
Independently, refine the two display classes by successor classes under
A and B. Each strict refinement adds at least one class and there are
only four states, so two rounds suffice. The tests compare both methods
on every table. This is standard finite-state distinguishability.

## What to test outside the machine

**Music.** A listener may temporarily follow a recording's timing.
A later preference might reflect prior taste, exposure, or both. Repeated
choices can also select the next exposures. Recognizing a listener from
their taste would show predictive information. It would leave the
direction of causation open.

One proposed experiment randomly assigns exposure to A or a matched
control, then counterbalances the order of two subsequent recordings.
Measure preference for new material before and after, using separate
groups for recognition tests so that the test itself need not refresh
the exposure. Estimate the exposure effect within each order and their
difference. Predefine a recognition equivalence margin and check its
confidence interval before claiming poor recognition. A null result
alone cannot establish forgetting. Use held-out recordings and control
familiarity, loudness and recent listening. No listener data were collected.

**Separation.** In a simulation, vary elapsed clock time, number of
independent encounters and internal replay separately. Hold the final
probe fixed. A pure event-count account fails if waiting changes the
effect at fixed event and replay counts. A pure elapsed-time account
fails if order changes the effect at equal time. Real waiting may
involve substantial internal activity. The machine above has no aging.

The open issue for [Study 14](FORECAST.md) remains how a learner comes
to weight prior encounters against current forecasts. This study asks
what evidence of that history could survive once a difference exists.

## Prior work and scope

- [Keim et al., Memory formation in matter](https://arxiv.org/abs/1810.08587)
  discuss how physical systems store and reveal histories.
- [Abraham and Bear, Metaplasticity](https://pubmed.ncbi.nlm.nih.gov/8658594/)
  review how past activity can alter later plasticity. This machine
  changes state under a fixed rule and models no synapses.
- [Halpern and O'Connor](https://pubmed.ncbi.nlm.nih.gov/10928742/)
  compared melody recognition with pleasantness judgments. Older adults
  showed an exposure effect with little explicit memory in their study.
- [Krakauer et al.](https://doi.org/10.1007/s12064-020-00313-7)
  connect individuality to information preserved through time.
- [Lee and Yannakakis](https://doi.org/10.1109/12.272431) give the
  finite-state testing background.

The synthesis and the specific census are offered for checking.
No priority claim or inference about subjective unity follows.

[Program](passage.py) · [Counts](passage.json) · [Verification](test_passage.py)

Run `python3 passage.py` and `python3 -m unittest -v test_passage`.
