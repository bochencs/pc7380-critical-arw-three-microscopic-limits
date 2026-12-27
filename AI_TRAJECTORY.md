# AI Research Trajectory

This repository contains the solution package for OpenPhysics Commons problem **PC-7380** (*Equality of three microscopic limits of critical activated random walk*), produced with assistance from the **GPT-6 series** models under human supervision by Bo Chen (University of Hong Kong).

## Summary of Workflow

1. **Finite-graph monotonicity and exhaustion uniqueness (`MONOTONICITY.md`, `EXHAUSTIONS.md`)**: Established exact stochastic monotonicity under single-particle addition and edge restoration on finite directed graphs, identifying the unique wired stationary limit $\pi = \nu$ across arbitrary increasing exhaustions.
2. **Point-source limit, density identity, and subcritical convergence (`LIMITS.md`)**: Proved $\alpha_n \uparrow \nu$ ($\alpha = \nu$), wired-count conservation of mean mass upon fixation, discrete harmonicity and summability of the supercritical single-insertion increment yielding $p_t = \nu$ ($t > \zeta_c$) and $\rho = \zeta_c$, and the subcritical total-variation bound $\|(\mu_u)_W - \nu_W\|_{\mathrm{TV}} \le |W|(\zeta_c - u)$ establishing $\mu = \nu$ and $\pi = \mu = \alpha$.
3. **Verification & packaging (`scripts/marked.py`)**: Verified the marked coupling algebra in exact rational arithmetic across Python 3.9 and 3.15 (`-I -B -W error`), compiled `paper.pdf` with stripped metadata, and sanitized `trace/session_trace.jsonl` (23 events).
