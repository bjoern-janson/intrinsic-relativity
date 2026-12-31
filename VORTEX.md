# 19 · A whirlpool that brings a cue back

[Interactive view](vortex.html) · [Model](vortex.py) · [Counts](vortex.json) · [Follow-up](vortex_probe.py) · [Probe counts](vortex_probe.json) · [Checks](test_vortex.py)

Download the HTML file and open it locally. Orange tracks the sixteen
sites carrying the first cue through the vortex, with interpolation
between discrete steps. The circles on the rim are the second input
ports. The plotted quantity is signal location, not vector magnitude.

**At 32 ticks both cue identities are linearly readable on every test
example. The combined label is near chance. At 64 ticks, pair accuracy
returns to 98.19%.** A signal can remain available to a reader that asks
one question while being poorly placed for a different computation.

## Geometry

We changed the arrangement and transport of the spherical states in
[Study 18](SPIN.md). Each site holds a unit vector in four dimensions.
Four rings each have 16 sectors. During a blank tick, move the outer
two rings one sector clockwise and the inner two three sectors. Exchange
the arriving states between adjacent rings at sectors 0, 2 and 5,
respectively. Rotate the two coordinate planes of each arriving vector
by fixed site-specific angles. This is discrete transport with imposed
circulation, without a fluid equation or learned wiring.

Each ring shift alone is one cycle since both speeds are coprime to 16.
Each swap joins two previously separate cycles. The result is one
64-site circuit. Its outer 16 positions are consecutive. With t reduced
modulo 64, the number of originally stimulated sites now on the rim is

    max(0, 16 − min(t, 64 − t)).

A permutation followed by orthogonal rotations preserves distances in
the full state. Returning to the same site need not restore the vector's
orientation. The controls include stationary sites with internal rotation,
rigid circulation, differential rotation alone, uniform circulation with
exchanges, and a mixing variant that adds 0.2 times the neighboring
vector within each ring and renormalizes after each tick.

## Test

Use Study 18's balanced four-class task A, seeds 96–111. The second
cue arrives after t blank ticks. Both cues enter through fixed random
projections and the same spherical boost at gain 0.5. We compare
stimulating all sites with stimulating just the rim. Fit a separate
linear ridge readout (penalty 0.001) on the full flattened state at each
delay using 128 examples per seed. Evaluate on 128 new noisy examples
per seed, 2,048 total per condition. All 16 cue combinations occur during
training. This uses 256 coordinates versus 64 in Study 18. Compare
within this study. Each column has a separately trained decoder.

| Rim stimulation, pair accuracy | 0 | 8 | 16 | 32 | 64 ticks |
|---|---:|---:|---:|---:|---:|
| Stationary sites | 97.75 | 97.36 | 97.90 | 98.14 | 97.22 |
| Uniform speed with exchanges | 97.75 | 89.26 | 25.05 | 24.80 | 98.19 |
| Vortex | 97.75 | 89.26 | 24.85 | 24.22 | 98.19 |
| Vortex with mixing | 97.75 | 80.66 | 41.16 | 74.85 | 74.27 |

Stimulating all sites kept vortex accuracy at or above 99.61% at every
sampled delay. The rebound requires a restricted interface here. The
uniform-speed control also shows it. Faster inner rotation is dispensable.

## Did the first cue disappear?

After inspecting the drop we fitted additional linear heads to identify
each cue separately from the same post-second-cue state. At delays 16,
32 and 64 both heads achieved 2,048/2,048 individually. Pair hits were
509, 496 and 2,011. These are aggregate results from a synthetic task,
with shared training within each seed. The heads are refitted at known
delays. No single decoder was shown to work across all delays.

When the supports are disjoint, the second boost acts on sites independent
of the first cue. Every linear class score splits into a term for each
cue plus a constant. For the noise-free full table, no such scores can
strictly classify every pair. Pick two labels. Each occurs once in each
row and column. Summing their score difference over the positions of
either label must give the same total by additivity, yet strict correctness
requires opposite signs. This rules out perfection. It does not force
25% accuracy. A reader allowed to combine decoded identities with a
learned table can solve the task without waiting for the rim to refill.

The geometry creates a periodic opportunity for nonlinear interaction.
The return was designed into the routing. No evidence here establishes
spontaneous vortex formation, continual learning or subjective experience.

Run with Python 3.12.16 and NumPy 2.3.5 using
`OPENBLAS_NUM_THREADS=1 python3 vortex.py` and
`OPENBLAS_NUM_THREADS=1 python3 vortex_probe.py`.
The tests check the path, isometry, all follow-up seeds and a reference
seed across the six controls and both input conditions.
