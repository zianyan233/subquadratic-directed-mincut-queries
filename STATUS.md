# Scope and evidence

[Bals, Tinca and Nazari, v2 §10](https://arxiv.org/pdf/2607.26630v2#page=25)
ask for subquadratic global minimum cut in directed graphs. The
[paper](paper/main.pdf) gives a randomized upper bound in the simple,
unit-capacity model. It does not settle the linear-query target or
deterministic complexity discussed separately in [ESA 2026](https://doi.org/10.4230/LIPIcs.ESA.2026.156).

- [Internal mathematical review](REVIEW.md) and [literature screen](LITERATURE.md).
- [Exact replay](verify.log): all 4,164 labelled simple digraphs on
  2–4 vertices, 150 seeded examples, parallel arcs in the representative
  and a 256-input dense positive-cut communication gadget.
- [Lean check](lean/build.log): Lean 4.33.1 and Mathlib
  `0df444a360eaa60ab8c11dca51a86af692955474`.
  The port replaces the broad tactic import with `Lean.Elab.Tactic.Omega`;
  the proof bodies and statements are unchanged. All 11 probes report
  only `propext`, `Classical.choice` and `Quot.sound`.

The proof in the paper is not an end-to-end formal verification. The
two query primitives are external mathematical inputs. Internal
AI-assisted checks are not external peer review.
