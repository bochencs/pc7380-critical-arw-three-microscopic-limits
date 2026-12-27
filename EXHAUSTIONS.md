# Product comparison, mixing and an independent-label construction

Use the finite graph comparisons of [MONOTONICITY](MONOTONICITY.md) §§3–5. Write \(\pi_I\) for the stationary law on a finite interval \(I\) and \(\nu\) for its bulk limit. The following conclusions do not require any bound on the speed of convergence.

## 1. Comparison with independent blocks

For disjoint finite subintervals \(I_1,\ldots,I_m\) of \(I\),
\[
                       \pi_I \succeq \bigotimes_{j=1}^m \pi_{I_j},   \tag{1}
\]
with the right side extended by vacancies. Indeed initially kill all exits from each \(I_j\) and put one active at every site of those subintervals only. Their stabilization laws are independent because the instruction stacks are disjoint. Add one active at each remaining site and restore the killed options one by one. By taking \(I\) to infinity we can replace \(\pi_I\) on the left by \(\nu\) restricted to any finite set containing the blocks.

We use the elementary finite coupling form of stochastic order. Given two laws on a finite partially ordered set, connect lower states to upper states by edges precisely when the upper state dominates the lower one. Put capacities equal to the respective masses on the source and sink edges, and capacity two across the order edges. For every lower subset, its mass is at most the upper mass of its upward closure by the test on that closure. Every cut therefore has capacity at least one. A unit flow gives a coupling supported on ordered pairs.

## 2. Total variation comparison and density

Write \(\rho=\nu(\eta_0=1)\), where \(\eta_x\) denotes occupancy. For \(W_j\subset I_j\), the total variation distance satisfies
\[
 \left\|\nu_{\cup W_j}-
              \bigotimes_{j=1}^m \nu_{W_j}\right\|_{\rm TV}
        \le 2\sum_{j=1}^m\sum_{x\in W_j}
                         \big(\rho-\pi_{I_j}(\eta_x=1)\big).         \tag{2}
\]
Indeed each compared law dominates the same product of the \(\pi_{I_j}\) restricted to the windows. In the ordered coupling with that product, the probability of any discrepancy is bounded by its expected number. Both couplings have the same expected discrepancy count by translation invariance of \(\nu\), which proves (2).

For any fixed number of windows of bounded diameter whose pairwise distances go to infinity, take disjoint enlargements with boundary distances tending to infinity. Every summand tends to zero by the interval limit. This proves mixing of every finite order, first for cylinder events and then by approximation for arbitrary events. The same reasoning gives a uniform comparison inside any interval containing these enlarged blocks, since its law lies between the product and the bulk law.

In particular the single-site density agrees with the limiting mean density on finite intervals. Each marginal of \(\pi_I\) is at most \(\rho\), and all sites at distance at least \(L\) from either endpoint have marginal at least \(\pi_{[-L,L]}(\eta_0=1)\). Take \(|I|\to\infty\) first and \(L\to\infty\) next. This argument does not require identifying the mean density with any other model parameter.

## 3. A translation-equivariant construction from independent labels

Sample an independent uniform variable \(U_x\) at each site \(x\in\mathbb Z\), and an independent sequence of uniform variables \(V_{x,m}\), \(m\ge0\), there, with all labels independent. For level \(m\), cut the edge \((x,x+1)\) when \(U_x\le2^{-m}\). Each level has finite interval blocks almost surely, and these partitions are nested. Every given finite interval eventually lies inside one block almost surely, since each interior edge has positive \(U_x\).

Conditional on the cuts at all levels, sample independent single-site laws at level zero from \(V_{x,0}\). Given the field at level \(m-1\), consider each parent interval \(I\) at level \(m\). By (1) choose a coupling of the product of the child laws with \(\pi_I\) supported on inclusion. Use the conditional upper-state distribution given the sampled child pattern. Sample this distribution with \(V_{\min I,m}\). Fix one coupling and a common ordering of configurations for each possible ordered list of child lengths. There are only countably many such lists. Thus the choices depend only on relative positions. Values on conditional null events can be chosen to contain the lower pattern.

Inductively the level-\(m\) configurations, conditional on all cuts, are independent across blocks with the correct stationary laws. They increase coordinatewise. Hence they have a pointwise limit measurable in the independent labels. Every operation commutes with translations. Conditional on the cuts, any fixed window is eventually in an interval whose two endpoints recede to infinity. Its level marginals converge to \(\nu\) by cofinality. Thus the limiting field has law \(\nu\), giving a translation-equivariant factor of independent identically distributed labels.

The construction gives finite certificates for occupied coordinates almost surely on the event of occupancy, by stopping at the first occupied level and exposing the finitely many relevant blocks and labels. It makes no finite determination claim for vacant coordinates.

## 4. Extension to finite subsets of an infinite graph

The same comparison gives a local limit along any cofinal exhaustion of a countable graph with fixed positive finite sleep rates and a fixed jump kernel killed upon leaving the chosen finite set. Assume that on every finite set the sink is reachable from every site. The all-active stabilization is invariant under each drive, and it is the unique stationary law for any drive assigning positive probability to every vertex by the argument of PROOF §5. Comparing arbitrary nested finite sets gives a directed family of increasing laws on cylinder events of the form “all sites of this set are occupied.” Inclusion-exclusion and cofinality give a common limit on all patterns. Any automorphism preserving the jump kernel and the rates preserves this law.

In particular this applies to all finite subsets of \(\mathbb Z^d\) for the symmetric nearest-neighbor process. The comparison with independent blocks, and hence the estimate (2) and mixing of all orders in this translation-invariant case, apply also to separated finite subsets enlarged by boxes of radius tending to infinity.

The factor construction extends to \(\mathbb Z^d\) as well. At each level \(m\ge1\) assign fresh independent continuous priorities to sites. Each site \(x\) selects the minimum-priority center in the box \(x+[-2^m,2^m]^d\). The partition by selected centers has finite cells. For each fixed \(x,y\), the probability that they select different centers is bounded by the ratio of the symmetric difference to the union of their two boxes. This follows by considering the position of the minimum on the union. These probabilities are summable in \(m\) for fixed \(x,y\).

Define a new partition at \(m\) by agreement of centers at every level \(l\ge m\). These partitions are nested and have finite cells. Almost surely every pair of sites eventually belongs to the same cell, by summability and countability. Start with singleton cells at level zero. The conditional couplings in §3 work for arbitrary finite cells by the same product comparison. Use lexicographic minima and choose couplings by the finite cell shapes and subdivisions up to translation. This gives a translation-equivariant factor with the stated bulk law in every dimension. The use of infinitely many future partitions here does not give the finite certificates from the one-dimensional construction.
