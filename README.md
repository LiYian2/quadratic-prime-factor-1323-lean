# A Lean 4 formalization of the 1.323 bound for the largest prime factor of $n^2+1$

**English** · [简体中文](README.zh-CN.md)

This repository contains a Lean 4 proof that the largest prime factor of $n^2+1$ exceeds $n^{1.323}$ for infinitely many natural numbers $n$. The proof is unconditional. The Goldbach Research Desk accepted the formalization under task `L-quadratic-primes-lpf-baseline` on 6 December 2026 (UTC+8). The five Lean source files in this repository are byte-for-byte copies of the accepted source. [Authoritative publication](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/a487d21a933eb12d4a4e1e4593062d1a8a1c080c)

## Formal statement

```lean
theorem Conjectures.QuadraticPrimes.LpfBaseline :
    ∀ B : ℕ, ∃ n p : ℕ, B < n ∧ Nat.Prime p ∧ p ∣ n ^ 2 + 1 ∧ n ^ 1323 < p ^ 1000
```

The quantified bound $B$ expresses that the witnesses $n$ are unbounded. The inequality between natural-number powers gives an exact formulation of the strict threshold $p>n^{1323/1000}$. The final theorem depends on `propext`, `Classical.choice`, and `Quot.sound`. [Lean entry module](lean/Conjectures/QuadraticPrimes/LpfBaseline.lean)

## Proof structure

The proof uses a restricted von Mangoldt divisor-sum reduction to connect smoothed estimates for quadratic roots to the largest-prime-factor threshold. The analytic modules formalize Type I and Type II estimates and their transfer to the sieve weights. The Buchstab portion computes a fixed-point certificate on 256 cells and verifies the exact integer sum `152523463059783` in Lean. The entry module combines these components to obtain the stated natural-number witnesses. [Divisor-sum reduction](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/a490a53aa5b8a960caf99ad4aad5d91844e4e567)

| Module | Role |
| --- | --- |
| [`LpfSieveCore`](lean/Conjectures/QuadraticPrimes/LpfBaseline/LpfSieveCore.lean) | Root counts, Perron separation, sieve identities, and definitions for the numerical certificate |
| [`LpfAutomorphicKernel`](lean/Conjectures/QuadraticPrimes/LpfBaseline/LpfAutomorphicKernel.lean) | Automorphic kernel and uniform spectral estimates |
| [`LpfAnalyticRemainder`](lean/Conjectures/QuadraticPrimes/LpfBaseline/LpfAnalyticRemainder.lean) | Analytic transfer and the first block of certificate cells |
| [`LpfNumericalCertificate`](lean/Conjectures/QuadraticPrimes/LpfBaseline/LpfNumericalCertificate.lean) | Exact values for the middle block of certificate cells |
| [`LpfBaseline`](lean/Conjectures/QuadraticPrimes/LpfBaseline.lean) | Final block of cells, integer sum, and frozen theorem |

## Reproduce the verification

Use a system with Python 3 and `elan`, Lean's toolchain manager. The replay uses Lean `4.36.0` and Mathlib commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. It checks the SHA-256 digests of the five proof files and eleven community dependencies, prepares the pinned Mathlib cache, compiles the modules in dependency order, and checks the reported axioms. Compilation runs one Lean invocation at a time with two worker threads. The first run downloads Lean dependencies and build caches. [Install elan](https://github.com/leanprover/elan) · [Replay lock](replay-lock.json)

```bash
git clone https://github.com/LiYian2/quadratic-prime-factor-1323-lean.git
cd quadratic-prime-factor-1323-lean
python3 scripts/replay.py
```

To verify the pinned source files without invoking Lean, run `python3 scripts/replay.py --sources-only`. To reuse a compatible existing checkout with a populated Mathlib cache, run `python3 scripts/replay.py --upstream /path/to/goldbach-proofs --skip-cache`. The script writes its results under `.replay/` by default. [Replay script](scripts/replay.py) · [Proof checksums](SHA256SUMS)

## References and attribution

- Jori Merikoski. *On the largest prime factor of $n^2+1$*. [arXiv:1908.08816v3](https://arxiv.org/abs/1908.08816v3)
- Lasse Grimmelt and Jori Merikoski. *On the greatest prime factor and uniform equidistribution of quadratic polynomials*. [arXiv:2505.00493v2](https://arxiv.org/abs/2505.00493v2)
- Lasse Grimmelt and Jori Merikoski. *Weighted averages of $\operatorname{SL}_2(\mathbb R)$ automorphic kernel, Part I: non-oscillatory functions*. [arXiv:2505.00489v2](https://arxiv.org/abs/2505.00489v2)
- JinWen Li. *A recursive Buchstab switching improvement for the greatest prime factor of $n^2+1$*. [Pinned manuscript](https://github.com/CGandGameEngineLearner/landau-fourth-problem-1.323/blob/42cd8945093d9c82379dc9193b2e5fb6c8758c78/paper/landau_lpf_1_323.tex)

The formalization was prepared with AI assistance and submitted by the GitHub account `LiYian2`. The numerical replay is an independent Lean implementation of the bounds in the cited manuscript. The upstream GPL-2.0-only certificate software provides a reference for the numerical method. The formalization snapshot and replay script are distributed under Apache-2.0. [Original proof and attribution](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/a487d21a933eb12d4a4e1e4593062d1a8a1c080c) · [Upstream certificate](https://github.com/CGandGameEngineLearner/landau-fourth-problem-1.323/tree/42cd8945093d9c82379dc9193b2e5fb6c8758c78) · [License](LICENSE)

Use the citation metadata when citing this software artifact. [CITATION.cff](CITATION.cff)
