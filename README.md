# Erdős #982 and Fishburn’s sum for large convex polygons

[Read the paper](Pinned-distances.pdf) · [LaTeX source](main.tex) · [Problem #982](https://www.erdosproblems.com/982)

For each vertex of a strictly convex polygon, count the different positive distances to the other vertices. Can the average fall below $(n-1)/2$?

This research draft proposes a proof for sufficiently large polygons. The question for all orders remains open here. AI systems generated the arguments under human direction. The paper awaits independent expert review.

| Provisional starting order | Scope |
| --- | --- |
| $2^{935}$ | Fishburn’s sum inequality only. Appendix I states the three geometric assumptions. |
| $2\lceil(73/50)2^{365}\rceil$ | The single-vertex bound in Erdős #982. |

**Reproduce the arithmetic** with [check_fishburn_935.py](check_fishburn_935.py) and Python 3.9 or later. Run `python3 check_fishburn_935.py`. The script checks numerical comparisons. The geometric assumptions, equality classification and all-orders problem lie outside its scope.

[Earlier #982 checks](threshold-checks.zip) · [Finite-order supplement](finite-order-notes.zip) · [License](LICENSE)
