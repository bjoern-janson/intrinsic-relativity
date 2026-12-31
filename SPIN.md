# 18 · Where does the memory live?

Can an eight-node spherical system preserve an earlier cue and support
learning across encounters? We separate the fast state inside a trial
from the statistics that persist between trials.

**The spherical update helped relative to one normalized update. A
simpler model with explicit access to both inputs did better.** The
readout learned across trials. We supplied that learning rule and kept
the recurrent dynamics fixed.

## Scope

Independent CPU implementation of the normalized Möbius boost in §3.3
and the split rotation in Eq. 3.5 of [the draft by Gemini Neon and
Korobochka](https://github.com/evaccorp/spinor_loop_transformer/blob/0430bbc2ae9c56a2e8de5e0813cb010916cd4782/spinor_loop_transformer.pdf).
We use the [reservoir computing](https://www.scholarpedia.org/article/Echo_state_network)
idea of a fixed recurrent system with a fitted output layer. The field,
task and readout are local choices. This tests neither the draft's
Transformer benchmarks nor its physical interpretation.

## Task

Each world supplies two independent tasks A and B. Each has four
orthonormal eight-dimensional cue prototypes. Sample all 16 ordered
pairs, corrupt each vector with independent Gaussian noise of standard
deviation 0.12 and renormalize. Independently permute the two cue IDs,
add modulo four and permute the resulting label. Each cue alone is
uninformative in the balanced design.

Each task has eight training and eight test repetitions per pair. Testing
uses fresh noise on known pairs. A new task has a new codebook and label
rule. No task ID enters the model. The same seeds supply all comparisons.

## Mechanism

Eight unit vectors of dimension eight receive fixed random projections
of the current cue. Add 0.4 times the previous neighbor and subtract
0.2 times the next on a ring, synchronously. Each node rotates in four
coordinate planes by fixed angles sampled uniformly from −1 to 1 radian,
split equally before and after the central update. For field b, set
p = 0.4 tanh(gain × ‖b‖ / 0.8) unit(b), with p = 0 at zero.

    boost(x,p) = ((1 − p·p)x + 2(1 + p·x)p) / (1 + 2p·x + p·p)

The normalized control takes unit(x + 2p) between the same rotations.
Both have the same first-order tangent step at p = 0. Every loop
recomputes the field. The geometric tests reverse a single boost by
negating a fixed p. Recomputing a state-dependent field does not confer
that inverse on the whole machine.

Reset the reservoir to the same seed-specific starting state for every
pair. Normalize the flattened final representation. Store the sums of
feature outer products and feature-label outer products across examples.
Solve ridge regression at each checkpoint. Clearing both sums and using
the zero predictor gives 25% by balance. This is equivalent to refitting
on all accumulated data and requires persistent memory in the readout.
It demonstrates no autonomous rewriting of the recurrent rule.

## Three exploratory runs

1. **Initial comparison, seeds 0–31.** At gain 1 and ridge 0.01, after
   128 A lessons the boost minus normalized difference was +3.10, +1.10
   and −1.66 percentage points at one, two and four loops per cue. Using
   only the last cue scored 24.90%. More loops did not reliably help.
2. **Follow-up after inspecting those results.** Select separately for
   A accuracy on seeds 32–47 across loops {1,2,4}, gain {0.5,1,2} and
   ridge {0.001,0.01,0.1}. First maximum wins. The explicit product uses
   only the ridge grid. Evaluate on seeds 48–79, 128 test cases per task
   per seed. Entries are percent correct.

| Model | Loops, gain, ridge | A after 16 | A after 128 | B before B | A after B | B after B |
|---|---|---:|---:|---:|---:|---:|
| Boost | 1, 0.5, 0.001 | 39.62 | 96.00 | 25.49 | 87.33 | 85.03 |
| Normalized | 4, 0.5, 0.01 | 47.46 | 93.29 | 26.73 | 83.01 | 82.32 |
| Boost without coupling | 1, 0.5, 0.001 | 41.09 | 96.07 | 26.22 | 88.01 | 86.65 |
| Boost without rotation | 1, 1, 0.001 | 49.19 | 94.87 | 25.34 | 85.21 | 85.35 |
| Explicit outer product | ridge 0.01 | 99.90 | 99.93 | 26.68 | 98.56 | 98.44 |

The boost beat normalized on 25 of 32 A trials by seed, tied once and
lost six times. The paired mean difference was 2.71 percentage points
with a seed-level standard error of 0.59. It never beat the explicit
outer product. That control also uses 64 features but directly retains
both cues and supplies the interaction the task rewards. Feature count
does not equalize compute. New-task scores before training hover near
chance. A accuracy drops when adding 128 B examples even though no A
statistics were removed. Interference in a shared readout suffices.

3. **Delay follow-up, seeds 80–95.** Insert zero-input ticks between
   cues. Refit a separate readout at every delay with the selected
   settings. Each tick executes the selected number of loops. After
   seeing the tuned comparison we added a matched normalized control
   with the boost's settings to remove the loop-count confound.

| A accuracy after 128 lessons | 0 ticks | 2 | 8 | 32 |
|---|---:|---:|---:|---:|
| Boost | 96.73 | 95.80 | 95.36 | 89.60 |
| Normalized, tuned | 92.33 | 89.60 | 84.47 | 75.24 |
| Normalized, matched | 93.85 | 94.14 | 93.12 | 88.53 |
| Boost without coupling | 96.92 | 97.02 | 97.31 | 96.34 |
| Boost without rotation | 95.51 | 93.16 | 90.33 | 87.30 |

The uncoupled blank interval is a sequence of orthogonal rotations,
so it preserves pairwise distances up to rounding until the second cue.
The coupled field keeps changing even in silence. This comparison
penalizes this particular ring, with no conclusion about learned links
or attention. Refitting at each delay tests decodability at a known
delay. It does not show generalization to unknown gaps.

## Reproduction

Python 3.12.16 and NumPy 2.3.5. Platform differences may affect exact
counts. Same generator throughout, no preregistration or language data.

```sh
export OPENBLAS_NUM_THREADS=1
python3 spin.py
python3 spin_check.py
python3 spin_delay.py
python3 -m unittest -v test_spin
```

[Core](spin.py) · [Initial counts](spin.json) · [Tuning](spin_check.py) ·
[Validation and test counts](spin_check.json) · [Delay code](spin_delay.py) ·
[Delay counts](spin_delay.json) · [Checks](test_spin.py)
