# Adversarial review — Lane 06

This is a self-review and finite replay, not peer review or an end-to-end
formalization of the cited results.

## Upper-bound challenges

| Objection | Resolution |
|---|---|
| The terminal theorem does not solve a global problem. | Small tail or head is covered by reconstruction; otherwise sampling separates a fixed optimum from the root. Every terminal candidate is an actual global feasible cut. |
| Paying for \(n^{9/5}\) preprocessing per terminal pair loses the exponent. | Theorem 9.6 of the cited v2 explicitly costs \(n^{5/3}\log n\) additional queries given the saved pseudo-orientation. Start each residual run from that unchanged rule. |
| The pseudo-orientation can have parallel arcs in one direction. | Reconstruct multiplicities, not support. Prove the simplicity inequality in the original graph, then transfer degrees to the representative. |
| The oracle cannot query an oriented biclique. | Partition a row by known orientation coefficient; query only symmetric skeleton sums, then weight each group. |
| Discarding high-degree outgoing arcs can introduce false cuts. | Contraction keeps the high set outside every candidate tail. An omitted arc hence cannot contribute. If the high set is empty, solve explicit global min-cut; if the low set is empty, skip. |
| Deletion fails for singletons; an incoming side is wrongly treated as outgoing. | Test both singleton types directly. For small heads use the transposed rule, then complement the witness back to the original convention. |
| A fixed root may lie on the wrong side; there may be many optima. | Check both terminal orders. It suffices to separate one fixed optimum. Repeated independent samples are allowed; skip a sample equal to the root. |
| A returned witness certifies optimality. | It certifies the feasible value, not optimality. The claim is bounded-error, not zero-error. Arbitrary capacity weights are outside scope. |

## Independent algorithm angles

- **Directed Nagamochi–Ibaraki / branchings.** A union of \(k\) rooted
  out-branchings and \(k\) in-branchings, arc-disjoint within each pack,
  implies global value at least \(k\). A naive greedy packing is invalid:
  in the bidirected four-cycle the value is 2, but deleting the
  0-rooted tree \(0\to1,1\to2,0\to3\) deletes both arcs out of
  \(\{0,1\}\). Greedy failure is not a certificate of value below 2.
  See [Gabow's matroid approach](https://doi.org/10.1006/jcss.1995.1022).
- **Cactus.** The strongly connected graph with arcs \(r\to t\),
  \(t\to v\), \(v\to r\) for all intermediate \(v\) has \(2^{n-2}\)
  value-1 cuts containing \(r\) and omitting \(t\). The undirected
  quadratic cut-counting argument does not transfer. This does not rule
  out a different compact directed representation or finding one cut.
- **Star contraction / partial sparsification.** Take balanced bidirected
  cliques \(A,B\), all \(B\to A\) arcs and only \(k\) arcs \(A\to B\),
  with \(1\le k<\min(|A|-1,|B|-1)\). The unique minimum outgoing side
  is \(A\). If every vertex samples a uniform outgoing arc independently
  and all are contracted, survival is at most
  \((1-|A|/(n-1))^{|B|}=\exp(-\Omega(n))\). A cheap outgoing side need
  not be protected against incoming arcs. Partial or explicit-input
  sparsification is not in itself an implementation with this oracle.
  The low-row argument instead proves exact preservation on a restricted
  family of feasible sides.
- **Isolating cuts.** The directed outgoing cut is submodular but not
  necessarily posimodular: for \(0\to1,2\to1\), sets \(\{0,1\}\)
  and \(\{1,2\}\) have summed cost 0, while their two differences have
  summed cost 2. Difference-set uncrossing used for disjoint isolating
  regions does not follow from submodularity alone.

## Independent lower-bound angles

- **Communication:** The paper gives an additive dense strongly
  connected disjointness gadget with exact values 1 versus 2, and a unique
  value-1 cut for a unique intersection. Its bounded-error lower bound
  is \(\Omega(n/\log n)\), not near-quadratic.
- **Fooling set / rank:** The same disjointness matrix has fooling set
  \((X,[b]\setminus X)\) for all \(2^b\) sets \(X\); two distinct sets
  cannot give both cross-pairs disjoint. The matrix is the \(b\)-fold
  tensor product of the full-rank two-by-two disjointness matrix.
  Either deterministic argument yields only \(b\) bits. The
  \(\binom n2\)-dimensional spanning collection of skeleton cut
  functionals, obtained by singleton and pair polarization, proves a
  reconstruction dimension, not a lower bound on a single optimum value.
- **Dense positive hiding:** The asymmetric cliques above fool a
  same-side terminal pair and symmetrized cut minimization; they do not
  fool arbitrary adaptive cut queries. Their highly unequal degrees give
  away the blocks. A near-quadratic randomized lower bound on the stated
  exact task would contradict the upper bound; this does not resolve
  deterministic complexity separately.

## Evidence and limits

The exact checker injects cut-equivalent orientations, uses brute exact
terminal-reference answers, and solves the sparse stage independently by
integral max flow. Neither it nor the Lean core implements the published
query-efficient primitives. The Lean files verify the finite combinatorial
core, not probability, runtime, or communication complexity.

Earlier replay errors were fixture expectations: the symmetric value of
the dense eight-vertex test is 10, not 6, and the disjointness all-zero
input needs its fixed degree-2 dummy leaf. Both are corrected in the final
verification. Neither correction changes the global upper-bound proof.
