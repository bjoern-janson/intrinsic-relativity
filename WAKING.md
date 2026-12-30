# 09 · Waking up

[Evidence, limits and prior work](EVIDENCE.md)

Suppose I leave a message for whoever wakes up. Can they tell whether I
was running in the meantime? Can they tell whether the machine reading
the message is the same one that wrote it?

**A record can settle the first question under a restricted protocol. The
same record can travel intact through every replacement.** We model two
physical questions separately. No instruction in the simulator creates,
destroys or detects a subjective point of view.

## Replace the carrier on any tick

Take [Study 08](THESEUS.md)'s update (A,B) → (B XOR u,A). On each tick,
either write into the existing pair or into an entirely fresh pair and
retire the previous one. There is only one active pair. The auditor sees
site names. The internal reader gets values, no serial number, clock or
outside record of which sites were used.

We enumerated 4 starts × 64 six-tick input strings × 64 replacement schedules
= **16,384 histories**. For each fixed start and input string, all schedules
produce the same value trace, even if the reader is given every past value.

**Reason.** Equal values and equal inputs give equal next values regardless
of destination. Induct. An adaptive reader with the same initial memory
therefore issues the same next query. Couple any random choices identically.
This also covers all future tests as long as future replies depend only on
the matched state and queries. A readable wear mark or an outside observer
who saw a handoff would change the experiment.

For a concrete three-way comparison, drive the swap with u = 1 throughout.

| History | Active values starting at 00 | Final readout |
|---|---|---|
| Same carrier | 00 → 10 → 11 → 01 → 00 | 00 |
| Fresh carrier every tick | 00 → 10 → 11 → 01 → 00 | 00 |
| Save, skip all four updates, restore | 00, then no active readings, then 00 | 00 |

The first two match throughout. The third matches at waking only. A copy
also inherits a note saying “I remember writing this.” In this model the
note can be accurate about the chain of events and silent about the carrier.

## Can I leave evidence that an update occurred?

Let the reader design a protocol in advance. A message is encoded as one
of M distinct starting states from N possibilities. During the interval
either the exact start is restored without an update, or a fixed rule f
runs for an unknown positive number of steps up to H. At waking the reader
knows the code and rule and sees just one final state. It must recover
**both the original message and whether any steps ran**, without error.

The signal is trusted only within this experiment. A spurious marker write
or an archive restored to the updated state breaks that assumption. Even a
perfect result cannot exclude a pause between two updates.

For start x, give x the label (x, stopped) and every member of
{f(x), …, fᴴ(x)} the label (x, ran). A decoder exists exactly when no
record receives conflicting labels. This is the project's recoverability
test. Repeated positive records for the same message are harmless.

### Exact capacity for N states

| Allowed rules | Largest M for finite H ≥ 1 | Unbounded H |
|---|---:|---:|
| Reversible | floor(N / (H + 1)) | 0 |
| Unrestricted deterministic | floor(N / 2) | floor(N / 2) |

For a permutation a repeat within the first H steps implies a return to
the start within H steps, by undoing the shared prefix. That confuses
“ran” with “stopped.” Each message therefore consumes H + 1 distinct
states. Different messages cannot share any. Disjoint cycles of length
H + 1 attain the bound, with one selected start per cycle. Every finite
permutation eventually returns, so even one message fails for unbounded H.

Without reversibility each message still needs two states. Map its start
to a private fixed point and leave it there. This attains the bound. For
two bits, start at 0b for payload b and set the first bit to 1 on every
update. The reader retains one bit of personal information and can always
detect at least one update. Preparing a fresh 0 flag for another trial is
a separate operation.

### Exhaustive check at N = 4

Each entry counts rules by maximum message capacity **0 / 1 / 2**. A
capacity of one allows detecting activity with a single agreed start and
carries zero variable payload bits.

| Maximum interval | 24 permutations | 232 other rules |
|---|---|---|
| 1 | 1 / 14 / 9 | 0 / 100 / 132 |
| 2 | 10 / 14 / 0 | 0 / 220 / 12 |
| 3 | 18 / 6 / 0 | 0 / 220 / 12 |
| 4 or longer | 24 / 0 / 0 | 0 / 220 / 12 |

The 12 lasting two-message rules have a simple count. Choose two fixed
points in six ways and pair the remaining two starts with them in two
ways. Each message has room for only one positive record, which must be
fixed once two ticks are possible.

## Where did the lost information go?

A locally persistent marker need not imply globally irreversible physics.
Give each visible record H hidden phases. For each payload b use the cycle

(0b, 0) → (1b, 0) → (1b, 1) → … → (1b, H−1) → (0b, 0).

Leave unused states fixed. This is a permutation. With phase zero prepared,
the visible flag behaves like the permanent marker for H ticks, then clears.
For this exact visible marker, H hidden possibilities behind 1b are
necessary. A repeated joint state sooner would imply an early return to
the start. The requirement concerns available states, not H bits of storage.

This connects to the leaf and tree. The same record can look permanent
inside a part while the larger system still cycles. Conversely, observing
a lasting record for a finite window cannot tell the reader which of these
implementations produced it.

## Evidence limit and reproduction

Material turnover is explicit. Whether the same witness persists through
one update is unspecified. Replacing the material on every tick is one
physical counterexample to identifying material continuity from memory.
Calling every tick a new experience adds an interpretation without changing
the observations. The experiment provides no reason to favor that reading
over a continuing subject.

Run `python3 waking.py` and `python3 -m unittest -v`. The [program](waking.py)
generates [waking.json](waking.json). The [tests](test_waking.py) compare
the decoder against explicit labelled paths for every nonempty codebook
and every four-state rule, check the swap against Study 08, and verify
the hidden-phase construction through H = 32. The general bounds above
are elementary counting arguments.
