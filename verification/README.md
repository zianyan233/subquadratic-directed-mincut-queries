# Exact replay

From the project root:

    python3 verification/verify.py

The finite replay is exact: additional graph generation is seeded, and
sample-miss probabilities are checked as exact rationals from complete
terminal tables. The checker supplies the orientation as a coefficient
rule, tests row recovery through one-set cut queries, and compares the
sparse max-flow witness with the brute-force restricted objective.
It exhausts all labelled simple digraphs through four vertices for all
thresholds and roots, checks doubled pseudo-arcs induced by cycle reversal,
and checks the dense communication gadget. The published preprocessing and
terminal primitives are supplied as reference interfaces, not benchmarked.
