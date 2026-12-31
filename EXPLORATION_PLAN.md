# Study 17 · Design

Written before the census in the same working session. No independent
registration. The motivating question is whether an integrated search
benefits from leaving some avenues outside the reach of a common ranking.

Three lanes of unknown depth, three workers, 24 work units. One unit
uncovers the next cell in a lane, with no duplication. One lane contains
a rare outcome at depth 7 through 21 inclusive. A hint at depth 1 in
one lane may be correct or wrong. A stronger marker appears on the
target lane at depth 2, 3, 4, 5 or 6, or never. Enumerate the full
product of lane, hint lane, depth and marker. Give separate means for
correct and misleading hints. Do not treat the grid's hint frequency
as a prior for real problems.

Compare independent round robin with an integrated controller preserving
three separate queues. Neither communicates. For a single conference
after r complete round-robin rounds, r = 1 through 6, pay one work unit
to pool all evidence. Commit remaining work to the marker lane if known,
otherwise to the hint. A protected version spends alternating units on
the chosen lane and the cyclic local queue starting at lane zero.
No second conference. Include the same comparisons with free pooling
and a three-unit conference. A conference spends budget even when
participants ignore its advice in a control. No policies use the prize
as feedback. Continue to budget exhaustion.

Primary outcome is reaching the rare cell. Recovery means reaching it
despite a misleading hint. Report coverage as distinct cells, as lanes
reaching depth four, and as distinct depths irrespective of lane.
Compare immediate versus delayed pooling separately on true and false
hints, including worlds without markers. A universal advantage of delay
fails if early commitment has higher success in any stratum. A claim
that separate controllers are necessary for the independent trajectory
fails if a pooled controller reproduces it with the same resources.
