# Bridge-Contraction Reduction, an Elementary Discrete-IVT Proof for $m \le 5$, and Exact Z3 Certification Extending Thomassen's Chord Conjecture to $c(G) \ge n - 6$

[![Live Summary](https://img.shields.io/badge/GitHub%20Pages-Live%20Summary-38bdf8?style=flat-square)](https://jrobert1430-cyber.github.io/thomassen-chord-conjecture-m6/)

**Author:** Josh Roberts  
**Manuscript:** [`paper/main.pdf`](paper/main.pdf) ([`paper/main.tex`](paper/main.tex), [`paper/references.bib`](paper/references.bib))  
**License:** Apache-2.0 (code) / CC-BY-4.0 (manuscript prose)

> [!IMPORTANT]
> **Plain-English Bottom Line:** By contracting each connected component of $G - V(C)$ into a single vertex, any counterexample to Carsten Thomassen's 1976 chord conjecture reduces to a chordless cycle $C_L$ plus an independent set $I$ of size $m$. An elementary $k = 2$ digraph obstruction rules out $m \le 4$ and forces $L \le m(m - 2)$; a 1-page Discrete Intermediate Value Theorem proof on $\mathbb{Z}/15\mathbb{Z}$ eliminates $m = 5$ (recovering Wang & Yue's $c(G) \ge n - 5$ bound); and exact Z3 CEGAR certifies all $48$ boundary cases for $m = 6$ ($L = 6\dots 24$), minimal covers with $L \le 14$, and $(L, m) = (15, 7)$ as **UNSAT**, proving the conjecture for $m \le 6$ (hence $c(G) \ge n - 6$) and forcing any remaining counterexample to have $m \ge 7$, $c(G) \ge 15$, and $|V(G)| \ge 23$.

![Overview](figures/overview.svg)

## Overview

Carsten Thomassen's 1976 conjecture asserts that **every longest cycle in a 3-connected graph has a chord**. While settled for cubic graphs (Thomassen 1997, 2018), $K_{3,3}$-minor-free graphs (Birmelé 2008), planar graphs with $\delta(G) \ge 4$ or cubic (Zhang 1987), and 3-connected graphs with circumference $c(G) \ge n - 5$ (Wang & Yue, *Discrete Applied Mathematics* 2025), the general conjecture remains open.

This note establishes four exact structural results:

1. **Exact Bridge-Contraction Equivalence (Theorem 1):** Thomassen's Chord Conjecture is logically equivalent to the restricted class $G^* = C_L + I$ where $G - V(C) = I$ is an independent set of size $m \ge 1$.
2. **Exact $k = 2$ Digraph Obstruction (Theorem 2):** In any $G^* = C_L + I$ with $\delta(G^*) \ge 3$ and no longer cycle using $k \le 2$ bridge vertices, every $a \in I$ satisfies $3 \le \deg_{G^*}(a) \le d^+_{H_1}(a) \le m - 2$, forcing $m \ge 5$ and $L \le m(m - 2)$ (immediately implying $c(G) \ge n - \sqrt{n} + \tfrac{1}{2}$).
3. **1-Page Elementary Proof for $m = 5$ via Discrete IVT (Theorem 3):** For $m = 5$, equality forces $L = 15$ and a unique derangement $f$ on $I$; re-indexing modulo $15$ by step $+2$ yields a step-8 window sum $A(t) \in \{2, 3, 4\} \cup \{7, 8\}$ that cannot cross $\{5, 6\}$, yielding an immediate $\bmod\,8$ contradiction ($45 \not\equiv 0 \pmod 8$). This gives a 1-page elementary proof of $m \le 5$ and Wang & Yue's (2025) $c(G) \ge n - 5$ theorem.
4. **Exact Z3 CEGAR Certification Extending to $m \le 6$, $c(G) \ge 15$, and $|V(G)| \ge 23$ (Theorem 4):** Combining $L \le 24$ for $m = 6$ with exact Z3 CEGAR (`verify_m6_z3.py`, $0$ timeouts, $0$ 3-connectivity cuts needed) certifies **UNSAT** for:
   - every $L \in \{6, \dots, 24\}$ at $m = 6$ ($L = 6\dots 14$ and $20\dots 24$ purely at $k \le 2$; $L = 15\dots 19$ with $12, 100, 325, 377, 195$ $k=3$ blocking clauses respectively), extending Thomassen's conjecture to all 3-connected graphs with $m \le 6$ bridge components, and hence $c(G) \ge n - 6$, strictly improving Wang & Yue 2025;
   - all $28$ minimal-cover instances with $L \in \{8, \dots, 14\}$ ($6 \le m \le L - 2$, purely at $k \le 2$), proving $c(G) \ge 15$ (combined with $L \ge 6$ and $m \le 5$);
   - $(L, m) = (15, 7)$ ($33$ $k=3$ blocking clauses), proving $|V(G)| \ge 23$ for any counterexample.

**Explicit Boundary:** The general conjecture for non-cubic 3-connected graphs with $m \ge 7$ bridge components ($c(G) \ge 15$, $|V(G)| \ge 23$) remains open. Exploratory C++ simulated annealing up to $(L, m) = (30, 12)$ ($n = 42$) entered the 3-connected $k = 2$-free basin $4{,}602$ times without finding a single $(k = 2 \text{ and } k = 3)$-free graph (minimum $k = 3$ longer-cycle count observed was $23$).

## Z3 Certification Summary & Repository Artifacts

| Regime / File | Scope / Role | Result / Outcome |
| :--- | :--- | :--- |
| $m = 6,\; L \in \{6,\dots,14\} \cup \{20,\dots,24\}$ | $14$ instances in `verify_m6_z3.py` | All `UNSAT` purely at $k \le 2$ ($0$ CEGAR cuts) |
| $m = 6,\; L \in \{15, 16, 17, 18, 19\}$ | $5$ instances in `verify_m6_z3.py` | All `UNSAT` at $k \in \{2, 3\}$ ($12, 100, 325, 377, 195$ $k=3$ cuts) |
| Minimal cover $L \in \{8,\dots,14\},\; 6 \le m \le L-2$ | $28$ instances in `verify_m6_z3.py` | All `UNSAT` purely at $k \le 2$ ($0$ CEGAR cuts) |
| Boundary $(L, m) = (15, 7)$ ($n = 22$) | $1$ instance in `verify_m6_z3.py` | `UNSAT` at $k \in \{2, 3\}$ ($33$ $k=3$ cuts) |
| [`verify.py`](verify.py) | Exact graph & $m = 5$ IVT checks | Calibrations ($K_{2,3}$, Petersen, Herschel), $(15,6)$ near-miss & length-$17$ $k=3$ cycle, $2^{15} = 32{,}768$ check, $50$ lifting checks |
| [`verify_m6_z3.py`](verify_m6_z3.py) | Standalone Z3 CEGAR certifier | Reproduces all $48$ exact `UNSAT` proofs ($\approx 102.6\text{ s}$) |
| [`verify/verification_receipt.json`](verify/verification_receipt.json) | Recorded verification receipt | Machine-readable log of all passed checks and timings |
| [`paper/main.pdf`](paper/main.pdf) | Full manuscript | Proofs of Theorems 1–4, Table 1, and bibliography ([`paper/main.tex`](paper/main.tex), [`paper/references.bib`](paper/references.bib)) |

## Assumptions, Verification & How to Challenge / Reproduce

### Independent Reproduction Commands

Requires Python 3 (and `z3-solver` for `verify_m6_z3.py`):

```bash
# Fast exact verification (~0.3s, zero external dependencies):
# - Calibrations (K_{2,3}, Petersen, Herschel), L=15 m=6 k=2-free near-miss & length-17 k=3 killer,
# - Exhaustive 2^15 = 32,768 verification of the m=5 Discrete IVT contradiction,
# - 50 randomized multi-vertex-bridge contraction lifting tests.
python3 verify.py

# Complete exact Z3 CEGAR certification (~103s):
# - m = 6 for ALL L = 6..24 (proving c(G) >= n - 6),
# - L = 6..14 for ALL minimal covers 6 <= m <= L - 2 (proving c(G) >= 15),
# - (L, m) = (15, 7) (proving |V(G)| >= 23).
python3 verify_m6_z3.py
```

### Explicit Assumptions & Audit / Falsification Hooks

- **Bridge-contraction equivalence (Theorem 1):** Relies on $G$ being 3-connected and $C$ being a chordless longest cycle of length $L$; contracting each component $H_j$ of $G - V(C)$ preserves 3-connectivity and never increases circumference ($c(G^*) = L$). Falsifying this step would require exhibiting a 3-connected graph $G$ with chordless longest cycle $C$ whose contraction $G^*$ either loses 3-connectivity or admits a longer simple cycle that fails to lift to $G$.
- **Minimal-cover reduction for $L \le 14$:** For $c(G) \ge 15$, if a counterexample $G^* = C_L + I$ existed with $L \le 14$, dropping redundant bridge vertices until every remaining $j \in I'$ owns at least one private neighbor on $C_L$ forces $|I'| \le L - 2$ (since $0, 1$ cannot share a bridge vertex, leaving at most $L - 2$ distinct private owners if needed; and any $m \le 5$ is already eliminated by Theorems 2–3).
- **Soundness of symmetry breaking & CEGAR cuts (`verify_m6_z3.py`):** The solver fixes $e_{0,0} = e_{1,1} = \mathrm{true}$ (valid because no bridge vertex can attach to consecutive cycle vertices $0$ and $1$) and sorts columns $2 \dots m-1$ lexicographically. Every blocking clause `Or([Not(e[v][j]) for (v, j) in w3])` is emitted only after `find_k3_longer_witness` constructs an explicit 6-edge witness forming a simple cycle of length $> L$ using $3$ vertices of $I$. Any challenge to Theorem 4 reduces directly to auditing `_build_base_k2_solver` and `find_k3_longer_witness` in [`verify_m6_z3.py`](verify_m6_z3.py).
- **Open frontier ($m \ge 7$, $|V(G)| \ge 23$):** Finding a 3-connected graph $G^* = C_L + I$ with $L \ge 16$, $m \ge 7$, $\delta(G^*) \ge 3$, and no longer cycle using any $k \le m$ vertices of $I$ would refute Thomassen's conjecture; conversely, ruling out $(k=2, k=3)$-free incidence matrices for general $m \ge 7$ would settle the conjecture.

## AI-Assistance Disclosure

In preparing this research note, algorithmic exploration, exact verification code, and manuscript, the author used custom locally trained reasoning models and an automated verification harness developed by the author, alongside general-purpose large language model assistants (Gemini and Claude), to assist with literature cross-checking, proof structuring, and solver prototyping. Every analytic lemma is proved completely in `paper/main.pdf`, and every computational claim and Z3 UNSAT certification is deterministically reproduced by `verify.py` and `verify_m6_z3.py`; no LLM or external service is required to run or verify any result.
