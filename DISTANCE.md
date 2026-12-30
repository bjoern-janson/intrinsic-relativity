# 10 · Who is closer?

[Evidence, limits and prior work](EVIDENCE.md)

Two partners are within arm's reach in a shared simulation. One can
answer you sooner. Which one's touch can you reliably reconstruct first?

| From your position | First solicited reply | Exact gesture, serial | Exact gesture, overlapping |
|---|---:|---:|---:|
| B, nearer in round trips | 6 | 18 | 8 |
| C, farther in round trips | 8 | 16 | 9 |
| B given C's interface | 6 | 12 | 7 |

Times are worst-case ticks. **With unequal question menus, changing the schedule can
reverse the order while the links stay fixed.** The third row is the matched control. With equal questions and
equal scheduling the shorter link wins in both comparisons.

## What the simulation supplies

Three sites exchange messages. Rows send, columns receive. We stipulate
one-way propagation times, no coordinates, no loss, no queueing and instant
remote computation. The local reader knows when it sent each question and
when the answer arrived. No remote timestamp is returned.

| Source | A | B | C |
|---|---:|---:|---:|
| A | 0 | 2 | 5 |
| B | 4 | 0 | 5 |
| C | 3 | 4 | 0 |

An echo recovers the round-trip distances 6, 8 and 9. Relabelling the sites
just relabels this geometry. Reverse every link and the entire round-trip
matrix stays fixed. From A, an unsolicited new decision from B could now
arrive in 2 ticks instead of 4. Every solicited reply still takes 6.

**Why even adaptive interrogation fails here.** Hold each gesture fixed.
Both networks start with the same local record. The same request produces
the same answer after the same sum of delays. Induct on the transcript.
No choice of subsequent questions breaks the tie. A synchronized remote
clock, changing gesture or independent one-way signal could change this
conclusion. This model does not infer a spatial embedding or locate an
experience. Its link times are assumptions, not measured physical distances.

## From MATRIX to a touch

We adapt the [MATRIX corrective frontier and diagnostic memory example](https://github.com/bjoern-janson/matrix/blob/5bca7ec6508e9d7ca1008ba745748281139fcfac/README.md)
and [execution contract](https://github.com/bjoern-janson/matrix/blob/5bca7ec6508e9d7ca1008ba745748281139fcfac/formalization/EXEC_V1.md).
The singleton-versus-structured question separation comes from that work.
Here we compare its ordering across delayed links and two schedules.
No learning or improvement from feedback is claimed.

- **Hidden state.** Two fingers each press or release, giving four gestures.
  The partner holds one gesture through the trial. A locally predicted
  hand is already visible. The remote interface sends only requested bits.
- **Questions.** B answers “is it exactly this gesture?” for any of the four.
  C also answers “is this finger pressed?” for either finger. No query can
  transmit the entire gesture. In a system allowing two bits in one reply,
  both partners could finish in one round trip.
- **Correction.** Commit the actual gesture by the deadline. The display
  can change until commitment. A later correction cannot undo an experience
  already presented. The task scores only the final display.
- **Policy.** One tree must work for all gestures still possible. Its
  executor sees only replies. The analyst knows the gesture to score the
  run. Each certificate tree stores a question index, yes subtree and no
  subtree, with gesture numbers at the leaves.

With any two candidates, either partner needs just one question. With all
four candidates, two serial exact guesses can both fail and leave two
possibilities. Three suffice. At C the two finger answers identify the
gesture, and a single binary answer cannot distinguish four states.

In MATRIX terms, after two rounds at B every proper subset is correctable,
but all four together form a minimal obstruction. Thus knowing the cost of
distinguishing every pair still leaves the full deadline undetermined.

### Scheduling changes the ranking

Serial requests wait for the preceding reply. In the overlapping condition
pick all questions in advance and launch one per tick starting at zero.
Three exact guesses have four unique answer patterns, including three
negative answers. Two exact guesses leave two gestures with the same
pattern. Two finger questions suffice at C. The last required answer arrives
at round-trip time plus the number of questions minus one.

For serial links with round-trip times b < c, C wins when 2c < 3b.
For overlapping requests B wins when b + 2 < c + 1. The chosen delays
satisfy both. The endpoints have different available questions by design.
Giving B the same interface as C removes the reversal.

### Correct predictions before contact

For illustration only, assign counts 990, 5, 3 and 2 out of 1,000 to
the four possible gestures. With zero replies, displaying the most likely
gesture scores 99%. With two serial replies at B the optimum reaches 99.8%
and still fails the four-gesture guarantee. No empirical prior is implied.

Change only the remote gesture while holding the local past fixed. Until
the first reply, no local display can depend on that change under this
protocol. Even a correct guess at tick zero fails this causal test. One
reply can reveal a difference before it identifies the entire gesture.

## Verification

Run `python3 distance.py` for the [certificate](distance.json) and
`python3 -m unittest -v` for the full suite. The [solver](distance.py)
maximizes correct weight, with all weights positive, and separately checks
each candidate for guaranteed success. The [tests](test_distance.py)
independently combine every attainable success set of binary trees through
depth three, test all candidate subsets, and compare timestamped replies
under direction reversal. The overlapping comparison uses the shortest
fixed lists. No subjective unity or location follows from these timings.
