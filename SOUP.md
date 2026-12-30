# 00 · One substrate, one occurrence

[Intrinsic Relativity](README.md) · [Research framework](FRAMEWORK.md)

**Interpretation.** We hold one occurrence of witnessing fixed and vary how we describe it. This is a question about the language of the model.

Suppose there is one undivided reality, the “soup,” and witnessing occurs once. Here the original term *seeing* means witnessing. We grant no ability to remember, report, compare or act on it. “Once” means one stipulated fact. We have no clock with which to count events.

Is seeing what the soup **is**, what it **does**, both, or neither?

## Start with the limit

One soup need not have only one possible state. For this first model we make the stronger assumption that we can distinguish just one configuration, s. We have no input, output or before-and-after record. The two trials in [01](EYE.md) already require more.

There are two different questions here. Can we express the same fact in two ways? Must we interpret those expressions the same way?

## One fact in two forms

Try a property P(s) and a relation R(s,s). On a singleton every unary property can be translated to a binary relation and back without loss.

| Where P holds | Where R holds |
|---|---|
| Empty set | Empty set |
| {s} | {(s,s)} |

Put a pair (s,s) in R exactly when s belongs to P. Recover P by reading the diagonal of R. There are no other pairs to forget. If both expressions describe the stipulated seeing, we occupy the second row. Saying both adds no second occurrence.

The translation supplies no evidence that a relation is an activity, or that a property is the essence of reality. An arrow drawn from s to s could equally record identity. Interpreting it as something happening requires an extra premise.

With two distinguishable configurations a relation can contain (a,b) with a different from b. Reading only the diagonal would lose that fact. This locates a limit of the translation. Two configurations by themselves still say nothing about experience.

## What would rule out each reading?

Keep the occurrence fixed. Allow two independent descriptions of it. These are labels in our analysis, never two bits stored inside the soup.

| Reading | Interpretation |
|---|---|
| Is only | Seeing is a quality of the soup. No activity is attributed. |
| Does only | Seeing happens as an activity of the soup. We do not classify it as a constitutive quality. |
| Both | The soup's nature is expressed in this very activity. |
| Neither | Seeing is given before we assign a bearer or a doer. Both descriptions are declined. |

“Neither” here declines the classification. If “is” includes every true statement about the soup, or if every occurrence counts as something the soup does, the options change. With no definitions at all the question may simply be undecided. Undecided does not mean neither.

The [script](soup.py) filters these four readings under explicit assumptions. The filters are premises, not discoveries. Requiring at least one description excludes neither. Requiring the descriptions to agree as well leaves both. Requiring activity to change the sole modeled state excludes does and both. Combining all three demands leaves no consistent reading.

No observation inside this model chooses those premises. That is the stopping point. **Would seeing still count as something happening if absolutely nothing changed?**

Run `python3 soup.py` and `python3 -m unittest -v`. The [checks](test_soup.py) cover both translations, the smallest failure of the diagonal translation and the consequences of the premises.
