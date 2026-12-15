STATUS: SOLVED

Lane 06 — exact directed global minimum cut in general simple unweighted
digraphs, including antiparallel arcs. The algorithm returns a cut
partition and its value using only directed cut queries. It succeeds
with probability at least 1 − exp(−2) within O(n^(11/6) log(2n)) queries;
amplification is given in the paper.

- Proof and algorithm: [PDF](paper/main.pdf) and [TeX](paper/main.tex).
- Adversarial analysis and source audit: [review](REVIEW.md) and [literature](LITERATURE.md).
- Exact replay: 4,164 exhaustive digraphs, 150 seeded digraphs, parallel
  pseudo-orientation and dense positive-cut checks; see [log](verify.log).
- Lean 4.37.0-rc2 and pinned Mathlib: core built under the shared lock with
  zero errors, zero sorry, and 11 axiom checks reporting only propext,
  Classical.choice and Quot.sound; see [build log](lean/build.log).
  This formalization covers the finite reduction, not the published
  oracle black boxes or the probability/query analysis.

No push, publication, or email was performed.
