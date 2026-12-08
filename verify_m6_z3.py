#!/usr/bin/env python3
"""Standalone exact Z3 CEGAR certification for Thomassen's Chord Conjecture:
  1. Complete decision of m = 6 bridge components for ALL L in {6, ..., 24}
     (implying c(G) >= n - 6 for all 3-connected graphs, strictly improving
     Wang & Yue 2025's c(G) >= n - 5).
  2. Complete decision of all minimal-cover bridge graphs with L in {6, ..., 14}
     and 6 <= m <= L - 2 (proving c(G) >= 15 for any counterexample, since m <= 5
     is ruled out analytically by Theorem 3).
  3. Exact decision of (L, m) = (15, 7) (proving |V(G)| >= 23 for any counterexample).

Requires only Python 3 and z3-solver.
"""
from __future__ import annotations

import time
import z3


def find_k3_longer_witness(L: int, m: int, mask_I: list[int]) -> list[tuple[int, int]] | None:
    """Exact O(L^3) search for a k=3 longer cycle (returns 6 (v, j) edges or None)."""
    nbrI = [0] * L
    for j in range(m):
        mk = mask_I[j]
        while mk:
            lsb = mk & -mk
            v = lsb.bit_length() - 1
            mk ^= lsb
            nbrI[v] |= 1 << j
    pairM = [[0 if u == v else (nbrI[u] & nbrI[v]) for v in range(L)] for u in range(L)]
    gaps = (
        (0, 0, 0),
        (1, 0, 0),
        (0, 1, 0),
        (0, 0, 1),
        (2, 0, 0),
        (0, 2, 0),
        (0, 0, 2),
        (1, 1, 0),
        (1, 0, 1),
        (0, 1, 1),
    )
    for r0 in range(L):
        for r1 in range(r0 + 1, L):
            d01 = r1 - r0
            for r2 in range(r1 + 1, L):
                d12 = r2 - r1
                d20 = (L - r2) + r0
                for g0, g1, g2 in gaps:
                    if d01 <= g0 or d12 <= g1 or d20 <= g2:
                        continue
                    l1 = (r0 + 1 + g0) % L
                    l2 = (r1 + 1 + g1) % L
                    l0 = (r2 + 1 + g2) % L
                    pts = (l0, r0, l1, r1, l2, r2)
                    for e0 in (0, 1):
                        p0a, p0b = pts[e0], pts[1 - e0]
                        for e1 in (2, 3):
                            m01 = pairM[p0a][pts[e1]]
                            if not m01:
                                continue
                            p1b = pts[5 - e1]
                            for e2 in (4, 5):
                                m12 = pairM[p1b][pts[e2]]
                                if not m12:
                                    continue
                                m20 = pairM[pts[9 - e2]][p0b]
                                if not m20:
                                    continue
                                t0 = m01
                                while t0:
                                    b0 = t0 & -t0
                                    t0 ^= b0
                                    t1 = m12 & ~b0
                                    while t1:
                                        b1 = t1 & -t1
                                        t1 ^= b1
                                        t2 = m20 & ~(b0 | b1)
                                        if t2:
                                            b2 = t2 & -t2
                                            a = b0.bit_length() - 1
                                            b = b1.bit_length() - 1
                                            c = b2.bit_length() - 1
                                            return [
                                                (p0a, a),
                                                (pts[e1], a),
                                                (p1b, b),
                                                (pts[e2], b),
                                                (pts[9 - e2], c),
                                                (p0b, c),
                                            ]
    return None


def _build_base_k2_solver(L: int, m: int, minimal_cover: bool = False) -> tuple[z3.Solver, list[list[z3.BoolRef]]]:
    s = z3.Solver()
    e = [[z3.Bool(f"e_{i}_{j}") for j in range(m)] for i in range(L)]

    # Every vertex on C_L has >= 1 neighbor in I
    for i in range(L):
        s.add(z3.Or([e[i][j] for j in range(m)]))

    # Every bridge vertex in I has >= 3 attachments on C_L
    for j in range(m):
        s.add(z3.AtLeast(*[e[i][j] for i in range(L)], 3))
        if minimal_cover:
            # Sound for inclusion-minimal covers I' of V(C_L): every j has >= 1 private vertex
            s.add(
                z3.Or(
                    [
                        z3.And(e[i][j], *[z3.Not(e[i][k]) for k in range(m) if k != j])
                        for i in range(L)
                    ]
                )
            )

    # No consecutive attachments on C_L (else (L+1)-cycle using k=1 bridge)
    for i in range(L):
        ni = (i + 1) % L
        for j in range(m):
            s.add(z3.Not(z3.And(e[i][j], e[ni][j])))

    # Exact k=2 longer-cycle exclusions: (L+2)-cycle (|D_1| <= 1) and (L+1)-cycle (D_1 != empty => D_2 = empty)
    for a in range(m):
        for b in range(m):
            if a == b:
                continue
            for u in range(L):
                u1 = (u + 1) % L
                for w in range(L):
                    if w == u:
                        continue
                    w1 = (w + 1) % L
                    if w != u1 and u != w1:
                        s.add(z3.Not(z3.And(e[u][a], e[w][a], e[u1][b], e[w1][b])))
                    w2 = (w + 2) % L
                    if len({u, u1, w, w1, w2}) == 5:
                        s.add(z3.Not(z3.And(e[u][a], e[w][a], e[u1][b], e[w2][b])))

    # 100% sound symmetry breaking: 0 and 1 share no neighbor in I (by no-consecutive),
    # so permute I so 0 -> index 0, 1 -> index 1, and sort columns 2..m-1 lexicographically.
    s.add(e[0][0], e[1][1])
    bv_cols = [
        z3.Concat(*[z3.If(e[i][j], z3.BitVecVal(1, 1), z3.BitVecVal(0, 1)) for i in range(L)])
        for j in range(m)
    ]
    for j in range(2, m - 1):
        s.add(z3.UGE(bv_cols[j], bv_cols[j + 1]))

    return s, e


def prove_unsat_k23(L: int, m: int, minimal_cover: bool = False, timeout_s: float = 90.0) -> tuple[str, float, int, int]:
    """Prove UNSAT via exact k<=2 clauses + exact k=3 CEGAR blocking (never even needs 3-connectivity)."""
    t0 = time.time()
    s, e = _build_base_k2_solver(L, m, minimal_cover=minimal_cover)
    it = 0
    k3_blocks = 0
    while True:
        it += 1
        rem = timeout_s - (time.time() - t0)
        if rem <= 0:
            return "TIMEOUT", time.time() - t0, it, k3_blocks
        s.set("timeout", int(max(100, rem * 1000)))
        res = s.check()
        if res == z3.unsat:
            return "UNSAT", time.time() - t0, it, k3_blocks
        if res != z3.sat:
            return "TIMEOUT", time.time() - t0, it, k3_blocks
        mod = s.model()
        mask_I = [
            sum((1 << i) for i in range(L) if z3.is_true(mod.evaluate(e[i][j], model_completion=True)))
            for j in range(m)
        ]
        w3 = find_k3_longer_witness(L, m, mask_I)
        if w3 is None:
            return "SAT_K23_FREE", time.time() - t0, it, k3_blocks
        s.add(z3.Or([z3.Not(e[v][j]) for (v, j) in w3]))
        k3_blocks += 1


def main() -> None:
    t_all = time.time()
    print("=== [1/3] Complete Exact Z3 Certification of m = 6 for ALL L = 6..24 ===")
    for L in range(6, 25):
        st, dt, it, k3 = prove_unsat_k23(L, 6, minimal_cover=False, timeout_s=60.0)
        print(f"  m=6, L={L:2d} (n={L+6:2d}): {st:5s} ({dt:5.2f}s)  it={it:4d}  k3_blocks={k3:4d}", flush=True)
        assert st == "UNSAT", f"Failed at m=6, L={L}: {st}"

    print("\n=== [2/3] Complete Exact Z3 Certification of L = 6..14 for ALL Minimal Covers (6 <= m <= L - 2) ===")
    for L in range(8, 15):
        for m in range(6, L - 1):
            st, dt, it, k3 = prove_unsat_k23(L, m, minimal_cover=True, timeout_s=60.0)
            print(f"  L={L:2d}, m={m:2d} (minimal): {st:5s} ({dt:5.2f}s)  it={it:4d}  k3_blocks={k3:4d}", flush=True)
            assert st == "UNSAT", f"Failed at L={L}, m={m}: {st}"

    print("\n=== [3/3] Exact Z3 Certification of (L, m) = (15, 7) => |V(G)| >= 23 ===")
    st, dt, it, k3 = prove_unsat_k23(15, 7, minimal_cover=False, timeout_s=60.0)
    print(f"  L=15, m= 7 (n=22): {st:5s} ({dt:5.2f}s)  it={it:4d}  k3_blocks={k3:4d}", flush=True)
    assert st == "UNSAT", f"Failed at (15, 7): {st}"

    print(f"\nALL Z3 CERTIFICATIONS PASSED (total {time.time() - t_all:.2f}s, exit 0).")


if __name__ == "__main__":
    main()
