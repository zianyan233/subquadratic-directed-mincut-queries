# Directed global min-cut with truly subquadratic cut queries

Given only directed cut queries to a general simple unweighted digraph,
the algorithm returns an exact global minimum cut and its value with
probability at least \(1-e^{-2}\), using \(O(n^{11/6}\log(2n))\) queries.
Antiparallel arcs are allowed. This is not merely terminal reachability
or the zero-cut test.

[Paper (PDF)](paper/main.pdf) · [TeX](paper/main.tex) ·
[Adversarial review](REVIEW.md) · [Literature audit](LITERATURE.md) ·
[Exact replay log](verify.log) · [Lean build log](lean/build.log)

## Proof idea

Preprocess one cut-equivalent pseudo-orientation. In either direction,
deleting one vertex from a minimum side of size \(k\ge2\) shows that
every vertex on that side has out-degree at most \(2(k-1)\). Recover only
the low-degree rows for small sides. For large sides, sample against one
fixed root and test both terminal orders with the same pseudo-orientation.
Balancing row and terminal-query costs gives \(11/6\).

The paper cites two black-box theorems of Bals, Tinca and Nazari and gives
the global reduction, plus a dense positive-cut communication lower bound.
The Lean core covers finite combinatorial steps, not the underlying oracle
algorithms.

## Reproduce

Run the exact replay with Python 3.10+ and no third-party packages:

    python3 verification/verify.py

With Elan and the pinned toolchain, get Mathlib caches once:

    cd lean
    lake exe cache get
    cd ..

Then build and print the axiom audit under the shared lock:

    python3 lean/build-with-lock.py

To rebuild the paper, run pdflatex main.tex twice from the paper directory.

Source question: [ESA 2026, §6](https://doi.org/10.4230/LIPIcs.ESA.2026.156).
Prerequisites: [arXiv:2607.26630v2, Theorems 9.1 and 9.6](https://arxiv.org/abs/2607.26630v2).
