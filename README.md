# Exact Global Minimum Cut in Directed Graphs with Truly Subquadratic Cut Queries

**Yuanhongde Wang** · Independent preprint · 15 December 2026

[Paper](paper/main.pdf) · [LaTeX](paper/main.tex) · [Internal AI review](REVIEW.md) · [Literature](LITERATURE.md)

The algorithm finds a global minimum directed cut and its value with
probability at least $1-e^{-2}$, using $O(n^{11/6}\log(2n))$ directed
cut queries in the worst case. It applies to loopless simple unweighted
digraphs and allows antiparallel arcs. Even on failure it returns a
nontrivial cut and its true value, not a certificate of optimality.

## Which question?

[Bals, Tinca and Nazari, v2 §10, p. 25](https://arxiv.org/pdf/2607.26630v2#page=25)
ask for a subquadratic algorithm for directed global minimum cut.
This is a bounded-error randomized answer. It improves on the quadratic
bound in [Ghosh et al., ESA 2026, Corollary 6](https://doi.org/10.4230/LIPIcs.ESA.2026.156).
It does **not** give the linear bound discussed in their §6, a
deterministic subquadratic algorithm, or a weighted-graph result.

## Proof idea

The algorithm computes a cut-equivalent pseudo-orientation once.
Deleting a vertex from a minimum outgoing side of size $k\ge 2$
shows that every vertex on that side has out-degree at most $2(k-1)$.
It therefore suffices to reconstruct the low-degree rows for small
sides, using the reversed orientation for small incoming sides.
For large sides, sample vertices against one fixed root and test both
terminal orders. Each terminal call starts from the original saved rule.
Balancing the row and terminal costs yields the exponent $11/6$.

The paper uses [Theorems 9.1 and 9.6 of the November 4 revision](https://arxiv.org/pdf/2607.26630v2#page=23)
for preprocessing and terminal cuts. It also proves a separate
$\Omega(n/\log n)$ lower bound on dense, strongly connected instances.

## Verification

- [Lean source](lean/DirectedGlobalCut.lean), [11 axiom probes](lean/Probe.lean)
  and [cold check log](lean/build.log). The formalization covers the
  finite identities, degree bound, row restriction, transpose and
  terminal witness implications, not the oracle primitives, probability
  analysis, query bound, or communication lower bound.
- [Exact Python checks](verification/README.md) and [replay log](verify.log).
  These use reference implementations for the two oracle interfaces,
  not the query-efficient subroutines.
- [Scope and versions](STATUS.md), [citation](CITATION.cff) and [MIT license](LICENSE).

With Python 3.10+, Elan, Git and a standard Lean environment, run:

```sh
python3 verification/accept.py
python3 verification/verify.py
cd lean
lake exe cache get
lake build DirectedGlobalCut
lake env lean -DwarningAsError=true Probe.lean
```

The cache step can be skipped if the pinned libraries are provisioned.
To regenerate the manuscript, run
`pdflatex -no-shell-escape -halt-on-error main.tex` twice in `paper/`.

AI assisted with the mathematics, writing, formalization and checking.
This preprint has not undergone external peer review.
