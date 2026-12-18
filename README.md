# Proofs of Erdős Problem #982 and the Fishburn Conjecture for Sufficiently Large Convex Polygons

[Read the manuscript](Pinned-distances.pdf) · [Download the LaTeX source](main.tex) · [Erdős problem 982](https://www.erdosproblems.com/982)

**Research draft · 18 December 2026 · 44 pages**

The proposed proofs concern **sufficiently large orders**. The threshold is not explicit. The arguments await independent expert review and have not been formalized in Lean.

## The question

At each vertex of a strictly convex polygon in the real plane, count the distinct positive distances to the other vertices. Write $D_p$ for this count at vertex $p$. Can the average fall below $(n-1)/2$?

The manuscript proposes a proof that, for all sufficiently large $n$,

$$
\sum_p D_p \ge \binom{n}{2}.
$$

Averaging would give a vertex with at least $\lfloor n/2\rfloor$ distinct distances. The manuscript also proposes a classification of equality and a positive-proportion version of the single-vertex bound. The all-orders questions remain unresolved here.

## Reading guide

| Pages | Content |
| --- | --- |
| 1–2 | Main theorem, equality models and the single-vertex consequence |
| 3–12 | Concentration, recovery of a regular or alternating angular grid, and the cost of changing its vertices |
| 13 | A positive proportion of vertices meet the distance bound |
| 14–34 | Supporting estimates in Appendices A–D |
| 35 | Reproduction of the extremal counts |
| 36–42 | A stronger estimate for isosceles pairs. Sections 1–6 do not use Appendix F. |
| 43–44 | References, open problems, AI disclosure and acknowledgments |

## Rebuilding the paper

Use pdfLaTeX with the packages listed in the preamble of [main.tex](main.tex). A full TeX Live installation is suitable. Run the following command three times to settle references and bookmarks.

```sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -jobname=Pinned-distances main.tex
```

The source includes the figures and bibliography. No external data, figure files or bibliography processor are required. Compiling the document checks typesetting only.

## Provenance and feedback

AI systems generated the proposed mathematical ideas, arguments and text under human direction. Page 44 describes the models and human contributions. The human contributors claim no credit for the mathematical discoveries or proofs.

Independent scrutiny is welcome. When reporting a potential gap, please identify the page and statement, the inference in question, and any extra hypothesis it appears to require.

## License

[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0). See [LICENSE](LICENSE) for scope and suggested attribution.
