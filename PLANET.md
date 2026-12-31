# 20 · Daylight

[Interactive globe](planet.html) · [Code](planet.py) · [Per-seed counts](planet.json) · [Tests](test_planet.py)

Download the standalone HTML and open it locally. Tilt the axis toward
the source and move the time slider. Orange sites carry the first cue.
Light rings mark sites receiving the second. Counts include the far side.
The globe depicts the surface-fixed vector condition.

![A tilted receiver at half a turn](planet.png)

**Rigid rotation can reproduce Study 19's loss and return of joint
decodability.** A fixed source writes to a changing set of local memories.
Tilting the axis changes which sites can receive both signals. With the
source directly over the pole the same sites always receive both.

## Design

Keep the [vortex study](VORTEX.md) task, 64 sites, four-dimensional
local states and boost. Replace the routing circuit with an actual
rotation of the sampling sites on a unit sphere. Arrange 32 sites by
golden-angle spacing in one hemisphere and add their antipodes. An
external source writes equally to every site facing it. The signal is
binary on/off, without scattering or cosine attenuation. A cue therefore
reaches 32 sites, twice the previous rim size. Compare tilts within this
study. Each trial starts fresh. No signal passes between sites.

Tilt a measures how far the source is above the equatorial plane.
In body coordinates its direction at tick t is

    (cos(a) cos(wt), −cos(a) sin(wt), sin(a)),    w = 2π / 64.

A positive dot product selects a site. At half a turn, a site sees both
cues exactly when z sin(a) > |x| cos(a). On a continuous sphere with
uniform area, two hemispheres whose poles are separated by angle d
share a fraction 1 − d/π of the first hemisphere (the excluded lune
has area 2d on the unit sphere). At half a turn d = π − 2a, so expected
fraction by area is 2a/π. A finite grid approximates this. Exact
site counts depend on placement.

## Half a turn

16 new seeds, 112–127, with 128 training and 128 test examples per
seed. Study 18's balanced four-label task uses familiar cue pairs with
fresh noise. Use a linear ridge decoder with penalty 0.001 fitted at
each delay in body coordinates. Percent correct out of 2,048 examples.

| Axis tilt | Sites receiving both | First cue | Second cue | Pair label |
|---|---:|---:|---:|---:|
| 0° | 0 | 100 | 100 | 25.83 |
| 30° | 10 | 100 | 100 | 93.80 |
| 60° | 21 | 100 | 100 | 98.93 |
| 90° | 32 | 100 | 100 | 99.61 |

With surface-fixed vectors at 0°, pair accuracy starts at 99.66%,
falls to 25.83% and returns to 99.66%. The full-turn return is built
in. At half a turn the two inputs occupy disjoint sites. The additive
score argument from Study 19 applies. A nonlinear reader of the two
individually decoded identities could recover the pair. Only our
specified direct linear readout faces this limitation.

## Does one readout work throughout the day?

Compare fits made separately at each delay with one clock-free readout
trained on the same training pairs at ticks 0, 8, …, 56. Evaluate both
on fresh examples at ticks 4, 12, …, 60. Only the shared reader faces
unseen delays. Each seed reuses the same trials across delays, so the
16,384 predictions in a column per tilt are dependent. Pooling increases
training rows eightfold with the same ridge penalty.

The first condition leaves local vectors fixed between pulses. The second
also rotates each vector in two internal coordinate planes at independent
site-specific rates drawn uniformly from −0.6 to 0.6 radians per tick.
The geometry of exposure is identical.

| Tilt | Fixed, separate | Fixed, shared | Internal rotation, separate | Internal rotation, shared |
|---|---:|---:|---:|---:|
| 0° | 91.44 | 53.99 | 91.96 | 25.39 |
| 30° | 97.58 | 72.20 | 97.84 | 25.45 |
| 60° | 99.27 | 96.95 | 99.56 | 26.06 |
| 90° | 99.61 | 99.76 | 99.79 | 26.04 |

The pole-facing control removes changes in the illuminated set. Even
there, internal rotation defeats transfer across delays for this shared
reader. At the eight trained delays it gets 75.23% with internal
rotation. That comparison leaves room for both limited readout capacity
and poor generalization. The experiment makes no claim that rotation
destroys information or that a clock alone guarantees recovery.

The fixed-surface condition uses a Möbius update on arrival and static
storage between arrivals. There is no fluid simulation, learned orbit,
gravity or evidence that a spherical surface is optimal. A time-indexed
mask over a flat array yields the same observations.

## Reproduce

Run `OPENBLAS_NUM_THREADS=1 python3 planet.py` and
`OPENBLAS_NUM_THREADS=1 python3 -m unittest -v test_planet` with Python
3.12.16 and NumPy 2.3.5. The tests rotate the points instead of the
source to check illumination and replay the recorded counts. The JSON
hit axes are seed, tick, separate/shared fit, then first/second/pair.
