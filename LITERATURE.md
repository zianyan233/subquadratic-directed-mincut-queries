# Literature audit — December 15, 2026 cutoff

Searched arXiv-indexed literature, proceedings and publicly discoverable
citations by title, identifier, author combinations, and exact
directed/global/cut-query wording. Dated searches included November 4
through December 15, 2026. Primary sources were checked; no separate
publication answering the same exact global directed cut-query question
was located. This is not a guarantee about unpublished or unindexed work.

| Work | Relevant result / model boundary |
|---|---|
| [Bals–Tinca–Nazari, arXiv:2607.26630v2](https://arxiv.org/pdf/2607.26630v2) | Nov. 4 revision: Thm. 9.1 gives an integral pseudo-orientation in \(O(n^{9/5}\log n)\); Lemma 8.1 gives orientation-aware row counts and Lemma 9.2 gives cut equivalence. Thm. 9.6 gives a witness for exact \(s,t\) min-cut in \(O(n^{5/3}\log n)\) **additional** queries with the rule. §10 lists the directed global question as open. |
| [Ghosh–Kuchlous–Mehra–Mukhopadhyay, ESA 2026](https://doi.org/10.4230/LIPIcs.ESA.2026.156) | Corollary 6 gives \(O(n^2)\) directed cut queries and polynomial time for general digraphs. §6 asks for truly subquadratic queries or lower bounds. |
| [Fleischmann–Mukhopadhyay–Sanyal, arXiv:2611.06906](https://arxiv.org/abs/2611.06906) | Nov. 4. \(\widetilde O(n^{5/3})\) randomized reachability via exact balance; Appendix D includes antiparallel arcs. Not a global min-cut result. |
| [Directed reachability (August online manuscript)](https://yangpliu.github.io/repo/directed-reachability-cut-queries/paper.pdf) | Reports \(\widetilde O(n^{3/2})\) reachability using fractional near-balance; no exact global min-cut theorem and not a dependency. |
| [Khanna–Putterman–Song, arXiv:2607.21390](https://arxiv.org/abs/2607.21390) | Near-linear DAG reachability and general directed cycle detection, not exact global cut. |
| [Fleischmann–Li–Saranurak–Wang, arXiv:2610.10898](https://arxiv.org/abs/2610.10898) | Almost-linear explicit-input time using arborescence sampling and flows; not a cut-query bound. |
| [Chekuri–Quanrud, ICALP 2021](https://doi.org/10.4230/LIPIcs.ICALP.2021.49) | Exact rooted/global small-weight connectivity in explicit-input time; small-sink degree bounds and large-sink sampling are conceptual antecedents. |
| [Cen et al., arXiv:2111.08959](https://arxiv.org/abs/2111.08959) | Directed partial sparsification and flow reduction for explicit input. |
| [Kenneth-Mordoch, arXiv:2610.23461](https://arxiv.org/abs/2610.23461) and [Lee, arXiv:2611.03107v2](https://arxiv.org/abs/2611.03107v2) | Global min-cut query results for **undirected** graphs. |
| [Chen–Cheung–Lin–Tsai, arXiv:2602.12668](https://arxiv.org/abs/2602.12668) | Streaming sparse certificates for directed node connectivity; a different task and resource measure. |

Both supplied local references (existing_repos.txt and
nanongkai_cutquery_brief.md) were checked. The inventory showed no
matching repository entry for exact directed global cut queries. The
brief is about the different reachability question and discusses the
skeleton/net-degree identity; neither its task nor its tentative
original-orientation recovery suggestions are taken as a solution.
