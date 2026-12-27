# Monotonicity under particle addition and restoration of killed jumps

**Theorem.** Fix \(0<\lambda<\infty\). For any two nested finite intervals of \(\mathbb Z\), the stationary sleeper set in the larger interval stochastically dominates the stationary sleeper set in the smaller interval, extended by vacancies. Consequently every fixed-window pattern probability has a limit along increasing centered intervals. The limiting law is invariant under translations and reflections.

The finite intervals use nearest-neighbor jumps with probability \(1/2\) in each direction, killing at the first exit. At each drive step an active particle is added uniformly and the system is stabilized. Stochastic domination means comparison of expectations of all increasing functions under inclusion of sleeper sets.

The proof establishes the active-input monotonicity condition in [issue 7830](../../public/issue-7830-1104.json) of Yixiong Chen. We prove a stronger comparison for every increasing test on every finite graph with a reachable sink. We also give a direct argument for the effect of restoring a killed jump. Neither comparison assumes that arbitrary initial sleepers are harmless. Indeed adding an active particle to a sleeper on the one-vertex interval can empty the site. We will identify the stationary law using an entirely active input.

## 1. Finite stabilization and its algebra

Let \(V\) be a finite vertex set. Write \(P_{ij}\) for the transition probabilities of a jump within \(V\), with the remaining probability going to a sink. Allow labels on sink transitions. Every vertex must have a positive-probability path to the sink. One may allow positive finite site-dependent sleep rates. Write
\[
 s_i=\frac{\lambda_i}{1+\lambda_i},\qquad q_i=1-s_i,\qquad
 t_i=\frac{q_i}{s_i}.
\]
A site with one active particle sleeps on the next instruction with probability \(s_i\), otherwise it jumps. With two or more active particles, a sleep instruction has no effect. The jump destination has law given above, independently at each instruction.

For clarity, these instructions give the same stabilized law as the stated continuous-time process. Assign independent instruction stacks to the sites and process any active site at each step. In continuous time, conditional on which site next acts, the instruction for a lone particle has the given probabilities. At a multiply occupied site one can skip ineffective sleeps until a jump. The stabilized states and exit counts do not depend on the legal order of processing. Here are details.

Order local states as \(0<\mathrm{sleep}<1<2<\cdots\), where integers count active particles. At a single site, an arrival just after a legal instruction can be moved to just before it, preserving legality and the resulting local state. This includes an arrival waking a particle that just slept. For local bookkeeping a self-loop jump is a departure followed by an immediate arrival. Thus for a fixed number of instructions used at a site, we may move all arrivals there to the beginning when computing its final state. The local instruction maps are increasing on their legal domains. If a legal run first tries to exceed the instruction count of a stabilizing run at a site, the two runs have so far used the same number of instructions there. The first run has received at most as many arrivals there, since it has used at most the other counts everywhere. Its site must therefore already be stable, a contradiction. Two legal stabilizing runs have identical counts and outputs.

For a fixed finite input there is a geometric tail on the number of instructions in blocks of bounded length. In fact prescribe jumps decreasing the distance to the sink at every active site until stabilization. Their probability is bounded below uniformly over the finitely many states with at most the initial particle count, and each jump decreases the sum of the distances. This argument also applies below uniformly over a compact parameter interval whenever the required paths have probabilities bounded away from zero. Unused stacks after any finite legal stabilization are fresh. Bringing additional arrivals to the beginning preserves the legality of the earlier instructions, so sequential addition and stabilization can equally be performed with all the additions present at the outset. This proves commutation of the addition operators, including any multiplicative weights for exits.

We use one probability-generating variable \(y\) for a designated class of sink transitions, called marked exits. Other sink transitions have weight one. For \(0\le y\le1\), write \(c_i(y)\) for the sum of the weighted sink probabilities on a jump from \(i\). For a subset \(W\subseteq V\) work on \(W\) with the same \(c_i(y)\), giving weight zero to every transition from \(W\) into \(V\setminus W\). Thus a trajectory making such a transition contributes nothing. We call this the restricted process on \(W\).

Use column vectors indexed by sleeper sets \(S\subseteq W\), with basis \(e_S\). Let \(x_i\) be the operator of adding an active particle at \(i\in W\), stabilizing, and weighting the result by \(y\) per marked exit, discarding forbidden trajectories. Define
\[
 m_i=c_i(y)I+\sum_{l\in W}P_{il}x_l,\qquad
 z_i=(1+t_i)x_i-t_i m_i.
\]
Two active particles at a site force a jump before either can sleep. A lone particle added to a vacant site can sleep immediately. Therefore
\[
       x_i(x_i-m_i)=0,\qquad z_i e_S=e_{S\cup\{i\}}\quad(i\notin S).   \tag{1}
\]
The second equality follows by taking the first instruction at \(i\) in the stabilization.

We identify vectors with elements of the commutative polynomial algebra on the \(x_i\) modulo just the first relations in (1), acting on \(e_\varnothing\). To justify this identification, write \(x_B=\prod_{l\in B}x_l\). For \(i\in B\), \(x_B x_i=x_B m_i\). Simultaneously solve these equations for the products \(x_B x_i\), \(i\in B\), using invertibility of \(I-P_{BB}\) by transience. This expresses them as combinations of squarefree products. The squarefree span is thus closed under multiplication by each \(x_i\), and the dimension is at most \(2^{|W|}\). By (1) the squarefree \(z_S=\prod_{i\in S}z_i\) give all \(2^{|W|}\) basis vectors. This proves the identification, with the \(z_S\) basis corresponding exactly to sleeper probabilities.

## 2. Projections that remove trajectories visiting a site

For \(j\in W\) write \(W-j=W\setminus\{j\}\). Define \(D_j^W\) from vectors on \(W\) to vectors on \(W-j\) by substituting \(x_j=0\) and keeping the other active variables. This is well-defined by (1), since all remaining relations become those of the restricted process on \(W-j\). The operation depends on \(y\). For an active input, represented by a product of the \(x_i\) with repetitions allowed, the result counts precisely the trajectories never visiting \(j\), including at the initial time. In particular these vectors are nonnegative. Also removals commute,
\[
             D_j^{W-k}D_k^W=D_k^{W-j}D_j^W\qquad (j\ne k).            \tag{2}
\]

For arbitrary sleeper vectors let \(\Pi_{j0}^W,\Pi_{j1}^W\) select the components with \(j\) vacant or occupied, respectively, and erase \(j\). Write \(E_j^W\) for extension from \(W-j\) to \(W\) by declaring \(j\) vacant. Let
\[
 M_j^W=c_j(y)I+\sum_{l\in W-j}P_{jl}x_l^{\,W-j}
\]
act on the smaller space, with the superscript specifying the restricted operators. This represents a jump from \(j\), followed by stabilization with visits to \(j\) forbidden. Substituting into the stable monomials gives
\[
       D_j^W=\Pi_{j0}^W-t_j M_j^W\Pi_{j1}^W,\qquad
       A_j^W=I-E_j^W D_j^W.                                         \tag{3}
\]
Here \(z_i\) for \(i\ne j\) becomes the same stable variable in the smaller algebra and \(z_j\) becomes \(-t_j M_j^W\). In particular \(D_j^W E_j^W=I\). The operator \(A_j^W\) has nonnegative entries. It annihilates the components with \(j\) vacant and sends an occupied component to itself plus the nonnegative contribution \(t_j E_j^W M_j^W\Pi_{j1}^W\) from that component.

We claim the following cone is preserved by every \(A_k^W\),
\[
        \mathcal C_W=\{p\ge0:\ D_j^W p\ge0\text{ for all }j\in W\}.    \tag{4}
\]
All inequalities are coordinatewise. The case \(j=k\) follows from \(D_k^W A_k^W=0\). For distinct sites define
\[
 B_{jk}= M_j^W E_k^{W-j}-E_k^{W-j}M_j^{W-k}.
\]
This operator from \(W-\{j,k\}\) to \(W-j\) is nonnegative. In the first term start with \(k\) vacant, make the jump from \(j\), then stabilize forbidding \(j\). The second term keeps just the same trajectories that additionally avoid \(k\), with the same weights. Comparing (3) in the two domains gives
\[
 D_j^W E_k^W
       = E_k^{W-j}D_j^{W-k}-t_j B_{jk}\Pi_{j1}^{W-k}.
\]
By (2) it follows that
\[
 \boxed{\quad D_j^W A_k^W
        = A_k^{W-j} D_j^W+t_j B_{jk}\Pi_{j1}^{W-k}D_k^W .\quad}     \tag{5}
\]
Both terms on the right are nonnegative on \(\mathcal C_W\). This proves the claim. Moreover, on this cone, \(0\le A_k^W p\le p\) by (3).

## 3. Adding a particle

Return to \(W=V,\ y=1\) and omit domain superscripts. Let \(p\in\mathcal C_V\). The vector \(A_i p\) belongs to the kernel of \(D_i\). In the algebra this kernel is the ideal generated by \(x_i\), since imposing \(x_i=0\) gives exactly the smaller algebra. Hence (1) implies \((x_i-m_i)A_i p=0\). Define \(T_i=q_i I+s_i A_i\), which preserves the cone and satisfies \(0\le T_i p\le p\) there. Using \(p=E_i D_i p + A_i p\), \(x_i=s_i z_i+q_i m_i\), and the fact that the jump probabilities sum to one including the sink, we obtain
\[
 (x_i-I)p
    =s_i(z_i-I)E_iD_i p+
                  \sum_{l\in V}P_{il}(x_l-I)T_i p.                 \tag{6}
\]
The first term is a nonnegative combination of differences \(e_{S\cup\{i\}}-e_S\) with \(i\notin S\). Iterate (6) in the remaining terms. At depth \(m\) every remaining vector inside a difference \(x_l-I\) is still in the cone, dominated by \(p\) coordinatewise. Since \(x_l\) is stochastic, the sum of the \(\ell^1\) norms of the remaining terms is at most
\[
                  2\|p\|_1 \Pr_i(\text{walk survives }m\text{ jumps}),
\]
which tends to zero by transience. Thus \((x_i-I)p\) pairs nonnegatively with every increasing function of the sleeper set.

Every purely active input has a stabilized law in the cone by the no-visit interpretation of \(D_i\). Consequently any further active particle at any vertex increases this law in stochastic order. The statement handles arbitrary finite multiplicities, including zero initial particles. The input condition is essential.

## 4. Restoring a killed jump

Take one labeled jump option of fixed probability \(a>0\) at a vertex \(o\). When chosen it sends the particle to \(b\in V\) with probability \(\theta\), and kills it otherwise. Assume the graph at \(\theta=1\) still has a sink reachable from every vertex. Then all intermediate graphs do too. Start with any fixed finite active input. Denote the terminal sleeper law by \(p_\theta\). Let \(N\) be the number of kills by the designated option, and \(S\) the final sleeper set. Put \(w_\theta=\mathbb E_\theta[N e_S]\).

First \(w_\theta\in\mathcal C_V\), using the cone for this \(\theta\) at \(y=1\). Mark precisely these kills and form \(p_\theta(y)=\mathbb E_\theta[y^N e_S]\). For each \(j\), the vector \(D_j(y)p_\theta(y)\) counts paths never visiting \(j\) with the same weights. Its derivative from the left at one is nonnegative. The entries of \(M_j(y)\) have nonnegative derivatives there as well, being generating functions with nonnegative coefficients. These generating functions are polynomials, since the number of kills cannot exceed the number of particles supplied, counting any starting sleepers. Differentiating (3) in the fixed sleeper coordinates gives
\[
 D_j(1) w_\theta
   =\left.\frac{d}{dy}\{D_j(y)p_\theta(y)\}\right|_{y=1}
                       +t_j M_j'(1)\Pi_{j1}p_\theta\ \ge0 .          \tag{7}
\]

For \(0<\theta<1\), with \(x_b\) the ordinary addition operator at this value of \(\theta\),
\[
                 \frac{d}{d\theta}p_\theta
                         = \frac{1}{1-\theta}(x_b-I)w_\theta .       \tag{8}
\]
To verify it, use a fixed deterministic legal processing rule. Differentiate the probability of each finite trajectory by choosing one occurrence of the designated option and differentiating its Bernoulli decision. This is justified on compact subintervals of \((0,1)\) by the geometric tail and a bound on the absolute logarithmic derivative of each trajectory by a constant times its length. Conditional on the history just before that decision, the two possible continuations begin in states differing by one active particle added at \(b\). By the abelian property, the conditional law in the return case is \(x_b\) applied to the terminal law in the kill case. The difference is therefore \(x_b-I\) applied to the latter law. Summing over such histories counts each actual kill once after multiplication by \(1-\theta\). This proves (8).

By (7) and §3, (8) is nonnegative against every increasing test. Continuity to both endpoints follows by finite-time approximation and the geometric tail. For uniformity near either endpoint use paths leading to the sink in the graph at that endpoint, whose probabilities remain bounded below in a neighborhood. Thus restoring a killed jump increases the stabilized sleeper law.

## 5. Stationarity and the interval limit

On a finite interval with killed exits and uniform drive, the stabilization from one active at every site is stationary. Indeed for \(B=V\) the relations in §1, with \(y=1\), have the unique solution \(x_Vx_i=x_V\) for all \(i\). This gives invariance under each drive site. From any stable configuration one can successively wake sleepers by adding at their sites and prescribing only jumps along paths to the sink until the activated particles exit. Repeating as needed clears the configuration with positive probability. From empty, adding at desired sites and sleeping immediately produces any specified sleeper set with positive probability. Hence the finite drive chain is irreducible and the invariant probability is unique.

Embed a smaller interval in a larger one. Initially kill the jumps from the smaller interval to the additional sites and start with one active on each old site only. The resulting law is the old stationary law extended by vacancies. Add one active on each new site, using §3. Restore the killed options one at a time, using §4. Every intermediate graph has a reachable sink from every site, since the completely restored graph has this property and an extra killing option only shortens an exit path. The fully restored law is the new stationary law. This proves the stated domination.

For a fixed finite set \(B\), the probability that every site of \(B\) is a sleeper increases along nested intervals and is bounded by one. Its limit along the centered intervals equals its supremum over all finite intervals containing \(B\), by cofinality. For disjoint finite \(B,C\), the event that every site of \(B\) is occupied and every site of \(C\) is vacant has probability
\[
         \sum_{J\subseteq C}(-1)^{|J|}
                    \Pr(B\cup J\text{ consists of sleepers}).
\]
Thus every pattern probability converges. The limits are consistent finite-dimensional probabilities and determine a probability law on \(\{0,1\}^{\mathbb Z}\). The supremum characterization and covariance of the finite model under translations and reflections give the same invariances for this law. This proves the desired bulk limit without assuming an infinite-volume drive dynamics.
