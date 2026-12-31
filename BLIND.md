# 22 · The blind copy

Can a copier preserve a distinction without first knowing what it means?
Imagine a flash drive containing a conversation in a language the copier
cannot read. Strip the problem down to eight classical bits.

**Every source bit can affect the copy even when no individual destination
bit gives any statistical clue about any individual source bit.** On an
eight-site ring, one familiar local rule achieves this while preserving
all 256 configurations. On nine sites the same rule loses two bits.

[Run](blind.py) · [Results](blind.json) · [Independent checks](test_blind.py)

## First, separate copying from moving

Start with source A, blank B and blank relay M. Only corresponding sites
interact in this first experiment. XOR into the target leaves the control
untouched. No messages, file structure or meaning are supplied. The contact
schedule, site correspondence, binary encoding and ready blanks are supplied.

| Contact per site | Final A | Final B | Exact B out of 256 |
|---|---|---|---:|
| None | A | 0 | 1 |
| A into B | A | A | 256 |
| A into M, M into B, A into M | A | A | 256 |
| Swap A and B by three XORs | 0 | A | 256 |

The relay temporarily carries the bit. The last operation clears it. An
observer inspecting M afterward sees the same empty record as with no
contact. The swap is a transfer. Only the two middle rows leave both
copies available for an arbitrary input.

**Minimum interaction depends on the demand.** Suppose all influence
from A to a downstream reader crosses a cut with a fixed schedule of k
binary transmissions and no other source-dependent side channel. Hold
other initial conditions fixed. At most 2^k transcripts are available.
Two sources sharing a transcript must give the same downstream result.
For zero-error recovery of all 256 sources, k must therefore be at least
eight. Direct contact attains eight. This counts bits across the cut,
with no claim about duration, energy or the number of simultaneous gates.

## What must a copy do?

Give both rings identical future commands. A command names a site and asks
whether its bit differs from its clockwise neighbor. It leaves the ring
unchanged. All possible command sequences agree exactly when the eight
edge answers agree. Knowing one starting bit and those answers fixes the
ring by walking around it. Each behavior therefore belongs to exactly
two patterns, a source and its complement.

Seven transmitted bits suffice for this behavior. Send seven consecutive
edge answers, set the first output site to zero, then propagate around
the line. The final edge follows by parity. Seven are necessary by the
same counting argument for 128 behaviors. The code calls the resulting
representative *normalized*. It uses a multistep operation outside the
one-round census below.

## Exhaust every local rule

Each destination site sees the left, center and right source bits. A
single shared truth table maps the eight possible triples to one bit,
giving 256 rules and 65,536 rule–source trials. Writes are simultaneous
into a new blank ring. Each new ring can feed the same external copier.

| Requirement for every source | Passing rules |
|---|---|
| Identical arrangement | 204 |
| Identical answers with the same commands | 51, 204 |
| Entire source recoverable with the rule known | 15, 51, 85, 105, 150, 170, 204, 240 |
| Original answers recoverable with decoding | The eight above plus 60, 102, 153, 195 |

Rule 51 complements every bit. It never gives the identical arrangement
in one round and always gives identical behavior. Normalization gives
the same behavior too, but loses the initial orientation permanently.
A descendant with direct site access could tell the orientations apart
after Rule 51 if it knew the rule. After normalization it cannot.

### The apparently blind channel

Rule 150 writes the XOR of three neighbors including the center.
Take each source exactly once, with equal weight. For each of the 64
source–destination site pairs, the four possible joint bit values occur
64 times each. Even fixing one contributing bit leaves the other two
free to balance the parity. Yet flipping that bit while holding the rest
fixed always flips exactly three outputs.

Which outputs together reveal source site zero? Number sites from zero.
Exhausting all 256 subsets finds a unique smallest set, five sites:

    x[0] = y[0] XOR y[2] XOR y[3] XOR y[5] XOR y[6]

All other sites follow by rotating the formula. Its minimality also follows
because every output pattern occurs. Omit any of the five and two outputs
differing just there give opposite answers. Under uniform inputs even the
best four-site reader is at chance for that bit.

Why the size limit? Two sources collide exactly when their XOR difference
d obeys d[i+1] = d[i] XOR d[i-1]. From starting bits a,b the sequence
repeats a,b,a XOR b. All three nonzero possibilities have period three.
They fit a closed ring exactly when its length is divisible by three.
Then each output in the image has four preimages. Otherwise it has one.
The code checks lengths 3 through 12.

## What reaches the hundredth generation?

Track the number of distinct records across the original 256 sources.
Also compare each generation directly with its ancestor, without decoding.

| Channel | Distinct at 1 | At 2 | At 8 | At 100 | Exact ancestor matches at 100 |
|---|---:|---:|---:|---:|---:|
| Direct | 256 | 256 | 256 | 256 | 256 |
| Normalized | 128 | 128 | 128 | 128 | 128 |
| Rule 60 | 128 | 64 | 1 | 1 | 1 |
| Rule 150 | 256 | 256 | 256 | 256 | 256 |
| Rule 170 | 256 | 256 | 256 | 256 | 16 |

Rule 60 stores adjacent differences. Its first record tells us every
original edge answer, just as normalization does. Reapplying it destroys
one more bit each round until only zero survives. Normalization is
idempotent. **Two equally informative first records have different futures
under their respective copying rules.** A translator between generations
could change this result.

Rule 150 returns exactly every fourth round on eight sites. Squaring
the update twice cancels duplicate XOR terms, leaving the center and
the two sites four away, which coincide and cancel. Rule 170 shifts one
site each round. At 100 it has shifted by four, so only 16 patterns match
directly although all are recoverable. The generation must be known to
undo an arbitrary shift. None of the rings builds its own copier.

## What the experiment establishes

For a target question q and record r, successful decoding requires
r(x) = r(x') to imply q(x) = q(x'). Otherwise the same record demands
two answers. Conversely, assign each occupied record its common answer.
This is the [recoverability criterion](IDENTIFIABILITY.md) applied to a
copy. Single-bit sensitivity alone is insufficient. Rule 60 responds to
every single flip while losing the difference between complements.

The experiment needs a physical distinction to have a modeled effect
somewhere along the path for it to survive downstream. It requires no
semantic interpretation by the transmitting gates. It cannot determine
whether interaction entails experience, whether a witness continued, or
how to replicate atomic or quantum states.

The finite-ring algebra has precedent. See [Formal Languages and Finite
Cellular Automata](https://content.wolfram.com/sites/13/2018/02/03-1-5.pdf)
on Rule 150 and periodic boundaries. The study uses these established
rules to compare causal sensitivity, single-site evidence and inheritance.

## Replay

From the repository root with Python 3.10+ and the standard library:

```sh
python3 blind.py > /tmp/blind-replay.json
cmp blind.json /tmp/blind-replay.json
python3 -m unittest test_blind
```

In each generation entry the three counts are distinct records, exact
ancestor matches and unchanged edge behavior. Generation zero is the
original source. All counts concern these noiseless tables.
