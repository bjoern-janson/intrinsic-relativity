# How do you make something *new* out of nothing?

One-bit eye · Liquid Wood Labs

Fold a blank sheet of paper in half, then open it again. The crease is new to the sheet. The ability to hold a crease was there all along.

Now fold the sheet along the same line. That fold is a new event. Is it a new structure? What if you follow someone else’s folding instructions and make a shape you’ve never seen before?

## What counts as new?

Something can be new to an observer, new in the history of a system, or new in what the system can do. Each claim needs its own evidence.

The hardest question here is whether a system can produce a possibility that was itself absent at the start. If a rule specifies every step in advance, how would we tell whether the result was already there in the rule?

## What counts as nothing?

**Absolute nothing** would leave us without even a rule to run. The moment we write a program, we have already supplied something. Whether anything can arise from absolute nothing remains open.

**Local absence** gives us a question we can test. What is missing here, what already exists, and what is the least we have to supply for the missing thing to appear?

Even an empty container assumes a container. A zero assumes a possible value. If we start with either, we should say why. Sometimes the thing we want to explain is the container itself.

## How we investigate

1. Name one thing that would count as new. Say who could tell it had appeared.
2. List what the construction starts with, including any distinctions available only to an outside observer.
3. Remove one ingredient at a time. Find the smallest case that works and explain why a smaller one fails.
4. Check whether we built the answer into the rule. A capability can be present in a design long before it first appears in behavior.

## The first experiments

This project began with a thermostat and a question about seeing. We use *seeing* to mean subjective experience. The experiments distinguish what we can measure from what we have to assume. A simulated universe is one setting in which to ask these questions. The thermostat is another.

| Study | What we supplied | What we learned |
|---|---|---|
| [00 · One soup, one seeing](SOUP.md) | One distinguishable configuration and seeing as a premise | A property and a relation to oneself carry the same information here. Calling either an activity takes another assumption. |
| [01 · A difference](#01--a-difference) | Two inputs and a fixed response rule | Two response levels suffice for sensitivity. Reversing their labels preserves it. |
| [02 · A chain of hosts](HOSTS.md) | A finite inspection of distinct levels with no confirmed end | The same record can fit a base, an infinite chain or a loop. |
| [03 · The first response](GENESIS.md) | An initially insensitive state, a fixed rule and the ability to change | Three states suffice and are necessary for sensitivity that, once gained, survives every input sequence in this model. |

Study 03 leaves a useful question open. We supplied a rule that could already respond in states the system had yet to reach. **Did we create a capacity, or did we activate one?**

## 01 · A difference

Imagine a thermostat with a single contact. In the cold it closes. In the heat it opens. If we wire it the other way around, has it lost the ability to tell hot from cold?

Begin with one question. **Can changing the input change the response?**

We supply two possible inputs, called 0 and 1. We also choose what to observe as the response. Run two separate trials with the same deterministic rule, setting the input to 0 in one and 1 in the other. Neither trial inherits anything from the other.

Call the rule *sensitive* to this intervention exactly when

$$
r(0) \ne r(1).
$$

With only one possible response, both trials must agree. Allow two possible responses and the entire experiment fits in four rows.

| Rule | Response to 0 | Response to 1 | Sensitive? |
|---|---:|---:|---|
| Always low | 0 | 0 | No |
| Copy | 0 | 1 | Yes |
| Invert | 1 | 0 | Yes |
| Always high | 1 | 1 | No |

Each row describes a different possible device. Swapping the labels on either side leaves the verdict unchanged. A reversed thermostat still distinguishes the two conditions.

### Who can tell?

An observer who knows the rule can recover the input from one response exactly when the rule is sensitive. If the outputs differ, assign each its corresponding input. If they coincide, the same observation would have to yield two different answers.

An observer who **doesn't** know the rule faces a different problem. A response of 1 could mean input 1 under copy or input 0 under inversion. Even knowing the device is sensitive leaves that ambiguity.

The experimenter sets the inputs and compares the outcomes. The device has no mechanism for comparing trials. Calling the response an eye is a question about what might be built from it. The table alone says nothing about experience or a self.

### What we put in

- We chose the boundary between input and response. Whether such a boundary can arise on its own remains open.
- We assumed a fixed rule with no noise, hidden state or feedback. Two observations of an uncontrolled physical device would not establish these assumptions.
- One bit describes the two available response levels. We assume no input frequencies, clock, stored record or internal reader.

### Reproduce

From the repository root with Python 3.10 or later, run

```sh
python3 eye.py
python3 -m unittest -v
```

[The experiment](eye.py) enumerates all four rules. [The tests](test_eye.py) also try every binary decoder and check that relabeling preserves sensitivity. These checks verify the logic of this model. They are not measurements of a physical thermostat.
