# Explicit bounds for the tanglegram crossing deficit by odd part

Darby Bailey with OpenAI Codex · December 17, 2026 · mathematical note for independent review

For the [maximum tanglegram crossing problem](https://lefttosolve.com/biology/p/tanglegram-maximum-crossing-number), let $\gamma(n)$ be the maximum over matched pairs of rooted binary trees of the minimum crossing count over layouts. With independent fair signs define
$$
 \Delta(n)=\tfrac12\binom n2-\gamma(n),\qquad
 \mu(k)=\mathbb E|\epsilon_1+\cdots+\epsilon_k|,\qquad
 \beta=\sum_{j\ge0}\frac{\mu(2^j)}{2^{j+1}}=1.412342429\ldots .
$$
Write $n=2^b m$ with $m$ odd. Use $a=2^{\lfloor b/2\rfloor}$, $N=n^{3/4}$, $X=n^{3/4}m^{1/4}$ and $M=n/\sqrt a$. Thus $M=X$ for even $b$ and $M=2^{1/4}X$ for odd $b$.

**Theorem.** For every positive integer $n$,
$$
 \boxed{10^{-5}M-9N\ \le\ \Delta(n)-\beta n\ \le\ 14X.}
$$
For $m\ge10^{27}$ the lower bound strengthens to $10^{-5}M$. In particular the excess is strictly positive whenever $m>(900000)^4$. These thresholds are sufficient conditions. At several fixed small odd parts, much sharper results hold with the opposite sign.

[Sturdy4days #5595](https://github.com/sturdy4days/left-to-solve-biology/blob/29ea1ed3566769b20e82ab10fba63cc6c274969b/notes/tanglegram-maximum-crossing-number/sturdy4days-14.md) established the order of the excess for sufficiently large odd parts and an all-size upper bound with an unspecified constant. Here both coefficients and the threshold are explicit. Part I treats the lower bound. It doubles the required nonmixed mass at unequal splits and uses a second transfer of the lattice obstruction on the final parent rectangles. Part II treats the construction. A two-index recurrence controls projected counts, and a weighted prefix inequality counts each sign once in the entropy estimate. The parts can be read independently and have separate equation numbers.

**Corollary.** Whenever $2^{84}\mid n$ and $n>10^{27}$,
$$
 2\gamma(n)-\gamma(n-1)-\gamma(n+1)> 6\cdot10^{-6}n.
$$
Indeed the two neighbors are odd and both at least $10^{27}$. Their deficits total at least $2(\beta+10^{-5})n$. The middle deficit is at most $(\beta+14/2^{21})n$. The second difference of $\tfrac12\binom n2$ contributes $-1/2$ in this order, and $2(10^{-5}-14/2^{21})>6.6\cdot10^{-6}$.

The proof requires mathematical review. The two integer replays **python3 lower.py** and **python3 uniform.py** check the numerical estimates, with the latter covering the infinite size range by interval bounds. No exact crossing record or official credit is claimed.

## Part I. Lower bound

The argument follows the development in [sturdy4days #5076](https://github.com/sturdy4days/left-to-solve-biology/blob/40b16205463ad351636451d1b59292bb7a339f99/notes/tanglegram-maximum-crossing-number/sturdy4days-3.md), [#5146](https://github.com/sturdy4days/left-to-solve-biology/blob/890361f512950a73b6ebba7de1da3ee17fc706b3/notes/tanglegram-maximum-crossing-number/sturdy4days-4.md), [#5310](https://github.com/sturdy4days/left-to-solve-biology/blob/9747bf521ee0061fb26378ba77af5e6c670d983f/notes/tanglegram-maximum-crossing-number/sturdy4days-8.md), sturdy4days #5595 linked above, and the quadratic, moving-cut and interpolation arguments of [dotneet #6680](https://github.com/dotneet/left-to-solve-biology/blob/d0712b90224963b217c859787e0db96c3083ef6e/notes/tanglegram-maximum-crossing-number/dotneet-1.md) and [#6715](https://github.com/dotneet/left-to-solve-biology/blob/e2f419bbe90d6d2ad402c6d1f67eb3a4261906d1/notes/tanglegram-maximum-crossing-number/dotneet-2.md). The gcd estimate is from [t-choudhury #130](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/130) and [#323](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/323). We include the local inequalities for standalone review.

### 1. Splits, prices and local bounds

Use the signed formulation of [Czabarka, Liu and Székely](https://doi.org/10.37236/12194). Identify leaves by matching edges. For internal vertices $u,v$ in the opposite trees let $H_{uv}$ be the determinant of the two-by-two table of their child intersections. Every leaf pair is counted once at its two lowest common ancestors and child exchanges negate rows or columns. Thus twice the deficit is the least value of
$$
 G=\max_{\xi,\eta}\xi^{\mathsf T}H\eta
$$
over matched trees, with arbitrary signs $\xi,\eta$ at internal vertices. Fix any instance.

A cut partitions the opposite tree into subtrees called groups. Count the two colors of a split, meaning its two children, in these groups to get nonzero vectors $x,y$, with $z=x+y$ of total mass $s$. In the tree above the groups discard empties and suppress unary vertices. Write $d_j$ for the resulting row of determinants. This keeps all nonzero entries above the cut. Put
$$
 W=\mathbb E\left|\sum_j d_j\epsilon_j\right|,\quad
 V=\sum_j d_j^2,\quad R=V-k,
$$
where $k$ counts mixed pairs, merges of two groups of unit mass with opposite colors. A **triple** is a split of size three with three distinct occupied groups.

Set $c=\sqrt{2/\pi}$, $b_0=2-\sqrt2$, $K=c/b_0$. Use the price from #5076. Interpolate $T$ linearly between values
$$
 T(2^i)=\sum_{j\ge0}2^{-j-1}\mu(2^{i+j}).
$$
For a nonzero vector $w$ of nonnegative counts let $F(w)$ be $\beta\|w\|$ when a single group is occupied, $T(\sum w_i)$ when all occupied groups have unit mass, and $K\|w\|$ otherwise. Norms are Euclidean. The definitions agree at one unit. The estimates
$$
 1.41234<\beta<1.41235,\quad 1.362<K<1.3622,\quad
 .79788<c<.79789
$$
follow from the central binomial formula and the bounds below. For example sum the terms through $j=15$ using $\mu(1)=1$, $\mu(2s)=2s\binom{2s}s/4^s$ and sum the two geometric tail bounds in §2. The relation $2T(2^i)-T(2^{i+1})=\mu(2^i)$ proves concavity by subtracting slopes. Also $T(s)\le K\sqrt s$ for $s\ge2$ by $\mu(2s)\le c\sqrt{2s}$ and concavity of square root. In all cases $F(w)\le\beta\|w\|$.

Write $P=F(x)+F(y)-F(z)$ and $\delta=W-P$. We will prove the following facts.

* For every split $\delta\ge0$. Apart from triples, $R/\sqrt V\le20\delta$ when $V>0$.
* A split with a triple as child has $\delta\ge1/12$.
* Given a subset $J$ of coordinates, let $W_0$ be the fair-sign value after deleting $J$. For independent signs $\zeta_j$, fair outside $J$ and with absolute means at most $\theta\le1/100$ inside, and an arbitrary real shift $w$, put $B=\mathbb E|\sum d_j\zeta_j+w|$. Require $w=0$ if every occupied group has unit mass. Then
$$
 B\ge(1-1.04\theta^2)P+1.04\theta^2 W_0.                         \tag{1}
$$

### 2. Scalar facts for the local bounds

Always $W\ge\sqrt{V/2}$. To see this, expand $|\sum d_j\epsilon_j|$ in products of fair signs. Simultaneous negation removes odd degrees. The sum of squares of coefficients involving $j$ is the mean square half-difference under flipping sign $j$, at most $d_j^2$. Thus twice the variance is at most $V$. Also $B\ge W_0$ by conditioning and symmetry. We have $B\ge(1-\theta)W$ since each sign can be obtained by keeping a fair sign with probability $1-\theta$ and replacing it independently with an appropriate sign otherwise. Given replacement positions and values, symmetry permits discarding the shift and all replacement values. Jensen over the positions proves the bound.

Suppose $V>0$ and $\max d_j^2\le V/2$. Write $T_4=\sum d_j^4$ and $S=\sum_{j\in J}d_j^2$. We use
$$
 \frac B{c\sqrt V}
 \ge 1-\frac{T_4}{4V^2}
       -\theta^2\left(.52\frac S V+16\frac{T_4}{V^2}\right).      \tag{2}
$$
Here is a proof using the integral method of #5076 and #6680. In the first absolute moment integral for the sum divided by $\sqrt V$, replace the real part of the characteristic function by its modulus, discarding the shift. For each nonzero coefficient use weight $d_j^2/V=1/p_j$. The weighted arithmetic mean of the $p_j$-th powers of the factors bounds their product from above. Thus $B/\sqrt V$ is at least the weighted average of $f(p_j,(\mathbb E\zeta_j)^2)$ where
$$
 f(p,u)=\frac2{\pi\sqrt p}\int_0^\infty
           \frac{1-(\cos^2 v+u\sin^2v)^{p/2}}{v^2}\,dv .
$$
This uses $\int_0^\infty (1-\cos(vx))\,dv/v^2=\pi|x|/2$ and a change of variable for each factor.

For $p\ge2$, periodize using $\sum_{k\in\mathbb Z}(v+k\pi)^{-2}=1/\sin^2v$ and integrate by parts to get
$$
 f(p,0)=\frac{2\sqrt p}{\pi}\int_0^{\pi/2}\cos^p v\,dv,\qquad
 c(1-1/(4p))\le f(p,0)\le c .
$$
Indeed $\cos v\le e^{-v^2/2}$ gives the upper and the limit $c$ by scaling. The ratio $f(p+2,0)/f(p,0)=(p+1)/\sqrt{p(p+2)}$ by integration by parts is at most the ratio of $1-1/(4p)$ at $p+2$ and $p$, by squaring. Iterate to the limit. For an even integer $p$ the fair walk attains equality in the modulus and weighted-mean steps, so $\mu(p)=\sqrt p f(p,0)$. Also $\mu(2s-1)=\mu(2s)$ by walk symmetry.

By concavity in $u$ the loss $f(p,0)-f(p,u)$ is at most $cu$. For $p\ge32$ and $0\le u\le10^{-4}$ differentiate the periodized formula. The derivative in absolute value equals
$$
 \frac{\sqrt p}{\pi}\int_0^{\pi/2}
 (1-(1-u)\sin^2 v)^{p/2-1}\,dv
 \le\frac c2\sqrt{\frac{p}{(p-2)(1-u)}}<.52c .
$$
For the Gaussian bound, $\log(1-(1-u)\sin^2 v)+(1-u)v^2\le0$. Its derivative has sign opposite to $\sin v\cos v-v(\cos^2 v+u\sin^2 v)$, whose derivative has the sign of $2(1-u)v\cot v-(1+u)$. This decreases through zero. It suffices to check the two endpoints of the logarithmic inequality, using continuity at $u=0$. Thus the loss is at most $c(.52+16/p)u$ for all $p\ge2$, proving (2).

### 3. Geometry and slack

First consider a parent with some repeated group and neither child supported in a single group. Write $D=\|x\|+\|y\|-\|z\|$. Then $P\le KD$, and
$$
 D^2/b_0^2\le\max(k+R/2,2V/3).                                   \tag{3}
$$
If a nonmixed determinant of magnitude $A$ occurs at a merge with child masses of product at least three, also
$$
 D^2/b_0^2\le\max(k+R/2-A^2/6,3R/4-A^2/4).                       \tag{4}
$$

For a proof let $p=\sum x_i/s\le1/2$ by exchange and $t=1-2p$. The elementary inequality
$$
 (1-t^2/3) D^2 \le 2 b_0^2\|x-pz\|^2
$$
can be seen by fixing $X=\|x\|,Y=\|y\|,p$ and decreasing $\|z\|$ to $\sqrt{X^2+Y^2}$. The ratio $D^2/\|x-pz\|^2$ only increases, by differentiation using $(1-p)X^2+pY^2\ge p(1-p)(X+Y)^2$. At the latter value put $j=(X+Y)/\sqrt{X^2+Y^2}$, $e=(Y-X)/\sqrt{X^2+Y^2}$ and $L=(1+\sqrt2)^2(j-1)^2$. The claim becomes $1-L+(1+L/3)t^2-2jet\ge0$. Its discriminant is nonpositive since $e^2=2-j^2$ and
$$
 3(j+1)^2-2(1+\sqrt2)^2-(1+\sqrt2)^4(j-1)^2\ge0
$$
by concavity and the endpoints $1,\sqrt2$. The proportional case $D=0$ is immediate.

At a merge with masses $l,h$ and centered sums $u,v$ of $x-pz$, the determinant is $hu-lv$. The contributions $-2uv$ telescope to $\|x-pz\|^2$. A mixed pair contributes $2p(1-p)$. For opposite signs $-2uv\le(hu-lv)^2/(2lh)$. When $lh=2$, testing the one and two labels gives a ratio to the squared determinant at most $\max(p(1-p),2p(1-2p))$. An unmixed merge of two unit masses contributes nothing positive. Therefore
$$
 D^2/b_0^2\le
 \frac{(1-t^2)k+\max(1/3,(1-t^2)/2,2t(1-t))R}{1-t^2/3}.
$$
For $k\ge R/2$ bound the maximum by $1/2$ to obtain $k+R/2$. For $k=0$ the ratio is at most $2R/3$ by direct comparison. Interpolate in $k$ up to $R/2$. The selected term of (4) allows subtracting $A^2/6$ from the numerator with the coarser maximum $1/2$. Take the two endpoints in $t^2$.

If one child has singleton support in a repeated parent, $P\le.75W$. Here are details of the small cases. For children $Le_i,le_j$ in the same group use additivity. Otherwise $W=Ll$, and for distinct such groups $P/W\le(\beta-K/\sqrt2)(1/L+1/l)<.75$ since at least one mass exceeds one. For $x=Le_i$ and a child $y$ on several groups, an outside coordinate of mass at least two gives $W\ge2L$ by conditioning on the corresponding path determinant, while $P\le\beta L$. If all $m_0$ outside labels are units, path coefficients are $L$ times sibling masses. Replacing each sibling mass by independent units only decreases $W$ by convexity, so $W\ge L\mu(m_0)$. Also
$$
 P/L\le\beta-K(\|y+Le_i\|-\|y\|)/L.
$$
The quotient increases with $L$ and $y_i$ by convexity. For $m_0=1,2,3\text{–}4,5\text{–}6$ respective lower bounds are $\sqrt5-\sqrt2$, $\min((\sqrt6-\sqrt2)/2,\sqrt6-\sqrt3)$, $\sqrt5-2$, $\sqrt7-\sqrt6$, using repetition. These and $\mu(m_0)\ge35/16$ at $m_0\ge7$ give $P\le.75W$.

Write $A=\max|d_j|$ and $q=A^2/V$ when $V>0$. For a parent with all distinct groups, concavity gives $P\le2T(s/2)-T(s)$, the linear interpolation of $\mu$ on dyadic arguments at $s/2$. For $s\ge4$, $P\le c\sqrt{s/2}$. At $s=2,3$ one has $P=1$ and either all determinants have magnitude at most one, or the triple has one nonzero term of magnitude two. In the former case $W=1$. At $s=2$ this gives $R=0$ and no further geometry is needed.

In the distinct case, if the child sizes differ and $s\ge4$, then $\sum|d_j|\ge s-\gcd(\sum x_i,\sum y_i)\ge2s/3$. In fact at a merge of proportional pairs of counts their gcds add. Otherwise the determinant magnitude is at least the product of their gcds and so pays any decrease in their sum. Telescope from unit groups. For $q\le1/4$, (2) at zero bias yields $W/\sqrt V\ge15c/16$, while $P/\sqrt V\le c\sqrt{3/4}$. For $q>1/4$, $A\ge2$, use $V-\sum|d_j|\ge A^2/2$ to get $P/\sqrt V\le c\sqrt{21/32}$. For $q>1/4$, $A=1$, necessarily $V=3,s=4$. In each case $\delta\ge.05\sqrt V$.

If the two child sizes agree in the distinct case with $s\ge4$, descend from the balanced root through balanced children, stopping at the first splits into children unbalanced in the two colors. At a stop with $j$ labels of each color the determinant magnitude is at least $j$. Stops with $j=1$ are mixed. For $j\ge2$ their squares pay at least $2j$. Hence $s/2\le k+R/2$. For $A\ge3$ we can subtract $A^2/6$ on the right, since a largest determinant either lies strictly below a stop or is at a stop with $j\le A\le A^2/3$. Therefore (3) and, when $A\ge3$, (4) also hold with $P/c$ in place of $D/b_0$ whenever $P\ge0$.

For all cases covered by (3), put $r=R/V$ when $V>0$. We show $\delta\ge .05r\sqrt V$ for $R>0$. The same bound holds with $KD$ replacing $P$ in the repeated case of (3).

* For $r\ge.55$ use $W/\sqrt V\ge1/\sqrt2$ and $P/\sqrt V\le c\sqrt{\max(1-r/2,2/3)}$. Subtraction gives the desired gap by checking $.55$ and $1$, since the gap less $.05r$ is increasing up to $2/3$, then decreasing.
* For $r<.55$, $R\ge2$ and $q\le1/2$, we have $T_4/V^2\le(1-r)/V+r^2\le r(1+r)/2$. Apply (2) at zero bias and use $\sqrt{1-r/2}\le1-r/4-r^2/32$. The gap in units of $\sqrt V$ is at least $cr(1/8-3r/32)\ge.05r$. If $q>1/2$, $A\ge3$ since $4/V>1/2$ would give $r\ge4/7$. Now (4) gives $P/\sqrt V\le c\sqrt{2/3}$.
* If $R=1$, contract all mixed pairs to $(1,1)$. There is one remaining nonzero determinant, of magnitude one. Its children and their sum are primitive. The sum cannot be balanced, since $(1,1)$ would have been mixed. A primitive child cannot arise from a proportional merge, and all branches attached above have the unbalanced ratio of this sum. Thus $k\le1$. In the outstanding case $k=1$, $r=1/2$, the other child at this merge is a single group $(l+1,l)$ up to exchange. It cannot be a balanced distinct parent. For $l\ge1$ use (4) with $A=1$, obtaining $D^2/b_0^2\le4/3$. For $l=0$ repetition requires extra groups proportional to $(2,1)$. If $j\ge1$ is the sum of squares of their multipliers, $D=\sqrt{4j+2}+\sqrt{j+1}-\sqrt{9j+3}$. This decreases by differentiation, and $KD<.55$ at one. This suffices since $W=1$.

For $R=0$, when $k>0$ contraction leaves only proportional merges, so every remaining group is balanced. For distinct groups $s/2=k$ and $P\le\mu(k)=W$ since the even walk means are concave on the even lattice and odd arguments round up. For repeated groups let $j\ge1$ be the sum of squares of their common color counts. Then
$$
 P/K\le D=2\sqrt{k+j}-\sqrt{2k+4j}\le b_0 k/\sqrt{k+1}.
$$
Thus $P\le ck/\sqrt{k+1}\le W$, the last inequality following for $k\ge2$ from §2 and for $k=1$ directly. At $V=0$ the child vectors are proportional throughout and $P\le0$ by the price definition. This completes the first local assertion.

For a triple child the parent in the distinct unequal case has $V\ge3$, so $.05\sqrt V>1/12$. In the distinct equal case $s=6$, $P\le1.25$ and $W\ge\mu(3)=1.5$ by the gcd bound and splitting integer weights into units. For a repeated parent a singleton-support sibling gives $V>0$ and $\delta\ge W/4$. Otherwise $P\le KD-(K\sqrt3-T(3))<KD-.12$, and we proved $W\ge KD$ above, also when $V=0$. This proves the second assertion.

### 4. Interpolation at small bias

We prove (1). If $B\ge P$ we are done since $B\ge W_0$. By the replacement bound in §2, this covers $V=0$, the repeated case with a singleton-support child, distinct unequal splits of size at least four, and $r\ge1/2$ in the cases covered by (3). A triple with a coefficient of magnitude two also has enough slack.

When $w=0$ and all nonzero coefficients have magnitude one, absorb their signs and take biases $\pm\theta$ by separate affinity. Pair opposite biases as far as possible. Each pair has the law of two fair signs whose sum is erased independently to zero with probability $\theta^2$. The remaining biased signs all point the same way. Their absolute sum stochastically dominates the fair one, since its likelihood ratio relative to the fair law is proportional to $\cosh(l\,\operatorname{arctanh}\theta)$ at absolute value $l$. Averaging over the independent symmetric noise gives an even convex function of this sum. Thus replacing these last signs by fair signs only decreases the answer. If there are $k'$ opposite pairs, the loss $\mu(V)-\mu(V-2i)$ from $i$ erasures is convex in integer $i$ since the walk return probabilities decrease on even times. Bound by the chord from 0 to $k'$ and average to get loss at most $\theta^2(W-W_0)$, also true for $k'=0$. This proves (1) since $W\ge P,W_0$.

It remains to consider $r<1/2$, with $R=0$ in a repeated group or $R\ge2$. For $R=0,V=1$ use $P\le c/\sqrt2$ and the replacement bound. Otherwise $q\le1/2$. Put
$$
 P'=\begin{cases}cV/\sqrt{V+1}&R=0,\\ c\sqrt{V-R/2}&R\ge2,\end{cases}
 \quad L=V-P'\sqrt V/c-T_4/(4V),\quad H'=(P'-W_0)\sqrt V/c .
$$
We have $P\le P'$ and by (2) it suffices that
$$
 \theta^2\left[.52(S-2H')+16T_4/V\right]\le L .                 \tag{5}
$$
For $R=0$ use $W_0=\mu(V-S)\le c\sqrt{V-S+1}$ and $P'\ge c\sqrt V(1-1/(2V))$. Thus $S-2H'\le2$. Also $T_4=V$ and $L=V(1-\sqrt{V/(V+1)})-1/4>.11$ for $V\ge2$ by monotonicity.

For $R\ge2$ the bound $T_4/V^2\le3r/4$ gives $L\ge R/16$. We claim $S-2H'\le50R$. If $R\ge.04V$, use $W_0\le\sqrt V$ and $P'\ge c\sqrt{3V/4}$ directly. Otherwise let $l$ be the number of mixed coefficients outside $J$. If $l<V/16$ then $W_0\le\sqrt{l+R}<.321\sqrt V$ and $P'\ge.98c\sqrt V$, giving $S-2H'<0$. In the remaining case the residual is a walk of length $l\ge V/16$ plus independent integer noise of variance $U=V-S-l\le R$. At a fixed integer shift $z$ the increase in expected absolute value is the mean of $(|z|-|x|)_+$ under the walk law at $x$. The largest point mass is at most $c/\sqrt l$ by the central binomial formula. The sum of this tent on either parity lattice is at most $(z^2+1)/2$. Hence
$$
 W_0\le c\sqrt{l+1}+\frac{c(U+1)}{2\sqrt l}
 \le c\sqrt V+\frac c{2\sqrt V}(1-S-U+4(U+1)).
$$
Since $P'\ge c\sqrt V(1-R/(2V))$ this gives $S-2H'\le R+5+3U$. Now (5) follows from $10^{-4}(.52\cdot50+12)<1/16$, finishing the interpolation proof.

### 5. Two cuts with explicit error terms

At a cut with threshold $q\ge1$ the groups are the maximal subtrees of size at most $q$. Vertices above them are high. The other internal vertices are low. Use $i$ for either side, $j$ for its opposite, and $W_u(q)$ for the fair-sign cost of $u$ against the high vertices on $j$. Let $F_i(p,q)$ be the sum of prices of the rows of the intersection table at cuts $p$ on $i$ and $q$ on $j$.

We first prove a convenient quadratic estimate. If a row of mass $s$ is split in proportions $\alpha,1-\alpha$ with $\alpha\le1/2$, the increase in the sum of squared row norms divided by their respective masses is
$$
 Q=\frac{\sum_l z_l^2}{\alpha(1-\alpha)s}
 \le\sqrt{12/s}\ W,                                            \tag{6}
$$
where $z_l=x_l-\alpha(x_l+y_l)$ are centered color counts. The identity follows by expansion. At a merge with centered sums $u,-v$ of opposite sign, $u,v>0$, and child masses $l,h$, the determinant magnitude is $D=hu+lv$. We have
$$
 u^3+v^3-|u-v|^3\le3uv\max(u,v)\le3\alpha(1-\alpha)D^2.
$$
For $u\ge v$ put $w=v/h\le\alpha$. Then $u^2v/D^2\le w/(1+w/(1-\alpha))^2\le\alpha(1-\alpha)^2$ using $u\le(1-\alpha)l$. For $v\ge u$ use $D^2\ge4hl uv$ and $v\le\alpha h$. The other sign configurations incur no positive cost. Telescope to get $\sum |z_l|^3\le3\alpha(1-\alpha)V$. Since $\sum |z_l|\le2\alpha(1-\alpha)s$, Cauchy–Schwarz and $W\ge\sqrt{V/2}$ prove (6).

Set
$$
 t=12\sqrt n,\quad
 B_i=\sqrt{12}\sum_{|u|>t}\frac{W_u(t)}{\sqrt{|u|}},\quad
 B_*=\max_i B_i,\quad H_*=\beta\sqrt{n(t+B_*)},\quad
 X_i(q)=\sum_{t<|u|\le q}W_u(t).
$$
For $q\ge t$, $W_u(q)\le W_u(t)$ by conditioning. At the root the squared row norm divided by mass is at most $q$. Sum (6) and use Cauchy–Schwarz and $F\le\beta\|\cdot\|$ to obtain
$$
 F_i(t,q)\le\beta\sqrt{n(q+B_*)}.
$$
Writing $q=ty^2$, $y\ge1$, this is at most $H_*+\beta\sqrt{nt}(y-1)$ by differentiation.

Suppose $G\le2\beta n+g$ for some real $g$. Telescoping the prices on the low splits on both sides gives
$$
 \sum_{i,u\text{ low at }t}\delta_u\le g+2H_*=:D_*\,,\qquad
 X_i(q)\le g+H_*+F_j(t,q).                                    \tag{7}
$$
Indeed at cuts $q,t$ the two low-against-high rectangles have disjoint signs and their maxima add to at most $G$. Negating the signs of one rectangle on both sides preserves its sum and changes the sign of all remaining terms. Each rectangle gives at least the sum of its fair-sign costs. On the low vertices through $t$ the prices telescope from $\beta$ at a leaf to the frontier prices, leaving the additional $X_i(q)$.

We also have
$$
 X_i(q)\le D_*/\theta+1.04\theta F_j(t,q),\qquad 0<\theta\le.01 . \tag{8}
$$
Pick independent fair high signs on $j$ at threshold $t$ and optimize low signs on $i$ against them. Conditionally pick independent high signs on $i$, fair except on $t<|u|\le q$ where their means of magnitude $\theta$ point toward their row sums against the high signs on $j$. Ties may stay fair. The high-high contribution is $\theta X_i(q)$ in expectation. Optimize the low signs on $j$ last. In each such row the previously fixed low signs give a fixed shift, zero for distinct groups since no opposite low node can meet two of its labels. Apply (1). The fair residual is exactly the one with threshold $q$. Telescoping with thresholds $t,q$ proves (8), dropping a nonpositive term on the right.

Put $z=H_*/N$, $d=D_*/N\ge0$. Then
$$
 z^2\le76+2.78d+.002z.                                        \tag{9}
$$
Indeed $B_i=\sqrt{12/t}\int_1^\infty X_i(ty^2)\,dy/y^2$ by summing the kernel separately for each vertex. Use (7) through $Y=512$ and (8) thereafter with $\theta=.01\sqrt{Y/y}$. Before $Y$ use $F_j(t,q)\le H_*+\beta\sqrt{nt}(y-1)$ and after it use $H_*+\beta\sqrt{nt}\,y$. Dividing the integral by $N$ gives at most
$$
 (1+199/Y)d+
 \beta\sqrt{12}(\log Y-1+1/Y+.0208)+.0208z/(3Y)
 <1.39d+26+.001z .
$$
Now $B_i/\sqrt n$ equals this normalized integral before bounding. Use $\beta^2<2$ to obtain (9).

It suffices to contradict each of the following hypotheses for $g$.

1. $g=2\cdot10^{-5}M-18N$ for any $m$.
2. $g=2\cdot10^{-5}M$ for $m\ge10^{27}$.

In the first case, if $m\le10^{17}$ then $M/N\le(2m)^{1/4}<22000$, giving $0\le d\le2z-17.56$. This contradicts (9) for $z\ge8.78$. Otherwise $z\le9+5\cdot10^{-6} M/N$, since failure would imply $d<6(z-9)$, impossible by (9) at $z\ge9$. In the second case $z\le5\cdot10^{-6}M/N$, since failure would give $z>28$ and $d<6z$, again impossible. Thus in both cases
$$
 m>10^{17},\quad H_*\le.01M,\quad 0\le D_*\le E M,\qquad E=3\cdot10^{-5}.   \tag{10}
$$
For $q\ge n/a$ we therefore have $1.04F_j(t,q)\le1.48\sqrt{n q}$. In (8) choose $\theta=\sqrt{EM/(1.48\sqrt{nq})}<.01$, giving
$$
 X_i(q)\le2.44\sqrt E\, n (q/(a n))^{1/4}.                       \tag{11}
$$

### 6. Unequal large splits

Call a vertex large when its size is at least $S=n/a$. All such vertices are high at $t$ by (10). Let $L$ be the total size of unequal large splits in both trees divided by $n$, allowing multiplicities. Among vertices of size at least $p\ge S$, there are at most $Ln/p$ unequal splits. There are at most $2n/p$ equal splits on either side, by disjointness of their subtrees within each half-open band $[2^k p,2^{k+1}p)$.

Here is a useful counting rule. Assign a pair of high vertices to its smaller endpoint, breaking ties arbitrarily. If every assigned endpoint $u$ has at most $C n/\max(S,|u|)$ potential partners, the sum of absolute determinants on the selected pairs is at most
$$
 14\sqrt{CE}\,n .                                               \tag{12}
$$
Indeed sum the row norms times the square root of this count, using $\sqrt V\le\sqrt2 W$. On each side, by (11),
$$
 \sum_{|u|>t}\sqrt{n/\max(S,|u|)}\,W_u(t)
 =\int_S^\infty X_i(p)\frac{\sqrt n\,dp}{2p^{3/2}}
 \le4.88\sqrt E\,n .
$$
Use both sides and $2\sqrt2\cdot4.88<14$. In particular the absolute mass $A$ between large vertices satisfies
$$
 A\le14\sqrt{(2+L)E}\,n .                                      \tag{13}
$$
For the sum over unequal large columns against high rows, counting both choices of direction, the contribution is at most
$$
 14(\sqrt L+\sqrt{2+L})\sqrt E\,n .                              \tag{14}
$$
In fact if the designated column is the larger endpoint use (12) with $C=L$. If it is the smaller, use $C=2+L$. This permits counting both incidences of a pair of unequal large vertices.

We next estimate the mass on these columns from low rows, excluding mixed pairs. All rows here use the opposite cut $t$. Over both directions,
$$
 Z=\sum_{\text{low nontriples},\,V>0} R/\sqrt V\le20 E M
$$
by §1, (7) and (10). Nontriples with $V\le256a$ have nonmixed absolute mass at most $16\sqrt a Z$ by integrality. Triples contribute at most three apiece. Their parents, when low, have slack at least $1/12$ and can account for at most two triples each. If a triple's parent is high, the triple itself is an entire group at cut $t$.

**Triples at the cut.** To count these remaining triples use the full rows at their parents. A full row of size $s$ has $V\ge s/2$ by the gcd bound, hence fair-sign cost at least $\sqrt s/2$. The sum of full fair-sign costs on each side is at most $G$. Consequently at most $8G/\sqrt t$ such triples occur across both sides, even allowing two per parent. Their mass is at most $24G/\sqrt t$.

For the other nontriples let $X_0$ be the sum of $W_u(t)$ on one side with $256a<|u|\le t$. This interval is available by (10). The sum through $t$ is at most $\beta n+g+H_*$ by the disjoint-rectangle bound and the opposite telescoping price. The sum through $256a$ is at least $\beta n-F_i(256a,t)$. By (6) the cumulative quadratic increase from $t$ to $256a$ is at most $\sqrt{12}X_0/(16\sqrt a)$. Thus $x=X_0/M$ satisfies
$$
 x\le E+\sqrt{.01^2+2\sqrt{12}\,x/16},
$$
so $x<.44$. For a nontriple with $|u|\le256a<V$ we have $k\le128a<V/2$, so $\sqrt V\le2R/\sqrt V$. It follows that on both sides
$$
 \sum_{\text{low nontriples},\,V>256a}\sqrt V
 \le2\sqrt2(.44)M+2Z<1.25M .
$$
There are at most $aL$ unequal large columns. By Cauchy–Schwarz first within a row and then over rows, the nonmixed absolute mass on them from these rows is at most
$$
 \sqrt{aL\,Z\cdot1.25M}\le5\sqrt{LE}\,n .                       \tag{15}
$$

For an unequal split into $x\le y$ leaves the absolute sum on its full column is at least $x+y-\gcd(x,y)$. The mixed pairs coming from low rows are disjoint pairs of labels below this column. An ancestor contributing such a pair has only two labels there and each child has at most one. Every pair consumes one label from each child of the column, so **at most $x$** mixed pairs can occur. Writing $g_0=\gcd(x,y)$, the remaining mass is at least
$$
 y-g_0\ge(x+y)/3
$$
since $y\ge2g_0$ and $x\le y-g_0$.

Since $G<3n$ and $n>10^{17}$, the triple-at-cut contribution is below $.0012 n$. Combining the incidence lower bound with (14), (15), $16\sqrt a Z\le320En$ and the other triple contribution $72EM\le72En$ gives
$$
 L/3\le (19\sqrt L+14\sqrt{2+L})\sqrt E+450E.
$$
At $L=.7$ the right side is smaller than the left, and their ratio decreases thereafter. Therefore $L<.7$ and (13) gives $A<.127n$.

### 7. The lattice contradiction

Put $p=2^{\lfloor(b+1)/2\rfloor}$, $q=2^{\lceil(b+1)/2\rceil}$, so $p,q\le2a$ and $pq=2^{b+1}$. Descend by equal splits to $p$ and $q$ parts on the respective sides, stopping each branch early at its first unequal split. Every internal vertex used or declined has size at least $S$. At least $(1-L)pq$ pairs of tips of the resulting pruned trees reach both target depths. Indeed a stop of size $s$ loses a fraction $s/n$ of the intended tips on its side.

For any two nodes in the pruned trees write $M_{uv}$ for their intersection, $E_{uv}=|u||v|/n$ for its ideal mass, and
$$
 h=n/(pq)=m/2,\qquad D=\sum_{i,j\ {\rm tips}}|M_{ij}-E_{ij}|.
$$
Every pair reaching both depths has ideal mass $h$, a half-integer. We first recall the coarse estimate from #5595, §5, to control the number of small rectangles. Then we use a larger denominator on nearly all pairs.

At a right split $v$ with first child $v_0$, put $f_u=M_{u v_0}/M_{uv}$ for positive masses. At the left root $f=1/2$. When splitting the right column of a left tip $i$, apportion the parent error equally and add the two opposite errors of magnitude $M_{iv}|f_i-1/2|$. Thus
$$
 D\le 2\sum_{v\ {\rm internal}}\sum_{i\ {\rm left\ tip}}
          M_{iv}|f_i-1/2|.                                    \tag{16}
$$
Use the same inequality for any subset of tip pairs on the left side of (16), keeping on the right only $(i,v)$ with at least one selected descendant pair. This follows by summing the absolute values of the inherited error terms down the tree. At a left split $u$ with $M_{uv}>0$,
$$
 \sum_{w\ {\rm child\ of}\ u} M_{wv}|f_w-f_u|
       =2|H_{uv}|/M_{uv}                                      \tag{17}
$$
by clearing denominators. Zero weights are omitted.

For the coarse bound telescope down the left tree at each $v$ until a tip or the first $M_{uv}<h/4$. At such a stop the remaining weighted changes directly from $f_u$ to the tips cost at most $M_{uv}$. When $v$ has depth $e$, we have $E_{uv}\ge h q/2^e$, so
$$
 M_{uv}\le \frac{2^e}{3q}|M_{uv}-E_{uv}|.
$$
At fixed $e$ the stopped rectangles are disjoint and their absolute discrepancies sum to at most $D$. Combining (16), (17) and $\sum_{e<\log_2 q}2^e<q$ gives
$$
 D\le16A/h+2D/3,\qquad D\le48A/h<7pq .
$$

If $p=1$ then the right root cannot have an equal split, contrary to $L<.7$. Otherwise at each pair reaching both depths inspect the rectangle of the two parents. It has ideal mass $4h$. Call the pair bad if that rectangle has actual mass below $7h/2$. The distinct inspected rectangles are disjoint, each covers four tip pairs, and each bad one costs at least $h/2$ in $D$. Hence fewer than $8D/h<56pq/h$ tip pairs are bad.

Keep only the good pairs reaching both depths. Their contribution to $D$ is at least
$$
 \tfrac12(1-L-56/h)pq .
$$
In (16) restricted to these pairs, telescope each retained left-tip difference all the way down by (17). Every traversed internal rectangle contains the parent rectangle of some good pair and thus has mass at least $7h/2$. The sum of retained weights below any left child is bounded by its full intersection mass. Consequently the same contribution is at most $4A/(7h/2)$. This forces
$$
 A\ge\tfrac7{16}(1-L-56/h)n>.131n ,
$$
contradicting $A<.127n$. Both hypotheses of §5 are excluded. This proves the theorem.

## Part II. Upper bound

We use the signed formulation of [Czabarka, Liu and Székely](https://doi.org/10.37236/12194), prefix tables of [woud420 #294](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/294), rounding and collision estimates of [npnelson #291](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/291) and [woud420 #301](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/301), and the divisibility tree in [sturdy4days #5146, §§4–7](https://github.com/sturdy4days/left-to-solve-biology/blob/890361f512950a73b6ebba7de1da3ee17fc706b3/notes/tanglegram-maximum-crossing-number/sturdy4days-4.md), with a later cutoff. In particular the construction in §1 and the collision bound in §3 are prior work. The additional steps are a two-index recursion for projected counts, a weighted prefix argument charging the entropy of each sign once, and integer estimates over all sizes. We include the necessary proofs.

### 1. The construction

At two internal vertices $u,v$ identify leaves by their matched edge and form the determinant $H_{uv}$ of the two-by-two table of child intersections. Every leaf pair contributes once, at its two lowest common ancestors. The largest signed sum $G=\max_{x,y} x^{\mathsf T}Hy$ over signs at internal vertices is therefore $\binom n2$ minus twice the minimum crossing count. It suffices to construct a random example with a suitable upper bound on $\mathbb E G$.

Put $a=2^{\lfloor b/2\rfloor}$, $c=2^{\lceil b/2\rceil}$, so $n=acm$, and normalize by
$$
 X=m(ac)^{3/4}=n^{3/4}m^{1/4}.
$$
Take perfect binary tops with $a,c$ groups respectively. Within each group put the same middle tree with $m$ tips. Each tip is replaced by a perfect bundle of leaves, one to every group on the opposite side. In each pair of groups, called a cell, use a bijection between the $m$ tips on either side to determine which of the designated leaves to match. The order of the opposite group labels within each bundle is free. All determinants outside middle against middle and the two top against opposite bundle parts vanish. Indeed top intersections with tops or middles have proportional margins by uniformity, and a bundle contains only one leaf destined for a given opposite group.

For a top of size $g=2^k$ assign each label $x$ to an address $y$ in each opposite bundle by
$$
 y_{t+1}=x_{d+1}\mathbin{\rm xor}h(x_{1:d},y_{1:t}),\qquad d+t=k-1.
$$
Each bundle has its own arbitrary bit tables. Complementary prefix lengths summing to $k$ specify a unique label, by reading the equations backwards. For depth sums below $k-1$ the four counts are equal and above $k-1$ there is at most one match. At equality each determinant is an arbitrary sign. The resulting sign rectangles have $r=2^d$ rows and $w=n/(2r)$ columns.

Use independent fair signs. For each fixed row choice, optimizing the columns gives mean $w\mu(r)$, and changing one entry changes the optimized sum by at most two. The bounded differences exponential moment estimate is $\exp(\lambda^2rw/2)$ above this mean, by applying Hoeffding's lemma to the successive exposure martingale. Taking a sum of these bounds over the $2^r$ row choices and optimizing $\lambda>0$ bounds the expected maximum by
$$
 w\mu(r)+r\sqrt{2w\log 2}.
$$
Here and below $\log$ is natural. The excess terms sum to at most $(1+\sqrt2)\sqrt{ng\log 2}$. The omitted tail of the reference sum is at least $1.24n/\sqrt g$. In fact $\mu(2s)=2s\binom{2s}s/4^s$ by telescoping the binomial sum. Its ratio to $\sqrt{2s}$ increases with $s$, by squaring consecutive ratios. Thus $\mu(g2^j)/\sqrt{g2^j}$ is at least $1/\sqrt2$ for $j=0,1$ and at least $3/4$ for $j\ge2$. Summing with weights $2^{-1-j/2}$ gives the assertion, also for $g=1$.

Consequently the contribution of the two outer parts to $(\mathbb E G/2-\beta n)/X$ is at most
$$
 \tau(-1.24+2.012/\sqrt m),\qquad
 \tau=\frac{\sqrt a+\sqrt c}{2(ac)^{1/4}}\in[1,1.016].                 \tag{1}
$$
For $m=1$ this already suffices. Assume $m\ge3$.

### 2. The middle tree and the projected errors

Choose $h$ so $x=m/4^h\in[5/4,5)$. At depth $j<h$ take the first child size to be the nearest multiple of $2^{j+1}$ to half the parent size, choosing either in ties. After that split evenly to within one. We may continue below leaves for counting, splitting a singleton into a singleton and an empty set, and an empty set into two empty sets. These extra splits have zero determinants.

Denote by $s_v$ the size of a vertex. Up to depth $j\le h$,
$$
 |s_v-m2^{-j}| \le (2/3)2^j .
$$
The previous error is halved and the next rounding adds at most $2^{j-1}$. This proves positivity of the children through depth $h$. After that, at distance $r$ below a vertex of size $s$, descendant sizes are floors or ceilings of $s2^{-r}$. All internal depths are therefore at most $2h+2$.

Within each cell independently form the intersection counts $N_{uv}$. A count at either root is prescribed by the opposite size. At an internal pair with $N=N_{uv}>0$ the first-child margins $A=N_{u_0 v}$ and $B=N_{uv_0}$ are already known if pairs are processed by increasing depth sum. Round $AB/N$ to the adjacent integers with that mean by fresh randomness, obtaining $Z=N_{u_0 v_0}$. Use $A-Z,B-Z,N-A-B+Z$ for the other counts. Both roundings are feasible since the mean is in the integral feasible interval. Empty counts use zeros. All margins agree, and terminal counts define an actual bijection. The determinant $NZ-AB$ is conditionally centered. Call the pair **active** when $AB/N$ is nonintegral. Its conditional range length is $N$ if active, zero otherwise.

For depths $d,e$ in one cell put
$$
 K_{d,e}=2^{-d-e}\sum_{u,v}\mathbb E|N_{uv}-s_v 2^{-d}|.
$$
Then $K_{0,e}=0$, $K_{d,0}\le 2^{d-1}$ for $d\ge1$, and
$$
 K_{d,e}\le
 \tfrac12\big(K_{d-1,e}+K_{d,e-1}+
 \min(1,2^{d-1-e+2(e-h)_+})\big),\quad d,e\ge1.                 \tag{2}
$$
For the root bound average each sibling pair. The mean absolute deviation is the larger of half the parent error in absolute value and the new rounding error.

To prove the recursion, first note that the fraction at depth $e$ with $2^d\nmid s_v$ is at most the minimum in (2). Up to depth $h$ there are at most $2^{d-1}$ failures. Indeed from depth $d-1$ onward the first child is divisible and only failures can pass a failure to the second child. Below $h$, use the same count at depth $h$ for divisibility by $2^{d+e-h}$.

Take a left parent $p$ and right parent $q$ at depths $d-1,e-1$. Fix a right child $v$ of $q$, write $Y=N_{pv}$ and $t=s_v 2^{-d}$. Given the margins at $(p,q)$, the first left child's count $z$ at $v$ is adjacent rounding of $\alpha Y$ with $\alpha=N_{p_0q}/N_{pq}$, using zero if the denominator vanishes. Its two left-child errors sum to
$$
 |z-t|+|Y-z-t|=\max(|2z-Y|,|Y-2t|).
$$
When $t$ is integral, the function is linear between consecutive integers. Otherwise the interpolation error is at most one, since each absolute value contributes at most $1/2$. Hence the conditional mean is at most
$$
 |2\alpha-1|Y + |Y-2t| + {\bf1}_{2^d\nmid s_v}.
$$
Over the two right children the first terms add to $|2N_{p_0q}-N_{pq}|$, bounded by the two errors at $(p_0,q),(p_1,q)$. Summing and normalizing gives (2).

For $d\le e$ let $P_{de}$ bound the average probability of activity. We may take
$$
 P_{de}=\min\left(1,K_{d+1,e}+K_{d,e+1}+
 \begin{cases}
  2^{d-e}&e<h,\\
  2^{d+1+e-2h}&e\ge h .
 \end{cases}\right).                                             \tag{3}
$$
The last term covers right parents with some child size indivisible by $2^{d+1}$. Before $h$ the first child is divisible. From $h$ onward count ancestors at $h$ failing divisibility by $2^{d+2+e-h}$.

At any remaining pair the two child targets for $A,N-A$ are the same integer and those for $B,N-B$ are even integers. For odd $N$ each pair of errors has sum at least one. For even $N$, if $A\ne N/2$ the first sum is at least two. Otherwise activity requires odd $B$, giving at least two in the second sum. Divide by two and average to obtain (3). All estimates apply to transposed pairs too.

### 3. Second moments of the active pairs

At depth $j$ put $t_j=2^j/m$, $i=\min(j,h)$,
$$
 A_j=\frac{4\cdot16^i}{15m^2},\qquad
 B_j=\frac{2\cdot4^i}{3m}.
$$
The following are upper bounds for, respectively, $2^j m^{-2}\sum (s_v)_2$, the maximum of $2^j s_v/m$, and the fraction of internal vertices. Write $(s)_2=s(s-1)$.
$$
\begin{aligned}
 R_j&=1+A_j+\min(0,{\bf1}_{j>h}t_j^2/4-t_j),\\
 M_j&=1+B_j+{\bf1}_{j>h}t_j,\\
 I_j&=\begin{cases}
       1&j\le h,\\
       \min(1,1/(2t_j),((x+2/3)2^{2h-j}-1)_+)&j>h .
       \end{cases}
\end{aligned}                                                       \tag{4}
$$
For $R_j$ sample a uniform depth-$j$ position. Up to $h$, the variance of its size is at most one quarter the preceding variance plus $4^{j-1}$. Multiply by $t_j^2$ to get a bound of $A_j$ on the normalized variance. Below $h$ the residual conditional variance of an even split into descendants is at most $1/4$. Further, rounding a nonnegative number to its adjacent integers at that mean has second factorial moment at most the square of its mean. The two estimates give the minimum in $R_j$. The maximum size follows from §2. An internal position needs at least two leaves, and among the evenly split descendants the fraction internal is at most the excess of their mean size above one, or zero when the mean is smaller. This proves (4).

The collision estimate is
$$
 \mathbb E(N_{uv})_2\le (s_u)_2(s_v)_2/(m)_2,\qquad
 \mathbb E N_{uv}=s_us_v/m.
$$
For clarity one may first expose full right-side profiles in order of increasing left depth, using increasing right depths within each. This has the same law since only ancestor margins matter. Given a left parent's profile, a left child holding $A$ of its parent's $N$ items at a right vertex receives an adjacent rounding with mean $AB/N$ at the right child of parental count $B$. This minimizes the second factorial moment among integer laws with that mean, by convexity. Drawing $A$ items without replacement would give $(A)_2(B)_2/(N)_2$. For $N<2$ descendant factorials vanish. Thus the ratios telescope down the right tree, then down successive left depths, proving the inequality. Means telescope exactly.

Now average over a uniform pair of positions and the construction, with $d\le e$. Set
$$
 r=2^{d+e}/m,\quad Y=rN_{uv},\quad Q=R_dR_e\,m/(m-1),\quad V=Q+r-1 .
$$
Then $\mathbb E Y=1$, $\mathbb E Y^2\le Q+r$ and $\operatorname{Var}Y\le V$. For the activity event $F$ take the following upper bound $U_{de}$ on $\mathbb E[Y^2{\bf1}_F]$. Use the minimum of
$$
 \begin{split}
 2Q,\qquad Q+r,\qquad
 (M_dM_e\sqrt{P_{de}}+\sqrt r)^2,\qquad
 \big(\sqrt{P_{de}}+\sqrt{V(1-P_{de})}\big)^2 .
 \end{split}                                                     \tag{5}
$$
Only include the last term if $P_{de}(1+V)\le1$. The first bound uses $N^2\le2(N)_2$ on active pairs. For the third, the conditional mean of $Y$ given the positions is at most $M_dM_e$, and the residual has second moment at most $r$, by the collision bound and $(s_u)_2(s_v)_2/(m)_2\le(s_us_v/m)^2$. Apply the triangle inequality in $L^2$.

For the last bound let $p=\mathbb P(F)$. Cauchy–Schwarz on the centered variables bounds $\mathbb E[Y{\bf1}_{F^c}]$ below by $1-p-\sqrt{Vp(1-p)}$. This is nonnegative in the specified range. Square, divide by $1-p$ and subtract from $1+V$ to get the last expression at $p$, increasing up to $p=1/(1+V)$. The endpoint $p=1$ is immediate.

### 4. Counting each sign once

In the middle matrix group entries by $e$, the larger of their two depths. Call this group shell $e$. Let $L_e$ count the internal signs introduced at this depth on both sides. Let $Z_e$ sum $N_{uv}^2$ over active pairs in the shell, across all cells. Then
$$
 L_e\le(a+c)2^e I_e,\quad
 \mathbb E Z_e\le 2acm^2\,2^{-e}T_e,\qquad
 T_e=\sum_{0\le d\le e}2^{-d-{\bf1}_{d=e}} U_{de}.                    \tag{6}
$$
The diagonal contributes only once.

Here is the prefix inequality. For any nondecreasing sequence of positive weights $\lambda_e$,
$$
 \mathbb E G_{\rm mid}
 \le\sum_e\left(\frac{L_e\log 2}{\lambda_e}
                    +\frac{\lambda_e\mathbb E Z_e}{8}\right).      \tag{7}
$$
Indeed, for fixed signs let $S_e$ be the signed sum over shell $e$. For each prefix ending at $k$ the exponential of
$$
 \sum_{e\le k}\left(\lambda_e S_e-\lambda_e^2Z_e/8\right)
$$
has expectation at most one. Expose in the actual rounding order, applying conditional Hoeffding at each pair. Activity and $N$ are known before that rounding. Pairs outside the prefix use weight zero. The signs do not affect $Z_e$. Maximizing over the prefix signs, bounding a maximum of exponentials by their sum, then using Jensen gives
$$
 \mathbb E\max\sum_{e\le k}\lambda_e S_e
 \le \sum_{e\le k}(L_e\log 2+\lambda_e^2\mathbb E Z_e/8).
$$
Multiply by $1/\lambda_k-1/\lambda_{k+1}$, interpreting the last reciprocal after the sequence as zero, and sum in $k$. For one common optimizing sign choice the left side before separate maximization telescopes to its total score. This proves (7).

For a range of consecutive shells, the same argument charges all earlier signs at the first shell, with no earlier $Z$ cost. Separate ranges may be maximized separately and added. In particular a single shell may use $2^{e+1}(a+c)$ signs in place of $L_e$.

For calculation pool consecutive shells into intervals $J$ and put
$$
 A_J=\sum_{e\in J}2^e I_e,\qquad
 B_J=\sum_{e\in J}2^{-e} T_e,\qquad
 W_*=\sqrt{\log 2/2}\sum_J\sqrt{A_J B_J}.                          \tag{8}
$$
For a range starting at $s>0$ add $2^s$ to its first $A$ to charge all earlier signs. Start with singletons. Whenever consecutive ratios $A_J/B_J$ decrease, pool those intervals by adding their totals, until the ratios are nondecreasing. Empty terminal shells may be discarded. Choosing the constant minimizer of (7) within each pool now respects the ordering, since it is proportional to $\sqrt{A_J/B_J}$. Dividing by $2X$ gives
$$
 \mathbb E G_{\rm mid}/(2X)
 \le \sqrt{\frac{a+c}{2\sqrt{ac}}}\ W_*\le1.03 W_* .               \tag{9}
$$
With multiple ranges use the sum of their $W_*$.

### 5. Two estimates for arbitrarily large sizes

The included integer check handles $4\le h<64$ directly. For $h\ge64$ use early shells $0\le e\le55$ and late shells $-36\le j=e-2h\le2$. Between these ranges bound each shell separately.

To bound (3) away from the early range, (2) gives
$$
 K_{d,e}\le 2^{d-1}\big(3(2/3)^e-2\cdot2^{-e}\big)
       +\tfrac12\big(2^d-(2/3)^d\big)\,2^{e-2h}.                    \tag{10}
$$
Indeed replace the source inside the parentheses of (2) by $2^{d-1-e}+2^{d-1+e-2h}$. Substitution of the two summands gives equality for their respective sources, and the boundary values dominate. Consequently for all $e\ge d$,
$$
 P_{de}\le 4\cdot2^d(2/3)^e+
        \left(4-\frac4{3^{d+1}}\right)2^{d+e-2h}.                 \tag{11}
$$
The negative terms from the first part of (10) absorb $2^{d-e}$ before $h$.

For the intervening shells let $D'=2h-e\ge37$. Here $M_d,M_e<1.54$, $2Q<3$. For $d\le\min(D',e)$ use the third bound in (5), then the triangle inequality in the sum of squares over $d$ with weights $2^{-d}$. In the first term of (11) there are at most $e+1$ summands, in the second and in $r$ at most $D'+1$. For $d>D'$ use $U\le3$. Thus
$$
 \sqrt{T_e}\le 5\sqrt{(e+1)(2/3)^e}+8\sqrt{(D'+1)2^{-D'}} .
$$
For a single shell (8) costs at most $\sqrt{\log 2}\sqrt{T_e}$. Summing the two infinite tails costs less than $.004$ in total. Indeed the geometric ratios are at most $.83$ from $e=56$ and $.72$ from $D'=37$, and
$$
 5\sqrt{57}(2/3)^{28}/.17+8\sqrt{38}\,2^{-37/2}/.28
 < .004 .
$$

For early shells all depths through (3) are below $h$, so use the unchanged recurrence. In (4) drop the negative terms and upper bound the positive terms using $h=64$ with the actual $x$. For late shells keep $j$ fixed. In (11) use $e=128+j$ in the decreasing first term. The expressions for $R_e,M_e,I_e$ are independent of $h$ at fixed $j,x$. In both ranges sum $d$ only through 30, bounding the remainder by $3\cdot2^{-30}$ from $2Q<3$. Hence in the late range $d\le30<h<e$, and for these $R_d,M_d$ use the same early estimates. In the late range $r=2^{d+j}/x$. For either range $m/(m-1)$ is largest at the smallest allowed $h$. Shifting every late depth from $128+j$ to $2h+j$ scales every late $A_J$, including the initial charge $2^s$, by $2^{2h-128}$ and every late $B_J$ by the reciprocal. This preserves the pooling comparisons and (8).

### 6. Integer replay and conclusion

Run **python3 uniform.py**. Here are the upper bounds, rounded upward to millionths, for the sum in (8) including the intervening range when applicable.

| $h$ | Upper bound | Largest checked row |
|---|---:|---:|
| 4–7 | 11.051332 | 7 |
| 8–63 | 14.759107 | 35 |
| 64 and larger | 14.761230 | common bound |

The script partitions $5/4\le x\le5$ into 16 equal closed intervals, using the smaller endpoint in positive inverse powers and the larger for lower bounds being subtracted. It uses integers scaled by $2^{76}$ with ceilings, except for the lower bound on $t_j$ to be subtracted. Square roots use integer square roots rounded outward. In (8) it uses $\log 2<.693148$, for instance by summing the first ten terms of $2\sum_{k\ge0}3^{-2k-1}/(2k+1)$ and bounding the tail geometrically. For the finite ranges it uses (2)–(6) directly and the same geometric tail past $d=30$. For the two unbounded ranges it uses §5. The script computes bounds on coefficients and does not need a sampled matching.

For $h\ge8$, $m\ge(5/4)4^8$. Equations (1) and (9) now give a coefficient at most $1.03\cdot14.78-1.24+2.012/256<14$. For $4\le h\le7$ the middle coefficient before multiplying by $1.03$ is below 12, which suffices.

For $h\le3$ and $m\ge5$, (4) gives $2Q\le 2(1+64/375)^2(5/4)<3.5$. Use $T_e\le7$ and $I_e\le1$ in (8), which require no pooling. The middle coefficient is at most $1.03(2h+3)\sqrt{7\log 2/2}$. For $h\le2$ this is below 12. For $h=3$ we have $m\ge80$, and adding (1) gives less than 14. When $m=3$ take $2Q\le5$ and only three shells, also sufficient. This completes the proof.

CC BY-SA 4.0.

## Reproducing the scalar bounds

Save each code block using the indicated filename. Run each with Python 3.10 or later and assertions enabled. The scripts verify scalar inequalities. The mathematical reductions require separate review.

### lower.py

```python
"""Rational scalar checks for Effective.md, Part I. No random samples."""
from fractions import Fraction as F
from math import isqrt, comb

W = 10**22


def lo(q):
    q=F(q)
    return F(isqrt(q.numerator*W*W//q.denominator),W)


def hi(q):
    return lo(q)+F(1,W)


def inverse_atan(d,n=24):
    s=sum(F((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(n))
    return s,s+F(1,(2*n+1)*d**(2*n+1))


def check():
    # Machin's identity and positive series for log 2
    a,b=inverse_atan(5)
    u,v=inverse_atan(239)
    pi0,pi1=16*a-4*v,16*b-4*u
    c0,c1=lo(2/pi1),hi(2/pi0)
    k0,k1=c0/(2-lo(2)),c1/(2-hi(2))
    log2=2*sum(F(1,(2*i+1)*3**(2*i+1)) for i in range(10))+F(9,4*21*3**21)
    assert F('.79788')<c0<c1<F('.79789')
    assert F('1.362')<k0<k1<F('1.3622')
    assert log2<F('.693148')
    # Beta through j=15, followed by two convergent geometric series.
    beta=F(1,2)
    for j in range(1,16):
        r=1<<j
        beta+=F(comb(r,r//2),1<<(r+1))
    b0=beta+c0*F(1,512)/(1-1/hi(2))-c1*F(1,8*2**24)/(1-1/(2*lo(2)))
    b1=beta+c1*F(1,512)/(1-1/lo(2))
    assert F('1.41234')<b0<b1<F('1.41235')
    assert b1*b1<2
    print("Beta enclosed in millionths",int(b0*10**6),int(b1*10**6)+1)
    # §§2-3
    assert hi(F(32*10000,30*9999))/2<F('.52')
    assert 1-hi(2)/2>0
    assert F('1.5')*(b1-k0/hi(2))<F('.75')
    for x,m in [(lo(5)-hi(2),F(1)),
                (min((lo(6)-hi(2))/2,lo(6)-hi(3)),F(1)),
                (lo(5)-2,F(3,2)),(lo(7)-hi(6),F(15,8)),(0,F(35,16))]:
        assert b1-k0*x<F('.75')*m
    assert c0*F(15,16)-c1*hi(F(3,4))>F('.05')
    assert 1/hi(2)-c1*hi(F(21,32))>F('.05')
    assert (F(3,2)-c1*hi(2))/hi(3)>F('.05')
    for r in [F('.55'),F(1)]:
        assert 1/hi(2)-c1*hi(max(1-r/2,F(2,3)))>F('.05')*r
    assert c0*(F(1,8)-F(3,32)*F('.55'))>F('.05')
    assert k1*(hi(6)+hi(2)-lo(12))<F('.55')
    assert F('.05')*lo(3)>F(1,12)
    assert k0*lo(3)-(3*b1-2)>F('.12')
    # §4
    assert 2*(1-hi(F(2,3)))-F(1,4)>F('.11')
    assert (F('.52')*2+16)/10000<F('.11')
    assert 1-2*lo(F(3,4))+2/c0<50*F('.04')
    assert hi(F(1,16)+F('.04'))<F('.321')
    assert 1-2*F('.98')+2*F('.321')/c0<0
    assert (F('.52')*50+12)/10000<F(1,16)
    print("Scalar inequalities through interpolation pass")
    # §5
    y=512
    assert 1+F(199,y)<F('1.39')
    assert b1*hi(12)*(9*log2-1+F(1,y)+F('.0208'))<26
    assert F('.0208')/(3*y)<F('.001')
    assert 22000**4>2*10**17
    for z,h,j in [(F('8.78'),2,F('17.56')),(F(9),6,F(54)),(F(28),6,F(0))]:
        assert z*z>76+F('2.78')*(h*z-j)+F('.002')*z
        assert 2*z>F('2.78')*h+F('.002')
    assert F('.000005')**4*10**27>28**4
    assert 9**4<F('.009995')**4*10**17
    assert F('1.04')*(b1+F('.01'))<F('1.48')
    assert 2*hi(F('1.48'))<F('2.44')
    E=F('.00003')
    assert E<F('1.48')/10000
    # §§6-7
    assert 2*hi(2)*F('4.88')<14
    x=F('.44')
    assert x>E+hi(F('.0001')+2*hi(12)*x/16)
    assert 2*(x-E)>2*hi(12)/16
    assert 2*hi(2)*x+40*E<F('1.25')
    assert 72**4<F('.0012')**4*144*10**17
    assert 392*E+F('.0012')<450*E
    L=F('.7')
    assert (19*hi(L)+14*hi(2+L))*hi(E)+450*E<L/3
    assert 14*hi((2+L)*E)<F('.127')
    assert 48*F('.127')<7
    assert F(7,16)*(1-L-F(112,10**17))>F('.131')
    assert 2*(F(1,100000)-F(14,2**21))>F(66,10**7)
    print("Cut, incidence, lattice and corollary inequalities pass")


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    check()
```

### uniform.py

```python
"""Integer upper bounds for the dyadic-shell construction in Effective.md, Part II.

All scaled values are nonnegative upper bounds with denominator W, except
the explicitly lower-rounded term subtracted in moment() and interval endpoints.
Requires ordinary Python 3.10+ only.
"""
from math import isqrt

W = 1 << 76
D = 30                    # Sum larger d by the geometric tail
H = 64                    # h>=H uses the two half-infinite profiles


def div(a, b):
    return (a+b-1)//b


def product(a, b):
    return div(a*b, W)


def root(a):
    return isqrt(a*W)+1 if a else 0


def shift(a, k):
    return a << k if k >= 0 else (a+(1 << -k)-1) >> -k


def pascal(h, n):
    # K[d,e] for e=0,...,n and d=0,...,D+1. Transposed.
    p = [[0]+[W << (d-1) for d in range(1, D+2)]]
    for e in range(1, n+1):
        q = [0]
        for d in range(1, D+2):
            c = shift(W, min(0, d-1-e+2*max(0,e-h)))
            q.append(div(q[-1]+p[-1][d]+c, 2))
        p.append(q)
    return p


def events(h, start, stop, segment):
    K = None if segment=='late' else pascal(h,stop+1)
    out = []
    for e in range(start,stop+1):
        row = []
        for d in range(min(e,D)+1):
            if segment=='late':
                j = e-2*h
                f = div((12*3**d-4) * W, 3**(d+1))
                P = shift(f,d+j)+div(W << (d+e+2),3**e)
            else:
                b = d-e if e<h else d+1+e-2*h
                P = K[e][d+1]+K[e+1][d]+shift(W,b)
            P = min(W,P)
            row.append((P,root(P)))
        out.append(row)
    return out


def moment(h,d,x,y,infinite):
    # x <= W * m/4^h <= y.  Returns upper bounds on R, M and N.
    j = d-2*h
    a = shift(div(4*W**3,15*x*x),4*min(0,d-h))
    b = shift(div(2*W*W,3*x),2*min(0,d-h))
    if d<=h:
        low = 0 if infinite else W*W//(y << -j)
        return W+a-low,W+b,W
    t = shift(div(W*W,x),j)
    if j>=0:
        low = (W*W << j)//y
    else:
        low = W*W//(y << -j)
    R = W+a+min(0,div(t*t,4*W)-low)
    N = min(W,shift(y,-j-1),max(0,shift(y+div(2*W,3),-j)-W))
    return R,W+b+t,N


def bound(h,x,y,segment,probs,start):
    # h=H stands for all larger h in the early and late estimates.
    inv = div(W**2,x)
    hop = (x << (2*h))
    ratio = div(W*hop,hop-W)
    levels = [moment(h,d,x,y,segment!='finite')
              for d in range(max(D+1,start+len(probs)))]
    pools = []
    for e,row in enumerate(probs,start):
        Re,Me,Ne = levels[e]
        if Ne==0:
            continue
        v = shift(3*W,-D) if e>D else 0
        for d,(P,sP) in enumerate(row):
            Rd,Md,_ = levels[d]
            Q = product(product(Rd,Re),ratio)
            r = shift(inv,d+e-2*h)
            U = min(2*Q,Q+r)
            if P<W:
                V = max(0,Q+r-W)
                if P*(W+V) <= W*W:
                    u = sP+root(product(V,W-P))
                    U = min(U,product(u,u))
                u = product(product(Md,Me),sP)+root(r)
                U = min(U,product(u,u))
            v += shift(U,-d-int(d==e))
        if segment=='late' and e==start:
            Ne += W # all earlier levels together cost <= one more level
        # Store the second pool total with a common factor 2^stop,
        pools.append([Ne << e, v << (start+len(probs)-1-e)])
        while len(pools)>1 and pools[-1][0]*pools[-2][1]<pools[-2][0]*pools[-1][1]:
            A,B = pools.pop()
            pools[-1][0] += A
            pools[-1][1] += B
    return sum(isqrt(div(A*B*693148,(2000000 << (start+len(probs)-1))))+1
               for A,B in pools)


def profiles(h):
    if h < H:
        return [('finite',events(h,0,2*h+2,'finite'),0)]
    return [('early',events(H,0,55,'early'),0),
            ('late',events(H,2*H-36,2*H+2,'late'),2*H-36)]


def worst(h,pieces=16):
    pp=profiles(h)
    out=0
    for i in range(pieces):
        x=(5*W)//4 + 15*W*i//(4*pieces)
        y=(5*W)//4 + div(15*W*(i+1),4*pieces)
        z=sum(bound(h,x,y,*p) for p in pp)
        if h==H:z+=div(4*W,1000)
        out=max(out,z)
    return out

if __name__=='__main__':
    for lo,hi,cap in [(4,7,12000000),(8,63,14780000),(64,64,14780000)]:
        high=max((div(worst(h)*10**6,W), h) for h in range(lo,hi+1))
        print(lo, hi, high, flush=True)
        if high[0]>cap:
            raise ArithmeticError(high)
```
