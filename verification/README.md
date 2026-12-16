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
and checks the dense communication gadget. The cited preprocessing and
terminal primitives are supplied as reference interfaces, not benchmarked.

The proof also describes a worst-case fair-bit sampling variant. The
finite replay checks the uniform-vertex version.

The package checker below recomputes all distributed file digests and
compares the probe names and source digests with the recorded cold run.
It does not execute Lean or substitute for the proof or the finite replay.

    python3 verification/accept.py
