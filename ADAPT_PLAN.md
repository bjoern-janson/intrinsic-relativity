# Study 21 · Working design before execution

Compare six known contexts (first cue, second cue, pair label at
delays 16 and 32) at equal weight. Study 20 generator, new seeds
128–159. In each world split the 256 noisy cue pairs in order.
64 train a common decoder, 64 give controller feedback, 128 are held
for scoring. All settings see the same training and calibration inputs.
Choose by observed accuracy alone. Break ties by the first grid index.

Full factorial of five binary choices. Tilt 0 or 60 degrees, speed 1
or 2, no neighbor exchange or a 0.5 nearest-neighbor contribution,
unlimited retention or half-life 16, and two of three writes spent on
the first or second signal. Hold rotation of local vectors off.
Select by context, by task only, by delay only and globally. Compare
with uniform choice in expectation and also the hindsight best fixed
setting. Primary contrast is held-out context choice minus global choice
paired by seed. The claim that explicit context benefits selection here
fails if the mean difference is nonpositive. Check individual tasks,
coordinate ablations and how many calibration examples are needed.
This is a local design note, with no external preregistration.
