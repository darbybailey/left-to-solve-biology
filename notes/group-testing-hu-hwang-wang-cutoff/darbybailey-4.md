# A rank recursion for adaptive OR search at finite counts

Darby Bailey with OpenAI Codex, 17 December 2026. Mathematical note for independent review.

Exactly $d$ of $n=d+g$ labels are marked. A test asks whether any label in a chosen subset is marked. Write $M(d,n)$ for the minimum worst-case number of adaptive tests to identify the marked set. Logs are binary.

**Review guide.** There are two separate claims. The finite-count argument uses the literature dependencies stated below, plus exact arithmetic and search. The last appendix independently proves the smaller bound 100n ≤ 269d in Lean on a proposed statement. The appended Lean code does not prove the larger analytic result. Neither claim has been verified by an independent nonauthor through this submission. This supplement has no bearing on the upper strategy counterexample itself.

## Statement

Take
$$
 p=.1955,\quad r=1-p,\quad a=-\log p,\quad b=-\log r,\quad
 U=a-1,\quad\alpha=a-2,\quad k=(1-b)/U,\quad\beta=1-k.
$$

**Theorem, using the stated literature dependencies and finite integer checks.** For $1\le g\le2d$,

$$
 M(d,d+g)\ge
 \min\{d+g-1,\ \min(2d+\beta g,ad+bg)-E(g)\},
 \qquad E(g)=c(g)+\tfrac12\log(3(1+k)g+1).\tag{1}
$$

Use $c(g)=1.263$ for $g\le79$ and $c(g)=2.122$ otherwise.

**All-count corollary.** For every integer $1\le d<n$ with $21n<59d$,
$M(d,n)=n-1$. This strict ratio bound $59/21=2.8095238\ldots$ includes the full range $5n\le14d$. It uses the additional finite arguments of §§7–8. In particular $M(15,42)=41$, $M(19,53)=52$, $M(20,56)=55$ and $M(26,73)=72$. More strongly, for $16n\le45d$ the same conclusion holds with one case left unresolved here, $(21,59)$.

For $d\ge D$ the following additional inclusive ratios $d<n\le cd$ have the same conclusion. These $D$ are sufficient thresholds.

| $c$ | $D$ | $c$ | $D$ |
|---:|---:|---:|---:|
| 2.75 | 1 | 2.965 | 1,463 |
| 2.80 | 1 | 2.967 | 1,910 |
| 2.85 | 76 | 2.967275 | 1,992 |
| 2.90 | 139 | 2.97 | 3,400 |
| 2.93 | 253 | 2.972 | 6,637 |
| 2.95 | 500 | 2.973 | 12,000 |
| 2.96 | 907 | 2.974 | 47,317 |

This note extends [Peiwei Wu and Qian Peng, 12 December 2026, v2.0.0](https://doi.org/10.5281/zenodo.25121706), hereafter WP. See their [versioned source](https://github.com/zxcipo753/hu-hwang-wang-group-testing-bound-157-57/blob/v2.0.0/main.tex), [biology PR 370](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/370) and the [problem statement](https://lefttosolve.com/biology/p/group-testing-hu-hwang-wang-cutoff). For $c=2.85,2.90,2.93,2.95$ WP Table 2 gives $D=480,920,1950,6500$. The present leading cutoff $1+1/k=2.974395106098\ldots$ is below WP Theorem 1's asymptotic $2.984575189282\ldots$. The aim here is a small **finite** loss. The unrestricted asymptotic question stays open. See also the all-size $2.70$ argument of [PR 92](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/92), the related [PR 163](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/163), and finite upper strategies by NickPlaysCrypto in [PR 933](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/933).

The new part uses two convolutions by quadratics in the excess rank. Fourteen kinds of first contact with isolated triples reduce to these two operators by coefficient comparisons. A supporting line involving the adjacent rank controls the cost at the mode of the full family. A sector bound for the rank polynomial then gives a sharper mode estimate by Fourier integration. A parity adjustment in the price argument and a separate exact search finish the small counts. Supermultiplicativity turns a bounded computation into an all-size result. The proof uses WP §2 for layer interlacing and isolated-pair contraction, WP §§3–5 for the release construction, cut and join analysis and path decomposition, and WP §§6–8 for the stopping and transfer framework. We state the applicable ingredients and check the constants below. The only lemmas imported without proof are the two §1 facts below, from the WP section entitled *Exact restrictions, isolated pairs and interlacing*, whose source file has Git blob ID 41ddb4167c2190bbcc77f539d0c1c48a5f995567. The release, adversary, product and transfer arguments here are adapted from WP and are included to track changes in their hypotheses. This is a computationally assisted partial result for review, with local cross-checks. No official verification or external replication is claimed.

## 1. Exact-size families and isolated components

A family is the complete set of size-$d$ subsets of $m=d+g$ labels meeting each positive clause of a multiset $H$. Let $h$ be its optimal height. We use two known facts.

* An isolated positive pair has neither position in any other clause. If $g\ge1$ and the family is nonempty, replace that pair by one free bit and decrement $d$ by one. The height decreases by exactly one. An unmarked spare corresponds to a singly marked pair in either orientation, and a marked spare to a double. For sources see WP §2, [Hu, Hwang and Wang](https://doi.org/10.1137/0602011), [Leu](https://doi.org/10.1017/S1446181108000175) and [Yolanda101 §6](https://github.com/Yolanda101/minimax-group-testing/blob/0529b290dde85ed7385f4d6ac3f02b4bf45c9589/paper/entropy-bound.md).
* Suppose each position belongs to at most two clauses. Under independent Bernoulli $p$ labels conditioned on hitting all clauses, the count probabilities are log-concave on contiguous support. The least mode $j(H)$ increases by zero or one on adding a clause within the degree bound, or adding a free bit. The variance of the count is at most $m/4$. For a position of degree at most one, the probability of a zero conditional on total count $i$ is nonincreasing in $i$. These are the interlacing and variance statements of WP §2. In particular, fixing such a position to zero when feasible cannot increase the least mode. This operation multiplies the old count probabilities by these nonincreasing fractions and renormalizes.

Designate $t$ isolated positive triples. Their excess rank is their total number of marks minus $t$. The remaining labels form the exterior. Put

$$
 G(X)=3+3X+X^2,\qquad
 z=9114/10000,\quad L=2/(1+z),\quad
 J(X)=1+2z+(2+2z)X+X^2 .
$$

For polynomials the minimum below is taken coefficient by coefficient. Starting with $A_0=1$, define

$$
\begin{aligned}
 A_1&= L\min\{3+3X,\ 1+2z+(2+z)X\},\\
 A_t&= L\min\{G A_{t-1},J A_{t-1}\}\quad (t\ge2).
\end{aligned}\tag{2}
$$

Write $A_t(i)=[X^i]A_t$, using zero outside the support. In particular $A_t(2t)=0$ for $t>0$. The top coefficient is deliberately discarded, and one coefficient at $t=1$ is reduced to handle a miss leaving no unmarked labels.

## 2. Why the rank recursion is a lower bound

Let $P$ be any auxiliary law on exterior words $\xi$ with completions. The exact size specifies the excess $i(\xi)$ on the designated triples. Then

$$
 h\ge H(P)+\mathbb E\log A_t(i(\xi)).\tag{3}
$$

We may assume positive coefficients on the support of $P$. The actual exact-size family stays complete, including words assigned zero auxiliary probability. Prove (3) by lexicographic induction on $t,h$. At $t=0$ this is leaf counting by entropy. At $t>0$ a supported excess is strictly below $2t$. Some triple is not fully marked, and permuting it gives distinct candidates. Hence there is a splitting query in an optimal pruned tree. When the first query touches no designated triple, condition on its exterior answer. The loss of entropy is at most the test earned and both child heights fall.

Otherwise split on the actual test if it touches at most four designated triples. If it touches more than four, split privately on its positions from just four of those triples. A private hit determines the true answer. A private miss may leave the full original height necessary, costing back one test. Let $\epsilon$ be the private indicator. Let $j$ count the designated triples in this split and $s$ the number probed in one position each. A splitting test cannot contain a complete positive clause. Thus the other $j-s$ triples are probed twice.

Release these $j$ triples into the exterior. On a hit retain their positive clauses and record the hit. On a miss, delete tested zeros and any forced marks, counting them as recorded constants. A doubly probed triple forces one mark, leaving zero excess. A singly probed triple leaves an isolated positive pair. When an unmarked label remains, contract all $s$ pairs for $s$ earned tests. Replace them in the auxiliary law by their spares. These contractions keep the remaining unmarked count unchanged. When there is no unmarked label left, the miss branch is a singleton. All spare bits would be one. This branch receives no contraction credit.

### Local weights

Let $Y$ denote the split answer, $x$ the probability of a miss and $h_2$ binary entropy. For any $y>0$,

$$
 1-h_2(x)\ge\log(2/(1+y))+x\log y.
$$

For a fixed exterior word, consider all assignments to the released labels after these reductions. Weight each assignment of released excess $k'$ by $A_{t-j}(i-k')$, multiplying on a miss by $y2^{s-\epsilon}$, with $s$ replaced by zero in the exponent if contraction credit is unavailable. Normalize the positive weights for each $\xi$. Every positive term specifies feasible assignments. The earned tests and child entropies in (3) give the log of the resulting weight sum plus $\log(2/(1+y))$, averaged over $\xi$ and added to $H(P)$. Indeed the new exterior and $Y$ recover the old exterior and the reduced released labels, including recorded constants. The entropy chain rule therefore subtracts exactly $h_2(x)$ when passing to conditional children. At fixed $\xi$ the entropy plus mean log weight of a normalized law is the log of its weight sum. The displayed entropy bound pays the extra multiplier $y$. On the singleton miss with no unmarked label left, a nonzero term requires $t=j$ because untouched triples would all be saturated. Its entropy and remaining height are zero.

The two possible polynomials for this weight sum, including the factor $2/(1+y)$ and before multiplication by $A_{t-j}$, are

$$
\begin{aligned}
 P^+&=\frac2{1+y}G^j,\\
 P^-&=\frac2{1+y}\left[G^j-(2+X)^s+
            y2^{-\mathbf1_{\{j=4\}}}D_s(X)\right],\\
 D_s(X)&=2^s(1+X)^s-\mathbf1_{\{t=j\}}(2^s-1)X^s.
\end{aligned}\tag{4}
$$

The first applies if the exterior already hits the query. The second applies otherwise. It is a lower estimate when $j=4$ on a public split since we have allowed the private penalty there as well. The ordinary missed words contribute $(2+X)^s$, removed before counting the spares. The spares contribute $(1+X)^s$ times their earned multiplicity, with the top term adjusted when $t=j$. This adjustment is conservative if some exterior zero still remains.

### Fourteen comparisons

Use the following $10^4 y$ values in order $s=0,\ldots,j$.

| $j$ | $10^4y$ |
|---:|---|
| 1 | 3587, 9114 |
| 2 | 749, 1853, 5399 |
| 3 | 187, 430, 1020, 2620 |
| 4 | 49, 110, 250, 580, 1402 |

Write $F_j=G^j$ and $R_j=J^j$ when $t>j$. When $t=j$, replace one factor of $G$ by $3+3X$ and one factor of $J$ by $1+2z+(2+z)X$ respectively. By iterating (2), both $L^j F_j A_{t-j}$ and $L^j R_j A_{t-j}$ dominate $A_t$ coefficientwise. The appendices check

$$
 P^+\ge L^j F_j,\qquad
 P^-\ge L^j[(1-\theta)F_j+\theta R_j]
$$

coefficientwise in both last-block cases, with $\theta=1$ for $j=s=1$, $\theta=1/2$ for $j=s=2$ and zero otherwise. Thus each relevant weight sum is positive and covers $A_t(i)$. This completes (3). In particular, choosing the exterior probabilities proportional to $A_t(i(\xi))$ gives
$h\ge\log\sum_\xi A_t(i(\xi))$ when the sum is positive.

## 3. Weight at the mode

Return to the product law conditioned on $H$, with maximum degree two, all isolated triples designated, and $d=j(H)$. Let $\pi_d$ be the mass of the total mode. Denote total rank by $Y$ and the designated excess by $X_t$. Its probabilities $P_t(i)$ are independent of the exterior count and log-concave on $0,\ldots,2t$ by WP §2. Put

$$
 x=p/r,\qquad w=\frac1{2(1-r^3)},\qquad
 P_t(i)=\frac{[X^i]G(X)^t\,x^i}{G(x)^t},\qquad
 B_t(i)=\frac{A_t(i)x^i}{(wG(x))^t}.
$$

The coefficient notation in $P_t$ means to extract the coefficient of $G^t$ before multiplying by $x^i$. We will prove

$$
 \mathbb E\left[\frac{B_t(X_t)}{P_t(X_t)}\ \middle|\ Y=d\right]\ge
 \begin{cases}
 13/20&0\le t\le26,\\
 1/2&t>26.
 \end{cases}\tag{5}
$$

This holds for $t=0$ immediately. Two mode comparisons suffice for the proof.

**Adjacent rank.** Shift each designated rank up by one, keeping the exterior count fixed. Summing the joint probabilities before and after gives
$\mathbb E[P_t(X_t+1)/P_t(X_t)\mid Y=d]\le\Pr(Y=d+1)/\pi_d\le1$.

**Tails.** For any index $m_0$ in the support and $h>m_0$,

$$
 \Pr(X_t\ge h\mid Y=d)\le P_t(h)/P_t(m_0).
$$

If $h$ is outside the support the tail is empty. Otherwise put $u=h-m_0$. For $i\ge h$ the ratio $P_t(i-u)/P_t(i)$ is at least $P_t(m_0)/P_t(h)$ by log-concavity. Lowering all these ranks by $u$ at fixed exterior compares the joint mass to a part of the mass at $d-u$, which cannot exceed $\pi_d$. The lower tail has the reflected inequality.

### Two finite checks

Take $b_0=24000$. For each $1\le t<2b_0$ the arithmetic checks find indices $l\le m_0<h$ and a nonnegative rational $\lambda$, with

$$
\begin{aligned}
 B_t(i)&\ge q[(1+\lambda)P_t(i)-\lambda P_t(i+1)]
                  &&(l\le i<h),\\
 (1+\lambda)(P_t(l-1)+P_t(h))&\le \eta P_t(m_0).
\end{aligned}\tag{6}
$$

For $t\le26$ use $(q,\eta)=(67/100,2/67)$. Otherwise use $(21/40,1/21)$. Outside $[l,h)$ set the lower bound to zero. The two mode comparisons give at least $q(1-\eta)$ in (5), proving the finite portion.

Write $\mu=(3pr+2p^2)/(3r^2+3pr+p^2)$ for the mean excess of one triple. For $b_0\le t<2b_0$ the second check is

$$
 B_t(i)\ge10\quad\text{for every integer }|i-\mu t|\le\sqrt{2(t+1)}+1.\tag{7}
$$

Both checks use the two quadratics (2). We detail the directed rounding in §9.

### Extension to all counts

The sequence is supermultiplicative in the sense
$A_{s+t}\ge A_s A_t$ coefficientwise. For $s=1$ the two defining polynomials of $A_1$ are dominated by $LG,LJ$ respectively, so multiplying $A_1$ by $A_t$ gives a lower bound on their minimum after convolution with $A_t$. Induct in $s$ using that convolution by a nonnegative polynomial preserves inequalities. Equivalently, $B_{s+t}$ dominates the convolution of $B_s,B_t$.

For $t\ge2b_0$, the variance of $X_t$ is below $.31t$ since one triple has variance
$pr(9-6p)/(3-3p+p^2)^2$.
Chebyshev's inequality gives a rank $m_0$ with $|m_0-\mu t|\le\sqrt t$ and $P_t(m_0)>1/(3\sqrt t)$. The interval holds at least $.69$ of the mass and contains at most $2.05\sqrt t$ integers. At $h=\lceil\mu t+2\sqrt t\rceil$ we have $P_t(h)<.45P_t(m_0)$. Otherwise log-concavity would give probability at least $.15/\sqrt t$ on every intervening rank. From $\lceil\mu t+\sqrt t\rceil$ to $h$ these ranks would contribute at least
$(.15/\sqrt t)\int_{\sqrt t}^{2\sqrt t}v^2\,dv=.35t$
to the variance by the upper endpoint sum. The reflected bound holds below the mean. By the tail comparison, at least $.1$ of the conditional mass lies at $|X_t-\mu t|<2\sqrt t$.

Partition $t$ as equally as possible into $b=\lfloor t/b_0\rfloor\ge2$ integers $t_j$. Each lies in $[b_0,2b_0)$. At any such central rank $i$, round the numbers $\mu t_j+(i-\mu t)/b$ to integers $i_j$ with sum $i$, using floors and ceilings. The deviation from $\mu t_j$ is at most $2\sqrt t/b+1\le\sqrt{2(t_j+1)}+1$. By (7) and supermultiplicativity $B_t(i)\ge10^b$. Since $P_t(i)\le1$, even the central ranks alone give (5).

### Consequence for height

Let $Z(H)$ be the unconditioned probability of hitting all clauses at $p$. The size-$d$ family has cardinality $2^{ad+bg}Z(H)\pi_d$. It is uniform under the conditioned product law at this size. Therefore

$$
 \sum_\xi A_t(i(\xi))
 =2^{ad+bg}Z(H)\pi_d\,w^t
 \mathbb E[B_t(X_t)/P_t(X_t)\mid Y=d].
$$

A useful sharpening of the elementary mode mass bound is
$\pi_d\ge1/\sqrt{3m+1}$.
Add an independent uniform random variable on $[-1/2,1/2]$ to $Y$. The resulting density is at most $\pi_d$. For a variable of density at most $M$ the probability outside distance $x$ from its mean is at least $(1-2Mx)_+$. Integrating against $2x\,dx$ gives variance at least $1/(12M^2)$. Apply the bound $\operatorname{Var}(Y)\le m/4$ from §1 and add $1/12$ for the independent noise. Thus (3) and (5) give

$$
 h\ge ad+bg+\log Z(H)+t\log w-\tfrac12\log(3m+1)-\delta_t,
 \qquad\delta_t=
 \begin{cases}
 \log(20/13)&t\le26,\\
 1&t>26.
 \end{cases}\tag{8}
$$

### Joint projection of pending pairs

Suppose also that $0\le b_2\le4$ isolated positive pairs are present and $g\ge1$. Put $\delta=-\log(1-p/2)$. If $3\le t\le40$, use a joint excess over the minimum $t+b_2$ on these triples and pairs. Define two sequences by convolution with binomial probability masses,
$$
 P_{t,b_2}=P_t*{\rm Bin}(b_2,p/(2-p)),\qquad
 B_{t,b_2}=B_t*{\rm Bin}(b_2,p).
$$
The first is the joint excess law under the product law conditioned on $H$, since the conditional chance of a double in a hit pair is $p/(2-p)$. It is log-concave by §1 and independent of the remaining count.

The appendices verify (6) with these two sequences for all 190 choices, taking $l=0$, $q=31/50$ and $\eta=1/31$. Use the least maximizing index for $m_0$ and the least nonnegative $\lambda$ satisfying the first inequality at every $i<m_0$. Take $h$ to be the first failure or the support endpoint plus one if none fails. A second check rounds $\lambda$ upward to a multiple of $10^{-8}$ and tests both inequalities anew. By the adjacent-rank and tail comparisons at the original total mode, the conditional expectation of the joint ratio is at least $q(1-\eta)=3/5$.

Contract the $b_2$ pairs, earning $b_2$ tests, then apply (3). These contractions preserve $g$. Fix a word outside all these triples and pairs, requiring joint excess $i$. The number of original completions is $[X^i](2+X)^{b_2}G(X)^t$. The sum of reduced weights, including the spares among the new exterior bits, is $[X^i](1+X)^{b_2}A_t(X)$. Their ratio is
$$
 w^t(2-p)^{-b_2}\,B_{t,b_2}(i)/P_{t,b_2}(i)
$$
since $(2+x)/(1+x)=2-p$. Averaging with respect to the uniform original layer, taking logs and adding the $b_2$ tests gives

$$
 h\ge ad+bg+\log Z(H)+t\log w+b_2\delta-\tfrac12\log(3m+1)-\log(5/3).\tag{8a}
$$

This holds also for $0\le t\le2$ by ordinary leaf counting alone, because $w>1$ and
$w^{-2}(1-p/2)^4=[2(1-r^3)]^2(1-p/2)^4>3/5$.

## 4. Adversary on the way to the mode

We use WP §4 with three prices $0,1,U$, and give details for the constants used here. Until counting begins, $H$ contains pairs and triples of maximum degree two. Repetitions count. Write $e=|H|$ and
$\sigma=.32,\ \ell=.035,\ \gamma=.30,\ \chi=.11$.
Use the following charge $R$.

* Count one per cycle of pair edges, including a doubled edge. For nonempty pair paths count $1/2$ per end outside any triple. An end on a triple is an arm there.
* A triple with three arms has weight $\sigma$ if they are on three distinct one-edge paths and $\ell$ otherwise. For exactly two arms forming a return, meaning the same path, use $\chi$ at length two and $\ell$ otherwise. Other individual weights vanish.
* Add $\gamma$ per neighboring pair of triples, meaning a shared label with four other positions all arms. Each triple is in at most one such pair.

In particular $R\le e$. Use $\Gamma_0=0,\ \Gamma_1=e,\ \Gamma_U=e+\alpha R$. For an action removing $\Delta d,\Delta g$ marks and zeros respectively, its cost at $u$ is

$$
 (1+u)\Delta d+(1-ku)\Delta g+\Gamma_u(H')-\Gamma_u(H).
$$

Contraction of a pending isolated pair earns and costs one at every price. Before a query there are no pending pairs. Choose one of two intervals by the rule of §6. The cost of the completed answer will be at most one at both endpoints of the chosen interval. When $g\le2$ or $d=j(H)$ use the stopping rules below instead.

### Lower interval, endpoints 0 and 1

Fix a tested label marked if it belongs to any clause. The cost is at most one since at least one clause disappears. For a wholly free query of size at least two impose a positive pair in it. For a free singleton fix it unmarked.

### Upper interval, endpoints 1 and $U$

Put $z'=u-1$ and $B=1-ku$. We have

$$
\begin{gathered}
 z'(3-\gamma)<1,\qquad z'(5/2+\sigma-2\ell)<1,\qquad
 z'(2+2\sigma)<1,\\
 B+3z'/2<1,\qquad 2B+z'(1+\ell)<1,\qquad B+z'\chi<.5.
\end{gathered}
$$

Write $\Delta R=R'-R$.

**Degree two.** Give precedence to any tested position of degree two and fix it marked. Two clauses disappear and the cost is $z'(1+\Delta R)$. In deleting two triples at most four arms turn into free ends and, if four, the old neighboring charge disappears. Thus $\Delta R\le\max(2-\gamma,3/2)$. In cutting two pairs each of at most two pieces can make a new free end and shorten an arm, costing at most $1/2+\sigma$ per piece. A disappearing piece cannot gain a neighboring charge since the position losing its arm is now unshared. Its remaining two arms could carry a return, worth at most $\chi$. A broken cycle loses its charge.

In a mixed cut the two other positions of the deleted triple expose at most one unit. The cut path contributes at most $1/2+\sigma$. With at most one other arm this gives $\Delta R\le1+\sigma$. If the path disappears its far end contributes at most $\chi$, giving $\Delta R\le1+\chi$. With two other arms and a surviving path, the deleted triple paid at least $\ell$, and any far triple newly earning $\sigma$ by shortening had also paid at least $\ell$. No return can be created at the far end since the cut end is free. A path returning to the deleted triple has no far gain. Hence in all cases $\Delta R\le3/2+\sigma-2\ell$.

**Singleton.** Answer negatively on a free position or a degree-one triple position, shrinking a triple to a pair in the latter case. A shrink costs at most one unit of $R$ by the join calculation below. At an endpoint of a pair, set it unmarked and its mate marked. The mate lies in another clause since the pair was not isolated. The disappearance of a free end offsets half of at most one additional unit exposed by cutting the second clause, giving $\Delta R\le1/2$. The cost is at most $B+3z'/2$.

**Two tested positions of degree at most one.** Within one triple require their positive pair and discard the triple. The isolated pair and at most one new free end cost at most $3z'/2$. If one tested position is in a pair, impose the queried pair. A used free end pays back $1/2$, enough for an attachment or a new endpoint. Closing a path trades two halves for one cycle, and joining paths cannot shorten a distant arm. Thus $\Delta R\le0$. With neither position in a pair and at least one free, set both unmarked, the free one first, using at most one shrink.

For tested positions in distinct triples impose their positive pair if $\Delta R\le0$. Otherwise use two negative shrinks in the following order from WP §4. Shrinking one triple makes a pair on its two remaining positions. Each new endpoint or arm needs at most $1/2$, including possible individual and neighboring gains bounded by $\max(\sigma,\chi+\gamma)$. Closing a path gains at most a cycle. Joining distinct paths can make a new return at the opposite ends, worth at most $\ell$ since its length is at least three. Shortening is impossible. In particular any single shrink gains at most one.

A positive join with $\Delta R>0$ would either complete a three-arm triple with two distinct old paths or make a new neighboring pair. An old two-arm return pays at least $\ell$ and cannot gain a short three-arm charge. For the first case shrink the triple with two distinct paths first, joining them at cost at most $\ell$. If one of a new neighboring pair was already two-armed, first shrink the tested triple with one arm and a position shared with that member. This extends an arm to give a long third arm there, worth at most $\ell$. The second shrink costs at most one in both cases.

If both tested triples would become each other's neighbors, they each had one arm and shared a position. The first shrink extends an arm through the shared position. At most a return worth $\chi$ arises there since the remaining tested label is unshared. After the other shrink any intermediate return charge disappears. The final effect joins the old arms, possibly making a cycle worth one or a new return worth at most $\ell$. Thus all these two-shrink cases have $\Delta R\le1+\ell$. Crucially the first shrink alone always has $\Delta R\le\chi$ and creates no isolated pair, since it joins or extends an existing path. The other two-negative rule starts with a free position.

**Larger queries.** Impose a positive triple on three queried labels. Arms come from old free ends, whose released halves cover all new individual and neighboring charges. No old triple gains an arm and any new sharing involves the added triple. Hence $\Delta R\le0$.

### Feasibility

Start at the empty state with nonnegative gap $d-j(H)$. Check for a zero gap before each query and contraction. A step deleting fixed marks, including fixing the mate of a tested pair endpoint, removes at most one mark and cannot raise the mode. Indeed remove all incident satisfied clauses first, then remove any labels made free by those removals, using §1 in reverse. The same comparison applies to a pair contraction. Imposing a clause, possibly after removing a clause, raises the least mode by at most one and removes no mark. A negative on a free or degree-one position cannot raise the mode by the last observation of §1. In a two-negative answer the second tested label still has degree at most one after the first shrink. Both negatives are feasible in the product law, as each affected triple retains at least two labels. Thus neither raises the mode. In particular a strictly positive gap cannot become zero after the first negative, since $d$ stays fixed. Complete the two-negative answer before checking for the next stop.

Every completed step therefore decreases the gap by at most one. Starting with a positive gap, the new exact layer exists by upward closure. Every restriction lifts to the old family and the response forces the stated answer. All started responses have $g\ge3$, so at least one unmarked position remains. After a completed action there are at most four pending isolated pairs. A deletion can expose at most one per other position on its at most two clauses. Two shrinks, a within-clause replacement or a simple addition expose at most two. Contractions cannot create any.

## 5. Hitting probability at price $U$

Let $t$ count isolated triples and $b_2$ pending isolated pairs. Put $\delta=-\log(1-p/2)<.149$. We need

$$
 \log Z(H)+\Gamma_U(H)+t\log w+\delta b_2\ge0.\tag{9}
$$

Use the decomposition of WP §5 with fresh arithmetic. Normalize hitting probability by $2^e$, leaving the factor $2^{\alpha R}$ and the indicated allowances. An isolated triple gives equality by the definition of $w$. An isolated pair uses $-\log(1-r^2)=U+\delta$. An isolated component $S$ consisting of a triple with all three labels paired to distinct free ends contributes

$$
 2[2(1-r^2)]^3[1-(r/(1+r))^3]\,2^{\alpha(3/2+\sigma)}>1
$$

since three hit pairs must avoid the all-outer orientation.

Remove these components and ignore remaining neighboring-triple charges. A label common to two triples can be split into independent copies to obtain a lower bound. Conditional on all other bits the difference of the joint hit probability and that after splitting is $pr$ times the product of the two nonnegative indicator increments. No other clause uses that bit.

Form a graph on the triples, joining them at each shared position. A triple without arms is bare, and each bare triple still present has a neighbor. Keep a minimal set of edges covering the bare triples and split all other shared positions. Each retained edge has a bare endpoint incident to no other retained edge, or that edge could be deleted. Hence the nontrivial components are stars with bare leaves, choosing a bare leaf arbitrarily on a single edge if necessary. Splitting preserves the paths and individual triple weights. Refer to the centers and all other nonleaf triples as main triples. Their position sets are disjoint.

Impose the path conditions first and the bare leaves next. Each leaf supplies a factor $2(1-r^3)$ and leaves its shared position unmarked with probability $n_1(p)=r(1-r^2)/(1-r^3)$. Its other two labels are private. Order the main triples last, putting first those with two pendant one-edge paths and one three-edge path. Call these triples early. Break ties arbitrarily.

### Path values and allocation

For a path of $i$ edges let $V_i$ be its hit probability times $2^i$. Conditioning on the first bit, a zero forces the next bit to one. Thus

$$
 V_0=1,\qquad V_1=2(1-r^2),\qquad V_i=2pV_{i-1}+4prV_{i-2}\quad(i\ge2).
$$

The coefficients sum to more than one and $V_4>V_5$. Consequently $V_i\ge V_5$ for $i\ge4$. The first five values give $V_i>4p=2^{-\alpha}$ for all $i\ge2$. A path with no incident triple has two free ends, together worth one unit of $R$, and is therefore paid for. Splitting a cycle at one position gives the same length of path as a lower bound and the cycle has the same charge, including a doubled edge.

At each main position outside a return allocate the factor $f$ below. The last column bounds the probability of zero when imposing the main triple, conditional on earlier positions in that triple being zero. A bridge joins two distinct main triples. The words earlier and later refer to the main order. A pendant path has a free far end and its attached position uses the earlier role where relevant.

| Code | Position | $10^6 f$ | $10^6 q'$ |
|---|---|---:|---:|
| 0 | No path or retained leaf here | 1000000 | 806420 |
| N | Shared with retained bare leaf | 951148 | 592956 |
| P | Pendant edge | 794783 | 446419 |
| B | Earlier end, one-edge bridge | 812999 | 446419 |
| E | Later end, one-edge bridge | 860238 | 629036 |
| 2 | Two-edge path | 946148 | 697531 |
| 3 | Earlier end, length three, current triple not early | 879999 | 557529 |
| 4 | Later end opposite 3 | 890104 | 620728 |
| I | Earlier end, length three, current triple early | 883658 | 557529 |
| J | Later end opposite I | 886419 | 571418 |
| 5 | Path length at least four | 907157 | 648291 |

The N factor is at most $2(1-r^3)$. For a bridge, multiply the assigned factors on BE, 22, 34, IJ and 55, and compare with $V_1,V_2,V_3,V_3,V_5$ respectively. Each product fits. When the far end is free the available amount is $V_i2^{\alpha/2}$, checked by $4p f^2\le V_i^2$.

To justify the last column, fix a feasible prefix of zeros in the current triple. For the path under consideration first remove it and any already imposed far triple. The far triple's other two positions lie outside this path and differ from the specified zeros, even with parallel bridges. Under the remaining conditions after substituting the zeros the event is increasing in the other bits. Forcing the two other far positions to zero therefore cannot make that event likelier. The conditional probability $h$ of a hit on them is at least $1-r^2$. Restoring the far triple puts its far-end zero probability at $rh/(p+rh)$, between $n_1(p)$ and $r$. If the far triple is still untested or absent, start at $r$. In code J its two other paths are independent pendant edges and $h=1-(r/(1+r))^2$ exactly.

Growing the path by one edge maps a zero probability $x$ to $D(x)=r(1-x)/(1-rx)$ at the new end. This is decreasing. Iterate on the two bounds for the far end, or the single value when known. The fourth iterates lie in $[.59,.648291]$, an invariant interval by inspection at the two endpoints. This proves the stated estimates using the arithmetic checks below. An infeasible zero prefix makes the whole miss impossible.

### Products at main triples

If a main triple has no return, its factor after all allocations is bounded below by
$2G f_i f_j f_k(1-q'_i q'_j q'_k)$.
Use $G=1$ in the presence of 0 or N, $G=1.071333<2^{\alpha\sigma}$ when all three entries are in PBE, and $G=1.007767<2^{\alpha\ell}$ otherwise. The 000 row cannot occur since a bare main triple has a retained leaf, and PPP is an $S$ already removed. With two P entries a length-three remaining path must have code I or J by the order. Excluding PP3 and PP4 as well leaves 282 multisets, all giving factors strictly above one.

A return of length $i$ has its endpoints on one triple. Before imposing that triple the path is independent of the third position. For both endpoints to vanish, the inner neighbors must be marked, with coincident neighbors at length two. The conditional probabilities are therefore

$$
 b_1=0,\qquad b_2'=4r^2p/V_2,\qquad b_3=8r^2p^2/V_3,\qquad
 b_i=16r^2p^2V_{i-4}/V_i\quad(i\ge4),
$$

where the prime distinguishes the length-two probability from the pending count. For $i\ge4$ the probability is below $.46$, directly at four and five and then by the positive recurrence applied to both numerator and denominator. Check $2G V_i f_j(1-b_i q'_j)$, using $b_2'$ at two, and using $V_5,.46$ at lengths at least four. Use $G=1.025906<2^{\alpha\chi}$ at length two if the third position has code 0 or N and $G=1.007767$ otherwise. All 44 checks exceed one. Every path, leaf and individual weight has been used at most once. This proves (9).

## 6. A three-price potential and transfer

Write $X=d-kg$, let $c_1=.525$ and put

$$
 \mathcal V=\min\{m,\ m+X-e-c_1,\ ad+bg-\Gamma_U\}.
$$

These are the prices $0,1,U$ of §4 with a fixed intercept at 1. A pending-pair contraction drops each term by one. To choose a response, note that the last term minus the middle term is $\alpha(X-R)+c_1$.

* If $X-e>c_1-1$, use the lower interval. Each allowed lower response satisfies $X'-e'\ge X-e-1$, by inspection of a mark deletion, positive pair addition or free negative. Since $R'\le e'$, the last term at the child exceeds the middle one by at least $\alpha(c_1-2)+c_1>0$. Thus the child has a minimizing price in the chosen interval.
* If $X-e\le c_1-1$, use the upper interval. If the child minimum occurs at 1 or $U$, the response bounds apply. If it occurs at zero, the parent has $\mathcal V\le m-1$ while the child has at least $m-2$, since the action removes at most two positions.

When the child minimizes at an endpoint of the chosen interval, evaluating the parent at that price bounds the drop by the cost since the intercept cancels. This proves that the drop is at most one per completed response.

### Starting bound

Begin empty on $m_0=d+g$ labels with nonnegative mode gap. Before a query or contraction check the exact mode, then stop also if $g\le2$. Otherwise contract an isolated pair or choose a splitting query of an optimal pruned tree. Distinct candidates exist by extending a mode-sized hitting set to the current $d>j(H)$ with $g\ge1$. A completed answer earns at least one unit against optimal remaining height because all restricted inputs agree on the answer. Every paid step decreases optimal remaining height.

At a mode stop with $t\le40$ isolated triples, (8a) and (9) lose at most
$\tfrac12\log(3m_0+1)+\log(5/3)$
relative to $\mathcal V$. For $t>40$, (8) and (9) lose at most $\tfrac12\log(3m_0+1)+1.596$ since there are at most four pending pairs and $4\cdot.149=.596$. As $3t\le m_0$, use $L_0(m_0)=\log(5/3)$ for $m_0<123$, and $L_0(m_0)=1.596$ otherwise.

At $g=1$ all clauses are automatic, so identifying the unique zero takes $m-1$ tests. At $g=2$ at least $m-3$ tests are necessary. Indeed for $m\ge4$ the possible zero pairs are all pairs except those forbidden by pair clauses. There are at most $m$ forbidden pairs, leaving at least $\binom m2-m\ge m-2$ possibilities. Queries of size at least three always hit. A pair query on a hit eliminates at most one possibility. Answer hits until $m-3$ tests have been used or a singleton is tested. At the first singleton, after $j\le m-4$ queries, answer zero. There are at least $m-3-j$ partners since at most two forbidden pairs contain that singleton. Finding the partner takes at least the number of candidates minus one tests, each informative test being equivalent to a singleton. The total is at least $j+1+m-3-j-1=m-3$. For $m\le3$ the bound is immediate. Thus both stops lose at most three against $\mathcal V\le m$. This fits the preceding allowance for $m_0\ge9$ since $\tfrac12\log28+.73>3$ and $\log(5/3)>.73$.

At the empty start $\mathcal V\ge\min\{m_0,ad+bg\}-.525$ by linearity before subtracting the intercept. Thus for nonnegative starting gap and $m_0\ge9$,

$$
 M(d,m_0)\ge\min\{m_0,ad+bg\}
   -\tfrac12\log(3m_0+1)-.525-L_0(m_0).\tag{10}
$$

### Fixed number of zeros

For fixed $g$ put $d_0=\lfloor kg\rfloor$. The relevant identities are

$$
 ad+bg-(2d+\beta g)=\alpha(d-kg),\qquad
 2d+\beta g-(d+g)=d-kg.
$$

We need $M(d_0,d_0+g)\ge2d_0+\beta g-E(g)$. For $g\le5$ the appendices check this by $\log\binom{d_0+g}{d_0}$. For $g\ge6$, the binomial mode at the empty start is at most $(d_0+g+1)p$ and the initial gap is at least $(1/2-3p/2)g-1-p>0$. The starting size is at least 9 and at most $(1+k)g$. Here use the initial potential directly. Its three terms are $m_0,2d_0+\beta g-.525,ad_0+bg$. Each is at least $2d_0+\beta g-.525$ since $\alpha<.525$. This avoids adding a rounding loss to the intercept loss. If $g\le79$ the starting size is less than $123$, so $t\le40$ throughout. The allowance fits $E(g)$ in both ranges by
$.525+\log(5/3)<1.263$ and $.525+.596+1<2.122$.

For $d\ge d_0$ induction on $d+g$ gives $M(d,d+g)\ge\min\{d+g-1,2d+\beta g-E(g)\}$. The unique-zero value handles $g=1$. Above the base with $g\ge2$, answer a singleton negatively. The floor cannot increase, the cap drops by one and the linear expression less $E$ drops by at most $\beta<1$ because $E$ is nondecreasing. For any larger query require a pair within it positive and contract it. This earns two tests, leaving $d-1$ marks at the same $g$, still at or above the base. The cap drops by one and the linear expression by two. This proves the induction.

If $d<d_0$ and $g\le2d$, then $g>5$ since $k<.507$. The initial gap is positive by $d\ge g/2$, and the starting size is between 9 and $(1+k)g$. Use (10) directly. Here $ad+bg$ is smaller than both other forms. This proves (1).

### Thresholds

For $g\le2d$ it suffices that
$d-kg>E(g)-2$.
In the range used here $E(g)>2$. By the identities above both linear terms then exceed $d+g-2+E(g)$, and integrality gives the lower bound $d+g-1$. Individual tests give the matching upper bound.

For $y=c-1$ at a tabulated $D$ (initially using $38$ at $c=2.75$ and $51$ at $c=2.80$) the appendices check
$2D(1-ky)>.244+\log(3(1+k)yD+1)>2$.
The gap increases for $d\ge D$ by differentiation since $2\ln2>1$. For $25\le d\le37$ at $c=2.75$ use $g=\lfloor7d/4\rfloor$ in the sufficient condition directly, with $c(g)=1.263$. Monotonicity in $g$ covers all smaller counts.

## 7. A sharper mode estimate for small populations

We will improve §6 at $g\le96$ using the shape of the rank polynomial. Throughout this section every clause has size two or three and each label has degree at most two. Write $\pi_*$ for the largest atom of the conditioned count $Y$.

### A sector free of roots

For context see the half-edge and Asano contraction methods in [Bencs, Csikvári and Regts, 22 October 2021, §3.3](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p14/pdf/). We include the argument for the precise sector needed here. The rank polynomial $\sum_i N_i z^i$, where $N_i$ counts the hitting sets of size $i$, has no nonzero root with $|\arg z|<2\pi/3$.

Regard each clause as a vertex, with each position at that vertex a half-edge. Each label is one edge, adding optional degree-one vertices to supply any missing ends. Mandatory vertices must have a chosen incident edge. Parallel edges are harmless. Fix $|\theta|<\pi/3$. For uncontracted edges give the two ends separate variables $z_i\ne0$ with $\Re(e^{-i\theta}z_i)\ge0$. For already contracted edges require both ends chosen or both omitted, with weight $\rho e^{2i\theta}$ in the chosen case, $\rho>0$ arbitrary per edge. The sum of weights over all allowed choices is nonzero for every partial contraction, also allowing any mandatory vertices to become optional.

Before any contraction the factors are $\prod_i(1+z_i)$ at optional vertices and $\prod_i(1+z_i)-1$ at mandatory vertices. To see the latter cannot vanish write $1+z_i=R_i e^{i\phi_i}$. Then $|\phi_i-\theta|<\pi/2$ and $R_i\cos(\phi_i-\theta)\ge\cos\theta>0$. If the product were one, $\sum\phi_i$ would be $0$ or $\pm2\pi$, the latter only at degree three. By convexity of $-\ln\cos$,
$$
 \frac1k\sum_{i=1}^k\ln R_i\ge\ln\cos\theta-\ln\cos(\overline\phi-\theta).
$$
For $\overline\phi=\pm2\pi/3$ the right side is positive. For $\overline\phi=0$ equality requires all $\phi_i=0$ and $R_i=1$, contradicting $z_i\ne0$.

Induct on the number of contractions. Set the next edge's two variables equal to $e^{i\theta}w$, giving a quadratic $A+Bw+Ce^{2i\theta}w^2$. Its leading coefficient is nonzero because $C$ counts the same partial model after deleting that edge and relaxing both endpoints, to which the induction hypothesis applies. Each nonzero root has strictly negative real part by the hypothesis on uncontracted ends, including their boundary. The product of two such roots cannot be negative real. If either root is zero their product is zero. Consequently $A+Ce^{2i\theta}\rho$ cannot vanish at $\rho>0$. This is precisely the contraction. Contracting all edges with common weight gives the claim.

The probability generating polynomial of $Y$ is a positive rescaling and normalization of the rank polynomial. By real factorization, $Y$ has the distribution of a sum of independent variables on $\{0,1,2\}$. For each, with probabilities $a_0,a_1,a_2$, one has $a_1^2\ge a_0 a_2$. Indeed nonpositive real roots give Bernoulli or constant terms, and a conjugate pair gives a quadratic with nonnegative coefficients satisfying this inequality by the sector bound. Normalize each factor at one.

### Elementary Fourier estimates

Add one independent Bernoulli variable to make the mean an integer. The largest atom cannot increase and the variance rises by at most $1/4$. Write $V$ for this new variance. For $V\le5$, the density argument in §3 gives $\pi_*>1/8$. For $5\le V\le36.25$ the following finite integral bounds will be useful.

For one summand $X$ let $y=\mathbb EX$, $Z=X-y$, $v=\mathbb EZ^2\le2/3$, and let $\psi(u)=\mathbb E e^{iuZ}$. Indeed $v=a_1(1-a_1)+4a_0a_2\le\min(a_1+3a_1^2,1-a_1)\le2/3$. By reflection take $y\le1$. We have $\mathbb E(Z_-)^3\le v$ and $\mathbb E(Z_+)^3\le23v/20$. Indeed, with $h=a_2$ we have $h\le y^2/(1+3y/2)$ since $a_1^2\ge a_0a_2$ gives $h(1+3y-3h)\le y^2$ and $h\le y/2$. Also
$$
 v=y(1-y)+2h,\qquad
 \mathbb E(Z_+)^3=y(1-y)^3+h(6-6y+y^3).
$$
Subtract the latter from $23v/20$. It suffices by linearity to use $h=0$ and $h=y^2/(1+3y/2)$. The first case is immediate. In the second the difference times $40(1+3y/2)$ is
$y(2-y)(3-31y+100y^2-20y^3)\ge0$. For $y\le1/2$ the final factor is at least $3-31y+90y^2>0$. For $y\ge1/2$ use $3-31y+80y^2>0$. Thus, for $u\ge0$,
$$
 \Re\psi(u)\ge1-vu^2/2,\qquad |\Im\psi(u)|\le 23vu^3/120.
$$
For the imaginary part subtract the linear term and use $0\le w-\sin w\le w^3/6$ on each half separately.

For the tail put $s=\sin^2(u/2)$ and $b'=a_0a_2$. Direct multiplication gives
$$
 |\psi(u)|^2=1-4vs+16b's^2,\qquad
 v=a_1(a_0+a_2)+4b'\ge6b'.
$$
Consequently the centered characteristic function $\Phi$ of the whole sum satisfies $|\Phi(u)|\le\exp[-2Vs(1-2s/3)]$.

Let $(B-1)/4\le V\le B/4=W$ with integer $21\le B\le145$, and let $n_0=\lfloor3W/2\rfloor$. For $0\le u\le1$ put
$$
 z=\frac{23Wu^3}{120(1-u^2/3)},\qquad C(z)=1-z^2/2+z^4/24-z^6/720 .
$$
When $z\le1.55$ the sum of absolute arguments is at most $z$, by the real and imaginary bounds. We have $\cos z\ge C(z)>0$ on this interval. The product of the real-part lower bounds is at least $(1-Wu^2/(2n_0))^{n_0}$. Indeed $\ln(1-xu^2/2)$ is concave for $0\le x\le W/n_0$, which contains all individual variances. Compare it to the chord from zero and use $\sum v=V\le W$. Thus
$$
 \Re\Phi(u)\ge (1-Wu^2/(2n_0))^{n_0} C(z).
$$

The atom at the integer mean is $\pi^{-1}\int_0^\pi \Re\Phi(u)\,du$. This follows by integrating each term of the finite sum. In Appendices A and C use mesh $1/H$, respectively $H=1024,1200$. Sum the last lower bound at consecutive right endpoints through $u=1$ or until $z>1.55$, whichever comes first, excluding any failing endpoint. The bound decreases throughout. For the remaining mesh intervals, through the first grid point at or beyond $22/7$, subtract an upper bound on the absolute value. At the left endpoint $w$ bound $s(w)$ below by $s_0$ obtained from $(1-\cos w)/2$ through degree eight in A and degree twelve in C. For $w\le u\le\pi$ the increasing $s(u)$ and the concavity of $s(1-2s/3)$ give the tail bound
$$
 \exp\left[-\tfrac{B-1}{2}\min\{s_0(1-2s_0/3),1/3\}\right].
$$
Any excess mesh interval beyond $\pi$ just subtracts more. Appendix A uses the reciprocal of the degree-16 positive exponential series for this upper bound. Appendix C divides the exponent by 64, uses the reciprocal of the degree-four positive series and squares upward six times. Fixed-point rounding is downward on the positive exponent magnitude and on the positive series, upward on the reciprocal. Divide the resulting positive sum by $H$ and multiply by $7/22$. This proves the lower bound for $\pi_*$ in each variance interval. All cells give more than $.064$. We keep the stronger computed rational lower bounds individually.

### Recovering the pending-pair cost

Let $m_0$ be the starting size. At a mode stop with $t$ isolated triples and $b_2$ pending pairs use (9) and write
$$
 h\ge ad+bg-\Gamma_U+\log(\pi_* Q).
$$
Here $Q$ can be any certified lower bound for the conditional expectation of the joint ratio in §3. Ordinary counting always supplies the alternative $Q_0=[2(1-r^3)]^t(1-p/2)^{b_2}$. The two arithmetic checks of the joint calculation in §3 also pass through $t=48$, making 230 choices with $3\le t\le48$. Thus for $m_0\le144$ we have $Q\ge.6$ and $V\le36.25$, giving $\pi_*Q>.038$.

For $m_0\le87$ make three refinements.

1. Isolated triples and pairs contribute independent counts with variances below $.21$ and $.10$ per block respectively, the latter from $p/(2-p)$. By §1 on the rest,
$$
 4V\le m+1-2.16t-1.6 b_2.
$$
For $3\le t\le29$, also try (6) with each $q=q_0/1000$ for $q_0$ in $\{710,700,690,680,670,661,650,641,640,630\}$, taking $\eta=1/q_0$. Use $l=0$, the least maximizing rank and the same slope prescription as for (8a). Every passing pair of inequalities certifies the value $(q_0-1)/1000$. Unsuccessful choices are discarded.

2. In the next six cases abbreviate the two joint sequences by $P_i,B_i$. Write $\rho$ for the conditional probability of joint excess zero given the total mode.

| $(t,b_2)$ | $u$ | target $Q$ |
|---|---:|---:|
| $(0,4)$ | .92 | .70 |
| $(1,4)$ | .78 | .70 |
| $(2,3)$ | .80 | .71 |
| $(2,4)$ | .65 | .70 |
| $(3,3)$ | .70 | .69 |
| $(3,4)$ | .56 | .672 |

At $\rho\le u$, set $J=2t+b_2$ and $f=\min_{1\le i<J} B_i/P_i$. The appendices check $f\ge B_0/P_0$ and
$$
 u B_0/P_0+(1-u-P_J/P_0)f\ge Q.
$$
By the upper tail comparison in §3, the conditional probability of rank $J$ is at most $P_J/P_0$. Thus the target is valid. If $\rho>u$, take $(l,h]=(u,1]$, splitting at $.65$ in the final row, and consider the subinterval $l<\rho\le h$ containing $\rho$. Let $F_i$ be the exterior count law, with $i_0$ the count at excess zero and total mode. Since $\rho=P_0 F_{i_0}/\pi_*$, comparison to the current and next total counts gives
$$
 \frac{F_{i_0-1}}{F_{i_0}}\le L=(1/l-1)P_0/P_1,\qquad
 \frac{F_{i_0+1}}{F_{i_0}}\le R=1/l-P_1/P_0.
$$
Both bounds are in $[0,1)$. Log-concavity makes both exterior tails at most geometric, so
$$
 \pi_*Q_0\ge\frac{P_0 Q_0}{h[1+L/(1-L)+R/(1-R)]}>.0674.
$$
All these numerical comparisons are verified over rationals.

3. When $b_2\ge3$, the last query, before any intervening contractions, must have deleted a degree-two mark. Indeed a single clause deletion, a pair-end negative with forced mate, or a replacement or shrink can leave at most two pending pairs. Two deleted pairs expose at most two others. Two deleted triples cost at most $2.70\alpha$ at price $U$ by §4. In a mixed cut exposing at least three isolated pairs the two other positions of the deleted triple must each expose one. The deleted pair must expose the third by cutting a two-edge path with a free far end. Thus at most three new free ends are created and no far triple can gain, giving $\Delta R\le3/2$. Its cost is at most $2.50\alpha$. These estimates hold even when the lower interval was selected. For this last query evaluate the parent at $U$, which bounds its minimum from above, and use price $U$ alone through the intervening contractions until counting. This saves at least $1-2.70\alpha>\log(1.029)$ against the usual one-unit cost, and $m\le m_0-1$.

For each $m_0$ in $\{73,87\}$ the checks loop over $3t+2b_2\le m_0$, $0\le b_2\le4$, replacing $m$ by $m_0-\mathbf1_{\{b_2\ge3\}}$ in the variance limit. Take the smallest mode estimate over eligible variance cells, including $1/8$ for $V\le5$. Multiply by the best certified $Q$ used and by $1.029$ when $b_2\ge3$. The products exceed $.0674$ and $.057$ respectively, with the separate $.0674$ case above already sufficient. The bounds hold for all smaller starting sizes as well.

### Parity of the zero count

For $1\le g\le96$ let $f_g=kg-\lfloor kg\rfloor$. Use the potential of §6 with $.525$ in its middle term replaced by
$$
 C_g=\begin{cases}
 \alpha(1+f_g)&g\le67,\ g\text{ even},\\
 \max(\alpha f_g,1-f_g)&g\le67,\ g\text{ odd},\\
 .525&g>67.
 \end{cases}
$$
We have $.25<C_g\le.525$. Also $C_{g-2}-C_g\le 2k-1$ for $g\ge3$. Indeed through $g=67$ the fractional part rises by $2k-1$ on each parity subsequence, without wrapping since $1/2<k<.507$. The even price rises, and the odd price falls by at most that amount. The transition to the constant poses no increase when moving backward.

Again take the lower interval if $X-e>C_g-1$ and the upper interval otherwise. In the upper case the child price zero comparison is unchanged. At price one a one-zero response costs at most $1-k$ before the intercept change, and a two-zero response costs at most $2(1-k)$. This leaves the required margins $k$ and $2k-1$ respectively. At $U$ there is no change.

In the lower case consider first a response preserving $g$. If $g>67$ use §6. Otherwise $X-e$ is an integer minus $f_g$. At even $g$ we must have $X-e\ge-f_g$, and at odd $g$ we must have $X-e\ge1-f_g$ because $C_g\ge1-f_g$. As $X'-e'\ge X-e-1$, the definition of $C_g$ gives $\alpha(X'-R')+C_g\ge0$. Thus the last child price is at least the middle one. For a free singleton negative, $X'-e'=X-e+k>0$. Indeed above 67 use $k>.5$ and $.525-1>-.5$, and at even $g\le67$ we have $f_g<.5$. For odd $g\le67$ the lower case already gives $X-e\ge1-f_g$. Thus the minimizing price is again available, and the cost at one still fits since $C_{g-1}-C_g<k$. Contractions preserve $g$. This reestablishes the drop bound of §6.

Set
$$
 Q_g=\begin{cases}
 .0674&1\le g\le49,\\
 .057&50\le g\le58,\\
 .038&59\le g\le96 .
 \end{cases}
$$
For $d\ge\lfloor kg\rfloor$, $1\le g\le96$, the resulting inequality is
$$
 M(d,d+g)\ge\min\{d+g-1,\ 2d+\beta g-C_g+\log Q_g\}.\tag{11}
$$
At the base $d=\lfloor kg\rfloor$, the initial sizes in these three ranges are at most $73,87,144$ respectively. The initial three prices are at least $2d+\beta g-C_g$ since $C_g\ge\alpha f_g$. The mode stop therefore gives the bound from the preceding calculations, with the price-$U$ saving when applicable. The small-$g$ stop costs at most three and $-\log Q_g>3$. For starting $g\le5$ ordinary counting suffices already at the base (the right-hand linear term here is smaller than the one checked in §6). For the induction a larger query gives the same contracted pair step as before, and on a singleton negative the error at $g-1$ exceeds the one at $g$ by at most $C_{g-1}-C_g<k$, since $Q_g$ is nonincreasing. This proves (11).

For $d=21$ take $g=\lfloor(38d-1)/21\rfloor$. For $22\le d\le53$ take $g=\lfloor29d/16\rfloor$. Both checks give $d-kg+2-C_g+\log Q_g>0$. The left side decreases in $g$ by the same price comparison, so all smaller positive $g$ are covered. For $54\le d\le75$ the checks use the second floor directly in the sufficient condition of §6, with the larger error constant $2.122$. By integrality, together with the $d\ge76$ threshold at $2.85$ in §6, we have $M(21,58)=57$ and $M(d,n)=n-1$ for $d\ge22$ with $d<n$ and $16n\le45d$.

## 8. Exact small counts

Two programs verify all 370 pairs $1\le d\le20,\ d<n,\ 5n\le14d$. They are a separate search and replay, independent of the rank and Fourier estimates.

Fill lower bounds $L(n,d)$ by increasing $n$, starting with the ceiling of $\log\binom nd$ and $L(n,n-1)=n-1$. For $0<d<n-1$, write $x=L(n-1,d)$ and $y=L(n-1,d-1)$. A fixed zero gives $x$. A singleton first test costs at least $1+\max(x,y)$. On any larger first test require a chosen pair within it positive and use the isolated-pair contraction. This costs at least $2+y$. Hence also use
$$
 \max\{x,\ 1+\min(\max(x,y),1+y)\}.
$$

A search can raise the bound $h$ by ruling out height $h$ for the ordinary population. Intermediate families require every active pool of a list $E$ to be positive. For more than one candidate every pruned tree has a splitting test. Within each cell of identical incidence in $E$, labels can be freely permuted. One prefix of each cardinality in each cell thus exhausts query orbits. Isolated pools of equal size can be exchanged, so order their selected cardinalities. If $V$ of $U$ candidates avoid the query, both $V$ and $U-V$ must fit in $2^{h-1}$ leaves. On a miss delete all queried labels. On a hit append the query as a positive pool. Along nested prefixes the hit family grows. Once a hit is impossible at the remaining budget, all larger queries containing it are covered. If the miss is empty, every larger query is constant. Queries with $V=U$ also cannot split. Failure to rule out every possible split leaves the bound unchanged.

At any nonempty family, elementary restrictions also give lower bounds. One can fix a label marked and remove every pool containing it, if the residual family is nonempty. A singleton positive pool forces a mark, and an isolated positive pair contracts by §1. For a larger isolated pool we may also restrict a chosen pair inside it to be positive and then contract the pair. Its spare label and the other pool members become free. For $j$ disjoint pools of size at least two, with $j\le d<n$, choose one pair in each and impose all those positive pairs. They imply the old requirements. Contractions give $j+L(n-j,d-j)$. These rules can be combined, for instance by fixing a mark shared by several pools and applying the disjoint rule on the remaining pools. When all pools contain a common pair, requiring that pair positive suffices. Ordinary table calls use proved bounds on smaller populations.

### An overlap bound

Here is the additional restriction used in Appendix D. Compare the pair technique in [PR 277](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/277), [PR 365](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/365) and §1.

Assume $d<n$. Consider a block of $m\ge2$ labels required to contain at least $m-1$ marks, with all other positive requirements outside the block. Remove one label from the block as marked, reducing $d$ by one and leaving at most one zero among the $m-1$ remaining. If the reduction is feasible, the old height is at least one plus the new height.

Indeed simulate an optimal tree of height $h$ on a reduced input. Before the first query touching the block the choice of insertion position makes no difference. At that query insert the extra mark at a tested position and fix a bijection between the other positions and the reduced block. Answer positively without a test. All later answers and the output are simulated with that choice. An untouched leaf at depth below $h$ has already saved one test. The old problem cannot have height zero, since a zero in the block may move within it, and if the block is full a mark can move to an outside zero while preserving all requirements.

If even the final query at depth $h$ would avoid the block, and all earlier queries avoid it, stop at its parent. All reduced inputs there must have the block full. Otherwise two different lifts differing only inside the block would give identical complete transcripts. Any outside zero not covered by a previous negative query could now exchange with a reduced block mark. This would preserve the exterior positive requirements and all previous answers, contradicting fullness. Thus precisely the union of previous negative queries gives the zeros and the reduced word is determined. This proves the saving in all cases.

For $j$ positive pools of size at least two, choose a pair from each and form the multigraph of chosen edges on all $n$ labels. Let $s=n-\#\text{components}$. If $s\le d$, require at most one zero per component. This ensures every selected pair is positive. The restriction is feasible by marking all but one per component and distributing any remaining marks. Repeating the block argument yields the lower bound $s+M(d-s,n-s)$. This expression is nonincreasing in $s$ since $M(b,a)\ge1+M(b-1,a-1)$ for $1\le b<a$ by fixing a member of the first nonempty query marked.

We may therefore use $j+L(n-j,d-j)$ for $j\le d$. If the incidence graph between pools and labels has a cycle, choose the two neighboring cycle labels in each cycle pool. The selected multigraph then has a cycle, possibly a doubled edge, so $s\le j-1$. This gives $j-1+L(n-j+1,d-j+1)$ for $j\le d+1$. One implementation detects a cycle by adding each pool to the previous incidence components and checking for two contacts with the same component. The other traverses the bipartite graph directly.

### Search and replay

The search also uses an upper bound on the miss count for a query of a given size. When enough free labels exist, a query entirely of free labels maximizes that count. To replace a queried active label by an unqueried free one, exchange the two bits of any avoiding word. The new word avoids the modified query and preserves every pool, as the old active bit was zero. This is an injection. Hence once a query on free labels exceeds hit capacity, every larger query is covered as well.


The first program in Appendix D uses bit masks, removes duplicate and redundant superset pools, and counts by inclusion and exclusion over unions of missed pools. Sorting pools into classes by size and intersections accelerates matching. Where convenient it permutes within ties. Proofs are reused only for identical families up to relabelling. Choosing one ordering in a large tie can miss a cache hit without affecting validity. Each state is determined up to relabelling by its height budget, mark count and complete table of incidence multiplicities including unused labels. A repeated ordered pair of child states needs only one proof. The search starts with up to four levels of splitting, with extra depths for these anchors.

| $(d,n)$ | Lower bound | Split depth |
|---|---:|---:|
| $(6,24)$ | 19 | 10 |
| $(9,32)$ | 27 | 9 |
| $(10,36)$ | 30 | 5 |
| $(11,36)$ | 32 | 10 |
| $(11,39)$ | 33 | 7 |
| $(12,39)$ | 35 | 12 |
| $(12,42)$ | 36 | 11 |
| $(12,43)$ | 36 | 6 |
| $(13,46)$ | 39 | 8 |
| $(14,46)$ | 41 | 11 |
| $(15,49)$ | 44 | 12 |
| $(17,53)$ | 49 | 13 |

The second program receives only ordered lists of state hints for successful increases. It reconstructs all necessary query coverage and branch obstructions, accepting only proved children. It stores multiplicities by incidence vector and counts by the subset zeta transform followed by inclusion and exclusion. A hit update concatenates multiplicities outside and inside the query. A fixed mark merges incidence cells after removing covered pools. An independent order on tied pools uses the occurrence profiles of these cells. Both programs check $M(9,25)=24$ and, as a negative control, check that the computed lower bound at $(9,27)$ is $25$, below $n-1$, which has a known shorter strategy.

An additional search then uses the same rules to exclude height 39 for $(14,43)$ at split depth 11. It starts from the verified table and the states retained through $n=43$. The vector replay checks the new states before using the conclusion. With $L(43,14)\ge40$, $L(43,15)\ge41$ and $L(44,16)\ge43$, two applications of the displayed recurrence give $L(44,15)\ge42$ and $L(45,16)\ge44$, so $M(16,45)=44$. This is the only equality case $16n=45d$ with $1\le d\le20$.

Thus §8 covers $d\le20$. In this range $16n<45d$ implies $5n\le14d$. Indeed $5n-14d<d/16$, and for $17\le d\le20$ this integer cannot equal one since it is congruent to $d$ modulo five. For $d=21$ we have covered $n\le58$. For every $d\ge22$ the result follows from §7. Together these prove the all-count corollary.

## 9. Arithmetic and replay

The appendices provide all arithmetic checks. Save each fenced block with its indicated filename. Run the Python files individually with Python 3.12, assertions enabled. Only independent.py requires NumPy. Run Appendix D as one file, with the state search preceding the vector replay. A single thread suffices throughout. Compile rank.cpp with g++ -std=c++17 -O3 rank.cpp -o rank and run ./rank. No network, precomputed table or random input is needed.

Appendix A checks the release polynomials and joint projection over rationals. It enumerates short path words weighted by their exact product probabilities and checks all product rows and price inequalities. Binary logarithms use repeated integer squaring with outward rounding at 200 fractional bits, requiring an unambiguous decision for all 80 extracted bits. Appendix C independently uses direct release-word enumeration, the path recurrence and rational intervals, reducing logarithms to $1\le x\le2$ and using
$$
 \ln x=2\sum_{j=1,3,\ldots,139}v^j/j+\epsilon,\quad
 v=(x-1)/(x+1),\qquad 0\le\epsilon\le 2v^{141}/(141(1-v^2)).
$$

Appendix B checks (6) and (7) by integer recurrences through $t=47999$. For $P_t$ the probability kernel is $(3r^2,3pr,p^2)/(3r^2+3pr+p^2)$. Starting from unit mass, take floors at scale $2^{48}$. Since the kernel sums to one the true scaled coefficient lies between the computed integer and that integer plus $t$ on $0,\ldots,2t$. Outside the support both bounds are zero. Only zero entries are trimmed from the probability row. For $B_t$ the two kernels in (2) use the factors $4p^{i+1}r^{2-i}/(1+z)$ for $i=0,1,2$ since $1/(wG(x))=2pr^2$. Discard the top coefficient, truncate far tails, take floors and cap entries at $2^{62}$ scaled units. These operations give lower bounds by positivity. Intermediate products use signed 128-bit integers. In the largest kernel calculation the cap is multiplied by $4\cdot2000^3$ and weights summing to less than $10^5$. All operations, including the slope and tail checks after bounding the slope by $1000$, fit within $2^{120}$.

For (6) the lower capacity bound is compared to $q$ times $(1+\lambda)$ times the upper probability bound minus $q\lambda$ times the next lower bound. The tail check uses upper bounds on the tails and a lower bound at the reference rank. Any reference rank passing these comparisons suffices. Appendix B chooses a slope on the $10^{-5}$ grid. Appendix C implements the same inequalities using separately scaled integers, units $2^{39}$ for probabilities and $2^{35}$ for capacities, cap $128$ in unscaled units, kernels for capacities rounded down to multiples of $2^{-20}$, and a $10^{-3}$ slope grid. Its signed 64-bit bounds are checked in the code. Both central-band tests use an enlarged integer interval containing all required ranks. Appendix D uses arbitrary-precision integers for §8. The two §7 integral calculations and the additional rational comparisons are included at the ends of A and C. Neither uses floating-point comparisons for the proof. Both loop over the inclusive $16n\le45d$ upper endpoints for $22\le d\le75$. For the extra endpoints $d=32,48,64$ Appendix D also prints lower margins scaled by $10^6$, using direct binary logarithm bounds from 60 squarings at scale $2^{180}$ and the enclosures for $k$ and $\alpha$ verified in A and C.

The two implementations provide local arithmetic replication for the same mathematics. This is not a Lean certificate. Independent mathematical review of the proof and its cited dependencies remains necessary.

## Appendix A. local.py

~~~python
from fractions import Fraction as F
from itertools import product
from math import comb
if not __debug__:raise RuntimeError('assertions required')
def mul(a,b):
    x=[0]*(len(a)+len(b)-1)
    for i,t in enumerate(a):
        for j,u in enumerate(b):x[i+j]+=t*u
    return x
def power(a,j):
    b=[1]
    for _ in range(j):b=mul(b,a)
    return b
def operators():
    # Coefficientwise domination, with or without loss of the last pair credit.
    P=[3,3,1];z=F(9114,10000)
    R=[1+2*z,2+2*z,1];L=2/(1+z)
    table=[[3587,9114],[749,1853,5399],[187,430,1020,2620],[49,110,250,580,1402]]
    for j in range(1,5):
        B=power(P,j)
        for s,x in enumerate(table[j-1]):
            y=F(x,10000);H=2/(1+y)
            D=power([2,1],s)+[0]*(2*j-s)
            E=power([1,1],s)+[0]*(2*j-s)
            for last in [False,True]:
                U=mul(power(P,j-1),[3,3,0] if last else P)
                V=mul(power(R,j-1),[1+2*z,2+z,0] if last else R)
                m=1 if j==s==1 else F(1,2)if j==s==2 else 0
                for i in range(2*j+1):
                    count=0 if last and i==s else s
                    extra=F(2**count,2**int(j==4))*y*E[i]
                    assert H*B[i]>=L**j*U[i]
                    assert H*(B[i]-D[i]+extra)>=L**j*((1-m)*U[i]+m*V[i])
    print('full/miss polynomial comparisons passed')
def loglo(x):
    # 80 binary digits by integer squaring with directed rounding.
    e=0
    while x<1:x*=2;e-=1
    while x>=2:x/=2;e+=1
    D=1<<200
    l=x*D//1;h=-((-x*D)//1)
    for _ in range(80):
        l=l*l//D;h=-((-h*h)//D);e*=2
        if l>=2*D:l//=2;h=(h+1)//2;e+=1
        else:assert h<2*D
    return F(e,1<<80)
p=F(391,2000);r=1-p
sigma=F(8,25);ell=F(7,200)
err=F(1,2**80)
a=loglo(1/p);b=loglo(1/r)
Lo=(1-b-err)/(a+err-1);Hi=(1-b)/(a-1)
def prices():
    assert F('.506484237583118')<Lo<Hi<F('.506484237583119')
    assert F('2.974395106098')<1+1/Hi<1+1/Lo<F('2.974395106099')
    assert F('.354759487354')<a-2<a+err-2<F('.354759487355')
    assert p*(1-p)*(9-6*p)/(3-3*p+p*p)**2<F('.31')
    assert 3*69>205 and 15*7>3*31
    assert F('.11')+F('.30')<F('.50') and F('.11')<sigma-2*ell
    alpha=a+err-2
    assert F('.525')*(1+1/alpha)>2
    assert p< F(1,5) and 3-9*p>1+p
    for z,B in [(F(0),1-Lo),(alpha,b+err)]:
        assert z*max(F('2.70'),F('2.50')+sigma-2*ell,2+2*sigma)<1
        assert B+3*z/2<1 and 2*B+z*(1+ell)<1
        assert B+z*F('.11')<F('.50')
    assert F('.525')+4*F('.149')+1<F('2.122')
    assert loglo(F(28))/2+F('.73')>3
    assert F('.73')<loglo(F(5,3))<loglo(F(5,3))+err<F('.738')
    assert 79*(1+Hi)<3*41
    for g in range(1,6):
        d=int(Hi*g)
        assert int(Lo*g)==d
        assert loglo(F(comb(d+g,d)))>=2*d+(1-Lo)*g-F('1.263')-loglo(1+3*(1+Lo)*g)/2
    print('prices and mode constants passed')
def thresholds():
    for d in range(25,38):
        g=7*d//4
        assert d-Hi*g>F('-.737')+(loglo(3*(1+Hi)*g+1)+err)/2
    for y,d in [
        (F('1.75'),38),(F('1.80'),51),
        (F('1.85'),76),(F('1.90'),139),(F('1.93'),253),
        (F('1.95'),500),(F('1.96'),907),(F('1.965'),1463),
        (F('1.967'),1910),(F('1.967275'),1992),(F('1.97'),3400),
        (F('1.972'),6637),(F('1.973'),12000),(F('1.974'),47317)]:
        assert 2*d*(1-Hi*y)>F('.244')+loglo(3*(1+Hi)*y*d+1)+err>2
    print('fourteen thresholds and small counts passed')
def graph(n,pools):
    W=[]
    for w in range(1<<n):
        if all(w&pool for pool in pools):
            mass=p.numerator**w.bit_count()*r.numerator**(n-w.bit_count())
            W.append((w,mass))
    def miss(mask):
        return F(sum(m for w,m in W if not w&mask),sum(m for w,m in W))
    return F(sum(m for w,m in W),p.denominator**n),miss
def graphs():
    assert loglo(16*graph(6,[7,9,18,36])[0])+(a-2)*(sigma+F(3,2))>0
    assert loglo(1-p/2)>-F('.149')
    assert p*(2+4*r)>1
    # Enumerate path words, including actual far-end constraints.
    W=[];A=[];B=[];ret=[]
    for i in range(6):
        pairs=[3<<j for j in range(i)]
        prob,miss=graph(i+1,pairs)
        W.append((2**i)*prob);A.append(miss(1))
        B.append(graph(i+3,pairs+[7<<i])[1](1))
        ret.append(miss(1|(1<<i)))
    assert W[4]>W[5] and min(W[2:])>4*p
    J=graph(8,[3,6,12,56,80,160])[1](1)
    names='0NPBE234IJ5'
    F0=[1000000,951148,794783,812999,860238,946148,879999,890104,883658,886419,907157]
    Q0=[806420,592956,446419,446419,629036,697531,557529,620728,557529,571418,648291]
    f=dict(zip(names,[F(x,10**6)for x in F0]))
    u=dict(zip(names,[F(x,10**6)for x in Q0]))
    for x,t in zip(names,[A[0],B[0],A[1],A[1],B[1],max(A[2],B[2]),A[3],B[3],A[3],J,max(A[4],B[4])]):
        assert t<=u[x],x
    assert 2*graph(3,[7])[0]>=f['N']
    assert W[1]**2>=4*p*f['P']**2 and W[1]>=f['B']*f['E']
    assert W[2]>=f['2']**2 and W[5]>=f['5']**2
    assert W[3]>=max(f['3']*f['4'],f['I']*f['J'])
    assert all(W[j]**2>=4*p*f[x]**2 for j,x in [(2,'2'),(3,'3'),(3,'I'),(5,'5')])
    q=F(59,100)
    for z in [q,u['5']]:
        assert q<=r*(1-z)/(1-r*z)<=u['5']
    assert q<=min(A[4],B[4]) and max(ret[4:])<F('.46')
    g,w,h=map(F,['1.071333','1.007767','1.025906'])
    for mult,price in [(g,sigma),(w,ell),(h,F(11,100))]:
        assert loglo(mult)+err<(a-2)*price
    found=set()
    for x,y,z in product(names,repeat=3):
        s=''.join(sorted([x,y,z]))
        if s in ['000','PPP','3PP','4PP']:continue
        gain=(1 if '0'in s or 'N'in s else g if all(i in 'PBE' for i in s)else w)
        assert 2*gain*f[x]*f[y]*f[z]*(1-u[x]*u[y]*u[z])>1
        found.add(s)
    assert len(found)==282
    for x in names:
        for i in range(1,5):
            gain=h if i==2 and x in '0N'else w
            Z=ret[i]if i<4 else F(46,100)
            assert gain*2*f[x]*W[i if i<4 else 5]*(1-u[x]*Z)>1
    print('word, path and product checks passed')
def joint():
    # Unscaled rational probability distributions and normalized capacities.
    P0=K=[F(1)]
    z=F(9114,10000);x=p/r;v=p/(2-p)
    full=[3,3,1]
    for t in range(1,49):
        op=[1+2*z,2+z*(1 if t==1 else 2),1]
        K=[min(l,h)*2/(1+z)for l,h in zip(mul(K,full),mul(K,op))]
        K[-1]=0
        P0=mul(P0,full)
        if t<3:continue
        P=[z0*x**i/(3+3*x+x*x)**t for i,z0 in enumerate(P0)]
        T=[z0*x**i*(2*p*r*r)**t for i,z0 in enumerate(K)]
        for b0 in range(5):
            if b0:P=mul(P,[1-v,v]);T=mul(T,[r,p])
            m=P.index(max(P));H=F(31,50);V=P+[0]
            slope=max([0]+[(H*P[i]-T[i])/(H*(P[i+1]-P[i]))for i in range(m)])
            h=0
            while h<len(P) and T[h]>=H*((1+slope)*P[h]-slope*V[h+1]):h+=1
            assert h>m and 31*(1+slope)*V[h]<=P[m],(t,b0,m,h)
    assert (2*(1-r**3))**2*(1-p/2)**4>F(3,5)
    print('230 rational joint ranks passed')
if __name__=='__main__':operators();prices();graphs();thresholds();joint()

"""Mode estimates via exact finite Fourier sums, using only integers."""
from math import factorial
from fractions import Fraction as F
if not __debug__:raise RuntimeError('assertions required')
def integrals(H=1024):
    C=10**11
    values={}
    N=(22*H+6)//7
    H2=H*H
    # Lower bounds on s*(1-2*s/3), s=sin(u/2)^2. Use left endpoints.
    L=[]
    for i in range(N+1):
        j=i*i
        a=j*(20160*H2**3-j*(1680*H2**2-j*(56*H2-j)))
        b=80640*H2**4
        assert 0<=a<=b
        L.append(min(C//3,C*a*(3*b-2*a)//(3*b*b)))
    for A in range(20,145):
        B=A+1
        total=0
        n=3*B//8
        for i in range(1,H+1):
            a=23*B*i**3
            b=160*H*(3*H2-i*i)
            # z=23*(B/4)*u^3/(120*(1-u^2/3))
            if 20*a>31*b:break
            den=8*n*H2
            g=(den-B*i*i)**n
            u=720*b**6-360*b**4*a**2+30*b**2*a**4-a**6
            assert g>0 and u>0
            total+=C*g*u//(den**n*720*b**6)
        else:i=H+1
        for x in L[i-1:N]:
            # lower Taylor approximation to exp(A*x/(2*C))
            y=C
            for j in range(16,0,-1):y=C+A*x*y//(2*C*j)
            total-= -((-C*C)//y)
        assert total>0
        values[B]=F(7*total,22*C*H)
    return values
def factors():
    x=p/r
    v=p/(2-p)
    z=F(9114,10000)
    K=[1]
    for t in range(30):
        if t:
            K=[min(l,h)*2/(1+z)for l,h in zip(mul(K,[3,3,1]),mul(K,[1+2*z,2+z*(1 if t==1 else 2),1]))]
            K[-1]=0
        P=[y*x**i/(3+3*x+x*x)**t for i,y in enumerate(power([3,3,1],t))]
        B=[y*x**i*(2*p*r*r)**t for i,y in enumerate(K)]
        for b in range(5):
            if b:P=mul(P,[1-v,v]);B=mul(B,[r,p])
            rate=(2*(1-r**3))**t*(1-p/2)**b
            if t>=3:
                rate=max(rate,F(3,5))
                m=P.index(max(P))
                for a0 in [710,700,690,680,670,661,650,641,640,630]:
                    q=F(a0,1000)
                    w=max([0]+[(q*P[i]-B[i])/(q*(P[i+1]-P[i]))for i in range(m)])
                    V=P+[0]
                    h=next((i for i in range(len(P))if B[i]<q*((1+w)*P[i]-w*V[i+1])),len(P))
                    if h>m and a0*(1+w)*V[h]<=P[m]:
                        rate=max(rate,q-F(1,1000))
                        break
            if (t<=3 and b==4) or (t in [2,3] and b==3):
                u=[F('.92'),F('.78'),F('.65'),F('.70')if b==3 else F('.56')][t]
                trial=F('.70')if t<3 else F('.69')if b==3 else F('.672')
                if (t,b)==(2,3):u=F('.8');trial=F('.71')
                idx=min(B[i]/P[i]for i in range(1,len(P)-1))
                assert B[0]/P[0]<idx
                assert B[0]/P[0]*u+idx*(1-u-P[-1]/P[0])>=trial
                cuts=[u]+([F('.65')]if u<F('.65')else[])+[1]
                for l,h in zip(cuts,cuts[1:]):
                    left=(1/l-1)*P[0]/P[1];right=1/l-P[1]/P[0]
                    assert 0<=left<1 and 0<=right<1
                    raw=(2*(1-r**3))**t*(1-p/2)**b
                    assert raw*P[0]/(1+left/(1-left)+right/(1-right))>F('.0674')*h
                rate=trial
            yield t,b,rate
def check():
    raw=integrals()
    def mode(quarter):
        return min([F(1,8)]+[z for k,z in raw.items() if k-1<quarter])
    assert mode(145)>F('.064')
    assert p*r*(9-6*p)/(3-3*p+p*p)**2<F('.21')
    v=p/(2-p)
    assert v*(1-v)<F('.10')
    assert loglo(F('1.029'))+err<1-F('2.70')*(a+err-2)
    rows=list(factors())
    for m,goal in [(73,F('.0674')),(87,F('.057'))]:
        tests=[]
        for t,b,h in rows:
            if 3*t+2*b>m:continue
            V=m+1-int(b>=3)-F('2.16')*t-F('1.6')*b
            y=mode(V)*h*(F('1.029') if b>=3 else 1)
            assert y>goal,(m,t,b,float(y))
            tests.append((y,t,b))
        x,t,b=min(tests)
        print('initial size',m,'certified rate x10^6 >',int(x*10**6),'tight row',t,b)
    A=a+err-2
    for g in range(1,97):
        assert int(Lo*g)==int(Hi*g)
        f=Hi*g-int(Hi*g)
        c=F('.525')if g>=68 else A*(1+f)if g%2==0 else max(A*f,1-Lo*g+int(Lo*g))
        assert F('.25')<c<=F('.525')
        assert int(Hi*g)+g<=(73 if g<=49 else 87 if g<=58 else 144)
    for d in range(21,54):
        g=(45*d)//16-d if d>=22 else (59*d-1)//21-d
        f=Hi*g-int(Hi*g)
        c=F('.525')if g>=68 else A*(1+f)if g%2==0 else max(A*f,1-Lo*g+int(Lo*g))
        y=F('.0674')if g<=49 else F('.057')if g<=58 else F('.038')
        assert d-Hi*g+2-c+loglo(y)>0,d
    for d in range(54,76):
        g=(45*d)//16-d
        assert 2*d-2*Hi*g>F('.244')+loglo(3*(1+Hi)*g+1)+err
    print('spectral and parity checks passed')
if __name__=='__main__':check()
~~~

## Appendix B. rank.cpp

~~~cpp
// Integral rank bounds with exact kernels. Compile with g++ -std=c++17 -O3 rank.cpp -o rank
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error Assertions required
#endif
using namespace std;
using U=uint64_t;
using D=__int128_t;
constexpr U unit=U(1)<<48,limit=U(1)<<62;
constexpr int block=24000;
constexpr D a=391,c=1609,n=2000;
constexpr D A=3*c*c,B=3*a*c,C=a*a,G=A+B+C;
constexpr D L=10000,z=9114;
struct Row{
 vector<U> data;
 int lo=0,hi=0;
 Row():data(4*block+1){}
 U at(int i)const{return lo<=i&&i<=hi?data[i]:0;}
 void trim(){
  while(lo<hi&&!data[lo])++lo;
  while(hi>lo&&!data[hi])--hi;
 }
} P[2],F[2];
int main(){
 P[0].data[0]=F[0].data[0]=unit;
 int worst=0;D relative=0,largest=0;
 for(int t=1;t<2*block;t++){
  Row &p=P[(t-1)%2],&q=P[t%2],&f=F[(t-1)%2],&g=F[t%2];
  q.lo=p.lo;q.hi=p.hi+2;
  for(int i=q.lo;i<=q.hi;i++)
   q.data[i]=U((A*p.at(i)+B*p.at(i-1)+C*p.at(i-2))/G);
  q.trim();
  int m=q.lo;
  while(m<q.hi&&q.at(m+1)>q.at(m))++m;
  g.lo=q.lo;g.hi=min(q.hi+48,2*t-1);
  // Use scaled coefficients for 2/(1+z/L) times the two polynomials.
  for(int i=g.lo;i<=g.hi;i++){
   D x=4*a*c*c*f.at(i),y=4*a*a*c*f.at(i-1),v=4*a*a*a*f.at(i-2);
   D full=L*(3*x+3*y+v);
   D miss=(L+2*z)*x+(2*L+(t==1?z:2*z))*y+L*v;
   D next=min(full,miss)/(n*n*n*(L+z));
   g.data[i]=U(min<D>(limit,next));
  }
  g.trim();
  if(t>=block){
   // Check |i-mean*t| <= sqrt(2*(t+1))+1, with a two-rank safety margin.
   int centre=int((B+2*C)*t/G);
   int radius=3;
   while((radius-2)*(radius-2)<2*(t+1))++radius;
   for(int i=centre-radius;i<=centre+radius;++i)assert(g.at(i)>=10*unit);
  }
  auto upper=[&](int i)->D{return 0<=i&&i<=2*t?q.at(i)+t:0;};
  constexpr D scale=100000;
  int lo=q.lo;
  while(lo<m&&q.at(lo)<10000000)lo++;
  D h=t<=26?67:21,q0=t<=26?100:40; // supports .67 or .525
  D b=0;
  for(int i=lo;i<m;i++){
   D w=h*upper(i)-q0*D(g.at(i));
   if(w<=0)continue;
   D y=h*(D(q.at(i+1))-upper(i));
   assert(y>0);
   b=max(b,(scale*w+y-1)/y);
  }
  assert(b<=1000*scale);largest=max(largest,b);
  int j=lo;
  while(j<=2*t&&q0*scale*g.at(j)>=h*((scale+b)*upper(j)-b*q.at(j+1)))j++;
  assert(lo<=m&&m<j);
  D used=(t<=26?67:21)*(scale+b)*(upper(lo-1)+upper(j));
  D budget=(t<=26?2:1)*scale*q.at(m);
  assert(used<=budget&&budget>0);
  if(1000000*used/budget>relative){
   relative=1000000*used/budget;worst=t;
  }
 }
 cout<<"PASS through "<<2*block-1<<", max b numerator "<<U(largest)
     <<", max omitted ratio ppm "<<U(relative)<<" at "<<worst<<"\n";
}
~~~

## Appendix C. independent.py

~~~python
"""Exact independent check with directed integer rounding. Numpy signed 64-bit."""
from fractions import Fraction as Q
import numpy as np
from math import isqrt,comb
if not __debug__:raise ValueError('assertions required')
S=2**35;W=2**20;CAP=128*S;R=1000
p=Q(391,2000);r=1-p;z=Q(9114,10000)
g=3*r*r+3*p*r+p*p;mean=(3*p*r+2*p*p)/g
D=g*2000**2;assert D.denominator==1 and D*S*16<2**63
P=[int(a*2000**2)for a in (3*r*r,3*p*r,p*p)]
def op(x):
    v=[int(W*4*p**(i+1)*r**(2-i)*t/(1+z))for i,t in enumerate(x)]
    assert sum(v)*CAP<2**63
    return v
F=op([3,3,1]);M=op([1+2*z,2+2*z,1]);T=op([1+2*z,2+z,1])
def apply(a,k):
    return a[2:]*k[0]+a[1:-1]*k[1]+a[:-2]*k[2]
def run(BLOCK):
    X=np.array([S],dtype=np.int64);P0=X*16
    cut=0;peak=0;maxused=0
    for t in range(1,2*BLOCK):
        p0=np.pad(P0,(2,2))
        x0=np.pad(X,(2,2))
        q=apply(p0,P)//int(D)
        y=np.minimum(apply(x0,F),apply(x0,T if t==1 else M))//W
        x=np.minimum(CAP,y)
        if cut+len(x)==2*t+1:x[-1]=0
        m=q.argmax().item()
        # retain complete support of the floor-rounded mass, with a buffer
        a=np.flatnonzero(q);l=max(0,a[0].item()-20);h=min(len(q),a[-1].item()+20)
        cut0=cut;cut+=l;X=x[l:h];P0=q[l:h]
        if t>=BLOCK:
            # all integer i with |i-mean*t| <= sqrt(2(t+1))+1
            k=int(t*mean);d=isqrt(2*t+2)+3
            i=k-cut0-d;j=k-cut0+d+2
            if i<0 or j>len(x)or min(x[i:j])<10*S:
                raise AssertionError(('central fail',t,k,d,i,j))
        x=x*16
        i=np.flatnonzero(q>=900000)[0].item()
        h0,h1=(67,100)if t<=26 else (21,40)
        b=q[i:m]+t-q[i+1:m+1]
        a=h0*(q[i:m]+t)-h1*x[i:m]
        pos=a>0
        assert np.all(b[pos]<0),(t,i,m)
        step=max(0,int(np.max(-((-R*a[pos])//(-h0*b[pos])),initial=0)))
        assert step<=100*R,(t,m,i,step,max(x)/S,x[m]/S,q[m]/S,cut0)
        assert 100*R*16*CAP<2**63 and 67*(R+step)*(16*S+t)<2**63
        ok=(h1*R*x[i:]>=h0*((R+step)*(q[i:]+t)-step*np.append(q[i+1:],0)))
        fail=np.flatnonzero(~ok);j=i+int(fail[0])if len(fail)else len(q)
        assert i<=m<j,(t,i,m,j,step)
        left=0 if i+cut0==0 else t+(0 if i==0 else int(q[i-1]))
        right=0 if j+cut0>2*t else t+(0 if j==len(q)else int(q[j]))
        used=(67 if t<=26 else 21)*(R+step)*(left+right);budget=(2 if t<=26 else 1)*R*int(q[m])
        assert used<=budget,(t,i,m,j,step,used,budget)
        peak=max(peak,step);maxused=max(maxused,used*10**6//budget)
        if not t%5000:print(t,'peak',peak,'ppm',maxused)
    print('PASS through',2*BLOCK-1,'peak',peak,'ppm',maxused)

# Independently enumerate all truth words on up to four positive triples.
from itertools import product
def words():
    slopes=[[3587,9114],[749,1853,5399],[187,430,1020,2620],[49,110,250,580,1402]]
    for j in range(1,5):
        for s,x in enumerate(slopes[j-1]):
            for last in (0,1):
                slope=Q(x,10000);ext=[0]*(2*j+1);neg=ext.copy()
                for tup in product(range(1,8),repeat=j):
                    i=sum(e.bit_count()-1 for e in tup)
                    ext[i]+=1
                    if any(e&(1 if b<s else 3)for b,e in enumerate(tup)):
                        neg[i]+=1
                    else:
                        # Sum of the contracted assignments. Divide by the number
                        # of orientations of each nondouble spare in a miss.
                        doubles=sum(e.bit_count()==2 for e in tup[:s])
                        gain=0 if last and doubles==s else s
                        neg[i]+=slope*Q(2**gain,2**(s-doubles+int(j==4)))
                full=[0]*(2*j+1);single=full.copy()
                for tup in product(range(3),repeat=j):
                    i=sum(tup);a=b=Q(1)
                    for l,h in enumerate(tup):
                        end=last and l+1==j
                        a*=([3,3,0]if end else[3,3,1])[h]
                        b*=([1+2*z,2+z,0]if end else[1+2*z,2+2*z,1])[h]
                    full[i]+=a;single[i]+=b
                for e,g0,f,m in zip(ext,neg,full,single):
                    scale=(2/(1+z))**j*(1+slope)/2
                    floor=m if j==s==1 else (m+f)/2 if j==s==2 else f
                    assert e>=scale*f and g0>=scale*floor
    print('release-operator words passed')
class I:
    def __init__(self,a,b=None):
        self.l=Q(a); self.h=self.l if b is None else Q(b)
        assert self.l<=self.h
    def __add__(s,v):
        v=box(v);return I(s.l+v.l,s.h+v.h)
    __radd__=__add__
    def __neg__(s):return I(-s.h,-s.l)
    def __sub__(s,v):return s+-box(v)
    def __rsub__(s,v):return box(v)+-s
    def __mul__(s,v):
        v=box(v);a=[x*y for x in (s.l,s.h)for y in (v.l,v.h)]
        return I(min(a),max(a))
    __rmul__=__mul__
    def inv(s):
        assert s.l>0
        return I(1/s.h,1/s.l)
    def __truediv__(s,v):return s*box(v).inv()
    def __rtruediv__(s,v):return s.inv()*v
    def absmax(s):return max(abs(s.l),abs(s.h))
def box(a):return a if isinstance(a,I)else I(a)

def ln(x):
    assert x>=1
    z=Q(x-1,x+1)
    a=2*sum(z**j/j for j in range(1,140,2))
    return I(a,a+2*z**141/(141*(1-z*z)))
def log2(a):
    x=box(a)
    assert x.l>0
    def logone(x):
        j=0
        while x<1:x*=2;j-=1
        while x>2:x/=2;j+=1
        return ln(x)/ln(2)+j
    return I(logone(x.l).l,logone(x.h).h)
def yes(x):
    assert box(x).l>0
sigma,ell,chi=map(Q,['.32','.035','.11'])
alpha=-log2(p)-2
def path():
    # factor, zero probability. Use millionths.
    table={
      '0':(1000000,806420),'N':(951148,592956),
      'P':(794783,446419),'B':(812999,446419),
      'E':(860238,629036),'2':(946148,697531),
      '3':(879999,557529),'4':(890104,620728),
      'I':(883658,557529),'J':(886419,571418),
      '5':(907157,648291)}
    f={s:Q(F,10**6)for s,(F,x)in table.items()}
    q={s:Q(x,10**6)for s,(F,x)in table.items()}
    g1,g2,g3=map(Q,['1.071333','1.007767','1.025906'])
    for w,y in [(sigma,g1),(ell,g2),(chi,g3)]:
        yes(alpha*w-log2(y))
    yes(Q('.149')+log2(1-p/2))
    vs=2*(2*(1-r*r))**3*(1-(r/(1+r))**3)
    yes(log2(vs)+alpha*(Q('1.5')+sigma))
    W=[1,2*(1-r*r)]
    for _ in range(4):W.append(2*p*W[-1]+4*p*r*W[-2])
    assert 2*p+4*p*r>1 and W[4]>W[5] and min(W[2:])>4*p
    assert 2*(1-r**3)>=f['N'] and p*(2-p)**2>=f['P']**2
    for j,l in [(1,'BE'),(2,'22'),(3,'34'),(3,'IJ'),(5,'55')]:
        assert W[j]>=f[l[0]]*f[l[1]]
        if j>1:assert W[j]**2>=4*p*f[l[0]]**2
    def step(x):return r*(1-x)/(1-r*x)
    A=[r];B=[r*(1-r*r)/(1-r**3)]
    for _ in range(4):A.append(step(A[-1]));B.append(step(B[-1]))
    assert Q('.59')<=min(A[4],B[4])<=max(A[4],B[4])<=q['5']
    assert Q('.59')<=step(q['5'])<=step(Q('.59'))<=q['5']
    h=1-(r/(1+r))**2
    for label,x in [('0',r),('N',B[0]),('P',A[1]),('B',A[1]),('E',B[1]),
                    ('2',max(A[2],B[2])),('3',A[3]),('4',B[3]),('I',A[3]),
                    ('J',step(step(step(r*h/(p+r*h)))))]:
        assert x<=q[label],label
    bound=Q('.46')
    for j in (4,5):assert 16*r*r*p*p*W[j-4]<bound*W[j]
    from itertools import combinations_with_replacement
    triples=[];returns=[]
    for x,y,z in combinations_with_replacement(sorted(table),3):
        row=x+y+z
        if row in ['000','PPP','3PP','4PP']:continue
        gain=1 if set(row)&set('0N')else g1 if set(row)<=set('PBE')else g2
        triples.append(2*gain*f[x]*f[y]*f[z]*(1-q[x]*q[y]*q[z]))
    for x in table:
        for j,V,miss in [(1,W[1],0),(2,W[2],4*r*r*p/W[2]),(3,W[3],8*r*r*p**2/W[3]),(4,W[5],bound)]:
            gain=g3 if j==2 and x in '0N'else g2
            returns.append(2*gain*f[x]*V*(1-miss*q[x]))
    assert len(triples)==282 and len(returns)==44 and min(triples+returns)>1
    print('path products passed, minimum margin x 10^6, floor',(min(triples+returns)-1)*10**6//1)
def fees():
    b=-log2(r);k=(1-b)/(1+alpha)
    yes(k-Q('.506484237583118'));yes(Q('.506484237583119')-k)
    yes(alpha-Q('.354759487354'));yes(Q('.354759487355')-alpha)
    yes(1+1/k-Q('2.974395106098'));yes(Q('2.974395106099')-1-1/k)
    k=I(".506484237583118",".506484237583119")
    assert p*r*(9-6*p)<Q('.31')*(3-3*p+p*p)**2
    assert Q('.69')/Q('2.05')>Q(1,3) and Q('.15')*7/3>Q('.31')
    yes(Q('.525')+Q('.525')/alpha-2)
    assert chi+Q('.30')<Q('.5')and sigma>chi+2*ell
    for d,c in [(I(0),1-k),(alpha,b)]:
        for fee in [d*Q('2.7'),d*(Q('2.5')+sigma-2*ell),2*d*(1+sigma),c+d*Q('1.5'),2*c+d*(1+ell)]:
            yes(1-fee)
        yes(Q('.5')-c-chi*d)
    yes(Q('.73')+log2(Q(28))/2-3)
    yes(log2(Q(5,3))-Q('.73'));yes(Q('.738')-log2(Q(5,3)))
    yes(123-79*(1+k))
    assert (Q(1,2)-Q('1.5')*p)*6>1+p
    for g0 in range(1,6):
        d0=int(k.h*g0)
        assert d0==int(k.l*g0)
        yes(log2(Q(comb(d0+g0,d0)))+Q('1.263')+log2(3*(1+k)*g0+1)/2-2*d0-(1-k)*g0)
    for d in range(25,38):
        g0=7*d//4
        yes(d-k*g0+Q('.737')-log2(3*(1+k)*g0+1)/2)
    for ratio,d in [(275,38),(280,51),(285,76),
            (290,139),(293,253),(295,500),(296,907),(2965,1463),(2967,1910),
            (2967275,1992),(297,3400),(2972,6637),(2973,12000),(2974,47317)]:
        u=Q(ratio,10**(len(str(ratio))-1))-1
        yes(2*d*(1-k*u)-Q('.244')-log2(3*(1+k)*u*d+1))
    print('price and threshold comparison passed')
def joint():
    # Alternative scaled proof of the five simultaneous projections.
    q=Q(31,50);v=p/(2-p)
    def fold(a,k):
        s=[Q(0)]*(len(a)+len(k)-1)
        for j,c in enumerate(k):
            for i,y in enumerate(a):
                s[i+j]+=y*c
        return s
    prob=[Q(h,int(D))for h in P]
    m=[4*p*r*r,4*p*p*r,4*p**3]
    A=G=[Q(1)]
    for t in range(1,49):
        G=fold(G,prob)
        a0=fold(A,[m[i]*h/(1+z)for i,h in enumerate((3,3,1))])
        a1=fold(A,[m[i]*h/(1+z)for i,h in enumerate((1+2*z,2+(1 if t==1 else 2)*z,1))])
        A=[min(i,j)for i,j in zip(a0,a1)];A[-1]=0
        if t<3:continue
        for b0 in range(5):
            H=fold(G,[comb(b0,i)*v**i*(1-v)**(b0-i)for i in range(b0+1)])+[0]
            B=fold(A,[comb(b0,i)*p**i*r**(b0-i)for i in range(b0+1)])
            best=H.index(max(H))
            # Take lambda on the 1/10^8 grid, rounded up.
            steps=0
            for i in range(best):
                x=10**8*(q*H[i]-B[i]);d=q*(H[i+1]-H[i])
                assert d>0
                steps=max(steps,-((-x)//d))
            u=Q(steps,10**8)
            end=next((i for i,t0 in enumerate(B)if t0<q*(H[i]+u*(H[i]-H[i+1]))),len(B))
            assert end>best and q*(1-(1+u)*H[end]/H[best])>=Q(3,5)
    assert Q(3,5)<4*(1-r**3)**2*(1-p/2)**4
    print('joint ranks with upward-rounded slope passed')
if __name__=='__main__':
    words();path();fees();joint();run(24000)

"""Separate quadrature via a different mesh and exponential envelope."""
from fractions import Fraction as F
from math import factorial
if not __debug__:raise RuntimeError('assertions required')
def verify(H=1200):
    C=2**44
    ends=(22*H+6)//7
    psi=[]
    for i in range(ends):
        u=F(i,H)
        s=sum((-1)**(j+1)*u**(2*j)/factorial(2*j)for j in range(1,7))/2
        assert 0<=s<=1
        psi.append(int(C*min(F(1,3),s*(1-2*s/3))))
    integrals={}
    for k in range(21,146):
        V=F(k,4);n=3*k//8
        def pos(i):
            u=F(i,H)
            z=23*V*u**3/(120*(1-u*u/3))
            if z>F(31,20):return None
            trig=1-z*z/2+z**4/24-z**6/720
            return int(C*trig*(1-V*u*u/(2*n))**n)
        main=0
        for i in range(1,H+1):
            a=pos(i)
            if a is None:break
            assert a>0
            main+=a
        else:i=H+1
        rem=0
        for y in psi[i-1:]:
            # exp(-x) <= (1+x/64+(x/64)^2/2+...+(x/64)^4/24)^(-64)
            t=y*(k-1)//128
            f=24*C**4+24*C**3*t+12*C*C*t*t+4*C*t**3+t**4
            w=(24*C**5+f-1)//f
            for _ in range(6):w=(w*w+C-1)//C
            rem+=w
        integrals[k]=F((main-rem)*7,C*H*22)
    return integrals
def conv(a,b):
    return [sum((x*b[k-i]for i,x in enumerate(a)if 0<=k-i<len(b)),F())for k in range(len(a)+len(b)-1)]
def verify_rows():
    grid=verify()
    assert min(grid.values())>F(64,1000)
    tables=[F(1,8)]*21
    for i in range(21,146):tables.append(min(tables[-1],grid[i]))
    assert p*r*(9-6*p)<F(21,100)*(3-3*p+p*p)**2
    v=p/(2-p)
    assert 10*v*(1-v)<1
    yes(1-alpha*F(27,10)-log2(F(1029,1000)))
    G=[3*r*r,3*p*r,p*p]
    prob=[u/sum(G)for u in G]
    M=[4*p*r*r/(1+z),4*p*p*r/(1+z),4*p**3/(1+z)]
    P=T=[F(1)]
    for t in range(30):
        if t:
            P=conv(P,prob)
            A=[x*y for x,y in zip(M,[3,3,1])]
            B=[x*y for x,y in zip(M,[1+2*z,2+(1 if t==1 else 2)*z,1])]
            T=[min(a,b)for a,b in zip(conv(T,A),conv(T,B))];T[-1]=0
        for j in range(5):
            if 3*t+2*j>87:continue
            from math import comb
            def shift(U,v):
                return conv(U,[comb(j,i)*v**i*(1-v)**(j-i)for i in range(j+1)])
            W=shift(P,v);K=shift(T,p)
            raw=(2*(1-r**3))**t*(1-p/2)**j
            ratio=raw
            if t>=3:
                ratio=max(raw,F(3,5))
                peak=W.index(max(W));V=W+[0]
                for k in (641,650,661,670,680,690,700,710,640,630):
                    y=F(k,1000)
                    if ratio>=y:continue
                    q=max([0]+[(W[i]-K[i]/y)/(V[i+1]-W[i])for i in range(peak)])
                    q=F(-((-10**8*q)//1),10**8)
                    end=0
                    while end<len(W) and K[end]>=y*(W[end]+q*(W[end]-V[end+1])):end+=1
                    if end>peak and k*(1+q)*V[end]<=V[peak]:
                        ratio=max(ratio,F(k-1,1000))
            if (j==4 and t<=3)or(j==3 and t in (2,3)):
                a=[F(92,100),F(78,100),F(65,100),F(56,100)if j==4 else F(7,10)][t]
                ratio=F(7,10)if t<3 else F(672,1000)if j==4 else F(69,100)
                if (t,j)==(2,3):a=F(4,5);ratio=F(71,100)
                f=[u/y for u,y in zip(K,W)]
                need=(ratio-a*f[0])/(1-a-W[-1]/W[0])
                assert min(f[1:-1])>=max(need,f[0])
                R=W[1]/W[0]
                intervals=[(a,1)]if a>=F(65,100)else[(a,F(65,100)),(F(65,100),1)]
                for x,y in intervals:
                    l=(1-x)/(x*R);h=1/x-R
                    assert min(l,h)>=0 and max(l,h)<1
                    assert raw*W[0]>F(674,10000)*y*(1/(1-l)+1/(1-h)-1)
            for n,target in [(73,F(674,10000)),(87,F(57,1000))]:
                if 3*t+2*j>n:continue
                k=n+1-int(j>=3)-(54*t+40*j)//25
                assert tables[k]*ratio*(F(1029,1000)if j>2 else 1)>target,(n,t,j)
    k=I('.506484237583118','.506484237583119')
    price={}
    for g in range(1,97):
        m=int(k.l*g)
        assert int(k.h*g)==m
        assert m+g<=(73 if g<50 else 87 if g<59 else 144)
        h=k*g-m
        c=I('.525') if g>67 else (1+h)*alpha
        if g%2 and g<68:
            l=alpha*h;r0=1-h
            c=I(max(l.l,r0.l),max(l.h,r0.h))
        price[g]=c
        assert F(1,4)<c.l<=c.h<=F(21,40)
    for d in range(21,54):
        g=(38*d-1)//21 if d<=21 else (29*d)//16
        q=F(674,10000)if g<=49 else F(57,1000)if g<=58 else F(38,1000)
        yes(2+d-k*g-price[g]+log2(q))
    for d in range(54,76):
        g=(29*d)//16
        yes(2*d-2*k*g-F('.244')-log2(3*(1+k)*g+1))
    print('alternate Fourier, projection and parity checks passed')
if __name__=='__main__':verify_rows()
~~~

## Appendix D. finite.py

~~~python
"""Lower bounds for adaptive OR queries via exact integer leaf counts."""
from math import comb
from itertools import product
from functools import lru_cache
if not __debug__:raise RuntimeError("Enable assertions")
from collections import Counter,defaultdict
from itertools import permutations
stats=Counter()
@lru_cache(None)
def C(n,d):
 return comb(n,d) if n>=d>=0 else 0
@lru_cache(100000)
def IE(E):
 p={0:1}
 for e in E:
  q=Counter(p)
  for x,c in p.items():q[x|e]-=c
  p={x:c for x,c in q.items() if c}
 return tuple(p.items())
def volume(n,d,E,q=0):
 return sum(c*C(n-(x|q).bit_count(),d) for x,c in IE(E))
@lru_cache(30000)
def cells(E):
 masks=defaultdict(int)
 for i in range(max(E,default=0).bit_length()):
  tag=tuple(j for j,e in enumerate(E) if 1<<i&e)
  if tag:masks[tag]|=1<<i
 return tuple(masks.items())
@lru_cache(50000)
def canonical(E):
 if len(E)==0:return ()
 keep=tuple(x for x in E if all(x&y!=y or x==y for y in E))
 blocks=defaultdict(list)
 for i,x in enumerate(keep):
  tag=(x.bit_count(),tuple(sorted((y.bit_count(),(y&x).bit_count()) for y in keep if x&y)))
  blocks[tag].append(i)
 parts=[blocks[k] for k in sorted(blocks)]
 # Canonicalization is optional. Retain an arbitrary ordering for large ties.
 if len(keep)>7 or max(map(len,parts),default=0)>4:parts=[[z] for part in parts for z in part]
 best=None
 ce=cells(keep)
 for perm in product(*[permutations(v)for v in parts]):
  order=sum(perm,())
  inv={x:i for i,x in enumerate(order)}
  code=tuple(sorted((sum(1<<inv[x]for x in tag),mask.bit_count())for tag,mask in ce))
  if best is None or code<best:best=code
 result=[0]*len(keep);i=0
 for tag,q in best:
  for j in range(len(keep)):
   if tag>>j&1:result[j]|=((1<<q)-1)<<i
  i+=q
 assert i==sum(v.bit_count() for k,v in ce)
 return tuple(result)
solves={}

def clean(n,d,h,E):
 if 0 in E:return None
 return (n,d,h,canonical(tuple(sorted(set(E)))))
def rank_block(n,d,h,E):
 # A free bound uses one selected pair per pool. A cycle of selected
 # edges improves the rank cap by one, hence saves one contraction.
 if not E or any(x.bit_count()<2 for x in E):return False
 t=len(E)
 if t<=d and L[n-t,d-t]+t>h:return True
 if t>d+1 or L[n-t+1,d-t+1]+t-1<=h:return False
 groups=[]
 for x in E:
  z=x
  keep=[]
  for y in groups:
   if (x&y).bit_count()>1:return True
   if x&y:z|=y
   else:keep.append(y)
  groups=keep+[z]
 return False

def weaken(n,d,h,E):
 if rank_block(n,d,h,E):return "rank"
 # Fix common marks and contract private surviving pairs.
 if len(E)>1:
  for tag,mask in cells(E):
   if len(tag)<2:continue
   F=[x for i,x in enumerate(E)if i not in tag]
   q=0
   for x in F:
    if x.bit_count()<2 or x&q:break
    q|=x
   else:
    if d>=len(F)+1 and L[n-len(F)-1,d-len(F)-1]>h-len(F):return 'common'
 return None
def arange(mask):
 a=[0]
 while mask:
  x=mask&-mask;a.append(a[-1]|x);mask-=x
 return a
@lru_cache(1200)
def patterns(E,maxq):
 # A full isolated pool forces a constant answer.
 single={}
 spec=[]
 for tag,mask in cells(E):
  equal=-1
  sizes=arange(mask)
  if len(tag)==1 and E[tag[0]]==mask:
   width=mask.bit_count()
   equal=single.get(width,-1)
   single[width]=len(spec)
   sizes.pop()
  spec.append((sizes,equal))
 vals=[0]*len(spec)
 out=[]
 def rec(i,mask,budget):
  if i==len(spec):
   out.append(mask)
   return
  sizes,equal=spec[i]
  for j in range(min(len(sizes),budget+1,vals[equal]+1 if equal>=0 else len(sizes))):
   vals[i]=j
   rec(i+1,mask|sizes[j],budget-j)
 rec(0,0,maxq)
 out.sort(key=int.bit_count)
 return out
def capvalue(n,d,h,E,q=0):
 return volume(n,d,E,q)>1<<h
seen=0
@lru_cache(180000)
def search(n,d,h,E,depth):
 global seen
 seen+=1
 node=n,d,h,E
 assert n>=d>=0 and all(0<x<1<<n for x in E)
 if node in solves:return True
 if not E and L[n,d]>h:return True
 if capvalue(n,d,h,E):return True
 if h<=0 or n<=d or d<1 or volume(n,d,E)<=1:return False
 w=weaken(n,d,h,E)
 if w:
  stats[w]+=1;solves[node]=w;return True
 # Forced labels and isolated pair contraction.
 for i,x in enumerate(E):
  if x.bit_count()==1 or (x.bit_count()==2 and all(not (x&y) for y in E if y!=x)):
   f=tuple(y for y in E if x.bit_count()==2 and x!=y or x.bit_count()==1 and not(y&x))
   if search(n-1,d-1,h-(x.bit_count()==2),canonical(f),depth):
    solves[node]=(n-1,d-1,h-(x.bit_count()==2),canonical(f));stats['norm']+=1;return True
   return False
 # Requiring a specified pair in an isolated larger pool to be
 # positive lets us erase that pool by a pair contraction.
 for x in E:
  if x.bit_count()>=3 and all(not(x&z)for z in E if z!=x):
   F=canonical(tuple(z for z in E if x!=z))
   child=n-1,d-1,h-1,F
   if child in solves or search(*child,0):
    solves[node]=child;stats['lift']+=1;return True
 if depth<=0 or len(E)>10:return False
 C0=volume(n,d,E);cap=1<<(h-1)
 r=max(E,default=0).bit_length()
 free=((1<<n)-1)^((1<<r)-1)
 f=arange(free)
 actions=[];skip=[]
 guard=set()
 # Among q-element queries, a query of q free labels has maximal
 # miss count, by exchanging any selected active label with a free one.
 maxq=n
 if C0>cap:
  for i,Q in enumerate(f):
   if volume(n,d,E,Q)<C0-cap:
    maxq=i-1
    break
 for q0 in patterns(E,min(maxq,r)):
  if any(q0&x==x for x in E):continue
  for ext in f:
   q=q0|ext
   if q.bit_count()>maxq:break
   if not q:continue
   if any(q&a==a for a in skip):break
   left=volume(n,d,E,q)
   if left>cap:continue
   if C0-left>cap:break
   if left==C0 or left==0:continue
   neg=clean(n-q.bit_count(),d,h-1,tuple(x&~q for x in E))
   pos=clean(n,d,h-1,E+(q,))
   state=(neg,pos)
   if state in guard:continue
   guard.add(state)
   ok=False
   for y,cut in [(1,0),(0,0),(0,depth-1),(1,depth-1)]:
    problem=state[y]
    if problem and search(*problem,cut):
     actions.append(problem)
     if y:skip.append(q)
     ok=True;break
   if not ok:
    stats['failed']+=1
    return False
 solves[node]=actions;stats['nontrivial']+=1
 return True

L={}
D,N=20,56
special={(6, 24): (19, 10), (9, 32): (27, 9), (10, 36): (30, 5), (11, 36): (32, 10), (11, 39): (33, 7), (12, 39): (35, 12), (12, 42): (36, 11), (12, 43): (36, 6), (13, 46): (39, 8), (14, 46): (41, 11), (15, 49): (44, 12), (17, 53): (49, 13)}
def ordinary(n,d):
    h=(comb(n,d)-1).bit_length()
    if d==n-1:return d
    if 0<d<n-1:
        x=L[n-1,d];y=L[n-1,d-1]
        h=max(h,x,1+min(max(x,y),1+y))
    return h
proofs={}
used=set()
def keep(node,bucket):
    if node in used or node not in solves:return
    x=solves[node]
    if isinstance(x,tuple):keep(x,bucket)
    if isinstance(x,list):
        for child in x:keep(child,bucket)
    used.add(node)
    bucket.append(node)
for n in range(1,N+1):
    for d in range(min(D,n)+1):
        L[n,d]=ordinary(n,d)
        if 2<=d<n and L[n,d]<n-1:
            goal,budget=special.get((d,n),(0,4))
            root=(n,d,L[n,d],())
            if search(*root,budget):
                a=[]
                keep(root,a)
                proofs[n,d]=a
                L[n,d]+=1
            if goal:
                print('anchor',d,n,L[n,d],'visited',seen,'stored',len(used),flush=True)
                assert L[n,d]>=goal
print('retained',len(used),'states out of',seen,'visited')
targets=[(d,n)for d in range(1,21)for n in range(d+1,14*d//5+1)]
assert all(L[n,d]==n-1 for d,n in targets),[(d,n,L[n,d])for d,n in targets if L[n,d]!=n-1]
assert L[27,9]==25 and L[25,9]==24
print('PASS',len(targets),'pairs 1<=d<=20, d<n, 5*n<=14*d, including M(9,25)=24')

"""Independent finite OR replay using exact counts on incidence vectors."""
from itertools import product
from math import comb
from functools import lru_cache
if not __debug__:raise RuntimeError('Assertions required')

L={}
@lru_cache(50000)
def ways(d,A):
    # Inclusion and exclusion over all clauses missed.
    V=list(A);k=len(A).bit_length()-1
    for j in range(k):
        for i in range(len(A)):
            if i>>j&1:V[i]+=V[i^(1<<j)]
    return sum((-1)**(k-i.bit_count())*comb(v,d)for i,v in enumerate(V))
def shortcut(d,A,h):
    n=sum(A);k=len(A).bit_length()-1
    if not k:return L[n,d]>h
    if n<=d:return False
    if A[-1] and L[n-1,d-1]+(A[-1]>1)>h:return True
    return (d>=k and all(v==0 for i,v in enumerate(A) if i.bit_count()>1)
        and all(A[1<<i]>=2 for i in range(k)) and L[n-k,d-k]+k>h)
def drop(A,b):
    # Remove one position carrying mask b, drop covered clauses.
    B=list(A);B[b]-=1
    for j in reversed(range(b.bit_length())):
        if b>>j&1:
            B=[x+B[i|(1<<j)] for i,x in enumerate(B) if not i>>j&1]
    assert sum(B)==sum(A)-1 and min(B)>=0
    return tuple(B)
# Each improvement is replayed in dependency order.
# Each hint supplies a state only. All test coverage is rediscovered.
from itertools import permutations
from collections import defaultdict,Counter
@lru_cache(50000)
def index(A):
    # Remove redundant (weaker) positive constraints using label types.
    row=[(i,a)for i,a in enumerate(A) if a]
    k=len(A).bit_length()-1
    support={j:frozenset(i for i,a in row if i>>j&1)for j in range(k)}
    keys=[j for j in support if not any(support[b]<support[j] or (b<j and support[b]==support[j])for b in support)]
    merged=Counter()
    keep=sum(1<<j for j in keys)
    for i,a in row:merged[i&keep]+=a
    row=list(merged.items())
    parts=defaultdict(list)
    for j in keys:
        sector=tuple(sorted((sum((i>>b)&1 for b in keys),a)for i,a in row if i>>j&1))
        parts[sector].append(j)
    # Permute exactly tied sectors. Only equal final profiles share proofs.
    labels=[]
    # Equal-width isolated pools have identical singleton sectors.
    def reorder(sector):
        return [tuple(parts[sector])] if len(sector)==1 and sector[0][0]==1 else permutations(parts[sector])
    for blocks in product(*(reorder(k)for k in sorted(parts))):
        order=sum(blocks,())
        H=Counter()
        for i,a in row:
            H[sum(1<<j for j,b in enumerate(order)if i>>b&1)]+=a
        labels.append(tuple(sorted(H.items())))
    return min(labels)
def encode(n,pools):
    v=[0]*(1<<len(pools))
    for p in range(n):
        v[sum(1<<j for j,e in enumerate(pools)if e>>p&1)]+=1
    return tuple(v)
checked=set()
tries=Counter()
def known(d,A,h):
    return (d,h,index(A)) in checked or (len(A)==1 and L[sum(A),d]>h)
def rank_test(d,A,h):
 n=sum(A)
 t=len(A).bit_length()-1
 if not t or any(sum(v for b,v in enumerate(A)if b>>j&1)<2 for j in range(t)):return False
 if t<=d and L[n-t,d-t]+t>h:return True
 if t>d+1 or L[n-t+1,d-t+1]+t-1<=h:return False
 # Traverse the actual incidence graph checking its excess.
 visited=[False]*t
 adjacency=[[] for _ in range(t)]
 for b,v in enumerate(A):
  if not b:continue
  for _ in range(v):
   adj=[i for i in range(t)if b>>i&1]
   for i in adj:adjacency[i].append(len(adjacency))
   adjacency.append(adj)
   visited.append(False)
 def dfs(i,p):
  if visited[i]:return True
  visited[i]=True
  return any(dfs(j,i) for j in adjacency[i] if j!=p)
 return any(not visited[i] and dfs(i,None) for i in range(t))

def prove_hint(d,A,h):
    total=ways(d,A)
    if total>1<<h or shortcut(d,A,h):return 'simple'
    if rank_test(d,A,h):return 'rank'
    assert total>=2 and h>=1 and 0<d<sum(A)
    for i,a in enumerate(A):
        if not i or not a:continue
        R=drop(A,i)
        if ways(d-1,R)==0:continue
        if ways(d-1,R)>1<<h or shortcut(d-1,R,h) or known(d-1,R,h):return 'fix'
        if i.bit_count()==1 and a>=2 and all(not v or not (j&i) for j,v in enumerate(A)if j!=i):
            if known(d-1,R,h-1) or ways(d-1,R)>1<<(h-1):return 'pair'
    window=1<<(h-1)
    winners=[]
    widths=[i for i in range(1,len(A)) if A[i]]
    full=len(A)-1
    # By a simultaneous permutation of isolated pools with equal widths,
    # one may require nondecreasing queried sizes across such pools.
    same=defaultdict(list)
    for j,i in enumerate(widths):
        if i.bit_count()==1 and all(i==b or not(i&b) for b in widths):same[A[i]].append(j)
    order=[(u,v)for row in same.values()for u,v in zip(row,row[1:])]
    # A query of q unexposed labels gives the maximal miss count
    # among all q-sets, whenever q such labels are available.
    bound=sum(A)
    if total>window:
        for j in range(1,A[0]+1):
            if total-ways(d,(A[0]-j,)+A[1:])>window:
                bound=j-1
                break
    prior=dict((v,u)for u,v in order)
    def rows(row,budget):
        i=len(row)
        if i==len(widths):
            yield row
            return
        least=row[prior[i]] if i in prior else 0
        for value in range(least,1+min(budget,A[widths[i]])):
            yield from rows(row+(value,),budget-value)
    for hit in rows((),bound):
        # If no avoiding word can satisfy every clause, this test is constant.
        support=0
        for i,y in zip(widths,hit):
            if y<A[i]:support|=i
        if support!=full:continue
        if any(not z and all(y>=u for y,u in zip(hit,t))for z,t in winners):continue
        chosen=[0]*len(A)
        for i,y in zip(widths,hit):chosen[i]=y
        rest=tuple(a-y for a,y in zip(A,chosen))[1:]
        for x in range(min(A[0],bound-sum(hit))+1):
            if x and any(x>=z and all(y>=u for y,u in zip(hit,t))for z,t in winners):break
            B=(A[0]-x,)+rest
            m=ways(d,B)
            tries['queries']+=1
            if not m or total-m>window:break
            if m>window or m==total:continue
            P=(x,)+tuple(chosen[1:])
            if known(d,B+P,h-1):
                winners.append((x,hit))
                break
            if known(d,B,h-1):continue
            raise AssertionError((d,A,h,P,B,m,total))
    return 'split'
L={}
D,N=20,56
special={(6, 24): (19, 10), (9, 32): (27, 9), (10, 36): (30, 5), (11, 36): (32, 10), (11, 39): (33, 7), (12, 39): (35, 12), (12, 42): (36, 11), (12, 43): (36, 6), (13, 46): (39, 8), (14, 46): (41, 11), (15, 49): (44, 12), (17, 53): (49, 13)}
def ordinary(n,d):
    h=(comb(n,d)-1).bit_length()
    if d==n-1:return d
    if 0<d<n-1:
        x=L[n-1,d];y=L[n-1,d-1]
        h=max(h,x,1+min(max(x,y),1+y))
    return h
if "proofs" not in globals():
    from pathlib import Path
    import runpy
    proofs=runpy.run_path(str(Path(__file__).with_name("mask280.py")))["proofs"]
for n in range(1,N+1):
    for d in range(min(D,n)+1):
        L[n,d]=ordinary(n,d)
        if (n,d) in proofs:
            for a,b,h,E in proofs[n,d]:
                assert 0<=b<a<=n and all(0<e<1<<a for e in E)
                A=encode(a,E)
                why=prove_hint(b,A,h)
                checked.add((b,h,index(A)))
                tries[why]+=1
                if len(checked)%2500==0:print(len(checked),tries,flush=True)
            assert (d,L[n,d],index((n,))) in checked
            L[n,d]+=1
            if (d,n) in special:print('checked',d,n,L[n,d],tries,flush=True)
print('Verified',len(checked),'states',tries)
targets=[(d,n)for d in range(1,21)for n in range(d+1,14*d//5+1)]
assert all(L[n,d]==n-1 for d,n in targets),[(d,n,L[n,d])for d,n in targets if L[n,d]!=n-1]
assert L[27,9]==25 and L[25,9]==24
print('PASS',len(targets),'pairs 1<=d<=20, d<n, 5*n<=14*d, including M(9,25)=24')
search.cache_clear()
solves.clear()
for (n,d),nodes in proofs.items():
    if n<=43:
        for node in nodes:solves[node]='seed'
root=43,14,39,()
assert search(*root,11)
new=[]
keep(root,new)
for a,b,h,E in new:
    A=encode(a,E)
    why=prove_hint(b,A,h)
    checked.add((b,h,index(A)))
    tries[why]+=1
assert (14,39,index((43,))) in checked
L[43,14]=40
L[44,15]=ordinary(44,15)
assert L[44,15]>=42 and ordinary(45,16)>=44
print('PASS M(16,45)=44',len(new),len(checked),tries)
from fractions import Fraction as F
p=F(391,2000)
def log_lower(x):
 e=0
 while x<1:x*=2;e-=1
 while x>=2:x/=2;e+=1
 D=1<<180
 v=x*D//1;w=-((-x*D)//1)
 for _ in range(60):
    v=v*v//D;w=-((-w*w)//D);e*=2
    if v>=2*D:v//=2;w=(w+1)//2;e+=1
    else:assert w<2*D
 return F(e,2**60)
k=F('.506484237583119');a=F('.354759487355')
for d in (32,48,64):
 g=d*29//16
 if d==32:value=d-k*g+2-a*(1+k*g-29)+log_lower(F('.057'))
 if d==48:value=d-k*g+2-F('.525')+log_lower(F('.038'))
 if d==64:value=d-k*g+2-F('2.122')+log_lower(1/(3*(1+k)*g+1))/2
 assert value>0
 print(d,d+g,value*10**6//1)
~~~

## Separate Lean appendix. The 269/100 cutoff

The following formal calculation gives individual testing optimal at every integer pair 1 ≤ d < n with 100n ≤ 269d. The proof uses an exact decision tree and does not import the analytic results above. Its scope is narrower than the informal 2.70 estimate in [#92](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/92). It draws on the earlier formal work in [#163](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/163), the strategy representation in [#937](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/937) and the other references in its header.

### Reproduction in a separate local checkout

1. Use Lean and Mathlib 4.33.1 and the [biology repository](https://github.com/lefttosolve-bio/left-to-solve-biology/tree/40df138ebc9826807c54e5fa3d291dab0bddc7f5). The Git blob of the unmodified `tools/guard.py` used here is `1b4d0d3c07ab3836a851906d8d565da7bb18ff60`.
2. Use the [proposed statement of ChaloupeMusic, #77](https://github.com/ChaloupeMusic/left-to-solve-biology/blob/560aee9c6245c7d4b80004f2e88e91a8d017b565/Statements/group-testing-hu-hwang-wang-cutoff.lean). For the local test replace only its first line, `import Mathlib`, with the three imports below. Leave every subsequent byte, including the blank line, unchanged. Its declaration has the prescribed `sorry` placeholder. No such placeholder appears in the proof.
3. Save the proof listing as `proofs/group-testing-hu-hwang-wang-cutoff.lean`. Use UTF-8 and LF with the terminal newline included in each Lean file. The local test used a prebuilt dependency subset and single-threaded elaboration. It reported precisely propext, Classical.choice and Quot.sound for the proof. No merged statement, ordinary CI timing or official acceptance is inferred.

~~~lean
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Rat.Init
~~~

~~~sh
set -e
export LEAN_NUM_THREADS=1
f=group-testing-hu-hwang-wang-cutoff
sha256sum -c <<'DIGESTS'
ef4e92db5e66f080e48a10b8e6c806d61ed2b0ef7726adeba4c04db8f05a17c4  Statements/group-testing-hu-hwang-wang-cutoff.lean
ca7c3788e17bf429a76c05e28e27041c06f4df6fe7f314137c25129b81556597  proofs/group-testing-hu-hwang-wang-cutoff.lean
DIGESTS
python3 -I tools/guard.py --timeout 1800 Statements/$f.lean
lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false -o Statements/$f.olean Statements/$f.lean
LEAN_PATH="$PWD:$LEAN_PATH" python3 -I tools/guard.py --timeout 1800 proofs/$f.lean
~~~

### Proof listing

~~~lean
import Statements.«group-testing-hu-hwang-wang-cutoff»

/-!
Exact minimax theorem for noiseless adaptive OR testing.

For 1 ≤ d < n and 100*n ≤ 269*d, there is
a strategy of height n−1 and every strategy identifying every possible
d-set has height at least n−1. The exact type Strategy and its two
operations are from the proposed specification in biology PR #937
(@NickPlaysCrypto). This proves the positive-ratio direction only.

References for the elementary diagonal lower bound and positive-pair
simulation include Hu–Hwang–Wang, Leu, Allemann, and biology PRs
https://github.com/lefttosolve-bio/left-to-solve-biology/pull/277
https://github.com/lefttosolve-bio/left-to-solve-biology/pull/360
The product-block tail and finite obstruction approach follow
https://github.com/lefttosolve-bio/left-to-solve-biology/pull/163
at b22b3a6d6f4d0fc60206c9149978328492a3676a (cutoff 133/50).
No corresponding lower theorem is imported. The lemma two_query
checks the second negative answer after a first positive, using
two sliding binomial windows and the positive-pair simulation.
The disjoint-triple recurrence examines all residual widths. The
cluster continuation allows two intersecting pools, enumerating all
legal residual widths and checking both branches by leaf capacity.
See also the finite-prefix idea in biology PR #92 at
https://github.com/lefttosolve-bio/left-to-solve-biology/pull/92 .
The present witness is weaker than that 2.70 paper claim.
-/

set_option maxHeartbeats 5000000
/- Hu–Hwang–Wang cutoff conjecture, refutation alternative.
https://lefttosolve.com/biology/p/group-testing-hu-hwang-wang-cutoff
A test is an arbitrary subset, with the negative branch taken exactly for
disjointness. The unknown set has the specified cardinality. The strategy
must recover every such set using at most n - 2 tests on every path.
Written by @NickPlaysCrypto with Codex assistance. -/

namespace GroupCutoff

/-- A leaf identifies a subset. A test branches on whether its pool hits the positives. -/
inductive Strategy (n : ℕ)
  | leaf (guess : Finset (Fin n))
  | test (pool : Finset (Fin n)) (negative positive : Strategy n)

namespace Strategy

def result {n : ℕ} (s : Strategy n) (positives : Finset (Fin n)) : Finset (Fin n) :=
  match s with
  | .leaf guess => guess
  | .test pool no yes =>
    if Disjoint positives pool then no.result positives else yes.result positives

def height {n : ℕ} : Strategy n → ℕ
  | .leaf _ => 0
  | .test _ no yes => max no.height yes.height + 1

end Strategy
end GroupCutoff
/-!
A noiseless adaptive OR query tree. The cost is the maximum root-to-leaf
depth. Transcripts must be injective on all inputs with exactly d marks.
Pools are lists. Their answer depends only on which labels occur.
-/
namespace BinaryOR


abbrev Input (α : Type) := α → Bool

def mass {α : Type} (w : Input α) : List α → Nat
  | [] => 0
  | x :: xs => (w x).toNat + mass w xs

def agree {α : Type} (w v : Input α) : List α → Prop
  | [] => True
  | x :: xs => w x = v x ∧ agree w v xs

theorem mass_append {α : Type} (w : Input α) (xs ys : List α) :
    mass w (xs ++ ys) = mass w xs + mass w ys := by
  induction xs <;> simp_all [mass, Nat.add_assoc]

theorem agree_append {α : Type} (w v : Input α) (xs ys : List α) :
    agree w v (xs ++ ys) ↔ agree w v xs ∧ agree w v ys := by
  induction xs <;> simp_all [agree, and_assoc]

theorem agree_iff {α : Type} (w v : Input α) (xs : List α) :
    agree w v xs ↔ ∀ x ∈ xs, w x = v x := by
  induction xs <;> simp_all [agree]

theorem no_marks {α : Type} (w : Input α) (xs : List α) :
    mass w xs = 0 ↔ ∀ x ∈ xs, w x = false := by
  induction xs <;> simp_all [mass]

theorem agree_zero {α : Type} {w v : Input α} {xs : List α}
    (hw : mass w xs = 0) (hv : mass v xs = 0) : agree w v xs :=
  (agree_iff ..).mpr fun i hi => ((no_marks ..).mp hw i hi).trans
    ((no_marks ..).mp hv i hi).symm

theorem bit_inj {a b : Bool} (h : a.toNat = b.toNat) : a = b := by
  cases a <;> cases b <;> simp_all

theorem bit_le (a : Bool) : a.toNat ≤ 1 := by
  cases a <;> decide

inductive Tree (α : Type)
  | leaf
  | ask (pool : List α) (miss hit : Tree α)

def Tree.depth {α : Type} : Tree α → Nat
  | .leaf => 0
  | .ask _ l r => max l.depth r.depth + 1

def Tree.trace {α : Type} (w : Input α) : Tree α → List Bool
  | .leaf => []
  | .ask q l r => if mass w q = 0 then false :: l.trace w else true :: r.trace w

/-- The tree distinguishes inputs in P up to the output relation R. -/
def Solves {α : Type} (P : Input α → Prop) (R : Input α → Input α → Prop) (budget : Nat) :=
  ∃ τ : Tree α, τ.depth ≤ budget ∧
    ∀ w v, P w → P v → τ.trace w = τ.trace v → R w v

/-- The ordinary group-testing upper bound, with exact weight d on Fin n. -/
def Bound (d n budget : Nat) :=
  Solves (fun w : Input (Fin n) => mass w (List.ofFn id) = d) Eq budget

namespace Solves

theorem leaf {α : Type} {b : Nat} {P : Input α → Prop} {R : Input α → Input α → Prop} (h : ∀ w v, P w → P v → R w v) : Solves P R b :=
  ⟨.leaf, Nat.zero_le _, fun w v hw hv _ => h w v hw hv⟩

theorem mono {α : Type} {b c : Nat} {P : Input α → Prop} {R : Input α → Input α → Prop} (h : Solves P R b) (hbc : b ≤ c) : Solves P R c := by
  obtain ⟨τ, hτ, hsep⟩ := h
  exact ⟨τ, Nat.le_trans hτ hbc, hsep⟩

theorem project {α : Type} {b : Nat} {P Q : Input α → Prop} {R S : Input α → Input α → Prop} (h : Solves Q S b)
    (pre : ∀ w, P w → Q w)
    (post : ∀ w v, P w → P v → S w v → R w v) : Solves P R b := by
  obtain ⟨τ, hτ, hsep⟩ := h
  exact ⟨τ, hτ, fun w v hw hv e => post w v hw hv (hsep w v (pre w hw) (pre v hv) e)⟩

theorem ask {α : Type} {b : Nat} {P : Input α → Prop} {R : Input α → Input α → Prop} (q : List α)
    (l : Solves (fun w => P w ∧ mass w q = 0) R b)
    (r : Solves (fun w => P w ∧ 0 < mass w q) R b) : Solves P R (b+1) := by
  obtain ⟨lt, hl, sl⟩ := l
  obtain ⟨rt, hr, sr⟩ := r
  refine ⟨.ask q lt rt, ?_, ?_⟩
  · simp only [Tree.depth]
    omega
  · intro w v hw hv eq
    by_cases ew : mass w q = 0 <;> by_cases ev : mass v q = 0 <;>
      simp [Tree.trace, ew, ev] at eq
    · exact sl w v ⟨hw, ew⟩ ⟨hv, ev⟩ eq
    · exact sr w v ⟨hw, Nat.pos_of_ne_zero ew⟩ ⟨hv, Nat.pos_of_ne_zero ev⟩ eq

theorem item {α : Type} {b : Nat} {P : Input α → Prop} {R : Input α → Input α → Prop} (x : α)
    (l : Solves (fun w => P w ∧ (w x).toNat = 0) R b)
    (r : Solves (fun w => P w ∧ (w x).toNat = 1) R b) : Solves P R (b+1) := by
  apply ask [x]
  · exact l.project (fun w h => ⟨h.1, by simpa only [mass, Nat.add_zero] using h.2⟩)
      (fun _ _ _ _ e => e)
  · refine r.project (fun w h => ⟨h.1, ?_⟩) (fun _ _ _ _ e => e)
    have := bit_le (w x)
    have hp := h.2
    simp only [mass, Nat.add_zero] at hp
    omega

end Solves

abbrev Block (α : Type) := α × α × α

def flat {α : Type} : List (Block α) → List α
  | [] => []
  | (x,y,z) :: ts => x :: y :: z :: flat ts

def positive {α : Type} (w : Input α) : List (Block α) → Prop
  | [] => True
  | (x,y,z) :: ts => 0 < mass w [x,y,z] ∧ positive w ts

theorem length_flat {α : Type} (ts : List (Block α)) : (flat ts).length = 3*ts.length := by
  induction ts with
  | nil => rfl
  | cons tr ts ih =>
    obtain ⟨x,y,z⟩ := tr
    simp only [flat, List.length_cons, ih]
    omega

def Good {α : Type} (d : Nat) (xs : List α) (ts : List (Block α)) (w : Input α) :=
  mass w xs + mass w (flat ts) = d ∧ positive w ts

def Same {α : Type} (xs : List α) (ts : List (Block α)) (w v : Input α) :=
  agree w v xs ∧ agree w v (flat ts)

/-- A residual upper bound. The n positions consist of free labels and t
positive triples. Arbitrary relabellings are allowed, including repeated
labels, since the proof counts positions and need not assume independence. -/
def Can (d n t budget : Nat) :=
  ∀ {α : Type} (xs : List α) (ts : List (Block α)),
    xs.length + 3*ts.length = n → ts.length = t →
    Solves (Good d xs ts) (Same xs ts) budget

theorem Can.bound {d n b : Nat} (h : Can d n 0 b) : Bound d n b := by
  have s := h (List.ofFn (id : Fin n → Fin n)) [] (by simp) rfl
  refine s.project ?_ ?_
  · intro w hw
    simpa [Good, flat, mass, positive] using hw
  · intro w v _ _ eq
    funext i
    exact (agree_iff ..).mp eq.1 i (List.mem_ofFn.mpr ⟨i, rfl⟩)

theorem Can.mono {d n t b c : Nat} (h : Can d n t b) (hbc : b ≤ c) : Can d n t c :=
  fun xs ts hn ht => (h xs ts hn ht).mono hbc

end BinaryOR

namespace BinaryOR

/-- Omit any known zero labels and rename the others. -/
def pull {α β : Type} (f : β → Option α) (w : Input α) (x : β) : Bool :=
  match f x with
  | none => false
  | some y => w y

def Tree.relabel {α β : Type} (f : β → Option α) : Tree β → Tree α
  | .leaf => .leaf
  | .ask q l r => .ask (q.filterMap f) (l.relabel f) (r.relabel f)

theorem pull_mass {α β : Type} (f : β → Option α) (w : Input α) (q : List β) :
    mass (pull f w) q = mass w (q.filterMap f) := by
  induction q with
  | nil => rfl
  | cons x qs ih =>
    cases h : f x <;> simp [List.filterMap, mass, pull, h, ih]

theorem Tree.relabel_depth {α β : Type} (f : β → Option α) (τ : Tree β) :
    (τ.relabel f).depth = τ.depth := by
  induction τ <;> simp_all [relabel, depth]

theorem Tree.relabel_trace {α β : Type} (f : β → Option α) (τ : Tree β) (w : Input α) :
    (τ.relabel f).trace w = τ.trace (pull f w) := by
  induction τ <;> simp_all [relabel, trace, pull_mass]

theorem Solves.simulate {α β : Type} {b : Nat} {P : Input α → Prop} {Q : Input β → Prop}
    {R : Input α → Input α → Prop} {S : Input β → Input β → Prop}
    (h : Solves Q S b) (f : β → Option α)
    (pre : ∀ w, P w → Q (pull f w))
    (post : ∀ w v, S (pull f w) (pull f v) → R w v) : Solves P R b := by
  obtain ⟨τ, hτ, sep⟩ := h
  refine ⟨τ.relabel f, by rwa [Tree.relabel_depth], ?_⟩
  intro w v hw hv e
  rw [Tree.relabel_trace, Tree.relabel_trace] at e
  exact post w v (sep _ _ (pre w hw) (pre v hv) e)

theorem Bound.can {d n b : Nat} (h : Bound d n b) : Can d n 0 b := by
  intro α xs ts hn ht
  have ht0 := List.eq_nil_of_length_eq_zero ht
  subst ts
  simp at hn
  subst n
  let f : Fin xs.length → Option α := fun i => some xs[i.val]
  have hf : (List.ofFn id).filterMap f = xs := by
    change List.filterMap (some ∘ fun i : Fin xs.length => xs[i.val]) _ = _
    rw [List.filterMap_eq_map, List.map_ofFn]
    exact List.ofFn_getElem
  refine Solves.simulate h f ?_ ?_
  · intro w hw
    rw [pull_mass, hf]
    simpa [Good, flat, mass, positive] using hw
  · intro w v e
    refine ⟨(agree_iff ..).mpr ?_, trivial⟩
    intro x hx
    obtain ⟨i, hi, rfl⟩ := List.mem_iff_getElem.mp hx
    exact congrFun e ⟨i, hi⟩

theorem Can.pad {d n b : Nat} (h : Can d (n+1) 0 b) : Can d n 0 b := by
  intro α xs ts hn ht
  have ht0 := List.eq_nil_of_length_eq_zero ht
  subst ts
  have s := h (none :: xs.map some) [] (by simpa using hn) rfl
  refine s.simulate id ?_ ?_
  · intro w hw
    simp [Good, flat, mass, positive, pull_mass, pull] at hw ⊢
    exact hw
  · intro w v e
    refine ⟨(agree_iff ..).mpr ?_, trivial⟩
    intro x hx
    exact (agree_iff ..).mp e.1 (some x) (by simp [hx])

end BinaryOR
namespace BinaryOR

theorem scanList {α : Type} (xs : List α) (d : Nat) :
    Solves (fun w => mass w xs = d) (fun w v => agree w v xs) (xs.length - 1) := by
  induction xs generalizing d with
  | nil => exact Solves.leaf (fun _ _ _ _ => trivial)
  | cons x xs ih =>
    cases xs with
    | nil =>
      apply Solves.leaf
      intro w v hw hv
      simp only [mass, Nat.add_zero] at hw hv
      exact ⟨bit_inj (hw.trans hv.symm), trivial⟩
    | cons y ys =>
      simp only [List.length_cons, Nat.succ_sub_one]
      apply Solves.item x
      · refine (ih d).project ?_ ?_
        · rintro w ⟨hw,hx⟩
          simpa only [mass, hx, Nat.zero_add] using hw
        · exact fun _ _ hw hv e => ⟨bit_inj (hw.2.trans hv.2.symm), e⟩
      · refine (ih (d-1)).project ?_ ?_
        · rintro w ⟨hw,hx⟩
          rw [mass, hx] at hw
          omega
        · exact fun _ _ hw hv e => ⟨bit_inj (hw.2.trans hv.2.symm), e⟩

theorem Can.scan {d n t : Nat} : Can d n t (n-1) := by
  intro α xs ts hn _
  have s := scanList (xs ++ flat ts) d
  rw [List.length_append, length_flat, hn] at s
  exact s.project (fun w h => (mass_append w _ _).trans h.1)
    (fun w v _ _ e => (agree_append w v _ _).mp e)

end BinaryOR
/-! A small checker for lower bounds on positive-clause hitting sets.
It certifies forced values used by the strategy DAG. -/
namespace BinaryOR.Cover

abbrev Pool := List Nat
abbrev Edges := List Pool
abbrev Word := Input Nat

def Hits (w : Word) (E : Edges) : Prop :=
  ∀ e ∈ E, ∃ x ∈ e, w x = true

def Covered (xs : Pool) (E : Edges) : Prop :=
  ∀ e ∈ E, e ⊆ xs

def avoid (zs : Pool) (E : Edges) : Edges :=
  E.map fun e => e.filter fun x => !(zs.contains x)

def dropHit (x : Nat) (E : Edges) : Edges :=
  E.filter fun e => !(e.contains x)

theorem mass_perm {α : Type} (w : Input α) {xs ys : List α} (h : xs.Perm ys) :
    mass w xs = mass w ys := by
  induction h with
  | nil => rfl
  | cons i _ ih => simp only [mass, ih]
  | swap x y l => simp only [mass]; omega
  | trans _ _ ih jh => exact ih.trans jh


theorem avoid_hits {zs : Pool} {E : Edges} {w : Word} (hp : Hits w E) (hz : ∀ i ∈ zs, w i = false) :
    Hits w (avoid zs E) := by
  intro e he
  obtain ⟨a,ha,rfl⟩ := List.mem_map.mp he
  obtain ⟨i,hi,wi⟩ := hp a ha
  have hn : i ∉ zs := by
    intro h
    have := hz i h
    simp [wi] at this
  exact ⟨i,List.mem_filter.mpr ⟨hi,by simp [hn]⟩,wi⟩

theorem avoid_covered {xs : Pool} {E : Edges} (hz : Pool) (hc : Covered xs E) : Covered xs (avoid hz E) := by
  intro e he i hi
  obtain ⟨a,ha,rfl⟩ := List.mem_map.mp he
  exact hc a ha (List.mem_filter.mp hi).1

theorem drop_hits {E : Edges} {w : Word} {x : Nat} (hp : Hits w E) : Hits w (dropHit x E) :=
  fun e he => hp e (List.mem_filter.mp he).1

theorem drop_covered {xs : Pool} {E : Edges} {x : Nat} (hc : Covered xs E) : Covered (xs.erase x) (dropHit x E) := by
  intro e he i hi
  obtain ⟨h,hx⟩ := List.mem_filter.mp he
  have ne : i ≠ x := by
    intro ee
    subst i
    simp [hi] at hx
  exact (List.mem_erase_of_ne ne).mpr (hc e h hi)

theorem mass_erase {xs : Pool} {w : Word} {x : Nat} (hx : x ∈ xs) (wx : w x = true) :
    mass w xs = 1 + mass w (xs.erase x) := by
  rw [mass_perm w (List.perm_cons_erase hx),mass,wx]
  rfl

/-- A false result rules out every hitting set of cardinality at most d.
Each branch spends a mark from the head clause and removes all clauses hit. -/
def possible : Nat → Edges → Bool
  | _, [] => true
  | 0, _::_ => false
  | d+1, e::es => e.any fun x => possible d (dropHit x es)

theorem possible_ok {xs : Pool} {E : Edges} {w : Word} {d : Nat} (h : mass w xs ≤ d) (hc : Covered xs E) (hp : Hits w E) :
    possible d E = true := by
  induction d generalizing xs E with
  | zero =>
    cases E with
    | nil => rfl
    | cons e es =>
      obtain ⟨i,hi,wi⟩ := hp e (by simp)
      have he := mass_erase (hc e (by simp) hi) wi
      omega
  | succ d ih =>
    cases E with
    | nil => rfl
    | cons e es =>
      obtain ⟨i,hi,wi⟩ := hp e (by simp)
      have he := mass_erase (hc e (by simp) hi) wi
      rw [possible]
      refine List.any_eq_true.mpr ⟨i,hi,ih (xs:=xs.erase i) (by omega) ?_ ?_⟩
      · exact drop_covered (fun a ha => hc a (List.mem_cons_of_mem _ ha))
      · exact drop_hits (fun a ha => hp a (List.mem_cons_of_mem _ ha))

def forceOne (d : Nat) (E : Edges) (i : Nat) :=
  E.contains [i] || !(possible d (avoid [i] E))

def forceZero (d : Nat) (E : Edges) (i : Nat) :=
  d == 0 || !(possible (d-1) (dropHit i E))

theorem forceOne_ok {xs : Pool} {E : Edges} {w : Word} {d x : Nat} (h : mass w xs = d) (hc : Covered xs E) (hp : Hits w E)
    (test : forceOne d E x = true) : w x = true := by
  rcases Bool.or_eq_true_iff.mp test with h1|h2
  · obtain ⟨i,hi,wi⟩ := hp [x] (List.contains_iff_mem.mp h1)
    simpa [List.mem_singleton.mp hi] using wi
  · cases hx : w x with
    | true => rfl
    | false =>
      have a : ∀ i ∈ [x], w i = false := by simp [hx]
      have := possible_ok (Nat.le_of_eq h) (avoid_covered [x] hc) (avoid_hits hp a)
      simp [this] at h2

theorem forceZero_ok {xs : Pool} {E : Edges} {w : Word} {d x : Nat} (h : mass w xs = d) (hc : Covered xs E) (hp : Hits w E)
    (hx : x ∈ xs) (test : forceZero d E x = true) : w x = false := by
  cases wx : w x with
  | false => rfl
  | true =>
    have := mass_erase hx wx
    have hd : d ≠ 0 := by omega
    have ev := possible_ok (xs:=xs.erase x) (d:=d-1) (w:=w) (by omega)
      (drop_covered hc) (drop_hits hp)
    simp [forceZero,hd,ev] at test

end BinaryOR.Cover

/-! Checked state relabellings. All tests are closed equalities in the kernel. -/
namespace BinaryOR.Cover

structure State where
  n : Nat
  d : Nat
  edges : Edges

structure Link where
  ones : Pool
  zeros : Pool
  keep : Pool

def State.pre (A : State) (w : Word) : Prop :=
  mass w (List.range A.n) = A.d ∧ Hits w A.edges

def State.out (A : State) (w v : Word) : Prop := agree w v (List.range A.n)

def Witness (A : State) (b : Nat) := Solves A.pre A.out b

def localName (xs : Pool) (i : Nat) := xs[i]?.getD 0

/-- A verified edge may weaken the constraints. It can delete only positions
whose value is forced. All remaining positions are mapped bijectively. -/
def check (A : State) (neg : Pool) (E : Edges) (B : State) (p : Link) : Bool :=
  let F := avoid neg E
  decide ((p.ones ++ p.zeros ++ p.keep).Perm (List.range A.n)) &&
  (p.keep.length == B.n) &&
  (p.ones.length+B.d == A.d) &&
  (F.all fun e => e.all fun x => decide (x < A.n)) &&
  (p.ones.all (forceOne A.d F)) &&
  (p.zeros.all fun x => neg.contains x || forceZero A.d F x) &&
  (B.edges.all fun e => F.any fun a =>
    a.all fun x => p.zeros.contains x || (e.map (localName p.keep)).contains x)


theorem mass_full {α : Type} {xs : List α} {u : Input α} (h : ∀ x ∈ xs, u x = true) : mass u xs = xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rw [mass, h x (by simp), ih (fun y hy => h _ (List.mem_cons_of_mem _ hy))]
    simp [Nat.add_comm]

theorem localName_range (ys : Pool) :
    (List.range ys.length).map (localName ys) = ys := by
  apply List.ext_getElem (by simp)
  intro i hi hj
  simp [List.getElem_map,List.getElem_range, localName, List.getElem?_eq_getElem hj]

theorem localName_mass {w : Word} (ys : Pool) :
    mass (pull (some ∘ localName ys) w) (List.range ys.length) = mass w ys := by
  rw [pull_mass, List.filterMap_eq_map, localName_range]

def Parent (A : State) (neg : Pool) (E : Edges) (w : Word) : Prop :=
  mass w (List.range A.n) = A.d ∧ Hits w E ∧ ∀ i ∈ neg, w i = false

theorem link_ok {A B : State} {p : Link} {E : Edges} {neg : Pool} {b : Nat} (test : check A neg E B p = true) (h : Witness B b) :
    Solves (Parent A neg E) A.out b := by
  let F := avoid neg E
  simp only [check, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq,
    List.all_eq_true, List.any_eq_true, Bool.or_eq_true_iff, List.contains_iff_mem] at test
  obtain ⟨⟨⟨⟨⟨⟨perm, len⟩,wt⟩,sub⟩,ones⟩,zeros⟩,edges⟩ := test
  have cov : Covered (List.range A.n) F := by
    intro e he i hi
    exact List.mem_range.mpr (sub e he i hi)
  have checkbits : ∀ u, Parent A neg E u →
      (∀ i ∈ p.ones, u i = true) ∧ (∀ i ∈ p.zeros, u i = false) := by
    rintro u ⟨hu,hit,miss⟩
    have hp := avoid_hits hit miss
    refine ⟨fun i hi => forceOne_ok hu cov hp (ones i hi),?_⟩
    intro i hi
    rcases zeros i hi with hx|hx
    · exact miss i hx
    have hi' : i ∈ List.range A.n := perm.mem_iff.mp (by simp [hi])
    exact forceZero_ok hu cov hp hi' hx
  have pre : ∀ u, Parent A neg E u → B.pre (pull (some ∘ localName p.keep) u) := by
    intro u hu
    obtain ⟨o,z⟩ := checkbits u hu
    constructor
    · have mm := (mass_perm u perm).trans hu.1
      rw [mass_append,mass_append,mass_full o,(no_marks ..).mpr z] at mm
      rw [← len, localName_mass]
      omega
    · intro e he
      obtain ⟨a,ha,inc⟩ := edges e he
      obtain ⟨i,hi,wi⟩ := avoid_hits hu.2.1 hu.2.2 a ha
      rcases inc i hi with hz|hm
      · have := z i hz
        simp [wi] at this
      · obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hm
        exact ⟨j,hj,wi⟩
  obtain ⟨τ, ht, sep⟩ := h
  let f := some ∘ localName p.keep
  refine ⟨τ.relabel f, by rwa [Tree.relabel_depth], ?_⟩
  intro u v hu hv tr
  obtain ⟨ou,zu⟩ := checkbits u hu
  obtain ⟨ov,zv⟩ := checkbits v hv
  rw [Tree.relabel_trace, Tree.relabel_trace] at tr
  have eq := sep _ _ (pre u hu) (pre v hv) tr
  apply (agree_iff ..).mpr
  intro i hi
  have mem := perm.mem_iff.mpr hi
  simp only [List.mem_append] at mem
  rcases mem with (ho|hz)|hk
  · exact (ou _ ho).trans (ov _ ho).symm
  · exact (zu _ hz).trans (zv _ hz).symm
  · rw [← localName_range p.keep, len] at hk
    obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hk
    exact (agree_iff ..).mp eq j hj

end BinaryOR.Cover

namespace BinaryOR.Cover

theorem scan {A : State} {b : Nat} (h : A.n-1 ≤ b) : Witness A b := by
  have s := scanList (List.range A.n) A.d
  rw [List.length_range] at s
  exact (s.mono h).project (fun _ hw => hw.1) (fun _ _ _ _ e => e)

theorem query {A B C : State} {b c k : Nat} (q : Pool) (l r : Link) (hl : Witness B b) (hr : Witness C c)
    (lo : check A q A.edges B l = true) (hi : check A [] (q::A.edges) C r = true)
    (budget : max b c + 1 ≤ k) : Witness A k := by
  have sl := link_ok lo hl
  have sr := link_ok hi hr
  apply Solves.mono (b:=max b c+1) _ budget
  apply Solves.ask q
  · refine (sl.mono (Nat.le_max_left _ _)).project ?_ (fun _ _ _ _ e => e)
    exact fun w hw => ⟨hw.1.1,hw.1.2,(no_marks w q).mp hw.2⟩
  · refine (sr.mono (Nat.le_max_right _ _)).project ?_ (fun _ _ _ _ e => e)
    rintro w ⟨⟨h,hit⟩,pos⟩
    refine ⟨h,?_,by simp⟩
    intro e he
    rcases List.mem_cons.mp he with eq|he
    · subst e
      apply Classical.byContradiction
      intro bad
      have empty : mass w q = 0 := by
        apply (no_marks w q).mpr
        intro i hi
        cases wi : w i with
        | false => rfl
        | true => exact False.elim (bad ⟨i,hi,wi⟩)
      omega
    · exact hit e he

theorem root {b d n : Nat} (h : Witness ⟨n,d,[]⟩ b) : Bound d n b := by
  cases n with
  | zero =>
    apply Solves.leaf
    intro w v _ _
    funext i
    exact Fin.elim0 i
  | succ n =>
    let xs := List.ofFn (id : Fin (n+1) → Fin (n+1))
    let g (i : Nat) := xs[i]?.getD 0
    let f := some ∘ g
    have len : xs.length = n+1 := by simp [xs]
    have map : (List.range (n+1)).filterMap f = xs := by
      rw [List.filterMap_eq_map]
      apply List.ext_getElem (by simp [len])
      intro i hi hj
      simp [g, List.getElem?_eq_getElem hj]
    refine Solves.simulate h f ?_ ?_
    · intro w hw
      refine ⟨?_, by simp [Hits]⟩
      change mass (pull f w) (List.range (n+1)) = d
      rw [pull_mass,map]
      exact hw
    · intro w v eq
      funext i
      have y : f i.val = some i := by
        simp only [f, Function.comp_apply, g, List.getElem?_eq_getElem (show i.val < xs.length from by omega)]
        unfold xs; rw [List.getElem_ofFn]; rfl
      have e := (agree_iff ..).mp eq i.val (List.mem_range.mpr i.isLt)
      simpa [pull,y] using e

end BinaryOR.Cover
/-! Saving one test when two labels have identical positive constraints. -/
namespace BinaryOR.Twins

theorem empty_trace {α : Type} {τ : Tree α} (h : τ.depth = 0) (u : Input α) : τ.trace u = [] := by
  cases τ <;> simp_all [Tree.depth,Tree.trace]


def exchange {α : Type} [DecidableEq α] (x y i : α) : α := if i = x then y else if i = y then x else i

def swap {α : Type} [DecidableEq α] (x y : α) (w : Input α) : Input α := fun i => w (exchange x y i)

theorem undo {α : Type} [DecidableEq α] (x y : α) (w : Input α) : swap x y (swap x y w) = w := by
  funext i
  by_cases a : i = x
  · subst i
    by_cases c : y = x
    · subst y; simp [swap,exchange]
    · simp [swap,exchange,c]
  by_cases b : i = y
  · subst i; simp [swap,exchange,a]
  simp [swap,exchange,a,b]

theorem swapped_y {α : Type} [DecidableEq α] (x y : α) (w : Input α) : swap x y w y = w x := by
  by_cases e : y = x
  · subst y; simp [swap,exchange]
  simp [swap,exchange,e]

theorem swapped_query {α : Type} [DecidableEq α] {x y : α} {w : Input α} {q : List α} (hx : x ∉ q) (hy : y ∉ q) :
    mass (swap x y w) q = 0 ↔ mass w q = 0 := by
  rw [no_marks,no_marks]
  have eq : ∀ i ∈ q, swap x y w i = w i := by
    intro i hi
    have nx : i ≠ x := by intro e; exact hx (e ▸ hi)
    have ny : i ≠ y := by intro e; exact hy (e ▸ hi)
    simp [swap,exchange,nx,ny]
  exact ⟨fun h i hi => (eq i hi).symm.trans (h i hi),
    fun h i hi => (eq i hi).trans (h i hi)⟩

/-- A repair keeps all earlier answers on queries avoiding the two labels. -/
def Between {α : Type} [DecidableEq α] (x y : α) (w v u : Input α) :=
  ∀ q : List α, x ∉ q → y ∉ q →
    (mass w q = 0 ↔ mass v q = 0) → (mass u q = 0 ↔ mass w q = 0)

/-- The second closure property protects the path on which both labels are
marked and the tree never tests either one individually. -/
structure Closed {α : Type} [DecidableEq α] (x y : α) (P : Input α → Prop) : Prop where
  symmetry : ∀ w, P w → w x = true → P (swap x y w)
  repair : ∀ w v, P w → P v → w x = true → v x = true →
    w y = true → v y = true → w ≠ v →
    ∃ u, P u ∧ u x = true ∧ u y = false ∧ Between x y w v u

theorem Closed.restrict {α : Type} [DecidableEq α] {x y : α} {P : Input α → Prop} (h : Closed x y P) {q : List α}
    (hx : x ∉ q) (hy : y ∉ q)
    (R : Input α → Prop) (hr : ∀ u v, (mass u q = 0 ↔ mass v q = 0) → (R u ↔ R v))
    (hr' : ∀ u v, R u → R v → (mass u q = 0 ↔ mass v q = 0)) :
    Closed x y (fun u => P u ∧ R u) where
  symmetry w hw wx :=
    ⟨h.symmetry w hw.1 wx, (hr _ _ (swapped_query hx hy)).mpr hw.2⟩
  repair w v hw hv wx vx wy vy e := by
    obtain ⟨u,hu,a,c,d⟩ := h.repair w v hw.1 hv.1 wx vx wy vy e
    exact ⟨u,⟨hu,(hr _ _ (d q hx hy (hr' _ _ hw.2 hv.2))).mpr hw.2⟩,a,c,d⟩

theorem save {α : Type} [DecidableEq α] {x y : α} {b : Nat} {P : Input α → Prop} (τ : Tree α) (pair : Closed x y P) (height : τ.depth ≤ b)
    (sep : ∀ w v, P w → P v → τ.trace w = τ.trace v → w = v) :
    Solves (fun w => P w ∧ w x = true) Eq (b-1) := by
  induction τ generalizing P b with
  | leaf => exact Solves.leaf (fun u v h k => sep u v h.1 k.1 rfl)
  | ask q l r il ir =>
    rw [Tree.depth] at height
    have right : Solves (fun w => P w ∧ 0 < mass w q) Eq (b-1) := by
      refine ⟨r,by omega,?_⟩
      rintro w v ⟨hw,hq⟩ ⟨hv,kq⟩ e
      exact sep w v hw hv (by simp [Tree.trace,Nat.ne_of_gt hq,Nat.ne_of_gt kq,e])
    have positive : ∀ u : Input α, ∀ i ∈ q, u i = true → 0 < mass u q := by
      intro u i hi e
      apply Nat.pos_of_ne_zero
      intro z
      have := (no_marks ..).mp z i hi
      simp [e] at this
    by_cases hx : x ∈ q
    · exact right.project (fun u h => ⟨h.1,positive u x hx h.2⟩) (fun _ _ _ _ e => e)
    by_cases hy : y ∈ q
    · refine right.simulate (some ∘ exchange x y) ?_ ?_
      · rintro u ⟨hu,wx⟩
        change P (swap x y u) ∧ 0 < mass (swap x y u) q
        exact ⟨pair.symmetry u hu wx,positive _ y hy ((swapped_y ..).trans wx)⟩
      · intro u v e
        change swap x y u = swap x y v at e
        exact (undo x y u).symm.trans ((congrArg (swap x y) e).trans (undo x y v))
    by_cases finalStep : b ≤ 1
    · have both : ∀ u, P u → u x = true → u y = true := by
        intro u hu ux
        have eq : u = swap x y u := by
          apply sep u _ hu (pair.symmetry u hu ux)
          simp only [Tree.trace,empty_trace (τ:=l) (by omega),empty_trace (τ:=r) (by omega),
            swapped_query hx hy]
        exact (congrFun eq y).trans ((swapped_y ..).trans ux)
      apply Solves.leaf
      rintro u v ⟨hu,ux⟩ ⟨hv,vx⟩
      by_cases e : u = v
      · exact e
      obtain ⟨a,ha,ax,ay,_⟩ := pair.repair u v hu hv ux vx (both u hu ux) (both v hv vx) e
      have := both a ha ax
      simp [ay] at this
    have lc := pair.restrict hx hy (fun w => mass w q = 0)
      (fun _ _ h => h) (fun _ _ h k => by simp [h,k])
    have rc := pair.restrict hx hy (fun w => 0 < mass w q)
      (fun _ _ h => by omega) (fun _ _ h k => by omega)
    have a := il lc (b:=b-1) (by omega) (by
      rintro w v ⟨hw,hq⟩ ⟨hv,kq⟩ e
      exact sep w v hw hv (by simp only [Tree.trace,hq,kq,if_true,e]))
    have c := ir rc (b:=b-1) (by omega) (by
      rintro w v ⟨hw,hq⟩ ⟨hv,kq⟩ e
      exact sep w v hw hv (by simp [Tree.trace,Nat.ne_of_gt hq,Nat.ne_of_gt kq,e]))
    rw [show b-1 = b-1-1+1 by omega]
    apply Solves.ask q
    · exact a.project (fun _ h => ⟨⟨h.1.1,h.2⟩,h.1.2⟩) (fun _ _ _ _ e => e)
    · exact c.project (fun _ h => ⟨⟨h.1.1,h.2⟩,h.1.2⟩) (fun _ _ _ _ e => e)

theorem transfer {α : Type} [DecidableEq α] {x y : α} {b : Nat} {P : Input α → Prop} (pair : Closed x y P) (h : Solves P Eq b) :
    Solves (fun w => P w ∧ w x = true) Eq (b-1) := by
  obtain ⟨τ,ht,sep⟩ := h
  exact save τ pair ht sep

end BinaryOR.Twins

namespace BinaryOR.Twins
open Cover


/-- Exact weight on a finite label set, required positive clauses and
fixed zero values outside the label set. -/
def Family (xs : Pool) (d : Nat) (E : Edges) (w : Word) :=
  mass w xs = d ∧ Hits w E ∧ ∀ i, i ∉ xs → w i = false

def SameIncidence (xs : Pool) (E : Edges) (x y : Nat) :=
  x ≠ y ∧ x ∈ xs ∧ y ∈ xs ∧ ∀ e ∈ E, x ∈ e ↔ y ∈ e

theorem mass_ext {xs : Pool} {w v : Word} (h : ∀ i ∈ xs, w i = v i) : mass w xs = mass v xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rw [mass,mass,h x (by simp),ih (fun _ hi => h _ (List.mem_cons_of_mem _ hi))]

theorem replace_two {x y : Nat} {xs : Pool} {w v : Word} (hx : x ∈ xs) (hy : y ∈ xs) (hxy : x ≠ y) (nd : xs.Nodup)
    (balance : (w x).toNat + (w y).toNat = (v x).toNat + (v y).toNat)
    (other : ∀ i, i ≠ x → i ≠ y → w i = v i) : mass w xs = mass v xs := by
  have hy' := (List.mem_erase_of_ne hxy.symm).mpr hy
  have p := (List.perm_cons_erase hx).trans (List.Perm.cons x (List.perm_cons_erase hy'))
  have rem : mass w ((xs.erase x).erase y) = mass v ((xs.erase x).erase y) := by
    apply mass_ext
    intro i hi
    apply other
    · intro eq
      subst i
      exact nd.not_mem_erase (List.mem_of_mem_erase hi)
    · intro eq
      subst i
      exact (nd.erase x).not_mem_erase hi
  rw [mass_perm w p,mass_perm v p]
  simp only [mass,rem]
  omega

theorem swap_family {x y d : Nat} {E : Edges} {xs : Pool} {w : Word} (nd : xs.Nodup) (t : SameIncidence xs E x y) (h : Family xs d E w)
    (wx : w x = true) : Family xs d E (swap x y w) := by
  obtain ⟨xy,hx,hy,same⟩ := t
  obtain ⟨hw,hp,out⟩ := h
  refine ⟨(replace_two hx hy xy nd ?_ ?_).trans hw,?_,?_⟩
  · rw [swapped_y]
    simp [swap,exchange,Nat.add_comm]
  · intro i ix iy
    simp [swap,exchange,ix,iy]
  · intro e he
    obtain ⟨i,hi,wi⟩ := hp e he
    by_cases atx : i = x
    · subst i
      exact ⟨y,(same e he).mp hi,(swapped_y ..).trans wx⟩
    by_cases aty : i = y
    · subst i
      exact ⟨y,hi,(swapped_y ..).trans wx⟩
    exact ⟨i,hi,by simp [swap,exchange,atx,aty,wi]⟩
  · intro i hi
    have ix : i ≠ x := fun e => hi (e.symm ▸ hx)
    have iy : i ≠ y := fun e => hi (e.symm ▸ hy)
    simp [swap,exchange,ix,iy,out i hi]

theorem directed_repair {x y d : Nat} {E : Edges} {xs : Pool} {w v : Word} (nd : xs.Nodup) (t : SameIncidence xs E x y)
    (hw : Family xs d E w) (hv : Family xs d E v) (wx : w x = true) (wy : w y = true)
    (i : Nat) (wi : w i = false) (vi : v i = true) :
    ∃ u, Family xs d E u ∧ u x = true ∧ u y = false ∧ Between x y w v u := by
  obtain ⟨xy,_,hy,same⟩ := t
  have inside : i ∈ xs := by
    apply Classical.byContradiction
    intro h
    have := hv.2.2 i h
    simp [vi] at this
  have xi : x ≠ i := by intro e; subst i; simp [wx] at wi
  have yi : y ≠ i := by intro e; subst i; simp [wy] at wi
  let u : Word := fun j => if j=y then false else if j=i then true else w j
  have ux : u x = true := by simp [u,xy,xi,wx]
  have uy : u y = false := by simp [u]
  have ui : u i = true := by simp [u,Ne.symm yi]
  refine ⟨u,?_,ux,uy,?_⟩
  · refine ⟨(replace_two hy inside yi nd ?_ ?_).trans hw.1, ?_, ?_⟩
    · simp [uy,ui,wy,wi]
    · intro j jy ji
      simp [u,jy,ji]
    · intro e he
      obtain ⟨j,hj,wj⟩ := hw.2.1 e he
      by_cases jy : j = y
      · subst j
        exact ⟨x,(same e he).mpr hj,ux⟩
      by_cases ji : j = i
      · subst j; exact ⟨i,hj,ui⟩
      exact ⟨j,hj,by simp [u,jy,ji,wj]⟩
    · intro j hj
      have jy : j ≠ y := fun e => hj (e.symm ▸ hy)
      have ji : j ≠ i := fun e => hj (e.symm ▸ inside)
      simp [u,jy,ji,hw.2.2 j hj]
  · intro q _ noy agree0
    constructor
    · intro z
      apply (no_marks ..).mpr
      intro j hj
      have jy : j ≠ y := fun e => noy (e ▸ hj)
      have uj := (no_marks ..).mp z j hj
      by_cases ji : j = i
      · subst j; exact wi
      simpa [u,jy,ji] using uj
    · intro z
      have zv := agree0.mp z
      apply (no_marks ..).mpr
      intro j hj
      have jy : j ≠ y := fun e => noy (e ▸ hj)
      have ji : j ≠ i := by
        intro e
        subst j
        have := (no_marks ..).mp zv i hj
        simp [vi] at this
      simp [u,jy,ji,(no_marks ..).mp z j hj]

theorem family_closed {x y d : Nat} {E : Edges} {xs : Pool} (nd : xs.Nodup) (t : SameIncidence xs E x y) :
    Closed x y (Family xs d E) where
  symmetry _ h wx := swap_family nd t h wx
  repair w v hw hv wx vx wy vy ne := by
    have diff : ∃ i, w i ≠ v i := by
      apply Classical.byContradiction
      intro h
      exact ne (funext fun i => Classical.byContradiction fun e => h ⟨i,e⟩)
    obtain ⟨i,hi⟩ := diff
    cases wi : w i <;> cases vi : v i
    · exact False.elim (hi (wi.trans vi.symm))
    · exact directed_repair nd t hw hv wx wy i wi vi
    · obtain ⟨u,hu,a,c,r⟩ := directed_repair nd t hv hw vx vy i vi wi
      exact ⟨u,hu,a,c,fun q h k e => (r q h k e.symm).trans e.symm⟩
    · exact False.elim (hi (wi.trans vi.symm))

theorem from_witness {d n b : Nat} {E : Edges} (h : Witness ⟨n,d,E⟩ b) :
    Solves (Family (List.range n) d E) Eq b := by
  refine Solves.project h (fun w hw => ⟨hw.1,hw.2.1⟩) ?_
  intro u v hu hv e
  funext i
  by_cases hi : i ∈ List.range n
  · exact (agree_iff ..).mp e i hi
  exact (hu.2.2 i hi).trans (hv.2.2 i hi).symm

theorem fix_twin {x y d n b : Nat} {E : Edges} (h : Witness ⟨n,d,E⟩ b) (t : SameIncidence (List.range n) E x y) :
    Solves (fun w => Family (List.range n) d E w ∧ w x = true) Eq (b-1) :=
  transfer (family_closed List.nodup_range t) (from_witness h)

end BinaryOR.Twins

namespace BinaryOR.Twins
open Cover

def mark (x : Nat) (w : Word) : Word := fun i => if i=x then true else w i

def fix (x : Nat) : Tree Nat → Tree Nat
  | .leaf => .leaf
  | .ask q l r => if x ∈ q then fix x r else .ask q (fix x l) (fix x r)

theorem depth_fix (x : Nat) (τ : Tree Nat) : (fix x τ).depth ≤ τ.depth := by
  induction τ with
  | leaf => exact Nat.le_refl _
  | ask q l r a c =>
    by_cases h : x ∈ q <;> simp only [fix, h, if_true, if_false, Tree.depth] <;> omega

theorem fix_trace {w v : Word} (x : Nat) (τ : Tree Nat)
    (h : (fix x τ).trace w = (fix x τ).trace v) :
    τ.trace (mark x w) = τ.trace (mark x v) := by
  induction τ with
  | leaf => rfl
  | ask q l r a c =>
    by_cases hx : x ∈ q
    · have pos : ∀ u : Word, mass (mark x u) q ≠ 0 := by
        intro u e
        have := (no_marks ..).mp e x hx
        simp [mark] at this
      simp only [fix,hx,if_true] at h
      simp only [Tree.trace,if_neg (pos w),if_neg (pos v),c h]
    · have eq : ∀ u : Word, mass (mark x u) q = mass u q := by
        intro u
        refine mass_ext ?_
        intro i hi
        have ne : i ≠ x := fun e => hx (e ▸ hi)
        simp [mark,ne]
      by_cases hw : mass w q = 0 <;> by_cases hv : mass v q = 0 <;>
        simp [fix,hx,Tree.trace,eq,hw,hv] at h ⊢
      · exact a h
      · exact c h

theorem lift_family {x d : Nat} {E : Edges} {xs : Pool} {w : Word} (hx : x ∈ xs) (nd : xs.Nodup) (hd : 1 ≤ d)
    (h : Family (xs.erase x) (d-1) (dropHit x E) w) :
    Family xs d E (mark x w) ∧ mark x w x = true := by
  obtain ⟨hw,hp,out⟩ := h
  have atx : mark x w x = true := by simp [mark]
  refine ⟨⟨?_,?_,?_⟩,atx⟩
  · have rest : mass (mark x w) (xs.erase x) = mass w (xs.erase x) := by
      apply mass_ext
      intro i hi
      have ne : i ≠ x := fun e => nd.not_mem_erase (e ▸ hi)
      simp [mark,ne]
    rw [mass_erase hx atx,rest,hw]
    omega
  · intro e he
    by_cases pos : x ∈ e
    · exact ⟨x,pos,atx⟩
    obtain ⟨i,hi,wi⟩ := hp e (List.mem_filter.mpr ⟨he,by simp [pos]⟩)
    have ne : i ≠ x := fun eq => pos (eq ▸ hi)
    exact ⟨i,hi,by simp [mark,ne,wi]⟩
  · intro i hi
    have ne : i ≠ x := fun eq => hi (eq.symm ▸ hx)
    have nmem : i ∉ xs.erase x := fun h => hi (List.mem_of_mem_erase h)
    simp [mark,ne,out i nmem]

theorem eliminate {x d b : Nat} {E : Edges} {xs : Pool} (hx : x ∈ xs) (nd : xs.Nodup) (hd : 1 ≤ d)
    (h : Solves (fun u => Family xs d E u ∧ u x = true) Eq b) :
    Solves (Family (xs.erase x) (d-1) (dropHit x E)) Eq b := by
  obtain ⟨τ,ht,sep⟩ := h
  refine ⟨fix x τ, Nat.le_trans (depth_fix ..) ht,?_⟩
  intro u v hu hv tr
  have eq := sep _ _ (lift_family hx nd hd hu) (lift_family hx nd hd hv) (fix_trace x τ tr)
  funext i
  by_cases e : i = x
  · subst i
    exact (hu.2.2 _ nd.not_mem_erase).trans (hv.2.2 _ nd.not_mem_erase).symm
  simpa [mark,e] using congrFun eq i

theorem remove_twin {x y d b : Nat} {E : Edges} {xs : Pool} (nd : xs.Nodup) (t : SameIncidence xs E x y) (hd : 1 ≤ d)
    (h : Solves (Family xs d E) Eq b) :
    Solves (Family (xs.erase x) (d-1) (dropHit x E)) Eq (b-1) :=
  eliminate t.2.1 nd hd (transfer (family_closed nd t) h)

/-- The marked-label history can charge one test when there is a twin. -/
theorem positive_pool {x y d b : Nat} {xs : Pool} {q : Pool} (nd : xs.Nodup) (hd : 1 ≤ d)
    (hx : x ∈ xs) (hy : y ∈ xs) (xy : x ≠ y) (xq : x ∈ q) (yq : y ∈ q)
    (h : Solves (Family xs d [q]) Eq b) :
    Solves (Family (xs.erase x) (d-1) []) Eq (b-1) := by
  have t : SameIncidence xs [q] x y := by
    refine ⟨xy,hx,hy,?_⟩
    intro e he
    have := List.mem_singleton.mp he
    subst e
    exact ⟨fun _ => yq, fun _ => xq⟩
  simpa [dropHit,xq] using remove_twin nd t hd h

end BinaryOR.Twins

namespace BinaryOR.Twins
open Cover

def Lower (d n k : Nat) : Prop :=
  ∀ (xs : Pool) (b : Nat), xs.Nodup → xs.length = n →
  Solves (Family xs d []) Eq b → k ≤ b

theorem lower_bound {d n b k : Nat} (l : Lower d n k) (h : Bound d n b) : k ≤ b := by
  have a := h.can (List.range n) [] (by simp) rfl
  apply l (List.range n) b List.nodup_range List.length_range
  refine a.project ?_ ?_
  · intro u hu
    simpa [Good,flat,mass,positive] using hu.1
  · intro u v hu hv e
    funext i
    by_cases hi : i ∈ List.range n
    · exact (agree_iff ..).mp e.1 i hi
    exact (hu.2.2 _ hi).trans (hv.2.2 _ hi).symm

theorem Lower.relax {d n k a : Nat} (l : Lower d n k) (h : a ≤ k) : Lower d n a :=
  fun xs b nd len t => Nat.le_trans h (l xs b nd len t)

theorem lower_zero {d n : Nat} : Lower d n 0 := fun _ _ _ _ _ => Nat.zero_le _

theorem family_exists {d : Nat} {xs : Pool} (nd : xs.Nodup) (le : d ≤ xs.length) : ∃ w, Family xs d [] w := by
  induction d generalizing xs with
  | zero =>
    exact ⟨fun _ => false,(no_marks ..).mpr (by simp), by simp [Hits],fun _ _ => rfl⟩
  | succ d ih =>
    cases xs with
    | nil => simp at le
    | cons x xs =>
      obtain ⟨u,hu⟩ := ih (List.nodup_cons.mp nd).2 (by simpa using le)
      have a := lift_family (x:=x) (E:=[]) (by simp) nd (d:=d+1) (by omega) (w:=u)
        (by simpa [dropHit] using hu)
      exact ⟨_,a.1⟩

theorem add_negative {x d : Nat} {xs : Pool} {w : Word} (nd : xs.Nodup) (hx : x ∈ xs)
    (h : Family (xs.erase x) d [] w) : Family xs d [] w ∧ w x = false := by
  have wx := h.2.2 x nd.not_mem_erase
  refine ⟨⟨?_,by simp [Hits],?_⟩,wx⟩
  · rw [mass_perm w (List.perm_cons_erase hx),mass,wx,h.1]
    simp
  · exact fun i hi => h.2.2 i (fun h' => hi (List.mem_of_mem_erase h'))

theorem distinct {d : Nat} {xs : Pool} (nd : xs.Nodup) (pos : 1 ≤ d) (small : d < xs.length) :
    ∃ u v, Family xs d [] u ∧ Family xs d [] v ∧ u ≠ v := by
  cases xs with
  | nil => simp at small
  | cons x xs =>
    have nt := (List.nodup_cons.mp nd).2
    rw [List.length_cons] at small
    obtain ⟨w,hw⟩ := family_exists nt (d:=d) (by omega)
    obtain ⟨v,hv⟩ := family_exists nt (d:=d-1) (by omega)
    have a := add_negative (x:=x) (w:=w) (d:=d) nd (by simp) (by simpa using hw)
    have z := lift_family (x:=x) (w:=v) (E:=[]) (by simp) nd pos (by simpa [dropHit] using hv)
    refine ⟨_,_,a.1,z.1,?_⟩
    intro e
    have := (a.2.symm.trans (congrFun e x)).trans z.2
    contradiction

theorem first {b : Nat} {P : Word → Prop} (two : ∃ u v, P u ∧ P v ∧ u ≠ v) (h : Solves P Eq b) :
    1 ≤ b ∧ ∃ q : Pool, (∃ u, P u ∧ 0 < mass u q) ∧
      Solves (fun u => P u ∧ mass u q = 0) Eq (b-1) ∧
      Solves (fun u => P u ∧ 0 < mass u q) Eq (b-1) := by
  obtain ⟨τ,ht,sep⟩ := h
  induction τ with
  | leaf =>
    obtain ⟨u,v,hu,hv,e⟩ := two
    exact False.elim (e (sep u v hu hv rfl))
  | ask q l r il _ =>
    rw [Tree.depth] at ht
    by_cases pos : ∃ u, P u ∧ 0 < mass u q
    · refine ⟨by omega,q,pos,⟨l,by omega,?_⟩,⟨r,by omega,?_⟩⟩
      · rintro w v ⟨hw,hq⟩ ⟨hv,kq⟩ e
        exact sep w v hw hv (by simp only [Tree.trace,hq,kq,if_true,e])
      · rintro w v ⟨hw,hq⟩ ⟨hv,kq⟩ e
        exact sep w v hw hv (by simp [Tree.trace,Nat.ne_of_gt hq,Nat.ne_of_gt kq,e])
    · have zero : ∀ u, P u → mass u q = 0 :=
        fun u hu => Nat.eq_zero_of_not_pos (fun hp => pos ⟨u,hu,hp⟩)
      apply il (by omega)
      intro u v hu hv e
      exact sep u v hu hv (by simp [Tree.trace,zero u hu,zero v hv,e])

theorem lower_one {d n : Nat} (pos : 1 ≤ d) (small : d < n) : Lower d n 1 := by
  intro ys h nd len sol
  subst n
  exact (first (distinct nd pos small) sol).1

theorem lower_pad {d n k : Nat} (l : Lower d n k) : Lower d (n+1) k := by
  intro ys h nd len sol
  cases ys with
  | nil => simp at len
  | cons x xs =>
    apply l xs h (List.nodup_cons.mp nd).2 (by simpa using len)
    exact sol.project (fun u hu => (add_negative (x:=x) nd (by simp)
      (by simpa using hu : Family ((x::xs).erase x) d [] u)).1) (fun _ _ _ _ e => e)

theorem lower_step {d n a c : Nat} (pos : 2 ≤ d) (small : d < n)
    (one : Lower d (n-1) a) (two : Lower (d-1) (n-1) c) (hc : 1 ≤ c) :
    Lower d n (1+min (max a c) (1+c)) := by
  intro ys h nd len sol
  obtain ⟨hb,q,⟨u,hu,hq⟩,L,R⟩ := first (distinct nd (by omega) (by omega)) sol
  have found : ∃ x, x ∈ ys ∧ x ∈ q := by
    apply Classical.byContradiction
    intro hn
    have z : mass u q = 0 := (no_marks ..).mpr (fun i hi => hu.2.2 i (fun hx => hn ⟨i,hx,hi⟩))
    omega
  obtain ⟨x,hx,xq⟩ := found
  have nd' := nd.erase x
  have len' : (ys.erase x).length = n-1 := by rw [List.length_erase_of_mem hx,len]
  by_cases second : ∃ y, y ∈ ys ∧ y ∈ q ∧ x ≠ y
  · obtain ⟨y,hy,yq,xy⟩ := second
    have hit : Solves (Family ys d [q]) Eq (h-1) := by
      refine R.project ?_ (fun _ _ _ _ e => e)
      intro w hw
      obtain ⟨i,hi,wi⟩ := hw.2.1 q (by simp)
      refine ⟨⟨hw.1, by simp [Hits], hw.2.2⟩, Nat.pos_of_ne_zero ?_⟩
      intro z
      have := (no_marks ..).mp z i hi
      simp [wi] at this
    have l := two _ _ nd' len' (positive_pool nd (by omega) hx hy xy xq yq hit)
    omega
  · have negative : Solves (Family (ys.erase x) d []) Eq (h-1) := by
      refine L.project ?_ (fun _ _ _ _ e => e)
      intro w hw
      refine ⟨(add_negative nd hx hw).1,(no_marks ..).mpr ?_⟩
      intro i hi
      apply hw.2.2
      intro hm
      exact second ⟨i,List.mem_of_mem_erase hm,hi,fun e => nd.not_mem_erase (e.symm ▸ hm)⟩
    have marked : Solves (fun w => Family ys d [] w ∧ w x = true) Eq (h-1) := by
      refine R.project ?_ (fun _ _ _ _ e => e)
      rintro w ⟨hw,wx⟩
      refine ⟨hw, Nat.pos_of_ne_zero ?_⟩
      intro z
      have := (no_marks ..).mp z x xq
      simp [wx] at this
    have f := one _ _ nd' len' negative
    have g := two _ _ nd' len' (by simpa [dropHit] using eliminate hx nd (by omega) marked)
    omega

end BinaryOR.Twins

namespace BinaryOR.Twins
open Cover

def choose : Nat → Nat → Nat
  | 0, d => if d = 0 then 1 else 0
  | _+1, 0 => 1
  | n+1, d+1 => choose n (d+1) + choose n d

def trim (xs q : Pool) := xs.filter (fun i => !(q.contains i))

theorem mass_trim {xs q : Pool} {w : Word} (hq : mass w q = 0) : mass w (trim xs q) = mass w xs := by
  induction xs with
  | nil => rfl
  | cons i xs ih =>
    by_cases hi : i ∈ q
    · have wi := (no_marks ..).mp hq i hi
      simp [trim,hi,mass,wi] at ih ⊢
      exact ih
    · simp [trim] at ih
      simp [trim,hi,mass,ih]

theorem family_trim {d : Nat} {xs q : Pool} {E : Edges} {w : Word} :
    Family (trim xs q) d E w ↔ Family xs d E w ∧ mass w q = 0 := by
  constructor
  · rintro ⟨hw,hp,out⟩
    have hq : mass w q = 0 :=
      (no_marks ..).mpr (fun i hi => out i (by simp [trim,hi]))
    exact ⟨⟨(mass_trim hq).symm.trans hw,hp,fun i hi => out i (by simp [trim,hi])⟩,hq⟩
  · rintro ⟨⟨hw,hp,out⟩,hq⟩
    refine ⟨(mass_trim hq).trans hw,hp,?_⟩
    intro i hi
    by_cases mem : i ∈ q
    · exact (no_marks ..).mp hq i mem
    · exact out i (fun a => hi (by simp [trim,a,mem]))

theorem family_hit {d : Nat} {xs q : Pool} {E : Edges} {w : Word} :
    Family xs d (q::E) w ↔ Family xs d E w ∧ mass w q ≠ 0 := by
  constructor
  · rintro ⟨hw,hp,out⟩
    refine ⟨⟨hw,fun e he => hp e (List.mem_cons_of_mem _ he),out⟩,?_⟩
    obtain ⟨i,hi,wi⟩ := hp q (by simp)
    intro hq
    have := (no_marks ..).mp hq i hi
    simp [wi] at this
  · rintro ⟨⟨hw,hp,out⟩,hq⟩
    refine ⟨hw,?_,out⟩
    intro e he
    rcases List.mem_cons.mp he with eq|he
    · subst e
      apply Classical.byContradiction
      intro h
      apply hq
      apply (no_marks ..).mpr
      intro i hi
      exact Bool.eq_false_iff.mpr (fun wi => h ⟨i,hi,wi⟩)
    · exact hp e he

theorem erase_zero {x d : Nat} {xs : Pool} {w : Word} (nd : (x::xs).Nodup) :
    Family (x::xs) d [] w ∧ w x = false ↔ Family xs d [] w := by
  constructor
  · rintro ⟨⟨hw,hp,out⟩,wx⟩
    refine ⟨by simpa [mass,wx] using hw,hp,?_⟩
    intro i hi
    by_cases eq : i = x
    · exact eq.symm ▸ wx
    · exact out i (by simp [hi,eq])
  · intro h
    exact add_negative (x:=x) nd (by simp) (by simpa using h)

theorem erase_one {x d : Nat} {xs : Pool} {w : Word} (nd : (x::xs).Nodup) :
    Family (x::xs) (d+1) [] w ∧ w x = true ↔
      ∃ v, Family xs d [] v ∧ mark x v = w := by
  constructor
  · rintro ⟨⟨hw,hp,out⟩,wx⟩
    let v : Word := fun i => if i=x then false else w i
    have mv : mass v xs = mass w xs := by
      apply mass_ext
      intro i hi
      have ix : i ≠ x := fun e => (List.nodup_cons.mp nd).1 (e ▸ hi)
      simp [v,ix]
    refine ⟨v,⟨?_,by simp [Hits],?_⟩,?_⟩
    · rw [mv]
      simp only [mass,wx,Bool.toNat_true] at hw
      omega
    · intro i hi
      by_cases ix : i = x
      · simp [v,ix]
      simp [v,ix,out i (by simp [ix,hi])]
    · funext i
      by_cases ix : i = x <;> simp [mark,v,ix,wx]
  · rintro ⟨v,hv,rfl⟩
    exact lift_family (x:=x) (by simp) nd (by omega) (by simpa [dropHit] using hv)

theorem plain_enumeration {xs : Pool} (nd : xs.Nodup) (d : Nat) :
    ∃ A : Finset Word, A.card = choose xs.length d ∧ ∀ w, w ∈ A ↔ Family xs d [] w := by
  classical
  induction xs generalizing d with
  | nil =>
    cases d with
    | zero =>
      refine ⟨{fun _ => false},by simp [choose],?_⟩
      intro u
      rw [Finset.mem_singleton]
      exact ⟨fun e => e.symm ▸ (show Family [] 0 [] (fun _ => false) from
        ⟨rfl,by simp [Hits],fun _ _ => rfl⟩), fun h => funext fun i => h.2.2 i (by simp)⟩
    | succ d =>
      exact ⟨∅,by simp [choose],fun _ => by simp [Family,mass]⟩
  | cons x xs ih =>
    have nt := (List.nodup_cons.mp nd).2
    have nx := (List.nodup_cons.mp nd).1
    cases d with
    | zero =>
      refine ⟨{fun _ => false},by simp [choose],?_⟩
      intro u
      rw [Finset.mem_singleton]
      constructor
      · intro e
        subst u
        exact ⟨(no_marks ..).mpr (by simp),by simp [Hits],fun _ _ => rfl⟩
      · intro h
        funext i
        by_cases hi : i ∈ x::xs
        · exact (no_marks ..).mp h.1 i hi
        exact h.2.2 _ hi
    | succ d =>
      obtain ⟨A,ca,ha⟩ := ih nt (d+1)
      obtain ⟨B,cb,hb⟩ := ih nt d
      have inj : Set.InjOn (mark x) (↑B : Set Word) := by
        intro u hu v hv eq
        funext i
        by_cases ix : i = x
        · subst i
          exact (((hb u).mp hu).2.2 x nx).trans (((hb v).mp hv).2.2 x nx).symm
        simpa [mark,ix] using congrFun eq i
      have disj : Disjoint A (B.image (mark x)) := by
        apply Finset.disjoint_left.mpr
        intro u hu him
        obtain ⟨v,_,rfl⟩ := Finset.mem_image.mp him
        have := ((ha _).mp hu).2.2 x nx
        simp [mark] at this
      refine ⟨A ∪ B.image (mark x),?_,?_⟩
      · rw [Finset.card_union_of_disjoint disj,Finset.card_image_iff.mpr inj,ca,cb,
          List.length_cons,choose]
      · intro u
        rw [Finset.mem_union,ha,Finset.mem_image]
        simp only [hb]
        rw [← erase_one nd,← erase_zero nd]
        cases e : u x <;> simp

def count (xs : Pool) (d : Nat) : Edges → Nat
  | [] => choose xs.length d
  | e::es => count xs d es - count (trim xs e) d es

theorem enumeration {xs : Pool} (nd : xs.Nodup) (d : Nat) (E : Edges) :
    ∃ A : Finset Word, A.card = count xs d E ∧ ∀ w, w ∈ A ↔ Family xs d E w := by
  classical
  induction E generalizing xs with
  | nil => exact plain_enumeration nd d
  | cons e es ih =>
    obtain ⟨A,ca,ha⟩ := ih nd
    obtain ⟨B,cb,hb⟩ := ih (xs:=trim xs e) (nd.filter _)
    have neg : A.filter (fun w => mass w e = 0) = B := by
      apply Finset.ext
      intro w
      rw [Finset.mem_filter,ha,hb,family_trim]
    refine ⟨A.filter (fun w => ¬ mass w e = 0),?_,?_⟩
    · have c := Finset.card_filter_add_card_filter_not (s:=A) (fun w => mass w e = 0)
      rw [neg,ca,cb] at c
      rw [count]
      omega
    · intro u
      rw [Finset.mem_filter,ha,family_hit]

theorem capacity (τ : Tree Nat) (A : Finset Word)
    (sep : ∀ u ∈ A, ∀ v ∈ A, τ.trace u = τ.trace v → u = v) :
    A.card ≤ 2^τ.depth := by
  classical
  induction τ generalizing A with
  | leaf =>
    change A.card ≤ 1
    exact Finset.card_le_one.mpr (fun u hu v hv => sep u hu v hv rfl)
  | ask q l r il ir =>
    have a := il (A.filter (fun w => mass w q = 0)) (by
      intro u hu v hv eq
      obtain ⟨hu,hq⟩ := Finset.mem_filter.mp hu
      obtain ⟨hv,kq⟩ := Finset.mem_filter.mp hv
      exact sep u hu v hv (by simp [Tree.trace,hq,kq,eq]))
    have c := ir (A.filter (fun w => ¬ mass w q = 0)) (by
      intro u hu v hv eq
      obtain ⟨hu,hq⟩ := Finset.mem_filter.mp hu
      obtain ⟨hv,kq⟩ := Finset.mem_filter.mp hv
      exact sep u hu v hv (by simp [Tree.trace,hq,kq,eq]))
    have m := Nat.pow_le_pow_right (show 0 < 2 from by decide) (Nat.le_max_left l.depth r.depth)
    have n := Nat.pow_le_pow_right (show 0 < 2 from by decide) (Nat.le_max_right l.depth r.depth)
    have add := Finset.card_filter_add_card_filter_not (s:=A) (fun w => mass w q = 0)
    rw [Tree.depth,Nat.pow_succ]
    omega

theorem count_le {d b : Nat} {xs : Pool} {E : Edges} (nd : xs.Nodup) (h : Solves (Family xs d E) Eq b) :
    count xs d E ≤ 2^b := by
  obtain ⟨τ,ht,sep⟩ := h
  obtain ⟨A,ca,ha⟩ := enumeration nd d E
  rw [← ca]
  exact Nat.le_trans (capacity τ A (fun u hu v hv => sep u v ((ha _).mp hu) ((ha _).mp hv)))
    (Nat.pow_le_pow_right (by decide) ht)

theorem volume {d n k : Nat} (h : 2^(k-1) < choose n d) : Lower d n k := by
  intro ys b nd len sol
  have c := count_le nd sol
  rw [count,len] at c
  by_cases e : b < k
  · have := Nat.pow_le_pow_right (show 0 < 2 from by decide) (show b ≤ k-1 from by omega)
    omega
  omega

end BinaryOR.Twins

namespace BinaryOR.Twins
open Cover

theorem trim_cons (x : Nat) (xs q : Pool) :
    trim (x::xs) q = if x ∈ q then trim xs q else x::trim xs q := by
  by_cases h : x ∈ q <;> simp [trim,h]

theorem nd_trim {xs : Pool} (nd : xs.Nodup) (q : Pool) : (trim xs q).Nodup := nd.filter _

theorem len_trim (xs q : Pool) : (trim xs q).length ≤ xs.length :=
  List.length_filter_le _ _

theorem trim_comm (xs a b : Pool) : trim (trim xs a) b = trim (trim xs b) a := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    by_cases ha : x ∈ a <;> by_cases hb : x ∈ b <;> simp [trim_cons,ha,hb,ih]

/-- Counting labels that belong to both queried pools. -/
def overlap (xs a b : Pool) :=
  xs.length + (trim (trim xs a) b).length - (trim xs a).length - (trim xs b).length

theorem inclusion (xs a b : Pool) :
    (trim xs a).length + (trim xs b).length ≤
      xs.length + (trim (trim xs a) b).length := by
  induction xs with
  | nil => exact Nat.zero_le _
  | cons x xs ih =>
    by_cases ha : x ∈ a <;> by_cases hb : x ∈ b <;>
      simp only [trim_cons, ha, hb, if_true, if_false, List.length_cons] <;> omega

theorem overlap_trim (xs a b q : Pool) :
    overlap (trim xs q) a b ≤ overlap xs a b := by
  unfold overlap
  induction xs with
  | nil => exact Nat.le_refl _
  | cons x xs ih =>
    have hi := inclusion xs a b
    have hj := inclusion (trim xs q) a b
    by_cases ha : x ∈ a <;> by_cases hb : x ∈ b <;> by_cases hq : x ∈ q <;>
      simp only [trim_cons, ha, hb, hq, if_true, if_false, List.length_cons] <;> omega

theorem one_hit {xs q : Pool} (h : (trim xs q).length < xs.length) : ∃ x, x ∈ xs ∧ x ∈ q := by
  induction xs with
  | nil => simp at h
  | cons x xs ih =>
    by_cases hx : x ∈ q
    · exact ⟨x,by simp,hx⟩
    simp only [trim_cons,hx,if_false,List.length_cons] at h
    obtain ⟨y,hy,yq⟩ := ih (by omega)
    exact ⟨y,List.mem_cons_of_mem _ hy,yq⟩

theorem two_hits {xs q : Pool} (nd : xs.Nodup) (h : (trim xs q).length+2 ≤ xs.length) :
    ∃ x y, x ∈ xs ∧ y ∈ xs ∧ x ≠ y ∧ x ∈ q ∧ y ∈ q := by
  induction xs with
  | nil => simp at h
  | cons x xs ih =>
    have nx := (List.nodup_cons.mp nd).1
    by_cases hx : x ∈ q
    · simp only [trim_cons,hx,if_true,List.length_cons] at h
      obtain ⟨y,hy,yq⟩ := one_hit (xs:=xs) (q:=q) (by omega)
      exact ⟨x,y,by simp,List.mem_cons_of_mem _ hy,fun e => nx (e.symm ▸ hy),hx,yq⟩
    simp only [trim_cons,hx,if_false,List.length_cons] at h
    obtain ⟨y,z,hy,hz,yz,yq,zq⟩ := ih (List.nodup_cons.mp nd).2 (by omega)
    exact ⟨y,z,List.mem_cons_of_mem _ hy,List.mem_cons_of_mem _ hz,yz,yq,zq⟩

theorem Lower.more {d n k m : Nat} (l : Lower d n k) (le : n ≤ m) : Lower d m k := by
  induction m with
  | zero => have : n = 0 := by omega
            subst n; exact l
  | succ m ih =>
    by_cases e : n = m+1
    · subst n; exact l
    exact lower_pad (ih (by omega))

theorem pair_limit {d n b k : Nat} {xs q : Pool} (lo : Lower (d-1) n k)
    (nd : xs.Nodup) (pos : 1 ≤ d) (many : (trim xs q).length+2 ≤ xs.length)
    (len : n+1 ≤ xs.length) (s : Solves (Family xs d [q]) Eq b) :
    k ≤ b-1 := by
  obtain ⟨x,y,hx,hy,xy,xq,yq⟩ := two_hits nd many
  have sol := positive_pool nd pos hx hy xy xq yq s
  exact (lo.more (m:=xs.length-1) (by omega)) _ _
    (nd.erase x) (List.length_erase_of_mem hx) sol

theorem branch {d b : Nat} {xs : Pool} {E : Edges} (nd : xs.Nodup) (many : 1 < count xs d E)
    (s : Solves (Family xs d E) Eq (b+1)) :
    ∃ q : Pool, Solves (Family (trim xs q) d E) Eq b ∧
      Solves (Family xs d (q::E)) Eq b := by
  obtain ⟨τ,h,sep⟩ := s
  cases τ with
  | leaf =>
    have small := count_le (d:=d) (E:=E) (b:=0) nd ⟨.leaf,Nat.le_refl _,sep⟩
    simp only [Nat.pow_zero] at small
    omega
  | ask q l r =>
    rw [Tree.depth] at h
    refine ⟨q,⟨l,by omega,?_⟩,⟨r,by omega,?_⟩⟩
    · intro u v hu hv eq
      obtain ⟨a,i⟩ := family_trim.mp hu
      obtain ⟨c,j⟩ := family_trim.mp hv
      exact sep u v a c (by simp [Tree.trace,i,j,eq])
    · intro u v hu hv eq
      obtain ⟨a,i⟩ := family_hit.mp hu
      obtain ⟨c,j⟩ := family_hit.mp hv
      exact sep u v a c (by simp [Tree.trace,i,j,eq])

theorem choose_mono {n m : Nat} (d : Nat) (h : n ≤ m) : choose n d ≤ choose m d := by
  induction m with
  | zero =>
    have : n=0 := by omega
    subst n
    exact Nat.le_refl _
  | succ m ih =>
    by_cases e : n=m+1
    · subst n; exact Nat.le_refl _
    apply Nat.le_trans (ih (by omega))
    cases d with
    | zero => cases m <;> simp [choose]
    | succ d => rw [choose]; omega

theorem large_query {d n k m : Nat} (l : Lower d m (k+1)) (many : 1 < choose n d)
    (room : 2^k + choose (m-1) d < choose n d) : Lower d n (k+2) := by
  intro ys h nd len s
  by_cases ok : k+2 ≤ h
  · exact ok
  obtain ⟨q,miss,hit⟩ := branch nd (b:=k) (d:=d) (E:=[]) (by rw [count,len]; exact many)
    (s.mono (by omega))
  by_cases big : m ≤ (trim ys q).length
  · have := (l.more big) _ _ (nd_trim nd q) rfl miss
    omega
  have cap := count_le nd hit
  rw [count,count,count,len] at cap
  have := choose_mono d (n:=(trim ys q).length) (m:=m-1) (by omega)
  omega

end BinaryOR.Twins
namespace BinaryOR.Twins

theorem missing_one {d : Nat} (hd : 1 ≤ d) : Lower d (d+1) d := by
  induction d with
  | zero => omega
  | succ d ih =>
    by_cases z : d=0
    · subst d; exact lower_one (by decide) (by decide)
    have l := lower_step (d:=d+1) (n:=d+2) (a:=0) (c:=d)
      (by omega) (by omega) lower_zero (ih (by omega)) (by omega)
    exact l.relax (by omega)

/-- Lift a whole row interval while saving one unit of deficit at each
new mark. This contrapositive form avoids choosing an optimal tree. -/
theorem lift_row {d : Nat} (u gap : Nat) (positive : 1 ≤ d)
    (base : ∀ N, d < N → N ≤ d+u → Lower d N (N-1-(gap+1))) :
    ∀ n, d+1 < n → n ≤ d+1+u → Lower (d+1) n (n-1-gap) := by
  intro n
  induction n with
  | zero => intros; omega
  | succ n ih =>
    intro sparse short
    by_cases first : n=d+1
    · subst n; exact (missing_one (d:=d+1) (by omega)).relax (by omega)
    have a := ih (by omega) (by omega)
    have c := base n (by omega) (by omega)
    have aux : Lower d n (max 1 (n-1-(gap+1))) := by
      by_cases one : n-1-(gap+1) ≤ 1
      · rw [Nat.max_eq_left one]
        exact lower_one positive (by omega)
      rw [Nat.max_eq_right (by omega)]
      exact c
    have t := lower_step (d:=d+1) (n:=n+1) (a:=n-1-gap)
      (c:=max 1 (n-1-(gap+1))) (by omega) sparse a aux (by omega)
    exact t.relax (by omega)

end BinaryOR.Twins
/-!
Finite anchors and the ordinary lower recurrence imply a scan-optimal
interval for all larger mark counts. No asymptotic priority is asserted.
-/
namespace BinaryOR.Twins

def Stripe (d N : Nat) := ∀ n, d < n → n ≤ N → Lower d n (n-1)

theorem Stripe.next {d N : Nat} (h : Stripe d N) (pos : 1 ≤ d) (gap : d+1 ≤ N) :
    Stripe (d+1) (N+2) := by
  have below : Stripe (d+1) (N+1) := by
    intro m ht le
    have two : Lower d (m-1) (m-2) := by
      rw [show m-2 = m-1-1 by omega]
      exact h _ (by omega) (by omega)
    have t := lower_step (d:=d+1) (n:=m) (a:=0) (c:=m-2)
      (by omega) ht lower_zero two (by omega)
    exact t.relax (by omega)
  intro m ht le
  by_cases small : m ≤ N+1
  · exact below _ ht small
  have e : m = N+2 := by omega
  subst m
  have one := below (N+1) (by omega) (by omega)
  have two := lower_pad (h N (by omega) (by omega))
  have t := lower_step (d:=d+1) (n:=N+2) (a:=N) (c:=N-1)
    (by omega) ht one two (by omega)
  exact t.relax (by omega)

theorem Stripe.extra {d N : Nat} (h : Stripe d N) (pos : 1 ≤ d) (gap : d+1 ≤ N)
    (stronger : Lower d (N+2) N) : Stripe (d+1) (N+3) := by
  have below := h.next pos gap
  intro m ht le
  by_cases small : m ≤ N+2
  · exact below _ ht small
  have e : m = N+3 := by omega
  subst m
  have t := lower_step (d:=d+1) (n:=N+3) (a:=N+1) (c:=N)
    (by omega) ht (below (N+2) (by omega) (by omega)) stronger (by omega)
  exact t.relax (by omega)

theorem stripe_one : Stripe 1 3 := by
  intro m gt le
  by_cases eq : m=2
  · subst m; exact volume (by decide)
  have := show m=3 by omega
  subst m
  exact volume (by decide)

end BinaryOR.Twins
/-!
Pass from transcript separation to an output-labeled strategy.
A subset of Fin n is represented by its characteristic function.
-/
namespace BinaryOR


abbrev SubsetOf (n : Nat) := Input (Fin n)

def size {n : Nat} (u : SubsetOf n) := mass u (List.ofFn id)

def disjoint {n : Nat} (u v : SubsetOf n) : Prop :=
  ∀ i, u i = true → v i = false

def pool {n : Nat} (q : List (Fin n)) : SubsetOf n := fun i => decide (i ∈ q)

theorem disjoint_pool {n : Nat} (u : SubsetOf n) (q : List (Fin n)) :
    disjoint u (pool q) ↔ mass u q = 0 := by
  rw [no_marks]
  constructor
  · intro h i hi
    cases e : u i with
    | false => rfl
    | true => have := h i e; simp [pool,hi] at this
  · intro h i hi
    have ni : i ∉ q := by
      intro mem
      have := h i mem
      simp [hi] at this
    simp [pool, ni]

inductive Strategy (n : Nat)
  | leaf (guess : SubsetOf n)
  | test (q : SubsetOf n) (negative positive : Strategy n)

def Strategy.height {n : Nat} : Strategy n → Nat
  | .leaf _ => 0
  | .test _ s t => max s.height t.height + 1

open Classical in
noncomputable def Strategy.result {n : Nat} (u : SubsetOf n) : Strategy n → SubsetOf n
  | .leaf guess => guess
  | .test q l r => if disjoint u q then l.result u else r.result u

def Tree.label {n : Nat} (f : List Bool → SubsetOf n) : Tree (Fin n) → Strategy n
  | .leaf => .leaf (f [])
  | .ask q l r =>
    .test (pool q) (l.label (fun s => f (false::s))) (r.label (fun s => f (true::s)))

theorem Tree.label_depth {n : Nat} (τ : Tree (Fin n)) (f : List Bool → SubsetOf n) :
    (τ.label f).height = τ.depth := by
  induction τ generalizing f <;> simp_all [label, depth, Strategy.height]

theorem Tree.label_result {n : Nat} (τ : Tree (Fin n)) (f : List Bool → SubsetOf n) (u : SubsetOf n) :
    (τ.label f).result u = f (τ.trace u) := by
  induction τ generalizing f with
  | leaf => rfl
  | ask q l r il ir =>
    by_cases h : mass u q = 0 <;>
      simp [label, trace, Strategy.result, disjoint_pool, h, il, ir]

def Winning (d n b : Nat) : Prop :=
  ∃ s : Strategy n, s.height ≤ b ∧ ∀ u : SubsetOf n, size u = d → s.result u = u

theorem Bound.winning {n d b : Nat} (h : Bound d n b) : Winning d n b := by
  classical
  obtain ⟨τ, ht, sep⟩ := h
  let answer (t : List Bool) : SubsetOf n :=
    if e : ∃ v : SubsetOf n, size v = d ∧ τ.trace v = t then Classical.choose e
    else fun _ => false
  refine ⟨τ.label answer, ?_, ?_⟩
  · rwa [Tree.label_depth]
  · intro u hu
    have e : ∃ v : SubsetOf n, size v = d ∧ τ.trace v = τ.trace u := ⟨u,hu,rfl⟩
    rw [Tree.label_result]
    simp only [answer, dif_pos e]
    exact sep _ u (Classical.choose_spec e).1 hu (Classical.choose_spec e).2

end BinaryOR
/-!
Transport characteristic functions to Finset, matching
NickPlaysCrypto's proposed GroupCutoff.Strategy at
https://github.com/lefttosolve-bio/left-to-solve-biology/pull/937
commit 11037a18f2c8d7644f9ee99c96025fd9d3fa32e1.
-/
namespace BinaryOR.Finsets


def ofBits {n : Nat} (u : SubsetOf n) : Finset (Fin n) :=
  ((List.ofFn id).filter u).toFinset

def bits {n : Nat} (A : Finset (Fin n)) : SubsetOf n := fun i => decide (i ∈ A)

theorem mem_ofBits {n : Nat} (u : SubsetOf n) (i : Fin n) :
    i ∈ ofBits u ↔ u i = true := by
  have h : i ∈ List.ofFn (id : Fin n → Fin n) := List.mem_ofFn.mpr ⟨i,rfl⟩
  simp only [ofBits, List.mem_toFinset, List.mem_filter, h, true_and]

theorem ofBits_bits {n : Nat} (A : Finset (Fin n)) : ofBits (bits A) = A := by
  apply Finset.ext
  intro i
  rw [mem_ofBits, bits, decide_eq_true_eq]

theorem filter_mass {n : Nat} (u : SubsetOf n) (xs : List (Fin n)) :
    (xs.filter u).length = mass u xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    cases h : u x <;> simp [h, mass, ih, Nat.add_comm]

theorem size_bits {n : Nat} (A : Finset (Fin n)) : size (bits A) = A.card := by
  have nd : (List.ofFn (id : Fin n → Fin n)).Nodup := List.nodup_ofFn.mpr (fun _ _ h => h)
  have aux : (ofBits (bits A)).card = size (bits A) :=
    (List.toFinset_card_of_nodup (nd.filter (bits A))).trans (filter_mass _ _)
  rw [ofBits_bits] at aux
  exact aux.symm

theorem disjoint_iff {n : Nat} (A : Finset (Fin n)) (q : SubsetOf n) :
    Disjoint A (ofBits q) ↔ disjoint (bits A) q := by
  rw [Finset.disjoint_left]
  constructor
  · intro h i hi
    have neg : ¬ q i = true := fun hit =>
      h (of_decide_eq_true hi) ((mem_ofBits q i).mpr hit)
    exact Bool.eq_false_iff.mpr neg
  · intro h i hi hm
    have hz := h i (decide_eq_true hi)
    have := (mem_ofBits q i).mp hm
    simp [hz] at this

def convertTree {n : Nat} : Strategy n → GroupCutoff.Strategy n
  | .leaf u => .leaf (ofBits u)
  | .test q l r => .test (ofBits q) (convertTree l) (convertTree r)

theorem height_eq {n : Nat} (s : Strategy n) :
    (convertTree s).height = s.height := by
  induction s <;> simp_all [convertTree, GroupCutoff.Strategy.height, Strategy.height]

theorem result_eq {n : Nat} (s : Strategy n) (A : Finset (Fin n)) :
    (convertTree s).result A = ofBits (s.result (bits A)) := by
  induction s with
  | leaf => rfl
  | test q l r il ir =>
    by_cases h : disjoint (bits A) q <;>
      simp [convertTree, GroupCutoff.Strategy.result, Strategy.result, disjoint_iff, h, il, ir]

theorem transfer {n d b : Nat} (h : Winning d n b) :
    ∃ s : GroupCutoff.Strategy n, s.height ≤ b ∧
      ∀ A : Finset (Fin n), A.card = d → s.result A = A := by
  obtain ⟨s,hs,he⟩ := h
  refine ⟨convertTree s, ?_, ?_⟩
  · rwa [height_eq]
  · intro A hA
    rw [result_eq, he _ ((size_bits A).trans hA), ofBits_bits]

end BinaryOR.Finsets
/-!
Lift finite lower bounds to identifying strategies with explicit output sets.
No strategy optimality is taken as a hypothesis.
-/
namespace BinaryOR.Finsets
open Twins

noncomputable def forget {n : Nat} : GroupCutoff.Strategy n → Tree (Fin n)
  | .leaf _ => .leaf
  | .test p l r => .ask p.toList (forget l) (forget r)

theorem forget_depth {n : Nat} (s : GroupCutoff.Strategy n) :
    (forget s).depth = s.height := by
  induction s <;> simp_all [forget,Tree.depth,GroupCutoff.Strategy.height]

theorem mass_zero {n : Nat} (w : SubsetOf n) (p : Finset (Fin n)) :
    mass w p.toList = 0 ↔ Disjoint (ofBits w) p := by
  rw [no_marks,Finset.disjoint_left]
  simp only [Finset.mem_toList,mem_ofBits]
  constructor
  · intro h i wi hi
    have := h i hi
    simp [wi] at this
  · intro h i hi
    exact Bool.eq_false_iff.mpr fun wi => h wi hi

theorem recover {n : Nat} (s : GroupCutoff.Strategy n) (u v : SubsetOf n)
    (e : (forget s).trace u = (forget s).trace v) :
    s.result (ofBits u) = s.result (ofBits v) := by
  induction s with
  | leaf => rfl
  | test p l r il ir =>
    by_cases a : Disjoint (ofBits u) p <;> by_cases b : Disjoint (ofBits v) p <;>
      simp [forget,Tree.trace,mass_zero,GroupCutoff.Strategy.result,a,b] at e ⊢
    · exact il e
    exact ir e

theorem reverse_transfer {n d : Nat} (s : GroupCutoff.Strategy n)
    (ok : ∀ A : Finset (Fin n), A.card = d → s.result A = A) :
    Bound d n s.height := by
  have sm : ∀ u : SubsetOf n, (ofBits u).card = size u := by
    intro u
    have nd : (List.ofFn (id : Fin n → Fin n)).Nodup := List.nodup_ofFn.mpr (fun _ _ h => h)
    exact (List.toFinset_card_of_nodup (nd.filter u)).trans (filter_mass _ _)
  refine ⟨forget s,Nat.le_of_eq (forget_depth s),?_⟩
  intro u v hu hv e
  have eq : ofBits u = ofBits v :=
    (ok _ ((sm u).trans hu)).symm.trans ((recover s u v e).trans (ok _ ((sm v).trans hv)))
  funext i
  have bothBits : u i = true ↔ v i = true := by rw [← mem_ofBits,eq,mem_ofBits]
  cases x : u i <;> cases y : v i <;> simp_all

def Minimum (d n k : Nat) : Prop :=
  (∃ s : GroupCutoff.Strategy n, s.height ≤ k ∧
    ∀ A : Finset (Fin n), A.card = d → s.result A = A) ∧
  (∀ s : GroupCutoff.Strategy n,
    (∀ A : Finset (Fin n), A.card = d → s.result A = A) → k ≤ s.height)

theorem optimality {n d k : Nat} (l : Lower d n k) (u : Bound d n k) : Minimum d n k :=
  ⟨transfer u.winning,fun s ok => lower_bound l (reverse_transfer s ok)⟩

end BinaryOR.Finsets
/-!
Two-query obstruction for exact-cardinality OR trees. The first positive
answer can have any active size. A second negative answer either leaves
two of those labels, or at most one. The former case uses pair simulation,
the latter fixes the sole surviving label. Double monotonicity of a sliding
window of consecutive binomial coefficients removes the actual pool sizes.
-/
namespace BinaryOR.Twins
open Cover

theorem base_zero (n : Nat) : choose n 0 = 1 := by
  cases n <;> simp [choose]

theorem adjacent (n k : Nat) :
    (k+1)*choose n (k+1) + k*choose n k = n*choose n k := by
  induction n generalizing k with
  | zero =>
    cases k <;> simp [choose]
  | succ n ih =>
    cases k with
    | zero =>
      have t := ih 0
      simp only [choose,base_zero,Nat.add_mul,Nat.mul_add,Nat.one_mul,Nat.zero_mul,
        Nat.add_zero,Nat.mul_one] at t ⊢
      omega
    | succ k =>
      have l := ih (k+1)
      have u := ih k
      rw [choose,choose]
      simp only [Nat.add_mul,Nat.mul_add,Nat.one_mul] at l u ⊢
      omega

def bin (n : Nat) : Nat → Nat
  | 0 => 1
  | k+1 => (n-k)*bin n k/(k+1)

theorem bin_eq (n k : Nat) : bin n k = choose n k := by
  induction k with
  | zero => rw [base_zero,bin]
  | succ k ih =>
    have t := adjacent n k
    have e : (n-k)*choose n k = (k+1)*choose n (k+1) := by
      rw [Nat.sub_mul]
      omega
    rw [bin,ih,e,Nat.mul_div_cancel_left _ (Nat.succ_pos _)]

theorem window_mono {a b : Nat} (d w : Nat) (h : a ≤ b) :
    choose a d - choose (a-w) d ≤ choose b d - choose (b-w) d := by
  induction b with
  | zero =>
    have : a=0 := by omega
    subst a; exact Nat.le_refl _
  | succ b ih =>
    by_cases eq : a=b+1
    · subst a; exact Nat.le_refl _
    apply Nat.le_trans (ih (by omega))
    by_cases z : b+1≤w
    · have t := choose_mono d (Nat.le_succ b)
      rw [show b-w=0 by omega, show b+1-w=0 by omega]
      exact Nat.sub_le_sub_right t _
    cases d with
    | zero => simp [base_zero]
    | succ d =>
      have t := choose_mono d (Nat.sub_le b w)
      rw [show b+1-w=b-w+1 by omega]
      simp only [choose]
      omega

theorem sole_limit {d n b k : Nat} {xs y : Pool} (lo : Lower (d-1) n k)
    (nd : xs.Nodup) (pos : 1 ≤ d) (some : (trim xs y).length < xs.length)
    (len : n+1 ≤ xs.length) (s : Solves (Family xs d [y]) Eq b) : k ≤ b := by
  obtain ⟨x,hx,hq⟩ := one_hit some
  have sub : Solves (fun u => Family xs d [] u ∧ u x = true) Eq b := by
    refine s.project ?_ (fun _ _ _ _ h => h)
    rintro u ⟨h,wx⟩
    refine ⟨h.1,?_,h.2.2⟩
    intro e he
    have : e=y := by simpa using he
    subst e
    exact ⟨x,hq,wx⟩
  have sol := eliminate hx nd pos sub
  exact (lo.more (m:=xs.length-1) (by omega)) _ _
    (nd.erase x) (List.length_erase_of_mem hx) sol

/-- Final count comparison, with s labels after the second miss and o
labels outside both queries. The actual first miss leaves u labels. -/
theorem two_arith {d n m k p q : Nat} {u s o : Nat}
    (sm : u < m) (uN : u ≤ n) (pn : p≤n) (_oU : o ≤ u) (oS : o ≤ s)
    (inc : s+u ≤ n+o)
    (many : o+2≤s → s≤p) (few : o+1=s → s≤q)
    (pos : 1 ≤ d)
    (cap : choose n d-choose u d-(choose s d-choose o d) ≤ 2^k)
    (room : 2^k + max (choose p d-choose (p-(n-(m-1))) d)
                        (choose (q-1) (d-1)) < choose n d - choose (m-1) d) : False := by
  have um := choose_mono d (n:=u) (m:=m-1) (by omega)
  by_cases eq : s=o
  · subst s; omega
  by_cases single : o+1=s
  · have hq := few single
    cases d with
    | zero => omega
    | succ d =>
      have oq := choose_mono d (n:=o) (m:=q-1) (by omega)
      rw [← single,choose] at cap
      rw [Nat.add_sub_cancel] at room
      omega
  have sp := many (by omega)
  have w := window_mono d (n-u) sp
  have co := choose_mono d (n:=s-(n-u)) (m:=o) (by omega)
  have z := window_mono d (n-p) (a:=u) (b:=m-1) (by omega)
  rw [show p-(n-u)=u-(n-p) by omega] at w
  by_cases mn : m-1≤n
  · rw [show p-(n-(m-1))=m-1-(n-p) by omega] at room
    have := choose_mono d (Nat.sub_le (m-1) (n-p))
    omega
  have cn := choose_mono d (n:=n) (m:=m-1) (by omega)
  omega

theorem two_query {d n m k p q : Nat} (pos : 1 ≤ d) (hb : 1 ≤ k) (pn : p ≤ n)
    (l : Lower d m (k+2)) (pair : p=n ∨ Lower (d-1) p k)
    (single : q=m ∨ Lower (d-1) q (k+1))
    (room : 2^k + max (choose p d-choose (p-(n-(m-1))) d)
                        (choose (q-1) (d-1)) < choose n d - choose (m-1) d) :
    Lower d n (k+3) := by
  intro xs b nd len t
  by_cases ok : k+3 ≤ b
  · exact ok
  have atLeast : 1 ≤ 2^k := Nat.pow_pos (by decide)
  obtain ⟨A,neg,hit⟩ := branch nd (d:=d) (E:=[]) (b:=k+1)
    (by rw [count,len]; omega) (t.mono (by omega))
  have sm : (trim xs A).length < m := by
    by_contra h
    have := (l.more (Nat.le_of_not_gt h)) _ _ (nd_trim nd A) rfl neg
    omega
  have um := choose_mono d (n:=(trim xs A).length) (m:=m-1) (by omega)
  obtain ⟨B,hitmiss,hithit⟩ := branch nd (d:=d) (E:=[A]) (b:=k)
    (by rw [count,count,count,len]; omega) hit
  have cap := count_le nd hithit
  rw [count,count,count,count,count,count,count,len] at cap
  have un := len_trim xs A
  have sn := len_trim xs B
  have ou := len_trim (trim xs A) B
  rw [trim_comm] at ou
  apply False.elim
  apply two_arith sm (by omega) pn ou (len_trim (trim xs B) A)
    (by rw [←len]; exact inclusion xs B A) _ _ pos cap room
  · intro many
    rcases pair with hp | hp
    · omega
    by_contra no
    have := pair_limit hp (nd_trim nd B) pos many (by omega) hitmiss
    omega
  · intro one
    rcases single with hq | hq
    · omega
    by_contra no
    have := sole_limit hq (nd_trim nd B) pos (y:=A) (by omega) (by omega) hitmiss
    omega



end BinaryOR.Twins
/-!
A diagonal strip permits a known additive saving g. First certify
the endpoint by ordinary capacity, then descend in population size
by Pascal's ratio, then lift in the number of marks. The product-block
extension follows the previous c=133/50 approach in public PR #163.
-/
namespace BinaryOR.Twins
open Cover

def Strip (d n g : Nat) := ∀ x, d<x → x≤n → Lower d x (x-1-g)

theorem Strip.top {d n g : Nat} (h : Strip d n g) (sp : d<n) :
    Lower d n (n-1-g) := h n sp (Nat.le_refl _)

theorem Strip.last {d n g : Nat} (h : Strip d (n-1) g) (l : Lower d n (n-1-g)) : Strip d n g := by
  intro x p q
  by_cases e : x=n
  · subst x; exact l
  exact h _ p (by omega)

theorem central {d : Nat} (hd : 1≤d) : Stripe d (2*d+1) := by
  induction d with
  | zero => omega
  | succ d ih =>
    by_cases eq : d=0
    · subst d; exact stripe_one
    rw [show 2*(d+1)+1=2*d+1+2 by omega]
    exact (ih (by omega)).next (by omega) (by omega)

theorem short_strip {d n g : Nat} (hd : 1≤d) (small : n≤2*d+1) : Strip d n g := by
  intro x p q
  exact (central hd x p (by omega)).relax (by omega)

theorem raise_strip {d n g r : Nat} (p : 1≤r) (le : r≤d) (sp : d<n)
    (h : Strip r (n-d+r) (g+(d-r))) : Strip d n g := by
  have all : ∀ j, r≤j → j≤d → Strip j (n-d+j) (g+(d-j)) := by
    intro j
    induction j with
    | zero => intros; omega
    | succ j ih =>
      intro low high
      by_cases atStart : r=j+1
      · subst r; exact h
      intro x a b
      apply lift_row (n-d) (g+(d-(j+1))) (by omega) _ _ a (by omega)
      rw [show g+(d-(j+1))+1=g+(d-j) by omega, Nat.add_comm j]
      exact ih (by omega) (by omega)
  simpa [show n-d+d=n by omega] using all d le (Nat.le_refl _)

theorem slopes {n r : Nat} (p : 1≤r) (above : 2*r≤n) :
    choose (n+1) r ≤ choose n r * 2 := by
  cases r with
  | zero => omega
  | succ r =>
    have h := adjacent n r
    have sub : (r+1)*choose n r ≤ (r+1)*choose n (r+1) := by
      have z := Nat.mul_le_mul_right (choose n r) (show (r+1)+r ≤ n by omega)
      rw [Nat.add_mul] at z
      omega
    have t := Nat.le_of_mul_le_mul_left sub (Nat.succ_pos _)
    rw [choose]
    omega

theorem cap_extend {n b r N : Nat} (p : 1≤r) (above : 2*r≤n) (le : n≤N)
    (h : choose n r ≤ 2^b) : choose N r ≤ 2^(b+(N-n)) := by
  induction N with
  | zero => omega
  | succ N ih =>
    by_cases eq : n=N+1
    · subst n; simpa using h
    have z := Nat.mul_le_mul_right 2 (ih (by omega))
    apply Nat.le_trans (slopes p (by omega))
    rw [show b+(N+1-n)=b+(N-n)+1 by omega, Nat.pow_succ]
    exact z

theorem direct {d n g r : Nat} (p : 1≤r) (le : r≤d) (sp : d<n)
    (test : 2^(n-d+r+r) < 2^(d+g+2)*choose (n-d+r) r) : Strip d n g := by
  apply raise_strip p le sp
  intro x lo hi
  by_cases small : x ≤ 2*r+1
  · exact (central p x lo small).relax (by omega)
  intro xs b nd len s
  by_cases ok : x-1-(g+(d-r))≤b
  · exact ok
  have h := count_le nd s
  rw [count,len] at h
  have z := cap_extend p (by omega) hi h
  have w := Nat.mul_le_mul_left (2^(d+g+2)) z
  rw [← Nat.pow_add] at w
  have contradiction := Nat.lt_of_lt_of_le test w
  have := Nat.pow_le_pow_right (by decide : 0<2)
    (show d+g+2+(b+(n-d+r-x)) ≤ n-d+r+r by omega)
  omega

theorem product (n k m a : Nat) :
    choose n k * choose m a ≤ choose (n+m) (k+a) := by
  induction m generalizing a with
  | zero =>
    cases a <;> simp [choose]
  | succ m ih =>
    cases a with
    | zero =>
      rw [base_zero,Nat.mul_one,Nat.add_zero]
      exact choose_mono _ (by omega)
    | succ a =>
      rw [choose,Nat.mul_add,Nat.add_succ n m,Nat.add_succ k a,choose]
      exact Nat.add_le_add (ih (a+1)) (ih a)

def Fits (d u r : Nat) := 2^(u+r+r) < 2^(d+2)*choose (u+r) r

theorem Fits.extend {d r u : Nat} {D U R : Nat} (h : Fits d u r)
    (block : 2^(U+R+R) ≤ 2^D * choose (U+R) R) :
    Fits (d+D) (u+U) (r+R) := by
  unfold Fits at *
  rw [show u+U+(r+R)+(r+R)=u+r+r+(U+R+R) by omega,
      show d+D+2=d+2+D by omega, show u+U+(r+R)=u+r+(U+R) by omega,
      Nat.pow_add, Nat.pow_add 2 (d+2) D]
  have z := Nat.mul_lt_mul_of_pos_right h (Nat.pow_pos (n:=U+R+R) (by decide : 0<2))
  apply Nat.lt_of_lt_of_le z
  apply Nat.le_trans (Nat.mul_le_mul_left _ block)
  rw [Nat.mul_mul_mul_comm]
  exact Nat.mul_le_mul_left _ (product ..)

theorem Fits.exact {d r u : Nat} (h : Fits d u r) (p : 1≤r) (le : r≤d) (pu : 0<u) :
    Strip d (d+u) 0 := by
  apply direct p le (by omega)
  rw [show d+u-d=u by omega,Nat.add_zero]
  exact h

def cert (d u r : Nat) : Bool := decide (2^(u+r+r) < 2^(d+2)*bin (u+r) r)

theorem valid_cert {d r u : Nat} (h : cert d u r = true) : Fits d u r := by
  simpa only [cert,decide_eq_true_eq, bin_eq, Fits] using h

end BinaryOR.Twins
namespace BinaryOR.Twins

theorem bootstrap {d n g : Nat} (r : Nat)
    (test : 1≤r ∧ r≤d ∧ d<n ∧
      2^(n-d+r+r) < 2^(d+g+2)*bin (n-d+r) r) : Strip d n g := by
  rw [bin_eq] at test
  exact direct test.1 test.2.1 test.2.2.1 test.2.2.2

theorem center {d n g : Nat} (test : 1≤d ∧ n≤2*d+1) : Strip d n g :=
  short_strip test.1 test.2

theorem jump {d n g : Nat} (r : Nat) (test : 1≤r ∧ r≤d ∧ d<n)
    (l : Strip r (n-d+r) (g+(d-r))) : Strip d n g :=
  raise_strip test.1 test.2.1 test.2.2 l

theorem recurrence {d n h : Nat} (test : 2≤d ∧ d<n ∧ 3≤h)
    (l : Lower d (n-1) (h-1)) (c : Lower (d-1) (n-1) (h-2)) :
    Lower d n h := by
  obtain ⟨a,b,z⟩ := test
  exact (lower_step a b l c (by omega)).relax (by omega)

theorem positive {d n h : Nat} (test : 2≤d ∧ d<n ∧ 2≤h)
    (c : Lower (d-1) (n-1) (h-1)) : Lower d n h := by
  obtain ⟨a,b,z⟩ := test
  exact (lower_step a b lower_zero c (by omega)).relax (by omega)

theorem oneQ {d n h : Nat} (m : Nat) (l : Lower d m (h-1))
    (test : 2≤h ∧ 1<bin n d ∧ 2^(h-2)+bin (m-1) d < bin n d) : Lower d n h := by
  simp only [bin_eq] at test
  obtain ⟨a,b,z⟩ := test
  rw [show h-1=h-2+1 by omega] at l
  exact (large_query l b z).relax (by omega)

theorem twoQ {d n h : Nat} (m p q : Nat) (l : Lower d m (h-1))
    (pair : p=n ∨ Lower (d-1) p (h-3))
    (single : q=m ∨ Lower (d-1) q (h-2))
    (test : 4≤h ∧ 1≤d ∧ p≤n ∧ 2^(h-3) +
        max (bin p d-bin (p-(n-(m-1))) d) (bin (q-1) (d-1)) < bin n d - bin (m-1) d) :
    Lower d n h := by
  simp only [bin_eq] at test
  obtain ⟨a,b,c,z⟩ := test
  rw [show h-1=h-3+2 by omega] at l
  rw [show h-2=h-3+1 by omega] at single
  exact (two_query b (by omega) c l pair single z).relax (by omega)

end BinaryOR.Twins
/-!
A positive pool imposes one hit. Width counts its active labels.
A profile records the widths of pairwise disjoint positive pools.
The pools themselves may overlap outside the active label set.
-/
namespace BinaryOR.Twins
open Cover

def width (xs A : Pool) := xs.length - (trim xs A).length

theorem width_len (xs A : Pool) :
    width xs A + (trim xs A).length = xs.length := Nat.sub_add_cancel (len_trim _ _)

theorem width_filter (xs A : Pool) :
    width xs A = (xs.filter A.contains).length := by
  induction xs with
  | nil => rfl
  | cons i xs ih =>
    have h := len_trim xs A
    unfold width at ih ⊢
    by_cases yes : i ∈ A
    · simp [trim_cons,yes]
      omega
    simp [trim_cons,yes]
    omega

theorem width_sub (xs A B : Pool) :
    ((trim xs B).filter A.contains) = trim (xs.filter A.contains) B := by
  simp only [trim,List.filter_filter]
  apply List.filter_congr
  intro i _
  exact Bool.and_comm _ _

theorem width_trimmed (xs A B : Pool) : width (trim xs B) A ≤ width xs A := by
  rw [width_filter,width_filter,width_sub]
  exact len_trim _ _

theorem width_iff (xs A B : Pool) :
    width (trim xs B) A = width xs A ↔ ∀ i ∈ xs, i ∈ B → i ∉ A := by
  rw [width_filter,width_filter,width_sub]
  constructor
  · intro h i hi ib ia
    have z : trim (xs.filter A.contains) B = xs.filter A.contains :=
      List.filter_sublist.eq_of_length h
    have m : i∈trim (xs.filter A.contains) B := by
      rw [z]
      simp [hi,ia]
    simp [trim,ib] at m
  · intro h
    have z : trim (xs.filter A.contains) B = xs.filter A.contains := by
      apply List.filter_eq_self.mpr
      intro i hi
      obtain ⟨ix,ia⟩ := List.mem_filter.mp hi
      have ia' : i∈A := by simpa using ia
      have nb : i∉B := fun ib => h i ix ib ia'
      simp [nb]
    rw [z]

theorem trim_length (xs A : Pool) :
    (trim xs A).length = xs.length - width xs A := by
  have := width_len xs A
  omega

theorem width_three {xs A : Pool} (nd : xs.Nodup) (big : 3≤width xs A) :
    ∃ Y : Pool, width xs Y = 3 ∧ Y ⊆ A := by
  let T := (xs.filter A.contains).take 3
  have hx : T ⊆ xs := by
    intro i hi
    exact (List.mem_filter.mp (List.mem_of_mem_take hi)).1
  have ha : T ⊆ A := by
    intro i hi
    simpa using (List.mem_filter.mp (List.mem_of_mem_take hi)).2
  have nt := (nd.filter A.contains).sublist (List.take_sublist 3 _)
  have eq : (xs.filter T.contains).Perm T := by
    apply (List.perm_ext_iff_of_nodup (nd.filter T.contains) nt).mpr
    intro i
    rw [List.mem_filter]
    have iff : T.contains i = true ↔ i∈T := by simp
    rw [iff]
    exact ⟨fun m => m.2,fun m => ⟨hx m,m⟩⟩
  refine ⟨T,?_,ha⟩
  rw [width_filter,eq.length_eq]
  unfold T
  rw [List.length_take,←width_filter,Nat.min_eq_left big]

def Apart (xs A : Pool) (E : Edges) :=
  ∀ i ∈ xs, i ∈ A → ∀ e ∈ E, i ∉ e

inductive Packs (xs : Pool) : Edges → List Nat → Prop
  | nil : Packs xs [] []
  | add {A : Pool} {a : Nat} {E : Edges} {L : List Nat} :
      width xs A = a → Apart xs A E → Packs xs E L → Packs xs (A::E) (a::L)

theorem Packs.keep {xs B : Pool} {E : Edges} {L : List Nat} (g : Packs xs E L) (sep : Apart xs B E) : Packs (trim xs B) E L := by
  induction g with
  | nil => exact .nil
  | @add A a E L w ap _ ih =>
    refine .add ((width_iff ..).mpr ?_ |>.trans w) ?_ (ih ?_)
    · exact fun i ix ib => sep i ix ib A (by simp)
    · exact fun i ix => ap i (List.mem_filter.mp ix).1
    exact fun i ix ib e he => sep i ix ib e (List.mem_cons_of_mem A he)

theorem Packs.erase {xs : Pool} {E : Edges} {L : List Nat} (g : Packs xs E L) (nd : xs.Nodup) {i : Nat}
    (sep : ∀ e ∈ E, i ∉ e) : Packs (xs.erase i) E L := by
  have p : Apart xs [i] E := by
    intro j _ hj
    have h : j=i := List.mem_singleton.mp hj
    subst j
    exact sep
  have eq : xs.erase i = trim xs [i] := by
    rw [nd.erase_eq_filter]
    apply List.filter_congr
    intro j _
    by_cases h : j=i <;> simp [h]
  rw [eq]
  exact g.keep p

theorem Packs.sum {xs : Pool} {E : Edges} {L : List Nat} (g : Packs xs E L) : L.sum ≤ xs.length := by
  induction E generalizing xs L with
  | nil => cases g; simp
  | cons A E ih =>
    cases g with
    | add w ap tail =>
      rw [List.sum_cons]
      have := width_len xs A
      have s := ih (tail.keep ap)
      omega

def threes (t : Nat) : List Nat := List.replicate t 3

theorem Packs.change {xs : Pool} {E : Edges} {t : Nat} (g : Packs xs E (threes t)) (B : Pool) :
    ∃ L, Packs (trim xs B) E L ∧ L.length=t ∧
      ∀ a ∈ L, a≤3 ∧ (trim xs B).length+3≤xs.length+a := by
  induction t generalizing E with
  | zero =>
    cases g
    exact ⟨[],.nil,rfl,by simp⟩
  | succ t ih =>
    rw [threes,List.replicate_succ] at g
    cases g with
    | @add A _ _ _ w ap tail =>
      obtain ⟨L,sm,len,all⟩ := ih tail
      refine ⟨width (trim xs B) A::L,.add rfl ?_ sm,by simp [len],?_⟩
      · exact fun i ix => ap i (List.mem_filter.mp ix).1
      intro a mem
      rcases List.mem_cons.mp mem with eq | rest
      · subst a
        have l := width_trimmed xs A B
        have c := len_trim (trim xs A) B
        rw [trim_comm] at c
        have z := width_len xs A
        have y := width_len (trim xs B) A
        omega
      exact all _ rest

theorem Packs.separate {xs B : Pool} {E : Edges} {L : List Nat} (g : Packs xs E L) (f : Packs (trim xs B) E L) :
    Apart xs B E := by
  induction g with
  | nil => intro i _ _ e he; simp at he
  | @add A a E L w ap tail ih =>
    cases f with
    | add v _ rest =>
      intro i ix ib e he
      rcases List.mem_cons.mp he with eq | r
      · subst e
        exact (width_iff ..).mp (v.trans w.symm) i ix ib
      exact ih rest i ix ib e r

theorem Packs.lower {xs : Pool} {E : Edges} {L : List Nat} {d b : Nat} (g : Packs xs E L) (nd : xs.Nodup)
    (thick : ∀ a ∈ L, 2≤a) (enough : L.length≤d)
    (s : Solves (Family xs d E) Eq b) :
    ∃ ys, ys.Nodup ∧ ys.length+L.length=xs.length ∧
      Solves (Family ys (d-L.length) []) Eq (b-L.length) := by
  induction E generalizing xs L d b with
  | nil =>
    cases g
    exact ⟨xs,nd,rfl,s⟩
  | cons A E ih =>
    cases g with
    | @add _ a _ L w ap tail =>
      have h := thick a (by simp)
      have := width_len xs A
      obtain ⟨i,j,ix,jx,ne,ia,ja⟩ := two_hits nd (q:=A) (by omega)
      have sep := ap i ix ia
      have twin : SameIncidence xs (A::E) i j := by
        refine ⟨ne,ix,jx,?_⟩
        intro e he
        rcases List.mem_cons.mp he with eq | r
        · subst e; exact ⟨fun _ => ja,fun _ => ia⟩
        simp [sep e r,ap j jx ja e r]
      rw [List.length_cons] at enough ⊢
      have sol := remove_twin nd twin (by omega) s
      have eq : dropHit i (A::E)=E := by
        simp [dropHit,ia]
        exact sep
      rw [eq] at sol
      obtain ⟨ys,ny,len,sub⟩ := ih (tail.erase nd sep) (nd.erase i)
        (fun u hu => thick u (List.mem_cons_of_mem _ hu)) (by omega) sol
      have li := List.length_erase_of_mem ix
      have lp : 0<xs.length := List.length_pos_of_mem ix
      refine ⟨ys,ny,by omega,?_⟩
      rw [show d-(L.length+1)=d-1-L.length by omega,show b-(L.length+1)=b-1-L.length by omega]
      exact sub

end BinaryOR.Twins

namespace BinaryOR.Twins
open Cover

/-- Exact population of an active disjoint hit profile, by subtraction. -/
def vol (n d : Nat) : List Nat → Nat
  | [] => bin n d
  | a::L => vol n d L - vol (n-a) d L

theorem Packs.volume {xs : Pool} {E : Edges} {L : List Nat} (g : Packs xs E L) (d : Nat) : count xs d E = vol xs.length d L := by
  induction E generalizing xs L with
  | nil =>
    cases g
    rw [count,vol,bin_eq]
  | cons A E ih =>
    cases g with
    | add w ap tail =>
      rw [count,vol,ih tail,ih (tail.keep ap),trim_length,w]

theorem vol_zero (n : Nat) (L : List Nat) : vol n 0 L = if L=[] then 1 else 0 := by
  induction L generalizing n with
  | nil => simp [vol,bin_eq,base_zero]
  | cons a L ih => simp [vol,ih]

theorem increase (L : List Nat) :
    (∀ n d, L.sum≤n → vol (n+1) (d+1) L = vol n (d+1) L + vol n d L) ∧
    (∀ n m d, L.sum≤n → n≤m → vol n d L ≤ vol m d L) := by
  induction L with
  | nil =>
    constructor
    · intro n d _
      simp only [vol,bin_eq,choose]
    intro n m d _ le
    simp only [vol,bin_eq]
    exact choose_mono d le
  | cons a L ih =>
    have step : ∀ n d, (a::L).sum≤n →
        vol (n+1) (d+1) (a::L) = vol n (d+1) (a::L)+vol n d (a::L) := by
      intro n d room
      rw [List.sum_cons] at room
      have z := ih.2 (n-a) n d (by omega) (by omega)
      have y := ih.2 (n-a) n (d+1) (by omega) (by omega)
      simp only [vol,show n+1-a=n-a+1 by omega,
        ih.1 n d (by omega),ih.1 (n-a) d (by omega)]
      omega
    refine ⟨step,?_⟩
    intro n m d room le
    induction m with
    | zero =>
      have : n=0 := by omega
      subst n; exact Nat.le_refl _
    | succ m rec =>
      by_cases eq : n=m+1
      · subst n; exact Nat.le_refl _
      apply Nat.le_trans (rec (by omega))
      cases d with
      | zero => simp [vol_zero]
      | succ d => rw [step m d (by omega)]; omega

theorem vol_mono {L : List Nat} {n m : Nat} (d : Nat) (room : L.sum≤n) (le : n≤m) :
    vol n d L ≤ vol m d L := (increase L).2 n m d room le

/-- Four possibilities for each remaining width. -/
def profiles : Nat → List (List Nat)
  | 0 => [[]]
  | t+1 => (List.range 4).flatMap (fun a => (profiles t).map (a::·))

theorem profiled {L : List Nat} {t : Nat} (len : L.length=t) (small : ∀ a∈L, a≤3) : L∈profiles t := by
  induction L generalizing t with
  | nil =>
    have : t=0 := len.symm
    subst t; simp [profiles]
  | cons a L ih =>
    rw [←len,List.length_cons,profiles]
    exact List.mem_flatMap.mpr ⟨a,List.mem_range.mpr (Nat.lt_succ_of_le (small a (by simp))),
      List.mem_map.mpr ⟨L,ih rfl (fun u h => small u (List.mem_cons_of_mem _ h)),rfl⟩⟩

end BinaryOR.Twins

namespace BinaryOR.Twins
open Cover

/-- Test each residual profile at just the largest possible population.
The first and second inequalities exclude residuals of size at most
n−4 and n−2, respectively. In the latter case a profile with a singleton
or empty pool is always rejected. The remaining n−3 frontier may
contain a new disjoint triple, or a single overlap with the first triple. -/
def localStep (d n k t p : Nat) (again mixed : Bool) (L : List Nat) : Bool :=
  let total := vol n d (threes t)
  decide (2^k + vol (n-4) d L < total) &&
  (if L.all (fun a => decide (2≤a)) then
     decide (p<n-2 ∨ 2^k < vol (n-2) d L ∨ 2^k + vol (n-2) d L < total) &&
       decide (2^k + vol (n-3) d L < total ∨
         (again=true ∧ L=threes t) ∨ (mixed=true ∧ L=[2]))
   else decide (2^k + vol (n-2) d L < total))

def trial (d n h t p : Nat) (again mixed : Bool) : Bool :=
  decide (4≤n ∧ t≤d ∧ 2*t+1≤h ∧ p≤n-2 ∧ 1<vol n d (threes t)) &&
    (profiles t).all (localStep d n (h-t-1) t p again mixed)

theorem residual {L : List Nat} {d n k t p s : Nat} {again mixed : Bool}
    (rule : localStep d n k t p again mixed L = true)
    (room : L.sum≤s) (big : 4≤n) (pl : p≤n-2)
    (sizes : ∀ a∈L, s+3≤n+a)
    (bilateral : (∀ a∈L, 2≤a) → s≤p)
    (miss : vol s d L ≤ 2^k) (hit : vol n d (threes t)-vol s d L ≤ 2^k) :
    s=n-3 ∧ ((again=true ∧ L=threes t) ∨ (mixed=true ∧ L=[2])) := by
  unfold localStep at rule
  simp only [Bool.and_eq_true,decide_eq_true_eq] at rule
  obtain ⟨cut,tail⟩ := rule
  have large : n-4 < s := by
    by_contra no
    have z := vol_mono d room (Nat.le_of_not_gt no)
    omega
  split at tail <;> simp only [Bool.and_eq_true,decide_eq_true_eq] at tail
  · rename_i thick
    have good : ∀ a∈L, 2≤a := by
      simpa only [List.all_eq_true,decide_eq_true_eq] using thick
    have sp := bilateral good
    obtain ⟨test,next⟩ := tail
    have eq : s=n-3 := by
      by_contra no
      have : s=n-2 := by omega
      rw [←this] at test
      omega
    refine ⟨eq,?_⟩
    rw [←eq] at next
    exact next.resolve_left (by omega)
  · rename_i notThick
    have short : s≤n-2 := by
      by_contra no
      apply notThick
      apply List.all_eq_true.mpr
      intro a ha
      have := sizes a ha
      exact decide_eq_true (by omega)
    have z := vol_mono d room short
    omega

def Deny (d n h t : Nat) := ∀ (xs : Pool) (E : Edges), xs.Nodup → xs.length=n →
  Packs xs E (threes t) → Solves (Family xs d E) Eq (h-t) → False

def OverlapCase (d n h : Nat) := ∀ (xs A B : Pool), xs.Nodup → xs.length=n →
  width xs A=3 → width xs B=3 → width (trim xs B) A=2 →
  Solves (Family xs d [B,A]) Eq (h-2) → False

theorem boundary {d n h t : Nat} (p : Nat) (again mixed : Bool)
    (r : trial d n h t p again mixed = true)
    (low : Lower (d-t) (p+1-t) (h-2*t))
    (tail : again=true → Deny d n h (t+1))
    (exception : mixed=true → OverlapCase d n h) : Deny d n h t := by
  intro xs E nd len shape sol
  simp only [trial,Bool.and_eq_true,decide_eq_true_eq] at r
  obtain ⟨⟨big,td,ht,pl,total⟩,checks⟩ := r
  rw [show h-t=h-t-1+1 by omega] at sol
  obtain ⟨B,neg,pos⟩ := branch nd (by rw [shape.volume,len]; exact total) sol
  obtain ⟨L,sm,l,sz⟩ := shape.change B
  have localRule := List.all_eq_true.mp checks L (profiled l (fun a ha => (sz a ha).1))
  have miss := count_le (nd_trim nd B) neg
  have hit := count_le nd pos
  rw [sm.volume] at miss
  rw [count,shape.volume,sm.volume,len] at hit
  have bilateral : (∀ a∈L, 2≤a) → (trim xs B).length≤p := by
    intro thick
    by_contra no
    obtain ⟨ys,ny,leny,sub⟩ := sm.lower (nd_trim nd B) thick (by omega) neg
    rw [l] at sub
    have contradiction := (low.more (m:=ys.length) (by omega)) _ _ ny rfl sub
    omega
  obtain ⟨eq,act⟩ := residual localRule sm.sum big pl
    (fun a ha => by rw [←len]; exact (sz a ha).2) bilateral miss hit
  have wb : width xs B=3 := by
    have := width_len xs B
    omega
  rcases act with ⟨ok,rfl⟩ | ⟨ok,rfl⟩
  · apply tail ok xs (B::E) nd len _ _
    · rw [threes,List.replicate_succ]
      exact .add wb (shape.separate sm) shape
    rw [show h-(t+1)=h-t-1 by omega]
    exact pos
  have : t=1 := l.symm
  subst t
  cases sm with
  | @add A _ E _ w _ rest =>
    cases rest
    cases shape with
    | add u _ _ =>
      apply exception ok xs A B nd len u wb w
      rw [show h-2=h-1-1 by omega]
      exact pos

theorem force_three {d n h : Nat} (r : 3≤n) (h0 : 1≤h) (l : Lower d (n-2) h)
    (start : Deny d n h 1) (many : 1<bin n d) : Lower d n (h+1) := by
  intro xs b nd len sol
  by_contra no
  rw [bin_eq] at many
  obtain ⟨A,neg,pos⟩ := branch nd (E:=[]) (d:=d) (b:=h-1)
    (by rw [count,len]; exact many) (sol.mono (by omega))
  have large : 3≤width xs A := by
    have := width_len xs A
    by_contra no
    have contradiction := (l.more (m:=(trim xs A).length) (by omega)) _ _
      (nd_trim nd A) rfl neg
    omega
  obtain ⟨Y,w,sub⟩ := width_three nd large
  apply start xs [Y] nd len
  · exact .add w (fun _ _ _ _ he => False.elim (by simp at he)) .nil
  refine pos.project ?_ (fun _ _ _ _ h => h)
  intro u hu
  obtain ⟨i,iy,wi⟩ := hu.2.1 Y (by simp)
  refine ⟨hu.1,?_,hu.2.2⟩
  intro e he
  have : e=A := List.mem_singleton.mp he
  subst e
  exact ⟨i,sub iy,wi⟩

end BinaryOR.Twins
namespace BinaryOR.Twins
open Cover

/-- If the first two hits overlap we can still count labels by two
successive subtractions. Here r labels of A lie outside B. -/
def cross (n d a b r : Nat) :=
  bin n d - bin (n-a) d - (bin (n-b) d - bin (n-b-r) d)

theorem cross_eq (xs A B : Pool) (d : Nat) :
    count xs d [B,A] =
      cross xs.length d (width xs A) (width xs B) (width (trim xs B) A) := by
  simp only [count,cross,bin_eq]
  rw [← trim_length,← trim_length,← trim_length]

end BinaryOR.Twins
/-!
Three active labels in each of the first two pools. For pools with
one common label, a third miss retaining that label allows it to be
fixed as marked. If it is lost, each pool has width at most two and
the pools are now disjoint.
-/
namespace BinaryOR.Twins
open Cover

theorem overlap_width (xs A B : Pool) :
    width xs A = width (trim xs B) A + overlap xs A B := by
  have i := inclusion xs A B
  have h := width_len xs A
  have w := width_len (trim xs B) A
  unfold overlap
  rw [trim_comm xs A B] at i ⊢
  omega

theorem overlap_sym (xs A B : Pool) : overlap xs A B = overlap xs B A := by
  unfold overlap
  rw [trim_comm xs A B]
  omega

theorem width_drop (xs A Y : Pool) :
    (trim xs Y).length+width xs A ≤ xs.length+width (trim xs Y) A := by
  have z := len_trim (trim xs A) Y
  rw [trim_comm] at z
  have a := width_len xs A
  have b := width_len (trim xs Y) A
  omega

theorem common_exists {xs A B : Pool} (h : width (trim xs B) A < width xs A) :
    ∃ i, i ∈ xs ∧ i ∈ A ∧ i ∈ B := by
  by_contra no
  have t : ∀ i∈xs, i∈B → i∉A := fun i ix ib ia => no ⟨i,ix,ia,ib⟩
  exact Nat.ne_of_lt h ((width_iff ..).mpr t)

theorem fixing_common {xs A B : Pool} {d n k b : Nat} (g : width (trim xs B) A < width xs A)
    (nd : xs.Nodup) (positive : 1≤d)
    (sol : Solves (Family xs d [B,A]) Eq b)
    (low : Lower (d-1) n k) (large : n+1≤xs.length) : k≤b := by
  obtain ⟨i,ix,ia,ib⟩ := common_exists g
  have sub : Solves (fun u => Family xs d [] u ∧ u i=true) Eq b := by
    refine sol.project ?_ (fun _ _ _ _ h => h)
    rintro u ⟨hw,ui⟩
    refine ⟨hw.1,?_,hw.2.2⟩
    intro e he
    simp at he
    rcases he with rfl | rfl
    · exact ⟨i,ib,ui⟩
    exact ⟨i,ia,ui⟩
  have y := eliminate ix nd positive sub
  exact (low.more (m:=xs.length-1) (by omega)) _ _ (nd.erase i)
    (List.length_erase_of_mem ix) y

theorem cross_drop {d a b r s : Nat} (pd : 1≤d) (room : b+r≤s) (oa : a=r+1) (ob : 1≤b) :
    cross s d a b r ≤ bin (s-1) (d-1) + vol (s-1) d [b-1,r] := by
  cases d with
  | zero => omega
  | succ d =>
    simp only [cross,vol,bin_eq,Nat.add_sub_cancel]
    rw [show s-1-r=s-a by omega,show s-1-(b-1)=s-b by omega]
    have add : choose s (d+1) = choose (s-1) (d+1)+choose (s-1) d := by
      cases s with
      | zero => omega
      | succ s => rw [choose,Nat.add_sub_cancel]
    omega

def twinCut (d n h : Nat) : Bool :=
  let total := cross n d 3 3 2
  decide (1≤d ∧ 4≤n ∧ 3≤h ∧ 1<total) &&
  (List.range 3).all (fun j => (List.range 3).all (fun i =>
    decide (2^(h-3) + vol (n-1) d [j,i] < total ∧
      2^(h-3) + (bin (n-4) (d-1) + vol (n-4) d [j,i]) < total)))

theorem twinCut_bound {d n a b r s h : Nat} (test : twinCut d n h=true)
    (res : b+r≤s) (ar : r≤a) (nr : r≤2) (nb : b≤3)
    (one : a≤r+1) (pair : a=r → b≤2) (small : a=r → s≤n-1) (shared : r<a → 1≤b)
    (fix : r<a → s≤n-3) :
    2^(h-3) + cross s d a b r < cross n d 3 3 2 := by
  simp only [twinCut,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,
    List.mem_range] at test
  obtain ⟨⟨pd,nn,hh,tot⟩,limits⟩ := test
  by_cases z : a=r
  · have h1 := (limits b (by have := pair z; omega) r (by omega)).1
    have larger := vol_mono d (L:=[b,r]) (by simpa using res) (small z)
    have eq : cross s d a b r = vol s d [b,r] := by simp [cross,vol,z]
    rw [eq]
    omega
  have j := (limits (b-1) (by omega) r (by omega)).2
  have t := fix (by omega)
  by_cases pos : 1≤b
  · have lim := cross_drop pd res (by omega : a=r+1) pos
    have larger := vol_mono d (L:=[b-1,r]) (n:=s-1) (m:=n-4)
      (by simp; omega) (by omega)
    have more : bin (s-1) (d-1) ≤ bin (n-4) (d-1) := by
      rw [bin_eq,bin_eq]
      exact choose_mono _ (by omega)
    omega
  exact False.elim (pos (shared (by omega)))

theorem overlap_case {d n h : Nat} (test : twinCut d n h=true)
    (low : Lower (d-1) (n-3) (h-2)) : OverlapCase d n h := by
  intro xs A B nd len u v w sol
  have head := test
  simp only [twinCut,Bool.and_eq_true,decide_eq_true_eq] at head
  obtain ⟨⟨pd,nn,hh,total⟩,_⟩ := head
  have base := cross_eq xs A B d
  rw [len,u,v,w] at base
  rw [show h-2=h-3+1 by omega] at sol
  obtain ⟨Y,neg,pos⟩ := branch nd (by rw [base]; exact total) sol
  have hit := count_le nd pos
  rw [count,base,cross_eq] at hit
  have h0 := overlap_width xs A B
  have h1 := overlap_trim xs A B Y
  have h2 := overlap_width (trim xs Y) A B
  have h3 := overlap_width (trim xs Y) B A
  rw [overlap_sym (trim xs Y) B A] at h3
  have h4 := width_trimmed (trim xs B) A Y
  rw [trim_comm] at h4
  have h5 := width_trimmed (trim xs A) B Y
  rw [trim_comm] at h5
  have h6 := overlap_width xs B A
  rw [overlap_sym xs B A] at h6
  have h7 := width_trimmed xs B Y
  have h8 := width_drop xs A Y
  have h9 := width_len (trim xs Y) B
  have ha := width_len (trim (trim xs Y) B) A
  have hb := twinCut_bound (s:=(trim xs Y).length) (a:=width (trim xs Y) A)
    (b:=width (trim xs Y) B) (r:=width (trim (trim xs Y) B) A) test
    (by omega) (by omega) (by omega) (by omega) (by omega)
    (by intro; omega) (by intro; omega) (by intro; omega)
  have hc : width (trim (trim xs Y) B) A < width (trim xs Y) A →
      (trim xs Y).length≤n-3 := by
    intro active
    by_contra no
    have contradiction := fixing_common active (nd_trim nd Y) pd neg low (by omega)
    omega
  have := hb hc
  omega

end BinaryOR.Twins

namespace BinaryOR.Twins
open Cover

theorem active_width {xs Y : Pool} (nd : xs.Nodup) (ny : Y.Nodup) (sub : Y⊆xs) :
    width xs Y = Y.length := by
  rw [width_filter]
  apply List.Perm.length_eq
  apply (List.perm_ext_iff_of_nodup (nd.filter Y.contains) ny).mpr
  intro i
  rw [List.mem_filter]
  have iff : Y.contains i = true ↔ i∈Y := by simp
  rw [iff]
  exact ⟨fun t => t.2,fun t => ⟨sub t,t⟩⟩

theorem partial_triple {xs A B : Pool} (nd : xs.Nodup) (w : width xs A=3)
    (big : 3≤width xs B) (common : width (trim xs B) A=2) :
    ∃ Y : Pool, Y⊆B ∧ width xs Y=3 ∧ width (trim xs Y) A=2 := by
  obtain ⟨i,ix,ia,ib⟩ := common_exists (xs:=xs) (A:=A) (B:=B) (by omega)
  have pa := overlap_width xs A B
  have pb := overlap_width xs B A
  rw [overlap_sym xs B A] at pb
  have := width_len (trim xs A) B
  obtain ⟨u,v,ux,vx,uv,ub,vb⟩ := two_hits (nd_trim nd A) (q:=B) (by omega)
  have ni : i∉trim xs A := by simp [trim,ia]
  have iu : i≠u := fun e => ni (e.symm ▸ ux)
  have iv : i≠v := fun e => ni (e.symm ▸ vx)
  let Y := [i,u,v]
  have fy : Y⊆xs := by
    have x := (List.mem_filter.mp ux).1
    have y := (List.mem_filter.mp vx).1
    simp [Y,ix,x,y]
  have wy : width xs Y=3 := active_width nd (by simp [Y,iu,iv,uv]) fy
  have yr : width (trim xs A) Y=2 := by
    have eq : trim (trim xs A) Y = trim (trim xs A) [u,v] := by
      apply List.filter_congr
      intro j jx
      have ne : j≠i := fun e => ni (e ▸ jx)
      simp [Y,ne]
    have zz : width (trim xs A) [u,v]=2 :=
      active_width (nd_trim nd A) (by simp [uv]) (by simp [ux,vx])
    unfold width at zz ⊢
    rw [eq]
    exact zz
  have sa := overlap_width xs A Y
  have sy := overlap_width xs Y A
  rw [overlap_sym xs Y A] at sy
  exact ⟨Y,by simp [Y,ib,ub,vb],wy,by omega⟩

theorem pair_inside {xs A B : Pool} {d n k b : Nat} (nd : xs.Nodup) (pd : 1≤d) (w : width xs A=3)
    (few : width (trim xs B) A≤1)
    (sol : Solves (Family xs d [B,A]) Eq b)
    (low : Lower (d-1) n k) (large : n+1≤xs.length) : k≤b-1 := by
  have eq := width_len (xs.filter A.contains) B
  rw [←width_sub,←width_filter,←width_filter] at eq
  have inF := width_len (xs.filter A.contains) B
  have x3 : (xs.filter A.contains).length=3 := (width_filter ..).symm.trans w
  obtain ⟨u,v,ux,vx,uv,ub,vb⟩ :=
    two_hits (nd.filter A.contains) (q:=B) (by omega)
  obtain ⟨uix,ua⟩ := List.mem_filter.mp ux
  obtain ⟨vix,va⟩ := List.mem_filter.mp vx
  have subs : [u,v]⊆A := by
    have mu : u∈A := by simpa using ua
    have mv : v∈A := by simpa using va
    simp [mu,mv]
  have subt : [u,v]⊆B := by simp [ub,vb]
  have sub : Solves (Family xs d [[u,v]]) Eq b := by
    refine sol.project ?_ (fun _ _ _ _ h => h)
    intro z hz
    obtain ⟨i,mem,zi⟩ := hz.2.1 [u,v] (by simp)
    refine ⟨hz.1,?_,hz.2.2⟩
    intro e he
    simp only [List.mem_cons,List.not_mem_nil,or_false] at he
    rcases he with rfl|rfl
    · exact ⟨i,subt mem,zi⟩
    exact ⟨i,subs mem,zi⟩
  have y := positive_pool nd pd uix vix uv (by simp : u∈[u,v]) (by simp) sub
  exact (low.more (m:=xs.length-1) (by omega)) _ _ (nd.erase u)
    (List.length_erase_of_mem uix) y

theorem smaller_second {xs A B Y : Pool} {d b : Nat} (sub : Y⊆B) (sol : Solves (Family xs d [B,A]) Eq b) :
    Solves (Family xs d [Y,A]) Eq b := by
  refine sol.project ?_ (fun _ _ _ _ h => h)
  intro z hz
  refine ⟨hz.1,?_,hz.2.2⟩
  intro e he
  rcases List.mem_cons.mp he with eq | r
  · subst e
    obtain ⟨i,iy,zi⟩ := hz.2.1 Y (by simp)
    exact ⟨i,sub iy,zi⟩
  exact hz.2.1 e (List.mem_cons_of_mem _ r)

theorem combo {d n h : Nat} (test : twinCut d n h = true) (many : 1<vol n d [3])
    (low : Lower (d-1) (n-3) (h-2))
    (next : Deny d n h 2) : Deny d n h 1 := by
  intro xs E nd len shape sol
  have head := test
  simp only [twinCut,Bool.and_eq_true,decide_eq_true_eq] at head
  obtain ⟨⟨pd,nn,hh,_⟩,_⟩ := head
  cases shape with
  | @add A _ E _ w _ rest =>
    cases rest
    rw [show h-1=h-2+1 by omega] at sol
    have one : Packs xs [A] [3] := .add w (by simp [Apart]) .nil
    obtain ⟨B,neg,pos⟩ := branch nd (by rw [one.volume,len]; exact many) sol
    have atLeast : 2≤width (trim xs B) A := by
      by_contra no
      have v := pair_inside nd pd w (by omega) pos low (by omega)
      omega
    have wb : 3≤width xs B := by
      have := width_len (trim xs B) A
      have g := width_len xs B
      by_contra no
      have v := pair_limit low (nd_trim nd B) pd (q:=A) (by omega) (by omega) neg
      omega
    by_cases c : width (trim xs B) A=2
    · obtain ⟨Y,sub,wy,cy⟩ := partial_triple nd w wb c
      exact overlap_case test low xs A Y nd len w wy cy (smaller_second sub pos)
    have avoid := (width_iff xs A B).mp (by have := width_trimmed xs A B; omega)
    obtain ⟨Y,wy,sub⟩ := width_three nd wb
    have sep : Apart xs Y [A] := by
      intro i ix iy e he
      have : e=A := List.mem_singleton.mp he
      subst e
      exact avoid i ix (sub iy)
    exact next xs [Y,A] nd len (.add wy sep one) (smaller_second sub pos)

end BinaryOR.Twins
namespace BinaryOR.Twins
open Cover

/-- Two distinguished hit pools, plus mutually disjoint remaining pools. -/
structure Cluster (xs A B : Pool) (E : Edges) (a b k : Nat) (L : List Nat) : Prop where
  wa : width xs A = a
  wb : width xs B = b
  common : overlap xs A B = k
  pa : Apart xs A E
  pb : Apart xs B E
  pack : Packs xs E L

def sizeC (n d a b k : Nat) (L : List Nat) :=
  vol n d L - vol (n-a) d L - (vol (n-b) d L - vol (n-b-(a-k)) d L)

theorem Cluster.counted {xs A B : Pool} {E : Edges} {L : List Nat} {a b k : Nat} (r : Cluster xs A B E a b k L) (d : Nat) :
    count xs d (B::A::E) = sizeC xs.length d a b k L := by
  have sa := r.pack.keep r.pa
  have sb := r.pack.keep r.pb
  have pair : Apart (trim xs B) A E :=
    fun i ix => r.pa i (List.mem_filter.mp ix).1
  have w := overlap_width xs A B
  rw [r.wa,r.common] at w
  have e : width (trim xs B) A=a-k := by omega
  rw [count,count,count,r.pack.volume,sa.volume,sb.volume,(sb.keep pair).volume]
  rw [trim_length (trim xs B) A,e,trim_length xs B,trim_length xs A,r.wa,r.wb]
  rfl

def outside (xs : Pool) (E : Edges) := E.foldl trim xs

theorem outside_trim (xs Y : Pool) (E : Edges) :
    outside (trim xs Y) E = trim (outside xs E) Y := by
  induction E generalizing xs with
  | nil => rfl
  | cons A E ih =>
    change outside (trim (trim xs Y) A) E = trim (outside (trim xs A) E) Y
    rw [trim_comm,ih]

theorem Packs.outside_len {xs : Pool} {E : Edges} {L : List Nat} (g : Packs xs E L) :
    (outside xs E).length + L.sum = xs.length := by
  induction E generalizing xs L with
  | nil => cases g; simp [outside]
  | cons A E ih =>
    cases g with
    | add w ap tail =>
      change (outside (trim xs A) E).length + _ = _
      rw [List.sum_cons]
      have := width_len xs A
      have z := ih (tail.keep ap)
      omega

theorem Cluster.labels {xs A B : Pool} {E : Edges} {L : List Nat} {a b k : Nat} (r : Cluster xs A B E a b k L) :
    (outside xs (B::A::E)).length + (a+b-k+L.sum) = xs.length := by
  have pair : Apart (trim xs B) A E :=
    fun i ix => r.pa i (List.mem_filter.mp ix).1
  have rest := ((r.pack.keep r.pb).keep pair).outside_len
  have u := width_len xs B
  have v := width_len (trim xs B) A
  have w := overlap_width xs A B
  rw [r.wb] at u
  rw [r.wa,r.common] at w
  change (outside (trim (trim xs B) A) E).length + _ = _
  omega

end BinaryOR.Twins

namespace BinaryOR.Twins
open Cover

theorem Packs.active {xs : Pool} {E : Edges} {L : List Nat} (p : Packs xs E L) (good : ∀ e∈E, 1≤width xs e) :
    ∀ j∈L, 1≤j := by
  induction p with
  | nil => intro j hj; simp at hj
  | @add A a E L w _ _ ih =>
    intro j hj
    rcases List.mem_cons.mp hj with eq | r
    · rw [eq,←w]
      exact good A (by simp)
    exact ih (fun e he => good e (List.mem_cons_of_mem _ he)) j r

theorem positive_width {xs : Pool} {E : Edges} {d : Nat} (nd : xs.Nodup) (live : 0<count xs d E) :
    ∀ e∈E, 1≤width xs e := by
  obtain ⟨S,card,eq⟩ := enumeration nd d E
  obtain ⟨u,hu⟩ := Finset.card_pos.mp (card.symm ▸ live)
  have good := (eq u).mp hu
  intro e he
  obtain ⟨i,ie,mi⟩ := good.2.1 e he
  have ix : i∈xs := by
    by_contra no
    rw [good.2.2 i no] at mi
    contradiction
  rw [width_filter]
  exact List.length_pos_of_mem (a:=i) (by simp [ix,ie])

abbrev Admitted := Nat → Nat → Nat → Nat → List Nat → Bool

def allows (n a b k t s x y z : Nat) (L : List Nat) : Prop :=
  z≤k ∧ z≤x ∧ z≤y ∧ x-z≤a-k ∧ y-z≤b-k ∧
  s+(a+b-k+3*t)≤n+(x+y-z+L.sum)

def guardC (n a b k t s x y z : Nat) (L : List Nat) : Bool :=
  decide (z≤k ∧ z≤x ∧ z≤y ∧ x-z≤a-k ∧ y-z≤b-k ∧
    s+(a+b-k+3*t)≤n+(x+y-z+L.sum))

def filterC (d n h a b k t s x y z : Nat) (act : Admitted) (L : List Nat) : Bool :=
  if L.all (fun j => decide (1≤j)) && guardC n a b k t s x y z L then
    let total := sizeC n d a b k (threes t)
    let remain := sizeC s d x y z L
    decide (2^h<remain ∨ 2^h+remain<total) || act s x y z L
  else true

def proofC (m d n h a b k t : Nat) (act : Admitted) : Bool :=
  let total := sizeC n d a b k (threes t)
  decide (1<total ∧ 2^h+bin (n-m) d < total) &&
  (List.range m).all (fun i =>
    (List.range a).all (fun x =>
      (List.range b).all (fun y =>
        (List.range (k+1)).all (fun z =>
          (profiles t).all (filterC d n h a b k t (n-i) (x+1) (y+1) z act)))))

theorem proofC_valid {L : List Nat} {d n h t a b k x y z s m : Nat} {act : Admitted} (test : proofC m d n h a b k t act=true)
    (bounds : n-m<s ∧ s≤n ∧ 1≤x ∧ x≤a ∧ 1≤y ∧ y≤b ∧ z≤k)
    (active : ∀ j∈L, 1≤j) (guard : allows n a b k t s x y z L)
    (profile : L∈profiles t)
    (left : sizeC s d x y z L≤2^h)
    (right : sizeC n d a b k (threes t)-sizeC s d x y z L≤2^h) :
    act s x y z L=true := by
  have v := (Bool.and_eq_true _ _).mp test
  have v0 := List.all_eq_true.mp v.2 (n-s) (List.mem_range.mpr (by omega))
  have v1 := List.all_eq_true.mp v0 (x-1) (List.mem_range.mpr (by omega))
  have v2 := List.all_eq_true.mp v1 (y-1) (List.mem_range.mpr (by omega))
  have v3 := List.all_eq_true.mp v2 z (List.mem_range.mpr (by omega))
  have r := List.all_eq_true.mp v3 L profile
  rw [show n-(n-s)=s by omega,show x-1+1=x by omega,show y-1+1=y by omega] at r
  have ok : L.all (fun j => decide (1≤j))=true := by
    simp only [List.all_eq_true,decide_eq_true_eq]
    exact active
  have go : guardC n a b k t s x y z L=true := decide_eq_true guard
  simp only [filterC,ok,go,Bool.true_and,if_true,Bool.or_eq_true,decide_eq_true_eq] at r
  exact r.resolve_left (by omega)

theorem Cluster.guard {xs A B Y : Pool} {E : Edges} {L : List Nat} {t a b k x y z : Nat} (base : Cluster xs A B E a b k (threes t))
    (after : Cluster (trim xs Y) A B E x y z L) :
    allows xs.length a b k t (trim xs Y).length x y z L := by
  have u := overlap_trim xs A B Y
  have ax := overlap_width xs A B
  have ay := overlap_width xs B A
  have bx := overlap_width (trim xs Y) A B
  have by' := overlap_width (trim xs Y) B A
  rw [overlap_sym xs B A] at ay
  rw [overlap_sym (trim xs Y) B A] at by'
  have nx := width_trimmed (trim xs B) A Y
  have ny := width_trimmed (trim xs A) B Y
  rw [trim_comm] at nx ny
  rw [base.wa,base.common] at ax
  rw [base.wb,base.common] at ay
  rw [after.wa,after.common] at bx
  rw [after.wb,after.common] at by'
  rw [base.common,after.common] at u
  have a1 := base.labels
  have a2 := after.labels
  have drops := len_trim (outside xs (B::A::E)) Y
  rw [outside_trim] at a2
  have r : (threes t).sum=3*t := by simp [threes,Nat.mul_comm]
  rw [r] at a1
  unfold allows
  omega

end BinaryOR.Twins

namespace BinaryOR.Twins
open Cover

theorem countTop (xs : Pool) (d : Nat) (E : Edges) : count xs d E ≤ choose xs.length d := by
  induction E with
  | nil => exact Nat.le_refl _
  | cons A E ih =>
    rw [count]
    exact Nat.le_trans (Nat.sub_le _ _) ih

/-- The obstruction threshold is the larger child capacity at a
putative query. Every legal residual shape is admitted explicitly. -/
theorem Cluster.step {xs A B : Pool} {E : Edges} {d n h t a b k m : Nat} {act : Admitted} (nd : xs.Nodup) (len : xs.length=n)
    (base : Cluster xs A B E a b k (threes t))
    (sol : Solves (Family xs d (B::A::E)) Eq (h+1))
    (test : proofC m d n h a b k t act=true) :
    ∃ (Y : Pool) (x y z : Nat) (L : List Nat),
      Solves (Family (trim xs Y) d (B::A::E)) Eq h ∧
      Solves (Family xs d (Y::B::A::E)) Eq h ∧
      Cluster (trim xs Y) A B E x y z L ∧
      act (trim xs Y).length x y z L=true := by
  have chk := test
  simp only [proofC,Bool.and_eq_true,decide_eq_true_eq] at chk
  obtain ⟨⟨many,small⟩,_⟩ := chk
  obtain ⟨Y,neg,pos⟩ := branch nd (by rw [base.counted,len]; exact many) sol
  have left := count_le (nd_trim nd Y) neg
  have right := count_le nd pos
  rw [count,base.counted,len] at right
  rw [bin_eq] at small
  have live : 0<count (trim xs Y) d (B::A::E) := by omega
  have short : n-m < (trim xs Y).length := by
    by_contra no
    have le := choose_mono d (Nat.le_of_not_gt no)
    have cap := countTop (trim xs Y) d (B::A::E)
    omega
  have good := positive_width (nd_trim nd Y) live
  obtain ⟨R,pack,rl,wid⟩ := base.pack.change Y
  have after : Cluster (trim xs Y) A B E (width (trim xs Y) A)
      (width (trim xs Y) B) (overlap (trim xs Y) A B) R :=
    ⟨rfl,rfl,rfl,fun i ix => base.pa i (List.mem_filter.mp ix).1,
      fun i ix => base.pb i (List.mem_filter.mp ix).1,pack⟩
  refine ⟨Y,_,_,_,R,neg,pos,after,?_⟩
  rw [after.counted] at left right
  have guard := base.guard after
  rw [len] at guard
  apply proofC_valid test _ _ guard (profiled rl (fun j hj => (wid j hj).1)) left right
  · refine ⟨short,by rw [←len]; exact len_trim _ _,good A (by simp),?_,good B (by simp),?_,?_⟩
    · rw [←base.wa]; exact width_trimmed .. 
    · rw [←base.wb]; exact width_trimmed ..
    rw [←base.common]
    exact overlap_trim ..
  exact pack.active (fun e he => good e (by simp [he]))

def Against (d n h a b k t : Nat) :=
  ∀ (xs A B : Pool) (E : Edges), xs.Nodup → xs.length=n →
    Cluster xs A B E a b k (threes t) → Solves (Family xs d (B::A::E)) Eq h → False

def noneC : Admitted := fun _ _ _ _ _ => false

theorem endC {d n h t a b k : Nat} (m : Nat) (test : proofC m d n h a b k t noneC=true) :
    Against d n (h+1) a b k t := by
  intro xs A B E nd len base sol
  obtain ⟨_,_,_,_,_,_,_,_,bad⟩ := base.step nd len sol test
  contradiction

end BinaryOR.Twins

namespace BinaryOR.Twins
open Cover

theorem Packs.length {xs : Pool} {E : Edges} {L : List Nat} (p : Packs xs E L) : E.length=L.length := by
  induction p with
  | nil => rfl
  | add w a tail ih => simp only [List.length_cons,ih]

def postMiss (s a b k t : Nat) : Admitted := fun u x y z R =>
  decide (u=s ∧ x=a ∧ y=b ∧ z=k ∧ R=threes t)

theorem afterC {d n h t a b k : Nat} (m s x y z : Nat)
    (test : proofC m d n h a b k t (postMiss s x y z t)=true)
    (next : Against d s h x y z t) :
    Against d n (h+1) a b k t := by
  intro xs A B E nd len base sol
  obtain ⟨Y,u,v,w,R,neg,_,new,ok⟩ := base.step nd len sol test
  simp only [postMiss,decide_eq_true_eq] at ok
  obtain ⟨e,rfl,rfl,rfl,rfl⟩ := ok
  exact next _ A B E (nd_trim nd Y) e new neg

theorem Cluster.shared {xs A B : Pool} {E : Edges} {L : List Nat} {d h t a b k s : Nat} (base : Cluster xs A B E a b k L)
    (nd : xs.Nodup) (over : 0<k) (thick : ∀ i∈L, 2≤i)
    (td : t+1≤d) (th : t≤h) (len : L.length=t)
    (large : s≤xs.length) (low : Lower (d-1-t) (s-1-t) (h+1-t))
    (sol : Solves (Family xs d (B::A::E)) Eq h) : False := by
  have w := overlap_width xs A B
  rw [base.common] at w
  obtain ⟨i,ix,ia,ib⟩ := common_exists (xs:=xs) (A:=A) (B:=B) (by omega)
  have sep := base.pa i ix ia
  have forced : Solves (fun u => Family xs d (B::A::E) u ∧ u i=true) Eq h :=
    sol.project (fun u hu => hu.1) (fun _ _ _ _ h => h)
  have sub := eliminate ix nd (by omega : 1≤d) forced
  have eq : dropHit i (B::A::E)=E := by
    simp [dropHit,ia,ib]
    exact sep
  rw [eq] at sub
  obtain ⟨ys,ny,ly,plain⟩ := (base.pack.erase nd sep).lower (nd.erase i) thick (by omega) sub
  rw [len] at plain
  have ex := List.length_erase_of_mem ix
  have impossible := (low.more (m:=ys.length) (by omega)) _ _ ny rfl plain
  omega

def ifShared (s : Nat) : Admitted := fun u _ _ z R =>
  decide (s≤u ∧ 0<z) && R.all (fun i => decide (2≤i))

theorem sharedC {d n h t a b k : Nat} (m s : Nat)
    (test : proofC m d n h a b k t (ifShared s)=true)
    (small : t+1≤d ∧ t≤h)
    (low : Lower (d-1-t) (s-1-t) (h+1-t)) :
    Against d n (h+1) a b k t := by
  intro xs A B E nd len base sol
  obtain ⟨Y,u,v,w,R,neg,_,new,ok⟩ := base.step nd len sol test
  simp only [ifShared,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true] at ok
  have a1 := base.pack.length
  have a2 := new.pack.length
  rw [threes,List.length_replicate] at a1
  exact new.shared (nd_trim nd Y) ok.1.2 ok.2 small.1 small.2 (by omega) ok.1.1 low neg

end BinaryOR.Twins

namespace BinaryOR.Twins
open Cover

theorem restrict_hits {xs : Pool} {E F : Edges} {d h : Nat} (rel : ∀ e∈E, e∈F)
    (sol : Solves (Family xs d E) Eq h) :
    Solves (Family xs d F) Eq h :=
  sol.project (fun _ g => ⟨g.1,fun e he => g.2.1 _ (rel e he),g.2.2⟩)
    (fun _ _ _ _ v => v)

def altC (n : Nat) : Admitted := fun s x y z _ =>
  decide ((n-2≤s ∧ 0<z) ∨ (n-1≤s ∧ z=0 ∧ x=2 ∧ y=2) ∨
    (s=n-3 ∧ x=3 ∧ y=3))

theorem overlapAdvanced {d n h : Nat} (m : Nat)
    (test : proofC m d n (h-3) 3 3 1 0 (altC n)=true)
    (small : 2≤d ∧ 4≤n ∧ 6≤h)
    (low : Lower (d-1) (n-3) (h-2))
    (lowtwo : Lower (d-2) (n-3) (h-4))
    (next : Against d n (h-3) 3 3 1 1) : OverlapCase d n h := by
  intro xs A B nd len u v w sol
  have o := overlap_width xs A B
  have base : Cluster xs A B [] 3 3 1 (threes 0) :=
    ⟨u,v,by omega,by simp [Apart],by simp [Apart],.nil⟩
  rw [show h-2=h-3+1 by omega] at sol
  obtain ⟨Y,x,y,z,R,neg,pos,new,ok⟩ := base.step nd len sol test
  simp only [altC,decide_eq_true_eq] at ok
  have e := overlap_width (trim xs Y) A B
  rw [new.wa,new.common] at e
  rcases ok with ⟨size,active⟩ | ⟨size,rfl,rfl,rfl⟩ | ⟨size,rfl,rfl⟩
  · have := fixing_common (A:=A) (B:=B) (by rw [new.wa]; omega)
      (nd_trim nd Y) (by omega) neg low (by omega)
    omega
  · have sep : Apart (trim xs Y) B [A] := by
      intro i ix ib Z hz
      have : Z=A := List.mem_singleton.mp hz
      subst Z
      exact (width_iff ..).mp (e.symm.trans new.wa.symm) i ix ib
    have p : Packs (trim xs Y) [B,A] [2,2] :=
      .add new.wb sep (.add new.wa (by simp [Apart]) .nil)
    obtain ⟨ys,ny,ly,plain⟩ := p.lower (nd_trim nd Y)
      (by simp) (by simp;omega) neg
    change ys.length+2=(trim xs Y).length at ly
    change Solves (Family ys (d-2) []) Eq (h-3-2) at plain
    have := (lowtwo.more (m:=ys.length) (by omega)) _ _ ny rfl plain
    omega
  have wy : width xs Y=3 := by rw [width,len,size];omega
  have pa : Apart xs A [Y] := by
    intro i ix ia Z hz
    have : Z=Y := List.mem_singleton.mp hz
    subst Z
    exact fun iy => (width_iff ..).mp (new.wa.trans u.symm) i ix iy ia
  have pb : Apart xs B [Y] := by
    intro i ix ib Z hz
    have : Z=Y := List.mem_singleton.mp hz
    subst Z
    exact fun iy => (width_iff ..).mp (new.wb.trans v.symm) i ix iy ib
  apply next xs A B [Y] nd len ⟨u,v,base.common,pa,pb,.add wy (by simp [Apart]) .nil⟩
  exact restrict_hits (by intro e he; simp at he ⊢; tauto) pos

theorem extended {d n h : Nat} (head : 1≤d ∧ 4≤n ∧ 3≤h) (caseAB : OverlapCase d n h) (many : 1<vol n d [3])
    (low : Lower (d-1) (n-3) (h-2))
    (next : Deny d n h 2) : Deny d n h 1 := by
  intro xs E nd len shape sol
  obtain ⟨pd,nn,hh⟩ := head
  cases shape with
  | @add A _ E _ w _ rest =>
    cases rest
    rw [show h-1=h-2+1 by omega] at sol
    have one : Packs xs [A] [3] := .add w (by simp [Apart]) .nil
    obtain ⟨B,neg,pos⟩ := branch nd (by rw [one.volume,len]; exact many) sol
    have atLeast : 2≤width (trim xs B) A := by
      by_contra no
      have v := pair_inside nd pd w (by omega) pos low (by omega)
      omega
    have wb : 3≤width xs B := by
      have := width_len (trim xs B) A
      have g := width_len xs B
      by_contra no
      have v := pair_limit low (nd_trim nd B) pd (q:=A) (by omega) (by omega) neg
      omega
    by_cases c : width (trim xs B) A=2
    · obtain ⟨Y,sub,wy,cy⟩ := partial_triple nd w wb c
      exact caseAB xs A Y nd len w wy cy (smaller_second sub pos)
    have avoid := (width_iff xs A B).mp (by have := width_trimmed xs A B; omega)
    obtain ⟨Y,wy,sub⟩ := width_three nd wb
    have sep : Apart xs Y [A] := by
      intro i ix iy e he
      have : e=A := List.mem_singleton.mp he
      subst e
      exact avoid i ix (sub iy)
    exact next xs [Y,A] nd len (.add wy sep one) (smaller_second sub pos)

end BinaryOR.Twins

namespace BinaryOR.Twins
open Cover

def oneShort : List Nat → Bool
  | [] => false
  | u::L => decide (u=2 ∧ L=threes L.length) || (decide (u=3) && oneShort L)

theorem Packs.extract {xs B : Pool} {E : Edges} {L : List Nat} {t : Nat} (shape : Packs xs E (threes t)) (after : Packs (trim xs B) E L)
    (short : oneShort L = true) :
    ∃ (A : Pool) (F : Edges), width xs A=3 ∧ width (trim xs B) A=2 ∧
      Apart xs A F ∧ Apart xs B F ∧ Packs xs F (threes (t-1)) ∧
      E⊆A::F ∧ A::F⊆E := by
  induction t generalizing E L with
  | zero =>
    cases shape
    cases after
    contradiction
  | succ t ih =>
    rw [threes,List.replicate_succ] at shape
    cases shape with
    | @add C _ E _ wc sep rest =>
      cases after with
      | @add _ v _ R wv _ tail =>
        have l := rest.length
        rw [List.length_replicate] at l
        have size := tail.length.symm.trans l
        simp only [oneShort,Bool.or_eq_true,Bool.and_eq_true,decide_eq_true_eq,size] at short
        rcases short with ⟨rfl,rfl⟩ | ⟨rfl,sub⟩
        · exact ⟨C,E,wc,wv,sep,rest.separate tail,rest,by simp,by simp⟩
        have pos : 1≤t := by
          cases t with
          | zero => cases rest; cases tail; contradiction
          | succ _ => omega
        obtain ⟨A,F,wa,wb,sa,sb,p,ef,fe⟩ := ih rest tail sub
        refine ⟨A,C::F,wa,wb,?_,?_,?_,?_,?_⟩
        · intro i ix ia Z hz
          rcases List.mem_cons.mp hz with rfl|hr
          · intro ic
            exact sep i ix ic A (fe (by simp)) ia
          exact sa i ix ia _ hr
        · intro i ix ib Z hz
          rcases List.mem_cons.mp hz with rfl|hr
          · exact (width_iff ..).mp (wv.trans wc.symm) i ix ib
          exact sb i ix ib _ hr
        · rw [Nat.add_sub_cancel,show threes t=3::threes (t-1) by
            cases t with
            | zero => omega
            | succ _ => rw [threes,List.replicate_succ,Nat.add_sub_cancel];rfl]
          exact .add wc (fun i ix ic e he =>
            sep i ix ic e (fe (List.mem_cons_of_mem _ he))) p
        · intro i hi
          simp only [List.mem_cons] at hi ⊢
          exact hi.elim (fun h => .inr (.inl h)) (fun h =>
            (List.mem_cons.mp (ef h)).elim Or.inl (fun q => .inr (.inr q)))
        intro i hi
        simp only [List.mem_cons] at hi ⊢
        exact hi.elim (fun h => .inr (fe (by simp [h]))) (fun h =>
          h.elim Or.inl (fun q => .inr (fe (List.mem_cons_of_mem _ q))))

theorem positive_part {xs B Y : Pool} {E F : Edges} {d h : Nat} (rel : E⊆F) (sub : Y⊆B)
    (sol : Solves (Family xs d (B::E)) Eq h) :
    Solves (Family xs d (Y::F)) Eq h := by
  refine sol.project ?_ (fun _ _ _ _ v => v)
  intro z hz
  refine ⟨hz.1,?_,hz.2.2⟩
  intro e he
  rcases List.mem_cons.mp he with eq | r
  · subst e
    obtain ⟨i,iy,zi⟩ := hz.2.1 Y (by simp)
    exact ⟨i,sub iy,zi⟩
  exact hz.2.1 e (List.mem_cons_of_mem _ (rel r))

end BinaryOR.Twins

namespace BinaryOR.Twins
open Cover

def extraCheck (d n k t p : Nat) (again miss2 mixed : Bool) (L : List Nat) : Bool :=
  let total := vol n d (threes t)
  if L.all (fun a => decide (2≤a)) then
    if t=2 then
      decide (p≤n-3 ∧ (2^k + vol (n-3) d L < total ∨
        (again=true ∧ L=threes t) ∨ (mixed=true ∧ oneShort L=true)))
    else
      decide (2^k + vol (n-4) d L < total ∧
        (2^k + vol (n-3) d L < total ∨ (again=true ∧ L=threes t)) ∧
        (2^k < vol (n-2) d L ∨ 2^k + vol (n-2) d L < total ∨
          (miss2=true ∧ L=threes t) ∨ (mixed=true ∧ oneShort L=true)))
  else decide (2^k + vol (n-2) d L < total)

def extraTest (d n h t p : Nat) (again miss2 mixed : Bool) : Bool :=
  decide (4≤n ∧ t≤d ∧ 2*t+1≤h ∧ p≤n-2 ∧ 1<vol n d (threes t) ∧ (t=2 ∨ t=3)) &&
    (profiles t).all (extraCheck d n (h-t-1) t p again miss2 mixed)

/-- Disjoint triples can remain on a miss of exactly two labels.
A positive answer can introduce one overlap with a prior triple. -/
theorem wider {L : List Nat} {d n t k p s : Nat} {again miss2 mixed : Bool} (rule : extraCheck d n k t p again miss2 mixed L=true)
    (room : L.sum≤s) (big : 4≤n) (pl : p≤n-2) (size : t=2 ∨ t=3)
    (sizes : ∀ a∈L, s+3≤n+a)
    (bilateral : (∀ a∈L, 2≤a) → s≤p)
    (miss : vol s d L ≤ 2^k) (hit : vol n d (threes t)-vol s d L ≤ 2^k) :
    (s≤n-3 ∧ again=true ∧ L=threes t) ∨
    (s=n-2 ∧ miss2=true ∧ L=threes t) ∨
    (mixed=true ∧ oneShort L=true ∧ ((t=2 ∧ s≤n-3) ∨ (t=3 ∧ s=n-2))) := by
  unfold extraCheck at rule
  split at rule
  · rename_i thick
    have good : ∀ a∈L, 2≤a := by
      simpa only [List.all_eq_true,decide_eq_true_eq] using thick
    have sp := bilateral good
    split at rule <;> simp only [decide_eq_true_eq] at rule
    · rename_i two
      have le : s≤n-3 := by omega
      have z := vol_mono d room le
      rcases rule.2 with no|next|mix
      · omega
      · exact .inl ⟨le,next⟩
      exact .inr (.inr ⟨mix.1,mix.2,.inl ⟨two,le⟩⟩)
    by_cases high : s=n-2
    · rw [←high] at rule
      rcases rule.2.2 with no|no|triple|mix
      · omega
      · omega
      · exact .inr (.inl ⟨high,triple⟩)
      exact .inr (.inr ⟨mix.1,mix.2,.inr ⟨by omega,high⟩⟩)
    have le : s≤n-3 := by omega
    have z := vol_mono d room le
    exact .inl ⟨le,rule.2.1.resolve_left (by omega)⟩
  rename_i notThick
  have short : s≤n-2 := by
    by_contra no
    apply notThick
    apply List.all_eq_true.mpr
    intro a ha
    have := sizes a ha
    exact decide_eq_true (by omega)
  have z := vol_mono d room short
  simp only [decide_eq_true_eq] at rule
  omega

def WideMiss (d n h t : Nat) := ∀ (ys : Pool) (E : Edges), ys.Nodup → ys.length=n-2 →
  Packs ys E (threes t) → Solves (Family ys d E) Eq (h-t-1) → False

theorem disjointC {d n h : Nat} (next : Against d (n-2) (h-3-1) 3 3 0 1) : WideMiss d n h 3 := by
  intro ys E nd len shape sol
  cases shape with
  | @add B _ _ _ wb pb rest =>
    cases rest with
    | @add A _ F _ wa pa tail =>
      have sep : ∀ i∈ys, i∈B → i∉A :=
        fun i ix ib => pb i ix ib A (by simp)
      have z := (width_iff ..).mpr sep
      have q := overlap_width ys A B
      exact next ys A B F nd len ⟨wa,wb,by omega,pa,
        fun i ix ib e he => pb i ix ib _ (List.mem_cons_of_mem _ he),tail⟩ sol

def wideArity (t : Nat) := if t=2 then 3 else 2

theorem wideBoundary {d n h t : Nat} (p : Nat) (again miss2 mixed : Bool)
    (r : extraTest d n h t p again miss2 mixed = true)
    (low : Lower (d-t) (p+1-t) (h-2*t))
    (tail : again=true → Deny d n h (t+1))
    (flat : miss2=true → WideMiss d n h t)
    (comboC : mixed=true → Against d n (h-t-1) 3 (wideArity t) 1 (t-1)) :
    Deny d n h t := by
  intro xs E nd len shape sol
  simp only [extraTest,Bool.and_eq_true,decide_eq_true_eq] at r
  obtain ⟨⟨big,td,ht,pl,total,size⟩,checks⟩ := r
  rw [show h-t=h-t-1+1 by omega] at sol
  obtain ⟨B,neg,pos⟩ := branch nd (by rw [shape.volume,len]; exact total) sol
  obtain ⟨L,sm,l,sz⟩ := shape.change B
  have localRule := List.all_eq_true.mp checks L (profiled l (fun a ha => (sz a ha).1))
  have miss := count_le (nd_trim nd B) neg
  have hit := count_le nd pos
  rw [sm.volume] at miss
  rw [count,shape.volume,sm.volume,len] at hit
  have bilateral : (∀ a∈L, 2≤a) → (trim xs B).length≤p := by
    intro thick
    by_contra no
    obtain ⟨ys,ny,leny,sub⟩ := sm.lower (nd_trim nd B) thick (by omega) neg
    rw [l] at sub
    have contradiction := (low.more (m:=ys.length) (by omega)) _ _ ny rfl sub
    omega
  have act := wider localRule sm.sum big pl size
    (fun a ha => by rw [←len]; exact (sz a ha).2) bilateral miss hit
  have wb := width_len xs B
  rcases act with ⟨few,ok,rfl⟩ | ⟨eq,ok,rfl⟩ | ⟨ok,short,range⟩
  · obtain ⟨Y,wy,sub⟩ := width_three nd (A:=B) (by omega)
    have sep := shape.separate sm
    apply tail ok xs (Y::E) nd len _ _
    · rw [threes,List.replicate_succ]
      exact .add wy (fun i ix iy => sep i ix (sub iy)) shape
    rw [show h-(t+1)=h-t-1 by omega]
    exact positive_part (by simp) sub pos
  · exact flat ok _ E (nd_trim nd B) eq sm neg
  obtain ⟨A,F,wa,cut,pa,pb,rest,rel,_⟩ := shape.extract sm short
  have small : ∃ Y : Pool, Y⊆B ∧ width xs Y=wideArity t ∧ width (trim xs Y) A=2 := by
    rcases range with ⟨rfl,small⟩|⟨rfl,eq⟩
    · exact partial_triple nd wa (by omega) cut
    exact ⟨B,by simp,show width xs B=2 by omega,cut⟩
  obtain ⟨Y,sub,wy,cy⟩ := small
  have z := overlap_width xs A Y
  exact comboC ok xs A Y F nd len
    ⟨wa,wy,by omega,pa,fun i ix iy => pb i ix (sub iy),rest⟩
    (positive_part rel sub pos)

end BinaryOR.Twins

namespace BinaryOR.Twins

theorem finishQ {d n h t : Nat} (p : Nat) (r : trial d n h t p false false = true)
    (low : Lower (d-t) (p+1-t) (h-2*t)) : Deny d n h t :=
  boundary p false false r low (by intro; contradiction) (by intro; contradiction)

theorem stepQ {d n h t : Nat} (p : Nat) (r : trial d n h t p true false = true)
    (low : Lower (d-t) (p+1-t) (h-2*t))
    (tail : Deny d n h (t+1)) : Deny d n h t :=
  boundary p true false r low (fun _ => tail) (by intro; contradiction)

theorem fire {d n h : Nat} (low : Lower d (n-2) h) (first : Deny d n h 1)
    (good : 3≤n ∧ 1≤h ∧ 1<bin n d) : Lower d n (h+1) :=
  force_three good.1 good.2.1 low first good.2.2

theorem roof {d n h : Nat} (r : Nat)
    (test : 1≤r ∧ r≤d ∧ d<n ∧ h≤n-1 ∧
      2^(n-d+r+r)<2^(d+(n-1-h)+2)*bin (n-d+r) r) : Lower d n h := by
  obtain ⟨p,q,sp,hi,cap⟩ := test
  have z := (bootstrap (d:=d) (g:=n-1-h) (n:=n) r ⟨p,q,sp,cap⟩).top sp
  exact z.relax (by omega)

end BinaryOR.Twins

namespace BinaryOR.Twins

def bound269 (d : Nat) := (169*d)/100

set_option maxRecDepth 16384 in
theorem block269 : 2^(1014+338+338) ≤ 2^600 * choose (1014+338) 338 := by
  rw [← bin_eq]
  decide +kernel

set_option maxRecDepth 16384 in
theorem piece230 : (List.range 100).all (fun i =>
    let d := i+230
    let u := bound269 d
    cert d u (u/3)) = true := by
  decide +kernel

set_option maxRecDepth 16384 in
theorem piece330 : (List.range 100).all (fun i =>
    let d := i+330
    let u := bound269 d
    cert d u (u/3)) = true := by
  decide +kernel

set_option maxRecDepth 16384 in
theorem piece430 : (List.range 100).all (fun i =>
    let d := i+430
    let u := bound269 d
    cert d u (u/3)) = true := by
  decide +kernel

set_option maxRecDepth 16384 in
theorem piece530 : (List.range 100).all (fun i =>
    let d := i+530
    let u := bound269 d
    cert d u (u/3)) = true := by
  decide +kernel

set_option maxRecDepth 16384 in
theorem piece630 : (List.range 100).all (fun i =>
    let d := i+630
    let u := bound269 d
    cert d u (u/3)) = true := by
  decide +kernel

set_option maxRecDepth 16384 in
theorem piece730 : (List.range 100).all (fun i =>
    let d := i+730
    let u := bound269 d
    cert d u (u/3)) = true := by
  decide +kernel

theorem long269 (d : Nat) (big : 230≤d) :
    Fits d (bound269 d) (bound269 d /3) := by
  induction d using Nat.strongRecOn with
  | ind d ih =>
    by_cases a230 : d < 330
    · have z := List.all_eq_true.mp piece230 (d-230) (List.mem_range.mpr (by omega))
      dsimp only at z
      rw [show d-230+230=d by omega] at z
      exact valid_cert z
    by_cases a330 : d < 430
    · have z := List.all_eq_true.mp piece330 (d-330) (List.mem_range.mpr (by omega))
      dsimp only at z
      rw [show d-330+330=d by omega] at z
      exact valid_cert z
    by_cases a430 : d < 530
    · have z := List.all_eq_true.mp piece430 (d-430) (List.mem_range.mpr (by omega))
      dsimp only at z
      rw [show d-430+430=d by omega] at z
      exact valid_cert z
    by_cases a530 : d < 630
    · have z := List.all_eq_true.mp piece530 (d-530) (List.mem_range.mpr (by omega))
      dsimp only at z
      rw [show d-530+530=d by omega] at z
      exact valid_cert z
    by_cases a630 : d < 730
    · have z := List.all_eq_true.mp piece630 (d-630) (List.mem_range.mpr (by omega))
      dsimp only at z
      rw [show d-630+630=d by omega] at z
      exact valid_cert z
    by_cases a730 : d < 830
    · have z := List.all_eq_true.mp piece730 (d-730) (List.mem_range.mpr (by omega))
      dsimp only at z
      rw [show d-730+730=d by omega] at z
      exact valid_cert z
    have t := (ih (d-600) (by omega) (by omega)).extend block269
    rw [show d-600+600=d by omega,
        show bound269 (d-600)/3+338=bound269 d/3 by unfold bound269; omega,
        show bound269 (d-600)+1014=bound269 d by unfold bound269; omega] at t
    exact t

end BinaryOR.Twins

/- Generated finite obstruction DAG. Each numeral is checked in Lean. -/
namespace BinaryOR.Twins
/- Keep the generated proof terms transparent for bounded memory use. -/
set_option linter.defProp false
def g0 : Strip 1 2 0 := center (by decide)
def g1 : Strip 2 5 0 := center (by decide)
def g2 : Strip 3 8 0 := bootstrap 1 (by decide +kernel)
def g3 : Strip 4 10 0 := bootstrap 1 (by decide +kernel)
def g4 : Strip 5 13 0 := bootstrap 1 (by decide +kernel)
def g5 : Strip 6 16 0 := bootstrap 2 (by decide +kernel)
def g6 : Strip 7 18 0 := bootstrap 2 (by decide +kernel)
def g7 : Strip 8 21 0 := bootstrap 3 (by decide +kernel)
def g8 : Strip 4 18 5 := bootstrap 3 (by decide +kernel)
def g9 : Lower 4 15 11 := roof 2 (by decide +kernel)
def g10 : Lower 3 11 8 := roof 1 (by decide +kernel)
def g11 : Lower 2 6 5 := roof 1 (by decide +kernel)
def g12 : Lower 2 8 6 := oneQ 6 g11 (by decide +kernel)
def g13 : Lower 2 11 7 := oneQ 8 g12 (by decide +kernel)
def g14 : Lower 3 12 9 := recurrence (by decide) g10 g13
def g15 : Lower 3 15 10 := oneQ 12 g14 (by decide +kernel)
def g16 : Lower 4 16 12 := recurrence (by decide) g9 g15
def g17 : Lower 4 19 13 := oneQ 16 g16 (by decide +kernel)
def g18 : Strip 4 19 5 := Strip.last g8 g17
def g19 : Strip 9 24 0 := jump 4 (by decide) g18
def g20 : Strip 10 26 0 := bootstrap 4 (by decide +kernel)
def g21 : Strip 11 29 0 := bootstrap 5 (by decide +kernel)
def g22 : Strip 5 24 7 := bootstrap 5 (by decide +kernel)
def g23 : Lower 5 13 12 := roof 1 (by decide +kernel)
def g24 : Lower 4 12 10 := roof 1 (by decide +kernel)
def g25 : Lower 4 13 11 := recurrence (by decide) g24 g14
def g26 : Lower 5 14 13 := recurrence (by decide) g23 g25
def g27 : Deny 5 16 13 2 := finishQ 13 (by decide +kernel) g14
def g28 : Deny 5 16 13 1 := stepQ 13 (by decide +kernel) g25 g27
def g29 : Lower 5 16 14 := fire g26 g28 (by decide +kernel)
def g30 : Lower 5 19 15 := oneQ 16 g29 (by decide +kernel)
def g31 : Lower 5 22 16 := oneQ 19 g30 (by decide +kernel)
def g32 : Lower 5 25 17 := oneQ 22 g31 (by decide +kernel)
def g33 : Strip 5 25 7 := Strip.last g22 g32
def g34 : Strip 12 32 0 := jump 5 (by decide) g33
def g35 : Strip 13 34 0 := bootstrap 6 (by decide +kernel)
def g36 : Strip 6 28 8 := bootstrap 6 (by decide +kernel)
def g37 : Lower 6 25 18 := roof 5 (by decide +kernel)
def g38 : Lower 6 26 19 := recurrence (by decide) g37 g32
def g39 : Lower 6 29 20 := oneQ 26 g38 (by decide +kernel)
def g40 : Strip 6 29 8 := Strip.last g36 g39
def g41 : Strip 14 37 0 := jump 6 (by decide) g40
def g42 : Strip 7 31 8 := bootstrap 7 (by decide +kernel)
def g43 : Lower 6 22 17 := roof 4 (by decide +kernel)
def g44 : Lower 6 23 18 := recurrence (by decide) g43 g31
def g45 : Lower 7 20 18 := roof 3 (by decide +kernel)
def g46 : Lower 6 19 16 := roof 3 (by decide +kernel)
def g47 : Lower 6 20 17 := recurrence (by decide) g46 g30
def g48 : Lower 7 21 19 := recurrence (by decide) g45 g47
def g49 : Deny 7 23 19 2 := finishQ 20 (by decide +kernel) g30
def g50 : Deny 7 23 19 1 := combo (by decide +kernel) (by decide +kernel) g47 g49
def g51 : Lower 7 23 20 := fire g48 g50 (by decide +kernel)
def g52 : Lower 7 26 21 := twoQ 23 23 23 g51 (.inr g44) (.inl rfl) (by decide +kernel)
def g53 : Lower 7 29 22 := oneQ 26 g52 (by decide +kernel)
def g54 : Lower 7 32 23 := oneQ 29 g53 (by decide +kernel)
def g55 : Strip 7 32 8 := Strip.last g42 g54
def g56 : Strip 15 40 0 := jump 7 (by decide) g55
def g57 : Strip 9 35 7 := bootstrap 7 (by decide +kernel)
def g58 : Lower 8 32 24 := roof 7 (by decide +kernel)
def g59 : Lower 8 33 25 := recurrence (by decide) g58 g54
def g60 : Lower 8 29 23 := roof 6 (by decide +kernel)
def g61 : Lower 8 30 24 := recurrence (by decide) g60 g53
def g62 : Lower 9 27 24 := roof 5 (by decide +kernel)
def g63 : Lower 8 26 22 := roof 5 (by decide +kernel)
def g64 : Lower 8 27 23 := recurrence (by decide) g63 g52
def g65 : Lower 9 28 25 := recurrence (by decide) g62 g64
def g66 : Deny 9 30 25 3 := finishQ 28 (by decide +kernel) g38
def g67 : Deny 9 30 25 2 := stepQ 27 (by decide +kernel) g52 g66
def g68 : Deny 9 30 25 1 := combo (by decide +kernel) (by decide +kernel) g64 g67
def g69 : Lower 9 30 26 := fire g65 g68 (by decide +kernel)
def g70 : Lower 9 33 27 := twoQ 30 30 30 g69 (.inr g61) (.inl rfl) (by decide +kernel)
def g71 : Lower 9 36 28 := twoQ 33 33 33 g70 (.inr g59) (.inl rfl) (by decide +kernel)
def g72 : Strip 9 36 7 := Strip.last g57 g71
def g73 : Strip 16 43 0 := jump 9 (by decide) g72
def g74 : Strip 8 35 9 := bootstrap 8 (by decide +kernel)
def g75 : Lower 8 36 26 := oneQ 33 g59 (by decide +kernel)
def g76 : Strip 8 36 9 := Strip.last g74 g75
def g77 : Strip 17 45 0 := jump 8 (by decide) g76
def g78 : Strip 9 38 9 := bootstrap 8 (by decide +kernel)
def g79 : Lower 9 39 29 := oneQ 36 g71 (by decide +kernel)
def g80 : Strip 9 39 9 := Strip.last g78 g79
def g81 : Strip 18 48 0 := jump 9 (by decide) g80
def g82 : Strip 11 42 8 := bootstrap 9 (by decide +kernel)
def g83 : Lower 10 39 30 := roof 8 (by decide +kernel)
def g84 : Lower 10 40 31 := recurrence (by decide) g83 g79
def g85 : Lower 11 37 31 := roof 7 (by decide +kernel)
def g86 : Lower 10 36 29 := roof 7 (by decide +kernel)
def g87 : Lower 10 37 30 := recurrence (by decide) g86 g71
def g88 : Lower 11 38 32 := recurrence (by decide) g85 g87
def g89 : Deny 11 40 32 3 := finishQ 38 (by decide +kernel) g75
def g90 : Deny 11 40 32 2 := stepQ 37 (by decide +kernel) g71 g89
def g91 : Deny 11 40 32 1 := combo (by decide +kernel) (by decide +kernel) g87 g90
def g92 : Lower 11 40 33 := fire g88 g91 (by decide +kernel)
def g93 : Lower 11 43 34 := twoQ 40 40 40 g92 (.inr g84) (.inl rfl) (by decide +kernel)
def g94 : Strip 11 43 8 := Strip.last g82 g93
def g95 : Strip 19 51 0 := jump 11 (by decide) g94
def g96 : Strip 9 41 11 := bootstrap 9 (by decide +kernel)
def g97 : Lower 9 42 30 := oneQ 39 g79 (by decide +kernel)
def g98 : Strip 9 42 11 := Strip.last g96 g97
def g99 : Strip 20 53 0 := jump 9 (by decide) g98
def g100 : Strip 11 45 10 := bootstrap 10 (by decide +kernel)
def g101 : Lower 11 46 35 := oneQ 43 g93 (by decide +kernel)
def g102 : Strip 11 46 10 := Strip.last g100 g101
def g103 : Strip 21 56 0 := jump 11 (by decide) g102
def g104 : Strip 13 49 9 := bootstrap 11 (by decide +kernel)
def g105 : Lower 12 46 36 := roof 10 (by decide +kernel)
def g106 : Lower 12 47 37 := recurrence (by decide) g105 g101
def g107 : Lower 13 44 37 := roof 9 (by decide +kernel)
def g108 : Lower 12 43 35 := roof 9 (by decide +kernel)
def g109 : Lower 12 44 36 := recurrence (by decide) g108 g93
def g110 : Lower 13 45 38 := recurrence (by decide) g107 g109
def g111 : Lower 10 42 31 := roof 9 (by decide +kernel)
def g112 : Lower 10 43 32 := recurrence (by decide) g111 g97
def g113 : Deny 13 47 38 3 := finishQ 45 (by decide +kernel) g112
def g114 : Deny 13 47 38 2 := stepQ 44 (by decide +kernel) g93 g113
def g115 : Deny 13 47 38 1 := combo (by decide +kernel) (by decide +kernel) g109 g114
def g116 : Lower 13 47 39 := fire g110 g115 (by decide +kernel)
def g117 : Lower 13 50 40 := twoQ 47 47 47 g116 (.inr g106) (.inl rfl) (by decide +kernel)
def g118 : Strip 13 50 9 := Strip.last g104 g117
def g119 : Strip 22 59 0 := jump 13 (by decide) g118
def g120 : Strip 11 48 12 := bootstrap 11 (by decide +kernel)
def g121 : Lower 11 49 36 := oneQ 46 g101 (by decide +kernel)
def g122 : Strip 11 49 12 := Strip.last g120 g121
def g123 : Strip 23 61 0 := jump 11 (by decide) g122
def g124 : Strip 13 52 11 := bootstrap 12 (by decide +kernel)
def g125 : Lower 13 53 41 := oneQ 50 g117 (by decide +kernel)
def g126 : Strip 13 53 11 := Strip.last g124 g125
def g127 : Strip 24 64 0 := jump 13 (by decide) g126
def g128 : Strip 15 56 10 := bootstrap 13 (by decide +kernel)
def g129 : Lower 14 53 42 := roof 12 (by decide +kernel)
def g130 : Lower 14 54 43 := recurrence (by decide) g129 g125
def g131 : Lower 15 51 43 := roof 11 (by decide +kernel)
def g132 : Lower 14 50 41 := roof 11 (by decide +kernel)
def g133 : Lower 14 51 42 := recurrence (by decide) g132 g117
def g134 : Lower 15 52 44 := recurrence (by decide) g131 g133
def g135 : Lower 12 49 37 := roof 11 (by decide +kernel)
def g136 : Lower 12 50 38 := recurrence (by decide) g135 g121
def g137 : Deny 15 54 44 3 := finishQ 52 (by decide +kernel) g136
def g138 : Deny 15 54 44 2 := stepQ 51 (by decide +kernel) g117 g137
def g139 : Deny 15 54 44 1 := combo (by decide +kernel) (by decide +kernel) g133 g138
def g140 : Lower 15 54 45 := fire g134 g139 (by decide +kernel)
def g141 : Lower 15 57 46 := twoQ 54 54 54 g140 (.inr g130) (.inl rfl) (by decide +kernel)
def g142 : Strip 15 57 10 := Strip.last g128 g141
def g143 : Strip 25 67 0 := jump 15 (by decide) g142
def g144 : Strip 13 55 13 := bootstrap 13 (by decide +kernel)
def g145 : Lower 13 56 42 := oneQ 53 g125 (by decide +kernel)
def g146 : Strip 13 56 13 := Strip.last g144 g145
def g147 : Strip 26 69 0 := jump 13 (by decide) g146
def g148 : Strip 15 59 12 := bootstrap 13 (by decide +kernel)
def g149 : Lower 15 60 47 := oneQ 57 g141 (by decide +kernel)
def g150 : Strip 15 60 12 := Strip.last g148 g149
def g151 : Strip 27 72 0 := jump 15 (by decide) g150
def g152 : Strip 17 63 11 := bootstrap 15 (by decide +kernel)
def g153 : Lower 16 60 48 := roof 13 (by decide +kernel)
def g154 : Lower 16 61 49 := recurrence (by decide) g153 g149
def g155 : Lower 17 58 49 := roof 13 (by decide +kernel)
def g156 : Lower 16 57 47 := roof 13 (by decide +kernel)
def g157 : Lower 16 58 48 := recurrence (by decide) g156 g141
def g158 : Lower 17 59 50 := recurrence (by decide) g155 g157
def g159 : Lower 14 56 43 := roof 13 (by decide +kernel)
def g160 : Lower 14 57 44 := recurrence (by decide) g159 g145
def g161 : Deny 17 61 50 3 := finishQ 59 (by decide +kernel) g160
def g162 : Deny 17 61 50 2 := stepQ 58 (by decide +kernel) g141 g161
def g163 : Deny 17 61 50 1 := combo (by decide +kernel) (by decide +kernel) g157 g162
def g164 : Lower 17 61 51 := fire g158 g163 (by decide +kernel)
def g165 : Lower 17 64 52 := twoQ 61 61 61 g164 (.inr g154) (.inl rfl) (by decide +kernel)
def g166 : Strip 17 64 11 := Strip.last g152 g165
def g167 : Strip 28 75 0 := jump 17 (by decide) g166
def g168 : Strip 15 62 14 := bootstrap 14 (by decide +kernel)
def g169 : Lower 15 63 48 := oneQ 60 g149 (by decide +kernel)
def g170 : Strip 15 63 14 := Strip.last g168 g169
def g171 : Strip 19 67 10 := jump 15 (by decide) g170
def g172 : Lower 19 65 55 := roof 15 (by decide +kernel)
def g173 : Lower 18 64 53 := roof 15 (by decide +kernel)
def g174 : Lower 18 65 54 := recurrence (by decide) g173 g165
def g175 : Lower 19 66 56 := recurrence (by decide) g172 g174
def g176 : Lower 16 63 49 := roof 14 (by decide +kernel)
def g177 : Lower 16 64 50 := recurrence (by decide) g176 g169
def g178 : Against 19 66 52 3 3 0 1 := endC 6 (by decide +kernel)
def g179 : Deny 19 68 56 3 := wideBoundary 66 false true false (by decide +kernel) g177 (by intro; contradiction) (fun _ => disjointC g178) (by intro; contradiction)
def g180 : Deny 19 68 56 2 := stepQ 65 (by decide +kernel) g165 g179
def g181 : Deny 19 68 56 1 := combo (by decide +kernel) (by decide +kernel) g174 g180
def g182 : Lower 19 68 57 := fire g175 g181 (by decide +kernel)
def g183 : Strip 19 68 10 := Strip.last g171 g182
def g184 : Strip 29 78 0 := jump 19 (by decide) g183
def g185 : Strip 16 65 14 := bootstrap 15 (by decide +kernel)
def g186 : Lower 14 63 46 := roof 14 (by decide +kernel)
def g187 : Deny 16 66 50 2 := finishQ 64 (by decide +kernel) g186
def g188 : Deny 16 66 50 1 := stepQ 63 (by decide +kernel) g169 g187
def g189 : Lower 16 66 51 := fire g177 g188 (by decide +kernel)
def g190 : Strip 16 66 14 := Strip.last g185 g189
def g191 : Strip 30 80 0 := jump 16 (by decide) g190
def g192 : Strip 15 65 16 := bootstrap 15 (by decide +kernel)
def g193 : Lower 15 66 49 := oneQ 63 g169 (by decide +kernel)
def g194 : Strip 15 66 16 := Strip.last g192 g193
def g195 : Strip 18 69 13 := jump 15 (by decide) g194
def g196 : Lower 18 67 54 := roof 15 (by decide +kernel)
def g197 : Lower 17 66 52 := roof 15 (by decide +kernel)
def g198 : Lower 17 67 53 := recurrence (by decide) g197 g189
def g199 : Lower 18 68 55 := recurrence (by decide) g196 g198
def g200 : Deny 18 70 55 2 := finishQ 67 (by decide +kernel) g189
def g201 : Deny 18 70 55 1 := stepQ 67 (by decide +kernel) g198 g200
def g202 : Lower 18 70 56 := fire g199 g201 (by decide +kernel)
def g203 : Strip 18 70 13 := Strip.last g195 g202
def g204 : Strip 31 83 0 := jump 18 (by decide) g203
def g205 : Strip 16 68 16 := bootstrap 16 (by decide +kernel)
def g206 : Lower 16 69 52 := oneQ 66 g189 (by decide +kernel)
def g207 : Strip 16 69 16 := Strip.last g205 g206
def g208 : Strip 20 73 12 := jump 16 (by decide) g207
def g209 : Lower 20 70 58 := roof 15 (by decide +kernel)
def g210 : Lower 19 69 56 := roof 15 (by decide +kernel)
def g211 : Lower 18 68 54 := roof 15 (by decide +kernel)
def g212 : Lower 17 67 52 := roof 15 (by decide +kernel)
def g213 : Lower 16 66 50 := roof 15 (by decide +kernel)
def g214 : Lower 16 67 51 := recurrence (by decide) g213 g193
def g215 : Lower 17 68 53 := recurrence (by decide) g212 g214
def g216 : Lower 18 69 55 := recurrence (by decide) g211 g215
def g217 : Lower 19 70 57 := recurrence (by decide) g210 g216
def g218 : Lower 20 71 59 := recurrence (by decide) g209 g217
def g219 : Lower 19 71 58 := recurrence (by decide) g217 g202
def g220 : Lower 20 72 60 := recurrence (by decide) g218 g219
def g221 : Lower 17 69 53 := roof 16 (by decide +kernel)
def g222 : Lower 17 70 54 := recurrence (by decide) g221 g206
def g223 : Deny 20 74 60 3 := finishQ 72 (by decide +kernel) g222
def g224 : Deny 20 74 60 2 := stepQ 71 (by decide +kernel) g202 g223
def g225 : Deny 20 74 60 1 := combo (by decide +kernel) (by decide +kernel) g219 g224
def g226 : Lower 20 74 61 := fire g220 g225 (by decide +kernel)
def g227 : Strip 20 74 12 := Strip.last g208 g226
def g228 : Strip 32 86 0 := jump 20 (by decide) g227
def g229 : Strip 18 72 15 := bootstrap 17 (by decide +kernel)
def g230 : Lower 18 73 57 := oneQ 70 g202 (by decide +kernel)
def g231 : Strip 18 73 15 := Strip.last g229 g230
def g232 : Strip 33 88 0 := jump 18 (by decide) g231
def g233 : Strip 20 76 14 := bootstrap 18 (by decide +kernel)
def g234 : Lower 19 73 58 := roof 17 (by decide +kernel)
def g235 : Lower 19 74 59 := recurrence (by decide) g234 g230
def g236 : Lower 20 77 62 := twoQ 74 74 74 g226 (.inr g235) (.inl rfl) (by decide +kernel)
def g237 : Strip 20 77 14 := Strip.last g233 g236
def g238 : Strip 34 91 0 := jump 20 (by decide) g237
def g239 : Strip 18 75 17 := bootstrap 18 (by decide +kernel)
def g240 : Lower 18 76 58 := oneQ 73 g230 (by decide +kernel)
def g241 : Strip 18 76 17 := Strip.last g239 g240
def g242 : Strip 22 80 13 := jump 18 (by decide) g241
def g243 : Lower 22 78 65 := roof 18 (by decide +kernel)
def g244 : Lower 21 77 63 := roof 18 (by decide +kernel)
def g245 : Lower 21 78 64 := recurrence (by decide) g244 g236
def g246 : Lower 22 79 66 := recurrence (by decide) g243 g245
def g247 : Lower 19 76 59 := roof 18 (by decide +kernel)
def g248 : Lower 19 77 60 := recurrence (by decide) g247 g240
def g249 : Deny 22 81 66 3 := finishQ 79 (by decide +kernel) g248
def g250 : Deny 22 81 66 2 := stepQ 78 (by decide +kernel) g236 g249
def g251 : Deny 22 81 66 1 := combo (by decide +kernel) (by decide +kernel) g245 g250
def g252 : Lower 22 81 67 := fire g246 g251 (by decide +kernel)
def g253 : Strip 22 81 13 := Strip.last g242 g252
def g254 : Strip 35 94 0 := jump 22 (by decide) g253
def g255 : Strip 19 78 17 := bootstrap 18 (by decide +kernel)
def g256 : Lower 17 76 56 := roof 17 (by decide +kernel)
def g257 : Deny 19 79 60 2 := finishQ 77 (by decide +kernel) g256
def g258 : Deny 19 79 60 1 := stepQ 76 (by decide +kernel) g240 g257
def g259 : Lower 19 79 61 := fire g248 g258 (by decide +kernel)
def g260 : Strip 19 79 17 := Strip.last g255 g259
def g261 : Strip 36 96 0 := jump 19 (by decide) g260
def g262 : Strip 21 82 16 := bootstrap 19 (by decide +kernel)
def g263 : Lower 21 80 64 := roof 18 (by decide +kernel)
def g264 : Lower 20 79 62 := roof 18 (by decide +kernel)
def g265 : Lower 20 80 63 := recurrence (by decide) g264 g259
def g266 : Lower 21 81 65 := recurrence (by decide) g263 g265
def g267 : Deny 21 83 65 2 := finishQ 80 (by decide +kernel) g259
def g268 : Deny 21 83 65 1 := stepQ 80 (by decide +kernel) g265 g267
def g269 : Lower 21 83 66 := fire g266 g268 (by decide +kernel)
def g270 : Strip 21 83 16 := Strip.last g262 g269
def g271 : Strip 37 99 0 := jump 21 (by decide) g270
def g272 : Strip 19 81 19 := bootstrap 19 (by decide +kernel)
def g273 : Lower 19 82 62 := oneQ 79 g259 (by decide +kernel)
def g274 : Strip 19 82 19 := Strip.last g272 g273
def g275 : Strip 23 86 15 := jump 19 (by decide) g274
def g276 : Lower 23 84 69 := roof 19 (by decide +kernel)
def g277 : Lower 22 83 67 := roof 19 (by decide +kernel)
def g278 : Lower 22 84 68 := recurrence (by decide) g277 g269
def g279 : Lower 23 85 70 := recurrence (by decide) g276 g278
def g280 : Lower 20 82 63 := roof 19 (by decide +kernel)
def g281 : Lower 20 83 64 := recurrence (by decide) g280 g273
def g282 : Deny 23 87 70 3 := finishQ 85 (by decide +kernel) g281
def g283 : Deny 23 87 70 2 := stepQ 84 (by decide +kernel) g269 g282
def g284 : Deny 23 87 70 1 := combo (by decide +kernel) (by decide +kernel) g278 g283
def g285 : Lower 23 87 71 := fire g279 g284 (by decide +kernel)
def g286 : Strip 23 87 15 := Strip.last g275 g285
def g287 : Strip 38 102 0 := jump 23 (by decide) g286
def g288 : Strip 21 85 18 := bootstrap 20 (by decide +kernel)
def g289 : Lower 21 86 67 := oneQ 83 g269 (by decide +kernel)
def g290 : Strip 21 86 18 := Strip.last g288 g289
def g291 : Strip 39 104 0 := jump 21 (by decide) g290
def g292 : Strip 22 88 18 := bootstrap 21 (by decide +kernel)
def g293 : Lower 22 86 68 := roof 20 (by decide +kernel)
def g294 : Lower 22 87 69 := recurrence (by decide) g293 g289
def g295 : Lower 19 85 63 := oneQ 82 g273 (by decide +kernel)
def g296 : Deny 22 89 69 3 := finishQ 87 (by decide +kernel) g295
def g297 : Lower 20 85 64 := roof 20 (by decide +kernel)
def g298 : Lower 20 86 65 := recurrence (by decide) g297 g295
def g299 : Deny 22 89 69 2 := stepQ 87 (by decide +kernel) g298 g296
def g300 : Deny 22 89 69 1 := stepQ 86 (by decide +kernel) g289 g299
def g301 : Lower 22 89 70 := fire g294 g300 (by decide +kernel)
def g302 : Strip 22 89 18 := Strip.last g292 g301
def g303 : Strip 40 107 0 := jump 22 (by decide) g302
def g304 : Strip 21 88 20 := bootstrap 21 (by decide +kernel)
def g305 : Lower 21 89 68 := oneQ 86 g289 (by decide +kernel)
def g306 : Strip 21 89 20 := Strip.last g304 g305
def g307 : Strip 24 92 17 := jump 21 (by decide) g306
def g308 : Lower 24 90 73 := roof 21 (by decide +kernel)
def g309 : Lower 23 89 71 := roof 21 (by decide +kernel)
def g310 : Lower 23 90 72 := recurrence (by decide) g309 g301
def g311 : Lower 24 91 74 := recurrence (by decide) g308 g310
def g312 : Deny 24 93 74 3 := finishQ 91 (by decide +kernel) g305
def g313 : Deny 24 93 74 2 := stepQ 90 (by decide +kernel) g301 g312
def g314 : Deny 24 93 74 1 := combo (by decide +kernel) (by decide +kernel) g310 g313
def g315 : Lower 24 93 75 := fire g311 g314 (by decide +kernel)
def g316 : Strip 24 93 17 := Strip.last g307 g315
def g317 : Strip 41 110 0 := jump 24 (by decide) g316
def g318 : Strip 22 91 20 := bootstrap 22 (by decide +kernel)
def g319 : Lower 22 92 71 := oneQ 89 g301 (by decide +kernel)
def g320 : Strip 22 92 20 := Strip.last g318 g319
def g321 : Strip 42 112 0 := jump 22 (by decide) g320
def g322 : Strip 24 95 19 := bootstrap 22 (by decide +kernel)
def g323 : Lower 23 92 72 := roof 22 (by decide +kernel)
def g324 : Lower 23 93 73 := recurrence (by decide) g323 g319
def g325 : Lower 24 96 76 := twoQ 93 93 93 g315 (.inr g324) (.inl rfl) (by decide +kernel)
def g326 : Strip 24 96 19 := Strip.last g322 g325
def g327 : Strip 43 115 0 := jump 24 (by decide) g326
def g328 : Strip 22 94 22 := bootstrap 22 (by decide +kernel)
def g329 : Lower 22 95 72 := oneQ 92 g319 (by decide +kernel)
def g330 : Strip 22 95 22 := Strip.last g328 g329
def g331 : Strip 26 99 18 := jump 22 (by decide) g330
def g332 : Lower 26 97 79 := roof 22 (by decide +kernel)
def g333 : Lower 25 96 77 := roof 22 (by decide +kernel)
def g334 : Lower 25 97 78 := recurrence (by decide) g333 g325
def g335 : Lower 26 98 80 := recurrence (by decide) g332 g334
def g336 : Lower 23 95 73 := roof 23 (by decide +kernel)
def g337 : Lower 23 96 74 := recurrence (by decide) g336 g329
def g338 : Deny 26 100 80 3 := finishQ 98 (by decide +kernel) g337
def g339 : Deny 26 100 80 2 := stepQ 97 (by decide +kernel) g325 g338
def g340 : Deny 26 100 80 1 := combo (by decide +kernel) (by decide +kernel) g334 g339
def g341 : Lower 26 100 81 := fire g335 g340 (by decide +kernel)
def g342 : Strip 26 100 18 := Strip.last g331 g341
def g343 : Strip 44 118 0 := jump 26 (by decide) g342
def g344 : Strip 23 97 22 := bootstrap 23 (by decide +kernel)
def g345 : Lower 21 95 70 := roof 21 (by decide +kernel)
def g346 : Deny 23 98 74 2 := finishQ 96 (by decide +kernel) g345
def g347 : Deny 23 98 74 1 := stepQ 95 (by decide +kernel) g329 g346
def g348 : Lower 23 98 75 := fire g337 g347 (by decide +kernel)
def g349 : Strip 23 98 22 := Strip.last g344 g348
def g350 : Strip 28 103 17 := jump 23 (by decide) g349
def g351 : Lower 28 100 83 := roof 23 (by decide +kernel)
def g352 : Lower 27 99 81 := roof 23 (by decide +kernel)
def g353 : Lower 26 98 79 := roof 23 (by decide +kernel)
def g354 : Lower 25 97 77 := roof 23 (by decide +kernel)
def g355 : Lower 24 96 75 := roof 23 (by decide +kernel)
def g356 : Lower 24 97 76 := recurrence (by decide) g355 g337
def g357 : Lower 25 98 78 := recurrence (by decide) g354 g356
def g358 : Lower 26 99 80 := recurrence (by decide) g353 g357
def g359 : Lower 27 100 82 := recurrence (by decide) g352 g358
def g360 : Lower 28 101 84 := recurrence (by decide) g351 g359
def g361 : Lower 27 101 83 := recurrence (by decide) g359 g341
def g362 : Lower 28 102 85 := recurrence (by decide) g360 g361
def g363 : Lower 24 98 76 := roof 23 (by decide +kernel)
def g364 : Lower 24 99 77 := recurrence (by decide) g363 g348
def g365 : Deny 28 104 85 4 := finishQ 102 (by decide +kernel) g364
def g366 : Lower 25 99 78 := roof 23 (by decide +kernel)
def g367 : Lower 25 100 79 := recurrence (by decide) g366 g364
def g368 : Against 28 102 81 3 3 0 1 := endC 7 (by decide +kernel)
def g369 : Against 28 102 80 2 2 1 2 := endC 9 (by decide +kernel)
def g370 : Against 28 104 81 3 2 1 2 := afterC 9 102 2 2 1 (by decide +kernel) g369
def g371 : Deny 28 104 85 3 := wideBoundary 102 true true true (by decide +kernel) g367 (fun _ => g365) (fun _ => disjointC g368) (fun _ => g370)
def g372 : Against 28 104 82 3 3 1 1 := endC 7 (by decide +kernel)
def g373 : Deny 28 104 85 2 := wideBoundary 101 true false true (by decide +kernel) g341 (fun _ => g371) (by intro; contradiction) (fun _ => g372)
def g374 : Lower 26 100 80 := roof 23 (by decide +kernel)
def g375 : Lower 26 101 81 := recurrence (by decide) g374 g367
def g376 : OverlapCase 28 104 85 := overlapAdvanced 6 (by decide +kernel) (by decide) g361 g375 g372
def g377 : Deny 28 104 85 1 := extended (by decide) g376 (by decide +kernel) g361 g373
def g378 : Lower 28 104 86 := fire g362 g377 (by decide +kernel)
def g379 : Strip 28 104 17 := Strip.last g350 g378
def g380 : Strip 45 121 0 := jump 28 (by decide) g379
def g381 : Strip 25 101 21 := bootstrap 24 (by decide +kernel)
def g382 : Deny 25 102 79 2 := finishQ 99 (by decide +kernel) g348
def g383 : Deny 25 102 79 1 := stepQ 99 (by decide +kernel) g364 g382
def g384 : Lower 25 102 80 := fire g367 g383 (by decide +kernel)
def g385 : Strip 25 102 21 := Strip.last g381 g384
def g386 : Strip 46 123 0 := jump 25 (by decide) g385
def g387 : Strip 23 100 24 := bootstrap 23 (by decide +kernel)
def g388 : Lower 23 101 76 := oneQ 98 g348 (by decide +kernel)
def g389 : Strip 23 101 24 := Strip.last g387 g388
def g390 : Strip 27 105 20 := jump 23 (by decide) g389
def g391 : Lower 27 103 83 := roof 24 (by decide +kernel)
def g392 : Lower 26 102 81 := roof 24 (by decide +kernel)
def g393 : Lower 26 103 82 := recurrence (by decide) g392 g384
def g394 : Lower 27 104 84 := recurrence (by decide) g391 g393
def g395 : Lower 24 101 77 := roof 24 (by decide +kernel)
def g396 : Lower 24 102 78 := recurrence (by decide) g395 g388
def g397 : Deny 27 106 84 3 := finishQ 104 (by decide +kernel) g396
def g398 : Deny 27 106 84 2 := stepQ 103 (by decide +kernel) g384 g397
def g399 : Deny 27 106 84 1 := combo (by decide +kernel) (by decide +kernel) g393 g398
def g400 : Lower 27 106 85 := fire g394 g399 (by decide +kernel)
def g401 : Strip 27 106 20 := Strip.last g390 g400
def g402 : Strip 47 126 0 := jump 27 (by decide) g401
def g403 : Strip 25 104 23 := bootstrap 25 (by decide +kernel)
def g404 : Lower 25 105 81 := oneQ 102 g384 (by decide +kernel)
def g405 : Strip 25 105 23 := Strip.last g403 g404
def g406 : Strip 29 109 19 := jump 25 (by decide) g405
def g407 : Lower 29 106 87 := roof 24 (by decide +kernel)
def g408 : Lower 28 105 85 := roof 24 (by decide +kernel)
def g409 : Lower 27 104 83 := roof 24 (by decide +kernel)
def g410 : Lower 26 103 81 := roof 24 (by decide +kernel)
def g411 : Lower 25 102 79 := roof 24 (by decide +kernel)
def g412 : Lower 25 103 80 := recurrence (by decide) g411 g396
def g413 : Lower 26 104 82 := recurrence (by decide) g410 g412
def g414 : Lower 27 105 84 := recurrence (by decide) g409 g413
def g415 : Lower 28 106 86 := recurrence (by decide) g408 g414
def g416 : Lower 29 107 88 := recurrence (by decide) g407 g415
def g417 : Lower 28 107 87 := recurrence (by decide) g415 g400
def g418 : Lower 29 108 89 := recurrence (by decide) g416 g417
def g419 : Deny 29 110 89 4 := finishQ 108 (by decide +kernel) g404
def g420 : Lower 26 105 82 := roof 25 (by decide +kernel)
def g421 : Lower 26 106 83 := recurrence (by decide) g420 g404
def g422 : Against 29 108 85 3 3 0 1 := endC 7 (by decide +kernel)
def g423 : Against 29 108 84 2 2 1 2 := endC 9 (by decide +kernel)
def g424 : Against 29 110 85 3 2 1 2 := afterC 9 108 2 2 1 (by decide +kernel) g423
def g425 : Deny 29 110 89 3 := wideBoundary 108 true true true (by decide +kernel) g421 (fun _ => g419) (fun _ => disjointC g422) (fun _ => g424)
def g426 : Against 29 110 86 3 3 1 1 := endC 7 (by decide +kernel)
def g427 : Deny 29 110 89 2 := wideBoundary 107 true false true (by decide +kernel) g400 (fun _ => g425) (by intro; contradiction) (fun _ => g426)
def g428 : Lower 27 106 84 := roof 25 (by decide +kernel)
def g429 : Lower 27 107 85 := recurrence (by decide) g428 g421
def g430 : OverlapCase 29 110 89 := overlapAdvanced 6 (by decide +kernel) (by decide) g417 g429 g426
def g431 : Deny 29 110 89 1 := extended (by decide) g430 (by decide +kernel) g417 g427
def g432 : Lower 29 110 90 := fire g418 g431 (by decide +kernel)
def g433 : Strip 29 110 19 := Strip.last g406 g432
def g434 : Strip 48 129 0 := jump 29 (by decide) g433
def g435 : Strip 26 107 23 := bootstrap 26 (by decide +kernel)
def g436 : Lower 23 104 77 := oneQ 101 g388 (by decide +kernel)
def g437 : Deny 26 108 83 3 := finishQ 106 (by decide +kernel) g436
def g438 : Lower 24 104 78 := roof 24 (by decide +kernel)
def g439 : Lower 24 105 79 := recurrence (by decide) g438 g436
def g440 : Deny 26 108 83 2 := stepQ 106 (by decide +kernel) g439 g437
def g441 : Deny 26 108 83 1 := stepQ 105 (by decide +kernel) g404 g440
def g442 : Lower 26 108 84 := fire g421 g441 (by decide +kernel)
def g443 : Strip 26 108 23 := Strip.last g435 g442
def g444 : Strip 49 131 0 := jump 26 (by decide) g443
def g445 : Strip 25 107 25 := bootstrap 25 (by decide +kernel)
def g446 : Lower 25 108 82 := oneQ 105 g404 (by decide +kernel)
def g447 : Strip 25 108 25 := Strip.last g445 g446
def g448 : Strip 28 111 22 := jump 25 (by decide) g447
def g449 : Lower 28 109 87 := roof 26 (by decide +kernel)
def g450 : Lower 27 108 85 := roof 26 (by decide +kernel)
def g451 : Lower 27 109 86 := recurrence (by decide) g450 g442
def g452 : Lower 28 110 88 := recurrence (by decide) g449 g451
def g453 : Deny 28 112 88 3 := finishQ 110 (by decide +kernel) g446
def g454 : Deny 28 112 88 2 := stepQ 109 (by decide +kernel) g442 g453
def g455 : Deny 28 112 88 1 := combo (by decide +kernel) (by decide +kernel) g451 g454
def g456 : Lower 28 112 89 := fire g452 g455 (by decide +kernel)
def g457 : Strip 28 112 22 := Strip.last g448 g456
def g458 : Strip 50 134 0 := jump 28 (by decide) g457
def g459 : Strip 26 110 25 := bootstrap 26 (by decide +kernel)
def g460 : Lower 26 111 85 := oneQ 108 g442 (by decide +kernel)
def g461 : Strip 26 111 25 := Strip.last g459 g460
def g462 : Strip 30 115 21 := jump 26 (by decide) g461
def g463 : Lower 30 112 91 := roof 26 (by decide +kernel)
def g464 : Lower 29 111 89 := roof 26 (by decide +kernel)
def g465 : Lower 28 110 87 := roof 26 (by decide +kernel)
def g466 : Lower 27 109 85 := roof 26 (by decide +kernel)
def g467 : Lower 26 108 83 := roof 26 (by decide +kernel)
def g468 : Lower 26 109 84 := recurrence (by decide) g467 g446
def g469 : Lower 27 110 86 := recurrence (by decide) g466 g468
def g470 : Lower 28 111 88 := recurrence (by decide) g465 g469
def g471 : Lower 29 112 90 := recurrence (by decide) g464 g470
def g472 : Lower 30 113 92 := recurrence (by decide) g463 g471
def g473 : Lower 29 113 91 := recurrence (by decide) g471 g456
def g474 : Lower 30 114 93 := recurrence (by decide) g472 g473
def g475 : Deny 30 116 93 4 := finishQ 114 (by decide +kernel) g460
def g476 : Lower 27 111 86 := roof 27 (by decide +kernel)
def g477 : Lower 27 112 87 := recurrence (by decide) g476 g460
def g478 : Against 30 114 89 3 3 0 1 := endC 8 (by decide +kernel)
def g479 : Against 30 116 89 3 2 1 2 := endC 10 (by decide +kernel)
def g480 : Deny 30 116 93 3 := wideBoundary 114 true true true (by decide +kernel) g477 (fun _ => g475) (fun _ => disjointC g478) (fun _ => g479)
def g481 : Deny 30 116 93 2 := stepQ 113 (by decide +kernel) g456 g480
def g482 : Deny 30 116 93 1 := combo (by decide +kernel) (by decide +kernel) g473 g481
def g483 : Lower 30 116 94 := fire g474 g482 (by decide +kernel)
def g484 : Strip 30 116 21 := Strip.last g462 g483
def g485 : Strip 51 137 0 := jump 30 (by decide) g484
def g486 : Strip 28 114 24 := bootstrap 27 (by decide +kernel)
def g487 : Lower 28 115 90 := twoQ 112 112 112 g456 (.inr g477) (.inl rfl) (by decide +kernel)
def g488 : Strip 28 115 24 := Strip.last g486 g487
def g489 : Strip 52 139 0 := jump 28 (by decide) g488
def g490 : Strip 26 113 27 := bootstrap 26 (by decide +kernel)
def g491 : Lower 26 114 86 := oneQ 111 g460 (by decide +kernel)
def g492 : Strip 26 114 27 := Strip.last g490 g491
def g493 : Strip 30 118 23 := jump 26 (by decide) g492
def g494 : Lower 29 115 91 := roof 27 (by decide +kernel)
def g495 : Lower 29 116 92 := recurrence (by decide) g494 g487
def g496 : Lower 30 119 95 := twoQ 116 116 116 g483 (.inr g495) (.inl rfl) (by decide +kernel)
def g497 : Strip 30 119 23 := Strip.last g493 g496
def g498 : Strip 53 142 0 := jump 30 (by decide) g497
def g499 : Strip 28 117 26 := bootstrap 28 (by decide +kernel)
def g500 : Lower 28 118 91 := oneQ 115 g487 (by decide +kernel)
def g501 : Strip 28 118 26 := Strip.last g499 g500
def g502 : Strip 32 122 22 := jump 28 (by decide) g501
def g503 : Lower 32 119 97 := roof 28 (by decide +kernel)
def g504 : Lower 31 118 95 := roof 28 (by decide +kernel)
def g505 : Lower 30 117 93 := roof 28 (by decide +kernel)
def g506 : Lower 29 116 91 := roof 28 (by decide +kernel)
def g507 : Lower 28 115 89 := roof 28 (by decide +kernel)
def g508 : Lower 27 114 87 := roof 27 (by decide +kernel)
def g509 : Lower 27 115 88 := recurrence (by decide) g508 g491
def g510 : Lower 28 116 90 := recurrence (by decide) g507 g509
def g511 : Lower 29 117 92 := recurrence (by decide) g506 g510
def g512 : Lower 30 118 94 := recurrence (by decide) g505 g511
def g513 : Lower 31 119 96 := recurrence (by decide) g504 g512
def g514 : Lower 32 120 98 := recurrence (by decide) g503 g513
def g515 : Lower 31 120 97 := recurrence (by decide) g513 g496
def g516 : Lower 32 121 99 := recurrence (by decide) g514 g515
def g517 : Lower 29 118 92 := roof 28 (by decide +kernel)
def g518 : Lower 29 119 93 := recurrence (by decide) g517 g500
def g519 : Deny 32 123 99 3 := finishQ 121 (by decide +kernel) g518
def g520 : Deny 32 123 99 2 := stepQ 120 (by decide +kernel) g496 g519
def g521 : Deny 32 123 99 1 := combo (by decide +kernel) (by decide +kernel) g515 g520
def g522 : Lower 32 123 100 := fire g516 g521 (by decide +kernel)
def g523 : Strip 32 123 22 := Strip.last g502 g522
def g524 : Strip 54 145 0 := jump 32 (by decide) g523
def g525 : Strip 29 120 26 := bootstrap 29 (by decide +kernel)
def g526 : Lower 27 118 89 := roof 27 (by decide +kernel)
def g527 : Deny 29 121 93 2 := finishQ 119 (by decide +kernel) g526
def g528 : Deny 29 121 93 1 := stepQ 118 (by decide +kernel) g500 g527
def g529 : Lower 29 121 94 := fire g518 g528 (by decide +kernel)
def g530 : Strip 29 121 26 := Strip.last g525 g529
def g531 : Strip 55 147 0 := jump 29 (by decide) g530
def g532 : Strip 27 119 29 := bootstrap 27 (by decide +kernel)
def g533 : Lower 25 117 85 := roof 25 (by decide +kernel)
def g534 : Deny 27 120 89 2 := finishQ 118 (by decide +kernel) g533
def g535 : Lower 26 117 87 := oneQ 114 g491 (by decide +kernel)
def g536 : Deny 27 120 89 1 := stepQ 117 (by decide +kernel) g535 g534
def g537 : Lower 27 120 90 := fire g526 g536 (by decide +kernel)
def g538 : Strip 27 120 29 := Strip.last g532 g537
def g539 : Strip 31 124 25 := jump 27 (by decide) g538
def g540 : Lower 31 122 97 := roof 29 (by decide +kernel)
def g541 : Lower 30 121 95 := roof 29 (by decide +kernel)
def g542 : Lower 30 122 96 := recurrence (by decide) g541 g529
def g543 : Lower 31 123 98 := recurrence (by decide) g540 g542
def g544 : Lower 28 120 91 := roof 28 (by decide +kernel)
def g545 : Lower 28 121 92 := recurrence (by decide) g544 g537
def g546 : Deny 31 125 98 3 := finishQ 123 (by decide +kernel) g545
def g547 : Deny 31 125 98 2 := stepQ 122 (by decide +kernel) g529 g546
def g548 : Deny 31 125 98 1 := stepQ 122 (by decide +kernel) g542 g547
def g549 : Lower 31 125 99 := fire g543 g548 (by decide +kernel)
def g550 : Strip 31 125 25 := Strip.last g539 g549
def g551 : Strip 56 150 0 := jump 31 (by decide) g550
def g552 : Strip 29 123 28 := bootstrap 29 (by decide +kernel)
def g553 : Lower 29 124 95 := oneQ 121 g529 (by decide +kernel)
def g554 : Strip 29 124 28 := Strip.last g552 g553
def g555 : Strip 33 128 24 := jump 29 (by decide) g554
def g556 : Lower 33 125 101 := roof 29 (by decide +kernel)
def g557 : Lower 32 124 99 := roof 29 (by decide +kernel)
def g558 : Lower 31 123 97 := roof 29 (by decide +kernel)
def g559 : Lower 30 122 95 := roof 29 (by decide +kernel)
def g560 : Lower 29 121 93 := roof 29 (by decide +kernel)
def g561 : Lower 29 122 94 := recurrence (by decide) g560 g545
def g562 : Lower 30 123 96 := recurrence (by decide) g559 g561
def g563 : Lower 31 124 98 := recurrence (by decide) g558 g562
def g564 : Lower 32 125 100 := recurrence (by decide) g557 g563
def g565 : Lower 33 126 102 := recurrence (by decide) g556 g564
def g566 : Lower 32 126 101 := recurrence (by decide) g564 g549
def g567 : Lower 33 127 103 := recurrence (by decide) g565 g566
def g568 : Lower 30 124 96 := roof 30 (by decide +kernel)
def g569 : Lower 30 125 97 := recurrence (by decide) g568 g553
def g570 : Deny 33 129 103 3 := finishQ 127 (by decide +kernel) g569
def g571 : Deny 33 129 103 2 := stepQ 126 (by decide +kernel) g549 g570
def g572 : Deny 33 129 103 1 := combo (by decide +kernel) (by decide +kernel) g566 g571
def g573 : Lower 33 129 104 := fire g567 g572 (by decide +kernel)
def g574 : Strip 33 129 24 := Strip.last g555 g573
def g575 : Strip 57 153 0 := jump 33 (by decide) g574
def g576 : Strip 30 126 28 := bootstrap 30 (by decide +kernel)
def g577 : Lower 27 123 91 := oneQ 120 g537 (by decide +kernel)
def g578 : Deny 30 127 97 3 := finishQ 125 (by decide +kernel) g577
def g579 : Lower 28 124 93 := roof 28 (by decide +kernel)
def g580 : Deny 30 127 97 2 := stepQ 125 (by decide +kernel) g579 g578
def g581 : Deny 30 127 97 1 := stepQ 124 (by decide +kernel) g553 g580
def g582 : Lower 30 127 98 := fire g569 g581 (by decide +kernel)
def g583 : Strip 30 127 28 := Strip.last g576 g582
def g584 : Strip 35 132 23 := jump 30 (by decide) g583
def g585 : Lower 35 129 106 := roof 30 (by decide +kernel)
def g586 : Lower 34 128 104 := roof 30 (by decide +kernel)
def g587 : Lower 33 127 102 := roof 30 (by decide +kernel)
def g588 : Lower 32 126 100 := roof 30 (by decide +kernel)
def g589 : Lower 31 125 98 := roof 30 (by decide +kernel)
def g590 : Lower 31 126 99 := recurrence (by decide) g589 g569
def g591 : Lower 32 127 101 := recurrence (by decide) g588 g590
def g592 : Lower 33 128 103 := recurrence (by decide) g587 g591
def g593 : Lower 34 129 105 := recurrence (by decide) g586 g592
def g594 : Lower 35 130 107 := recurrence (by decide) g585 g593
def g595 : Lower 34 130 106 := recurrence (by decide) g593 g573
def g596 : Lower 35 131 108 := recurrence (by decide) g594 g595
def g597 : Lower 31 127 99 := roof 31 (by decide +kernel)
def g598 : Lower 31 128 100 := recurrence (by decide) g597 g582
def g599 : Deny 35 133 108 4 := finishQ 131 (by decide +kernel) g598
def g600 : Lower 32 128 101 := roof 31 (by decide +kernel)
def g601 : Lower 32 129 102 := recurrence (by decide) g600 g598
def g602 : Against 35 129 103 3 3 0 1 := endC 7 (by decide +kernel)
def g603 : Against 35 131 104 3 3 0 1 := afterC 8 129 3 3 0 (by decide +kernel) g602
def g604 : Against 35 131 103 2 2 1 2 := sharedC 10 129 (by decide +kernel) (by decide) g566
def g605 : Against 35 133 104 3 2 1 2 := afterC 10 131 2 2 1 (by decide +kernel) g604
def g606 : Deny 35 133 108 3 := wideBoundary 131 true true true (by decide +kernel) g601 (fun _ => g599) (fun _ => disjointC g603) (fun _ => g605)
def g607 : Against 35 133 105 3 3 1 1 := sharedC 7 131 (by decide +kernel) (by decide) g573
def g608 : Deny 35 133 108 2 := wideBoundary 130 true false true (by decide +kernel) g573 (fun _ => g606) (by intro; contradiction) (fun _ => g607)
def g609 : Lower 33 129 103 := roof 31 (by decide +kernel)
def g610 : Lower 33 130 104 := recurrence (by decide) g609 g601
def g611 : OverlapCase 35 133 108 := overlapAdvanced 7 (by decide +kernel) (by decide) g595 g610 g607
def g612 : Deny 35 133 108 1 := extended (by decide) g611 (by decide +kernel) g595 g608
def g613 : Lower 35 133 109 := fire g596 g612 (by decide +kernel)
def g614 : Strip 35 133 23 := Strip.last g584 g613
def g615 : Strip 58 156 0 := jump 35 (by decide) g614
def g616 : Strip 32 130 27 := bootstrap 31 (by decide +kernel)
def g617 : Lower 29 127 96 := oneQ 124 g553 (by decide +kernel)
def g618 : Deny 32 131 102 3 := finishQ 129 (by decide +kernel) g617
def g619 : Deny 32 131 102 2 := stepQ 128 (by decide +kernel) g582 g618
def g620 : Deny 32 131 102 1 := stepQ 128 (by decide +kernel) g598 g619
def g621 : Lower 32 131 103 := fire g601 g620 (by decide +kernel)
def g622 : Strip 32 131 27 := Strip.last g616 g621
def g623 : Strip 59 158 0 := jump 32 (by decide) g622
def g624 : Strip 30 129 30 := bootstrap 30 (by decide +kernel)
def g625 : Lower 30 130 99 := oneQ 127 g582 (by decide +kernel)
def g626 : Strip 30 130 30 := Strip.last g624 g625
def g627 : Strip 34 134 26 := jump 30 (by decide) g626
def g628 : Lower 34 132 106 := roof 31 (by decide +kernel)
def g629 : Lower 33 131 104 := roof 31 (by decide +kernel)
def g630 : Lower 33 132 105 := recurrence (by decide) g629 g621
def g631 : Lower 34 133 107 := recurrence (by decide) g628 g630
def g632 : Lower 31 130 100 := roof 31 (by decide +kernel)
def g633 : Lower 31 131 101 := recurrence (by decide) g632 g625
def g634 : Deny 34 135 107 3 := finishQ 133 (by decide +kernel) g633
def g635 : Deny 34 135 107 2 := stepQ 132 (by decide +kernel) g621 g634
def g636 : Deny 34 135 107 1 := combo (by decide +kernel) (by decide +kernel) g630 g635
def g637 : Lower 34 135 108 := fire g631 g636 (by decide +kernel)
def g638 : Strip 34 135 26 := Strip.last g627 g637
def g639 : Strip 60 161 0 := jump 34 (by decide) g638
def g640 : Strip 32 133 29 := bootstrap 32 (by decide +kernel)
def g641 : Lower 32 134 104 := oneQ 131 g621 (by decide +kernel)
def g642 : Strip 32 134 29 := Strip.last g640 g641
def g643 : Strip 36 138 25 := jump 32 (by decide) g642
def g644 : Lower 36 135 110 := roof 32 (by decide +kernel)
def g645 : Lower 35 134 108 := roof 32 (by decide +kernel)
def g646 : Lower 34 133 106 := roof 32 (by decide +kernel)
def g647 : Lower 33 132 104 := roof 32 (by decide +kernel)
def g648 : Lower 32 131 102 := roof 32 (by decide +kernel)
def g649 : Lower 32 132 103 := recurrence (by decide) g648 g633
def g650 : Lower 33 133 105 := recurrence (by decide) g647 g649
def g651 : Lower 34 134 107 := recurrence (by decide) g646 g650
def g652 : Lower 35 135 109 := recurrence (by decide) g645 g651
def g653 : Lower 36 136 111 := recurrence (by decide) g644 g652
def g654 : Lower 35 136 110 := recurrence (by decide) g652 g637
def g655 : Lower 36 137 112 := recurrence (by decide) g653 g654
def g656 : Deny 36 139 112 4 := finishQ 137 (by decide +kernel) g641
def g657 : Lower 33 134 105 := roof 32 (by decide +kernel)
def g658 : Lower 33 135 106 := recurrence (by decide) g657 g641
def g659 : Against 36 137 108 3 3 0 1 := endC 8 (by decide +kernel)
def g660 : Against 36 137 107 2 2 1 2 := endC 10 (by decide +kernel)
def g661 : Against 36 139 108 3 2 1 2 := afterC 10 137 2 2 1 (by decide +kernel) g660
def g662 : Deny 36 139 112 3 := wideBoundary 137 true true true (by decide +kernel) g658 (fun _ => g656) (fun _ => disjointC g659) (fun _ => g661)
def g663 : Against 36 139 109 3 3 1 1 := endC 8 (by decide +kernel)
def g664 : Deny 36 139 112 2 := wideBoundary 136 true false true (by decide +kernel) g637 (fun _ => g662) (by intro; contradiction) (fun _ => g663)
def g665 : Lower 34 135 107 := roof 32 (by decide +kernel)
def g666 : Lower 34 136 108 := recurrence (by decide) g665 g658
def g667 : OverlapCase 36 139 112 := overlapAdvanced 6 (by decide +kernel) (by decide) g654 g666 g663
def g668 : Deny 36 139 112 1 := extended (by decide) g667 (by decide +kernel) g654 g664
def g669 : Lower 36 139 113 := fire g655 g668 (by decide +kernel)
def g670 : Strip 36 139 25 := Strip.last g643 g669
def g671 : Strip 61 164 0 := jump 36 (by decide) g670
def g672 : Strip 34 137 28 := bootstrap 33 (by decide +kernel)
def g673 : Lower 34 138 109 := twoQ 135 135 135 g637 (.inr g658) (.inl rfl) (by decide +kernel)
def g674 : Strip 34 138 28 := Strip.last g672 g673
def g675 : Strip 62 166 0 := jump 34 (by decide) g674
def g676 : Strip 32 136 31 := bootstrap 32 (by decide +kernel)
def g677 : Lower 32 137 105 := oneQ 134 g641 (by decide +kernel)
def g678 : Strip 32 137 31 := Strip.last g676 g677
def g679 : Strip 36 141 27 := jump 32 (by decide) g678
def g680 : Lower 36 139 112 := roof 33 (by decide +kernel)
def g681 : Lower 35 138 110 := roof 33 (by decide +kernel)
def g682 : Lower 35 139 111 := recurrence (by decide) g681 g673
def g683 : Lower 36 140 113 := recurrence (by decide) g680 g682
def g684 : Lower 33 137 106 := roof 33 (by decide +kernel)
def g685 : Lower 33 138 107 := recurrence (by decide) g684 g677
def g686 : Deny 36 142 113 3 := finishQ 140 (by decide +kernel) g685
def g687 : Deny 36 142 113 2 := stepQ 139 (by decide +kernel) g673 g686
def g688 : Deny 36 142 113 1 := combo (by decide +kernel) (by decide +kernel) g682 g687
def g689 : Lower 36 142 114 := fire g683 g688 (by decide +kernel)
def g690 : Strip 36 142 27 := Strip.last g679 g689
def g691 : Strip 63 169 0 := jump 36 (by decide) g690
def g692 : Strip 33 139 31 := bootstrap 33 (by decide +kernel)
def g693 : Lower 31 137 103 := roof 31 (by decide +kernel)
def g694 : Deny 33 140 107 2 := finishQ 138 (by decide +kernel) g693
def g695 : Deny 33 140 107 1 := stepQ 137 (by decide +kernel) g677 g694
def g696 : Lower 33 140 108 := fire g685 g695 (by decide +kernel)
def g697 : Strip 33 140 31 := Strip.last g692 g696
def g698 : Strip 38 145 26 := jump 33 (by decide) g697
def g699 : Lower 38 142 116 := roof 33 (by decide +kernel)
def g700 : Lower 37 141 114 := roof 33 (by decide +kernel)
def g701 : Lower 36 140 112 := roof 33 (by decide +kernel)
def g702 : Lower 35 139 110 := roof 33 (by decide +kernel)
def g703 : Lower 34 138 108 := roof 33 (by decide +kernel)
def g704 : Lower 34 139 109 := recurrence (by decide) g703 g685
def g705 : Lower 35 140 111 := recurrence (by decide) g702 g704
def g706 : Lower 36 141 113 := recurrence (by decide) g701 g705
def g707 : Lower 37 142 115 := recurrence (by decide) g700 g706
def g708 : Lower 38 143 117 := recurrence (by decide) g699 g707
def g709 : Lower 37 143 116 := recurrence (by decide) g707 g689
def g710 : Lower 38 144 118 := recurrence (by decide) g708 g709
def g711 : Lower 34 140 109 := roof 34 (by decide +kernel)
def g712 : Lower 34 141 110 := recurrence (by decide) g711 g696
def g713 : Deny 38 146 118 4 := finishQ 144 (by decide +kernel) g712
def g714 : Lower 35 141 111 := roof 34 (by decide +kernel)
def g715 : Lower 35 142 112 := recurrence (by decide) g714 g712
def g716 : Against 38 144 114 3 3 0 1 := endC 8 (by decide +kernel)
def g717 : Against 38 144 113 2 2 1 2 := endC 10 (by decide +kernel)
def g718 : Against 38 146 114 3 2 1 2 := afterC 10 144 2 2 1 (by decide +kernel) g717
def g719 : Deny 38 146 118 3 := wideBoundary 144 true true true (by decide +kernel) g715 (fun _ => g713) (fun _ => disjointC g716) (fun _ => g718)
def g720 : Against 38 146 115 3 3 1 1 := endC 7 (by decide +kernel)
def g721 : Deny 38 146 118 2 := wideBoundary 143 true false true (by decide +kernel) g689 (fun _ => g719) (by intro; contradiction) (fun _ => g720)
def g722 : Lower 36 142 113 := roof 34 (by decide +kernel)
def g723 : Lower 36 143 114 := recurrence (by decide) g722 g715
def g724 : OverlapCase 38 146 118 := overlapAdvanced 6 (by decide +kernel) (by decide) g709 g723 g720
def g725 : Deny 38 146 118 1 := extended (by decide) g724 (by decide +kernel) g709 g721
def g726 : Lower 38 146 119 := fire g710 g725 (by decide +kernel)
def g727 : Strip 38 146 26 := Strip.last g698 g726
def g728 : Strip 64 172 0 := jump 38 (by decide) g727
def g729 : Strip 35 143 30 := bootstrap 35 (by decide +kernel)
def g730 : Deny 35 144 112 2 := finishQ 141 (by decide +kernel) g696
def g731 : Deny 35 144 112 1 := stepQ 141 (by decide +kernel) g712 g730
def g732 : Lower 35 144 113 := fire g715 g731 (by decide +kernel)
def g733 : Strip 35 144 30 := Strip.last g729 g732
def g734 : Strip 65 174 0 := jump 35 (by decide) g733
def g735 : Strip 33 142 33 := bootstrap 33 (by decide +kernel)
def g736 : Lower 33 143 109 := oneQ 140 g696 (by decide +kernel)
def g737 : Strip 33 143 33 := Strip.last g735 g736
def g738 : Strip 37 147 29 := jump 33 (by decide) g737
def g739 : Lower 37 145 116 := roof 35 (by decide +kernel)
def g740 : Lower 36 144 114 := roof 35 (by decide +kernel)
def g741 : Lower 36 145 115 := recurrence (by decide) g740 g732
def g742 : Lower 37 146 117 := recurrence (by decide) g739 g741
def g743 : Lower 34 143 110 := roof 34 (by decide +kernel)
def g744 : Lower 34 144 111 := recurrence (by decide) g743 g736
def g745 : Deny 37 148 117 3 := finishQ 146 (by decide +kernel) g744
def g746 : Deny 37 148 117 2 := stepQ 145 (by decide +kernel) g732 g745
def g747 : Deny 37 148 117 1 := combo (by decide +kernel) (by decide +kernel) g741 g746
def g748 : Lower 37 148 118 := fire g742 g747 (by decide +kernel)
def g749 : Strip 37 148 29 := Strip.last g738 g748
def g750 : Strip 66 177 0 := jump 37 (by decide) g749
def g751 : Strip 34 145 33 := bootstrap 34 (by decide +kernel)
def g752 : Lower 32 143 107 := roof 32 (by decide +kernel)
def g753 : Deny 34 146 111 2 := finishQ 144 (by decide +kernel) g752
def g754 : Deny 34 146 111 1 := stepQ 143 (by decide +kernel) g736 g753
def g755 : Lower 34 146 112 := fire g744 g754 (by decide +kernel)
def g756 : Strip 34 146 33 := Strip.last g751 g755
def g757 : Strip 39 151 28 := jump 34 (by decide) g756
def g758 : Lower 39 148 120 := roof 35 (by decide +kernel)
def g759 : Lower 38 147 118 := roof 35 (by decide +kernel)
def g760 : Lower 37 146 116 := roof 35 (by decide +kernel)
def g761 : Lower 36 145 114 := roof 35 (by decide +kernel)
def g762 : Lower 35 144 112 := roof 35 (by decide +kernel)
def g763 : Lower 35 145 113 := recurrence (by decide) g762 g744
def g764 : Lower 36 146 115 := recurrence (by decide) g761 g763
def g765 : Lower 37 147 117 := recurrence (by decide) g760 g764
def g766 : Lower 38 148 119 := recurrence (by decide) g759 g765
def g767 : Lower 39 149 121 := recurrence (by decide) g758 g766
def g768 : Lower 38 149 120 := recurrence (by decide) g766 g748
def g769 : Lower 39 150 122 := recurrence (by decide) g767 g768
def g770 : Lower 36 147 115 := roof 36 (by decide +kernel)
def g771 : Lower 35 146 113 := roof 35 (by decide +kernel)
def g772 : Lower 35 147 114 := recurrence (by decide) g771 g755
def g773 : Lower 36 148 116 := recurrence (by decide) g770 g772
def g774 : Against 39 150 118 3 3 0 1 := endC 8 (by decide +kernel)
def g775 : Against 39 152 118 3 2 1 2 := endC 10 (by decide +kernel)
def g776 : Deny 39 152 122 3 := wideBoundary 150 false true true (by decide +kernel) g773 (by intro; contradiction) (fun _ => disjointC g774) (fun _ => g775)
def g777 : Deny 39 152 122 2 := stepQ 149 (by decide +kernel) g748 g776
def g778 : Deny 39 152 122 1 := combo (by decide +kernel) (by decide +kernel) g768 g777
def g779 : Lower 39 152 123 := fire g769 g778 (by decide +kernel)
def g780 : Strip 39 152 28 := Strip.last g757 g779
def g781 : Strip 67 180 0 := jump 39 (by decide) g780
def g782 : Strip 36 149 32 := bootstrap 36 (by decide +kernel)
def g783 : Deny 36 150 116 2 := finishQ 147 (by decide +kernel) g755
def g784 : Deny 36 150 116 1 := stepQ 147 (by decide +kernel) g772 g783
def g785 : Lower 36 150 117 := fire g773 g784 (by decide +kernel)
def g786 : Strip 36 150 32 := Strip.last g782 g785
def g787 : Strip 68 182 0 := jump 36 (by decide) g786
def g788 : Strip 34 148 35 := bootstrap 34 (by decide +kernel)
def g789 : Lower 34 149 113 := oneQ 146 g755 (by decide +kernel)
def g790 : Strip 34 149 35 := Strip.last g788 g789
def g791 : Strip 38 153 31 := jump 34 (by decide) g790
def g792 : Lower 38 151 120 := roof 36 (by decide +kernel)
def g793 : Lower 37 150 118 := roof 36 (by decide +kernel)
def g794 : Lower 37 151 119 := recurrence (by decide) g793 g785
def g795 : Lower 38 152 121 := recurrence (by decide) g792 g794
def g796 : Lower 35 149 114 := roof 35 (by decide +kernel)
def g797 : Lower 35 150 115 := recurrence (by decide) g796 g789
def g798 : Deny 38 154 121 3 := finishQ 152 (by decide +kernel) g797
def g799 : Deny 38 154 121 2 := stepQ 151 (by decide +kernel) g785 g798
def g800 : Deny 38 154 121 1 := stepQ 151 (by decide +kernel) g794 g799
def g801 : Lower 38 154 122 := fire g795 g800 (by decide +kernel)
def g802 : Strip 38 154 31 := Strip.last g791 g801
def g803 : Strip 69 185 0 := jump 38 (by decide) g802
def g804 : Strip 36 152 34 := bootstrap 36 (by decide +kernel)
def g805 : Lower 36 153 118 := oneQ 150 g785 (by decide +kernel)
def g806 : Strip 36 153 34 := Strip.last g804 g805
def g807 : Strip 40 157 30 := jump 36 (by decide) g806
def g808 : Lower 40 154 124 := roof 37 (by decide +kernel)
def g809 : Lower 39 153 122 := roof 37 (by decide +kernel)
def g810 : Lower 38 152 120 := roof 37 (by decide +kernel)
def g811 : Lower 37 151 118 := roof 37 (by decide +kernel)
def g812 : Lower 36 150 116 := roof 36 (by decide +kernel)
def g813 : Lower 36 151 117 := recurrence (by decide) g812 g797
def g814 : Lower 37 152 119 := recurrence (by decide) g811 g813
def g815 : Lower 38 153 121 := recurrence (by decide) g810 g814
def g816 : Lower 39 154 123 := recurrence (by decide) g809 g815
def g817 : Lower 40 155 125 := recurrence (by decide) g808 g816
def g818 : Lower 39 155 124 := recurrence (by decide) g816 g801
def g819 : Lower 40 156 126 := recurrence (by decide) g817 g818
def g820 : Lower 37 153 119 := roof 37 (by decide +kernel)
def g821 : Lower 37 154 120 := recurrence (by decide) g820 g805
def g822 : Deny 40 158 126 3 := finishQ 156 (by decide +kernel) g821
def g823 : Deny 40 158 126 2 := stepQ 155 (by decide +kernel) g801 g822
def g824 : Deny 40 158 126 1 := combo (by decide +kernel) (by decide +kernel) g818 g823
def g825 : Lower 40 158 127 := fire g819 g824 (by decide +kernel)
def g826 : Strip 40 158 30 := Strip.last g807 g825
def g827 : Strip 70 188 0 := jump 40 (by decide) g826
def g828 : Strip 37 155 34 := bootstrap 37 (by decide +kernel)
def g829 : Lower 34 152 114 := oneQ 149 g789 (by decide +kernel)
def g830 : Deny 37 156 120 3 := finishQ 154 (by decide +kernel) g829
def g831 : Lower 35 152 115 := roof 35 (by decide +kernel)
def g832 : Lower 35 153 116 := recurrence (by decide) g831 g829
def g833 : Deny 37 156 120 2 := stepQ 154 (by decide +kernel) g832 g830
def g834 : Deny 37 156 120 1 := stepQ 153 (by decide +kernel) g805 g833
def g835 : Lower 37 156 121 := fire g821 g834 (by decide +kernel)
def g836 : Strip 37 156 34 := Strip.last g828 g835
def g837 : Strip 71 190 0 := jump 37 (by decide) g836
def g838 : Strip 39 159 33 := bootstrap 39 (by decide +kernel)
def g839 : Lower 39 157 124 := roof 38 (by decide +kernel)
def g840 : Lower 38 156 122 := roof 38 (by decide +kernel)
def g841 : Lower 38 157 123 := recurrence (by decide) g840 g835
def g842 : Lower 39 158 125 := recurrence (by decide) g839 g841
def g843 : Lower 36 155 118 := roof 36 (by decide +kernel)
def g844 : Lower 33 152 112 := roof 33 (by decide +kernel)
def g845 : Deny 35 155 116 2 := finishQ 153 (by decide +kernel) g844
def g846 : Deny 35 155 116 1 := stepQ 152 (by decide +kernel) g829 g845
def g847 : Lower 35 155 117 := fire g832 g846 (by decide +kernel)
def g848 : Lower 36 156 119 := recurrence (by decide) g843 g847
def g849 : Deny 39 160 125 3 := finishQ 158 (by decide +kernel) g848
def g850 : Deny 39 160 125 2 := stepQ 157 (by decide +kernel) g835 g849
def g851 : Deny 39 160 125 1 := stepQ 157 (by decide +kernel) g841 g850
def g852 : Lower 39 160 126 := fire g842 g851 (by decide +kernel)
def g853 : Strip 39 160 33 := Strip.last g838 g852
def g854 : Strip 72 193 0 := jump 39 (by decide) g853
def g855 : Strip 37 158 36 := bootstrap 37 (by decide +kernel)
def g856 : Lower 37 159 122 := oneQ 156 g835 (by decide +kernel)
def g857 : Strip 37 159 36 := Strip.last g855 g856
def g858 : Strip 41 163 32 := jump 37 (by decide) g857
def g859 : Lower 41 161 129 := roof 39 (by decide +kernel)
def g860 : Lower 40 160 127 := roof 39 (by decide +kernel)
def g861 : Lower 40 161 128 := recurrence (by decide) g860 g852
def g862 : Lower 41 162 130 := recurrence (by decide) g859 g861
def g863 : Lower 38 159 123 := roof 38 (by decide +kernel)
def g864 : Lower 38 160 124 := recurrence (by decide) g863 g856
def g865 : Deny 41 164 130 3 := finishQ 162 (by decide +kernel) g864
def g866 : Deny 41 164 130 2 := stepQ 161 (by decide +kernel) g852 g865
def g867 : Deny 41 164 130 1 := combo (by decide +kernel) (by decide +kernel) g861 g866
def g868 : Lower 41 164 131 := fire g862 g867 (by decide +kernel)
def g869 : Strip 41 164 32 := Strip.last g858 g868
def g870 : Strip 73 196 0 := jump 41 (by decide) g869
def g871 : Strip 39 162 35 := bootstrap 39 (by decide +kernel)
def g872 : Lower 39 163 127 := oneQ 160 g852 (by decide +kernel)
def g873 : Strip 39 163 35 := Strip.last g871 g872
def g874 : Strip 43 167 31 := jump 39 (by decide) g873
def g875 : Lower 43 164 133 := roof 39 (by decide +kernel)
def g876 : Lower 42 163 131 := roof 39 (by decide +kernel)
def g877 : Lower 41 162 129 := roof 39 (by decide +kernel)
def g878 : Lower 40 161 127 := roof 39 (by decide +kernel)
def g879 : Lower 39 160 125 := roof 39 (by decide +kernel)
def g880 : Lower 39 161 126 := recurrence (by decide) g879 g864
def g881 : Lower 40 162 128 := recurrence (by decide) g878 g880
def g882 : Lower 41 163 130 := recurrence (by decide) g877 g881
def g883 : Lower 42 164 132 := recurrence (by decide) g876 g882
def g884 : Lower 43 165 134 := recurrence (by decide) g875 g883
def g885 : Lower 42 165 133 := recurrence (by decide) g883 g868
def g886 : Lower 43 166 135 := recurrence (by decide) g884 g885
def g887 : Deny 43 168 135 4 := finishQ 166 (by decide +kernel) g872
def g888 : Lower 40 163 128 := roof 40 (by decide +kernel)
def g889 : Lower 40 164 129 := recurrence (by decide) g888 g872
def g890 : Against 43 166 131 3 3 0 1 := endC 8 (by decide +kernel)
def g891 : Against 43 166 130 2 2 1 2 := sharedC 10 164 (by decide +kernel) (by decide) g861
def g892 : Against 43 168 131 3 2 1 2 := afterC 10 166 2 2 1 (by decide +kernel) g891
def g893 : Deny 43 168 135 3 := wideBoundary 166 true true true (by decide +kernel) g889 (fun _ => g887) (fun _ => disjointC g890) (fun _ => g892)
def g894 : Against 43 168 132 3 3 1 1 := endC 8 (by decide +kernel)
def g895 : Deny 43 168 135 2 := wideBoundary 165 true false true (by decide +kernel) g868 (fun _ => g893) (by intro; contradiction) (fun _ => g894)
def g896 : Lower 41 164 130 := roof 40 (by decide +kernel)
def g897 : Lower 41 165 131 := recurrence (by decide) g896 g889
def g898 : OverlapCase 43 168 135 := overlapAdvanced 7 (by decide +kernel) (by decide) g885 g897 g894
def g899 : Deny 43 168 135 1 := extended (by decide) g898 (by decide +kernel) g885 g895
def g900 : Lower 43 168 136 := fire g886 g899 (by decide +kernel)
def g901 : Strip 43 168 31 := Strip.last g874 g900
def g902 : Strip 74 199 0 := jump 43 (by decide) g901
def g903 : Strip 41 166 34 := bootstrap 40 (by decide +kernel)
def g904 : Lower 41 167 132 := twoQ 164 164 164 g868 (.inr g889) (.inl rfl) (by decide +kernel)
def g905 : Strip 41 167 34 := Strip.last g903 g904
def g906 : Strip 75 201 0 := jump 41 (by decide) g905
def g907 : Strip 38 164 38 := bootstrap 38 (by decide +kernel)
def g908 : Lower 38 162 124 := roof 38 (by decide +kernel)
def g909 : Lower 37 162 123 := oneQ 159 g856 (by decide +kernel)
def g910 : Lower 38 163 125 := recurrence (by decide) g908 g909
def g911 : Lower 36 162 121 := roof 36 (by decide +kernel)
def g912 : Deny 38 165 125 2 := finishQ 163 (by decide +kernel) g911
def g913 : Deny 38 165 125 1 := stepQ 162 (by decide +kernel) g909 g912
def g914 : Lower 38 165 126 := fire g910 g913 (by decide +kernel)
def g915 : Strip 38 165 38 := Strip.last g907 g914
def g916 : Strip 43 170 33 := jump 38 (by decide) g915
def g917 : Lower 43 168 135 := roof 40 (by decide +kernel)
def g918 : Lower 42 167 133 := roof 40 (by decide +kernel)
def g919 : Lower 42 168 134 := recurrence (by decide) g918 g904
def g920 : Lower 43 169 136 := recurrence (by decide) g917 g919
def g921 : Lower 40 166 129 := roof 40 (by decide +kernel)
def g922 : Lower 39 165 127 := roof 39 (by decide +kernel)
def g923 : Lower 39 166 128 := recurrence (by decide) g922 g914
def g924 : Lower 40 167 130 := recurrence (by decide) g921 g923
def g925 : Deny 43 171 136 3 := finishQ 169 (by decide +kernel) g924
def g926 : Deny 43 171 136 2 := stepQ 168 (by decide +kernel) g904 g925
def g927 : Deny 43 171 136 1 := combo (by decide +kernel) (by decide +kernel) g919 g926
def g928 : Lower 43 171 137 := fire g920 g927 (by decide +kernel)
def g929 : Strip 43 171 33 := Strip.last g916 g928
def g930 : Strip 76 204 0 := jump 43 (by decide) g929
def g931 : Strip 40 168 37 := bootstrap 40 (by decide +kernel)
def g932 : Deny 40 169 130 2 := finishQ 166 (by decide +kernel) g914
def g933 : Deny 40 169 130 1 := stepQ 166 (by decide +kernel) g923 g932
def g934 : Lower 40 169 131 := fire g924 g933 (by decide +kernel)
def g935 : Strip 40 169 37 := Strip.last g931 g934
def g936 : Strip 45 174 32 := jump 40 (by decide) g935
def g937 : Lower 45 171 139 := roof 41 (by decide +kernel)
def g938 : Lower 44 170 137 := roof 41 (by decide +kernel)
def g939 : Lower 43 169 135 := roof 41 (by decide +kernel)
def g940 : Lower 42 168 133 := roof 41 (by decide +kernel)
def g941 : Lower 41 167 131 := roof 41 (by decide +kernel)
def g942 : Lower 41 168 132 := recurrence (by decide) g941 g924
def g943 : Lower 42 169 134 := recurrence (by decide) g940 g942
def g944 : Lower 43 170 136 := recurrence (by decide) g939 g943
def g945 : Lower 44 171 138 := recurrence (by decide) g938 g944
def g946 : Lower 45 172 140 := recurrence (by decide) g937 g945
def g947 : Lower 44 172 139 := recurrence (by decide) g945 g928
def g948 : Lower 45 173 141 := recurrence (by decide) g946 g947
def g949 : Lower 41 169 132 := roof 41 (by decide +kernel)
def g950 : Lower 41 170 133 := recurrence (by decide) g949 g934
def g951 : Deny 45 175 141 4 := finishQ 173 (by decide +kernel) g950
def g952 : Lower 42 170 134 := roof 41 (by decide +kernel)
def g953 : Lower 42 171 135 := recurrence (by decide) g952 g950
def g954 : Against 45 173 137 3 3 0 1 := endC 8 (by decide +kernel)
def g955 : Against 45 173 136 2 2 1 2 := endC 10 (by decide +kernel)
def g956 : Against 45 175 137 3 2 1 2 := afterC 10 173 2 2 1 (by decide +kernel) g955
def g957 : Deny 45 175 141 3 := wideBoundary 173 true true true (by decide +kernel) g953 (fun _ => g951) (fun _ => disjointC g954) (fun _ => g956)
def g958 : Against 45 175 138 3 3 1 1 := endC 8 (by decide +kernel)
def g959 : Deny 45 175 141 2 := wideBoundary 172 true false true (by decide +kernel) g928 (fun _ => g957) (by intro; contradiction) (fun _ => g958)
def g960 : Lower 43 171 136 := roof 41 (by decide +kernel)
def g961 : Lower 43 172 137 := recurrence (by decide) g960 g953
def g962 : OverlapCase 45 175 141 := overlapAdvanced 6 (by decide +kernel) (by decide) g947 g961 g958
def g963 : Deny 45 175 141 1 := extended (by decide) g962 (by decide +kernel) g947 g959
def g964 : Lower 45 175 142 := fire g948 g963 (by decide +kernel)
def g965 : Strip 45 175 32 := Strip.last g936 g964
def g966 : Strip 77 207 0 := jump 45 (by decide) g965
def g967 : Strip 42 172 36 := bootstrap 42 (by decide +kernel)
def g968 : Deny 42 173 135 2 := finishQ 170 (by decide +kernel) g934
def g969 : Deny 42 173 135 1 := stepQ 170 (by decide +kernel) g950 g968
def g970 : Lower 42 173 136 := fire g953 g969 (by decide +kernel)
def g971 : Strip 42 173 36 := Strip.last g967 g970
def g972 : Strip 78 209 0 := jump 42 (by decide) g971
def g973 : Strip 40 171 39 := bootstrap 40 (by decide +kernel)
def g974 : Lower 40 172 132 := oneQ 169 g934 (by decide +kernel)
def g975 : Strip 40 172 39 := Strip.last g973 g974
def g976 : Strip 44 176 35 := jump 40 (by decide) g975
def g977 : Lower 44 174 139 := roof 42 (by decide +kernel)
def g978 : Lower 43 173 137 := roof 42 (by decide +kernel)
def g979 : Lower 43 174 138 := recurrence (by decide) g978 g970
def g980 : Lower 44 175 140 := recurrence (by decide) g977 g979
def g981 : Lower 41 172 133 := roof 41 (by decide +kernel)
def g982 : Lower 41 173 134 := recurrence (by decide) g981 g974
def g983 : Deny 44 177 140 3 := finishQ 175 (by decide +kernel) g982
def g984 : Deny 44 177 140 2 := stepQ 174 (by decide +kernel) g970 g983
def g985 : Deny 44 177 140 1 := combo (by decide +kernel) (by decide +kernel) g979 g984
def g986 : Lower 44 177 141 := fire g980 g985 (by decide +kernel)
def g987 : Strip 44 177 35 := Strip.last g976 g986
def g988 : Strip 79 212 0 := jump 44 (by decide) g987
def g989 : Strip 41 174 39 := bootstrap 41 (by decide +kernel)
def g990 : Lower 39 172 130 := roof 39 (by decide +kernel)
def g991 : Deny 41 175 134 2 := finishQ 173 (by decide +kernel) g990
def g992 : Deny 41 175 134 1 := stepQ 172 (by decide +kernel) g974 g991
def g993 : Lower 41 175 135 := fire g982 g992 (by decide +kernel)
def g994 : Strip 41 175 39 := Strip.last g989 g993
def g995 : Strip 46 180 34 := jump 41 (by decide) g994
def g996 : Lower 46 177 143 := roof 42 (by decide +kernel)
def g997 : Lower 45 176 141 := roof 42 (by decide +kernel)
def g998 : Lower 44 175 139 := roof 42 (by decide +kernel)
def g999 : Lower 43 174 137 := roof 42 (by decide +kernel)
def g1000 : Lower 42 173 135 := roof 42 (by decide +kernel)
def g1001 : Lower 42 174 136 := recurrence (by decide) g1000 g982
def g1002 : Lower 43 175 138 := recurrence (by decide) g999 g1001
def g1003 : Lower 44 176 140 := recurrence (by decide) g998 g1002
def g1004 : Lower 45 177 142 := recurrence (by decide) g997 g1003
def g1005 : Lower 46 178 144 := recurrence (by decide) g996 g1004
def g1006 : Lower 45 178 143 := recurrence (by decide) g1004 g986
def g1007 : Lower 46 179 145 := recurrence (by decide) g1005 g1006
def g1008 : Lower 42 175 136 := roof 42 (by decide +kernel)
def g1009 : Lower 42 176 137 := recurrence (by decide) g1008 g993
def g1010 : Deny 46 181 145 4 := finishQ 179 (by decide +kernel) g1009
def g1011 : Lower 43 176 138 := roof 43 (by decide +kernel)
def g1012 : Lower 43 177 139 := recurrence (by decide) g1011 g1009
def g1013 : Against 46 179 141 3 3 0 1 := endC 8 (by decide +kernel)
def g1014 : Against 46 181 141 3 2 1 2 := endC 10 (by decide +kernel)
def g1015 : Deny 46 181 145 3 := wideBoundary 179 true true true (by decide +kernel) g1012 (fun _ => g1010) (fun _ => disjointC g1013) (fun _ => g1014)
def g1016 : Deny 46 181 145 2 := stepQ 178 (by decide +kernel) g986 g1015
def g1017 : Deny 46 181 145 1 := combo (by decide +kernel) (by decide +kernel) g1006 g1016
def g1018 : Lower 46 181 146 := fire g1007 g1017 (by decide +kernel)
def g1019 : Strip 46 181 34 := Strip.last g995 g1018
def g1020 : Strip 80 215 0 := jump 46 (by decide) g1019
def g1021 : Strip 43 178 38 := bootstrap 43 (by decide +kernel)
def g1022 : Deny 43 179 139 2 := finishQ 176 (by decide +kernel) g993
def g1023 : Deny 43 179 139 1 := stepQ 176 (by decide +kernel) g1009 g1022
def g1024 : Lower 43 179 140 := fire g1012 g1023 (by decide +kernel)
def g1025 : Strip 43 179 38 := Strip.last g1021 g1024
def g1026 : Strip 81 217 0 := jump 43 (by decide) g1025
def g1027 : Strip 41 177 41 := bootstrap 41 (by decide +kernel)
def g1028 : Lower 41 178 136 := oneQ 175 g993 (by decide +kernel)
def g1029 : Strip 41 178 41 := Strip.last g1027 g1028
def g1030 : Strip 45 182 37 := jump 41 (by decide) g1029
def g1031 : Lower 45 180 143 := roof 44 (by decide +kernel)
def g1032 : Lower 44 179 141 := roof 44 (by decide +kernel)
def g1033 : Lower 44 180 142 := recurrence (by decide) g1032 g1024
def g1034 : Lower 45 181 144 := recurrence (by decide) g1031 g1033
def g1035 : Lower 42 178 137 := roof 42 (by decide +kernel)
def g1036 : Lower 42 179 138 := recurrence (by decide) g1035 g1028
def g1037 : Deny 45 183 144 3 := finishQ 181 (by decide +kernel) g1036
def g1038 : Deny 45 183 144 2 := stepQ 180 (by decide +kernel) g1024 g1037
def g1039 : Deny 45 183 144 1 := stepQ 180 (by decide +kernel) g1033 g1038
def g1040 : Lower 45 183 145 := fire g1034 g1039 (by decide +kernel)
def g1041 : Strip 45 183 37 := Strip.last g1030 g1040
def g1042 : Strip 82 220 0 := jump 45 (by decide) g1041
def g1043 : Strip 42 180 41 := bootstrap 42 (by decide +kernel)
def g1044 : Lower 37 171 126 := roof 37 (by decide +kernel)
def g1045 : Deny 39 174 130 2 := finishQ 172 (by decide +kernel) g1044
def g1046 : Lower 38 168 127 := oneQ 165 g914 (by decide +kernel)
def g1047 : Lower 38 171 128 := oneQ 168 g1046 (by decide +kernel)
def g1048 : Deny 39 174 130 1 := stepQ 171 (by decide +kernel) g1047 g1045
def g1049 : Lower 39 174 131 := fire g990 g1048 (by decide +kernel)
def g1050 : Lower 39 177 132 := oneQ 174 g1049 (by decide +kernel)
def g1051 : Deny 42 181 138 3 := finishQ 179 (by decide +kernel) g1050
def g1052 : Lower 40 178 134 := roof 40 (by decide +kernel)
def g1053 : Deny 42 181 138 2 := stepQ 179 (by decide +kernel) g1052 g1051
def g1054 : Deny 42 181 138 1 := stepQ 178 (by decide +kernel) g1028 g1053
def g1055 : Lower 42 181 139 := fire g1036 g1054 (by decide +kernel)
def g1056 : Strip 42 181 41 := Strip.last g1043 g1055
def g1057 : Strip 47 186 36 := jump 42 (by decide) g1056
def g1058 : Lower 47 183 147 := roof 44 (by decide +kernel)
def g1059 : Lower 46 182 145 := roof 44 (by decide +kernel)
def g1060 : Lower 45 181 143 := roof 44 (by decide +kernel)
def g1061 : Lower 44 180 141 := roof 44 (by decide +kernel)
def g1062 : Lower 43 179 139 := roof 43 (by decide +kernel)
def g1063 : Lower 43 180 140 := recurrence (by decide) g1062 g1036
def g1064 : Lower 44 181 142 := recurrence (by decide) g1061 g1063
def g1065 : Lower 45 182 144 := recurrence (by decide) g1060 g1064
def g1066 : Lower 46 183 146 := recurrence (by decide) g1059 g1065
def g1067 : Lower 47 184 148 := recurrence (by decide) g1058 g1066
def g1068 : Lower 46 184 147 := recurrence (by decide) g1066 g1040
def g1069 : Lower 47 185 149 := recurrence (by decide) g1067 g1068
def g1070 : Lower 44 182 142 := roof 44 (by decide +kernel)
def g1071 : Lower 43 181 140 := roof 43 (by decide +kernel)
def g1072 : Lower 43 182 141 := recurrence (by decide) g1071 g1055
def g1073 : Lower 44 183 143 := recurrence (by decide) g1070 g1072
def g1074 : Deny 47 187 149 3 := finishQ 185 (by decide +kernel) g1073
def g1075 : Deny 47 187 149 2 := stepQ 184 (by decide +kernel) g1040 g1074
def g1076 : Deny 47 187 149 1 := combo (by decide +kernel) (by decide +kernel) g1068 g1075
def g1077 : Lower 47 187 150 := fire g1069 g1076 (by decide +kernel)
def g1078 : Strip 47 187 36 := Strip.last g1057 g1077
def g1079 : Strip 83 223 0 := jump 47 (by decide) g1078
def g1080 : Strip 44 184 40 := bootstrap 44 (by decide +kernel)
def g1081 : Lower 41 181 137 := oneQ 178 g1028 (by decide +kernel)
def g1082 : Deny 44 185 143 3 := finishQ 183 (by decide +kernel) g1081
def g1083 : Deny 44 185 143 2 := stepQ 182 (by decide +kernel) g1055 g1082
def g1084 : Deny 44 185 143 1 := stepQ 182 (by decide +kernel) g1072 g1083
def g1085 : Lower 44 185 144 := fire g1073 g1084 (by decide +kernel)
def g1086 : Strip 44 185 40 := Strip.last g1080 g1085
def g1087 : Strip 84 225 0 := jump 44 (by decide) g1086
def g1088 : Strip 46 188 39 := bootstrap 46 (by decide +kernel)
def g1089 : Lower 46 186 147 := roof 45 (by decide +kernel)
def g1090 : Lower 45 185 145 := roof 45 (by decide +kernel)
def g1091 : Lower 45 186 146 := recurrence (by decide) g1090 g1085
def g1092 : Lower 46 187 148 := recurrence (by decide) g1089 g1091
def g1093 : Lower 43 184 141 := roof 43 (by decide +kernel)
def g1094 : Lower 42 184 140 := oneQ 181 g1055 (by decide +kernel)
def g1095 : Lower 43 185 142 := recurrence (by decide) g1093 g1094
def g1096 : Deny 46 189 148 3 := finishQ 187 (by decide +kernel) g1095
def g1097 : Deny 46 189 148 2 := stepQ 186 (by decide +kernel) g1085 g1096
def g1098 : Deny 46 189 148 1 := stepQ 186 (by decide +kernel) g1091 g1097
def g1099 : Lower 46 189 149 := fire g1092 g1098 (by decide +kernel)
def g1100 : Strip 46 189 39 := Strip.last g1088 g1099
def g1101 : Strip 85 228 0 := jump 46 (by decide) g1100
def g1102 : Strip 44 187 42 := bootstrap 44 (by decide +kernel)
def g1103 : Lower 44 188 145 := oneQ 185 g1085 (by decide +kernel)
def g1104 : Strip 44 188 42 := Strip.last g1102 g1103
def g1105 : Strip 48 192 38 := jump 44 (by decide) g1104
def g1106 : Lower 48 190 152 := roof 46 (by decide +kernel)
def g1107 : Lower 47 189 150 := roof 46 (by decide +kernel)
def g1108 : Lower 47 190 151 := recurrence (by decide) g1107 g1099
def g1109 : Lower 48 191 153 := recurrence (by decide) g1106 g1108
def g1110 : Lower 45 188 146 := roof 45 (by decide +kernel)
def g1111 : Lower 45 189 147 := recurrence (by decide) g1110 g1103
def g1112 : Deny 48 193 153 3 := finishQ 191 (by decide +kernel) g1111
def g1113 : Deny 48 193 153 2 := stepQ 190 (by decide +kernel) g1099 g1112
def g1114 : Deny 48 193 153 1 := combo (by decide +kernel) (by decide +kernel) g1108 g1113
def g1115 : Lower 48 193 154 := fire g1109 g1114 (by decide +kernel)
def g1116 : Strip 48 193 38 := Strip.last g1105 g1115
def g1117 : Strip 86 231 0 := jump 48 (by decide) g1116
def g1118 : Strip 45 190 42 := bootstrap 45 (by decide +kernel)
def g1119 : Lower 42 187 141 := oneQ 184 g1094 (by decide +kernel)
def g1120 : Deny 45 191 147 3 := finishQ 189 (by decide +kernel) g1119
def g1121 : Lower 43 187 142 := roof 43 (by decide +kernel)
def g1122 : Lower 43 188 143 := recurrence (by decide) g1121 g1119
def g1123 : Deny 45 191 147 2 := stepQ 189 (by decide +kernel) g1122 g1120
def g1124 : Deny 45 191 147 1 := stepQ 188 (by decide +kernel) g1103 g1123
def g1125 : Lower 45 191 148 := fire g1111 g1124 (by decide +kernel)
def g1126 : Strip 45 191 42 := Strip.last g1118 g1125
def g1127 : Strip 50 196 37 := jump 45 (by decide) g1126
def g1128 : Lower 50 193 156 := roof 46 (by decide +kernel)
def g1129 : Lower 49 192 154 := roof 46 (by decide +kernel)
def g1130 : Lower 48 191 152 := roof 46 (by decide +kernel)
def g1131 : Lower 47 190 150 := roof 46 (by decide +kernel)
def g1132 : Lower 46 189 148 := roof 46 (by decide +kernel)
def g1133 : Lower 46 190 149 := recurrence (by decide) g1132 g1111
def g1134 : Lower 47 191 151 := recurrence (by decide) g1131 g1133
def g1135 : Lower 48 192 153 := recurrence (by decide) g1130 g1134
def g1136 : Lower 49 193 155 := recurrence (by decide) g1129 g1135
def g1137 : Lower 50 194 157 := recurrence (by decide) g1128 g1136
def g1138 : Lower 49 194 156 := recurrence (by decide) g1136 g1115
def g1139 : Lower 50 195 158 := recurrence (by decide) g1137 g1138
def g1140 : Lower 46 191 149 := roof 46 (by decide +kernel)
def g1141 : Lower 46 192 150 := recurrence (by decide) g1140 g1125
def g1142 : Deny 50 197 158 4 := finishQ 195 (by decide +kernel) g1141
def g1143 : Lower 47 192 151 := roof 47 (by decide +kernel)
def g1144 : Lower 47 193 152 := recurrence (by decide) g1143 g1141
def g1145 : Against 50 195 154 3 3 0 1 := endC 8 (by decide +kernel)
def g1146 : Against 50 195 153 2 2 1 2 := endC 10 (by decide +kernel)
def g1147 : Against 50 197 154 3 2 1 2 := afterC 10 195 2 2 1 (by decide +kernel) g1146
def g1148 : Deny 50 197 158 3 := wideBoundary 195 true true true (by decide +kernel) g1144 (fun _ => g1142) (fun _ => disjointC g1145) (fun _ => g1147)
def g1149 : Against 50 197 155 3 3 1 1 := endC 8 (by decide +kernel)
def g1150 : Deny 50 197 158 2 := wideBoundary 194 true false true (by decide +kernel) g1115 (fun _ => g1148) (by intro; contradiction) (fun _ => g1149)
def g1151 : Lower 48 193 153 := roof 47 (by decide +kernel)
def g1152 : Lower 48 194 154 := recurrence (by decide) g1151 g1144
def g1153 : OverlapCase 50 197 158 := overlapAdvanced 7 (by decide +kernel) (by decide) g1138 g1152 g1149
def g1154 : Deny 50 197 158 1 := extended (by decide) g1153 (by decide +kernel) g1138 g1150
def g1155 : Lower 50 197 159 := fire g1139 g1154 (by decide +kernel)
def g1156 : Strip 50 197 37 := Strip.last g1127 g1155
def g1157 : Strip 87 234 0 := jump 50 (by decide) g1156
def g1158 : Strip 47 194 41 := bootstrap 47 (by decide +kernel)
def g1159 : Lower 44 190 145 := roof 44 (by decide +kernel)
def g1160 : Lower 41 187 139 := roof 41 (by decide +kernel)
def g1161 : Deny 43 190 143 2 := finishQ 188 (by decide +kernel) g1160
def g1162 : Deny 43 190 143 1 := stepQ 187 (by decide +kernel) g1119 g1161
def g1163 : Lower 43 190 144 := fire g1122 g1162 (by decide +kernel)
def g1164 : Lower 44 191 146 := recurrence (by decide) g1159 g1163
def g1165 : Deny 47 195 152 3 := finishQ 193 (by decide +kernel) g1164
def g1166 : Deny 47 195 152 2 := stepQ 192 (by decide +kernel) g1125 g1165
def g1167 : Deny 47 195 152 1 := stepQ 192 (by decide +kernel) g1141 g1166
def g1168 : Lower 47 195 153 := fire g1144 g1167 (by decide +kernel)
def g1169 : Strip 47 195 41 := Strip.last g1158 g1168
def g1170 : Strip 88 236 0 := jump 47 (by decide) g1169
def g1171 : Strip 45 193 44 := bootstrap 45 (by decide +kernel)
def g1172 : Lower 45 194 149 := oneQ 191 g1125 (by decide +kernel)
def g1173 : Strip 45 194 44 := Strip.last g1171 g1172
def g1174 : Strip 49 198 40 := jump 45 (by decide) g1173
def g1175 : Lower 49 196 156 := roof 48 (by decide +kernel)
def g1176 : Lower 48 195 154 := roof 48 (by decide +kernel)
def g1177 : Lower 48 196 155 := recurrence (by decide) g1176 g1168
def g1178 : Lower 49 197 157 := recurrence (by decide) g1175 g1177
def g1179 : Lower 46 194 150 := roof 46 (by decide +kernel)
def g1180 : Lower 46 195 151 := recurrence (by decide) g1179 g1172
def g1181 : Deny 49 199 157 3 := finishQ 197 (by decide +kernel) g1180
def g1182 : Deny 49 199 157 2 := stepQ 196 (by decide +kernel) g1168 g1181
def g1183 : Deny 49 199 157 1 := combo (by decide +kernel) (by decide +kernel) g1177 g1182
def g1184 : Lower 49 199 158 := fire g1178 g1183 (by decide +kernel)
def g1185 : Strip 49 199 40 := Strip.last g1174 g1184
def g1186 : Strip 89 239 0 := jump 49 (by decide) g1185
def g1187 : Strip 47 197 43 := bootstrap 47 (by decide +kernel)
def g1188 : Lower 47 198 154 := oneQ 195 g1168 (by decide +kernel)
def g1189 : Strip 47 198 43 := Strip.last g1187 g1188
def g1190 : Strip 51 202 39 := jump 47 (by decide) g1189
def g1191 : Lower 51 199 160 := roof 48 (by decide +kernel)
def g1192 : Lower 50 198 158 := roof 48 (by decide +kernel)
def g1193 : Lower 49 197 156 := roof 48 (by decide +kernel)
def g1194 : Lower 48 196 154 := roof 48 (by decide +kernel)
def g1195 : Lower 47 195 152 := roof 47 (by decide +kernel)
def g1196 : Lower 47 196 153 := recurrence (by decide) g1195 g1180
def g1197 : Lower 48 197 155 := recurrence (by decide) g1194 g1196
def g1198 : Lower 49 198 157 := recurrence (by decide) g1193 g1197
def g1199 : Lower 50 199 159 := recurrence (by decide) g1192 g1198
def g1200 : Lower 51 200 161 := recurrence (by decide) g1191 g1199
def g1201 : Lower 50 200 160 := recurrence (by decide) g1199 g1184
def g1202 : Lower 51 201 162 := recurrence (by decide) g1200 g1201
def g1203 : Deny 51 203 162 4 := finishQ 201 (by decide +kernel) g1188
def g1204 : Lower 48 198 155 := roof 48 (by decide +kernel)
def g1205 : Lower 48 199 156 := recurrence (by decide) g1204 g1188
def g1206 : Against 51 201 158 3 3 0 1 := endC 8 (by decide +kernel)
def g1207 : Against 51 201 157 2 2 1 2 := endC 11 (by decide +kernel)
def g1208 : Against 51 203 158 3 2 1 2 := afterC 10 201 2 2 1 (by decide +kernel) g1207
def g1209 : Deny 51 203 162 3 := wideBoundary 201 true true true (by decide +kernel) g1205 (fun _ => g1203) (fun _ => disjointC g1206) (fun _ => g1208)
def g1210 : Against 51 203 159 3 3 1 1 := endC 8 (by decide +kernel)
def g1211 : Deny 51 203 162 2 := wideBoundary 200 true false true (by decide +kernel) g1184 (fun _ => g1209) (by intro; contradiction) (fun _ => g1210)
def g1212 : Lower 49 199 157 := roof 49 (by decide +kernel)
def g1213 : Lower 49 200 158 := recurrence (by decide) g1212 g1205
def g1214 : OverlapCase 51 203 162 := overlapAdvanced 7 (by decide +kernel) (by decide) g1201 g1213 g1210
def g1215 : Deny 51 203 162 1 := extended (by decide) g1214 (by decide +kernel) g1201 g1211
def g1216 : Lower 51 203 163 := fire g1202 g1215 (by decide +kernel)
def g1217 : Strip 51 203 39 := Strip.last g1190 g1216
def g1218 : Strip 90 242 0 := jump 51 (by decide) g1217
def g1219 : Strip 49 201 42 := bootstrap 49 (by decide +kernel)
def g1220 : Lower 49 202 159 := twoQ 199 199 199 g1184 (.inr g1205) (.inl rfl) (by decide +kernel)
def g1221 : Strip 49 202 42 := Strip.last g1219 g1220
def g1222 : Strip 91 244 0 := jump 49 (by decide) g1221
def g1223 : Strip 46 199 46 := bootstrap 46 (by decide +kernel)
def g1224 : Lower 46 197 151 := roof 46 (by decide +kernel)
def g1225 : Lower 45 197 150 := oneQ 194 g1172 (by decide +kernel)
def g1226 : Lower 46 198 152 := recurrence (by decide) g1224 g1225
def g1227 : Lower 44 197 148 := roof 44 (by decide +kernel)
def g1228 : Deny 46 200 152 2 := finishQ 198 (by decide +kernel) g1227
def g1229 : Deny 46 200 152 1 := stepQ 197 (by decide +kernel) g1225 g1228
def g1230 : Lower 46 200 153 := fire g1226 g1229 (by decide +kernel)
def g1231 : Strip 46 200 46 := Strip.last g1223 g1230
def g1232 : Strip 51 205 41 := jump 46 (by decide) g1231
def g1233 : Lower 50 202 160 := roof 49 (by decide +kernel)
def g1234 : Lower 50 203 161 := recurrence (by decide) g1233 g1220
def g1235 : Lower 51 206 164 := twoQ 203 203 203 g1216 (.inr g1234) (.inl rfl) (by decide +kernel)
def g1236 : Strip 51 206 41 := Strip.last g1232 g1235
def g1237 : Strip 92 247 0 := jump 51 (by decide) g1236
def g1238 : Strip 48 203 45 := bootstrap 48 (by decide +kernel)
def g1239 : Lower 48 201 156 := roof 48 (by decide +kernel)
def g1240 : Lower 47 200 154 := roof 47 (by decide +kernel)
def g1241 : Lower 47 201 155 := recurrence (by decide) g1240 g1230
def g1242 : Lower 48 202 157 := recurrence (by decide) g1239 g1241
def g1243 : Deny 48 204 157 2 := finishQ 201 (by decide +kernel) g1230
def g1244 : Deny 48 204 157 1 := stepQ 201 (by decide +kernel) g1241 g1243
def g1245 : Lower 48 204 158 := fire g1242 g1244 (by decide +kernel)
def g1246 : Strip 48 204 45 := Strip.last g1238 g1245
def g1247 : Strip 53 209 40 := jump 48 (by decide) g1246
def g1248 : Lower 53 206 166 := roof 50 (by decide +kernel)
def g1249 : Lower 52 205 164 := roof 50 (by decide +kernel)
def g1250 : Lower 51 204 162 := roof 50 (by decide +kernel)
def g1251 : Lower 50 203 160 := roof 50 (by decide +kernel)
def g1252 : Lower 49 202 158 := roof 49 (by decide +kernel)
def g1253 : Lower 49 203 159 := recurrence (by decide) g1252 g1242
def g1254 : Lower 50 204 161 := recurrence (by decide) g1251 g1253
def g1255 : Lower 51 205 163 := recurrence (by decide) g1250 g1254
def g1256 : Lower 52 206 165 := recurrence (by decide) g1249 g1255
def g1257 : Lower 53 207 167 := recurrence (by decide) g1248 g1256
def g1258 : Lower 52 207 166 := recurrence (by decide) g1256 g1235
def g1259 : Lower 53 208 168 := recurrence (by decide) g1257 g1258
def g1260 : Lower 50 205 161 := roof 50 (by decide +kernel)
def g1261 : Lower 49 204 159 := roof 49 (by decide +kernel)
def g1262 : Lower 49 205 160 := recurrence (by decide) g1261 g1245
def g1263 : Lower 50 206 162 := recurrence (by decide) g1260 g1262
def g1264 : Deny 53 210 168 3 := finishQ 208 (by decide +kernel) g1263
def g1265 : Deny 53 210 168 2 := stepQ 207 (by decide +kernel) g1235 g1264
def g1266 : Deny 53 210 168 1 := combo (by decide +kernel) (by decide +kernel) g1258 g1265
def g1267 : Lower 53 210 169 := fire g1259 g1266 (by decide +kernel)
def g1268 : Strip 53 210 40 := Strip.last g1247 g1267
def g1269 : Strip 93 250 0 := jump 53 (by decide) g1268
def g1270 : Strip 50 207 44 := bootstrap 50 (by decide +kernel)
def g1271 : Deny 50 208 162 2 := finishQ 205 (by decide +kernel) g1245
def g1272 : Deny 50 208 162 1 := stepQ 205 (by decide +kernel) g1262 g1271
def g1273 : Lower 50 208 163 := fire g1263 g1272 (by decide +kernel)
def g1274 : Strip 50 208 44 := Strip.last g1270 g1273
def g1275 : Strip 94 252 0 := jump 50 (by decide) g1274
def g1276 : Strip 52 211 43 := bootstrap 52 (by decide +kernel)
def g1277 : Lower 52 209 166 := roof 51 (by decide +kernel)
def g1278 : Lower 51 208 164 := roof 51 (by decide +kernel)
def g1279 : Lower 51 209 165 := recurrence (by decide) g1278 g1273
def g1280 : Lower 52 210 167 := recurrence (by decide) g1277 g1279
def g1281 : Lower 49 207 160 := roof 49 (by decide +kernel)
def g1282 : Lower 48 206 158 := roof 48 (by decide +kernel)
def g1283 : Lower 47 203 155 := roof 47 (by decide +kernel)
def g1284 : Lower 46 203 154 := oneQ 200 g1230 (by decide +kernel)
def g1285 : Lower 47 204 156 := recurrence (by decide) g1283 g1284
def g1286 : Lower 44 200 149 := roof 44 (by decide +kernel)
def g1287 : Lower 42 199 145 := roof 42 (by decide +kernel)
def g1288 : Deny 44 202 149 2 := finishQ 200 (by decide +kernel) g1287
def g1289 : Lower 43 193 145 := oneQ 190 g1163 (by decide +kernel)
def g1290 : Lower 43 196 146 := oneQ 193 g1289 (by decide +kernel)
def g1291 : Lower 43 199 147 := oneQ 196 g1290 (by decide +kernel)
def g1292 : Deny 44 202 149 1 := stepQ 199 (by decide +kernel) g1291 g1288
def g1293 : Lower 44 202 150 := fire g1286 g1292 (by decide +kernel)
def g1294 : Deny 47 206 156 3 := finishQ 204 (by decide +kernel) g1293
def g1295 : Lower 45 203 152 := roof 45 (by decide +kernel)
def g1296 : Deny 47 206 156 2 := stepQ 204 (by decide +kernel) g1295 g1294
def g1297 : Deny 47 206 156 1 := stepQ 203 (by decide +kernel) g1284 g1296
def g1298 : Lower 47 206 157 := fire g1285 g1297 (by decide +kernel)
def g1299 : Lower 48 207 159 := recurrence (by decide) g1282 g1298
def g1300 : Lower 49 208 161 := recurrence (by decide) g1281 g1299
def g1301 : Deny 52 212 167 3 := finishQ 210 (by decide +kernel) g1300
def g1302 : Deny 52 212 167 2 := stepQ 209 (by decide +kernel) g1273 g1301
def g1303 : Deny 52 212 167 1 := stepQ 209 (by decide +kernel) g1279 g1302
def g1304 : Lower 52 212 168 := fire g1280 g1303 (by decide +kernel)
def g1305 : Strip 52 212 43 := Strip.last g1276 g1304
def g1306 : Strip 95 255 0 := jump 52 (by decide) g1305
def g1307 : Strip 49 209 47 := bootstrap 49 (by decide +kernel)
def g1308 : Deny 49 210 161 2 := finishQ 207 (by decide +kernel) g1298
def g1309 : Deny 49 210 161 1 := stepQ 207 (by decide +kernel) g1299 g1308
def g1310 : Lower 49 210 162 := fire g1300 g1309 (by decide +kernel)
def g1311 : Strip 49 210 47 := Strip.last g1307 g1310
def g1312 : Strip 54 215 42 := jump 49 (by decide) g1311
def g1313 : Lower 54 213 171 := roof 52 (by decide +kernel)
def g1314 : Lower 53 212 169 := roof 52 (by decide +kernel)
def g1315 : Lower 53 213 170 := recurrence (by decide) g1314 g1304
def g1316 : Lower 54 214 172 := recurrence (by decide) g1313 g1315
def g1317 : Lower 51 211 165 := roof 51 (by decide +kernel)
def g1318 : Lower 50 210 163 := roof 50 (by decide +kernel)
def g1319 : Lower 50 211 164 := recurrence (by decide) g1318 g1310
def g1320 : Lower 51 212 166 := recurrence (by decide) g1317 g1319
def g1321 : Deny 54 216 172 3 := finishQ 214 (by decide +kernel) g1320
def g1322 : Deny 54 216 172 2 := stepQ 213 (by decide +kernel) g1304 g1321
def g1323 : Deny 54 216 172 1 := combo (by decide +kernel) (by decide +kernel) g1315 g1322
def g1324 : Lower 54 216 173 := fire g1316 g1323 (by decide +kernel)
def g1325 : Strip 54 216 42 := Strip.last g1312 g1324
def g1326 : Strip 96 258 0 := jump 54 (by decide) g1325
def g1327 : Strip 51 213 46 := bootstrap 51 (by decide +kernel)
def g1328 : Deny 51 214 166 2 := finishQ 211 (by decide +kernel) g1310
def g1329 : Deny 51 214 166 1 := stepQ 211 (by decide +kernel) g1319 g1328
def g1330 : Lower 51 214 167 := fire g1320 g1329 (by decide +kernel)
def g1331 : Strip 51 214 46 := Strip.last g1327 g1330
def g1332 : Strip 97 260 0 := jump 51 (by decide) g1331
def g1333 : Strip 53 217 45 := bootstrap 53 (by decide +kernel)
def g1334 : Lower 53 215 170 := roof 53 (by decide +kernel)
def g1335 : Lower 52 214 168 := roof 52 (by decide +kernel)
def g1336 : Lower 52 215 169 := recurrence (by decide) g1335 g1330
def g1337 : Lower 53 216 171 := recurrence (by decide) g1334 g1336
def g1338 : Lower 50 213 164 := roof 50 (by decide +kernel)
def g1339 : Lower 49 213 163 := oneQ 210 g1310 (by decide +kernel)
def g1340 : Lower 50 214 165 := recurrence (by decide) g1338 g1339
def g1341 : Deny 53 218 171 3 := finishQ 216 (by decide +kernel) g1340
def g1342 : Deny 53 218 171 2 := stepQ 215 (by decide +kernel) g1330 g1341
def g1343 : Deny 53 218 171 1 := stepQ 215 (by decide +kernel) g1336 g1342
def g1344 : Lower 53 218 172 := fire g1337 g1343 (by decide +kernel)
def g1345 : Strip 53 218 45 := Strip.last g1333 g1344
def g1346 : Strip 98 263 0 := jump 53 (by decide) g1345
def g1347 : Strip 50 215 49 := bootstrap 50 (by decide +kernel)
def g1348 : Lower 48 213 161 := roof 48 (by decide +kernel)
def g1349 : Deny 50 216 165 2 := finishQ 214 (by decide +kernel) g1348
def g1350 : Deny 50 216 165 1 := stepQ 213 (by decide +kernel) g1339 g1349
def g1351 : Lower 50 216 166 := fire g1340 g1350 (by decide +kernel)
def g1352 : Strip 50 216 49 := Strip.last g1347 g1351
def g1353 : Strip 55 221 44 := jump 50 (by decide) g1352
def g1354 : Lower 55 219 175 := roof 53 (by decide +kernel)
def g1355 : Lower 54 218 173 := roof 53 (by decide +kernel)
def g1356 : Lower 54 219 174 := recurrence (by decide) g1355 g1344
def g1357 : Lower 55 220 176 := recurrence (by decide) g1354 g1356
def g1358 : Lower 52 217 169 := roof 52 (by decide +kernel)
def g1359 : Lower 51 216 167 := roof 51 (by decide +kernel)
def g1360 : Lower 51 217 168 := recurrence (by decide) g1359 g1351
def g1361 : Lower 52 218 170 := recurrence (by decide) g1358 g1360
def g1362 : Deny 55 222 176 3 := finishQ 220 (by decide +kernel) g1361
def g1363 : Deny 55 222 176 2 := stepQ 219 (by decide +kernel) g1344 g1362
def g1364 : Deny 55 222 176 1 := combo (by decide +kernel) (by decide +kernel) g1356 g1363
def g1365 : Lower 55 222 177 := fire g1357 g1364 (by decide +kernel)
def g1366 : Strip 55 222 44 := Strip.last g1353 g1365
def g1367 : Strip 99 266 0 := jump 55 (by decide) g1366
def g1368 : Strip 52 219 48 := bootstrap 52 (by decide +kernel)
def g1369 : Deny 52 220 170 2 := finishQ 217 (by decide +kernel) g1351
def g1370 : Deny 52 220 170 1 := stepQ 217 (by decide +kernel) g1360 g1369
def g1371 : Lower 52 220 171 := fire g1361 g1370 (by decide +kernel)
def g1372 : Strip 52 220 48 := Strip.last g1368 g1371
def g1373 : Strip 57 225 43 := jump 52 (by decide) g1372
def g1374 : Lower 57 222 179 := roof 54 (by decide +kernel)
def g1375 : Lower 56 221 177 := roof 54 (by decide +kernel)
def g1376 : Lower 55 220 175 := roof 54 (by decide +kernel)
def g1377 : Lower 54 219 173 := roof 54 (by decide +kernel)
def g1378 : Lower 53 218 171 := roof 53 (by decide +kernel)
def g1379 : Lower 53 219 172 := recurrence (by decide) g1378 g1361
def g1380 : Lower 54 220 174 := recurrence (by decide) g1377 g1379
def g1381 : Lower 55 221 176 := recurrence (by decide) g1376 g1380
def g1382 : Lower 56 222 178 := recurrence (by decide) g1375 g1381
def g1383 : Lower 57 223 180 := recurrence (by decide) g1374 g1382
def g1384 : Lower 56 223 179 := recurrence (by decide) g1382 g1365
def g1385 : Lower 57 224 181 := recurrence (by decide) g1383 g1384
def g1386 : Lower 53 220 172 := roof 53 (by decide +kernel)
def g1387 : Lower 53 221 173 := recurrence (by decide) g1386 g1371
def g1388 : Deny 57 226 181 4 := finishQ 224 (by decide +kernel) g1387
def g1389 : Lower 54 221 174 := roof 54 (by decide +kernel)
def g1390 : Lower 54 222 175 := recurrence (by decide) g1389 g1387
def g1391 : Against 57 224 177 3 3 0 1 := endC 8 (by decide +kernel)
def g1392 : Against 57 224 176 2 2 1 2 := endC 11 (by decide +kernel)
def g1393 : Against 57 226 177 3 2 1 2 := afterC 10 224 2 2 1 (by decide +kernel) g1392
def g1394 : Deny 57 226 181 3 := wideBoundary 224 true true true (by decide +kernel) g1390 (fun _ => g1388) (fun _ => disjointC g1391) (fun _ => g1393)
def g1395 : Against 57 226 178 3 3 1 1 := endC 8 (by decide +kernel)
def g1396 : Deny 57 226 181 2 := wideBoundary 223 true false true (by decide +kernel) g1365 (fun _ => g1394) (by intro; contradiction) (fun _ => g1395)
def g1397 : Lower 55 222 176 := roof 54 (by decide +kernel)
def g1398 : Lower 55 223 177 := recurrence (by decide) g1397 g1390
def g1399 : OverlapCase 57 226 181 := overlapAdvanced 7 (by decide +kernel) (by decide) g1384 g1398 g1395
def g1400 : Deny 57 226 181 1 := extended (by decide) g1399 (by decide +kernel) g1384 g1396
def g1401 : Lower 57 226 182 := fire g1385 g1400 (by decide +kernel)
def g1402 : Strip 57 226 43 := Strip.last g1373 g1401
def g1403 : Strip 100 269 0 := jump 57 (by decide) g1402
def g1404 : Strip 54 223 47 := bootstrap 54 (by decide +kernel)
def g1405 : Lower 51 219 168 := roof 51 (by decide +kernel)
def g1406 : Lower 50 219 167 := oneQ 216 g1351 (by decide +kernel)
def g1407 : Lower 51 220 169 := recurrence (by decide) g1405 g1406
def g1408 : Deny 54 224 175 3 := finishQ 222 (by decide +kernel) g1407
def g1409 : Deny 54 224 175 2 := stepQ 221 (by decide +kernel) g1371 g1408
def g1410 : Deny 54 224 175 1 := stepQ 221 (by decide +kernel) g1387 g1409
def g1411 : Lower 54 224 176 := fire g1390 g1410 (by decide +kernel)
def g1412 : Strip 54 224 47 := Strip.last g1404 g1411
def g1413 : Strip 101 271 0 := jump 54 (by decide) g1412
def g1414 : Strip 51 221 51 := bootstrap 51 (by decide +kernel)
def g1415 : Lower 46 212 157 := roof 46 (by decide +kernel)
def g1416 : Deny 48 215 161 2 := finishQ 213 (by decide +kernel) g1415
def g1417 : Lower 47 209 158 := oneQ 206 g1298 (by decide +kernel)
def g1418 : Lower 47 212 159 := oneQ 209 g1417 (by decide +kernel)
def g1419 : Deny 48 215 161 1 := stepQ 212 (by decide +kernel) g1418 g1416
def g1420 : Lower 48 215 162 := fire g1348 g1419 (by decide +kernel)
def g1421 : Lower 48 218 163 := oneQ 215 g1420 (by decide +kernel)
def g1422 : Deny 51 222 169 3 := finishQ 220 (by decide +kernel) g1421
def g1423 : Lower 49 219 165 := roof 49 (by decide +kernel)
def g1424 : Deny 51 222 169 2 := stepQ 220 (by decide +kernel) g1423 g1422
def g1425 : Deny 51 222 169 1 := stepQ 219 (by decide +kernel) g1406 g1424
def g1426 : Lower 51 222 170 := fire g1407 g1425 (by decide +kernel)
def g1427 : Strip 51 222 51 := Strip.last g1414 g1426
def g1428 : Strip 56 227 46 := jump 51 (by decide) g1427
def g1429 : Lower 56 225 179 := roof 55 (by decide +kernel)
def g1430 : Lower 55 224 177 := roof 55 (by decide +kernel)
def g1431 : Lower 55 225 178 := recurrence (by decide) g1430 g1411
def g1432 : Lower 56 226 180 := recurrence (by decide) g1429 g1431
def g1433 : Lower 53 223 173 := roof 53 (by decide +kernel)
def g1434 : Lower 52 222 171 := roof 52 (by decide +kernel)
def g1435 : Lower 52 223 172 := recurrence (by decide) g1434 g1426
def g1436 : Lower 53 224 174 := recurrence (by decide) g1433 g1435
def g1437 : Deny 56 228 180 3 := finishQ 226 (by decide +kernel) g1436
def g1438 : Deny 56 228 180 2 := stepQ 225 (by decide +kernel) g1411 g1437
def g1439 : Deny 56 228 180 1 := combo (by decide +kernel) (by decide +kernel) g1431 g1438
def g1440 : Lower 56 228 181 := fire g1432 g1439 (by decide +kernel)
def g1441 : Strip 56 228 46 := Strip.last g1428 g1440
def g1442 : Strip 102 274 0 := jump 56 (by decide) g1441
def g1443 : Strip 53 225 50 := bootstrap 53 (by decide +kernel)
def g1444 : Lower 50 222 168 := oneQ 219 g1406 (by decide +kernel)
def g1445 : Deny 53 226 174 3 := finishQ 224 (by decide +kernel) g1444
def g1446 : Deny 53 226 174 2 := stepQ 223 (by decide +kernel) g1426 g1445
def g1447 : Deny 53 226 174 1 := stepQ 223 (by decide +kernel) g1435 g1446
def g1448 : Lower 53 226 175 := fire g1436 g1447 (by decide +kernel)
def g1449 : Strip 53 226 50 := Strip.last g1443 g1448
def g1450 : Strip 58 231 45 := jump 53 (by decide) g1449
def g1451 : Lower 58 228 183 := roof 55 (by decide +kernel)
def g1452 : Lower 57 227 181 := roof 55 (by decide +kernel)
def g1453 : Lower 56 226 179 := roof 55 (by decide +kernel)
def g1454 : Lower 55 225 177 := roof 55 (by decide +kernel)
def g1455 : Lower 54 224 175 := roof 54 (by decide +kernel)
def g1456 : Lower 54 225 176 := recurrence (by decide) g1455 g1436
def g1457 : Lower 55 226 178 := recurrence (by decide) g1454 g1456
def g1458 : Lower 56 227 180 := recurrence (by decide) g1453 g1457
def g1459 : Lower 57 228 182 := recurrence (by decide) g1452 g1458
def g1460 : Lower 58 229 184 := recurrence (by decide) g1451 g1459
def g1461 : Lower 57 229 183 := recurrence (by decide) g1459 g1440
def g1462 : Lower 58 230 185 := recurrence (by decide) g1460 g1461
def g1463 : Lower 54 226 176 := roof 54 (by decide +kernel)
def g1464 : Lower 54 227 177 := recurrence (by decide) g1463 g1448
def g1465 : Deny 58 232 185 4 := finishQ 230 (by decide +kernel) g1464
def g1466 : Lower 55 227 178 := roof 55 (by decide +kernel)
def g1467 : Lower 55 228 179 := recurrence (by decide) g1466 g1464
def g1468 : Against 58 230 181 3 3 0 1 := endC 8 (by decide +kernel)
def g1469 : Against 58 232 181 3 2 1 2 := endC 10 (by decide +kernel)
def g1470 : Deny 58 232 185 3 := wideBoundary 230 true true true (by decide +kernel) g1467 (fun _ => g1465) (fun _ => disjointC g1468) (fun _ => g1469)
def g1471 : Deny 58 232 185 2 := stepQ 229 (by decide +kernel) g1440 g1470
def g1472 : Deny 58 232 185 1 := combo (by decide +kernel) (by decide +kernel) g1461 g1471
def g1473 : Lower 58 232 186 := fire g1462 g1472 (by decide +kernel)
def g1474 : Strip 58 232 45 := Strip.last g1450 g1473
def g1475 : Strip 103 277 0 := jump 58 (by decide) g1474
def g1476 : Strip 55 229 49 := bootstrap 55 (by decide +kernel)
def g1477 : Lower 52 225 172 := roof 52 (by decide +kernel)
def g1478 : Lower 51 225 171 := oneQ 222 g1426 (by decide +kernel)
def g1479 : Lower 52 226 173 := recurrence (by decide) g1477 g1478
def g1480 : Deny 55 230 179 3 := finishQ 228 (by decide +kernel) g1479
def g1481 : Deny 55 230 179 2 := stepQ 227 (by decide +kernel) g1448 g1480
def g1482 : Deny 55 230 179 1 := stepQ 227 (by decide +kernel) g1464 g1481
def g1483 : Lower 55 230 180 := fire g1467 g1482 (by decide +kernel)
def g1484 : Strip 55 230 49 := Strip.last g1476 g1483
def g1485 : Strip 104 279 0 := jump 55 (by decide) g1484
def g1486 : Strip 53 228 52 := bootstrap 53 (by decide +kernel)
def g1487 : Lower 53 229 176 := oneQ 226 g1448 (by decide +kernel)
def g1488 : Strip 53 229 52 := Strip.last g1486 g1487
def g1489 : Strip 57 233 48 := jump 53 (by decide) g1488
def g1490 : Lower 57 231 183 := roof 57 (by decide +kernel)
def g1491 : Lower 56 230 181 := roof 56 (by decide +kernel)
def g1492 : Lower 56 231 182 := recurrence (by decide) g1491 g1483
def g1493 : Lower 57 232 184 := recurrence (by decide) g1490 g1492
def g1494 : Lower 54 229 177 := roof 54 (by decide +kernel)
def g1495 : Lower 54 230 178 := recurrence (by decide) g1494 g1487
def g1496 : Deny 57 234 184 3 := finishQ 232 (by decide +kernel) g1495
def g1497 : Deny 57 234 184 2 := stepQ 231 (by decide +kernel) g1483 g1496
def g1498 : Deny 57 234 184 1 := combo (by decide +kernel) (by decide +kernel) g1492 g1497
def g1499 : Lower 57 234 185 := fire g1493 g1498 (by decide +kernel)
def g1500 : Strip 57 234 48 := Strip.last g1489 g1499
def g1501 : Strip 105 282 0 := jump 57 (by decide) g1500
def g1502 : Strip 54 231 52 := bootstrap 54 (by decide +kernel)
def g1503 : Lower 51 228 172 := oneQ 225 g1478 (by decide +kernel)
def g1504 : Deny 54 232 178 3 := finishQ 230 (by decide +kernel) g1503
def g1505 : Lower 52 228 173 := roof 52 (by decide +kernel)
def g1506 : Lower 52 229 174 := recurrence (by decide) g1505 g1503
def g1507 : Deny 54 232 178 2 := stepQ 230 (by decide +kernel) g1506 g1504
def g1508 : Deny 54 232 178 1 := stepQ 229 (by decide +kernel) g1487 g1507
def g1509 : Lower 54 232 179 := fire g1495 g1508 (by decide +kernel)
def g1510 : Strip 54 232 52 := Strip.last g1502 g1509
def g1511 : Strip 59 237 47 := jump 54 (by decide) g1510
def g1512 : Lower 59 234 187 := roof 57 (by decide +kernel)
def g1513 : Lower 58 233 185 := roof 57 (by decide +kernel)
def g1514 : Lower 57 232 183 := roof 57 (by decide +kernel)
def g1515 : Lower 56 231 181 := roof 56 (by decide +kernel)
def g1516 : Lower 55 230 179 := roof 55 (by decide +kernel)
def g1517 : Lower 55 231 180 := recurrence (by decide) g1516 g1495
def g1518 : Lower 56 232 182 := recurrence (by decide) g1515 g1517
def g1519 : Lower 57 233 184 := recurrence (by decide) g1514 g1518
def g1520 : Lower 58 234 186 := recurrence (by decide) g1513 g1519
def g1521 : Lower 59 235 188 := recurrence (by decide) g1512 g1520
def g1522 : Lower 58 235 187 := recurrence (by decide) g1520 g1499
def g1523 : Lower 59 236 189 := recurrence (by decide) g1521 g1522
def g1524 : Lower 55 232 180 := roof 55 (by decide +kernel)
def g1525 : Lower 55 233 181 := recurrence (by decide) g1524 g1509
def g1526 : Deny 59 238 189 4 := finishQ 236 (by decide +kernel) g1525
def g1527 : Lower 56 233 182 := roof 56 (by decide +kernel)
def g1528 : Lower 56 234 183 := recurrence (by decide) g1527 g1525
def g1529 : Against 59 238 185 3 2 1 2 := endC 11 (by decide +kernel)
def g1530 : Deny 59 238 189 3 := wideBoundary 236 true false true (by decide +kernel) g1528 (fun _ => g1526) (by intro; contradiction) (fun _ => g1529)
def g1531 : Deny 59 238 189 2 := stepQ 235 (by decide +kernel) g1499 g1530
def g1532 : Deny 59 238 189 1 := combo (by decide +kernel) (by decide +kernel) g1522 g1531
def g1533 : Lower 59 238 190 := fire g1523 g1532 (by decide +kernel)
def g1534 : Strip 59 238 47 := Strip.last g1511 g1533
def g1535 : Strip 106 285 0 := jump 59 (by decide) g1534
def g1536 : Strip 56 235 51 := bootstrap 56 (by decide +kernel)
def g1537 : Lower 53 231 176 := roof 53 (by decide +kernel)
def g1538 : Lower 50 228 170 := roof 50 (by decide +kernel)
def g1539 : Deny 52 231 174 2 := finishQ 229 (by decide +kernel) g1538
def g1540 : Deny 52 231 174 1 := stepQ 228 (by decide +kernel) g1503 g1539
def g1541 : Lower 52 231 175 := fire g1506 g1540 (by decide +kernel)
def g1542 : Lower 53 232 177 := recurrence (by decide) g1537 g1541
def g1543 : Deny 56 236 183 3 := finishQ 234 (by decide +kernel) g1542
def g1544 : Deny 56 236 183 2 := stepQ 233 (by decide +kernel) g1509 g1543
def g1545 : Deny 56 236 183 1 := stepQ 233 (by decide +kernel) g1525 g1544
def g1546 : Lower 56 236 184 := fire g1528 g1545 (by decide +kernel)
def g1547 : Strip 56 236 51 := Strip.last g1536 g1546
def g1548 : Strip 107 287 0 := jump 56 (by decide) g1547
def g1549 : Strip 58 239 50 := bootstrap 58 (by decide +kernel)
def g1550 : Lower 58 237 187 := roof 58 (by decide +kernel)
def g1551 : Lower 57 236 185 := roof 57 (by decide +kernel)
def g1552 : Lower 57 237 186 := recurrence (by decide) g1551 g1546
def g1553 : Lower 58 238 188 := recurrence (by decide) g1550 g1552
def g1554 : Lower 55 235 181 := roof 55 (by decide +kernel)
def g1555 : Lower 54 235 180 := oneQ 232 g1509 (by decide +kernel)
def g1556 : Lower 55 236 182 := recurrence (by decide) g1554 g1555
def g1557 : Deny 58 240 188 3 := finishQ 238 (by decide +kernel) g1556
def g1558 : Deny 58 240 188 2 := stepQ 237 (by decide +kernel) g1546 g1557
def g1559 : Deny 58 240 188 1 := stepQ 237 (by decide +kernel) g1552 g1558
def g1560 : Lower 58 240 189 := fire g1553 g1559 (by decide +kernel)
def g1561 : Strip 58 240 50 := Strip.last g1549 g1560
def g1562 : Strip 108 290 0 := jump 58 (by decide) g1561
def g1563 : Strip 56 238 53 := bootstrap 56 (by decide +kernel)
def g1564 : Lower 56 239 185 := oneQ 236 g1546 (by decide +kernel)
def g1565 : Strip 56 239 53 := Strip.last g1563 g1564
def g1566 : Strip 60 243 49 := jump 56 (by decide) g1565
def g1567 : Lower 60 241 192 := roof 59 (by decide +kernel)
def g1568 : Lower 59 240 190 := roof 59 (by decide +kernel)
def g1569 : Lower 59 241 191 := recurrence (by decide) g1568 g1560
def g1570 : Lower 60 242 193 := recurrence (by decide) g1567 g1569
def g1571 : Deny 60 244 193 4 := finishQ 242 (by decide +kernel) g1564
def g1572 : Lower 57 239 186 := roof 57 (by decide +kernel)
def g1573 : Lower 57 240 187 := recurrence (by decide) g1572 g1564
def g1574 : Deny 60 244 193 3 := stepQ 242 (by decide +kernel) g1573 g1571
def g1575 : Deny 60 244 193 2 := stepQ 241 (by decide +kernel) g1560 g1574
def g1576 : Deny 60 244 193 1 := combo (by decide +kernel) (by decide +kernel) g1569 g1575
def g1577 : Lower 60 244 194 := fire g1570 g1576 (by decide +kernel)
def g1578 : Strip 60 244 49 := Strip.last g1566 g1577
def g1579 : Strip 109 293 0 := jump 60 (by decide) g1578
def g1580 : Strip 58 242 52 := bootstrap 58 (by decide +kernel)
def g1581 : Lower 58 243 190 := oneQ 240 g1560 (by decide +kernel)
def g1582 : Strip 58 243 52 := Strip.last g1580 g1581
def g1583 : Strip 110 295 0 := jump 58 (by decide) g1582
def g1584 : Strip 60 246 51 := bootstrap 60 (by decide +kernel)
def g1585 : Lower 59 243 191 := roof 59 (by decide +kernel)
def g1586 : Lower 59 244 192 := recurrence (by decide) g1585 g1581
def g1587 : Lower 60 247 195 := twoQ 244 244 244 g1577 (.inr g1586) (.inl rfl) (by decide +kernel)
def g1588 : Strip 60 247 51 := Strip.last g1584 g1587
def g1589 : Strip 111 298 0 := jump 60 (by decide) g1588
def g1590 : Strip 57 244 55 := bootstrap 57 (by decide +kernel)
def g1591 : Lower 57 242 187 := roof 57 (by decide +kernel)
def g1592 : Lower 56 241 185 := roof 56 (by decide +kernel)
def g1593 : Lower 55 238 182 := roof 55 (by decide +kernel)
def g1594 : Lower 54 238 181 := oneQ 235 g1555 (by decide +kernel)
def g1595 : Lower 55 239 183 := recurrence (by decide) g1593 g1594
def g1596 : Lower 53 238 179 := roof 53 (by decide +kernel)
def g1597 : Deny 55 241 183 2 := finishQ 239 (by decide +kernel) g1596
def g1598 : Deny 55 241 183 1 := stepQ 238 (by decide +kernel) g1594 g1597
def g1599 : Lower 55 241 184 := fire g1595 g1598 (by decide +kernel)
def g1600 : Lower 56 242 186 := recurrence (by decide) g1592 g1599
def g1601 : Lower 57 243 188 := recurrence (by decide) g1591 g1600
def g1602 : Deny 57 245 188 2 := finishQ 242 (by decide +kernel) g1599
def g1603 : Deny 57 245 188 1 := stepQ 242 (by decide +kernel) g1600 g1602
def g1604 : Lower 57 245 189 := fire g1601 g1603 (by decide +kernel)
def g1605 : Strip 57 245 55 := Strip.last g1590 g1604
def g1606 : Strip 62 250 50 := jump 57 (by decide) g1605
def g1607 : Lower 62 248 198 := roof 61 (by decide +kernel)
def g1608 : Lower 61 247 196 := roof 61 (by decide +kernel)
def g1609 : Lower 61 248 197 := recurrence (by decide) g1608 g1587
def g1610 : Lower 62 249 199 := recurrence (by decide) g1607 g1609
def g1611 : Lower 59 246 192 := roof 59 (by decide +kernel)
def g1612 : Lower 58 245 190 := roof 58 (by decide +kernel)
def g1613 : Lower 58 246 191 := recurrence (by decide) g1612 g1604
def g1614 : Lower 59 247 193 := recurrence (by decide) g1611 g1613
def g1615 : Deny 62 251 199 3 := finishQ 249 (by decide +kernel) g1614
def g1616 : Deny 62 251 199 2 := stepQ 248 (by decide +kernel) g1587 g1615
def g1617 : Deny 62 251 199 1 := combo (by decide +kernel) (by decide +kernel) g1609 g1616
def g1618 : Lower 62 251 200 := fire g1610 g1617 (by decide +kernel)
def g1619 : Strip 62 251 50 := Strip.last g1606 g1618
def g1620 : Strip 112 301 0 := jump 62 (by decide) g1619
def g1621 : Strip 59 248 54 := bootstrap 59 (by decide +kernel)
def g1622 : Deny 59 249 193 2 := finishQ 246 (by decide +kernel) g1604
def g1623 : Deny 59 249 193 1 := stepQ 246 (by decide +kernel) g1613 g1622
def g1624 : Lower 59 249 194 := fire g1614 g1623 (by decide +kernel)
def g1625 : Strip 59 249 54 := Strip.last g1621 g1624
def g1626 : Strip 113 303 0 := jump 59 (by decide) g1625
def g1627 : Strip 61 252 53 := bootstrap 61 (by decide +kernel)
def g1628 : Lower 61 250 197 := roof 61 (by decide +kernel)
def g1629 : Lower 60 249 195 := roof 60 (by decide +kernel)
def g1630 : Lower 60 250 196 := recurrence (by decide) g1629 g1624
def g1631 : Lower 61 251 198 := recurrence (by decide) g1628 g1630
def g1632 : Deny 61 253 198 2 := finishQ 250 (by decide +kernel) g1624
def g1633 : Deny 61 253 198 1 := stepQ 250 (by decide +kernel) g1630 g1632
def g1634 : Lower 61 253 199 := fire g1631 g1633 (by decide +kernel)
def g1635 : Strip 61 253 53 := Strip.last g1627 g1634
def g1636 : Strip 114 306 0 := jump 61 (by decide) g1635
def g1637 : Strip 58 250 57 := bootstrap 58 (by decide +kernel)
def g1638 : Lower 58 248 191 := roof 58 (by decide +kernel)
def g1639 : Lower 57 247 189 := roof 57 (by decide +kernel)
def g1640 : Lower 56 244 186 := roof 56 (by decide +kernel)
def g1641 : Lower 55 244 185 := oneQ 241 g1599 (by decide +kernel)
def g1642 : Lower 56 245 187 := recurrence (by decide) g1640 g1641
def g1643 : Lower 53 241 180 := roof 53 (by decide +kernel)
def g1644 : Lower 51 240 176 := roof 51 (by decide +kernel)
def g1645 : Deny 53 243 180 2 := finishQ 241 (by decide +kernel) g1644
def g1646 : Lower 52 234 176 := oneQ 231 g1541 (by decide +kernel)
def g1647 : Lower 52 237 177 := oneQ 234 g1646 (by decide +kernel)
def g1648 : Lower 52 240 178 := oneQ 237 g1647 (by decide +kernel)
def g1649 : Deny 53 243 180 1 := stepQ 240 (by decide +kernel) g1648 g1645
def g1650 : Lower 53 243 181 := fire g1643 g1649 (by decide +kernel)
def g1651 : Deny 56 247 187 3 := finishQ 245 (by decide +kernel) g1650
def g1652 : Lower 54 244 183 := roof 54 (by decide +kernel)
def g1653 : Deny 56 247 187 2 := stepQ 245 (by decide +kernel) g1652 g1651
def g1654 : Deny 56 247 187 1 := stepQ 244 (by decide +kernel) g1641 g1653
def g1655 : Lower 56 247 188 := fire g1642 g1654 (by decide +kernel)
def g1656 : Lower 57 248 190 := recurrence (by decide) g1639 g1655
def g1657 : Lower 58 249 192 := recurrence (by decide) g1638 g1656
def g1658 : Deny 58 251 192 2 := finishQ 248 (by decide +kernel) g1655
def g1659 : Deny 58 251 192 1 := stepQ 248 (by decide +kernel) g1656 g1658
def g1660 : Lower 58 251 193 := fire g1657 g1659 (by decide +kernel)
def g1661 : Strip 58 251 57 := Strip.last g1637 g1660
def g1662 : Strip 63 256 52 := jump 58 (by decide) g1661
def g1663 : Lower 63 254 202 := roof 62 (by decide +kernel)
def g1664 : Lower 62 253 200 := roof 62 (by decide +kernel)
def g1665 : Lower 62 254 201 := recurrence (by decide) g1664 g1634
def g1666 : Lower 63 255 203 := recurrence (by decide) g1663 g1665
def g1667 : Lower 60 252 196 := roof 60 (by decide +kernel)
def g1668 : Lower 59 251 194 := roof 59 (by decide +kernel)
def g1669 : Lower 59 252 195 := recurrence (by decide) g1668 g1660
def g1670 : Lower 60 253 197 := recurrence (by decide) g1667 g1669
def g1671 : Deny 63 257 203 3 := finishQ 255 (by decide +kernel) g1670
def g1672 : Deny 63 257 203 2 := stepQ 254 (by decide +kernel) g1634 g1671
def g1673 : Deny 63 257 203 1 := stepQ 254 (by decide +kernel) g1665 g1672
def g1674 : Lower 63 257 204 := fire g1666 g1673 (by decide +kernel)
def g1675 : Strip 63 257 52 := Strip.last g1662 g1674
def g1676 : Strip 115 309 0 := jump 63 (by decide) g1675
def g1677 : Strip 60 254 56 := bootstrap 60 (by decide +kernel)
def g1678 : Deny 60 255 197 2 := finishQ 252 (by decide +kernel) g1660
def g1679 : Deny 60 255 197 1 := stepQ 252 (by decide +kernel) g1669 g1678
def g1680 : Lower 60 255 198 := fire g1670 g1679 (by decide +kernel)
def g1681 : Strip 60 255 56 := Strip.last g1677 g1680
def g1682 : Strip 65 260 51 := jump 60 (by decide) g1681
def g1683 : Lower 65 257 206 := roof 63 (by decide +kernel)
def g1684 : Lower 64 256 204 := roof 63 (by decide +kernel)
def g1685 : Lower 63 255 202 := roof 63 (by decide +kernel)
def g1686 : Lower 62 254 200 := roof 62 (by decide +kernel)
def g1687 : Lower 61 253 198 := roof 61 (by decide +kernel)
def g1688 : Lower 61 254 199 := recurrence (by decide) g1687 g1670
def g1689 : Lower 62 255 201 := recurrence (by decide) g1686 g1688
def g1690 : Lower 63 256 203 := recurrence (by decide) g1685 g1689
def g1691 : Lower 64 257 205 := recurrence (by decide) g1684 g1690
def g1692 : Lower 65 258 207 := recurrence (by decide) g1683 g1691
def g1693 : Lower 64 258 206 := recurrence (by decide) g1691 g1674
def g1694 : Lower 65 259 208 := recurrence (by decide) g1692 g1693
def g1695 : Lower 61 255 199 := roof 61 (by decide +kernel)
def g1696 : Lower 61 256 200 := recurrence (by decide) g1695 g1680
def g1697 : Deny 65 261 208 4 := finishQ 259 (by decide +kernel) g1696
def g1698 : Lower 62 256 201 := roof 62 (by decide +kernel)
def g1699 : Lower 62 257 202 := recurrence (by decide) g1698 g1696
def g1700 : Against 65 261 204 3 2 1 2 := endC 11 (by decide +kernel)
def g1701 : Deny 65 261 208 3 := wideBoundary 259 true false true (by decide +kernel) g1699 (fun _ => g1697) (by intro; contradiction) (fun _ => g1700)
def g1702 : Deny 65 261 208 2 := stepQ 258 (by decide +kernel) g1674 g1701
def g1703 : Deny 65 261 208 1 := combo (by decide +kernel) (by decide +kernel) g1693 g1702
def g1704 : Lower 65 261 209 := fire g1694 g1703 (by decide +kernel)
def g1705 : Strip 65 261 51 := Strip.last g1682 g1704
def g1706 : Strip 116 312 0 := jump 65 (by decide) g1705
def g1707 : Strip 62 258 55 := bootstrap 62 (by decide +kernel)
def g1708 : Deny 62 259 202 2 := finishQ 256 (by decide +kernel) g1680
def g1709 : Deny 62 259 202 1 := stepQ 256 (by decide +kernel) g1696 g1708
def g1710 : Lower 62 259 203 := fire g1699 g1709 (by decide +kernel)
def g1711 : Strip 62 259 55 := Strip.last g1707 g1710
def g1712 : Strip 117 314 0 := jump 62 (by decide) g1711
def g1713 : Strip 64 262 54 := bootstrap 64 (by decide +kernel)
def g1714 : Lower 64 260 206 := roof 64 (by decide +kernel)
def g1715 : Lower 63 259 204 := roof 63 (by decide +kernel)
def g1716 : Lower 63 260 205 := recurrence (by decide) g1715 g1710
def g1717 : Lower 64 261 207 := recurrence (by decide) g1714 g1716
def g1718 : Lower 61 258 200 := roof 61 (by decide +kernel)
def g1719 : Lower 60 257 198 := roof 60 (by decide +kernel)
def g1720 : Lower 59 254 195 := roof 59 (by decide +kernel)
def g1721 : Lower 58 254 194 := oneQ 251 g1660 (by decide +kernel)
def g1722 : Lower 59 255 196 := recurrence (by decide) g1720 g1721
def g1723 : Lower 57 254 192 := roof 57 (by decide +kernel)
def g1724 : Deny 59 257 196 2 := finishQ 255 (by decide +kernel) g1723
def g1725 : Deny 59 257 196 1 := stepQ 254 (by decide +kernel) g1721 g1724
def g1726 : Lower 59 257 197 := fire g1722 g1725 (by decide +kernel)
def g1727 : Lower 60 258 199 := recurrence (by decide) g1719 g1726
def g1728 : Lower 61 259 201 := recurrence (by decide) g1718 g1727
def g1729 : Deny 64 263 207 3 := finishQ 261 (by decide +kernel) g1728
def g1730 : Deny 64 263 207 2 := stepQ 260 (by decide +kernel) g1710 g1729
def g1731 : Deny 64 263 207 1 := stepQ 260 (by decide +kernel) g1716 g1730
def g1732 : Lower 64 263 208 := fire g1717 g1731 (by decide +kernel)
def g1733 : Strip 64 263 54 := Strip.last g1713 g1732
def g1734 : Strip 118 317 0 := jump 64 (by decide) g1733
def g1735 : Strip 61 260 58 := bootstrap 61 (by decide +kernel)
def g1736 : Deny 61 261 201 2 := finishQ 258 (by decide +kernel) g1726
def g1737 : Deny 61 261 201 1 := stepQ 258 (by decide +kernel) g1727 g1736
def g1738 : Lower 61 261 202 := fire g1728 g1737 (by decide +kernel)
def g1739 : Strip 61 261 58 := Strip.last g1735 g1738
def g1740 : Strip 66 266 53 := jump 61 (by decide) g1739
def g1741 : Lower 66 264 211 := roof 65 (by decide +kernel)
def g1742 : Lower 65 263 209 := roof 65 (by decide +kernel)
def g1743 : Lower 65 264 210 := recurrence (by decide) g1742 g1732
def g1744 : Lower 66 265 212 := recurrence (by decide) g1741 g1743
def g1745 : Lower 63 262 205 := roof 63 (by decide +kernel)
def g1746 : Lower 62 261 203 := roof 62 (by decide +kernel)
def g1747 : Lower 62 262 204 := recurrence (by decide) g1746 g1738
def g1748 : Lower 63 263 206 := recurrence (by decide) g1745 g1747
def g1749 : Deny 66 267 212 3 := finishQ 265 (by decide +kernel) g1748
def g1750 : Deny 66 267 212 2 := stepQ 264 (by decide +kernel) g1732 g1749
def g1751 : Deny 66 267 212 1 := combo (by decide +kernel) (by decide +kernel) g1743 g1750
def g1752 : Lower 66 267 213 := fire g1744 g1751 (by decide +kernel)
def g1753 : Strip 66 267 53 := Strip.last g1740 g1752
def g1754 : Strip 119 320 0 := jump 66 (by decide) g1753
def g1755 : Strip 63 264 57 := bootstrap 63 (by decide +kernel)
def g1756 : Deny 63 265 206 2 := finishQ 262 (by decide +kernel) g1738
def g1757 : Deny 63 265 206 1 := stepQ 262 (by decide +kernel) g1747 g1756
def g1758 : Lower 63 265 207 := fire g1748 g1757 (by decide +kernel)
def g1759 : Strip 63 265 57 := Strip.last g1755 g1758
def g1760 : Strip 120 322 0 := jump 63 (by decide) g1759
def g1761 : Strip 65 268 56 := bootstrap 65 (by decide +kernel)
def g1762 : Lower 65 266 210 := roof 65 (by decide +kernel)
def g1763 : Lower 64 265 208 := roof 64 (by decide +kernel)
def g1764 : Lower 64 266 209 := recurrence (by decide) g1763 g1758
def g1765 : Lower 65 267 211 := recurrence (by decide) g1762 g1764
def g1766 : Lower 62 264 204 := roof 62 (by decide +kernel)
def g1767 : Lower 61 263 202 := roof 61 (by decide +kernel)
def g1768 : Lower 60 260 199 := roof 60 (by decide +kernel)
def g1769 : Lower 59 260 198 := oneQ 257 g1726 (by decide +kernel)
def g1770 : Lower 60 261 200 := recurrence (by decide) g1768 g1769
def g1771 : Lower 55 253 188 := roof 55 (by decide +kernel)
def g1772 : Deny 57 256 192 2 := finishQ 254 (by decide +kernel) g1771
def g1773 : Lower 56 250 189 := oneQ 247 g1655 (by decide +kernel)
def g1774 : Lower 56 253 190 := oneQ 250 g1773 (by decide +kernel)
def g1775 : Deny 57 256 192 1 := stepQ 253 (by decide +kernel) g1774 g1772
def g1776 : Lower 57 256 193 := fire g1723 g1775 (by decide +kernel)
def g1777 : Lower 57 259 194 := oneQ 256 g1776 (by decide +kernel)
def g1778 : Deny 60 263 200 3 := finishQ 261 (by decide +kernel) g1777
def g1779 : Lower 58 260 196 := roof 58 (by decide +kernel)
def g1780 : Deny 60 263 200 2 := stepQ 261 (by decide +kernel) g1779 g1778
def g1781 : Deny 60 263 200 1 := stepQ 260 (by decide +kernel) g1769 g1780
def g1782 : Lower 60 263 201 := fire g1770 g1781 (by decide +kernel)
def g1783 : Lower 61 264 203 := recurrence (by decide) g1767 g1782
def g1784 : Lower 62 265 205 := recurrence (by decide) g1766 g1783
def g1785 : Deny 65 269 211 3 := finishQ 267 (by decide +kernel) g1784
def g1786 : Deny 65 269 211 2 := stepQ 266 (by decide +kernel) g1758 g1785
def g1787 : Deny 65 269 211 1 := stepQ 266 (by decide +kernel) g1764 g1786
def g1788 : Lower 65 269 212 := fire g1765 g1787 (by decide +kernel)
def g1789 : Strip 65 269 56 := Strip.last g1761 g1788
def g1790 : Strip 121 325 0 := jump 65 (by decide) g1789
def g1791 : Strip 62 266 60 := bootstrap 62 (by decide +kernel)
def g1792 : Deny 62 267 205 2 := finishQ 264 (by decide +kernel) g1782
def g1793 : Deny 62 267 205 1 := stepQ 264 (by decide +kernel) g1783 g1792
def g1794 : Lower 62 267 206 := fire g1784 g1793 (by decide +kernel)
def g1795 : Strip 62 267 60 := Strip.last g1791 g1794
def g1796 : Strip 67 272 55 := jump 62 (by decide) g1795
def g1797 : Lower 67 270 215 := roof 66 (by decide +kernel)
def g1798 : Lower 66 269 213 := roof 66 (by decide +kernel)
def g1799 : Lower 66 270 214 := recurrence (by decide) g1798 g1788
def g1800 : Lower 67 271 216 := recurrence (by decide) g1797 g1799
def g1801 : Lower 64 268 209 := roof 64 (by decide +kernel)
def g1802 : Lower 63 267 207 := roof 63 (by decide +kernel)
def g1803 : Lower 63 268 208 := recurrence (by decide) g1802 g1794
def g1804 : Lower 64 269 210 := recurrence (by decide) g1801 g1803
def g1805 : Deny 67 273 216 3 := finishQ 271 (by decide +kernel) g1804
def g1806 : Deny 67 273 216 2 := stepQ 270 (by decide +kernel) g1788 g1805
def g1807 : Deny 67 273 216 1 := combo (by decide +kernel) (by decide +kernel) g1799 g1806
def g1808 : Lower 67 273 217 := fire g1800 g1807 (by decide +kernel)
def g1809 : Strip 67 273 55 := Strip.last g1796 g1808
def g1810 : Strip 122 328 0 := jump 67 (by decide) g1809
def g1811 : Strip 64 270 59 := bootstrap 64 (by decide +kernel)
def g1812 : Deny 64 271 210 2 := finishQ 268 (by decide +kernel) g1794
def g1813 : Deny 64 271 210 1 := stepQ 268 (by decide +kernel) g1803 g1812
def g1814 : Lower 64 271 211 := fire g1804 g1813 (by decide +kernel)
def g1815 : Strip 64 271 59 := Strip.last g1811 g1814
def g1816 : Strip 123 330 0 := jump 64 (by decide) g1815
def g1817 : Strip 66 274 58 := bootstrap 66 (by decide +kernel)
def g1818 : Lower 66 272 214 := roof 66 (by decide +kernel)
def g1819 : Lower 65 271 212 := roof 65 (by decide +kernel)
def g1820 : Lower 65 272 213 := recurrence (by decide) g1819 g1814
def g1821 : Lower 66 273 215 := recurrence (by decide) g1818 g1820
def g1822 : Lower 63 270 208 := roof 63 (by decide +kernel)
def g1823 : Lower 62 270 207 := oneQ 267 g1794 (by decide +kernel)
def g1824 : Lower 63 271 209 := recurrence (by decide) g1822 g1823
def g1825 : Deny 66 275 215 3 := finishQ 273 (by decide +kernel) g1824
def g1826 : Deny 66 275 215 2 := stepQ 272 (by decide +kernel) g1814 g1825
def g1827 : Deny 66 275 215 1 := stepQ 272 (by decide +kernel) g1820 g1826
def g1828 : Lower 66 275 216 := fire g1821 g1827 (by decide +kernel)
def g1829 : Strip 66 275 58 := Strip.last g1817 g1828
def g1830 : Strip 124 333 0 := jump 66 (by decide) g1829
def g1831 : Strip 63 272 62 := bootstrap 63 (by decide +kernel)
def g1832 : Lower 60 266 202 := oneQ 263 g1782 (by decide +kernel)
def g1833 : Lower 60 269 203 := oneQ 266 g1832 (by decide +kernel)
def g1834 : Deny 63 273 209 3 := finishQ 271 (by decide +kernel) g1833
def g1835 : Lower 61 270 205 := roof 61 (by decide +kernel)
def g1836 : Deny 63 273 209 2 := stepQ 271 (by decide +kernel) g1835 g1834
def g1837 : Deny 63 273 209 1 := stepQ 270 (by decide +kernel) g1823 g1836
def g1838 : Lower 63 273 210 := fire g1824 g1837 (by decide +kernel)
def g1839 : Strip 63 273 62 := Strip.last g1831 g1838
def g1840 : Strip 68 278 57 := jump 63 (by decide) g1839
def g1841 : Lower 68 276 219 := roof 68 (by decide +kernel)
def g1842 : Lower 67 275 217 := roof 67 (by decide +kernel)
def g1843 : Lower 67 276 218 := recurrence (by decide) g1842 g1828
def g1844 : Lower 68 277 220 := recurrence (by decide) g1841 g1843
def g1845 : Lower 65 274 213 := roof 65 (by decide +kernel)
def g1846 : Lower 64 273 211 := roof 64 (by decide +kernel)
def g1847 : Lower 64 274 212 := recurrence (by decide) g1846 g1838
def g1848 : Lower 65 275 214 := recurrence (by decide) g1845 g1847
def g1849 : Deny 68 279 220 3 := finishQ 277 (by decide +kernel) g1848
def g1850 : Deny 68 279 220 2 := stepQ 276 (by decide +kernel) g1828 g1849
def g1851 : Deny 68 279 220 1 := combo (by decide +kernel) (by decide +kernel) g1843 g1850
def g1852 : Lower 68 279 221 := fire g1844 g1851 (by decide +kernel)
def g1853 : Strip 68 279 57 := Strip.last g1840 g1852
def g1854 : Strip 125 336 0 := jump 68 (by decide) g1853
def g1855 : Strip 65 276 61 := bootstrap 65 (by decide +kernel)
def g1856 : Lower 62 272 207 := roof 62 (by decide +kernel)
def g1857 : Lower 59 269 201 := roof 59 (by decide +kernel)
def g1858 : Deny 61 272 205 2 := finishQ 270 (by decide +kernel) g1857
def g1859 : Deny 61 272 205 1 := stepQ 269 (by decide +kernel) g1833 g1858
def g1860 : Lower 61 272 206 := fire g1835 g1859 (by decide +kernel)
def g1861 : Lower 62 273 208 := recurrence (by decide) g1856 g1860
def g1862 : Deny 65 277 214 3 := finishQ 275 (by decide +kernel) g1861
def g1863 : Deny 65 277 214 2 := stepQ 274 (by decide +kernel) g1838 g1862
def g1864 : Deny 65 277 214 1 := stepQ 274 (by decide +kernel) g1847 g1863
def g1865 : Lower 65 277 215 := fire g1848 g1864 (by decide +kernel)
def g1866 : Strip 65 277 61 := Strip.last g1855 g1865
def g1867 : Strip 126 338 0 := jump 65 (by decide) g1866
def g1868 : Strip 67 280 60 := bootstrap 67 (by decide +kernel)
def g1869 : Lower 67 278 218 := roof 67 (by decide +kernel)
def g1870 : Lower 66 277 216 := roof 66 (by decide +kernel)
def g1871 : Lower 66 278 217 := recurrence (by decide) g1870 g1865
def g1872 : Lower 67 279 219 := recurrence (by decide) g1869 g1871
def g1873 : Lower 64 276 212 := roof 64 (by decide +kernel)
def g1874 : Lower 63 276 211 := oneQ 273 g1838 (by decide +kernel)
def g1875 : Lower 64 277 213 := recurrence (by decide) g1873 g1874
def g1876 : Deny 67 281 219 3 := finishQ 279 (by decide +kernel) g1875
def g1877 : Deny 67 281 219 2 := stepQ 278 (by decide +kernel) g1865 g1876
def g1878 : Deny 67 281 219 1 := stepQ 278 (by decide +kernel) g1871 g1877
def g1879 : Lower 67 281 220 := fire g1872 g1878 (by decide +kernel)
def g1880 : Strip 67 281 60 := Strip.last g1868 g1879
def g1881 : Strip 127 341 0 := jump 67 (by decide) g1880
def g1882 : Strip 64 278 64 := bootstrap 64 (by decide +kernel)
def g1883 : Lower 61 275 207 := oneQ 272 g1860 (by decide +kernel)
def g1884 : Deny 64 279 213 3 := finishQ 277 (by decide +kernel) g1883
def g1885 : Lower 62 275 208 := roof 62 (by decide +kernel)
def g1886 : Lower 62 276 209 := recurrence (by decide) g1885 g1883
def g1887 : Deny 64 279 213 2 := stepQ 277 (by decide +kernel) g1886 g1884
def g1888 : Deny 64 279 213 1 := stepQ 276 (by decide +kernel) g1874 g1887
def g1889 : Lower 64 279 214 := fire g1875 g1888 (by decide +kernel)
def g1890 : Strip 64 279 64 := Strip.last g1882 g1889
def g1891 : Strip 69 284 59 := jump 64 (by decide) g1890
def g1892 : Lower 69 282 223 := roof 69 (by decide +kernel)
def g1893 : Lower 68 281 221 := roof 68 (by decide +kernel)
def g1894 : Lower 68 282 222 := recurrence (by decide) g1893 g1879
def g1895 : Lower 69 283 224 := recurrence (by decide) g1892 g1894
def g1896 : Lower 66 280 217 := roof 66 (by decide +kernel)
def g1897 : Lower 65 279 215 := roof 65 (by decide +kernel)
def g1898 : Lower 65 280 216 := recurrence (by decide) g1897 g1889
def g1899 : Lower 66 281 218 := recurrence (by decide) g1896 g1898
def g1900 : Deny 69 285 224 3 := finishQ 283 (by decide +kernel) g1899
def g1901 : Deny 69 285 224 2 := stepQ 282 (by decide +kernel) g1879 g1900
def g1902 : Deny 69 285 224 1 := combo (by decide +kernel) (by decide +kernel) g1894 g1901
def g1903 : Lower 69 285 225 := fire g1895 g1902 (by decide +kernel)
def g1904 : Strip 69 285 59 := Strip.last g1891 g1903
def g1905 : Strip 128 344 0 := jump 69 (by decide) g1904
def g1906 : Strip 66 282 63 := bootstrap 66 (by decide +kernel)
def g1907 : Lower 63 279 212 := oneQ 276 g1874 (by decide +kernel)
def g1908 : Deny 66 283 218 3 := finishQ 281 (by decide +kernel) g1907
def g1909 : Deny 66 283 218 2 := stepQ 280 (by decide +kernel) g1889 g1908
def g1910 : Deny 66 283 218 1 := stepQ 280 (by decide +kernel) g1898 g1909
def g1911 : Lower 66 283 219 := fire g1899 g1910 (by decide +kernel)
def g1912 : Strip 66 283 63 := Strip.last g1906 g1911
def g1913 : Strip 71 288 58 := jump 66 (by decide) g1912
def g1914 : Lower 71 286 228 := roof 70 (by decide +kernel)
def g1915 : Lower 70 285 226 := roof 70 (by decide +kernel)
def g1916 : Lower 70 286 227 := recurrence (by decide) g1915 g1903
def g1917 : Lower 71 287 229 := recurrence (by decide) g1914 g1916
def g1918 : Lower 67 283 220 := roof 67 (by decide +kernel)
def g1919 : Lower 67 284 221 := recurrence (by decide) g1918 g1911
def g1920 : Deny 71 289 229 4 := finishQ 287 (by decide +kernel) g1919
def g1921 : Lower 68 284 222 := roof 68 (by decide +kernel)
def g1922 : Lower 68 285 223 := recurrence (by decide) g1921 g1919
def g1923 : Against 71 289 225 3 2 1 2 := endC 11 (by decide +kernel)
def g1924 : Deny 71 289 229 3 := wideBoundary 287 true false true (by decide +kernel) g1922 (fun _ => g1920) (by intro; contradiction) (fun _ => g1923)
def g1925 : Deny 71 289 229 2 := stepQ 286 (by decide +kernel) g1903 g1924
def g1926 : Deny 71 289 229 1 := combo (by decide +kernel) (by decide +kernel) g1916 g1925
def g1927 : Lower 71 289 230 := fire g1917 g1926 (by decide +kernel)
def g1928 : Strip 71 289 58 := Strip.last g1913 g1927
def g1929 : Strip 129 347 0 := jump 71 (by decide) g1928
def g1930 : Strip 68 286 62 := bootstrap 68 (by decide +kernel)
def g1931 : Lower 65 282 216 := roof 65 (by decide +kernel)
def g1932 : Lower 64 282 215 := oneQ 279 g1889 (by decide +kernel)
def g1933 : Lower 65 283 217 := recurrence (by decide) g1931 g1932
def g1934 : Deny 68 287 223 3 := finishQ 285 (by decide +kernel) g1933
def g1935 : Deny 68 287 223 2 := stepQ 284 (by decide +kernel) g1911 g1934
def g1936 : Deny 68 287 223 1 := stepQ 284 (by decide +kernel) g1919 g1935
def g1937 : Lower 68 287 224 := fire g1922 g1936 (by decide +kernel)
def g1938 : Strip 68 287 62 := Strip.last g1930 g1937
def g1939 : Strip 130 349 0 := jump 68 (by decide) g1938
def g1940 : Strip 70 290 61 := bootstrap 70 (by decide +kernel)
def g1941 : Lower 70 288 227 := roof 70 (by decide +kernel)
def g1942 : Lower 69 287 225 := roof 69 (by decide +kernel)
def g1943 : Lower 69 288 226 := recurrence (by decide) g1942 g1937
def g1944 : Lower 70 289 228 := recurrence (by decide) g1941 g1943
def g1945 : Lower 67 286 221 := roof 67 (by decide +kernel)
def g1946 : Lower 66 286 220 := oneQ 283 g1911 (by decide +kernel)
def g1947 : Lower 67 287 222 := recurrence (by decide) g1945 g1946
def g1948 : Deny 70 291 228 3 := finishQ 289 (by decide +kernel) g1947
def g1949 : Deny 70 291 228 2 := stepQ 288 (by decide +kernel) g1937 g1948
def g1950 : Deny 70 291 228 1 := stepQ 288 (by decide +kernel) g1943 g1949
def g1951 : Lower 70 291 229 := fire g1944 g1950 (by decide +kernel)
def g1952 : Strip 70 291 61 := Strip.last g1940 g1951
def g1953 : Strip 131 352 0 := jump 70 (by decide) g1952
def g1954 : Strip 68 289 64 := bootstrap 68 (by decide +kernel)
def g1955 : Lower 68 290 225 := oneQ 287 g1937 (by decide +kernel)
def g1956 : Strip 68 290 64 := Strip.last g1954 g1955
def g1957 : Strip 72 294 60 := jump 68 (by decide) g1956
def g1958 : Lower 72 292 232 := roof 72 (by decide +kernel)
def g1959 : Lower 71 291 230 := roof 71 (by decide +kernel)
def g1960 : Lower 71 292 231 := recurrence (by decide) g1959 g1951
def g1961 : Lower 72 293 233 := recurrence (by decide) g1958 g1960
def g1962 : Lower 69 290 226 := roof 69 (by decide +kernel)
def g1963 : Lower 69 291 227 := recurrence (by decide) g1962 g1955
def g1964 : Deny 72 295 233 3 := finishQ 293 (by decide +kernel) g1963
def g1965 : Deny 72 295 233 2 := stepQ 292 (by decide +kernel) g1951 g1964
def g1966 : Deny 72 295 233 1 := combo (by decide +kernel) (by decide +kernel) g1960 g1965
def g1967 : Lower 72 295 234 := fire g1961 g1966 (by decide +kernel)
def g1968 : Strip 72 295 60 := Strip.last g1957 g1967
def g1969 : Strip 132 355 0 := jump 72 (by decide) g1968
def g1970 : Strip 70 293 63 := bootstrap 70 (by decide +kernel)
def g1971 : Lower 70 294 230 := oneQ 291 g1951 (by decide +kernel)
def g1972 : Strip 70 294 63 := Strip.last g1970 g1971
def g1973 : Strip 133 357 0 := jump 70 (by decide) g1972
def g1974 : Strip 72 297 62 := bootstrap 72 (by decide +kernel)
def g1975 : Lower 71 294 231 := roof 71 (by decide +kernel)
def g1976 : Lower 71 295 232 := recurrence (by decide) g1975 g1971
def g1977 : Lower 72 298 235 := twoQ 295 295 295 g1967 (.inr g1976) (.inl rfl) (by decide +kernel)
def g1978 : Strip 72 298 62 := Strip.last g1974 g1977
def g1979 : Strip 134 360 0 := jump 72 (by decide) g1978
def g1980 : Strip 69 295 66 := bootstrap 69 (by decide +kernel)
def g1981 : Lower 69 293 227 := roof 69 (by decide +kernel)
def g1982 : Lower 68 292 225 := roof 68 (by decide +kernel)
def g1983 : Lower 67 289 222 := roof 67 (by decide +kernel)
def g1984 : Lower 66 288 220 := roof 66 (by decide +kernel)
def g1985 : Lower 65 285 217 := roof 65 (by decide +kernel)
def g1986 : Lower 64 285 216 := oneQ 282 g1932 (by decide +kernel)
def g1987 : Lower 65 286 218 := recurrence (by decide) g1985 g1986
def g1988 : Lower 63 285 214 := roof 63 (by decide +kernel)
def g1989 : Deny 65 288 218 2 := finishQ 286 (by decide +kernel) g1988
def g1990 : Deny 65 288 218 1 := stepQ 285 (by decide +kernel) g1986 g1989
def g1991 : Lower 65 288 219 := fire g1987 g1990 (by decide +kernel)
def g1992 : Lower 66 289 221 := recurrence (by decide) g1984 g1991
def g1993 : Lower 67 290 223 := recurrence (by decide) g1983 g1992
def g1994 : Deny 67 292 223 2 := finishQ 289 (by decide +kernel) g1991
def g1995 : Deny 67 292 223 1 := stepQ 289 (by decide +kernel) g1992 g1994
def g1996 : Lower 67 292 224 := fire g1993 g1995 (by decide +kernel)
def g1997 : Lower 68 293 226 := recurrence (by decide) g1982 g1996
def g1998 : Lower 69 294 228 := recurrence (by decide) g1981 g1997
def g1999 : Deny 69 296 228 2 := finishQ 293 (by decide +kernel) g1996
def g2000 : Deny 69 296 228 1 := stepQ 293 (by decide +kernel) g1997 g1999
def g2001 : Lower 69 296 229 := fire g1998 g2000 (by decide +kernel)
def g2002 : Strip 69 296 66 := Strip.last g1980 g2001
def g2003 : Strip 74 301 61 := jump 69 (by decide) g2002
def g2004 : Lower 74 299 238 := roof 74 (by decide +kernel)
def g2005 : Lower 73 298 236 := roof 73 (by decide +kernel)
def g2006 : Lower 73 299 237 := recurrence (by decide) g2005 g1977
def g2007 : Lower 74 300 239 := recurrence (by decide) g2004 g2006
def g2008 : Lower 71 297 232 := roof 71 (by decide +kernel)
def g2009 : Lower 70 296 230 := roof 70 (by decide +kernel)
def g2010 : Lower 70 297 231 := recurrence (by decide) g2009 g2001
def g2011 : Lower 71 298 233 := recurrence (by decide) g2008 g2010
def g2012 : Deny 74 302 239 3 := finishQ 300 (by decide +kernel) g2011
def g2013 : Deny 74 302 239 2 := stepQ 299 (by decide +kernel) g1977 g2012
def g2014 : Deny 74 302 239 1 := combo (by decide +kernel) (by decide +kernel) g2006 g2013
def g2015 : Lower 74 302 240 := fire g2007 g2014 (by decide +kernel)
def g2016 : Strip 74 302 61 := Strip.last g2003 g2015
def g2017 : Strip 135 363 0 := jump 74 (by decide) g2016
def g2018 : Strip 71 299 65 := bootstrap 71 (by decide +kernel)
def g2019 : Deny 71 300 233 2 := finishQ 297 (by decide +kernel) g2001
def g2020 : Deny 71 300 233 1 := stepQ 297 (by decide +kernel) g2010 g2019
def g2021 : Lower 71 300 234 := fire g2011 g2020 (by decide +kernel)
def g2022 : Strip 71 300 65 := Strip.last g2018 g2021
def g2023 : Strip 136 365 0 := jump 71 (by decide) g2022
def g2024 : Strip 73 303 64 := bootstrap 73 (by decide +kernel)
def g2025 : Lower 73 301 237 := roof 73 (by decide +kernel)
def g2026 : Lower 72 300 235 := roof 72 (by decide +kernel)
def g2027 : Lower 72 301 236 := recurrence (by decide) g2026 g2021
def g2028 : Lower 73 302 238 := recurrence (by decide) g2025 g2027
def g2029 : Deny 73 304 238 2 := finishQ 301 (by decide +kernel) g2021
def g2030 : Deny 73 304 238 1 := stepQ 301 (by decide +kernel) g2027 g2029
def g2031 : Lower 73 304 239 := fire g2028 g2030 (by decide +kernel)
def g2032 : Strip 73 304 64 := Strip.last g2024 g2031
def g2033 : Strip 137 368 0 := jump 73 (by decide) g2032
def g2034 : Strip 75 307 63 := bootstrap 75 (by decide +kernel)
def g2035 : Lower 75 305 242 := roof 75 (by decide +kernel)
def g2036 : Lower 74 304 240 := roof 74 (by decide +kernel)
def g2037 : Lower 74 305 241 := recurrence (by decide) g2036 g2031
def g2038 : Lower 75 306 243 := recurrence (by decide) g2035 g2037
def g2039 : Lower 72 303 236 := roof 72 (by decide +kernel)
def g2040 : Lower 71 302 234 := roof 71 (by decide +kernel)
def g2041 : Lower 70 299 231 := roof 70 (by decide +kernel)
def g2042 : Lower 69 298 229 := roof 69 (by decide +kernel)
def g2043 : Lower 68 295 226 := roof 68 (by decide +kernel)
def g2044 : Lower 67 295 225 := oneQ 292 g1996 (by decide +kernel)
def g2045 : Lower 68 296 227 := recurrence (by decide) g2043 g2044
def g2046 : Lower 66 295 223 := roof 66 (by decide +kernel)
def g2047 : Deny 68 298 227 2 := finishQ 296 (by decide +kernel) g2046
def g2048 : Deny 68 298 227 1 := stepQ 295 (by decide +kernel) g2044 g2047
def g2049 : Lower 68 298 228 := fire g2045 g2048 (by decide +kernel)
def g2050 : Lower 69 299 230 := recurrence (by decide) g2042 g2049
def g2051 : Lower 70 300 232 := recurrence (by decide) g2041 g2050
def g2052 : Deny 70 302 232 2 := finishQ 299 (by decide +kernel) g2049
def g2053 : Deny 70 302 232 1 := stepQ 299 (by decide +kernel) g2050 g2052
def g2054 : Lower 70 302 233 := fire g2051 g2053 (by decide +kernel)
def g2055 : Lower 71 303 235 := recurrence (by decide) g2040 g2054
def g2056 : Lower 72 304 237 := recurrence (by decide) g2039 g2055
def g2057 : Deny 75 308 243 3 := finishQ 306 (by decide +kernel) g2056
def g2058 : Deny 75 308 243 2 := stepQ 305 (by decide +kernel) g2031 g2057
def g2059 : Deny 75 308 243 1 := stepQ 305 (by decide +kernel) g2037 g2058
def g2060 : Lower 75 308 244 := fire g2038 g2059 (by decide +kernel)
def g2061 : Strip 75 308 63 := Strip.last g2034 g2060
def g2062 : Strip 138 371 0 := jump 75 (by decide) g2061
def g2063 : Strip 72 305 67 := bootstrap 72 (by decide +kernel)
def g2064 : Deny 72 306 237 2 := finishQ 303 (by decide +kernel) g2054
def g2065 : Deny 72 306 237 1 := stepQ 303 (by decide +kernel) g2055 g2064
def g2066 : Lower 72 306 238 := fire g2056 g2065 (by decide +kernel)
def g2067 : Strip 72 306 67 := Strip.last g2063 g2066
def g2068 : Strip 139 373 0 := jump 72 (by decide) g2067
def g2069 : Strip 74 309 66 := bootstrap 74 (by decide +kernel)
def g2070 : Lower 74 307 241 := roof 74 (by decide +kernel)
def g2071 : Lower 73 306 239 := roof 73 (by decide +kernel)
def g2072 : Lower 73 307 240 := recurrence (by decide) g2071 g2066
def g2073 : Lower 74 308 242 := recurrence (by decide) g2070 g2072
def g2074 : Deny 74 310 242 2 := finishQ 307 (by decide +kernel) g2066
def g2075 : Deny 74 310 242 1 := stepQ 307 (by decide +kernel) g2072 g2074
def g2076 : Lower 74 310 243 := fire g2073 g2075 (by decide +kernel)
def g2077 : Strip 74 310 66 := Strip.last g2069 g2076
def g2078 : Strip 140 376 0 := jump 74 (by decide) g2077
def g2079 : Strip 76 313 65 := bootstrap 76 (by decide +kernel)
def g2080 : Lower 76 311 246 := roof 76 (by decide +kernel)
def g2081 : Lower 75 310 244 := roof 75 (by decide +kernel)
def g2082 : Lower 75 311 245 := recurrence (by decide) g2081 g2076
def g2083 : Lower 76 312 247 := recurrence (by decide) g2080 g2082
def g2084 : Lower 73 309 240 := roof 73 (by decide +kernel)
def g2085 : Lower 72 308 238 := roof 72 (by decide +kernel)
def g2086 : Lower 71 305 235 := roof 71 (by decide +kernel)
def g2087 : Lower 70 304 233 := roof 70 (by decide +kernel)
def g2088 : Lower 69 301 230 := roof 69 (by decide +kernel)
def g2089 : Lower 68 301 229 := oneQ 298 g2049 (by decide +kernel)
def g2090 : Lower 69 302 231 := recurrence (by decide) g2088 g2089
def g2091 : Lower 67 301 227 := roof 67 (by decide +kernel)
def g2092 : Deny 69 304 231 2 := finishQ 302 (by decide +kernel) g2091
def g2093 : Deny 69 304 231 1 := stepQ 301 (by decide +kernel) g2089 g2092
def g2094 : Lower 69 304 232 := fire g2090 g2093 (by decide +kernel)
def g2095 : Lower 70 305 234 := recurrence (by decide) g2087 g2094
def g2096 : Lower 71 306 236 := recurrence (by decide) g2086 g2095
def g2097 : Deny 71 308 236 2 := finishQ 305 (by decide +kernel) g2094
def g2098 : Deny 71 308 236 1 := stepQ 305 (by decide +kernel) g2095 g2097
def g2099 : Lower 71 308 237 := fire g2096 g2098 (by decide +kernel)
def g2100 : Lower 72 309 239 := recurrence (by decide) g2085 g2099
def g2101 : Lower 73 310 241 := recurrence (by decide) g2084 g2100
def g2102 : Deny 76 314 247 3 := finishQ 312 (by decide +kernel) g2101
def g2103 : Deny 76 314 247 2 := stepQ 311 (by decide +kernel) g2076 g2102
def g2104 : Deny 76 314 247 1 := stepQ 311 (by decide +kernel) g2082 g2103
def g2105 : Lower 76 314 248 := fire g2083 g2104 (by decide +kernel)
def g2106 : Strip 76 314 65 := Strip.last g2079 g2105
def g2107 : Strip 141 379 0 := jump 76 (by decide) g2106
def g2108 : Strip 73 311 69 := bootstrap 73 (by decide +kernel)
def g2109 : Deny 73 312 241 2 := finishQ 309 (by decide +kernel) g2099
def g2110 : Deny 73 312 241 1 := stepQ 309 (by decide +kernel) g2100 g2109
def g2111 : Lower 73 312 242 := fire g2101 g2110 (by decide +kernel)
def g2112 : Strip 73 312 69 := Strip.last g2108 g2111
def g2113 : Strip 142 381 0 := jump 73 (by decide) g2112
def g2114 : Strip 75 315 68 := bootstrap 75 (by decide +kernel)
def g2115 : Lower 75 313 245 := roof 75 (by decide +kernel)
def g2116 : Lower 74 312 243 := roof 74 (by decide +kernel)
def g2117 : Lower 74 313 244 := recurrence (by decide) g2116 g2111
def g2118 : Lower 75 314 246 := recurrence (by decide) g2115 g2117
def g2119 : Deny 75 316 246 2 := finishQ 313 (by decide +kernel) g2111
def g2120 : Deny 75 316 246 1 := stepQ 313 (by decide +kernel) g2117 g2119
def g2121 : Lower 75 316 247 := fire g2118 g2120 (by decide +kernel)
def g2122 : Strip 75 316 68 := Strip.last g2114 g2121
def g2123 : Strip 143 384 0 := jump 75 (by decide) g2122
def g2124 : Strip 77 319 67 := bootstrap 77 (by decide +kernel)
def g2125 : Lower 77 317 250 := roof 77 (by decide +kernel)
def g2126 : Lower 76 316 248 := roof 76 (by decide +kernel)
def g2127 : Lower 76 317 249 := recurrence (by decide) g2126 g2121
def g2128 : Lower 77 318 251 := recurrence (by decide) g2125 g2127
def g2129 : Lower 74 315 244 := roof 74 (by decide +kernel)
def g2130 : Lower 73 314 242 := roof 73 (by decide +kernel)
def g2131 : Lower 72 311 239 := roof 72 (by decide +kernel)
def g2132 : Lower 71 310 237 := roof 71 (by decide +kernel)
def g2133 : Lower 70 307 234 := roof 70 (by decide +kernel)
def g2134 : Lower 69 307 233 := oneQ 304 g2094 (by decide +kernel)
def g2135 : Lower 70 308 235 := recurrence (by decide) g2133 g2134
def g2136 : Lower 67 304 228 := roof 67 (by decide +kernel)
def g2137 : Lower 65 303 224 := roof 65 (by decide +kernel)
def g2138 : Deny 67 306 228 2 := finishQ 304 (by decide +kernel) g2137
def g2139 : Lower 64 294 219 := roof 64 (by decide +kernel)
def g2140 : Deny 66 297 223 2 := finishQ 295 (by decide +kernel) g2139
def g2141 : Lower 65 291 220 := oneQ 288 g1991 (by decide +kernel)
def g2142 : Lower 65 294 221 := oneQ 291 g2141 (by decide +kernel)
def g2143 : Deny 66 297 223 1 := stepQ 294 (by decide +kernel) g2142 g2140
def g2144 : Lower 66 297 224 := fire g2046 g2143 (by decide +kernel)
def g2145 : Lower 66 300 225 := oneQ 297 g2144 (by decide +kernel)
def g2146 : Lower 66 303 226 := oneQ 300 g2145 (by decide +kernel)
def g2147 : Deny 67 306 228 1 := stepQ 303 (by decide +kernel) g2146 g2138
def g2148 : Lower 67 306 229 := fire g2136 g2147 (by decide +kernel)
def g2149 : Deny 70 310 235 3 := finishQ 308 (by decide +kernel) g2148
def g2150 : Lower 68 307 231 := roof 68 (by decide +kernel)
def g2151 : Deny 70 310 235 2 := stepQ 308 (by decide +kernel) g2150 g2149
def g2152 : Deny 70 310 235 1 := stepQ 307 (by decide +kernel) g2134 g2151
def g2153 : Lower 70 310 236 := fire g2135 g2152 (by decide +kernel)
def g2154 : Lower 71 311 238 := recurrence (by decide) g2132 g2153
def g2155 : Lower 72 312 240 := recurrence (by decide) g2131 g2154
def g2156 : Deny 72 314 240 2 := finishQ 311 (by decide +kernel) g2153
def g2157 : Deny 72 314 240 1 := stepQ 311 (by decide +kernel) g2154 g2156
def g2158 : Lower 72 314 241 := fire g2155 g2157 (by decide +kernel)
def g2159 : Lower 73 315 243 := recurrence (by decide) g2130 g2158
def g2160 : Lower 74 316 245 := recurrence (by decide) g2129 g2159
def g2161 : Deny 77 320 251 3 := finishQ 318 (by decide +kernel) g2160
def g2162 : Deny 77 320 251 2 := stepQ 317 (by decide +kernel) g2121 g2161
def g2163 : Deny 77 320 251 1 := stepQ 317 (by decide +kernel) g2127 g2162
def g2164 : Lower 77 320 252 := fire g2128 g2163 (by decide +kernel)
def g2165 : Strip 77 320 67 := Strip.last g2124 g2164
def g2166 : Strip 144 387 0 := jump 77 (by decide) g2165
def g2167 : Strip 74 317 71 := bootstrap 74 (by decide +kernel)
def g2168 : Deny 74 318 245 2 := finishQ 315 (by decide +kernel) g2158
def g2169 : Deny 74 318 245 1 := stepQ 315 (by decide +kernel) g2159 g2168
def g2170 : Lower 74 318 246 := fire g2160 g2169 (by decide +kernel)
def g2171 : Strip 74 318 71 := Strip.last g2167 g2170
def g2172 : Strip 79 323 66 := jump 74 (by decide) g2171
def g2173 : Lower 79 321 255 := roof 79 (by decide +kernel)
def g2174 : Lower 78 320 253 := roof 78 (by decide +kernel)
def g2175 : Lower 78 321 254 := recurrence (by decide) g2174 g2164
def g2176 : Lower 79 322 256 := recurrence (by decide) g2173 g2175
def g2177 : Lower 76 319 249 := roof 76 (by decide +kernel)
def g2178 : Lower 75 318 247 := roof 75 (by decide +kernel)
def g2179 : Lower 75 319 248 := recurrence (by decide) g2178 g2170
def g2180 : Lower 76 320 250 := recurrence (by decide) g2177 g2179
def g2181 : Deny 79 324 256 3 := finishQ 322 (by decide +kernel) g2180
def g2182 : Deny 79 324 256 2 := stepQ 321 (by decide +kernel) g2164 g2181
def g2183 : Deny 79 324 256 1 := combo (by decide +kernel) (by decide +kernel) g2175 g2182
def g2184 : Lower 79 324 257 := fire g2176 g2183 (by decide +kernel)
def g2185 : Strip 79 324 66 := Strip.last g2172 g2184
def g2186 : Strip 145 390 0 := jump 79 (by decide) g2185
def g2187 : Strip 76 321 70 := bootstrap 76 (by decide +kernel)
def g2188 : Deny 76 322 250 2 := finishQ 319 (by decide +kernel) g2170
def g2189 : Deny 76 322 250 1 := stepQ 319 (by decide +kernel) g2179 g2188
def g2190 : Lower 76 322 251 := fire g2180 g2189 (by decide +kernel)
def g2191 : Strip 76 322 70 := Strip.last g2187 g2190
def g2192 : Strip 146 392 0 := jump 76 (by decide) g2191
def g2193 : Strip 78 325 69 := bootstrap 78 (by decide +kernel)
def g2194 : Lower 78 323 254 := roof 78 (by decide +kernel)
def g2195 : Lower 77 322 252 := roof 77 (by decide +kernel)
def g2196 : Lower 77 323 253 := recurrence (by decide) g2195 g2190
def g2197 : Lower 78 324 255 := recurrence (by decide) g2194 g2196
def g2198 : Lower 75 321 248 := roof 75 (by decide +kernel)
def g2199 : Lower 74 320 246 := roof 74 (by decide +kernel)
def g2200 : Lower 73 317 243 := roof 73 (by decide +kernel)
def g2201 : Lower 72 317 242 := oneQ 314 g2158 (by decide +kernel)
def g2202 : Lower 73 318 244 := recurrence (by decide) g2200 g2201
def g2203 : Lower 70 313 237 := oneQ 310 g2153 (by decide +kernel)
def g2204 : Lower 70 316 238 := oneQ 313 g2203 (by decide +kernel)
def g2205 : Deny 73 320 244 3 := finishQ 318 (by decide +kernel) g2204
def g2206 : Lower 71 317 240 := roof 71 (by decide +kernel)
def g2207 : Deny 73 320 244 2 := stepQ 318 (by decide +kernel) g2206 g2205
def g2208 : Deny 73 320 244 1 := stepQ 317 (by decide +kernel) g2201 g2207
def g2209 : Lower 73 320 245 := fire g2202 g2208 (by decide +kernel)
def g2210 : Lower 74 321 247 := recurrence (by decide) g2199 g2209
def g2211 : Lower 75 322 249 := recurrence (by decide) g2198 g2210
def g2212 : Deny 78 326 255 3 := finishQ 324 (by decide +kernel) g2211
def g2213 : Deny 78 326 255 2 := stepQ 323 (by decide +kernel) g2190 g2212
def g2214 : Deny 78 326 255 1 := stepQ 323 (by decide +kernel) g2196 g2213
def g2215 : Lower 78 326 256 := fire g2197 g2214 (by decide +kernel)
def g2216 : Strip 78 326 69 := Strip.last g2193 g2215
def g2217 : Strip 147 395 0 := jump 78 (by decide) g2216
def g2218 : Strip 75 323 73 := bootstrap 75 (by decide +kernel)
def g2219 : Deny 75 324 249 2 := finishQ 321 (by decide +kernel) g2209
def g2220 : Deny 75 324 249 1 := stepQ 321 (by decide +kernel) g2210 g2219
def g2221 : Lower 75 324 250 := fire g2211 g2220 (by decide +kernel)
def g2222 : Strip 75 324 73 := Strip.last g2218 g2221
def g2223 : Strip 80 329 68 := jump 75 (by decide) g2222
def g2224 : Lower 80 327 259 := roof 80 (by decide +kernel)
def g2225 : Lower 79 326 257 := roof 79 (by decide +kernel)
def g2226 : Lower 79 327 258 := recurrence (by decide) g2225 g2215
def g2227 : Lower 80 328 260 := recurrence (by decide) g2224 g2226
def g2228 : Lower 77 325 253 := roof 77 (by decide +kernel)
def g2229 : Lower 76 324 251 := roof 76 (by decide +kernel)
def g2230 : Lower 76 325 252 := recurrence (by decide) g2229 g2221
def g2231 : Lower 77 326 254 := recurrence (by decide) g2228 g2230
def g2232 : Deny 80 330 260 3 := finishQ 328 (by decide +kernel) g2231
def g2233 : Deny 80 330 260 2 := stepQ 327 (by decide +kernel) g2215 g2232
def g2234 : Deny 80 330 260 1 := combo (by decide +kernel) (by decide +kernel) g2226 g2233
def g2235 : Lower 80 330 261 := fire g2227 g2234 (by decide +kernel)
def g2236 : Strip 80 330 68 := Strip.last g2223 g2235
def g2237 : Strip 148 398 0 := jump 80 (by decide) g2236
def g2238 : Strip 77 327 72 := bootstrap 77 (by decide +kernel)
def g2239 : Deny 77 328 254 2 := finishQ 325 (by decide +kernel) g2221
def g2240 : Deny 77 328 254 1 := stepQ 325 (by decide +kernel) g2230 g2239
def g2241 : Lower 77 328 255 := fire g2231 g2240 (by decide +kernel)
def g2242 : Strip 77 328 72 := Strip.last g2238 g2241
def g2243 : Strip 149 400 0 := jump 77 (by decide) g2242
def g2244 : Strip 79 331 71 := bootstrap 79 (by decide +kernel)
def g2245 : Lower 79 329 258 := roof 79 (by decide +kernel)
def g2246 : Lower 78 328 256 := roof 78 (by decide +kernel)
def g2247 : Lower 78 329 257 := recurrence (by decide) g2246 g2241
def g2248 : Lower 79 330 259 := recurrence (by decide) g2245 g2247
def g2249 : Lower 76 327 252 := roof 76 (by decide +kernel)
def g2250 : Lower 75 326 250 := roof 75 (by decide +kernel)
def g2251 : Lower 74 323 247 := roof 74 (by decide +kernel)
def g2252 : Lower 73 323 246 := oneQ 320 g2209 (by decide +kernel)
def g2253 : Lower 74 324 248 := recurrence (by decide) g2251 g2252
def g2254 : Lower 71 320 241 := roof 71 (by decide +kernel)
def g2255 : Lower 69 319 237 := roof 69 (by decide +kernel)
def g2256 : Deny 71 322 241 2 := finishQ 320 (by decide +kernel) g2255
def g2257 : Lower 70 319 239 := oneQ 316 g2204 (by decide +kernel)
def g2258 : Deny 71 322 241 1 := stepQ 319 (by decide +kernel) g2257 g2256
def g2259 : Lower 71 322 242 := fire g2254 g2258 (by decide +kernel)
def g2260 : Deny 74 326 248 3 := finishQ 324 (by decide +kernel) g2259
def g2261 : Lower 72 323 244 := roof 72 (by decide +kernel)
def g2262 : Deny 74 326 248 2 := stepQ 324 (by decide +kernel) g2261 g2260
def g2263 : Deny 74 326 248 1 := stepQ 323 (by decide +kernel) g2252 g2262
def g2264 : Lower 74 326 249 := fire g2253 g2263 (by decide +kernel)
def g2265 : Lower 75 327 251 := recurrence (by decide) g2250 g2264
def g2266 : Lower 76 328 253 := recurrence (by decide) g2249 g2265
def g2267 : Deny 79 332 259 3 := finishQ 330 (by decide +kernel) g2266
def g2268 : Deny 79 332 259 2 := stepQ 329 (by decide +kernel) g2241 g2267
def g2269 : Deny 79 332 259 1 := stepQ 329 (by decide +kernel) g2247 g2268
def g2270 : Lower 79 332 260 := fire g2248 g2269 (by decide +kernel)
def g2271 : Strip 79 332 71 := Strip.last g2244 g2270
def g2272 : Strip 150 403 0 := jump 79 (by decide) g2271
def g2273 : Strip 81 335 70 := bootstrap 81 (by decide +kernel)
def g2274 : Lower 81 333 263 := roof 81 (by decide +kernel)
def g2275 : Lower 80 332 261 := roof 80 (by decide +kernel)
def g2276 : Lower 80 333 262 := recurrence (by decide) g2275 g2270
def g2277 : Lower 81 334 264 := recurrence (by decide) g2274 g2276
def g2278 : Lower 78 331 257 := roof 78 (by decide +kernel)
def g2279 : Lower 77 330 255 := roof 77 (by decide +kernel)
def g2280 : Deny 76 330 253 2 := finishQ 327 (by decide +kernel) g2264
def g2281 : Deny 76 330 253 1 := stepQ 327 (by decide +kernel) g2265 g2280
def g2282 : Lower 76 330 254 := fire g2266 g2281 (by decide +kernel)
def g2283 : Lower 77 331 256 := recurrence (by decide) g2279 g2282
def g2284 : Lower 78 332 258 := recurrence (by decide) g2278 g2283
def g2285 : Deny 81 336 264 3 := finishQ 334 (by decide +kernel) g2284
def g2286 : Deny 81 336 264 2 := stepQ 333 (by decide +kernel) g2270 g2285
def g2287 : Deny 81 336 264 1 := stepQ 333 (by decide +kernel) g2276 g2286
def g2288 : Lower 81 336 265 := fire g2277 g2287 (by decide +kernel)
def g2289 : Strip 81 336 70 := Strip.last g2273 g2288
def g2290 : Strip 151 406 0 := jump 81 (by decide) g2289
def g2291 : Strip 78 333 74 := bootstrap 78 (by decide +kernel)
def g2292 : Deny 78 334 258 2 := finishQ 331 (by decide +kernel) g2282
def g2293 : Deny 78 334 258 1 := stepQ 331 (by decide +kernel) g2283 g2292
def g2294 : Lower 78 334 259 := fire g2284 g2293 (by decide +kernel)
def g2295 : Strip 78 334 74 := Strip.last g2291 g2294
def g2296 : Strip 152 408 0 := jump 78 (by decide) g2295
def g2297 : Strip 80 337 73 := bootstrap 80 (by decide +kernel)
def g2298 : Lower 80 335 262 := roof 80 (by decide +kernel)
def g2299 : Lower 79 334 260 := roof 79 (by decide +kernel)
def g2300 : Lower 79 335 261 := recurrence (by decide) g2299 g2294
def g2301 : Lower 80 336 263 := recurrence (by decide) g2298 g2300
def g2302 : Lower 77 333 256 := roof 77 (by decide +kernel)
def g2303 : Lower 76 333 255 := oneQ 330 g2282 (by decide +kernel)
def g2304 : Lower 77 334 257 := recurrence (by decide) g2302 g2303
def g2305 : Deny 80 338 263 3 := finishQ 336 (by decide +kernel) g2304
def g2306 : Deny 80 338 263 2 := stepQ 335 (by decide +kernel) g2294 g2305
def g2307 : Deny 80 338 263 1 := stepQ 335 (by decide +kernel) g2300 g2306
def g2308 : Lower 80 338 264 := fire g2301 g2307 (by decide +kernel)
def g2309 : Strip 80 338 73 := Strip.last g2297 g2308
def g2310 : Strip 153 411 0 := jump 80 (by decide) g2309
def g2311 : Strip 82 341 72 := bootstrap 82 (by decide +kernel)
def g2312 : Lower 82 339 267 := roof 82 (by decide +kernel)
def g2313 : Lower 81 338 265 := roof 81 (by decide +kernel)
def g2314 : Lower 81 339 266 := recurrence (by decide) g2313 g2308
def g2315 : Lower 82 340 268 := recurrence (by decide) g2312 g2314
def g2316 : Lower 79 337 261 := roof 79 (by decide +kernel)
def g2317 : Lower 78 336 259 := roof 78 (by decide +kernel)
def g2318 : Lower 74 329 250 := oneQ 326 g2264 (by decide +kernel)
def g2319 : Lower 74 332 251 := oneQ 329 g2318 (by decide +kernel)
def g2320 : Deny 77 336 257 3 := finishQ 334 (by decide +kernel) g2319
def g2321 : Lower 75 333 253 := roof 75 (by decide +kernel)
def g2322 : Deny 77 336 257 2 := stepQ 334 (by decide +kernel) g2321 g2320
def g2323 : Deny 77 336 257 1 := stepQ 333 (by decide +kernel) g2303 g2322
def g2324 : Lower 77 336 258 := fire g2304 g2323 (by decide +kernel)
def g2325 : Lower 78 337 260 := recurrence (by decide) g2317 g2324
def g2326 : Lower 79 338 262 := recurrence (by decide) g2316 g2325
def g2327 : Deny 82 342 268 3 := finishQ 340 (by decide +kernel) g2326
def g2328 : Deny 82 342 268 2 := stepQ 339 (by decide +kernel) g2308 g2327
def g2329 : Deny 82 342 268 1 := stepQ 339 (by decide +kernel) g2314 g2328
def g2330 : Lower 82 342 269 := fire g2315 g2329 (by decide +kernel)
def g2331 : Strip 82 342 72 := Strip.last g2311 g2330
def g2332 : Strip 154 414 0 := jump 82 (by decide) g2331
def g2333 : Strip 88 348 67 := bootstrap 85 (by decide +kernel)
def g2334 : Lower 88 347 280 := roof 85 (by decide +kernel)
def g2335 : Lower 84 343 272 := roof 84 (by decide +kernel)
def g2336 : Deny 88 349 280 4 := finishQ 346 (by decide +kernel) g2335
def g2337 : Lower 85 344 274 := roof 85 (by decide +kernel)
def g2338 : Deny 88 349 280 3 := stepQ 346 (by decide +kernel) g2337 g2336
def g2339 : Lower 86 345 276 := roof 85 (by decide +kernel)
def g2340 : Deny 88 349 280 2 := stepQ 346 (by decide +kernel) g2339 g2338
def g2341 : Lower 87 346 278 := roof 85 (by decide +kernel)
def g2342 : Deny 88 349 280 1 := stepQ 346 (by decide +kernel) g2341 g2340
def g2343 : Lower 88 349 281 := fire g2334 g2342 (by decide +kernel)
def g2344 : Strip 88 349 67 := Strip.last g2333 g2343
def g2345 : Strip 155 416 0 := jump 88 (by decide) g2344
def g2346 : Strip 81 343 75 := bootstrap 81 (by decide +kernel)
def g2347 : Lower 81 341 266 := roof 81 (by decide +kernel)
def g2348 : Lower 80 340 264 := roof 80 (by decide +kernel)
def g2349 : Deny 79 340 262 2 := finishQ 337 (by decide +kernel) g2324
def g2350 : Deny 79 340 262 1 := stepQ 337 (by decide +kernel) g2325 g2349
def g2351 : Lower 79 340 263 := fire g2326 g2350 (by decide +kernel)
def g2352 : Lower 80 341 265 := recurrence (by decide) g2348 g2351
def g2353 : Lower 81 342 267 := recurrence (by decide) g2347 g2352
def g2354 : Lower 78 339 260 := roof 78 (by decide +kernel)
def g2355 : Lower 77 339 259 := oneQ 336 g2324 (by decide +kernel)
def g2356 : Lower 78 340 261 := recurrence (by decide) g2354 g2355
def g2357 : Deny 81 344 267 3 := finishQ 342 (by decide +kernel) g2356
def g2358 : Deny 81 344 267 2 := stepQ 341 (by decide +kernel) g2351 g2357
def g2359 : Deny 81 344 267 1 := stepQ 341 (by decide +kernel) g2352 g2358
def g2360 : Lower 81 344 268 := fire g2353 g2359 (by decide +kernel)
def g2361 : Strip 81 344 75 := Strip.last g2346 g2360
def g2362 : Strip 156 419 0 := jump 81 (by decide) g2361
def g2363 : Strip 83 347 74 := bootstrap 83 (by decide +kernel)
def g2364 : Lower 83 345 271 := roof 83 (by decide +kernel)
def g2365 : Lower 82 344 269 := roof 82 (by decide +kernel)
def g2366 : Lower 82 345 270 := recurrence (by decide) g2365 g2360
def g2367 : Lower 83 346 272 := recurrence (by decide) g2364 g2366
def g2368 : Lower 80 343 265 := roof 80 (by decide +kernel)
def g2369 : Lower 79 342 263 := roof 79 (by decide +kernel)
def g2370 : Lower 73 332 249 := roof 73 (by decide +kernel)
def g2371 : Deny 75 335 253 2 := finishQ 333 (by decide +kernel) g2370
def g2372 : Deny 75 335 253 1 := stepQ 332 (by decide +kernel) g2319 g2371
def g2373 : Lower 75 335 254 := fire g2321 g2372 (by decide +kernel)
def g2374 : Lower 75 338 255 := oneQ 335 g2373 (by decide +kernel)
def g2375 : Deny 78 342 261 3 := finishQ 340 (by decide +kernel) g2374
def g2376 : Lower 76 338 256 := roof 76 (by decide +kernel)
def g2377 : Lower 76 339 257 := recurrence (by decide) g2376 g2374
def g2378 : Deny 78 342 261 2 := stepQ 340 (by decide +kernel) g2377 g2375
def g2379 : Deny 78 342 261 1 := stepQ 339 (by decide +kernel) g2355 g2378
def g2380 : Lower 78 342 262 := fire g2356 g2379 (by decide +kernel)
def g2381 : Lower 79 343 264 := recurrence (by decide) g2369 g2380
def g2382 : Lower 80 344 266 := recurrence (by decide) g2368 g2381
def g2383 : Deny 83 348 272 3 := finishQ 346 (by decide +kernel) g2382
def g2384 : Deny 83 348 272 2 := stepQ 345 (by decide +kernel) g2360 g2383
def g2385 : Deny 83 348 272 1 := stepQ 345 (by decide +kernel) g2366 g2384
def g2386 : Lower 83 348 273 := fire g2367 g2385 (by decide +kernel)
def g2387 : Strip 83 348 74 := Strip.last g2363 g2386
def g2388 : Strip 157 422 0 := jump 83 (by decide) g2387
def g2389 : Strip 80 345 78 := bootstrap 80 (by decide +kernel)
def g2390 : Lower 77 342 260 := oneQ 339 g2355 (by decide +kernel)
def g2391 : Deny 80 346 266 3 := finishQ 344 (by decide +kernel) g2390
def g2392 : Deny 80 346 266 2 := stepQ 343 (by decide +kernel) g2380 g2391
def g2393 : Deny 80 346 266 1 := stepQ 343 (by decide +kernel) g2381 g2392
def g2394 : Lower 80 346 267 := fire g2382 g2393 (by decide +kernel)
def g2395 : Strip 80 346 78 := Strip.last g2389 g2394
def g2396 : Strip 85 351 73 := jump 80 (by decide) g2395
def g2397 : Lower 85 349 276 := roof 85 (by decide +kernel)
def g2398 : Lower 84 348 274 := roof 84 (by decide +kernel)
def g2399 : Lower 84 349 275 := recurrence (by decide) g2398 g2386
def g2400 : Lower 85 350 277 := recurrence (by decide) g2397 g2399
def g2401 : Lower 82 347 270 := roof 82 (by decide +kernel)
def g2402 : Lower 81 346 268 := roof 81 (by decide +kernel)
def g2403 : Lower 81 347 269 := recurrence (by decide) g2402 g2394
def g2404 : Lower 82 348 271 := recurrence (by decide) g2401 g2403
def g2405 : Deny 85 352 277 3 := finishQ 350 (by decide +kernel) g2404
def g2406 : Deny 85 352 277 2 := stepQ 349 (by decide +kernel) g2386 g2405
def g2407 : Deny 85 352 277 1 := combo (by decide +kernel) (by decide +kernel) g2399 g2406
def g2408 : Lower 85 352 278 := fire g2400 g2407 (by decide +kernel)
def g2409 : Strip 85 352 73 := Strip.last g2396 g2408
def g2410 : Strip 158 425 0 := jump 85 (by decide) g2409
def g2411 : Strip 82 349 77 := bootstrap 82 (by decide +kernel)
def g2412 : Lower 79 345 264 := roof 79 (by decide +kernel)
def g2413 : Lower 78 345 263 := oneQ 342 g2380 (by decide +kernel)
def g2414 : Lower 79 346 265 := recurrence (by decide) g2412 g2413
def g2415 : Deny 82 350 271 3 := finishQ 348 (by decide +kernel) g2414
def g2416 : Deny 82 350 271 2 := stepQ 347 (by decide +kernel) g2394 g2415
def g2417 : Deny 82 350 271 1 := stepQ 347 (by decide +kernel) g2403 g2416
def g2418 : Lower 82 350 272 := fire g2404 g2417 (by decide +kernel)
def g2419 : Strip 82 350 77 := Strip.last g2411 g2418
def g2420 : Strip 159 427 0 := jump 82 (by decide) g2419
def g2421 : Strip 84 353 76 := bootstrap 84 (by decide +kernel)
def g2422 : Lower 84 351 275 := roof 84 (by decide +kernel)
def g2423 : Lower 83 350 273 := roof 83 (by decide +kernel)
def g2424 : Lower 83 351 274 := recurrence (by decide) g2423 g2418
def g2425 : Lower 84 352 276 := recurrence (by decide) g2422 g2424
def g2426 : Lower 81 349 269 := roof 81 (by decide +kernel)
def g2427 : Lower 80 349 268 := oneQ 346 g2394 (by decide +kernel)
def g2428 : Lower 81 350 270 := recurrence (by decide) g2426 g2427
def g2429 : Deny 84 354 276 3 := finishQ 352 (by decide +kernel) g2428
def g2430 : Deny 84 354 276 2 := stepQ 351 (by decide +kernel) g2418 g2429
def g2431 : Deny 84 354 276 1 := stepQ 351 (by decide +kernel) g2424 g2430
def g2432 : Lower 84 354 277 := fire g2425 g2431 (by decide +kernel)
def g2433 : Strip 84 354 76 := Strip.last g2421 g2432
def g2434 : Strip 160 430 0 := jump 84 (by decide) g2433
def g2435 : Strip 86 357 75 := bootstrap 86 (by decide +kernel)
def g2436 : Lower 86 355 280 := roof 86 (by decide +kernel)
def g2437 : Lower 85 354 278 := roof 85 (by decide +kernel)
def g2438 : Lower 85 355 279 := recurrence (by decide) g2437 g2432
def g2439 : Lower 86 356 281 := recurrence (by decide) g2436 g2438
def g2440 : Lower 83 353 274 := roof 83 (by decide +kernel)
def g2441 : Lower 82 352 272 := roof 82 (by decide +kernel)
def g2442 : Lower 78 348 264 := oneQ 345 g2413 (by decide +kernel)
def g2443 : Deny 81 352 270 3 := finishQ 350 (by decide +kernel) g2442
def g2444 : Lower 79 348 265 := roof 79 (by decide +kernel)
def g2445 : Lower 79 349 266 := recurrence (by decide) g2444 g2442
def g2446 : Deny 81 352 270 2 := stepQ 350 (by decide +kernel) g2445 g2443
def g2447 : Deny 81 352 270 1 := stepQ 349 (by decide +kernel) g2427 g2446
def g2448 : Lower 81 352 271 := fire g2428 g2447 (by decide +kernel)
def g2449 : Lower 82 353 273 := recurrence (by decide) g2441 g2448
def g2450 : Lower 83 354 275 := recurrence (by decide) g2440 g2449
def g2451 : Deny 86 358 281 3 := finishQ 356 (by decide +kernel) g2450
def g2452 : Deny 86 358 281 2 := stepQ 355 (by decide +kernel) g2432 g2451
def g2453 : Deny 86 358 281 1 := combo (by decide +kernel) (by decide +kernel) g2438 g2452
def g2454 : Lower 86 358 282 := fire g2439 g2453 (by decide +kernel)
def g2455 : Strip 86 358 75 := Strip.last g2435 g2454
def g2456 : Strip 161 433 0 := jump 86 (by decide) g2455
def g2457 : Strip 83 355 79 := bootstrap 83 (by decide +kernel)
def g2458 : Lower 80 351 268 := roof 80 (by decide +kernel)
def g2459 : Lower 77 348 262 := roof 77 (by decide +kernel)
def g2460 : Deny 79 351 266 2 := finishQ 349 (by decide +kernel) g2459
def g2461 : Deny 79 351 266 1 := stepQ 348 (by decide +kernel) g2442 g2460
def g2462 : Lower 79 351 267 := fire g2445 g2461 (by decide +kernel)
def g2463 : Lower 80 352 269 := recurrence (by decide) g2458 g2462
def g2464 : Deny 83 356 275 3 := finishQ 354 (by decide +kernel) g2463
def g2465 : Deny 83 356 275 2 := stepQ 353 (by decide +kernel) g2448 g2464
def g2466 : Deny 83 356 275 1 := stepQ 353 (by decide +kernel) g2449 g2465
def g2467 : Lower 83 356 276 := fire g2450 g2466 (by decide +kernel)
def g2468 : Strip 83 356 79 := Strip.last g2457 g2467
def g2469 : Strip 162 435 0 := jump 83 (by decide) g2468
def g2470 : Strip 85 359 78 := bootstrap 85 (by decide +kernel)
def g2471 : Lower 85 357 279 := roof 85 (by decide +kernel)
def g2472 : Lower 84 356 277 := roof 84 (by decide +kernel)
def g2473 : Lower 84 357 278 := recurrence (by decide) g2472 g2467
def g2474 : Lower 85 358 280 := recurrence (by decide) g2471 g2473
def g2475 : Lower 82 355 273 := roof 82 (by decide +kernel)
def g2476 : Lower 81 355 272 := oneQ 352 g2448 (by decide +kernel)
def g2477 : Lower 82 356 274 := recurrence (by decide) g2475 g2476
def g2478 : Deny 85 360 280 3 := finishQ 358 (by decide +kernel) g2477
def g2479 : Deny 85 360 280 2 := stepQ 357 (by decide +kernel) g2467 g2478
def g2480 : Deny 85 360 280 1 := stepQ 357 (by decide +kernel) g2473 g2479
def g2481 : Lower 85 360 281 := fire g2474 g2480 (by decide +kernel)
def g2482 : Strip 85 360 78 := Strip.last g2470 g2481
def g2483 : Strip 163 438 0 := jump 85 (by decide) g2482
def g2484 : Strip 87 363 77 := bootstrap 87 (by decide +kernel)
def g2485 : Lower 87 361 284 := roof 87 (by decide +kernel)
def g2486 : Lower 86 360 282 := roof 86 (by decide +kernel)
def g2487 : Lower 86 361 283 := recurrence (by decide) g2486 g2481
def g2488 : Lower 87 362 285 := recurrence (by decide) g2485 g2487
def g2489 : Lower 84 359 278 := roof 84 (by decide +kernel)
def g2490 : Lower 83 359 277 := oneQ 356 g2467 (by decide +kernel)
def g2491 : Lower 84 360 279 := recurrence (by decide) g2489 g2490
def g2492 : Deny 87 364 285 3 := finishQ 362 (by decide +kernel) g2491
def g2493 : Deny 87 364 285 2 := stepQ 361 (by decide +kernel) g2481 g2492
def g2494 : Deny 87 364 285 1 := stepQ 361 (by decide +kernel) g2487 g2493
def g2495 : Lower 87 364 286 := fire g2488 g2494 (by decide +kernel)
def g2496 : Strip 87 364 77 := Strip.last g2484 g2495
def g2497 : Strip 164 441 0 := jump 87 (by decide) g2496
def g2498 : Strip 93 370 72 := bootstrap 91 (by decide +kernel)
def g2499 : Lower 93 369 297 := roof 91 (by decide +kernel)
def g2500 : Lower 89 365 289 := roof 89 (by decide +kernel)
def g2501 : Deny 93 371 297 4 := finishQ 368 (by decide +kernel) g2500
def g2502 : Lower 90 366 291 := roof 90 (by decide +kernel)
def g2503 : Deny 93 371 297 3 := stepQ 368 (by decide +kernel) g2502 g2501
def g2504 : Lower 91 367 293 := roof 91 (by decide +kernel)
def g2505 : Deny 93 371 297 2 := stepQ 368 (by decide +kernel) g2504 g2503
def g2506 : Lower 92 368 295 := roof 91 (by decide +kernel)
def g2507 : Deny 93 371 297 1 := stepQ 368 (by decide +kernel) g2506 g2505
def g2508 : Lower 93 371 298 := fire g2499 g2507 (by decide +kernel)
def g2509 : Strip 93 371 72 := Strip.last g2498 g2508
def g2510 : Strip 165 443 0 := jump 93 (by decide) g2509
def g2511 : Strip 87 366 79 := bootstrap 87 (by decide +kernel)
def g2512 : Lower 87 367 287 := oneQ 364 g2495 (by decide +kernel)
def g2513 : Strip 87 367 79 := Strip.last g2511 g2512
def g2514 : Strip 166 446 0 := jump 87 (by decide) g2513
def g2515 : Strip 89 370 78 := bootstrap 89 (by decide +kernel)
def g2516 : Lower 88 367 288 := roof 88 (by decide +kernel)
def g2517 : Lower 88 368 289 := recurrence (by decide) g2516 g2512
def g2518 : Lower 88 364 287 := roof 88 (by decide +kernel)
def g2519 : Lower 88 365 288 := recurrence (by decide) g2518 g2495
def g2520 : Lower 89 366 290 := recurrence (by decide) g2500 g2519
def g2521 : Lower 86 363 283 := roof 86 (by decide +kernel)
def g2522 : Lower 85 363 282 := oneQ 360 g2481 (by decide +kernel)
def g2523 : Lower 86 364 284 := recurrence (by decide) g2521 g2522
def g2524 : Deny 89 368 290 3 := finishQ 366 (by decide +kernel) g2523
def g2525 : Deny 89 368 290 2 := stepQ 365 (by decide +kernel) g2495 g2524
def g2526 : Deny 89 368 290 1 := combo (by decide +kernel) (by decide +kernel) g2519 g2525
def g2527 : Lower 89 368 291 := fire g2520 g2526 (by decide +kernel)
def g2528 : Lower 89 371 292 := twoQ 368 368 368 g2527 (.inr g2517) (.inl rfl) (by decide +kernel)
def g2529 : Strip 89 371 78 := Strip.last g2515 g2528
def g2530 : Strip 167 449 0 := jump 89 (by decide) g2529
def g2531 : Strip 168 451 0 := bootstrap 93 (by decide +kernel)
def g2532 : Strip 88 372 81 := bootstrap 88 (by decide +kernel)
def g2533 : Lower 88 370 289 := roof 88 (by decide +kernel)
def g2534 : Lower 87 369 287 := roof 87 (by decide +kernel)
def g2535 : Lower 86 366 284 := roof 86 (by decide +kernel)
def g2536 : Lower 85 365 282 := roof 85 (by decide +kernel)
def g2537 : Lower 84 362 279 := roof 84 (by decide +kernel)
def g2538 : Lower 83 361 277 := roof 83 (by decide +kernel)
def g2539 : Lower 82 358 274 := roof 82 (by decide +kernel)
def g2540 : Lower 81 357 272 := roof 81 (by decide +kernel)
def g2541 : Lower 80 354 269 := roof 80 (by decide +kernel)
def g2542 : Lower 79 354 268 := oneQ 351 g2462 (by decide +kernel)
def g2543 : Lower 80 355 270 := recurrence (by decide) g2541 g2542
def g2544 : Lower 77 351 263 := roof 77 (by decide +kernel)
def g2545 : Lower 75 350 259 := roof 75 (by decide +kernel)
def g2546 : Deny 77 353 263 2 := finishQ 351 (by decide +kernel) g2545
def g2547 : Lower 76 342 258 := roof 76 (by decide +kernel)
def g2548 : Lower 74 341 254 := roof 74 (by decide +kernel)
def g2549 : Deny 76 344 258 2 := finishQ 342 (by decide +kernel) g2548
def g2550 : Lower 75 341 256 := oneQ 338 g2374 (by decide +kernel)
def g2551 : Deny 76 344 258 1 := stepQ 341 (by decide +kernel) g2550 g2549
def g2552 : Lower 76 344 259 := fire g2547 g2551 (by decide +kernel)
def g2553 : Lower 76 347 260 := oneQ 344 g2552 (by decide +kernel)
def g2554 : Lower 76 350 261 := oneQ 347 g2553 (by decide +kernel)
def g2555 : Deny 77 353 263 1 := stepQ 350 (by decide +kernel) g2554 g2546
def g2556 : Lower 77 353 264 := fire g2544 g2555 (by decide +kernel)
def g2557 : Deny 80 357 270 3 := finishQ 355 (by decide +kernel) g2556
def g2558 : Lower 78 354 266 := roof 78 (by decide +kernel)
def g2559 : Deny 80 357 270 2 := stepQ 355 (by decide +kernel) g2558 g2557
def g2560 : Deny 80 357 270 1 := stepQ 354 (by decide +kernel) g2542 g2559
def g2561 : Lower 80 357 271 := fire g2543 g2560 (by decide +kernel)
def g2562 : Lower 81 358 273 := recurrence (by decide) g2540 g2561
def g2563 : Lower 82 359 275 := recurrence (by decide) g2539 g2562
def g2564 : Deny 82 361 275 2 := finishQ 358 (by decide +kernel) g2561
def g2565 : Deny 82 361 275 1 := stepQ 358 (by decide +kernel) g2562 g2564
def g2566 : Lower 82 361 276 := fire g2563 g2565 (by decide +kernel)
def g2567 : Lower 83 362 278 := recurrence (by decide) g2538 g2566
def g2568 : Lower 84 363 280 := recurrence (by decide) g2537 g2567
def g2569 : Deny 84 365 280 2 := finishQ 362 (by decide +kernel) g2566
def g2570 : Deny 84 365 280 1 := stepQ 362 (by decide +kernel) g2567 g2569
def g2571 : Lower 84 365 281 := fire g2568 g2570 (by decide +kernel)
def g2572 : Lower 85 366 283 := recurrence (by decide) g2536 g2571
def g2573 : Lower 86 367 285 := recurrence (by decide) g2535 g2572
def g2574 : Deny 86 369 285 2 := finishQ 366 (by decide +kernel) g2571
def g2575 : Deny 86 369 285 1 := stepQ 366 (by decide +kernel) g2572 g2574
def g2576 : Lower 86 369 286 := fire g2573 g2575 (by decide +kernel)
def g2577 : Lower 87 370 288 := recurrence (by decide) g2534 g2576
def g2578 : Lower 88 371 290 := recurrence (by decide) g2533 g2577
def g2579 : Deny 88 373 290 2 := finishQ 370 (by decide +kernel) g2576
def g2580 : Deny 88 373 290 1 := stepQ 370 (by decide +kernel) g2577 g2579
def g2581 : Lower 88 373 291 := fire g2578 g2580 (by decide +kernel)
def g2582 : Strip 88 373 81 := Strip.last g2532 g2581
def g2583 : Strip 169 454 0 := jump 88 (by decide) g2582
def g2584 : Strip 90 376 80 := bootstrap 90 (by decide +kernel)
def g2585 : Lower 90 374 294 := roof 90 (by decide +kernel)
def g2586 : Lower 89 373 292 := roof 89 (by decide +kernel)
def g2587 : Lower 89 374 293 := recurrence (by decide) g2586 g2581
def g2588 : Lower 90 375 295 := recurrence (by decide) g2585 g2587
def g2589 : Deny 90 377 295 2 := finishQ 374 (by decide +kernel) g2581
def g2590 : Deny 90 377 295 1 := stepQ 374 (by decide +kernel) g2587 g2589
def g2591 : Lower 90 377 296 := fire g2588 g2590 (by decide +kernel)
def g2592 : Strip 90 377 80 := Strip.last g2584 g2591
def g2593 : Strip 170 457 0 := jump 90 (by decide) g2592
def g2594 : Strip 171 459 0 := bootstrap 95 (by decide +kernel)
def g2595 : Strip 89 378 83 := bootstrap 89 (by decide +kernel)
def g2596 : Lower 89 376 293 := roof 89 (by decide +kernel)
def g2597 : Lower 88 375 291 := roof 88 (by decide +kernel)
def g2598 : Lower 87 372 288 := roof 87 (by decide +kernel)
def g2599 : Lower 86 371 286 := roof 86 (by decide +kernel)
def g2600 : Lower 85 368 283 := roof 85 (by decide +kernel)
def g2601 : Lower 84 367 281 := roof 84 (by decide +kernel)
def g2602 : Lower 83 364 278 := roof 83 (by decide +kernel)
def g2603 : Lower 82 364 277 := oneQ 361 g2566 (by decide +kernel)
def g2604 : Lower 83 365 279 := recurrence (by decide) g2602 g2603
def g2605 : Lower 81 364 275 := roof 81 (by decide +kernel)
def g2606 : Deny 83 367 279 2 := finishQ 365 (by decide +kernel) g2605
def g2607 : Deny 83 367 279 1 := stepQ 364 (by decide +kernel) g2603 g2606
def g2608 : Lower 83 367 280 := fire g2604 g2607 (by decide +kernel)
def g2609 : Lower 84 368 282 := recurrence (by decide) g2601 g2608
def g2610 : Lower 85 369 284 := recurrence (by decide) g2600 g2609
def g2611 : Deny 85 371 284 2 := finishQ 368 (by decide +kernel) g2608
def g2612 : Deny 85 371 284 1 := stepQ 368 (by decide +kernel) g2609 g2611
def g2613 : Lower 85 371 285 := fire g2610 g2612 (by decide +kernel)
def g2614 : Lower 86 372 287 := recurrence (by decide) g2599 g2613
def g2615 : Lower 87 373 289 := recurrence (by decide) g2598 g2614
def g2616 : Deny 87 375 289 2 := finishQ 372 (by decide +kernel) g2613
def g2617 : Deny 87 375 289 1 := stepQ 372 (by decide +kernel) g2614 g2616
def g2618 : Lower 87 375 290 := fire g2615 g2617 (by decide +kernel)
def g2619 : Lower 88 376 292 := recurrence (by decide) g2597 g2618
def g2620 : Lower 89 377 294 := recurrence (by decide) g2596 g2619
def g2621 : Deny 89 379 294 2 := finishQ 376 (by decide +kernel) g2618
def g2622 : Deny 89 379 294 1 := stepQ 376 (by decide +kernel) g2619 g2621
def g2623 : Lower 89 379 295 := fire g2620 g2622 (by decide +kernel)
def g2624 : Strip 89 379 83 := Strip.last g2595 g2623
def g2625 : Strip 172 462 0 := jump 89 (by decide) g2624
def g2626 : Strip 91 382 82 := bootstrap 91 (by decide +kernel)
def g2627 : Lower 91 380 298 := roof 91 (by decide +kernel)
def g2628 : Lower 90 379 296 := roof 90 (by decide +kernel)
def g2629 : Lower 90 380 297 := recurrence (by decide) g2628 g2623
def g2630 : Lower 91 381 299 := recurrence (by decide) g2627 g2629
def g2631 : Deny 91 383 299 2 := finishQ 380 (by decide +kernel) g2623
def g2632 : Deny 91 383 299 1 := stepQ 380 (by decide +kernel) g2629 g2631
def g2633 : Lower 91 383 300 := fire g2630 g2632 (by decide +kernel)
def g2634 : Strip 91 383 82 := Strip.last g2626 g2633
def g2635 : Strip 173 465 0 := jump 91 (by decide) g2634
def g2636 : Strip 93 386 81 := bootstrap 93 (by decide +kernel)
def g2637 : Lower 93 384 303 := roof 93 (by decide +kernel)
def g2638 : Lower 92 383 301 := roof 92 (by decide +kernel)
def g2639 : Lower 92 384 302 := recurrence (by decide) g2638 g2633
def g2640 : Lower 93 385 304 := recurrence (by decide) g2637 g2639
def g2641 : Lower 90 382 297 := roof 90 (by decide +kernel)
def g2642 : Lower 89 381 295 := roof 89 (by decide +kernel)
def g2643 : Lower 88 378 292 := roof 88 (by decide +kernel)
def g2644 : Lower 87 377 290 := roof 87 (by decide +kernel)
def g2645 : Lower 86 374 287 := roof 86 (by decide +kernel)
def g2646 : Lower 85 373 285 := roof 85 (by decide +kernel)
def g2647 : Lower 84 370 282 := roof 84 (by decide +kernel)
def g2648 : Lower 83 370 281 := oneQ 367 g2608 (by decide +kernel)
def g2649 : Lower 84 371 283 := recurrence (by decide) g2647 g2648
def g2650 : Lower 81 367 276 := roof 81 (by decide +kernel)
def g2651 : Lower 79 366 272 := roof 79 (by decide +kernel)
def g2652 : Deny 81 369 276 2 := finishQ 367 (by decide +kernel) g2651
def g2653 : Lower 80 360 272 := oneQ 357 g2561 (by decide +kernel)
def g2654 : Lower 80 363 273 := oneQ 360 g2653 (by decide +kernel)
def g2655 : Lower 80 366 274 := oneQ 363 g2654 (by decide +kernel)
def g2656 : Deny 81 369 276 1 := stepQ 366 (by decide +kernel) g2655 g2652
def g2657 : Lower 81 369 277 := fire g2650 g2656 (by decide +kernel)
def g2658 : Deny 84 373 283 3 := finishQ 371 (by decide +kernel) g2657
def g2659 : Lower 82 370 279 := roof 82 (by decide +kernel)
def g2660 : Deny 84 373 283 2 := stepQ 371 (by decide +kernel) g2659 g2658
def g2661 : Deny 84 373 283 1 := stepQ 370 (by decide +kernel) g2648 g2660
def g2662 : Lower 84 373 284 := fire g2649 g2661 (by decide +kernel)
def g2663 : Lower 85 374 286 := recurrence (by decide) g2646 g2662
def g2664 : Lower 86 375 288 := recurrence (by decide) g2645 g2663
def g2665 : Deny 86 377 288 2 := finishQ 374 (by decide +kernel) g2662
def g2666 : Deny 86 377 288 1 := stepQ 374 (by decide +kernel) g2663 g2665
def g2667 : Lower 86 377 289 := fire g2664 g2666 (by decide +kernel)
def g2668 : Lower 87 378 291 := recurrence (by decide) g2644 g2667
def g2669 : Lower 88 379 293 := recurrence (by decide) g2643 g2668
def g2670 : Deny 88 381 293 2 := finishQ 378 (by decide +kernel) g2667
def g2671 : Deny 88 381 293 1 := stepQ 378 (by decide +kernel) g2668 g2670
def g2672 : Lower 88 381 294 := fire g2669 g2671 (by decide +kernel)
def g2673 : Lower 89 382 296 := recurrence (by decide) g2642 g2672
def g2674 : Lower 90 383 298 := recurrence (by decide) g2641 g2673
def g2675 : Deny 93 387 304 3 := finishQ 385 (by decide +kernel) g2674
def g2676 : Deny 93 387 304 2 := stepQ 384 (by decide +kernel) g2633 g2675
def g2677 : Deny 93 387 304 1 := stepQ 384 (by decide +kernel) g2639 g2676
def g2678 : Lower 93 387 305 := fire g2640 g2677 (by decide +kernel)
def g2679 : Strip 93 387 81 := Strip.last g2636 g2678
def g2680 : Strip 174 468 0 := jump 93 (by decide) g2679
def g2681 : Strip 175 470 0 := bootstrap 97 (by decide +kernel)
def g2682 : Strip 92 388 84 := bootstrap 92 (by decide +kernel)
def g2683 : Lower 92 386 302 := roof 92 (by decide +kernel)
def g2684 : Lower 91 385 300 := roof 91 (by decide +kernel)
def g2685 : Deny 90 385 298 2 := finishQ 382 (by decide +kernel) g2672
def g2686 : Deny 90 385 298 1 := stepQ 382 (by decide +kernel) g2673 g2685
def g2687 : Lower 90 385 299 := fire g2674 g2686 (by decide +kernel)
def g2688 : Lower 91 386 301 := recurrence (by decide) g2684 g2687
def g2689 : Lower 92 387 303 := recurrence (by decide) g2683 g2688
def g2690 : Deny 92 389 303 2 := finishQ 386 (by decide +kernel) g2687
def g2691 : Deny 92 389 303 1 := stepQ 386 (by decide +kernel) g2688 g2690
def g2692 : Lower 92 389 304 := fire g2689 g2691 (by decide +kernel)
def g2693 : Strip 92 389 84 := Strip.last g2682 g2692
def g2694 : Strip 176 473 0 := jump 92 (by decide) g2693
def g2695 : Strip 94 392 83 := bootstrap 94 (by decide +kernel)
def g2696 : Lower 94 390 307 := roof 94 (by decide +kernel)
def g2697 : Lower 93 389 305 := roof 93 (by decide +kernel)
def g2698 : Lower 93 390 306 := recurrence (by decide) g2697 g2692
def g2699 : Lower 94 391 308 := recurrence (by decide) g2696 g2698
def g2700 : Lower 91 388 301 := roof 91 (by decide +kernel)
def g2701 : Lower 90 387 299 := roof 90 (by decide +kernel)
def g2702 : Lower 89 384 296 := roof 89 (by decide +kernel)
def g2703 : Lower 88 383 294 := roof 88 (by decide +kernel)
def g2704 : Lower 87 380 291 := roof 87 (by decide +kernel)
def g2705 : Lower 86 380 290 := oneQ 377 g2667 (by decide +kernel)
def g2706 : Lower 87 381 292 := recurrence (by decide) g2704 g2705
def g2707 : Lower 85 380 288 := roof 85 (by decide +kernel)
def g2708 : Deny 87 383 292 2 := finishQ 381 (by decide +kernel) g2707
def g2709 : Deny 87 383 292 1 := stepQ 380 (by decide +kernel) g2705 g2708
def g2710 : Lower 87 383 293 := fire g2706 g2709 (by decide +kernel)
def g2711 : Lower 88 384 295 := recurrence (by decide) g2703 g2710
def g2712 : Lower 89 385 297 := recurrence (by decide) g2702 g2711
def g2713 : Deny 89 387 297 2 := finishQ 384 (by decide +kernel) g2710
def g2714 : Deny 89 387 297 1 := stepQ 384 (by decide +kernel) g2711 g2713
def g2715 : Lower 89 387 298 := fire g2712 g2714 (by decide +kernel)
def g2716 : Lower 90 388 300 := recurrence (by decide) g2701 g2715
def g2717 : Lower 91 389 302 := recurrence (by decide) g2700 g2716
def g2718 : Deny 94 393 308 3 := finishQ 391 (by decide +kernel) g2717
def g2719 : Deny 94 393 308 2 := stepQ 390 (by decide +kernel) g2692 g2718
def g2720 : Deny 94 393 308 1 := stepQ 390 (by decide +kernel) g2698 g2719
def g2721 : Lower 94 393 309 := fire g2699 g2720 (by decide +kernel)
def g2722 : Strip 94 393 83 := Strip.last g2695 g2721
def g2723 : Strip 177 476 0 := jump 94 (by decide) g2722
def g2724 : Strip 178 478 0 := bootstrap 99 (by decide +kernel)
def g2725 : Strip 93 394 86 := bootstrap 93 (by decide +kernel)
def g2726 : Lower 93 392 306 := roof 93 (by decide +kernel)
def g2727 : Lower 92 391 304 := roof 92 (by decide +kernel)
def g2728 : Deny 91 391 302 2 := finishQ 388 (by decide +kernel) g2715
def g2729 : Deny 91 391 302 1 := stepQ 388 (by decide +kernel) g2716 g2728
def g2730 : Lower 91 391 303 := fire g2717 g2729 (by decide +kernel)
def g2731 : Lower 92 392 305 := recurrence (by decide) g2727 g2730
def g2732 : Lower 93 393 307 := recurrence (by decide) g2726 g2731
def g2733 : Deny 93 395 307 2 := finishQ 392 (by decide +kernel) g2730
def g2734 : Deny 93 395 307 1 := stepQ 392 (by decide +kernel) g2731 g2733
def g2735 : Lower 93 395 308 := fire g2732 g2734 (by decide +kernel)
def g2736 : Strip 93 395 86 := Strip.last g2725 g2735
def g2737 : Strip 179 481 0 := jump 93 (by decide) g2736
def g2738 : Strip 95 398 85 := bootstrap 95 (by decide +kernel)
def g2739 : Lower 95 396 311 := roof 95 (by decide +kernel)
def g2740 : Lower 94 395 309 := roof 94 (by decide +kernel)
def g2741 : Lower 94 396 310 := recurrence (by decide) g2740 g2735
def g2742 : Lower 95 397 312 := recurrence (by decide) g2739 g2741
def g2743 : Lower 92 394 305 := roof 92 (by decide +kernel)
def g2744 : Lower 91 393 303 := roof 91 (by decide +kernel)
def g2745 : Lower 90 390 300 := roof 90 (by decide +kernel)
def g2746 : Lower 89 389 298 := roof 89 (by decide +kernel)
def g2747 : Lower 88 386 295 := roof 88 (by decide +kernel)
def g2748 : Lower 87 386 294 := oneQ 383 g2710 (by decide +kernel)
def g2749 : Lower 88 387 296 := recurrence (by decide) g2747 g2748
def g2750 : Lower 83 379 284 := roof 83 (by decide +kernel)
def g2751 : Deny 85 382 288 2 := finishQ 380 (by decide +kernel) g2750
def g2752 : Lower 84 376 285 := oneQ 373 g2662 (by decide +kernel)
def g2753 : Lower 84 379 286 := oneQ 376 g2752 (by decide +kernel)
def g2754 : Deny 85 382 288 1 := stepQ 379 (by decide +kernel) g2753 g2751
def g2755 : Lower 85 382 289 := fire g2707 g2754 (by decide +kernel)
def g2756 : Lower 85 385 290 := oneQ 382 g2755 (by decide +kernel)
def g2757 : Deny 88 389 296 3 := finishQ 387 (by decide +kernel) g2756
def g2758 : Lower 86 386 292 := roof 86 (by decide +kernel)
def g2759 : Deny 88 389 296 2 := stepQ 387 (by decide +kernel) g2758 g2757
def g2760 : Deny 88 389 296 1 := stepQ 386 (by decide +kernel) g2748 g2759
def g2761 : Lower 88 389 297 := fire g2749 g2760 (by decide +kernel)
def g2762 : Lower 89 390 299 := recurrence (by decide) g2746 g2761
def g2763 : Lower 90 391 301 := recurrence (by decide) g2745 g2762
def g2764 : Deny 90 393 301 2 := finishQ 390 (by decide +kernel) g2761
def g2765 : Deny 90 393 301 1 := stepQ 390 (by decide +kernel) g2762 g2764
def g2766 : Lower 90 393 302 := fire g2763 g2765 (by decide +kernel)
def g2767 : Lower 91 394 304 := recurrence (by decide) g2744 g2766
def g2768 : Lower 92 395 306 := recurrence (by decide) g2743 g2767
def g2769 : Deny 95 399 312 3 := finishQ 397 (by decide +kernel) g2768
def g2770 : Deny 95 399 312 2 := stepQ 396 (by decide +kernel) g2735 g2769
def g2771 : Deny 95 399 312 1 := stepQ 396 (by decide +kernel) g2741 g2770
def g2772 : Lower 95 399 313 := fire g2742 g2771 (by decide +kernel)
def g2773 : Strip 95 399 85 := Strip.last g2738 g2772
def g2774 : Strip 180 484 0 := jump 95 (by decide) g2773
def g2775 : Strip 181 486 0 := bootstrap 100 (by decide +kernel)
def g2776 : Strip 94 400 88 := bootstrap 94 (by decide +kernel)
def g2777 : Lower 94 398 310 := roof 94 (by decide +kernel)
def g2778 : Lower 93 397 308 := roof 93 (by decide +kernel)
def g2779 : Deny 92 397 306 2 := finishQ 394 (by decide +kernel) g2766
def g2780 : Deny 92 397 306 1 := stepQ 394 (by decide +kernel) g2767 g2779
def g2781 : Lower 92 397 307 := fire g2768 g2780 (by decide +kernel)
def g2782 : Lower 93 398 309 := recurrence (by decide) g2778 g2781
def g2783 : Lower 94 399 311 := recurrence (by decide) g2777 g2782
def g2784 : Deny 94 401 311 2 := finishQ 398 (by decide +kernel) g2781
def g2785 : Deny 94 401 311 1 := stepQ 398 (by decide +kernel) g2782 g2784
def g2786 : Lower 94 401 312 := fire g2783 g2785 (by decide +kernel)
def g2787 : Strip 94 401 88 := Strip.last g2776 g2786
def g2788 : Strip 182 489 0 := jump 94 (by decide) g2787
def g2789 : Strip 96 404 87 := bootstrap 96 (by decide +kernel)
def g2790 : Lower 96 402 315 := roof 96 (by decide +kernel)
def g2791 : Lower 95 401 313 := roof 95 (by decide +kernel)
def g2792 : Lower 95 402 314 := recurrence (by decide) g2791 g2786
def g2793 : Lower 96 403 316 := recurrence (by decide) g2790 g2792
def g2794 : Deny 96 405 316 2 := finishQ 402 (by decide +kernel) g2786
def g2795 : Deny 96 405 316 1 := stepQ 402 (by decide +kernel) g2792 g2794
def g2796 : Lower 96 405 317 := fire g2793 g2795 (by decide +kernel)
def g2797 : Strip 96 405 87 := Strip.last g2789 g2796
def g2798 : Strip 183 492 0 := jump 96 (by decide) g2797
def g2799 : Strip 184 494 0 := bootstrap 102 (by decide +kernel)
def g2800 : Strip 185 497 0 := bootstrap 103 (by decide +kernel)
def g2801 : Strip 97 410 89 := bootstrap 97 (by decide +kernel)
def g2802 : Lower 97 408 319 := roof 97 (by decide +kernel)
def g2803 : Lower 96 407 317 := roof 96 (by decide +kernel)
def g2804 : Lower 95 404 314 := roof 95 (by decide +kernel)
def g2805 : Lower 94 403 312 := roof 94 (by decide +kernel)
def g2806 : Lower 93 400 309 := roof 93 (by decide +kernel)
def g2807 : Lower 92 399 307 := roof 92 (by decide +kernel)
def g2808 : Lower 91 396 304 := roof 91 (by decide +kernel)
def g2809 : Lower 90 395 302 := roof 90 (by decide +kernel)
def g2810 : Lower 89 392 299 := roof 89 (by decide +kernel)
def g2811 : Lower 88 392 298 := oneQ 389 g2761 (by decide +kernel)
def g2812 : Lower 89 393 300 := recurrence (by decide) g2810 g2811
def g2813 : Lower 86 389 293 := roof 86 (by decide +kernel)
def g2814 : Lower 84 388 289 := roof 84 (by decide +kernel)
def g2815 : Deny 86 391 293 2 := finishQ 389 (by decide +kernel) g2814
def g2816 : Lower 85 388 291 := oneQ 385 g2756 (by decide +kernel)
def g2817 : Deny 86 391 293 1 := stepQ 388 (by decide +kernel) g2816 g2815
def g2818 : Lower 86 391 294 := fire g2813 g2817 (by decide +kernel)
def g2819 : Deny 89 395 300 3 := finishQ 393 (by decide +kernel) g2818
def g2820 : Lower 87 391 295 := roof 87 (by decide +kernel)
def g2821 : Lower 87 392 296 := recurrence (by decide) g2820 g2818
def g2822 : Deny 89 395 300 2 := stepQ 393 (by decide +kernel) g2821 g2819
def g2823 : Deny 89 395 300 1 := stepQ 392 (by decide +kernel) g2811 g2822
def g2824 : Lower 89 395 301 := fire g2812 g2823 (by decide +kernel)
def g2825 : Lower 90 396 303 := recurrence (by decide) g2809 g2824
def g2826 : Lower 91 397 305 := recurrence (by decide) g2808 g2825
def g2827 : Deny 91 399 305 2 := finishQ 396 (by decide +kernel) g2824
def g2828 : Deny 91 399 305 1 := stepQ 396 (by decide +kernel) g2825 g2827
def g2829 : Lower 91 399 306 := fire g2826 g2828 (by decide +kernel)
def g2830 : Lower 92 400 308 := recurrence (by decide) g2807 g2829
def g2831 : Lower 93 401 310 := recurrence (by decide) g2806 g2830
def g2832 : Deny 93 403 310 2 := finishQ 400 (by decide +kernel) g2829
def g2833 : Deny 93 403 310 1 := stepQ 400 (by decide +kernel) g2830 g2832
def g2834 : Lower 93 403 311 := fire g2831 g2833 (by decide +kernel)
def g2835 : Lower 94 404 313 := recurrence (by decide) g2805 g2834
def g2836 : Lower 95 405 315 := recurrence (by decide) g2804 g2835
def g2837 : Deny 95 407 315 2 := finishQ 404 (by decide +kernel) g2834
def g2838 : Deny 95 407 315 1 := stepQ 404 (by decide +kernel) g2835 g2837
def g2839 : Lower 95 407 316 := fire g2836 g2838 (by decide +kernel)
def g2840 : Lower 96 408 318 := recurrence (by decide) g2803 g2839
def g2841 : Lower 97 409 320 := recurrence (by decide) g2802 g2840
def g2842 : Deny 97 411 320 2 := finishQ 408 (by decide +kernel) g2839
def g2843 : Deny 97 411 320 1 := stepQ 408 (by decide +kernel) g2840 g2842
def g2844 : Lower 97 411 321 := fire g2841 g2843 (by decide +kernel)
def g2845 : Strip 97 411 89 := Strip.last g2801 g2844
def g2846 : Strip 186 500 0 := jump 97 (by decide) g2845
def g2847 : Strip 99 414 88 := bootstrap 99 (by decide +kernel)
def g2848 : Lower 99 412 324 := roof 99 (by decide +kernel)
def g2849 : Lower 98 411 322 := roof 98 (by decide +kernel)
def g2850 : Lower 98 412 323 := recurrence (by decide) g2849 g2844
def g2851 : Lower 99 413 325 := recurrence (by decide) g2848 g2850
def g2852 : Lower 96 410 318 := roof 96 (by decide +kernel)
def g2853 : Lower 95 409 316 := roof 95 (by decide +kernel)
def g2854 : Lower 94 406 313 := roof 94 (by decide +kernel)
def g2855 : Lower 93 405 311 := roof 93 (by decide +kernel)
def g2856 : Lower 92 402 308 := roof 92 (by decide +kernel)
def g2857 : Lower 91 402 307 := oneQ 399 g2829 (by decide +kernel)
def g2858 : Lower 92 403 309 := recurrence (by decide) g2856 g2857
def g2859 : Lower 89 398 302 := oneQ 395 g2824 (by decide +kernel)
def g2860 : Lower 89 401 303 := oneQ 398 g2859 (by decide +kernel)
def g2861 : Deny 92 405 309 3 := finishQ 403 (by decide +kernel) g2860
def g2862 : Lower 90 402 305 := roof 90 (by decide +kernel)
def g2863 : Deny 92 405 309 2 := stepQ 403 (by decide +kernel) g2862 g2861
def g2864 : Deny 92 405 309 1 := stepQ 402 (by decide +kernel) g2857 g2863
def g2865 : Lower 92 405 310 := fire g2858 g2864 (by decide +kernel)
def g2866 : Lower 93 406 312 := recurrence (by decide) g2855 g2865
def g2867 : Lower 94 407 314 := recurrence (by decide) g2854 g2866
def g2868 : Deny 94 409 314 2 := finishQ 406 (by decide +kernel) g2865
def g2869 : Deny 94 409 314 1 := stepQ 406 (by decide +kernel) g2866 g2868
def g2870 : Lower 94 409 315 := fire g2867 g2869 (by decide +kernel)
def g2871 : Lower 95 410 317 := recurrence (by decide) g2853 g2870
def g2872 : Lower 96 411 319 := recurrence (by decide) g2852 g2871
def g2873 : Deny 99 415 325 3 := finishQ 413 (by decide +kernel) g2872
def g2874 : Deny 99 415 325 2 := stepQ 412 (by decide +kernel) g2844 g2873
def g2875 : Deny 99 415 325 1 := stepQ 412 (by decide +kernel) g2850 g2874
def g2876 : Lower 99 415 326 := fire g2851 g2875 (by decide +kernel)
def g2877 : Strip 99 415 88 := Strip.last g2847 g2876
def g2878 : Strip 187 503 0 := jump 99 (by decide) g2877
def g2879 : Strip 188 505 0 := bootstrap 104 (by decide +kernel)
def g2880 : Strip 98 416 91 := bootstrap 98 (by decide +kernel)
def g2881 : Lower 98 414 323 := roof 98 (by decide +kernel)
def g2882 : Lower 97 413 321 := roof 97 (by decide +kernel)
def g2883 : Deny 96 413 319 2 := finishQ 410 (by decide +kernel) g2870
def g2884 : Deny 96 413 319 1 := stepQ 410 (by decide +kernel) g2871 g2883
def g2885 : Lower 96 413 320 := fire g2872 g2884 (by decide +kernel)
def g2886 : Lower 97 414 322 := recurrence (by decide) g2882 g2885
def g2887 : Lower 98 415 324 := recurrence (by decide) g2881 g2886
def g2888 : Deny 98 417 324 2 := finishQ 414 (by decide +kernel) g2885
def g2889 : Deny 98 417 324 1 := stepQ 414 (by decide +kernel) g2886 g2888
def g2890 : Lower 98 417 325 := fire g2887 g2889 (by decide +kernel)
def g2891 : Strip 98 417 91 := Strip.last g2880 g2890
def g2892 : Strip 189 508 0 := jump 98 (by decide) g2891
def g2893 : Strip 100 420 90 := bootstrap 100 (by decide +kernel)
def g2894 : Lower 100 418 328 := roof 100 (by decide +kernel)
def g2895 : Lower 99 417 326 := roof 99 (by decide +kernel)
def g2896 : Lower 99 418 327 := recurrence (by decide) g2895 g2890
def g2897 : Lower 100 419 329 := recurrence (by decide) g2894 g2896
def g2898 : Lower 97 416 322 := roof 97 (by decide +kernel)
def g2899 : Lower 96 415 320 := roof 96 (by decide +kernel)
def g2900 : Lower 95 412 317 := roof 95 (by decide +kernel)
def g2901 : Lower 94 411 315 := roof 94 (by decide +kernel)
def g2902 : Lower 93 408 312 := roof 93 (by decide +kernel)
def g2903 : Lower 92 408 311 := oneQ 405 g2865 (by decide +kernel)
def g2904 : Lower 93 409 313 := recurrence (by decide) g2902 g2903
def g2905 : Lower 87 398 298 := roof 87 (by decide +kernel)
def g2906 : Lower 85 397 294 := roof 85 (by decide +kernel)
def g2907 : Deny 87 400 298 2 := finishQ 398 (by decide +kernel) g2906
def g2908 : Lower 86 394 295 := oneQ 391 g2818 (by decide +kernel)
def g2909 : Lower 86 397 296 := oneQ 394 g2908 (by decide +kernel)
def g2910 : Deny 87 400 298 1 := stepQ 397 (by decide +kernel) g2909 g2907
def g2911 : Lower 87 400 299 := fire g2905 g2910 (by decide +kernel)
def g2912 : Deny 90 404 305 3 := finishQ 402 (by decide +kernel) g2911
def g2913 : Lower 88 401 301 := roof 88 (by decide +kernel)
def g2914 : Deny 90 404 305 2 := stepQ 402 (by decide +kernel) g2913 g2912
def g2915 : Deny 90 404 305 1 := stepQ 401 (by decide +kernel) g2860 g2914
def g2916 : Lower 90 404 306 := fire g2862 g2915 (by decide +kernel)
def g2917 : Lower 90 407 307 := oneQ 404 g2916 (by decide +kernel)
def g2918 : Deny 93 411 313 3 := finishQ 409 (by decide +kernel) g2917
def g2919 : Lower 91 407 308 := roof 91 (by decide +kernel)
def g2920 : Lower 91 408 309 := recurrence (by decide) g2919 g2917
def g2921 : Deny 93 411 313 2 := stepQ 409 (by decide +kernel) g2920 g2918
def g2922 : Deny 93 411 313 1 := stepQ 408 (by decide +kernel) g2903 g2921
def g2923 : Lower 93 411 314 := fire g2904 g2922 (by decide +kernel)
def g2924 : Lower 94 412 316 := recurrence (by decide) g2901 g2923
def g2925 : Lower 95 413 318 := recurrence (by decide) g2900 g2924
def g2926 : Lower 92 411 312 := oneQ 408 g2903 (by decide +kernel)
def g2927 : Deny 95 415 318 3 := finishQ 413 (by decide +kernel) g2926
def g2928 : Deny 95 415 318 2 := stepQ 412 (by decide +kernel) g2923 g2927
def g2929 : Deny 95 415 318 1 := stepQ 412 (by decide +kernel) g2924 g2928
def g2930 : Lower 95 415 319 := fire g2925 g2929 (by decide +kernel)
def g2931 : Lower 96 416 321 := recurrence (by decide) g2899 g2930
def g2932 : Lower 97 417 323 := recurrence (by decide) g2898 g2931
def g2933 : Deny 100 421 329 3 := finishQ 419 (by decide +kernel) g2932
def g2934 : Deny 100 421 329 2 := stepQ 418 (by decide +kernel) g2890 g2933
def g2935 : Deny 100 421 329 1 := stepQ 418 (by decide +kernel) g2896 g2934
def g2936 : Lower 100 421 330 := fire g2897 g2935 (by decide +kernel)
def g2937 : Strip 100 421 90 := Strip.last g2893 g2936
def g2938 : Strip 190 511 0 := jump 100 (by decide) g2937
def g2939 : Strip 191 513 0 := bootstrap 106 (by decide +kernel)
def g2940 : Strip 99 422 93 := bootstrap 99 (by decide +kernel)
def g2941 : Lower 99 420 327 := roof 99 (by decide +kernel)
def g2942 : Lower 98 419 325 := roof 98 (by decide +kernel)
def g2943 : Deny 97 419 323 2 := finishQ 416 (by decide +kernel) g2930
def g2944 : Deny 97 419 323 1 := stepQ 416 (by decide +kernel) g2931 g2943
def g2945 : Lower 97 419 324 := fire g2932 g2944 (by decide +kernel)
def g2946 : Lower 98 420 326 := recurrence (by decide) g2942 g2945
def g2947 : Lower 99 421 328 := recurrence (by decide) g2941 g2946
def g2948 : Deny 99 423 328 2 := finishQ 420 (by decide +kernel) g2945
def g2949 : Deny 99 423 328 1 := stepQ 420 (by decide +kernel) g2946 g2948
def g2950 : Lower 99 423 329 := fire g2947 g2949 (by decide +kernel)
def g2951 : Strip 99 423 93 := Strip.last g2940 g2950
def g2952 : Strip 192 516 0 := jump 99 (by decide) g2951
def g2953 : Strip 101 426 92 := bootstrap 101 (by decide +kernel)
def g2954 : Lower 101 424 332 := roof 101 (by decide +kernel)
def g2955 : Lower 100 423 330 := roof 100 (by decide +kernel)
def g2956 : Lower 100 424 331 := recurrence (by decide) g2955 g2950
def g2957 : Lower 101 425 333 := recurrence (by decide) g2954 g2956
def g2958 : Lower 98 422 326 := roof 98 (by decide +kernel)
def g2959 : Lower 97 421 324 := roof 97 (by decide +kernel)
def g2960 : Lower 96 418 321 := roof 96 (by decide +kernel)
def g2961 : Lower 95 418 320 := oneQ 415 g2930 (by decide +kernel)
def g2962 : Lower 96 419 322 := recurrence (by decide) g2960 g2961
def g2963 : Lower 93 414 315 := oneQ 411 g2923 (by decide +kernel)
def g2964 : Lower 93 417 316 := oneQ 414 g2963 (by decide +kernel)
def g2965 : Deny 96 421 322 3 := finishQ 419 (by decide +kernel) g2964
def g2966 : Lower 94 418 318 := roof 94 (by decide +kernel)
def g2967 : Deny 96 421 322 2 := stepQ 419 (by decide +kernel) g2966 g2965
def g2968 : Deny 96 421 322 1 := stepQ 418 (by decide +kernel) g2961 g2967
def g2969 : Lower 96 421 323 := fire g2962 g2968 (by decide +kernel)
def g2970 : Lower 97 422 325 := recurrence (by decide) g2959 g2969
def g2971 : Lower 98 423 327 := recurrence (by decide) g2958 g2970
def g2972 : Deny 101 427 333 3 := finishQ 425 (by decide +kernel) g2971
def g2973 : Deny 101 427 333 2 := stepQ 424 (by decide +kernel) g2950 g2972
def g2974 : Deny 101 427 333 1 := stepQ 424 (by decide +kernel) g2956 g2973
def g2975 : Lower 101 427 334 := fire g2957 g2974 (by decide +kernel)
def g2976 : Strip 101 427 92 := Strip.last g2953 g2975
def g2977 : Strip 193 519 0 := jump 101 (by decide) g2976
def g2978 : Strip 194 521 0 := bootstrap 108 (by decide +kernel)
def g2979 : Strip 195 524 0 := bootstrap 108 (by decide +kernel)
def g2980 : Strip 102 432 94 := bootstrap 102 (by decide +kernel)
def g2981 : Lower 102 430 336 := roof 102 (by decide +kernel)
def g2982 : Lower 101 429 334 := roof 101 (by decide +kernel)
def g2983 : Lower 100 426 331 := roof 100 (by decide +kernel)
def g2984 : Lower 99 425 329 := roof 99 (by decide +kernel)
def g2985 : Deny 98 425 327 2 := finishQ 422 (by decide +kernel) g2969
def g2986 : Deny 98 425 327 1 := stepQ 422 (by decide +kernel) g2970 g2985
def g2987 : Lower 98 425 328 := fire g2971 g2986 (by decide +kernel)
def g2988 : Lower 99 426 330 := recurrence (by decide) g2984 g2987
def g2989 : Lower 100 427 332 := recurrence (by decide) g2983 g2988
def g2990 : Deny 100 429 332 2 := finishQ 426 (by decide +kernel) g2987
def g2991 : Deny 100 429 332 1 := stepQ 426 (by decide +kernel) g2988 g2990
def g2992 : Lower 100 429 333 := fire g2989 g2991 (by decide +kernel)
def g2993 : Lower 101 430 335 := recurrence (by decide) g2982 g2992
def g2994 : Lower 102 431 337 := recurrence (by decide) g2981 g2993
def g2995 : Lower 99 428 330 := roof 99 (by decide +kernel)
def g2996 : Lower 98 428 329 := oneQ 425 g2987 (by decide +kernel)
def g2997 : Lower 99 429 331 := recurrence (by decide) g2995 g2996
def g2998 : Deny 102 433 337 3 := finishQ 431 (by decide +kernel) g2997
def g2999 : Deny 102 433 337 2 := stepQ 430 (by decide +kernel) g2992 g2998
def g3000 : Deny 102 433 337 1 := stepQ 430 (by decide +kernel) g2993 g2999
def g3001 : Lower 102 433 338 := fire g2994 g3000 (by decide +kernel)
def g3002 : Strip 102 433 94 := Strip.last g2980 g3001
def g3003 : Strip 196 527 0 := jump 102 (by decide) g3002
def g3004 : Strip 197 529 0 := bootstrap 109 (by decide +kernel)
def g3005 : Strip 198 532 0 := bootstrap 110 (by decide +kernel)
def g3006 : Strip 103 438 96 := bootstrap 103 (by decide +kernel)
def g3007 : Lower 103 436 340 := roof 103 (by decide +kernel)
def g3008 : Lower 102 435 338 := roof 102 (by decide +kernel)
def g3009 : Lower 101 432 335 := roof 101 (by decide +kernel)
def g3010 : Lower 100 431 333 := roof 100 (by decide +kernel)
def g3011 : Lower 96 426 324 := roof 96 (by decide +kernel)
def g3012 : Lower 95 423 321 := roof 95 (by decide +kernel)
def g3013 : Lower 92 417 314 := roof 92 (by decide +kernel)
def g3014 : Deny 94 420 318 2 := finishQ 418 (by decide +kernel) g3013
def g3015 : Deny 94 420 318 1 := stepQ 417 (by decide +kernel) g2964 g3014
def g3016 : Lower 94 420 319 := fire g2966 g3015 (by decide +kernel)
def g3017 : Lower 94 423 320 := oneQ 420 g3016 (by decide +kernel)
def g3018 : Lower 95 424 322 := recurrence (by decide) g3012 g3017
def g3019 : Lower 92 420 315 := roof 92 (by decide +kernel)
def g3020 : Lower 90 419 311 := roof 90 (by decide +kernel)
def g3021 : Deny 92 422 315 2 := finishQ 420 (by decide +kernel) g3020
def g3022 : Lower 91 411 310 := roof 91 (by decide +kernel)
def g3023 : Lower 89 410 306 := roof 89 (by decide +kernel)
def g3024 : Deny 91 413 310 2 := finishQ 411 (by decide +kernel) g3023
def g3025 : Lower 90 410 308 := oneQ 407 g2917 (by decide +kernel)
def g3026 : Deny 91 413 310 1 := stepQ 410 (by decide +kernel) g3025 g3024
def g3027 : Lower 91 413 311 := fire g3022 g3026 (by decide +kernel)
def g3028 : Lower 91 416 312 := oneQ 413 g3027 (by decide +kernel)
def g3029 : Lower 91 419 313 := oneQ 416 g3028 (by decide +kernel)
def g3030 : Deny 92 422 315 1 := stepQ 419 (by decide +kernel) g3029 g3021
def g3031 : Lower 92 422 316 := fire g3019 g3030 (by decide +kernel)
def g3032 : Deny 95 426 322 3 := finishQ 424 (by decide +kernel) g3031
def g3033 : Lower 93 423 318 := roof 93 (by decide +kernel)
def g3034 : Deny 95 426 322 2 := stepQ 424 (by decide +kernel) g3033 g3032
def g3035 : Deny 95 426 322 1 := stepQ 423 (by decide +kernel) g3017 g3034
def g3036 : Lower 95 426 323 := fire g3018 g3035 (by decide +kernel)
def g3037 : Lower 96 427 325 := recurrence (by decide) g3011 g3036
def g3038 : Deny 99 431 331 3 := finishQ 429 (by decide +kernel) g3037
def g3039 : Lower 97 428 327 := roof 97 (by decide +kernel)
def g3040 : Deny 99 431 331 2 := stepQ 429 (by decide +kernel) g3039 g3038
def g3041 : Deny 99 431 331 1 := stepQ 428 (by decide +kernel) g2996 g3040
def g3042 : Lower 99 431 332 := fire g2997 g3041 (by decide +kernel)
def g3043 : Lower 100 432 334 := recurrence (by decide) g3010 g3042
def g3044 : Lower 101 433 336 := recurrence (by decide) g3009 g3043
def g3045 : Lower 98 430 329 := roof 98 (by decide +kernel)
def g3046 : Deny 97 430 327 2 := finishQ 427 (by decide +kernel) g3036
def g3047 : Deny 97 430 327 1 := stepQ 427 (by decide +kernel) g3037 g3046
def g3048 : Lower 97 430 328 := fire g3039 g3047 (by decide +kernel)
def g3049 : Lower 98 431 330 := recurrence (by decide) g3045 g3048
def g3050 : Deny 101 435 336 3 := finishQ 433 (by decide +kernel) g3049
def g3051 : Deny 101 435 336 2 := stepQ 432 (by decide +kernel) g3042 g3050
def g3052 : Deny 101 435 336 1 := stepQ 432 (by decide +kernel) g3043 g3051
def g3053 : Lower 101 435 337 := fire g3044 g3052 (by decide +kernel)
def g3054 : Lower 102 436 339 := recurrence (by decide) g3008 g3053
def g3055 : Lower 103 437 341 := recurrence (by decide) g3007 g3054
def g3056 : Lower 100 434 334 := roof 100 (by decide +kernel)
def g3057 : Lower 99 434 333 := oneQ 431 g3042 (by decide +kernel)
def g3058 : Lower 100 435 335 := recurrence (by decide) g3056 g3057
def g3059 : Deny 103 439 341 3 := finishQ 437 (by decide +kernel) g3058
def g3060 : Deny 103 439 341 2 := stepQ 436 (by decide +kernel) g3053 g3059
def g3061 : Deny 103 439 341 1 := stepQ 436 (by decide +kernel) g3054 g3060
def g3062 : Lower 103 439 342 := fire g3055 g3061 (by decide +kernel)
def g3063 : Strip 103 439 96 := Strip.last g3006 g3062
def g3064 : Strip 199 535 0 := jump 103 (by decide) g3063
def g3065 : Strip 105 442 95 := bootstrap 105 (by decide +kernel)
def g3066 : Lower 105 440 345 := roof 105 (by decide +kernel)
def g3067 : Lower 104 439 343 := roof 104 (by decide +kernel)
def g3068 : Lower 104 440 344 := recurrence (by decide) g3067 g3062
def g3069 : Lower 105 441 346 := recurrence (by decide) g3066 g3068
def g3070 : Lower 102 438 339 := roof 102 (by decide +kernel)
def g3071 : Lower 101 437 337 := roof 101 (by decide +kernel)
def g3072 : Lower 97 433 329 := oneQ 430 g3048 (by decide +kernel)
def g3073 : Deny 100 437 335 3 := finishQ 435 (by decide +kernel) g3072
def g3074 : Lower 98 434 331 := roof 98 (by decide +kernel)
def g3075 : Deny 100 437 335 2 := stepQ 435 (by decide +kernel) g3074 g3073
def g3076 : Deny 100 437 335 1 := stepQ 434 (by decide +kernel) g3057 g3075
def g3077 : Lower 100 437 336 := fire g3058 g3076 (by decide +kernel)
def g3078 : Lower 101 438 338 := recurrence (by decide) g3071 g3077
def g3079 : Lower 102 439 340 := recurrence (by decide) g3070 g3078
def g3080 : Deny 105 443 346 3 := finishQ 441 (by decide +kernel) g3079
def g3081 : Deny 105 443 346 2 := stepQ 440 (by decide +kernel) g3062 g3080
def g3082 : Deny 105 443 346 1 := stepQ 440 (by decide +kernel) g3068 g3081
def g3083 : Lower 105 443 347 := fire g3069 g3082 (by decide +kernel)
def g3084 : Strip 105 443 95 := Strip.last g3065 g3083
def g3085 : Strip 200 538 0 := jump 105 (by decide) g3084
def g3086 : Strip 201 540 0 := bootstrap 112 (by decide +kernel)
def g3087 : Strip 114 454 88 := bootstrap 112 (by decide +kernel)
def g3088 : Lower 114 453 365 := roof 112 (by decide +kernel)
def g3089 : Lower 110 449 357 := roof 110 (by decide +kernel)
def g3090 : Deny 114 455 365 4 := finishQ 452 (by decide +kernel) g3089
def g3091 : Lower 111 450 359 := roof 111 (by decide +kernel)
def g3092 : Deny 114 455 365 3 := stepQ 452 (by decide +kernel) g3091 g3090
def g3093 : Lower 112 451 361 := roof 112 (by decide +kernel)
def g3094 : Deny 114 455 365 2 := stepQ 452 (by decide +kernel) g3093 g3092
def g3095 : Lower 113 452 363 := roof 112 (by decide +kernel)
def g3096 : Deny 114 455 365 1 := stepQ 452 (by decide +kernel) g3095 g3094
def g3097 : Lower 114 455 366 := fire g3088 g3096 (by decide +kernel)
def g3098 : Strip 114 455 88 := Strip.last g3087 g3097
def g3099 : Strip 202 543 0 := jump 114 (by decide) g3098
def g3100 : Strip 106 448 97 := bootstrap 106 (by decide +kernel)
def g3101 : Lower 106 446 349 := roof 106 (by decide +kernel)
def g3102 : Lower 105 445 347 := roof 105 (by decide +kernel)
def g3103 : Lower 104 442 344 := roof 104 (by decide +kernel)
def g3104 : Lower 103 441 342 := roof 103 (by decide +kernel)
def g3105 : Lower 99 436 333 := roof 99 (by decide +kernel)
def g3106 : Lower 96 433 327 := roof 96 (by decide +kernel)
def g3107 : Deny 98 436 331 2 := finishQ 434 (by decide +kernel) g3106
def g3108 : Deny 98 436 331 1 := stepQ 433 (by decide +kernel) g3072 g3107
def g3109 : Lower 98 436 332 := fire g3074 g3108 (by decide +kernel)
def g3110 : Lower 99 437 334 := recurrence (by decide) g3105 g3109
def g3111 : Deny 102 441 340 3 := finishQ 439 (by decide +kernel) g3110
def g3112 : Deny 102 441 340 2 := stepQ 438 (by decide +kernel) g3077 g3111
def g3113 : Deny 102 441 340 1 := stepQ 438 (by decide +kernel) g3078 g3112
def g3114 : Lower 102 441 341 := fire g3079 g3113 (by decide +kernel)
def g3115 : Lower 103 442 343 := recurrence (by decide) g3104 g3114
def g3116 : Lower 104 443 345 := recurrence (by decide) g3103 g3115
def g3117 : Lower 101 440 338 := roof 101 (by decide +kernel)
def g3118 : Lower 100 440 337 := oneQ 437 g3077 (by decide +kernel)
def g3119 : Lower 101 441 339 := recurrence (by decide) g3117 g3118
def g3120 : Deny 104 445 345 3 := finishQ 443 (by decide +kernel) g3119
def g3121 : Deny 104 445 345 2 := stepQ 442 (by decide +kernel) g3114 g3120
def g3122 : Deny 104 445 345 1 := stepQ 442 (by decide +kernel) g3115 g3121
def g3123 : Lower 104 445 346 := fire g3116 g3122 (by decide +kernel)
def g3124 : Lower 105 446 348 := recurrence (by decide) g3102 g3123
def g3125 : Lower 106 447 350 := recurrence (by decide) g3101 g3124
def g3126 : Lower 103 444 343 := roof 103 (by decide +kernel)
def g3127 : Lower 102 444 342 := oneQ 441 g3114 (by decide +kernel)
def g3128 : Lower 103 445 344 := recurrence (by decide) g3126 g3127
def g3129 : Deny 106 449 350 3 := finishQ 447 (by decide +kernel) g3128
def g3130 : Deny 106 449 350 2 := stepQ 446 (by decide +kernel) g3123 g3129
def g3131 : Deny 106 449 350 1 := stepQ 446 (by decide +kernel) g3124 g3130
def g3132 : Lower 106 449 351 := fire g3125 g3131 (by decide +kernel)
def g3133 : Strip 106 449 97 := Strip.last g3100 g3132
def g3134 : Strip 203 546 0 := jump 106 (by decide) g3133
def g3135 : Strip 204 548 0 := bootstrap 113 (by decide +kernel)
def g3136 : Strip 205 551 0 := bootstrap 114 (by decide +kernel)
def g3137 : Strip 107 454 99 := bootstrap 107 (by decide +kernel)
def g3138 : Lower 107 452 353 := roof 107 (by decide +kernel)
def g3139 : Lower 106 451 351 := roof 106 (by decide +kernel)
def g3140 : Lower 105 448 348 := roof 105 (by decide +kernel)
def g3141 : Lower 104 447 346 := roof 104 (by decide +kernel)
def g3142 : Lower 100 442 337 := roof 100 (by decide +kernel)
def g3143 : Lower 99 439 334 := roof 99 (by decide +kernel)
def g3144 : Lower 98 439 333 := oneQ 436 g3109 (by decide +kernel)
def g3145 : Lower 99 440 335 := recurrence (by decide) g3143 g3144
def g3146 : Lower 96 436 328 := roof 96 (by decide +kernel)
def g3147 : Lower 94 435 324 := roof 94 (by decide +kernel)
def g3148 : Deny 96 438 328 2 := finishQ 436 (by decide +kernel) g3147
def g3149 : Lower 95 429 324 := oneQ 426 g3036 (by decide +kernel)
def g3150 : Lower 95 432 325 := oneQ 429 g3149 (by decide +kernel)
def g3151 : Lower 95 435 326 := oneQ 432 g3150 (by decide +kernel)
def g3152 : Deny 96 438 328 1 := stepQ 435 (by decide +kernel) g3151 g3148
def g3153 : Lower 96 438 329 := fire g3146 g3152 (by decide +kernel)
def g3154 : Deny 99 442 335 3 := finishQ 440 (by decide +kernel) g3153
def g3155 : Lower 97 439 331 := roof 97 (by decide +kernel)
def g3156 : Deny 99 442 335 2 := stepQ 440 (by decide +kernel) g3155 g3154
def g3157 : Deny 99 442 335 1 := stepQ 439 (by decide +kernel) g3144 g3156
def g3158 : Lower 99 442 336 := fire g3145 g3157 (by decide +kernel)
def g3159 : Lower 100 443 338 := recurrence (by decide) g3142 g3158
def g3160 : Deny 103 447 344 3 := finishQ 445 (by decide +kernel) g3159
def g3161 : Lower 101 444 340 := roof 101 (by decide +kernel)
def g3162 : Deny 103 447 344 2 := stepQ 445 (by decide +kernel) g3161 g3160
def g3163 : Deny 103 447 344 1 := stepQ 444 (by decide +kernel) g3127 g3162
def g3164 : Lower 103 447 345 := fire g3128 g3163 (by decide +kernel)
def g3165 : Lower 104 448 347 := recurrence (by decide) g3141 g3164
def g3166 : Lower 105 449 349 := recurrence (by decide) g3140 g3165
def g3167 : Lower 102 446 342 := roof 102 (by decide +kernel)
def g3168 : Deny 101 446 340 2 := finishQ 443 (by decide +kernel) g3158
def g3169 : Deny 101 446 340 1 := stepQ 443 (by decide +kernel) g3159 g3168
def g3170 : Lower 101 446 341 := fire g3161 g3169 (by decide +kernel)
def g3171 : Lower 102 447 343 := recurrence (by decide) g3167 g3170
def g3172 : Deny 105 451 349 3 := finishQ 449 (by decide +kernel) g3171
def g3173 : Deny 105 451 349 2 := stepQ 448 (by decide +kernel) g3164 g3172
def g3174 : Deny 105 451 349 1 := stepQ 448 (by decide +kernel) g3165 g3173
def g3175 : Lower 105 451 350 := fire g3166 g3174 (by decide +kernel)
def g3176 : Lower 106 452 352 := recurrence (by decide) g3139 g3175
def g3177 : Lower 107 453 354 := recurrence (by decide) g3138 g3176
def g3178 : Lower 104 450 347 := roof 104 (by decide +kernel)
def g3179 : Lower 103 450 346 := oneQ 447 g3164 (by decide +kernel)
def g3180 : Lower 104 451 348 := recurrence (by decide) g3178 g3179
def g3181 : Deny 107 455 354 3 := finishQ 453 (by decide +kernel) g3180
def g3182 : Deny 107 455 354 2 := stepQ 452 (by decide +kernel) g3175 g3181
def g3183 : Deny 107 455 354 1 := stepQ 452 (by decide +kernel) g3176 g3182
def g3184 : Lower 107 455 355 := fire g3177 g3183 (by decide +kernel)
def g3185 : Strip 107 455 99 := Strip.last g3137 g3184
def g3186 : Strip 206 554 0 := jump 107 (by decide) g3185
def g3187 : Strip 207 556 0 := bootstrap 115 (by decide +kernel)
def g3188 : Strip 208 559 0 := bootstrap 116 (by decide +kernel)
def g3189 : Strip 108 460 101 := bootstrap 108 (by decide +kernel)
def g3190 : Lower 108 458 357 := roof 108 (by decide +kernel)
def g3191 : Lower 107 457 355 := roof 107 (by decide +kernel)
def g3192 : Lower 106 454 352 := roof 106 (by decide +kernel)
def g3193 : Lower 105 454 351 := oneQ 451 g3175 (by decide +kernel)
def g3194 : Lower 106 455 353 := recurrence (by decide) g3192 g3193
def g3195 : Lower 103 452 346 := roof 103 (by decide +kernel)
def g3196 : Lower 102 449 343 := roof 102 (by decide +kernel)
def g3197 : Lower 101 449 342 := oneQ 446 g3170 (by decide +kernel)
def g3198 : Lower 102 450 344 := recurrence (by decide) g3196 g3197
def g3199 : Lower 100 449 340 := roof 100 (by decide +kernel)
def g3200 : Deny 102 452 344 2 := finishQ 450 (by decide +kernel) g3199
def g3201 : Deny 102 452 344 1 := stepQ 449 (by decide +kernel) g3197 g3200
def g3202 : Lower 102 452 345 := fire g3198 g3201 (by decide +kernel)
def g3203 : Lower 103 453 347 := recurrence (by decide) g3195 g3202
def g3204 : Deny 106 457 353 3 := finishQ 455 (by decide +kernel) g3203
def g3205 : Lower 104 453 348 := roof 104 (by decide +kernel)
def g3206 : Lower 104 454 349 := recurrence (by decide) g3205 g3203
def g3207 : Deny 106 457 353 2 := stepQ 455 (by decide +kernel) g3206 g3204
def g3208 : Deny 106 457 353 1 := stepQ 454 (by decide +kernel) g3193 g3207
def g3209 : Lower 106 457 354 := fire g3194 g3208 (by decide +kernel)
def g3210 : Lower 107 458 356 := recurrence (by decide) g3191 g3209
def g3211 : Lower 108 459 358 := recurrence (by decide) g3190 g3210
def g3212 : Lower 105 456 351 := roof 105 (by decide +kernel)
def g3213 : Deny 104 456 349 2 := finishQ 453 (by decide +kernel) g3202
def g3214 : Deny 104 456 349 1 := stepQ 453 (by decide +kernel) g3203 g3213
def g3215 : Lower 104 456 350 := fire g3206 g3214 (by decide +kernel)
def g3216 : Lower 105 457 352 := recurrence (by decide) g3212 g3215
def g3217 : Deny 108 461 358 3 := finishQ 459 (by decide +kernel) g3216
def g3218 : Deny 108 461 358 2 := stepQ 458 (by decide +kernel) g3209 g3217
def g3219 : Deny 108 461 358 1 := stepQ 458 (by decide +kernel) g3210 g3218
def g3220 : Lower 108 461 359 := fire g3211 g3219 (by decide +kernel)
def g3221 : Strip 108 461 101 := Strip.last g3189 g3220
def g3222 : Strip 209 562 0 := jump 108 (by decide) g3221
def g3223 : Strip 210 564 0 := bootstrap 117 (by decide +kernel)
def g3224 : Strip 211 567 0 := bootstrap 117 (by decide +kernel)
def g3225 : Strip 212 570 0 := bootstrap 118 (by decide +kernel)
def g3226 : Strip 213 572 0 := bootstrap 118 (by decide +kernel)
def g3227 : Strip 214 575 0 := bootstrap 119 (by decide +kernel)
def g3228 : Strip 215 578 0 := bootstrap 120 (by decide +kernel)
def g3229 : Strip 113 477 103 := bootstrap 113 (by decide +kernel)
def g3230 : Lower 113 475 372 := roof 113 (by decide +kernel)
def g3231 : Lower 112 474 370 := roof 112 (by decide +kernel)
def g3232 : Lower 111 471 367 := roof 111 (by decide +kernel)
def g3233 : Lower 110 470 365 := roof 110 (by decide +kernel)
def g3234 : Lower 109 467 362 := roof 109 (by decide +kernel)
def g3235 : Lower 108 466 360 := roof 108 (by decide +kernel)
def g3236 : Lower 107 463 357 := roof 107 (by decide +kernel)
def g3237 : Lower 106 462 355 := roof 106 (by decide +kernel)
def g3238 : Lower 105 459 352 := roof 105 (by decide +kernel)
def g3239 : Lower 104 458 350 := roof 104 (by decide +kernel)
def g3240 : Lower 103 455 347 := roof 103 (by decide +kernel)
def g3241 : Lower 102 455 346 := oneQ 452 g3202 (by decide +kernel)
def g3242 : Lower 103 456 348 := recurrence (by decide) g3240 g3241
def g3243 : Lower 98 448 336 := roof 98 (by decide +kernel)
def g3244 : Deny 100 451 340 2 := finishQ 449 (by decide +kernel) g3243
def g3245 : Lower 99 445 337 := oneQ 442 g3158 (by decide +kernel)
def g3246 : Lower 99 448 338 := oneQ 445 g3245 (by decide +kernel)
def g3247 : Deny 100 451 340 1 := stepQ 448 (by decide +kernel) g3246 g3244
def g3248 : Lower 100 451 341 := fire g3199 g3247 (by decide +kernel)
def g3249 : Lower 100 454 342 := oneQ 451 g3248 (by decide +kernel)
def g3250 : Deny 103 458 348 3 := finishQ 456 (by decide +kernel) g3249
def g3251 : Lower 101 455 344 := roof 101 (by decide +kernel)
def g3252 : Deny 103 458 348 2 := stepQ 456 (by decide +kernel) g3251 g3250
def g3253 : Deny 103 458 348 1 := stepQ 455 (by decide +kernel) g3241 g3252
def g3254 : Lower 103 458 349 := fire g3242 g3253 (by decide +kernel)
def g3255 : Lower 104 459 351 := recurrence (by decide) g3239 g3254
def g3256 : Lower 105 460 353 := recurrence (by decide) g3238 g3255
def g3257 : Deny 105 462 353 2 := finishQ 459 (by decide +kernel) g3254
def g3258 : Deny 105 462 353 1 := stepQ 459 (by decide +kernel) g3255 g3257
def g3259 : Lower 105 462 354 := fire g3256 g3258 (by decide +kernel)
def g3260 : Lower 106 463 356 := recurrence (by decide) g3237 g3259
def g3261 : Lower 107 464 358 := recurrence (by decide) g3236 g3260
def g3262 : Deny 107 466 358 2 := finishQ 463 (by decide +kernel) g3259
def g3263 : Deny 107 466 358 1 := stepQ 463 (by decide +kernel) g3260 g3262
def g3264 : Lower 107 466 359 := fire g3261 g3263 (by decide +kernel)
def g3265 : Lower 108 467 361 := recurrence (by decide) g3235 g3264
def g3266 : Lower 109 468 363 := recurrence (by decide) g3234 g3265
def g3267 : Deny 109 470 363 2 := finishQ 467 (by decide +kernel) g3264
def g3268 : Deny 109 470 363 1 := stepQ 467 (by decide +kernel) g3265 g3267
def g3269 : Lower 109 470 364 := fire g3266 g3268 (by decide +kernel)
def g3270 : Lower 110 471 366 := recurrence (by decide) g3233 g3269
def g3271 : Lower 111 472 368 := recurrence (by decide) g3232 g3270
def g3272 : Deny 111 474 368 2 := finishQ 471 (by decide +kernel) g3269
def g3273 : Deny 111 474 368 1 := stepQ 471 (by decide +kernel) g3270 g3272
def g3274 : Lower 111 474 369 := fire g3271 g3273 (by decide +kernel)
def g3275 : Lower 112 475 371 := recurrence (by decide) g3231 g3274
def g3276 : Lower 113 476 373 := recurrence (by decide) g3230 g3275
def g3277 : Deny 113 478 373 2 := finishQ 475 (by decide +kernel) g3274
def g3278 : Deny 113 478 373 1 := stepQ 475 (by decide +kernel) g3275 g3277
def g3279 : Lower 113 478 374 := fire g3276 g3278 (by decide +kernel)
def g3280 : Strip 113 478 103 := Strip.last g3229 g3279
def g3281 : Strip 216 581 0 := jump 113 (by decide) g3280
def g3282 : Strip 217 583 0 := bootstrap 121 (by decide +kernel)
def g3283 : Strip 218 586 0 := bootstrap 121 (by decide +kernel)
def g3284 : Strip 114 483 105 := bootstrap 114 (by decide +kernel)
def g3285 : Lower 114 481 376 := roof 114 (by decide +kernel)
def g3286 : Lower 113 480 374 := roof 113 (by decide +kernel)
def g3287 : Lower 112 477 371 := roof 112 (by decide +kernel)
def g3288 : Lower 111 476 369 := roof 111 (by decide +kernel)
def g3289 : Lower 110 473 366 := roof 110 (by decide +kernel)
def g3290 : Lower 109 472 364 := roof 109 (by decide +kernel)
def g3291 : Lower 108 469 361 := roof 108 (by decide +kernel)
def g3292 : Lower 107 468 359 := roof 107 (by decide +kernel)
def g3293 : Lower 106 465 356 := roof 106 (by decide +kernel)
def g3294 : Lower 105 464 354 := roof 105 (by decide +kernel)
def g3295 : Lower 104 461 351 := roof 104 (by decide +kernel)
def g3296 : Lower 103 461 350 := oneQ 458 g3254 (by decide +kernel)
def g3297 : Lower 104 462 352 := recurrence (by decide) g3295 g3296
def g3298 : Lower 101 458 345 := roof 101 (by decide +kernel)
def g3299 : Lower 99 457 341 := roof 99 (by decide +kernel)
def g3300 : Deny 101 460 345 2 := finishQ 458 (by decide +kernel) g3299
def g3301 : Lower 100 457 343 := oneQ 454 g3249 (by decide +kernel)
def g3302 : Deny 101 460 345 1 := stepQ 457 (by decide +kernel) g3301 g3300
def g3303 : Lower 101 460 346 := fire g3298 g3302 (by decide +kernel)
def g3304 : Deny 104 464 352 3 := finishQ 462 (by decide +kernel) g3303
def g3305 : Lower 102 461 348 := roof 102 (by decide +kernel)
def g3306 : Deny 104 464 352 2 := stepQ 462 (by decide +kernel) g3305 g3304
def g3307 : Deny 104 464 352 1 := stepQ 461 (by decide +kernel) g3296 g3306
def g3308 : Lower 104 464 353 := fire g3297 g3307 (by decide +kernel)
def g3309 : Lower 105 465 355 := recurrence (by decide) g3294 g3308
def g3310 : Lower 106 466 357 := recurrence (by decide) g3293 g3309
def g3311 : Deny 106 468 357 2 := finishQ 465 (by decide +kernel) g3308
def g3312 : Deny 106 468 357 1 := stepQ 465 (by decide +kernel) g3309 g3311
def g3313 : Lower 106 468 358 := fire g3310 g3312 (by decide +kernel)
def g3314 : Lower 107 469 360 := recurrence (by decide) g3292 g3313
def g3315 : Lower 108 470 362 := recurrence (by decide) g3291 g3314
def g3316 : Deny 108 472 362 2 := finishQ 469 (by decide +kernel) g3313
def g3317 : Deny 108 472 362 1 := stepQ 469 (by decide +kernel) g3314 g3316
def g3318 : Lower 108 472 363 := fire g3315 g3317 (by decide +kernel)
def g3319 : Lower 109 473 365 := recurrence (by decide) g3290 g3318
def g3320 : Lower 110 474 367 := recurrence (by decide) g3289 g3319
def g3321 : Deny 110 476 367 2 := finishQ 473 (by decide +kernel) g3318
def g3322 : Deny 110 476 367 1 := stepQ 473 (by decide +kernel) g3319 g3321
def g3323 : Lower 110 476 368 := fire g3320 g3322 (by decide +kernel)
def g3324 : Lower 111 477 370 := recurrence (by decide) g3288 g3323
def g3325 : Lower 112 478 372 := recurrence (by decide) g3287 g3324
def g3326 : Deny 112 480 372 2 := finishQ 477 (by decide +kernel) g3323
def g3327 : Deny 112 480 372 1 := stepQ 477 (by decide +kernel) g3324 g3326
def g3328 : Lower 112 480 373 := fire g3325 g3327 (by decide +kernel)
def g3329 : Lower 113 481 375 := recurrence (by decide) g3286 g3328
def g3330 : Lower 114 482 377 := recurrence (by decide) g3285 g3329
def g3331 : Deny 114 484 377 2 := finishQ 481 (by decide +kernel) g3328
def g3332 : Deny 114 484 377 1 := stepQ 481 (by decide +kernel) g3329 g3331
def g3333 : Lower 114 484 378 := fire g3330 g3332 (by decide +kernel)
def g3334 : Strip 114 484 105 := Strip.last g3284 g3333
def g3335 : Strip 219 589 0 := jump 114 (by decide) g3334
def g3336 : Strip 220 591 0 := bootstrap 122 (by decide +kernel)
def g3337 : Strip 221 594 0 := bootstrap 123 (by decide +kernel)
def g3338 : Strip 222 597 0 := bootstrap 124 (by decide +kernel)
def g3339 : Strip 223 599 0 := bootstrap 124 (by decide +kernel)
def g3340 : Strip 224 602 0 := bootstrap 125 (by decide +kernel)
def g3341 : Strip 225 605 0 := bootstrap 125 (by decide +kernel)
def g3342 : Strip 226 607 0 := bootstrap 126 (by decide +kernel)
def g3343 : Strip 227 610 0 := bootstrap 126 (by decide +kernel)
def g3344 : Strip 228 613 0 := bootstrap 127 (by decide +kernel)
def g3345 : Strip 129 515 100 := bootstrap 127 (by decide +kernel)
def g3346 : Lower 129 514 414 := roof 127 (by decide +kernel)
def g3347 : Lower 125 510 406 := roof 125 (by decide +kernel)
def g3348 : Deny 129 516 414 4 := finishQ 513 (by decide +kernel) g3347
def g3349 : Lower 126 511 408 := roof 126 (by decide +kernel)
def g3350 : Deny 129 516 414 3 := stepQ 513 (by decide +kernel) g3349 g3348
def g3351 : Lower 127 512 410 := roof 127 (by decide +kernel)
def g3352 : Deny 129 516 414 2 := stepQ 513 (by decide +kernel) g3351 g3350
def g3353 : Lower 128 513 412 := roof 127 (by decide +kernel)
def g3354 : Deny 129 516 414 1 := stepQ 513 (by decide +kernel) g3353 g3352
def g3355 : Lower 129 516 415 := fire g3346 g3354 (by decide +kernel)
def g3356 : Strip 129 516 100 := Strip.last g3345 g3355
def g3357 : Strip 229 616 0 := jump 129 (by decide) g3356

set_option linter.defProp true
theorem early269 (d : Nat) (lo : 1≤d) (hi : d<230) : Strip d (d+bound269 d) 0 := by
  by_cases range0 : d≤8
  · have t : d=1 ∨ d=2 ∨ d=3 ∨ d=4 ∨ d=5 ∨ d=6 ∨ d=7 ∨ d=8 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g0
    · exact g1
    · exact g2
    · exact g3
    · exact g4
    · exact g5
    · exact g6
    · exact g7
  by_cases range8 : d≤16
  · have t : d=9 ∨ d=10 ∨ d=11 ∨ d=12 ∨ d=13 ∨ d=14 ∨ d=15 ∨ d=16 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g19
    · exact g20
    · exact g21
    · exact g34
    · exact g35
    · exact g41
    · exact g56
    · exact g73
  by_cases range16 : d≤24
  · have t : d=17 ∨ d=18 ∨ d=19 ∨ d=20 ∨ d=21 ∨ d=22 ∨ d=23 ∨ d=24 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g77
    · exact g81
    · exact g95
    · exact g99
    · exact g103
    · exact g119
    · exact g123
    · exact g127
  by_cases range24 : d≤32
  · have t : d=25 ∨ d=26 ∨ d=27 ∨ d=28 ∨ d=29 ∨ d=30 ∨ d=31 ∨ d=32 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g143
    · exact g147
    · exact g151
    · exact g167
    · exact g184
    · exact g191
    · exact g204
    · exact g228
  by_cases range32 : d≤40
  · have t : d=33 ∨ d=34 ∨ d=35 ∨ d=36 ∨ d=37 ∨ d=38 ∨ d=39 ∨ d=40 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g232
    · exact g238
    · exact g254
    · exact g261
    · exact g271
    · exact g287
    · exact g291
    · exact g303
  by_cases range40 : d≤48
  · have t : d=41 ∨ d=42 ∨ d=43 ∨ d=44 ∨ d=45 ∨ d=46 ∨ d=47 ∨ d=48 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g317
    · exact g321
    · exact g327
    · exact g343
    · exact g380
    · exact g386
    · exact g402
    · exact g434
  by_cases range48 : d≤56
  · have t : d=49 ∨ d=50 ∨ d=51 ∨ d=52 ∨ d=53 ∨ d=54 ∨ d=55 ∨ d=56 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g444
    · exact g458
    · exact g485
    · exact g489
    · exact g498
    · exact g524
    · exact g531
    · exact g551
  by_cases range56 : d≤64
  · have t : d=57 ∨ d=58 ∨ d=59 ∨ d=60 ∨ d=61 ∨ d=62 ∨ d=63 ∨ d=64 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g575
    · exact g615
    · exact g623
    · exact g639
    · exact g671
    · exact g675
    · exact g691
    · exact g728
  by_cases range64 : d≤72
  · have t : d=65 ∨ d=66 ∨ d=67 ∨ d=68 ∨ d=69 ∨ d=70 ∨ d=71 ∨ d=72 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g734
    · exact g750
    · exact g781
    · exact g787
    · exact g803
    · exact g827
    · exact g837
    · exact g854
  by_cases range72 : d≤80
  · have t : d=73 ∨ d=74 ∨ d=75 ∨ d=76 ∨ d=77 ∨ d=78 ∨ d=79 ∨ d=80 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g870
    · exact g902
    · exact g906
    · exact g930
    · exact g966
    · exact g972
    · exact g988
    · exact g1020
  by_cases range80 : d≤88
  · have t : d=81 ∨ d=82 ∨ d=83 ∨ d=84 ∨ d=85 ∨ d=86 ∨ d=87 ∨ d=88 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g1026
    · exact g1042
    · exact g1079
    · exact g1087
    · exact g1101
    · exact g1117
    · exact g1157
    · exact g1170
  by_cases range88 : d≤96
  · have t : d=89 ∨ d=90 ∨ d=91 ∨ d=92 ∨ d=93 ∨ d=94 ∨ d=95 ∨ d=96 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g1186
    · exact g1218
    · exact g1222
    · exact g1237
    · exact g1269
    · exact g1275
    · exact g1306
    · exact g1326
  by_cases range96 : d≤104
  · have t : d=97 ∨ d=98 ∨ d=99 ∨ d=100 ∨ d=101 ∨ d=102 ∨ d=103 ∨ d=104 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g1332
    · exact g1346
    · exact g1367
    · exact g1403
    · exact g1413
    · exact g1442
    · exact g1475
    · exact g1485
  by_cases range104 : d≤112
  · have t : d=105 ∨ d=106 ∨ d=107 ∨ d=108 ∨ d=109 ∨ d=110 ∨ d=111 ∨ d=112 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g1501
    · exact g1535
    · exact g1548
    · exact g1562
    · exact g1579
    · exact g1583
    · exact g1589
    · exact g1620
  by_cases range112 : d≤120
  · have t : d=113 ∨ d=114 ∨ d=115 ∨ d=116 ∨ d=117 ∨ d=118 ∨ d=119 ∨ d=120 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g1626
    · exact g1636
    · exact g1676
    · exact g1706
    · exact g1712
    · exact g1734
    · exact g1754
    · exact g1760
  by_cases range120 : d≤128
  · have t : d=121 ∨ d=122 ∨ d=123 ∨ d=124 ∨ d=125 ∨ d=126 ∨ d=127 ∨ d=128 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g1790
    · exact g1810
    · exact g1816
    · exact g1830
    · exact g1854
    · exact g1867
    · exact g1881
    · exact g1905
  by_cases range128 : d≤136
  · have t : d=129 ∨ d=130 ∨ d=131 ∨ d=132 ∨ d=133 ∨ d=134 ∨ d=135 ∨ d=136 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g1929
    · exact g1939
    · exact g1953
    · exact g1969
    · exact g1973
    · exact g1979
    · exact g2017
    · exact g2023
  by_cases range136 : d≤144
  · have t : d=137 ∨ d=138 ∨ d=139 ∨ d=140 ∨ d=141 ∨ d=142 ∨ d=143 ∨ d=144 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g2033
    · exact g2062
    · exact g2068
    · exact g2078
    · exact g2107
    · exact g2113
    · exact g2123
    · exact g2166
  by_cases range144 : d≤152
  · have t : d=145 ∨ d=146 ∨ d=147 ∨ d=148 ∨ d=149 ∨ d=150 ∨ d=151 ∨ d=152 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g2186
    · exact g2192
    · exact g2217
    · exact g2237
    · exact g2243
    · exact g2272
    · exact g2290
    · exact g2296
  by_cases range152 : d≤160
  · have t : d=153 ∨ d=154 ∨ d=155 ∨ d=156 ∨ d=157 ∨ d=158 ∨ d=159 ∨ d=160 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g2310
    · exact g2332
    · exact g2345
    · exact g2362
    · exact g2388
    · exact g2410
    · exact g2420
    · exact g2434
  by_cases range160 : d≤168
  · have t : d=161 ∨ d=162 ∨ d=163 ∨ d=164 ∨ d=165 ∨ d=166 ∨ d=167 ∨ d=168 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g2456
    · exact g2469
    · exact g2483
    · exact g2497
    · exact g2510
    · exact g2514
    · exact g2530
    · exact g2531
  by_cases range168 : d≤176
  · have t : d=169 ∨ d=170 ∨ d=171 ∨ d=172 ∨ d=173 ∨ d=174 ∨ d=175 ∨ d=176 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g2583
    · exact g2593
    · exact g2594
    · exact g2625
    · exact g2635
    · exact g2680
    · exact g2681
    · exact g2694
  by_cases range176 : d≤184
  · have t : d=177 ∨ d=178 ∨ d=179 ∨ d=180 ∨ d=181 ∨ d=182 ∨ d=183 ∨ d=184 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g2723
    · exact g2724
    · exact g2737
    · exact g2774
    · exact g2775
    · exact g2788
    · exact g2798
    · exact g2799
  by_cases range184 : d≤192
  · have t : d=185 ∨ d=186 ∨ d=187 ∨ d=188 ∨ d=189 ∨ d=190 ∨ d=191 ∨ d=192 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g2800
    · exact g2846
    · exact g2878
    · exact g2879
    · exact g2892
    · exact g2938
    · exact g2939
    · exact g2952
  by_cases range192 : d≤200
  · have t : d=193 ∨ d=194 ∨ d=195 ∨ d=196 ∨ d=197 ∨ d=198 ∨ d=199 ∨ d=200 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g2977
    · exact g2978
    · exact g2979
    · exact g3003
    · exact g3004
    · exact g3005
    · exact g3064
    · exact g3085
  by_cases range200 : d≤208
  · have t : d=201 ∨ d=202 ∨ d=203 ∨ d=204 ∨ d=205 ∨ d=206 ∨ d=207 ∨ d=208 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g3086
    · exact g3099
    · exact g3134
    · exact g3135
    · exact g3136
    · exact g3186
    · exact g3187
    · exact g3188
  by_cases range208 : d≤216
  · have t : d=209 ∨ d=210 ∨ d=211 ∨ d=212 ∨ d=213 ∨ d=214 ∨ d=215 ∨ d=216 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g3222
    · exact g3223
    · exact g3224
    · exact g3225
    · exact g3226
    · exact g3227
    · exact g3228
    · exact g3281
  by_cases range216 : d≤224
  · have t : d=217 ∨ d=218 ∨ d=219 ∨ d=220 ∨ d=221 ∨ d=222 ∨ d=223 ∨ d=224 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact g3282
    · exact g3283
    · exact g3335
    · exact g3336
    · exact g3337
    · exact g3338
    · exact g3339
    · exact g3340
  · have t : d=225 ∨ d=226 ∨ d=227 ∨ d=228 ∨ d=229 := by omega
    rcases t with rfl | rfl | rfl | rfl | rfl
    · exact g3341
    · exact g3342
    · exact g3343
    · exact g3344
    · exact g3357

theorem cutoff269 (d n : Nat) (pos : 1≤d) (sp : d<n) (ratio : 100*n≤269*d) :
    Lower d n (n-1) := by
  have z : Strip d (d+bound269 d) 0 := by
    by_cases low : d<230
    · exact early269 d pos low
    exact (long269 d (by omega)).exact (by unfold bound269; omega)
      (by unfold bound269; omega) (by unfold bound269; omega)
  exact z n sp (by unfold bound269; omega)

end BinaryOR.Twins

namespace BinaryOR.Finsets
open Twins Cover

theorem universal269 {d n : Nat} (pos : 1≤d) (sp : d<n) (ratio : 100*n≤269*d) :
    Minimum d n (n-1) := optimality (cutoff269 d n pos sp ratio) (Can.bound Can.scan)

end BinaryOR.Finsets

namespace BinaryOR.Matching
open Bio.group_testing_hu_hwang_wang_cutoff GroupCutoff Finsets

def encode {n : Nat} : DecisionTree n → GroupCutoff.Strategy n
  | .leaf a => .leaf a
  | .node q l r => .test q (encode l) (encode r)

def decode {n : Nat} : GroupCutoff.Strategy n → DecisionTree n
  | .leaf a => .leaf a
  | .test q l r => .node q (decode l) (decode r)

theorem cancel {n : Nat} (s : GroupCutoff.Strategy n) : encode (decode s) = s := by
  induction s <;> simp_all [encode,decode]

theorem cost {n : Nat} (t : DecisionTree n) : (encode t).height = depth t := by
  induction t <;> simp_all [encode,GroupCutoff.Strategy.height,depth,Nat.add_comm]

theorem outcome {n : Nat} (t : DecisionTree n) (A : Finset (Fin n)) :
    (encode t).result A = follow t A := by
  induction t with
  | leaf => rfl
  | node q l r il ir =>
    simp only [encode,GroupCutoff.Strategy.result,follow,Finset.disjoint_iff_inter_eq_empty,
      Finset.inter_comm A q,il,ir]

theorem agree {d n : Nat} (h : Minimum d n (n-1)) : ExactMinimax d n := by
  obtain ⟨⟨s,le,ok⟩,lo⟩ := h
  constructor
  · intro t valid
    rw [← cost]
    exact lo _ (fun A card => by rw [outcome]; exact valid A card)
  refine ⟨decode s,?_,?_⟩
  · intro A card
    rw [← outcome,cancel]
    exact ok A card
  rw [← cost,cancel]
  exact le

theorem through_269 {d n : Nat} (p : 1≤d) (sp : d<n) (r : (n:ℚ) ≤ (269/100)*d) :
    ExactMinimax d n := by
  have t := Rat.mul_le_mul_of_nonneg_right r (by decide : (0:ℚ)≤100)
  have e : (269/100:ℚ)*d*100 = 269*d := by
    rw [Rat.mul_assoc,Rat.mul_comm (d:ℚ),← Rat.mul_assoc]
    rw [Rat.div_mul_cancel (by decide)]
  rw [e] at t
  have z : n*100 ≤ 269*d := by
    apply Rat.natCast_le_natCast.mp
    rw [Rat.natCast_mul,Rat.natCast_mul]
    exact t
  exact agree (universal269 p sp (by omega))

end BinaryOR.Matching

theorem Bio.group_testing_hu_hwang_wang_cutoff.proof : type_of% @Bio.group_testing_hu_hwang_wang_cutoff.statement := by
  exact ⟨269/100,by decide +kernel,by decide +kernel,fun _ _ => BinaryOR.Matching.through_269⟩
~~~
