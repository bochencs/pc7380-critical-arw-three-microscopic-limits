# PC-7380: Equality of Three Microscopic Limits of Critical Activated Random Walk on $\mathbb{Z}^d$

Complete resolution of **PC-7380** (*Equality of three microscopic limits of critical activated random walk*) in every dimension $d \ge 1$ and for every sleep rate $0 < \lambda < \infty$.

## Main Result

Under the problem hypotheses (existence of the limiting wired stationary law $\pi$, the conservative critical limit $\mu$ obtained by adding independent $\mathrm{Poisson}(t)$ active particles to a translation-ergodic background of density $\zeta_0 < \zeta_c$ as $t \uparrow \zeta_c - \zeta_0$ independently of the background, and the point-source aggregate limit $\alpha$), we prove that all three laws coincide on every finite occupation pattern:
$$\pi = \mu = \alpha.$$

## Proof Structure

1. **Finite-graph monotonicity (`MONOTONICITY.md`, Part I of `paper.pdf`)**: Proves exact stochastic monotonicity under single-particle addition and restoration of killed jumps on arbitrary finite directed graphs (`scripts/marked.py` checks 20 insertions and 2,638 marked coefficients to degree 6 in exact rational arithmetic).
2. **Arbitrary increasing exhaustions (`EXHAUSTIONS.md`, Part II of `paper.pdf`)**: Identifies the unique wired stationary local limit $\pi = \nu$ across arbitrary increasing exhaustions of $\mathbb{Z}^d$, with density $\rho = \nu(\eta_0 = 1)$ and mixing.
3. **Point-source limit, density identity, and subcritical TV convergence (`LIMITS.md`, Part III of `paper.pdf`)**:
   - Proves $\alpha_n \uparrow \nu$ in stochastic order, identifying $\alpha = \nu$.
   - Characterizes fixation via finite wired odometer counts and proves mean-mass conservation upon fixation.
   - For supercritical Poisson inputs ($t > \zeta_c$), proves that the single-insertion marginal increment $a_i(w) = \lim_{V\uparrow\mathbb{Z}^d} \langle \eta_w, (x_i - I) p_{V,t}\rangle \ge 0$ is nonnegative, discrete harmonic in $i$, translation-covariant, and satisfies $\sum_w a_i(w) \le 1$, forcing $a_i(w) = 0$; this implies $p_t = \nu$ for every $t > \zeta_c$ and proves the density identity $\rho = \zeta_c$ without external quantitative concentration theorems.
   - For subcritical all-active inputs of mean $u < \zeta_c$, proves $\mu_u \preceq \nu$ and $\|(\mu_u)_W - \nu_W\|_{\mathrm{TV}} \le |W|(\zeta_c - u)$; applying this to the empty background ($\zeta_0 = 0$) as $u \uparrow \zeta_c$ gives $\mu = \nu$, hence $\pi = \mu = \alpha$.

## Contents

- `paper.pdf`, `paper/main.pdf`, `paper/main.tex` — Compiled self-contained manuscript (14 pages).
- `MONOTONICITY.md`, `EXHAUSTIONS.md`, `LIMITS.md` — Complete mathematical proof files.
- `scripts/marked.py` — Standalone standard-library exact rational check of the marked stabilization coupling (Python 3.9+).
- `AI_TRAJECTORY.md`, `trace/session_trace.jsonl` — Sanitized research trajectory and session trace.
- `CITATION.cff`, `SHA256SUMS` — Citation metadata and SHA-256 checksums.

## Reproduction

```bash
python3 -I -B -W error scripts/marked.py
shasum -a 256 -c SHA256SUMS
```
