# Bridge-Contraction Reduction, an Elementary Discrete-IVT Proof for $m \le 5$, and Exact Z3 Certification Extending Thomassen's Chord Conjecture to $c(G) \ge n - 6$

**Author:** Josh Roberts  
**Manuscript:** [`paper/main.pdf`](paper/main.pdf) ([`paper/main.tex`](paper/main.tex), [`paper/references.bib`](paper/references.bib))  
**License:** Apache-2.0 (code) / CC-BY-4.0 (manuscript prose)

## Overview

Carsten Thomassen's 1976 conjecture asserts that **every longest cycle in a 3-connected graph has a chord**. While settled for cubic graphs (Thomassen 1997, 2018), $K_{3,3}$-minor-free graphs (Birmelé 2008), and 3-connected graphs with circumference $c(G) \ge n - 5$ (Wang & Yue, *Discrete Applied Mathematics* 2025), the general conjecture remains open.

This note establishes four exact structural results:

1. **Exact Bridge-Contraction Equivalence (Theorem 1):** Thomassen's Chord Conjecture is logically equivalent to the restricted class $G^* = C_L + I$ where $G - V(C) = I$ is an independent set of size $m$.
2. **Exact $k = 2$ Digraph Obstruction (Theorem 2):** In any $G^* = C_L + I$ with $\delta(G^*) \ge 3$ and no longer cycle using $k \le 2$ bridge vertices, every $a \in I$ satisfies $3 \le \deg(a) \le d^+_{H_1}(a) \le m - 2$, forcing **$m \ge 5$** and **$L \le m(m - 2)$** (immediately implying $c(G) \ge n - \sqrt{n} + \tfrac{1}{2}$).
3. **1-Page Elementary Proof for $m = 5$ via Discrete IVT (Theorem 3):** For $m = 5$, equality forces $L = 15$ and a unique derangement $f$ on $I$; re-indexing modulo $15$ by step $+2$ yields a step-1 window sum $A(t) \in \{2, 3, 4\} \cup \{7, 8\}$ that cannot cross $\{5, 6\}$, yielding an immediate $\bmod\,8$ contradiction ($45 \not\equiv 0 \pmod 8$). This gives a 1-page elementary proof of $m \le 5$ and Wang & Yue's (2025) $c(G) \ge n - 5$ theorem.
4. **Exact Z3 CEGAR Certification Extending to $m \le 6$, $c(G) \ge 15$, and $|V(G)| \ge 23$ (Theorem 4):** Combining $L \le 24$ for $m = 6$ with exact Z3 CEGAR (`verify_m6_z3.py`) certifies **UNSAT** for:
   - every $L \in \{6, \dots, 24\}$ at $m = 6$ (extending Thomassen's conjecture to **all 3-connected graphs with $m \le 6$ bridge components**, and hence **$c(G) \ge n - 6$**, strictly improving Wang & Yue 2025);
   - every minimal cover with $L \in \{6, \dots, 14\}$ ($6 \le m \le L - 2$), proving **$c(G) \ge 15$**;
   - $(L, m) = (15, 7)$, proving **$|V(G)| \ge 23$** for any counterexample.

**Explicit Boundary:** The general conjecture for non-cubic 3-connected graphs with $m \ge 7$ bridge components ($|V(G)| \ge 23$) remains open.

## Independent Verification

Requires Python 3 and `z3-solver` (for `verify_m6_z3.py`):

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

## AI-Assistance Disclosure

In preparing this research note, algorithmic exploration, exact verification code, and manuscript, the author used custom locally trained reasoning models and an automated verification harness developed by the author, alongside general-purpose large language model assistants (Gemini and Claude), to assist with literature cross-checking, proof structuring, and solver prototyping. Every analytic lemma is proved completely in `paper/main.pdf`, and every computational claim and Z3 UNSAT certification is deterministically reproduced by `verify.py` and `verify_m6_z3.py`; no LLM or external service is required to run or verify any result.
