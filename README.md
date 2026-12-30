# One-bit eye

Liquid Wood Labs

*What is the smallest change that could count as seeing?*

**[00 · One soup, one seeing](SOUP.md)** starts before the thermostat. If seeing is given, can we tell whether it is a property or an activity?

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

## 02 · Can a host tell whether there is a base?

[Follow the same four rules up a chain of simulators](HOSTS.md). A finite inspection can reveal exactly how a bit depends on its host while leaving the existence of a base undecided.

## 03 · From being seen to being sensitive

[Start with a simulator looking once](GENESIS.md). A passive read leaves no trace in the system. Allow one unconditional change and we can ask how few states suffice for lasting sensitivity.
