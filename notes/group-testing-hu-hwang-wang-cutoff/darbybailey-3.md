# Individual testing up to $2.743d-2.7\sqrt d$ by conditioning on the mark count

Darby Bailey with OpenAI Codex, 17 December 2026. Mathematical research note for independent review.

An adaptive OR query on a subset of labels asks whether it contains any mark. Write $M(d,n)$ for minimum worst-case depth to identify an unknown set of exactly $d$ marks among $n$ labels. Let $A_n(p)$ be minimum expected depth for independent marks of probability $p$, requiring zero error on every subset.

**Fixed counts.** For positive integers $d,n$,

$$
d<n\le 2.743d-2.7\sqrt d \quad\Longrightarrow\quad M(d,n)=n-1.
$$

In particular $n\le2.742d$ suffices for $d\ge7{,}290{,}000$ and $d<n$. Every fixed ratio strictly below $2.743$ is covered for sufficiently large $d$.

**Independent marks.** For $p=.257$, $q=1-p=.743$ and $a=(2-q^2)/(1+q)=1447951/1743000$,

$$
an\le A_n(p)\le an+1-a.
$$

**Method.** An exact-count tree can be completed to handle all inputs with little additional cost on inputs of weight at most the target count. To exploit that guarantee, condition the product measure on a count cap. Use the original, uncapped supports in a block potential, but take expectations in the capped law. The changes to the local inequalities are paid only on inputs right at the cap. Their conditional mass is $O(N^{-1/2})$ for the parameters needed on a residual population of size $N$. This gives a square-root transfer cost without a logarithmic factor.

These are sufficient ranges. The optimal cutoff, and any whole interval of optimal Bernoulli rates, remain outside the claims.

## Context

[Riccio and Colbourn](https://doi.org/10.11650/twjm/1500407300) obtained limiting ratio $\log_{3/2}3$. [TheBeems, PR 360](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/360), at commit aba5bf9f1aa217b5696cae07657dc2850f9e2d14, proposes 2.727 for $d\ge10^{15}$ using a product input and diagonal descent. It also discusses limitations of that approach. The count-conditioned argument below changes the transfer. The exact-size problem and small upper counterexamples are discussed at [Left to Solve](https://lefttosolve.com/biology/p/group-testing-hu-hwang-wang-cutoff) and [NickPlaysCrypto, PR 933](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/933).

The Bernoulli argument builds directly on the [13 December scheduled Codex attempt](https://github.com/gokhanmergen/agentic-information-theory/blob/441b6a4b8b23234d07836e7a88950ca663a4e456/attempts/adaptive-group-testing-linear-regime/2026-12-13-codex-scheduled.md) in Gökhan Mergen's [Agentic Information Theory project](https://www.gokhanmergen.com/agentic-information-theory/problems/adaptive-group-testing-linear-regime.html). That public partial result uses disjoint blocks, conditional supports and a common tangent to reach $p=.2645$. We retain that framework and add four shapes with intersecting positive requirements. We allow two different valuations for a positive pair. This covers a query that touches just one singleton block and allows the pair valuation to be reused after further overlapping tests.

Mergen's [15 December preprint](https://www.gokhanmergen.com/agentic-information-theory/papers/unrestricted-pairwise-group-testing.html) states the stronger property of exact pairwise optimality for **every** population size precisely on $1-1/\sqrt{2}\le p\le(3-\sqrt5)/2$. Our smaller parameter concerns the limiting cost per label. The proof below does not require the correctness of the earlier proposed computational bounds.

## 1. A converse under a count cap

Write $h$ for binary entropy in bits and $g=1-h$. Use a finite decision tree that identifies **every subset** on $N$ labels. Remove queries constant on the full support at that node and delete all labels in each negative answer. With independent marks the remaining support is the upward-closed family satisfying all earlier positive pools after these deletions. Call this the full support, including when a cap will be imposed.

Write $X$ for the set of marks, $D_X=|X|$, and let $r$ be a positive integer. Use the product law conditioned on $D_X\le r$. Define

$$
F_r=\Pr_{\rm prod}(D_X\le r),\quad Q=\{D_X=r\},\quad
\beta=\Pr_{\rm prod}(Q)/F_r.
$$

Taking $r=N+1$ recovers the product law with $\beta=0$. In local arguments all probabilities, expectations and entropies use the capped law conditional on reaching the node, unless indicated otherwise. Only nodes of positive capped probability need be considered.

Use the following blocks. A listed pool requires at least one mark. A block is eligible if the full support satisfies all its requirements. Its reference words are exactly the assignments meeting those listed requirements. The letters $x,y,z,w,v$ denote distinct positions. Put $t=.01703$, $u=q/(1+q)$ and

$$
B=a-h(q)+tq,\qquad D=g(u)+tu+(1-u)B.
$$

| Symbol | Labels | Required pools | Base $b$ | Penalty $m$ |
|---|---|---|---:|---:|
| $S$ | $x$ | none | $B$ | .407650 |
| $P$ | $xy$ | $xy$ | $D$ | .241829 |
| $R$ | $xy$ | $xy$ | .012031 | .017 |
| $T$ | $xyz$ | $xyz$ | .032581 | .37 |
| $H$ | $xyzw$ | $xyz,xw$ | .010104 | .33 |
| $K$ | $xyz$ | $xy,xz$ | .029135 | .415 |
| $L$ | $xyzw$ | $xy,xz,yw$ | .038929 | .37 |
| $J$ | $xyz$ | $xy,xz,yz$ | .020 | .30 |

For an eligible block, fix all exterior positions. Its **fibre** consists of every assignment on that block consistent with the full support on this exterior, without applying the cap. The score is the base $b$ minus the penalty $m$ if the fibre is proper, meaning strictly smaller than the reference set. Its expectation is $b-me$ where $e$ is the capped probability of such an exterior.

Maximize the sum of values over disjoint block collections, including the empty collection, and call the maximum $V$. Fix one maximizing collection. A label outside it is denoted by $F$ in the bookkeeping and contributes zero. Set

$$
\Phi=\text{posterior entropy in bits}-t\,\mathbb E[\text{remaining zero count}]+V.
$$

At the root only $S$ blocks are eligible and all their fibres are full, so $V=NB$. At a leaf every remaining bit is one by upward closure and uniqueness on the full support. All eligible blocks have proper fibres there, and $m>b$ for each, so $\Phi=0$.

Let a query contain $k$ remaining labels and have miss probability $y$. Its answer carries $h(y)$ bits and removes $ky$ zeros in expectation. Blocks disjoint from the query retain the same full fibres and scores pointwise since fixing the exterior fixes the answer, including the values of any deleted positions. Keep these blocks in all proposed successor collections.

Put $\lambda=.19,\ \mu=.10$. The central local inequality is

$$
 V-\mathbb E V_{\rm child}
 \le g(y)+kty+\lambda\Pr(Q)+\mu k\Pr(Q,\mathrm{miss}).\tag{1}
$$

It bounds expected potential loss by $1+\lambda\Pr(Q)+\mu k\Pr(Q,\mathrm{miss})$. For $0<c<1$ define

$$
 d_c=1+\log_2(1-c),\qquad \ell_{k,c}=\log_2(c/(1-c))+kt.
$$

Convexity gives $g(y)+kty\ge d_c+\ell_{k,c}y$. Use a single tangent for each query pattern, independent of exterior assignments.

### 1.1. Local configurations

The table specifies all touched blocks and any tested label $F$ outside them, the query, replacements and tangent point. A dash leaves no replacement. A factor $4/5$ means to count only $4/5$ of a block's expected value. This is valid because the maximum also permits omitting that block. Equivalently average two proposed collections with weights $4/5,1/5$. Rows are used up to permutations preserving the individual block requirements. In particular $L$ has two equivalent centres $x,y$ and two equivalent ends $z,w$.

| Touched | Query | Miss | Hit | $c$ |
|---|---|---|---|---:|
| $S(x)$ | $x$ | – | – | .58 |
| $P(xy)$ | $x$ | – | $S(y)$ | $u$ |
| $R(xy)$ | $x$ | – | – | .487750 |
| $T(xyz)$ | $x$ | $P(yz)$ | – | .56 |
| $S(x),S(y)$ | $xy$ | – | $P(xy)$ | $q^2$ |
| $S(x),F(y)$ | $xy$ | – | $R(xy)$ | .490847 |
| $R(xy),S(z)$ | $xz$ | – | $R(xz)$ | .47834 |
| $S(x),S(y),S(z)$ | $xyz$ | – | $T(xyz)$ | .41017 |
| $T(xyz),S(w)$ | $xw$ | $P(yz)$ | $H(xyzw)$ | .41926 |
| $H(xyzw),S(v)$ | $yv$ | $K(xzw)$ | – | .49328 |
| $K(xyz),S(w)$ | $yw$ | $S(z)$ | $L(xyzw)$ | .46354 |
| $K(xyz)$ | $yz$ | – | $J(xyz)$ | .46 |
| $K(xyz)$ | $x$ | – | – | .38 |
| $K(xyz)$ | $y$ | – | – | .60 |
| $H(xyzw)$ | $x$ | – | – | .38 |
| $H(xyzw)$ | $y$ | – | – | .58 |
| $H(xyzw)$ | $w$ | – | – | .55 |
| $L(xyzw)$ | $x$ | – | – | .42 |
| $L(xyzw)$ | $z$ | $P(yw)$ | $(4/5)K(yxw)$ | .50764 |
| $L(xyzw),S(v)$ | $zv$ | $P(yw)$ | – | .38705 |

For instance a hit at $xw$ with $xyz$ already positive leaves both constraints in $H$. A miss at $yv$ then forces both $xz$ and $xw$ positive, giving $K$. Further overlapping hits can lead to the path $L$ or the triangle $J$.

Fix the exterior of all displayed labels. Write $s\le5$ for their number. Their full support $E$ is a nonempty upward-closed family satisfying all old requirements. Let $m_0$ equal $r$ minus the number of exterior marks. Use $E_0,E_1$ for the full miss and hit children. When computing the score of a new block on a word $x$, take its fibre in the corresponding **full** child, retaining any deleted labels as fixed zeros outside the block. Let $\Delta(x)$ be the sum of new scores, with the indicated factor if any, less the sum of old scores. All new blocks are eligible in the relevant child, which both verifiers check.

With $w(x)=p^{|x|}q^{s-|x|}$ and $I_0(x)$ indicating a miss, check for every such $E$ and every nonempty cap restriction

$$
\sum_{\substack{x\in E\\|x|\le m_0}}
 w(x)\left[d_c+\ell_{k,c} I_0(x)+\Delta(x)
 +(\lambda+\mu k I_0(x))\mathbf1_{\{|x|=m_0\}}\right]\ge0.\tag{2}
$$

For $m_0\ge s$ drop even the boundary charge and check once. Dividing by the mass of the capped support and averaging over the exterior proves (1). The proposed collections on each branch are independent of exterior assignments. The true child maximum is at least the proposed value.

There are 2,665 supports and 8,735 rows including caps. Every normalized slack exceeds $.000006$ except two exact equalities at full reference support and no truncation, for $P(xy)$ and $S(x),S(y)$. The first is the definition of $D$. For the second, the entropy of two independent bits obeys

$$
2h(q)=h(q^2)+(1-q^2)h(u)+p h(q).
$$

Indeed inspect their OR, then on a hit the first bit, then if the first bit is marked the second bit. Substitution gives $g(q^2)+2tq^2+(1-q^2)D=2B$.

### 1.2. All remaining queries with at most four labels

Record the symbol and tested subset for each touched block. Count each additional tested position as $F$ with no requirement or value. Enumerate all multisets of these pairs whose tested sizes sum to $k$. A tested subset admitting no zero assignment within the block's reference words would force a hit, so omit it. This includes every informative query, allowing repetitions of the same pattern on distinct blocks.

Select at most two touched blocks. Treat every other queried position separately as a wildcard $F$, even if it belonged to an unselected block. We still pay for all originally touched blocks. This gives an ordered list of groups, consisting of the selected blocks and these wildcard positions. The order may be chosen using the pattern alone.

For group $i$, let $j_i$ be its number of tested positions and $Z_i$ the event that all are zero. Write $\alpha_i$ for the product probability of $Z_i$ conditional on the group's reference requirements, with no cap or other conditions. In particular $\alpha_i=q$ for a wildcard. By upward closure $\alpha_i\le q^{j_i}$, since each bit has probability at most $q$ of being zero given the others in the reference law. Set

$$
 (\gamma_i,\rho_i)=
 \begin{cases}(1-\alpha_i,0)&j_i=1,\\(1,1)&j_i>1.\end{cases}
$$

Fix the group's exterior. Write $E$ for its full fibre and $R_i$ for its reference set. The following conditional bound includes the cost of the cap,

$$
\Pr(Z_i\mid\mathrm{ext})\le
\alpha_i+(q^{j_i}-\alpha_i)\mathbf1_{\{E\ne R_i\}}
+\gamma_i\Pr(Z_i,Q\mid\mathrm{ext})
+\rho_i\Pr(Z_i^c,Q\mid\mathrm{ext}).\tag{3}
$$

Both verifiers check (3) exactly, by summing the product weights for every nonempty upward subset of $R_i$ and each possible cap after exterior conditioning. They omit the boundary charges for the unrestricted case as in (2). This requires only 2,061 rows after symmetry reduction, or 3,218 with raw masks.

Write $w_0=1$, $w_i=w_{i-1}\alpha_i$, $w$ for the last $w_i$, and $v_i=w_{i-1}(q^{j_i}-\alpha_i)$. Let $e_i$ be the probability of a proper fibre for the group. Put

$$
 E_0=\sum_i w_{i-1}\gamma_i,\qquad
 E_i=w_{i-1}\rho_i+\sum_{j>i}w_{j-1}\gamma_j .
$$

Then

$$
 y\le w+\sum_i v_i e_i+E_0\Pr(Q,\mathrm{miss})
 +\sum_i E_i\Pr(Q,\text{last hit group is }i).\tag{4}
$$

Indeed, eliminate groups one at a time from the probability that all groups miss. When applying (3), the requirement that all later groups miss is exterior to the current group. Drop this requirement only in the proper-fibre error term. The main term gains the factor $\alpha_i$. The charge with $\gamma_i$ applies when all groups from $i$ onwards miss, and that with $\rho_i$ when the last hit is precisely $i$. Collecting terms gives (4).

Discard touched blocks on both answers with one option when $k=2$. Each selected $K(xyz)$ testing only one leaf, say $y$, may be replaced on a miss by $S(z)$. A full old fibre with $y=0$ has $x=1$ and permits both values of $z$, so a new proper fibre requires an old proper one. Moreover

$$
 \Pr(\text{new proper},\mathrm{miss})\le q e_i+p\Pr(Q,\mathrm{miss}).
$$

To see this, condition on every bit but the tested leaf. This fixes the old proper-fibre event and every other tested bit in the query. Where the leaf can be zero and is then below the cap, it can also be one by upward closure, giving probability $q$ of a zero. Where zero is forced by the cap, the excess $1-q=p$ is charged on $Q$ and a miss. This argument applies to both replacements simultaneously by addition.

Let $h_*$ be the number of replacements, $b_*=h_*B$, and $m_i'=m_i-qm_S$ for each such $K$. Keep $m_i'=m_i$ otherwise and take it to be zero for wildcards. Set

$$
 s=\min(0,\ell_{k,c}+b_*),\qquad
 L_0=d_c+s w+\sum_i\min(0,m_i'+s v_i)-\sum_{A\ {\rm touched}}b_A.
$$

A sufficient arithmetic test for (1) is

$$
\begin{aligned}
 L_0&>0,\\
 L_0+\lambda+k\mu+sE_0-h_*p m_S&>0,\\
 L_0+\lambda+s\max_i E_i&>0.
\end{aligned}\tag{5}
$$

The new bases add $b_*y$ in expectation. Lower the resulting slope to $s\le0$, apply (4), use $0\le e_i\le1$, and ignore the penalties of unselected old blocks. The three lines correspond to an input below the cap, a saturated miss, and a saturated hit. Taking a weighted average proves the bound.

The first verifier searches $c=i/400$, $100\le i\le201$, and the second searches $c=i/800$, $200\le i\le402$. It suffices to try the wildcards before or after the selected groups and to make all eligible replacements or none. The numbers of remaining patterns for $k=1,2,3,4$ are respectively 2, 90, 546 and 2,498 up to independent symmetries of each block. Without this reduction the counts are 4, 274, 2,576 and 18,363.

### 1.3. Larger queries

For $5\le k\le9$ discard all touched blocks on both answers. The loss is at most $k b_L$ since $b_L$ is the largest base. For $k\ge10$ discard touched blocks on a miss but retain them on a hit. A retained block can incur a new penalty on a hit only when **every** tested marked position lies inside it. Otherwise the exterior already fixes the hit and the fibre is unchanged. Pointwise on a hit, at most one disjoint block is affected. Thus the hit loss for $k\ge10$ is at most $\max_A m_A=.415$.

Use tangent points $.351,.325,.308,.292,.276$ respectively for $k=5,\ldots,9$, and $.257$ thereafter. Write

$$
 A=-1-\log_2 c+k(b_L-t),\qquad
 H=-1-\log_2(1-c)+
 \begin{cases}k b_L&k<10,\\ .415&k\ge10.\end{cases}
$$

These are upper bounds on the loss in excess of the tangent for a miss and a hit. In all cases $H<0$. Condition on the exterior of the query. If a miss is impossible there is nothing to prove. Otherwise the full support is the entire cube by upward closure. Relative to its all-zero word the weight of rank $j$ is $w_j=\binom{k}{j}\tau^j$ with $\tau=p/q$.

For exterior-induced cap zero check $A<\lambda+k\mu$. For cap $1\le m_0<k$ check

$$
 A+H\sum_{j=1}^{m_0} w_j<\lambda w_{m_0},
$$

and for $m_0\ge k$ check the full sum with zero right side. For $k\ge10$ it suffices to include rank one alone when $m_0=1$, and to include ranks one and two with zero right side for all $m_0\ge2$. The three strict inequalities hold at $k=10$ and persist because

$$
 b_L-t<\min\{\mu,(\lambda-H)\tau,-H\tau(1+10\tau)\}.
$$

These are the respective first-difference tests and the last right-hand term only grows when $10$ is replaced by a larger $k$. This completes (1).

### 1.4. Summation and the independent-input rate

Write $T_X$ for path length. Along a saturated path exactly $N-r$ live positions are deleted by misses since no zero survives at a leaf. Telescoping (1) and using zero leaf potential gives

$$
 \Phi_{\rm root}\le\mathbb E T_X+\lambda\mathbb E[T_X\mathbf1_Q]
 +\mu(N-r)\beta.\tag{6}
$$

For the unrestricted product law $r=N+1$, the root potential is $N(h(q)-tq+B)=aN$. This proves $A_N(p)\ge aN$.

For the upper bound, test a pair and on a hit test its first member. If that item is marked, return the other to the fresh population. The unresolved input always has its product law. Expected cost obeys $J_0=0,J_1=1$ and $J_n=2-q^2+pJ_{n-1}+qJ_{n-2}$. The error $J_n-an$ is a convex combination of the last two errors, giving the claimed upper bound.

For $r<N$ the binomial recurrence gives $\mathbb E D_X=Np-p(N-r)\beta$. Indeed $j f_j=(N-j+1)(p/q)f_{j-1}$ for $f_j=\Pr_{\rm prod}(D_X=j)$, and summing to $r$ gives the identity. The entropy is

$$
 Nh(p)+(\mathbb E D_X-Np)\log_2(q/p)+\log_2 F_r.
$$

It follows that $\Phi_{\rm root}=aN+\log_2 F_r-p(N-r)(\log_2(q/p)+t)\beta$. Suppose every input of size at most $r$ has path length at most $C$. If $C\ge aN$ the bound below is immediate. Otherwise apply (6) with $\mathbb E T_X\le C$ and $\mathbb E[T_X\mathbf1_Q]\le aN\beta$. For $r\ge pN$ this gives

$$
 C\ge aN+\log_2 F_r-.528N\beta,\tag{7}
$$

since $N-r\le qN$ and $pq(\log_2(q/p)+t)+\lambda a+\mu q<.528$.

## 2. Transfer to exactly $d$ marks

The following complete-tree argument is a version of [Allemann, 2003, Lemma 2.3](https://publications.rwth-aachen.de/record/59084/files/59084.pdf?version=1). The related at-most-$d$ inequality is due to Hwang, Song and Du (1981). The diagonal descent follows [Hu, Hwang and Wang](https://doi.org/10.1137/0602011), [Leu](https://doi.org/10.1017/S1446181108000175) and the positive-pair simulation in [SpicyTrading, PR 277](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/277). Proofs are included.

### 2.1. Completing a tree

Take an optimal exact-$r$ tree on $N>r>0$ labels and remove constant tests. At each node let $U$ be all labels absent from prior negative tests. Every path remains feasible for some exact input, hence $|U|\ge r$. At a leaf the exact marked set $D_0$ is unique.

If $|U|>r$, no smaller input can be consistent. It could be extended in at least two ways within $U$, preserving every positive answer. Test $U\setminus D_0$. A miss proves $D_0$ correct. A hit implies more than $r$ marks and can be followed by a scan of all $N$ labels.

If $|U|=r$ then $D_0=U$. Let $h$ count labels $i\in U$ for which $U\setminus\{i\}$ also meets all positives. Every other member of $U$ is forced, even with unknown count. Scan those $h$ labels. The test immediately preceding this leaf must have been a miss removing some $j$ from $U_{\rm parent}$, since the exact input becomes unique upon first reaching size $r$. On the hit sibling all $h$ inputs $(U\setminus\{i\})\cup\{j\}$ are feasible. Each test there can separate at most one such input from the others, because to distinguish the missing member a query must avoid $j$ and meet $U$ in exactly one label. Hence for $h>0$ that sibling requires at least $h-1$ tests. The additional $h$ scans fit within $M(r,N)+1$.

The completed tree thus identifies every subset and has depth at most $C=M(r,N)+1$ on every input of size at most $r$. Its depth above this cap is immaterial.

### 2.2. Descent while saving at least one query

Suppose $M(d,n)\le n-2$. A first singleton gives $M(d,n-1)\le M(d,n)-1$ on a miss. Here $n\ge d+2$ since only singleton tests can locate a unique unmarked label.

For a larger first query choose two labels $x,y$ from it and restrict to inputs with at least one of them marked. Its hit subtree has height $h\le M(d,n)-1$. We claim $M(d-1,n-1)\le h-1$. Use one proxy for the pair, giving one member the proxy's bit and marking the other. Until a query touches the pair, either orientation is possible. At first contact choose a touched member as the fixed mark and supply that positive answer for free. Subsequent queries map to the proxy or have a known positive answer. The output projects back.

If contact never occurs, any path shorter than $h$ already suffices. At depth $h-1$ if the final query avoids the pair, no compatible input can have a single mark in it, because swapping the two members would be indistinguishable. Both must be marked. Then every outside label absent from earlier negative tests must also be marked. Otherwise moving one pair mark to that label preserves the prefix and produces the impossible single-pair-mark case. The input is determined and the last query can be omitted. This proves the claim.

Fix an integer $1\le r<d$. Descend on exact-size instances using these two steps until the mark count reaches $r$. No premature stop at one unmarked label is possible since the one-query saving persists. Each singleton step removes one unmarked label and costs one query. Each pair step removes one mark and costs at least two queries. With $U=n-d$ the resulting size $N$ satisfies

$$
r<N\le U+r,\qquad M(r,N)\le N-2-(d-r).
$$

In fact $M(r,N)\ge r$. Fix $r+1$ labels and restrict inputs to all but one of them. Each test can separate at most one of these $r+1$ possibilities from the others. Therefore

$$
 d+2\le N\le U+r,\qquad C=M(r,N)+1\le N-1-(d-r).\tag{8}
$$

### 2.3. The boundary mass

We prove that, for $N\ge2500$ and $pN+p\sqrt N\le r<N$,

$$
 F_r>1/2,\qquad F_r/f_r>.899\sqrt N.\tag{9}
$$

Set $\delta=1/\sqrt N\le.02$ and $b=1.3$. For $x=j\delta\le b$ and $j\ge0$, one has $r-j>0$. The ratio $f_{r-j-1}/f_{r-j}$ increases with $r$. Substituting $pN+p\sqrt N$ into the ratio formula as a real lower bound and using $\ln z\ge1-1/z$ gives

$$
\begin{aligned}
 \delta^{-1}\ln\frac{f_{r-j-1}}{f_{r-j}}
 &\ge\frac{p-x-p\delta}{q(p+\delta(p-x))}\\
 &=\frac{p-x}{pq}
 -\frac{\delta[p+(p-x)^2/p]}{q(p+\delta(p-x))}\\
 &\ge\frac{p-x}{pq}-.03-.45(p-x)^2=G'(x),
\end{aligned}
$$

where

$$
 G(x)=\frac{px-x^2/2}{pq}-.03 x-.15[(x-p)^3+p^3].
$$

The coefficient estimates follow by using $p+.02(p-b)$ in the denominator in place of $p+\delta(p-x)$. The derivative $G'$ decreases on $[0,b]$ and $G(0)=0$. Summing left-endpoint bounds therefore gives

$$
 f_{r-i}/f_r\ge e^{G(i\delta)}
 \qquad(0\le i\le\lfloor b/\delta\rfloor).
$$

The function $e^G$ is unimodal and $G\le p/(2q)<1/5$, giving $e^G<5/4$ by $e^{1/5}\le1/(1-1/5)$. Starting at one, its total upward variation is below $1/4$. On each mesh interval the integral exceeds its left rectangle by at most $\delta$ times the upward variation there. Use the full width $\delta$ for the last rectangle even if the interval ends earlier. Consequently

$$
 \delta F_r/f_r\ge
 \delta\sum_{i=0}^{\lfloor b/\delta\rfloor}e^{G(i\delta)}
 \ge\int_0^b e^{G(x)}\,dx-\delta/4
 >.904-.005=.899.
$$

The integral bound uses the ninth Taylor polynomial of the exponential, a lower bound on the whole real line by the sign of the tenth-order remainder. Both verifiers integrate $\sum_{j=0}^9G(x)^j/j!$ exactly.

Above $r$ the successive mass ratios decrease. A geometric sum gives

$$
 (1-F_r)/f_r\le\frac{p(N-r)}{r-pN+q}\le q\sqrt N<.899\sqrt N.
$$

Hence $1-F_r<F_r$, proving (9).

### 2.4. The range for fixed counts

Assume $d\ge2500$, $U=n-d\le(1+q)d-2.7\sqrt d$ and $M(d,n)\le n-2$. Apply (8) with

$$
 r=\left\lceil pU/q+.53\sqrt d\right\rceil.
$$

Here $1\le r<d$ since $p(1+q)/q+.53/50+1/2500<1$. Then

$$
\begin{aligned}
 d+2\le N&\le U+r\le U/q+.53\sqrt d+1
 <2.346d<1.532^2 d,\\
 r-pN&\ge qr-pU\ge .53q\sqrt d>p\sqrt N.
\end{aligned}
$$

By (9), $N\beta<1.532\sqrt d/.899<1.71\sqrt d$, so (7) implies $C\ge aN-1-.903\sqrt d$. Combining with (8) gives

$$
\begin{aligned}
 d&\le r+(1-a)N+.903\sqrt d\\
 &\le\frac{U}{1+q}+(2-a)(.53\sqrt d+1)+.903\sqrt d.
\end{aligned}
$$

The last step uses $(1+p-a)(1+q)=q$. But $(1+q)((2-a)\cdot.55+.903)<2.7$, a contradiction.

For $1\le d<2500$ the same descent suffices using counting alone. Set

$$
 U_*=\lfloor1.743d\rfloor-\lfloor2.7\sqrt d\rfloor.
$$

Then $U\le U_*$. If $U_*\le1$ a saving is impossible. Otherwise set $r=\lceil U_*/3\rceil$, which satisfies $1\le r<d$. A saving would give $d+2\le N\le U_*+r$ by (8) and

$$
 \binom Nr\le 2^{N-2-d+r}
$$

by leaf counting. The ratio $\binom Nr/2^N$ is unimodal in $N$ with successive ratio $(N+1)/(2(N+1-r))$. Both verifiers check the strict reverse inequality at both endpoints of every nonempty interval. This proves the contradiction for all smaller $d$ as well.

Finally $n-1$ singleton tests always suffice by the known count. This proves the fixed-count assertion.

## Reproduction

Save the code in Appendices A and B as cap.py and cap2.py respectively. Run the following with Python 3.12 and assertions enabled. Both calculations use only the standard library.

~~~sh
python3 -I -B cap.py
python3 -I -B cap2.py
~~~

The first verifier uses integer weights and rational intervals. To enumerate increasing supports it forms the lower and upper slices on the last position and keeps every inclusion of the lower slice in the upper. For each block symbol, permutations preserving the reference set reduce equivalent queried subsets. Logarithms reduce by powers of two to $1\le x\le2$ and bound $\ln x=2\sum_{j\ {\rm odd}} z^j/j$, $z=(x-1)/(x+1)$, through degree 41 with a geometric bound on the remainder. The exact equalities in (2) are checked separately by verifying their normalized coefficients. All decimal parameters are exact.

The second verifier enumerates antichains of minimal words and checks all 2,665 local supports without identifying repeated rows. It also checks the remaining multisets with every actual intersection mask, using a separate tangent grid. Its logarithm routine extracts 64 binary digits by repeated squaring. After normalization into $[1,2)$ the integer enclosure at scale $2^{165}$ is squared with directed rounding. Each comparison with two is checked to be unambiguous. Divide by two and record a one exactly when the square reaches two. The omitted fractional part is below $2^{-64}$, so $B,D$ need upper corrections of at most $2^{-64},2^{-63}$ respectively.

This is a local mathematical argument with two arithmetic implementations. It awaits independent nonauthor review.

## Appendix A. Rational interval verifier

~~~python
"""Exact certificate for a count-conditioned OR converse at p=257/1000.

Run with Python 3.12, assertions enabled. Only integer arithmetic and fractions
enter the verification.
"""
from fractions import Fraction as F
from functools import cache
from math import factorial,comb
from itertools import permutations
@cache
def words(E):
    return tuple(i for i in range(E.bit_length()) if (E>>i)&1)

@cache
def upsets(n):
    if not n:return (0,1)
    half=upsets(n-1)
    return tuple(a | (b<<(1<<(n-1))) for a in half for b in half if not a&~b)
# A block is eligible when all its assignments hit every listed set.
spec={'S':(1,()),'P':(2,(3,)),'T':(3,(7,)),'H':(4,(7,9)),'K':(3,(3,5)),'L':(4,(3,5,10)),'J':(3,(3,5,6)),'R':(2,(3,))}
@cache
def ref(B):
    n,ps=spec[B]
    return sum(1<<x for x in range(1<<n)if all(x&a for a in ps))
@cache
def mass(q,n):
    P=q.denominator-q.numerator
    return tuple(P**x.bit_count()*q.numerator**(n-x.bit_count())for x in range(1<<n))
def W(weights,E):return sum(weights[x]for x in words(E))
@cache
def embeds(n,B,L):
    dim,ps=spec[B]
    assert len(L)==dim and len(set(L))==dim and all(0<=i<n for i in L)
    return sum(1<<x for x in range(1<<n)if (ref(B)>>sum(((x>>j)&1)<<i for i,j in enumerate(L)))&1)
def R(i,j):return ('R',(i,j))
def S(i):return ('S',(i,))
def P(i,j):return ('P',(i,j))
def T(i,j,k):return ('T',(i,j,k))
def H(i,j,k,l):return ('H',(i,j,k,l))
def K(i,j,k):return ('K',(i,j,k))
def L(i,j,k,l):return ('L',(i,j,k,l))
def J(i,j,k):return ('J',(i,j,k))
cuts={
    'SF':(2,3,[S(0)],[],[R(0,1)]),
    'R':(2,1,[R(0,1)],[],[]),
    'RS':(3,5,[R(0,1),S(2)],[],[R(0,2)]),
    'S':(1,1,[S(0)],[],[]),
    'P':(2,1,[P(0,1)],[],[S(1)]),
    'T':(3,1,[T(0,1,2)],[P(1,2)],[]),
    'SS':(2,3,[S(0),S(1)],[],[P(0,1)]),
    'SSS':(3,7,[S(0),S(1),S(2)],[],[T(0,1,2)]),
    'TS':(4,9,[T(0,1,2),S(3)],[P(1,2)],[H(0,1,2,3)]),
    'HS':(5,18,[H(0,1,2,3),S(4)],[K(0,2,3)],[]),
    'KS':(4,10,[K(0,1,2),S(3)],[S(2)],[L(0,1,2,3)]),
    'K2':(3,6,[K(0,1,2)],[],[J(0,1,2)]),
    'Kx':(3,1,[K(0,1,2)],[],[]),
    'Ky':(3,2,[K(0,1,2)],[],[]),
    'Hx':(4,1,[H(0,1,2,3)],[],[]),
    'Hy':(4,2,[H(0,1,2,3)],[],[]),
    'Hw':(4,8,[H(0,1,2,3)],[],[]),
    'Lx':(4,1,[L(0,1,2,3)],[],[]),
    'LS':(5,20,[L(0,1,2,3),S(4)],[P(1,3)],[]),
    'Lz':(4,4,[L(0,1,2,3)],[P(1,3)],[K(1,0,3)]),
}
if not __debug__:raise RuntimeError('assertions required')

class I:
    def __init__(self,a,b=None):
        self.lo=F(a);self.hi=self.lo if b is None else F(b)
        assert self.lo<=self.hi
    def __neg__(s):return I(-s.hi,-s.lo)
    def __add__(s,t):
        t=box(t);return I(s.lo+t.lo,s.hi+t.hi)
    __radd__=__add__
    def __sub__(s,t):return s+-box(t)
    def __rsub__(s,t):return box(t)+-s
    def __mul__(s,t):
        t=box(t);v=[x*y for x in (s.lo,s.hi)for y in (t.lo,t.hi)]
        return I(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(s,t):
        t=box(t);assert t.lo>0
        return s*I(1/t.hi,1/t.lo)
def box(x):return x if isinstance(x,I)else I(x)
def ln01(x):
    assert 1<=x<=2
    u=F(x-1,x+1)
    z=2*sum(u**i/i for i in range(1,42,2))
    return I(z,z+2*u**43/(43*(1-u*u)))
ln2=ln01(F(2))
@cache
def lg(x):
    x=F(x);assert x>0
    a=0
    while x<1:x*=2;a-=1
    while x>2:x/=2;a+=1
    z=ln01(x)/ln2+a
    # Shorten fractions without compromising the enclosure.
    L=10**20
    return I(F(z.lo*L//1,L),F(-((-z.hi*L)//1),L))
def g(y):return 1+y*lg(y)+(1-y)*lg(1-y)
def tangent(k,r):return 1+lg(1-r),lg(r/(1-r))+k*t

q=F('.743');p=1-q;u=q/(1+q);t=F('.01703');a=(2-q*q)/(1+q)
B=a-1+g(q)+t*q
D=g(u)+t*u+(1-u)*B
b=dict(zip('SPTHKLJR',(B,D,*map(F,('.032581','.010104','.029135','.038929','.020','.012031')))))
m=dict(zip('SPTHKLJR',map(F,('.407650','.241829','.37','.33','.415','.37','.30','.017'))))
assert tuple(spec)==tuple(b)
Y=[x for j in spec for x in (b[j],m[j])]
b['F']=m['F']=F(0)
def check(x):assert box(x).lo>F(1,10**10),box(x).lo
for X in spec:
    check(b[X]);check(m[X]-b[X])
    if X!='L':check(b['L']-b[X])
def identity(key,w,z,v):
    V=[F(x,w)for x in v]
    if key=='P':
        assert F(z,w)==u and V[:4]==[1-u,0,-1,0]
    else:
        assert key=='SS'and F(z,w)==q*q and V[:4]==[-2,0,1-q*q,0]
    assert not any(V[4:])
# Canonicalize each touched set by the symmetries of its block.
@cache
def orbit(B,h):
    n=spec[B][0]
    good=[]
    for perm in permutations(range(n)):
        def tr(X):return sum(1<<perm[i]for i in words(X))
        if all(ref(B)>>tr(x)&1 for x in words(ref(B))):
            good.append(tr(h))
    return B,min(good)
def name(key):
    n,tst,old,miss,hit=cuts[key]
    used=0;out=[]
    for B,L in old:
        h=sum(((tst>>i)&1)<<j for j,i in enumerate(L))
        used|=sum(1<<i for i in L)
        out.append(orbit(B,h))
    return tuple(sorted(out+[('F',1)]*(tst&~used).bit_count()))
def touches():
    out={('F',1):q}
    for B,(n,ps)in spec.items():
        w=mass(q,n);d=W(w,ref(B))
        for h in range(1,1<<n):
            Z=sum(1<<x for x in words(ref(B))if not h&x)
            if Z:
                key=orbit(B,h)
                assert out.setdefault(key,F(W(w,Z),d))==F(W(w,Z),d)
    return out
A=touches()
def patterns(k,start=0):
    if not k:yield ()
    labels=sorted(A)
    for j in range(start,len(labels)):
        B,h=labels[j]
        if h.bit_count()<=k:
            for more in patterns(k-h.bit_count(),j):
                yield ((B,h),)+more

rdict={'S':'.58','P':u,'T':'.56','R':'.487750',
       'SS':q*q,'SF':'.490847','RS':'.47834','SSS':'.41017','TS':'.41926',
       'HS':'.49328','KS':'.46354','K2':'.46',
       'Kx':'.38','Ky':'.60','Hx':'.38','Hy':'.58','Hw':'.55',
       'Lx':'.42','Lz':'.50764','LS':'.38705'}
lam=F('.19');mu=F('.10')

def ranks(key):
    n,query,old,miss,hit=cuts[key];k=query.bit_count()
    for col in (old,miss,hit):
        seen=set()
        for B,L in col:
            assert not seen.intersection(L);seen.update(L)
            assert col is not miss or not seen.intersection(words(query))
    positive=sum(1<<i for i in range(1<<n)if i&query)
    wt=mass(q,n)
    for E in upsets(n):
        if not E or any(E&~embeds(n,B,L)for B,L in old):continue
        cost=[[F(0)]*len(Y)for _ in range(n+1)]
        for v,G,col in [(-1,E,old),(1,E&~positive,miss),(1,E&positive,hit)]:
            for B,L in col:
                assert not G&~embeds(n,B,L)
                mul=F(4,5)if key=='Lz'and B=='K'else v
                I=sum(1<<j for j in L)
                cnt={}
                for x in words(G):cnt[x&~I]=cnt.get(x&~I,0)+1
                j=2*list(spec).index(B)
                for x in words(G):
                    row=cost[x.bit_count()];row[j]+=mul*wt[x]
                    if cnt[x&~I]<ref(B).bit_count():row[j+1]-=mul*wt[x]
        w=z=0;coeff=[F(0)]*len(Y)
        for i,row in enumerate(cost):
            C=sum(1<<x for x in words(E)if x.bit_count()==i)
            if not C:continue
            wc=W(wt,C);zc=W(wt,C&~positive)
            w+=wc;z+=zc
            coeff=[a+b for a,b in zip(coeff,row)]
            charge=lam*wc+k*mu*zc if i<n else 0
            yield i==n,w,z,tuple(coeff),charge
def localcheck():
    handled=set();count=0;weighted=0
    for key,r in rdict.items():
        k=cuts[key][1].bit_count()
        sig=name(key);assert sig not in handled;handled.add(sig)
        c,d=tangent(k,F(r));strict=[];equal=0
        raw=list(ranks(key));count+=sum(int(h)for h,*_ in raw);weighted+=len(raw)
        for whole,w,z,v,charge in set(raw):
            value=(c*w+d*z+sum(x*box(y)for x,y in zip(v,Y))+charge)/w
            if whole and key in ('P','SS')and F(z,w)==r:
                identity(key,w,z,v)
                assert value.lo<=0<=value.hi
                equal+=1
            else:
                check(value)
                strict.append(value.lo)
        assert equal==int(key in ('P','SS'))
        print(key,len(raw),'rows including caps, min strict margin times 10^9',min(strict)*10**9//1)
    print('local supports',count,'rows including caps',weighted)
    assert count==2665 and weighted==8735
    return handled

def damage(B,h):
    return (1-A[B,h],0) if h.bit_count()==1 else (1,1)
def pointwise():
    checked=0
    for (B,h),alpha in A.items():
        j=h.bit_count();gamma,rho=damage(B,h)
        assert 0<alpha<=q**j
        n=1 if B=='F'else spec[B][0]
        wt=mass(q,n)
        refset=ref('S'if B=='F'else B)
        for E in upsets(n):
            if not E or E&~refset:continue
            w=z=0
            for i in range(n+1):
                C=sum(1<<x for x in words(E)if x.bit_count()==i)
                if not C:continue
                wc=W(wt,C);zc=sum(wt[x]for x in words(C)if not x&h)
                w+=wc;z+=zc
                term=gamma*zc+rho*(wc-zc)if i<n else 0
                assert z<=w*(alpha if E==refset else q**j)+term
                checked+=1
    print('conditional block rows',checked)

def ordered(groups,allow):
    # Coefficients for no hit and each possible last hit, in group order.
    w=1;errors=[0];extra=[];bonus=debit=0
    for B,h in groups:
        j=h.bit_count();v=w*(q**j-A[B,h]);pen=m[B]
        if allow and (B,h)==('K',2):
            bonus+=box(b['S']).lo
            pen-=q*m['S'];debit+=p*m['S']
        extra.append((pen,v))
        gamma,rho=damage(B,h)
        errors=[e+w*gamma for e in errors]+[w*rho]
        w*=A[B,h]
    return w,extra,bonus,debit,errors[0],max(errors[1:])

def small(handled):
    todo=handled.copy()
    for k in range(1,5):
        lines=[]
        for i in range(100,202):
            c,d=tangent(k,F(i,400));lines.append((c.lo,d.lo))
        @cache
        def cap(groups):
            best=-1
            for allow in (False,True):
                if allow and (k!=2 or ('K',2)not in groups):continue
                w,extra,bonus,debit,neg,pos=ordered(groups,allow)
                for c,d in lines:
                    z=min(0,d+bonus)
                    covered=c+z*w+sum(min(0,pen+z*v)for pen,v in extra)
                    best=max(best,covered+min(0,lam+k*mu+z*neg-debit,lam+z*pos))
            return best
        count=0
        for pat in patterns(k):
            if pat in handled:todo.remove(pat);continue
            price=sum(box(b[B]).hi for B,h in pat)
            ok=False
            for size in range(3):
                for choice in permutations(pat,size):
                    left=k-sum(h.bit_count()for B,h in choice)
                    g=choice+(('F',1),)*left
                    if cap(g)>price or cap(g[::-1])>price:
                        ok=True;break
                if ok:break
            assert ok,pat
            count+=1
        print('size',k,'other patterns',count)
    assert not todo

def large():
    tau=p/q
    for k,r in zip(range(5,11),('.351','.325','.308','.292','.276','.257')):
        c,d=tangent(k,F(r))
        v=-c.lo-d.lo+k*b['L']
        h=-c.lo+(k*b['L']if k<10 else max(m.values()))
        assert h<0 and v<lam+k*mu
        if k<10:
            tot=0
            for i in range(1,k+1):
                rnk=comb(k,i)*tau**i;tot+=rnk
                assert v+h*tot<lam*rnk
            assert v+h*tot<0
        else:
            assert v+h*k*tau<lam*k*tau
            assert v+h*(k*tau+comb(k,2)*tau**2)<0
            assert b['L']-t<min(mu,(lam-h)*tau,-h*tau*(1+k*tau))
    print('large cases passed')

def transfer():
    assert (1+q)*a==2-q*q and (1+p-a)*(1+q)==q
    delta=F('.02');w=F('1.3')
    assert p*(1+q)/q+F('.53')/50+F(1,2500)<1
    assert (1+q)/q<F('2.346')<F('1.532')**2
    assert (F('2.7')/q-F('.53'))*50>1 and F('.53')*q>p*F('1.532')
    assert 2500*delta**2==1 and p>w*delta
    c=delta/(q*(p+delta*(p-w)))
    assert p*c<F('.03') and c/p<F('.45')
    G=[0,1/q-F('.03')-F('.45')*p**2,-1/(2*p*q)+F('.45')*p,-F('.15')]
    assert G[2]<0 and p/(2*q)<F(1,5)
    P=[F(1)];I=0
    for i in range(10):
        I+=sum(t0*w**(j+1)/(j+1)for j,t0 in enumerate(P))/factorial(i)
        Q=[F(0)]*(len(P)+3)
        for j,t0 in enumerate(P):
            for h,y in enumerate(G):Q[h+j]+=t0*y
        P=Q
    assert I>F('.904')
    assert q<F('.899')==F('.904')-F('.25')*delta
    assert F('1.532')/F('.899')<F('1.71')
    assert p*q*(lg(q/p).hi+t)+lam*a+mu*q<F('.528')
    assert F('.528')*F('1.71')<F('.903')
    assert (1+q)*((2-a)*F('.55')+F('.903'))<F('2.7')
    print('transfer passed')
    from math import isqrt
    for d in range(1,2500):
        U=1743*d//1000-isqrt(729*d)//10
        if U<=1:continue
        r=(U+2)//3
        assert 1<=r<d
        if d+2>U+r:continue
        for N in (d+2,U+r):
            assert comb(N,r)>1<<(N-2-d+r)
    print('small d passed')
if __name__=='__main__':
    handled=localcheck();pointwise();small(handled);large();transfer()
~~~

## Appendix B. Independent antichain verifier

~~~python
"""Second exact audit. No imports from the primary verifier."""
from fractions import Fraction as R
from functools import cache
from itertools import combinations,permutations
from math import factorial

if not __debug__:raise RuntimeError('assertions required')

p=R(257,1000);q=1-p
T=R(1703,100000)
a=R(1447951,1743000);u=R(743,1743)
assert (1+q)*a==2-q*q and u==q/(1+q)

@cache
def logarithm(x):
    # Enclose log2 directly by extracting its binary digits with outward
    # integer interval squaring. No transcendental library or power series.
    x=R(x);assert x>0
    h=0
    while x<1:x*=2;h-=1
    while x>=2:x/=2;h+=1
    D=1<<165
    low=x*D//1;high=-((-x*D)//1)
    for _ in range(64):
        low=low*low//D;high=-((-high*high)//D)
        h*=2
        if low>=2*D:
            low//=2;high=(high+1)//2;h+=1
        else:assert high<2*D
    return R(h,1<<64)
def g(x):return 1+x*logarithm(x)+(1-x)*logarithm(1-x)
def planes(k,r):
    return 1+logarithm(1-r),k*T+logarithm(r/(1-r))
loB=a-1+g(q)+q*T
loD=g(u)+u*T+(1-u)*loB
base=dict(S=loB,P=loD,T=R('.032581'),H=R('.010104'),K=R('.029135'),L=R('.038929'),J=R('.020'),R=R('.012031'),F=R(0))
debt=dict(S=R('.407650'),P=R('.241829'),T=R('.37'),H=R('.33'),K=R('.415'),L=R('.37'),J=R('.30'),R=R('.017'),F=R(0))
# log error <= 2^-64. B error <= 2^-64 and D error <= 2^-63.
high={s:x+(R(1,1<<63)if s in 'SP'else 0)for s,x in base.items()}
assert all(0<base[s]<=high[s]<debt[s]for s in 'SPTHKLJR')
assert all(high[s]<base['L']for s in 'SPTHKJR')

def subsets(labels):
    return tuple(frozenset(Q)for j in range(len(labels)+1)for Q in combinations(labels,j))
@cache
def ref(block):
    symbol=block[0];labels=block[1:]
    pools=dict(F=[],S=[],P=[labels],R=[labels],T=[labels],H=[labels[:3],labels[0]+labels[3:]],K=[labels[:2],labels[0]+labels[2:]],L=[labels[:2],labels[::2],labels[1::2]],J=[labels[:2],labels[1:],labels[::2]])[symbol]
    return tuple(x for x in subsets(labels) if all(x.intersection(P)for P in pools))
def upsets(X):
    # Every finite upward set has a unique antichain of minimal words.
    def antichains(A):
        yield ()
        for i,x in enumerate(A):
            for b in antichains([y for y in A[i+1:]if not (x<=y or y<=x)]):
                yield (x,)+b
    for basis in antichains(X):
        if basis:yield frozenset(x for x in X if any(y<=x for y in basis))
def weight(x,labels):return 257**len(x)*743**(len(labels)-len(x))

# Block labels are independent of the integer encodings in the first checker.
rules=[
 ('Sx','x','','','.58'),
 ('Pxy','x','','Sy',u),
 ('Rxy','x','','','.487750'),
 ('Rxy Sz','xz','','Rxz','.47834'),
 ('Txyz','x','Pyz','','.56'),
 ('Sx Sy','xy','','Pxy',q*q),
 ('Sx Fy','xy','','Rxy','.490847'),
 ('Sx Sy Sz','xyz','','Txyz','.41017'),
 ('Txyz Sw','xw','Pyz','Hxyzw','.41926'),
 ('Hxyzw Sv','yv','Kxzw','','.49328'),
 ('Kxyz Sw','yw','Sz','Lxyzw','.46354'),
 ('Kxyz','yz','','Jxyz','.46'),
 ('Kxyz','x','','','.38'),
 ('Kxyz','y','','','.60'),
 ('Hxyzw','x','','','.38'),
 ('Hxyzw','y','','','.58'),
 ('Hxyzw','w','','','.55'),
 ('Lxyzw','x','','','.42'),
 ('Lxyzw','z','Pyw','Kyxw','.50764'),
 ('Lxyzw Sv','zv','Pyw','','.38705')]
lam,mu=R(19,100),R(1,10)
def cut(before,test,on0,on1,r):
    k=len(test);d,l=planes(k,R(r))
    old=before.split()
    letters=''.join(J[1:]for J in old)
    assert set(test)<=set(letters)and len(set(letters))==len(letters)
    valid=tuple(x for x in subsets(letters) if all(x.intersection(J[1:])in ref(J)for J in old))
    for new in (on0.split(),on1.split()):
        support=''.join(J[1:]for J in new)
        assert len(set(support))==len(support)and set(support)<=set(letters)
    assert not set(on0[1:]).intersection(test)
    def score(A,blocks,x,upper):
        score=0
        for J in blocks:
            s=J[0]
            assert x.intersection(J[1:])in ref(J)
            proper=any(x.difference(J[1:])|y not in A for y in ref(J))
            score+=(high if upper else base)[s]-debt[s]*proper
        return score
    minimum=1;tight=0;count=rows=0
    for A in upsets(valid):
        count+=1
        miss=frozenset(x for x in A if x.isdisjoint(test));hit=A-miss
        terms={}
        for x in A:
            plus=score(miss,on0.split(),x,False)if x in miss else score(hit,on1.split(),x,False)*(R(4,5)if on1=='Kyxw'else 1)
            terms[x]=(d+l*(x in miss)+plus-score(A,old,x,True))*weight(x,letters)
        for m in range(min(map(len,A)),len(letters)+1):
            C=[x for x in A if len(x)<=m]
            Z=sum(weight(x,letters)for x in C)
            bonus=sum((lam+k*mu*(x in miss))*weight(x,letters)for x in C if len(x)==m<len(letters))
            slack=(sum(terms[x]for x in C)+bonus)/Z
            if before in ('Pxy','Sx Sy')and len(C)==len(valid):
                assert R(sum(weight(x,letters)for x in miss),Z)==r and -R(1,1<<58)<=slack<=0
                tight+=1
            else:
                assert slack>R(6,10**6),(before,A,m,slack)
                minimum=min(minimum,slack)
            rows+=1
    assert tight==int(before in ('Pxy','Sx Sy'))
    print(before,test,count,'supports',rows,'rows',tight,'identities',minimum*10**9//1,'min strict times 10^9')
    return count,rows
def types():
    # Keep every raw intersection with the queried labels, including
    # symmetric positions. F represents one tested item with no block.
    for block in ('F0','S0','P01','T012','H0123','K012','L0123','J012','R01'):
        W=sum(weight(x,block[1:])for x in ref(block))
        for query in subsets(block[1:]):
            if not query:continue
            w=sum(weight(x,block[1:])for x in ref(block)if x.isdisjoint(query))
            if w:yield block[0],''.join(sorted(query)),R(w,W)
alltypes=sorted(types())
def patterns(k,first=0):
    if k==0:yield ()
    for i in range(first,len(alltypes)):
        s,mask,w=alltypes[i]
        if len(mask)<=k:
            for tail in patterns(k-len(mask),i):
                yield ((s,mask,w),)+tail
def special(k,F):
    syms=''.join(s for s,mask,w in F)
    if k==1:return syms in ('P','S','T','H','K','R','L')
    if k==2:
        if syms in ('SS','RS','ST','FS','K'):return True
        if syms in ('HS','KS'):return F[0][1]in('1','2')
        if syms=='LS':return F[0][1]in('2','3')
    if k==3:return syms=='SSS'
    return False
def single_blocks():
    checked=0
    for s,mask,alpha in alltypes:
        n=dict(F=1,S=1,P=2,R=2,T=3,H=4,K=3,L=4,J=3)[s]
        block=s+'0123'[:n]
        assert 0<alpha<=q**len(mask)
        for A in upsets(ref(block)):
            bound=alpha if A==frozenset(ref(block))else q**len(mask)
            for m in range(min(map(len,A)),n+1):
                diff=0
                for x in A:
                    if len(x)>m:continue
                    miss=x.isdisjoint(mask)
                    err=(1-alpha)*miss if len(mask)==1 else 1
                    diff+=(bound+err*(len(x)==m<n)-miss)*weight(x,block[1:])
                assert diff>=0
                checked+=1
    print(checked,'conditional rows, raw masks')
def discards(k):
    planeset=[planes(k,R(i,800))for i in range(200,403)]
    @cache
    def maxpay(groups):
        from math import prod
        offsets=[prod(x for s,mask,x in groups[:i])for i in range(len(groups))]
        w=prod(x for s,mask,x in groups)
        zeros=[t*(1-x if len(mask)==1 else 1)for t,(s,mask,x)in zip(offsets,groups)]
        ones=[t*int(len(mask)>1)for t,(s,mask,x)in zip(offsets,groups)]
        error0=sum(zeros)
        error1=max(u+sum(zeros[j+1:])for j,u in enumerate(ones))
        Δ=[t*(q**len(mask)-x)for t,(s,mask,x)in zip(offsets,groups)]
        keep=[i for i,(s,mask,x)in enumerate(groups)if k==2 and s=='K'and mask in ('1','2')]
        best=-1
        for use in ([[],keep]if keep else [[]]):
            bounds=[debt[s]-q*debt['S']*(i in use)for i,(s,mask,x)in enumerate(groups)]
            for c,g in planeset:
                slope=min(0,g+len(use)*loB)
                value=c+slope*w-sum(max(0,-slope*v-u)for u,v in zip(bounds,Δ))
                best=max(best,value-max(0,-lam-slope*error1,-lam-mu*k-slope*error0+len(use)*p*debt['S']))
        return best
    handled=0;direct=0
    for F in patterns(k):
        if special(k,F):
            handled+=1;continue
        required=sum(high[s]for s,mask,x in F)
        ok=False
        for n in range(3):
            for c in permutations(F,n):
                extra=(('F','0',q),)*(k-sum(len(mask)for s,mask,x in c))
                if maxpay(c+extra)>required or maxpay(extra+c)>required:
                    ok=True;break
            if ok:break
        assert ok,(k,F)
        direct+=1
    print('k',k,'local patterns',handled,'other patterns',direct)
    assert direct==(4,274,2576,18363)[k-1]
def large():
    for k,c0 in enumerate([351,325,308,292,276,257],5):
        c=R(c0,1000)
        A=k*(base['L']-T)-1-logarithm(c)
        H=(k*base['L']if k<10 else max(debt.values()))-1-logarithm(1-c)
        assert H<0
        total=A;rank=1
        for j in range(0,k+1):
            assert total<rank*(lam+(k*mu if j==0 else 0))
            if j==k:assert total<0
            if k==10 and j==2:assert total<0
            rank=rank*(k-j)*p/(q*(j+1))
            total+=rank*H
    slope=base['L']-T
    assert slope<mu
    assert slope*q+p*(H-lam)<0 and slope*q*q+p*(q+10*p)*H<0
    print('large passed')
def transfer():
    assert 1+p-a==q/(1+q)
    delta=R(1,50);b=R(13,10)
    assert (1+q)*p/q+R(53,5000)+R(1,2500)<1
    assert 1+1/q<R(2346,1000)<R(1532,1000)**2
    assert R(27,10)/q-R(53,100)>delta and 530*q>1532*p
    assert b*delta<p
    denom=q*(p+delta*(p-b))
    assert 100*p*delta<3*denom and 20*delta<9*p*denom
    x=1/q-R(3,100)-9*p**2/20
    y=9*p/20-1/(2*p*q)
    z=-R(3,20)
    assert x>0>y and 5*p<2*q
    value=0
    for i in range(10):
        for j in range(10-i):
            for l in range(10-i-j):
                r=i+2*j+3*l+1
                value+=b**r*x**i*y**j*z**l/(r*factorial(i)*factorial(j)*factorial(l))
    assert value>R(904,1000)
    assert q<R(899,1000)==R(904,1000)-delta/4
    assert 1532<1710*R(899,1000)
    assert p*q*(logarithm(q/p)+R(1,2**64)+T)+lam*a+mu*q<R(528,1000)
    assert 528*171<90300
    assert (1+q)*((2-a)*R(11,20)+R(903,1000))<R(27,10)
    print('transfer passed')
    v=0
    for d in range(1,2500):
        while 100*(v+1)**2<=729*d:v+=1
        U=(1+q)*d//1-v
        if U<2:continue
        r=-(-U//3)
        assert 1<=r<d
        if U+r>=d+2:
            for N in [U+r,d+2]:
                assert factorial(N)>factorial(r)*factorial(N-r)*2**(N+r-d-2)
    print('small d passed')
nums=[cut(*rule)for rule in rules]
assert sum(x for x,y in nums)==2665 and sum(y for x,y in nums)==8735
single_blocks()
for k in range(1,5):discards(k)
large();transfer()
~~~
