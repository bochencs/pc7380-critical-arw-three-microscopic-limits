# Equality of Three Microscopic Limits of Critical Activated Random Walk (PC-7380)

Use the finite graph theorems in [MONOTONICITY](MONOTONICITY.md) and the product estimate in [EXHAUSTIONS](EXHAUSTIONS.md). Fix any dimension \(d\ge1\) and \(0<\lambda<\infty\). Use rate-one simple symmetric walks with killing at the first exit on finite subsets of \(\mathbb Z^d\). Write \(\pi_V\) for the finite stationary sleeper law. Write \(\nu\) for the local limit along centered cubes.

## 1. Arbitrary exhaustions and the bulk density

First, [EXHAUSTIONS](EXHAUSTIONS.md) §4 proves that every increasing exhaustion gives this same \(\nu\). The sets may be disconnected. Put \(Q_m=[-m,m]^d\cap\mathbb Z^d\), \(\rho_m=\pi_{Q_m}(\eta_0=1)\) and \(\rho=\nu(\eta_0=1)\). Then \(\rho_m\uparrow\rho\). For any finite \(V\) and \(x+Q_m\subseteq V\),
\[
                \rho_m\le \pi_V(\eta_x=1)\le \rho.
\]
The first comparison follows by translation and inclusion. For the second, take arbitrarily large cubes containing \(V\). For every fixed \(m\), the fraction of \(x\in V\) where the first comparison need not hold tends to zero along any sequence with boundary-to-volume ratio tending to zero. Indeed these sites are within distance \(dm\) of the vertex boundary. The mean sleeper fraction therefore tends to \(\rho\), which proves the asserted equality with the central-site limit.

In fact the fraction converges in \(L^2\). The average of \(\nu\) on \(V\) has variance tending to zero by mixing. For each fixed distance bound \(b\), at most \(|V|(2b+1)^d\) pairs have sup distance at most \(b\). All remaining covariances tend to zero uniformly as \(b\) grows. Couple \(\pi_V\) below \(\nu|_V\) by stochastic order. The expectation of the absolute difference of their fractions equals the difference of their expectations, which tends to zero. The difference is bounded by one.

## 2. The point-source law

Let \(\alpha_n\) be the full-space terminal law with \(n\) active particles at the origin. Then
\[
                     \alpha_n\uparrow \nu
\]
in stochastic order with convergence on every finite window.

For fixed \(n\), stabilization takes a finite number of instructions almost surely. At any site with multiple active particles, prescribe a jump in the first positive coordinate direction. If its neighbor was occupied, repeat at that neighbor. Within \(n\) such instructions a vacancy is reached, increasing the number of occupied sites. Repeat until all occupied sites are singletons, then prescribe sleep to every active one. This gives a uniform positive probability of completion within \(n^2+n\) instructions for a suitable legal rule. In continuous time, conditional on the next event site, the jump and sleep probabilities have the usual values. The chance of the indicated active site acting next is at least \(1/[n(1+\lambda)]\), which also gives a positive completion probability in boundedly many events. The stack comparison of MONOTONICITY §1 applies to finite stabilizing runs on the infinite lattice because their combined support is finite.

Consequently stabilization in increasing cubes with killed exits gives the full-space law in the limit. Couple with the same instructions, which agree until the first exit. A finite stabilizing run stays in some finite cube. In finite cubes, MONOTONICITY §3 gives monotonicity in \(n\). Adding a further active at every site gives the stationary law by commutativity and its invariance under every addition. Thus \(\alpha_n\preceq\nu\) on every finite window.

For the reverse limit bound, fix a centered cube \(V\). Enlarging the domain with the same initial input only restores killed jumps, so the wired \(n\)-particle law on \(V\) is dominated by \(\alpha_n\). For fixed \(V\) that wired law tends to \(\pi_V\). Here is a direct proof requiring no mixing theorem. Represent the current active input by a squarefree monomial \(x_B\) in the notation of MONOTONICITY §1. Initially \(B\) is empty. At each multiplication by \(x_0\), route a walk from zero to its first site outside \(B\), inserting that site into \(B\) unless it is the sink. The rule is exact in distribution for the resulting mixture of monomials. While the walk is at \(i\in B\), use \(x_i x_B=m_i x_B\). On first reaching \(i\in V\setminus B\), the product is \(x_{B\cup\{i\}}\). Transience justifies stopping the expansion. For every proper \(B\), connectivity gives a positive chance of hitting a vacancy. Finitely many \(B\) give a common positive lower bound for this chance. Thus \(B=V\) eventually almost surely. The corresponding law is \(\pi_V\).

Take \(n\to\infty\) first, then \(V\uparrow\mathbb Z^d\), for any increasing test on a fixed window. Both limit bounds now give the same value. Inclusion-exclusion gives every pattern probability.

## 3. Wired counts and fixation

Use the Poisson fixation threshold \(\zeta_c\in(0,1)\) of the problem statements. We need two familiar facts about the abelian construction. At intensity \(t>\zeta_c\) the wired instruction counts at every fixed site increase to infinity almost surely. At \(t<\zeta_c\) they stay finite at every site, and the limiting sleeper law has density \(t\). The first fact is the standard stack description of fixation, as in Rolla, *Activated Random Walks on \(\mathbb Z^d\)*, §§2 and 7. The mass assertion also follows from the subcritical exit criterion of Rolla and Tournier. For clarity we give the arguments used here, including the extension of the mass assertion to any ergodic all-active input with finite mean and finite limiting counts.

### 3.1. Odometers

Use common site stacks and a common initial field for all finite domains. Let \(U_V(x)\) count instructions used at \(x\) in wired stabilization on \(V\), extended by zero elsewhere. These counts increase with \(V\). Replay the smaller stabilization in the larger domain, postponing any activity outside the smaller one. By the same comparison, increasing the all-active input increases the counts. Write \(U(x)=\sup_V U_V(x)\). Each finite stabilization is almost surely finite, simultaneously for all finite sets.

Here is a local form of least action. For each \(x\) provide an integer budget of incoming particles and an instruction count \(v(x)<\infty\). Assume that starting with the actual initial state plus the budget, the first \(v(x)\) local instructions are legal and end stably. Require each budget to dominate all arrivals directed there by the prescribed counts at neighboring sites. Then \(U(x)\le v(x)\) everywhere. Indeed a first excess in any finite legal run would occur after exactly \(v(x)\) instructions and at most the budgeted arrivals. Moving those arrivals to the beginning and using local monotonicity gives a stable state, a contradiction. The budgets need not all be realized simultaneously.

If \(U\) is finite at every site, each site and its neighbors have exactly their eventual counts in every sufficiently large cube. The wired final bits stabilize pointwise and give the locally stabilized configuration. Conversely, any locally fixating continuous-time execution on the stacks has finite counts and gives such budgets by moving arrivals to the beginning. The stacks include ineffective sleep attempts at multiply occupied sites. They can be used at rate \(m(1+\lambda)\) at an active site with \(m\) particles.

### 3.2. Statement in terms of finite legal lists

The stack formulation specifies the threshold by the two strict sides of its phase transition. For an ergodic all-active input, activity means that at every site \(x\) and for every integer \(k\) some finite legal list in the full lattice uses at least \(k\) instructions at \(x\). This event is measurable. For each given list, legality is determined by finitely many initial counts and instructions. All lists, sites and integers form countable families.

On the probability-one event of simultaneous finite-domain stabilization, the supremum of the counts in these lists equals \(U(x)\) at each site. A finite-domain legal list remains legal on the full lattice because all arrivals beyond the domain are left unprocessed. Conversely a full-lattice finite list can be run inside a cube containing its sites and their neighbors. It is bounded by the wired counts in that cube. Thus the stack activity event is precisely \(\{U(x)=\infty\text{ for all }x\}\).

Almost surely every direction occurs infinitely often in every stack. If \(U(x)=\infty\), then every neighbor receives unboundedly many jumps in the increasing cubes. Its counts also diverge since it ends with at most one particle. By connectedness either all counts are finite or all are infinite. In particular the two strict sides of the assumed stack threshold give the required boundedness and divergence for the iid Poisson input, which is ergodic and has mean \(t\). The sleep and jump probabilities of MONOTONICITY §1 agree with the normalized instruction weights \(2d\lambda\) for sleep and one per directed jump. No continuous-time result is needed to deduce the stack version of §6.

### 3.3. Conservation of mean mass upon fixation

For any translation-invariant input of finite mean consisting only of active particles, assume \(U<\infty\) almost surely at every site. Run synchronous rounds, using one instruction at every active site, then delivering all jumps. Each finite space-time pattern after finitely many rounds can be realized in a sufficiently large finite cube. A round is equivalent for the unlabelled local states to processing the selected sites in any order, by moving arrivals across legal instructions. The round counts are therefore bounded by \(U\). Their limit stabilizes every site and bounds \(U\) by local least action. Consequently the same local final bits result.

For tracking particles, give each initial particle an independent infinite nearest-neighbor walk. Whenever a jump occurs, choose a particle active before the round by a translation-covariant rule based only on the past and use its next unused walk step. Sleep attempts use independent coins with probability \(s=\lambda/(1+\lambda)\). This has exactly the site-instruction law in the unlabelled process since each step read is fresh.

Fix a label \(j\ge1\) in the ordering of initial particles at each site, assigning unused walks even at sites without this label. Suppose with probability \(a>0\) the \(j\)-th particle at the origin exists and makes infinitely many jumps. Let \(N_k\) count such infinite-jump particles with label \(j\), over all starting sites, whose \(k\)-th step ends at zero. Translation invariance and summation over the displacement give \(\mathbb E N_k=a\). Ignoring existence and activity bounds \(N_k\) by the number of independent prescribed walks ending at zero on step \(k\). This count has expectation one and second moment at most two. Thus \(\Pr(N_k>0)\ge a^2/2\). Yet there are only finitely many arrivals at zero almost surely, so \(N_k=0\) eventually, a contradiction. By countability every particle settles. Summing the probabilities of its final displacement over starting sites and labels now shows that the limiting sleeper density equals the initial mean.

### 3.4. Continuous-time interpretation

The following coupling explains the same statement in continuous time. It works for any translation-invariant input of finite mean \(t\). Use common initial counts, instruction stacks and independent rate-\((1+\lambda)\) clocks of ranks \(1,2,\ldots\) at each site. A ring at rank \(j\le m\) consumes the next instruction at a site with \(m\) active particles. This gives rate one per particle for jumps and rate \(\lambda\) for sleep at a singleton.

On nested cubes the counts up to each time increase with the domain. Otherwise at the first ring giving an excess, the smaller system has used the same number at that site and received at most as many arrivals. Local monotonicity after advancing arrivals shows that the larger system has at least as many active particles there. The ring is therefore accepted in both. This proves the count comparison simultaneously at all times.

For a fixed time horizon \(T\), each finite system also has the same law when implemented with independent rate-one jump clocks attached to particles, ignored during sleep, and independent sleep clocks. The maximum number of particles ever present at \(x\) by \(T\) is bounded by the number whose jump clocks have rung at least their initial distance to \(x\) times by \(T\). Its expectation is at most
\[
        C_T=t\sum_{y\in\mathbb Z^d}
             \Pr(\operatorname{Poisson}(T)\ge |y|_1)<\infty .
\]
The expected instruction count there by \(T\) is consequently at most \((1+\lambda)TC_T\) by the clock intensities. Hence its increasing finite-domain limit is finite almost surely.

At any site, its initial count plus the sum of the limiting counts at its neighbors up to \(T\) bounds every rank that can act there in any cube. There are only finitely many corresponding ring times. The counts at each of those times are nondecreasing in the domain and bounded integers. Thus on each finite window the entire local histories eventually agree. This holds simultaneously for every integer \(T\), giving the infinite continuous-time process by local limits. Its cumulative count at any site over all time equals \(U\), since taking the supremum over \(T\) and the supremum over cubes commute. In particular finite counts give local fixation and the same final bits. Infinite counts give infinitely many jumps and visits, at arbitrarily late times by local finiteness.

## 4. The supercritical local law and the density identity

Let \(p_{V,t}\) be the law of the terminal sleeper set from independent Poisson counts of mean \(t>0\) at all sites of \(V\). Conditional on the initial counts this is a purely active input. Its law is stochastically dominated by \(\pi_V\), since adding one active on each site gives exactly \(\pi_V\). Also \(p_{V,t}\) increases in \(V\). Couple the initial inputs, add the extra sites' particles and restore the killed options as in MONOTONICITY §5. These comparisons hold after adding any fixed deterministic finite list of particles as well.

Accordingly each of these laws has a local limit by the same cofinality argument as for the stationary laws. Write \(p_t\) for the limit without extra particles. It is translation invariant. Its density is at most \(t\). Indeed the expected sleeper fraction in a finite cube is at most \(t\) by conservation with killing. The interior marginal comparison of §1, applied to \(p_{V,t}\), identifies the limit of these expectations with \(p_t(\eta_0=1)\).

Fix \(t>\zeta_c\). For \(i,w\in V\) define
\[
         a_{V,i}(w)=\big\langle\eta_w,(x_i-I)p_{V,t}\big\rangle
                   \ge0,\qquad a_i(w)=\lim_{V\uparrow\mathbb Z^d}a_{V,i}(w).
\]
The limit exists by taking the two limits separately. For each \(i\),
\[
                        \sum_w a_i(w)\le1.                          \tag{1}
\]
Indeed in a common stack realization, adding one active increases the instruction counts and hence cannot decrease the number of exits. The difference of final total masses is at most one. Take expectations in finite sets and use nonnegativity to pass to the limit.

For every interior site \(i\), MONOTONICITY §§2–3 give
\[
 \begin{split}
 \left|a_{V,i}(w)-\frac1{2d}\sum_{j\sim i}a_{V,j}(w)\right|
    &=\big|\langle\eta_w,(x_i-m_i)E_iD_i p_{V,t}\rangle\big|\\
    &\le \|D_i p_{V,t}\|_1=\Pr_{V,t}(i\text{ never visited}).
 \end{split}                                                        \tag{2}
\]
Here \((x_i-m_i)A_i=0\), the vector \(E_iD_i p_{V,t}\) is nonnegative, and both \(x_i,m_i\) preserve mass. The right side tends to zero by §§3.1–3.2. Thus \(i\mapsto a_i(w)\) is nonnegative and harmonic on the entire lattice. Translation covariance gives \(a_i(w)=a_0(w-i)\), so its sum over \(i\) is at most one by (1). A nonzero nonnegative summable function attains a positive maximum. Harmonicity would propagate that value everywhere. Hence every \(a_i(w)=0\).

This extends to adding any fixed finite list. For a deterministic input \(\xi\) let \(F_{V,w}(\xi)\) be the probability of a sleeper at \(w\). For any \(i\) the difference
\[
        H_{V,i}(\xi)=F_{V,w}(\xi+\delta_i)-F_{V,w}(\xi)
\]
lies in \([0,1]\) and its Poisson expectation tends to zero. After adding any fixed list of multiplicities \(r_z\), the law of the input relative to the Poisson law has density
\[
               L(\xi)=\prod_z\frac{\xi_z(\xi_z-1)\cdots
                              (\xi_z-r_z+1)}{t^{r_z}} .
\]
Its second moment is finite and independent of \(V\) once the list lies inside \(V\). Cauchy–Schwarz bounds \(\mathbb E[L H_{V,i}]\) by \((\mathbb E L^2)^{1/2}a_{V,i}(w)^{1/2}\). Telescoping the list therefore gives zero limiting increment for every one-site marginal. Since the two laws are ordered, the chance of a discrepancy on any finite window in an ordered coupling also tends to zero.

Now add one particle at each site of a fixed finite set \(B\). The resulting law dominates \(\pi_B\), extended by vacancies, by comparing first with that input alone and then with the killed domain \(B\). As the added list has no effect in the limit, \(p_t\succeq\pi_B\). Letting \(B\) grow gives
\[
                    p_t=\nu\qquad(t>\zeta_c).
\]
Consequently \(\rho\le t\) for every \(t>\zeta_c\). For \(t<\zeta_c\), §3 gives \(p_t(\eta_0=1)=t\), and \(p_t\preceq\nu\). Taking both limits proves
\[
                              \boxed{\rho=\zeta_c}.                  \tag{3}
\]
This proof needs no prior finite-volume density estimate or concentration theorem.

There is a useful extension without absolute continuity. For a translation-invariant all-active input with \(U=\infty\) almost surely, consider the limiting occupancy probability at \(w\) as a function of a fixed finite list of extra starting sites. With every entry except one fixed, (2) applies to variation of that one entry, since adding the other entries can only lower the probability of no visit. The function is therefore bounded harmonic in each site separately. Such a function of one site is constant on \(\mathbb Z^d\). Indeed use lazy simple walks with holding probability \(1/2\), starting at neighboring sites. In the coordinate where they differ, couple each signed move of one walk with a hold of the other, giving each of these four outcomes probability \(1/(4d)\). Move identically in all other coordinates and couple the remaining holds. The coordinate difference is a lazy symmetric one-dimensional walk until it hits zero almost surely. Then move together. Boundedness and harmonicity give equal values at the two starts. Hence the limiting probability is independent of the list's positions. Translation invariance now makes the increment independent of \(w\) as well. It is nonnegative and its sum over \(w\) is bounded by the length of the list as in (1), so it vanishes. Ordered coupling and comparison with \(\pi_B\) as above again give the local law \(\nu\). This argument applies even without ergodicity whenever the stated divergence holds.

## 5. The three local limits

For any ergodic all-active input of mean \(u<\zeta_c\) whose wired counts are finite almost surely, its fixed-energy terminal law \(\mu_u\) satisfies
\[
       \mu_u\preceq\nu,\qquad
       \|(\mu_u)_W-\nu_W\|_{\mathrm{TV}}\le |W|(\zeta_c-u).          \tag{4}
\]
The finite-volume upper bound by \(\pi_V\) passes to the limit. Section 3.3 gives density \(u\), and the ordered coupling bounds the chance of a discrepancy by the sum of the marginal differences. In particular the Poisson laws \(p_t\) converge to \(\nu\) as \(t\uparrow\zeta_c\).

For PC-7380 the question assumes independence of the limiting background. Take the empty background. The proposed conservative limit is then precisely the Poisson limit in (4). Section 2 identifies the point-source limit with \(\nu\), and §1 identifies the stationary limit with \(\nu\). This proves the requested equality \(\pi=\mu=\alpha\). Formula (4) directly handles varying ergodic all-active inputs satisfying its hypotheses. For initial sleepers the argument here uses the background-independence assumption of PC-7380.
