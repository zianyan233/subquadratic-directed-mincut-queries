#!/usr/bin/env python3
"""Exact finite replay of the reduction, with published primitives injected or mirrored.

The Bals--Tinca--Nazari pseudo-orientation constructor and query-efficient
terminal max flow are NOT reimplemented here. The harness supplies a
cut-equivalent orientation and brute-force terminal reference answers.
The low-row graph is accessed through cut queries and solved by max flow.
"""
from collections import deque
from fractions import Fraction
from itertools import product
from random import Random


def rows(n, arcs):
    w = [[0] * n for _ in range(n)]
    for u, v in arcs:
        w[u][v] += 1
    return w


def transpose(w):
    return [list(x) for x in zip(*w)]


def cuts(w):
    n = len(w)
    return [
        sum(w[u][v] for u in range(n) if s >> u & 1
            for v in range(n) if not (s >> v & 1))
        for s in range(1 << n)
    ]


def minimum(c):
    return min((c[s], s) for s in range(1, len(c) - 1))


def terminal_ref(c, s, t):
    return min((c[a], a) for a in range(1, len(c)-1)
               if a >> s & 1 and not (a >> t & 1))


def st_flow(w, s, t):
    n = len(w)
    c = [r[:] for r in w]
    f = 0
    while True:
        parent = [-1] * n
        parent[s] = s
        q = deque([s])
        while q and parent[t] < 0:
            u = q.popleft()
            for v in range(n):
                if c[u][v] and parent[v] < 0:
                    parent[v] = u
                    q.append(v)
        if parent[t] < 0:
            return f, sum(1 << v for v in range(n) if parent[v] >= 0)
        path = []
        v = t
        while v != s:
            u = parent[v]
            path.append((u, v))
            v = u
        cap = min(c[u][v] for u, v in path)
        for u, v in path:
            c[u][v] -= cap
            c[v][u] += cap
        f += cap


def rule_of(w):
    def coefficient(u, v):
        m = w[u][v] + w[v][u]
        return Fraction(w[u][v], m) if m else Fraction(u < v)
    return coefficient


class Oracle:
    def __init__(self, c):
        self.c = c
        self.calls = 0

    def cut(self, s, reverse=False):
        self.calls += 1
        return self.c[(len(self.c)-1) ^ s if reverse else s]

    def skeleton(self, s):
        return self.cut(s) + self.cut((len(self.c)-1) ^ s)

    def row(self, rule, u, xs, reverse):
        group = {}
        for v in xs:
            a = rule(v, u) if reverse else rule(u, v)
            if a:
                group[a] = group.get(a, 0) | (1 << v)
        ans = Fraction(0)
        for a, x in group.items():
            i = 1 << u
            ans += a * (self.skeleton(i) + self.skeleton(x)
                        - self.skeleton(i | x)) / 2
        assert ans.denominator == 1 and ans >= 0
        return int(ans)

    def report(self, rule, u, xs, reverse):
        if not xs:
            return {}
        total = self.row(rule, u, xs, reverse)
        if not total:
            return {}
        if len(xs) == 1:
            return {xs[0]: total}
        mid = len(xs) // 2
        return (self.report(rule, u, xs[:mid], reverse)
                | self.report(rule, u, xs[mid:], reverse))


def low_candidates(c, h, k, rev):
    n = len(h)
    full = (1 << n) - 1
    o = Oracle(c)
    degree = [o.cut(1 << i, rev) for i in range(n)]
    low = [i for i in range(n) if degree[i] <= 2 * (k - 1)]
    high = set(range(n)) - set(low)
    hdir = transpose(h) if rev else h
    w = [[0] * n for _ in range(n)]
    rule = rule_of(h)
    for u in low:
        start = o.calls
        found = o.report(rule, u, [v for v in range(n) if v != u], rev)
        assert found == {v: hdir[u][v] for v in range(n) if hdir[u][v]}
        assert o.calls - start <= 12 * (1 + 2 * degree[u] * (n-1).bit_length())
        for v, m in found.items():
            w[u][v] = m
    if high:
        r = min(high)
        infinity = n*n + 1
        for v in high - {r}:
            w[v][r] = infinity
        pairs = [(s, r) for s in low]
    else:
        pairs = [(s, t) for t in range(1, n) for s, t in ((0, t), (t, 0))]
    actual = []
    for s, t in pairs:
        f, a = st_flow(w, s, t)
        assert a and a != full
        if high:
            assert all(not (a >> v & 1) for v in high)
        orig = full ^ a if rev else a
        assert f == c[orig]
        actual.append((f, orig))
    ref = min((c[full ^ a if rev else a] for a in range(1, full)
               if all(not (a >> v & 1) for v in high)), default=None)
    assert min((v for v, _ in actual), default=None) == ref
    return actual


def flip_cycle(w, cycle):
    h = [r[:] for r in w]
    for u, v in zip(cycle, cycle[1:] + cycle[:1]):
        assert h[u][v]
        h[u][v] -= 1
        h[v][u] += 1
    return h


def replay(w, h, ks, roots):
    n = len(w)
    c = cuts(w)
    assert c == cuts(h)
    full = len(c) - 1
    lam, _ = minimum(c)
    opt = [a for a in range(1, full) if c[a] == lam]
    for rev in (False, True):
        wd = transpose(w) if rev else w
        for a in opt:
            a = full ^ a if rev else a
            if a.bit_count() < 2:
                continue
            for v in range(n):
                if a >> v & 1:
                    assert sum(wd[v]) <= 2 * (a.bit_count() - 1)
    for k in ks:
        candidates = [(c[a], a) for v in range(n)
                      for a in (1 << v, full ^ (1 << v))]
        for rev in (False, True):
            candidates += low_candidates(c, h, k, rev)
        if any(min(a.bit_count(), (full ^ a).bit_count()) <= k for a in opt):
            assert min(candidates)[0] == lam
        for r in roots:
            pc = {t: min(terminal_ref(c, r, t), terminal_ref(c, t, r))
                  for t in range(n) if t != r}
            assert min(candidates + list(pc.values()))[0] == lam
            for a in opt:
                if min(a.bit_count(), (full ^ a).bit_count()) <= k:
                    continue
                mass = sum(v == lam for v, _ in pc.values())
                assert mass >= k + 1
                # Exact bound on probability of missing in 2 ceil(n/k) trials.
                m = 2 * ((n+k-1)//k)
                assert Fraction(n - mass, n)**m < Fraction(1, 3)


def cliques_pair(a, b, k):
    n = a+b
    arcs = [(u,v) for u in range(n) for v in range(n)
            if u != v and ((u < a) == (v < a) or u >= a)]
    arcs += [(u, a+v) for u, v in list(product(range(a), range(b)))[:k]]
    return rows(n, arcs)


def check_obstructions():
    g = cliques_pair(4, 4, 2)
    c = cuts(g)
    assert minimum(c) == (2, 15)
    assert [s for s in range(1, len(c)-1) if c[s] == 2] == [15]
    assert min(c[1 << u] for u in range(8)) >= 3
    assert minimum([c[s] + c[255 ^ s] for s in range(256)])[0] == 10
    assert terminal_ref(c, 4, 5)[0] > 2
    for r in (1, 5):
        replay(g, g, (1, 2, 4, 8), (r,))
    # Directed posimodularity fails for A={0,1}, B={1,2}.
    p = cuts(rows(3, [(0,1), (2,1)]))
    assert p[3] + p[6] < p[1] + p[4]
    # Dense positive-cut disjointness gadget: transcript oracle is additive.
    n, b = 9, 4
    base = [(u,v) for u in range(b) for v in range(b) if u != v]
    base += [(v,u) for v in range(b,n) for u in range(b)]
    base += [(0,v) for v in range(b,n)]
    base += [(1,n-1)]
    bc = cuts(rows(n, base))
    for x, y in product(range(1<<b), repeat=2):
        ax = [(1,b+i) for i in range(b) if not (x >> i & 1)]
        ay = [(2,b+i) for i in range(b) if not (y >> i & 1)]
        xc, yc = cuts(rows(n, ax)), cuts(rows(n, ay))
        c = cuts(rows(n, base+ax+ay))
        assert c == [a+z+t for a,z,t in zip(bc,xc,yc)]
        assert minimum(c)[0] == (1 if x & y else 2)
        if (x & y).bit_count() == 1:
            i = (x & y).bit_length() - 1
            assert [s for s in range(1, len(c)-1) if c[s] == 1] == [((1 << n)-1) ^ (1 << (b+i))]
    print("PASS dense unique positive cut, symmetrization, terminal and posimodularity obstructions")
    print("PASS 256 dense positive-cut disjointness instances (additivity and value)")


def main():
    count = 0
    for n in (2,3,4):
        pos = [(u,v) for u in range(n) for v in range(n) if u != v]
        for bits in range(1 << len(pos)):
            w = rows(n, [uv for i, uv in enumerate(pos) if bits >> i & 1])
            h = flip_cycle(w, [0,1,2]) if n >= 3 and w[0][1] and w[1][2] and w[2][0] else w
            replay(w, h, range(1,n+1), range(n))
            count += 1
    print(f"PASS {count} exhaustive labeled simple digraphs (n=2..4), all thresholds and roots")
    rng = Random(20261215)
    for i in range(150):
        n = rng.randrange(5,10)
        p = rng.randrange(1,10)
        w = rows(n, [(u,v) for u in range(n) for v in range(n)
                     if u != v and rng.randrange(10) < p])
        if w[0][1] and w[1][2] and w[2][0]:
            h = flip_cycle(w, [0,1,2])
        else:
            h = w
        replay(w, h, (1,2,3,n), (rng.randrange(n),))
    print("PASS 150 seeded digraphs (n=5..9), varied densities and thresholds")
    w = rows(4, [(0,1),(1,0),(1,2),(2,0),(2,3),(3,2),(3,0)])
    h = flip_cycle(w, [0,1,2])
    assert h[1][0] == 2
    replay(w, h, range(1,5), range(4))
    print("PASS parallel pseudo-arcs, exact multiplicity and transpose")
    check_obstructions()


if __name__ == "__main__":
    main()
