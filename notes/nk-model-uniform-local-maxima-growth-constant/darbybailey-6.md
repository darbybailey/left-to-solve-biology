# An exact second term for the adjacent NK growth constant

Darby Bailey (@darbybailey) with OpenAI Codex · 17 December 2026

Mathematical manuscript for independent review. The model is the binary adjacent NK model with independent table entries from a fixed atomless real distribution having a moment-generating function finite in a neighborhood of zero. This includes uniform and Gaussian entries. We consider large width. The two certified fixed-width intervals on [the biology desk](https://lefttosolve.com/biology/p/nk-model-uniform-local-maxima-growth-constant) are a separate question.

**Reading guide.** Sections 1–5 take the limit in ring length first. Sections 6–8 keep the aspect ratio fixed or very close to a fixed rational. The difference between the two second-order constants comes from the closing gap. All claims here concern light-tailed entry laws. No priority or formal verification is asserted.

## 1. Statement and existence

Write $k=K+1$, $L=\log k$ and $h=L^{1/3}$. Let $p(N,k-1)$ be the probability of a strict peak at one fixed string. The per-site probability growth factor $\lambda_k$ and its claimed second term are
$$
 \lambda_k=\lim_{N\to\infty}p(N,k-1)^{1/N},\qquad
 -k\log\lambda_k=L+3(\pi^2/12)^{1/3}h+o(h).
 \tag{1}
$$
The limit in $N$ is taken first. The expected peak count has growth factor $2\lambda_k$. For prior context see [Durrett and Limic (2003)](https://doi.org/10.1214/aop/1068646364), [Limic and Pemantle (2004)](https://doi.org/10.1214/009117904000000081), and [Hwang et al. (2018)](https://arxiv.org/abs/1708.06556).

At the chosen string the $N$ old entries occupy a ring. Flip $i$ compares a cyclic sum $S_i$ of $k$ successive old entries to a fresh group of $k$ entries. Distinct flips use disjoint fresh table addresses, including when a table is shared since different changed words are read. For the original $k$-sum CDF $F_k$, conditioning on old entries gives
$$
 p=\mathbb E\prod_{i=0}^{N-1} F_k(S_i).
$$
The indexing is chosen so that window $i$ starts at old entry $i$. Let $a_N$ retain only the nonwrapping factors, using an empty product if necessary. Discarding factors meeting two consecutive pieces gives $a_{n+m}\le a_n a_m$. All factors are nonnegative and increasing in the independent old entries. Their joint expectations dominate products of expectations by positive association, obtained by induction over the coordinates using the nonnegative covariance of increasing functions of a single variable. Each factor has mean $1/2$ by continuity. Therefore
$$
 2^{-N}\le p\le a_N,\qquad p\ge 2^{-(k-1)} a_N\quad(N\ge k).
$$
Subadditivity of $\log a_N$ proves existence. In computing $\lambda_k$ we may thus take $N$ divisible by $Mk$ for any fixed positive integer $M$.

## 2. An exponential tilt and a path limit

Normalize the law of $X$ to mean zero and variance one. Write $\psi(t)=\log\mathbb E e^{tX}$. Tilt only old entries by density $\exp(\theta X-\psi(\theta))$ with $\theta>0$, mean $\mu=\psi'(\theta)$ and relative entropy $I=\theta\mu-\psi(\theta)$. We shall use $kI=L$ or $kI=L-4\log L$. There is a unique small positive solution for large $k$, since $I'=\theta\psi''(\theta)>0$ and $I=\theta^2/2+O(\theta^3)$. Under the tilt
$$
 Y=\theta(X-\mu),\qquad \mathbb E_\theta Y=0,\qquad
 \mathbb E_\theta Y^2=\theta^2\psi''(\theta)\sim 2L/k .
$$
Standardized moments of every fixed order are uniformly bounded. Put
$$
 Z_i=\theta(S_i-k\mu),\qquad H_i=e^{-Z_i/k}F_k(S_i).
$$
Each old entry is used $k$ times, so with $Y_j$ denoting its centered log density,
$$
 \sum_j Y_j=\frac1k\sum_i Z_i,\qquad
 p=e^{-NI}\mathbb E_\theta\prod_i H_i.                         \tag{2}
$$

For a block of $k$ old entries define a continuous linearly interpolated process $P$ by
$$
 P(hu/k)=h^{-1}\sum_{i=0}^{u-1}Y_i,\qquad 0\le u\le k .
$$
Its duration is $h$. On every fixed time interval, increments of independent such processes converge jointly to independent Brownian motions of variance **two** per unit time, with generator the Laplacian. This also holds on slabs of lengths tending to a fixed positive value, after linear time rescaling, with endpoints on the sampling grid.

Here are details of that convergence. Each increment over one grid step of length $\Delta=h/k$ has variance $(2+o(1))\Delta$ and fourth moment $O(\Delta^2)$. The central limit theorem for independent arrays applies on every fixed interval by the fourth-moment bound, giving the finite-dimensional limits by independence on disjoint intervals. The fourth moment of a sum of $j$ steps is at most $Cj^2\Delta^2$ by expansion. Linear interpolation consequently gives a fourth moment bound $C'|t-s|^2$ for every increment, using the fourth power of the fractional length on one grid interval. The usual moment tightness criterion for continuous processes proves the stated functional convergence.

For the upper bound on $p$ take $kI=L-4\log L$. For a tilted independent $k$-sum $S$, the probability of $0<\theta(S-k\mu)\le1$ is at least $c/\sqrt L$ by Berry–Esseen with error $O(k^{-1/2})$. Changing measure back yields
$$
 1-F_k(k\mu)\ge c e^{-kI-1}/\sqrt L\ge c' L^{7/2}/k .
$$
When $-12L\le Z_i<0$ this implies $\log H_i\le(12L-c'L^{7/2})/k$. For $Z_i<-12L$, use
$F_k(S_i)\le F_k(S_i)^{1/k}\le\exp(2\theta S_i/k+\psi(-2\theta))$ by exponential Markov. Hence
$$
 \log H_i\le Z_i/k+2\theta\mu+\psi(-2\theta)\le-3L/k
$$
since $k(2\theta\mu+\psi(-2\theta))=(8+o(1))L$. Thus for large $k$
$$
 H_i\le
 \begin{cases}
 e^{-\Delta Z_i/h},&Z_i\ge0,\\
 e^{-3L/k},&Z_i<0.
 \end{cases}                                                  \tag{3}
$$
In particular every $H_i$ is at most one.

## 3. An ordered Brownian calculation

For $M\ge2$ let $B_1,\ldots,B_M$ be independent Brownian motions of variance two per unit time, starting at $x=(x_1,\ldots,x_M)$. For $b>1$ write
$$
 Q_M(b)=\sup_x\mathbb E_x\left[
 \exp\left(-\int_0^b (B_M(t)-B_1(t))\,dt\right)
 \mathbf1_{\{B_1\le\cdots\le B_M\text{ throughout }[0,b]\}}\right].
$$
We need the lower bound
$$
 \liminf_{b\to\infty}\liminf_{M\to\infty}
 \frac{-\log Q_M(b)}{bM}\ \ge\
 c_*=\min_{w>0}\left(w+\frac{\pi^2}{3w^2}\right)
 =3(\pi^2/12)^{1/3}.                                           \tag{4}
$$

In an interval of width $D$ the domain of $M$ strictly ordered coordinates has volume $D^M/M!$. Its positive Dirichlet eigenfunction for the killed Laplacian, after shifting the interval to $(0,D)$, is a fixed sign times
$$
 f(x)=\det[\sin(\pi j x_i/D)]_{i,j=1}^M,\qquad
 \Lambda(M,D)=\frac{\pi^2}{D^2}\sum_{j=1}^M j^2 .
$$
The eigenvalue for minus the Laplacian follows by expansion. Factoring out the positive sines in each row leaves a Vandermonde determinant of the strictly decreasing cosines times a constant, by the multiple-angle identities. Thus the sign is constant and there are zeros on all boundary faces. For the killed semigroup $P_t$, Itô's formula stopped at exit gives $P_t f=e^{-\Lambda t}f$. The killed semigroup is symmetric by reversal of the Brownian transition kernel, or by imposing survival on a finer and finer time grid. A boundary hit strictly before the end is followed immediately by a violation almost surely, by one-dimensional Brownian reflection for the relevant difference or edge coordinate. This also makes weak and strict order equivalent in the positive-time survival calculation.

The $L^2$ norm of $P_t$ is at most $e^{-\Lambda t}$. Indeed take the positive sign for $f$ and use $|P_t g|^2\le (P_t f) P_t(|g|^2/f)$ followed by integration and symmetry. The unrestricted time-one kernel has $L^2$ norm $(8\pi)^{-M/4}$ in its second argument, and dominates the killed kernel. Applying one unit of smoothing then the $L^2$ bound to the constant function one gives
$$
 \sup_x \Pr_x(\text{survival to }b)
 \le (8\pi)^{-M/4} (D^M/M!)^{1/2} e^{-(b-1)\Lambda(M,D)}.       \tag{5}
$$

Fix $\varepsilon>0$ and $b>1$ before taking $M\to\infty$. Except on an event of probability at most $8e^{-\varepsilon^2 M^2/(4b)}$ by reflection, the two extreme indexed motions each stay within $\varepsilon M$ of their own starting points. If they start at distance $W=x_M-x_1\ge0$, the ordered paths on this event lie in an interval of width $D=W+2\varepsilon M$ and have range at least $W-2\varepsilon M$. The omitted probability has arbitrarily large rate per $bM$ as $M\to\infty$. If $W\ge C M$ the range term alone gives rate at least $C-2\varepsilon$, so fix $C>c_*+2$. For $W\le CM$ put $w=D/M$. The prefactor in (5) is at most $\exp(O_{C,\varepsilon}(M))$ using $M!\ge(M/e)^M$. Therefore the lower rate bound for this contribution is at least
$$
 \inf_{w>0}\left[w-4\varepsilon+(1-1/b)\frac{\pi^2}{3w^2}\right]
 -O_{C,\varepsilon}(1/b).
$$
Taking $M\to\infty$, then $b\to\infty$, then $\varepsilon\downarrow0$ proves (4).

## 4. Upper probability bound from independent groups

Take $N$ divisible by $Mk$. Partition the old ring into groups of $M$ consecutive $k$-blocks. Drop all factors starting in the final block of each group in (2), using (3). What remains is independent across groups. In one group index the blocks by $j=0,\ldots,M-1$ and write $P_j$ for their independent processes. With
$$
 d_j=\sum_{\ell<j}P_\ell(h),\qquad V_j(t)=d_j+P_j(t),
$$
the exact normalized log sum of a window starting at offset $u$ in block $j<M-1$ is
$$
 Z_{jk+u}/h=V_{j+1}(u\Delta)-V_j(u\Delta).
 \tag{6}
$$
The offsets $d_j$ involve future values. We first remove this dependence before using any slab estimate.

For every fixed $M$ and every prescribed $R>0$ there is a constant $C_{M,R}$ such that except with probability $\le e^{-Rh}$ all $|d_j|\le C_{M,R}h$. Indeed the log mgf of $Y$ at $\pm 1/h$ is $O(\theta^2/h^2)$ by Taylor expansion of $\psi$ at $\theta$. Each $d_j$ is the sum of at most $Mk$ such increments divided by $h$. Apply exponential Markov to $\pm d_j$ and use $k\theta^2/h^2=O(h)$. The exceptional contribution is at most its probability because $H_i\le1$. On the complementary event round the offsets to a mesh of size $1/h$. At most $\exp(O_{M,R}(\log h))$ deterministic vectors are needed. We may sum a bound for each vector after dropping the rounding event.

For any such deterministic offsets replace $d_j$ in $V_j$ by the rounded values, and write $g_j(t)$ for the successive differences of these new paths. On the associated rounding event (3) bounds the product at one time point by
$$
 \exp\left[-\Delta\sum_{j=0}^{M-2}
  \left\{(g_j(t)-2/h)_+ +(3L/h)\mathbf1_{\{g_j(t)<-2/h\}}\right\}\right].
 \tag{7}
$$
The two penalties are disjoint. After this replacement all increments are once again unconditioned and independent.

Divide the $k$ time steps into $n=\lfloor h/b\rfloor$ consecutive slabs as evenly as possible. Each slab duration tends to $b$. Uniformly over the vector of positions at its start, the expected product of (7) within one slab is at most $Q_M(b)+o(1)$ for fixed $M,b$. To see this, consider any sequence of starting vectors and subtract the first coordinate. If a successive difference diverges to either infinity along a subsequence, tightness of the increment paths makes the product tend to zero in probability there. Otherwise take a subsequence on which the starting vectors converge. The functional convergence in §2 allows coupling the rescaled paths on that subsequence to converge uniformly almost surely to the Brownian paths, by the representation theorem for weak convergence on continuous path space. If a limiting gap is strictly negative anywhere, continuity supplies a positive length interval of negative gap, and the penalty $3L/h$ forces the product to zero. If all gaps are nonnegative, the positive parts in (7) converge in their Riemann sums to the integral of the sum of successive gaps, exactly the range. The other penalties can only decrease the product. Boundedness by one proves the asserted limsup. This argument applies to both slab lengths.

Use conditional expectation on successive slabs, with independent increments and deterministic initial offsets. We obtain for each group
$$
 \mathbb E_\theta\prod_{\text{retained starts}}H_i
 \le e^{-Rh}+\exp(O_{M,R}(\log h))(Q_M(b)+o(1))^{\lfloor h/b\rfloor}.
$$
Taking the per-site growth limit in (2) yields
$$
 \liminf_{k\to\infty}\frac{-k\log\lambda_k-L}{h}
 \ge \min\left(\frac{R}{M},\frac{-\log Q_M(b)}{bM}\right).
$$
Here $4\log L=o(h)$. Send $R$ to infinity for each fixed $M,b$, then use (4). This proves the lower bound $c_*$ on the correction.

## 5. A matching family of confined paths

We now take $kI=L$ and retain every window, including those at group junctions. Fix $w>0$, $M\ge2$ and $0<\delta<w/12$. Index all $k$-blocks by $j=0,\ldots,N/k-1$, and let
$$
 f_j(t)=jw+P_j(t)-w t/h,\qquad 0\le t\le h.
$$
Extend by $f_{j+N/k}=f_j+(N/k)w$. Direct subtraction gives for every start
$$
 Z_{jk+u}/h=f_{j+1}(u\Delta)-f_j(u\Delta)+f_j(h)-jw.             \tag{8}
$$
The term $-wt/h$ makes the desired endpoints equal to the starting positions.

In each consecutive group of $M$ paths subtract the group's starting offset, so their starting positions are $v=(0,w,\ldots,(M-1)w)$. Require that the paths stay at distance greater than $2\delta$ from each other and from the ends of the common interval $(-w/2,(M-1/2)w)$, in their original order. Require also that they end within $\delta$ of their starting positions in sup norm. Adjacent groups have touching box boundaries, so their paths have a gap exceeding $4\delta$ there. This includes the wrap by the stated extension. Equation (8) gives $Z_i>0$ for every start. Also each endpoint satisfies $P_j(h)\le w+\delta$, so the original-to-tilted density on all old entries is at least
$$
 \exp[-NI-(N/k)h(w+\delta)] .
$$
By Chernoff, the fresh loss probability is at most $e^{-kI-Z_i}\le1/k$ at every window. It remains to estimate the probability of the confined paths.

Use the same fixed-$b$ slab division as in §4. For one slab starting at any $x$ with $\|x-v\|_\infty\le\delta$, require the above strict confinement and a terminal point within $\delta$ of $v$. We claim the conditional probability is at least
$$
 c_{M,w,\delta}\exp[-(b-1)\Lambda(M,D_0)]/2,\qquad
 D_0=Mw-4\delta(M+1)>0,                                        \tag{9}
$$
for all sufficiently large $k$ depending on $b,M,w,\delta$. The positive constant is independent of $b>1$.

Indeed, in the limiting Brownian problem first stay for time $b-1$ in the smaller domain with successive gaps and distances to both ends greater than $4\delta$. Shifting coordinate $i=1,\ldots,M$ left by $4i\delta$ identifies this domain with an ordinary ordered interval of width $D_0$. The positive eigenfunction from §3 has a positive minimum on the compact set of shifted starting positions and finite maximum. Its expectation on survival thus proves a lower probability of at least a constant times $e^{-(b-1)\Lambda(M,D_0)}$. In the final unit of time return to within $\delta$ of $v$ while staying in the wider domain. Uniformly over the closure of the smaller domain this costs at most a constant factor in probability. Indeed the line segment from each such point to $v$ stays a positive distance inside the wider domain by convexity. Independent Brownian paths have positive probability of staying inside any fixed open tube about a given linear path of increments, and a finite cover of the compact set gives a positive uniform lower bound. The tube fact also follows by equivalence under constant drift on a finite interval and positive Brownian survival in a small box.

The entire wider-domain event with the strict endpoint condition is open in the uniform path topology. Slab increments converge to the indicated Brownian motions by §2, since the deterministic drift over a fixed slab is $O(wb/h)=o(1)$. The lower bound for open events under weak convergence and compactness of the starting set give (9), including its uniformity in $x$. One may argue by taking a convergent subsequence of any putative violating starting points.

Iterate (9) on the slabs and then multiply over independent groups. Using the density and the fresh comparisons above gives
$$
 \limsup_{k\to\infty}\frac{-k\log\lambda_k-L}{h}
 \le w+\delta+\frac{(b-1)\Lambda(M,D_0)+\log(2/c_{M,w,\delta})}{bM}.
$$
The fresh-comparison cost is $O(1)$ before dividing by $h$. Take $b\to\infty$ first, then $\delta\downarrow0$, then $M\to\infty$. This gives $w+\pi^2/(3w^2)$. Minimizing over $w$ proves the other side of (1).

The proof uses standard probabilistic limit theorems and Brownian facts as specified in the argument. It is an analytic claim. No numerical quadrature or finite truncation of the NK operator is a proof input.

## 6. A fixed integer number of blocks

There is a different order of limits for which the same construction gives an explicit finite-size coefficient. Fix an integer $m\ge2$, let $N=mk$, and keep the hypotheses of §1. Then

$$
 -\frac1m\log p(mk,k-1)=L+c_m h+o(h),\qquad
 c_m=3\left(\frac{\pi^2}{12}(1-m^{-2})\right)^{1/3}.             \tag{10}
$$

In particular $c_2=3(\pi^2/16)^{1/3}$ and $c_m$ approaches the coefficient in (1) as $m\to\infty$. No interchange of nonuniform limits is being made. This part retains the closing gap instead of discarding one block.

### The cyclic domain

Write $E=\{x\in\mathbb R^m:\sum_j x_j=0\}$ with induced Euclidean metric. At circumference $T>0$ use the domain

$$
 \mathcal A_T=\{x\in E:x_0<x_1<\cdots<x_{m-1}<x_0+T\}.
$$

The following type A alcove calculation is classical. See [Doumerc and Moriarty, Exit problems associated with affine reflection groups](https://doi.org/10.1007/s00440-008-0171-9). We include the argument to specify the variance normalization. Orthogonally projecting $m$ independent motions of variance two onto $E$ gives generator $\Delta_E$. The product
$$
 \Phi_T(x)=\prod_{i<j}\sin\big(\pi(x_j-x_i)/T\big)
$$
is positive inside, zero on all faces, and has eigenvalue $-\rho_m/T^2$ with
$$
 \rho_m=4\pi^2\sum_{\ell=0}^{m-1}\left(\ell-\frac{m-1}{2}\right)^2
        =\frac{\pi^2m(m^2-1)}{3}.
$$
Indeed, up to a constant the product equals the determinant of the exponentials with entries $\exp(2\pi i x_j(\ell-(m-1)/2)/T)$. Factor out the row phases and use Vandermonde. Every determinant term has a frequency vector in $E$ of the stated squared length divided by $T^2$. Equivalently the function is invariant under a common translation. As in §3, positivity, symmetry and one unit of free heat-kernel smoothing now give
$$
 \sup_x\Pr_x(\text{ordered cyclic gaps throughout }[0,b])
 \le C_{m,B}\exp(-(b-1)\rho_m/T^2),\qquad 0<T\le B,\ b>1.        \tag{11}
$$
Here the projected volume is bounded by that of $\mathcal A_B$, finite since each centered coordinate is bounded by $B$. Weak inequalities give the same probability by reflection.

### Cost in a fixed time slab

Take the upper-probability tilt of §2. Define $d_j$ as in §4 for the single group of $m$ blocks, including $d_m=\sum_{\ell<m}P_\ell(h)$. Put $V_m=V_0+d_m$. Then (6) holds also for $j=m-1$. The deterministic mesh argument of §4 includes $d_m$ with the same error bounds, now with a prescribed arbitrarily large exceptional rate $R$. For a mesh vector write $T$ for the rounded $d_m$, and let the last gap be the first coordinate plus $T$ minus the last coordinate. The $m$ rounded gaps sum to $T$.

On one slab of duration tending to $b$, the expected product of (7) with all $m$ gaps, uniformly over mesh circumferences and initial positions, is at most
$$
 Q(b)+o(1),\qquad
 Q(b)=\sup_{T>0,\ x\in\mathcal A_T}
 e^{-bT}\Pr_x(\text{survive in }\mathcal A_T\text{ for } b).
$$
Indeed, any diverging initial gap kills the expectation along its subsequence by tightness and the two penalties in (7). Otherwise extract converging starting gaps, hence a converging circumference and converging positions after centering. A negative limiting gap anywhere kills the product. When the gaps stay nonnegative their sum gives the constant potential $T$. At $T<0$ survival is impossible, and at $T=0$ all coordinates would have to coincide throughout a positive time interval, a null event. At a positive limiting circumference the argument of §4 and orthogonal projection give exactly the asserted upper bound. This subsequence proof of uniformity allows iteration even though the same deterministic circumference recurs on all slabs.

For $T>B$ simply use $e^{-bB}$, and choose $B$ larger than $\min_{T>0}(T+\rho_m/T^2)$. For smaller $T$ use (11). We get
$$
 \liminf_{b\to\infty}\frac{-\log Q(b)}b
 \ge \min_{T>0}(T+\rho_m/T^2).
$$
Iterating the slab estimate, adding the exceptional term $e^{-Rh}$ and summing over the polynomial number of mesh vectors as in §4 proves
$$
 \liminf_{k\to\infty}\frac{-\log p-m L}{h}
 \ge \min_{T>0}(T+\rho_m/T^2).
$$
Here first let $k\to\infty$ with $b,R,m$ fixed, then remove the exceptional cutoff and let $b\to\infty$.

### Construction at matching cost

For the lower-probability tilt of §5 take $T=mw$, $v_j=jw$, and use $f_j$ from (8) with $f_m=f_0+T$. Each of the $m$ cyclic gaps should exceed $2\delta$, and the terminal positions should be within $\delta$ of $v$ in sup norm. These conditions ensure $Z_i>0$ as before. In each slab add the requirement that the normalized center coordinate
$$
 u(x)=m^{-1/2}\sum_{j=0}^{m-1}(x_j-v_j)
$$
remain inside $(-2A,2A)$, with fixed $A>1$ and $\delta<\min(w/12,A/(2\sqrt m))$.

For the first $b-1$ time units in the limiting Brownian problem use the smaller domain with cyclic gaps greater than $4\delta$ and $|u|<A$. Translating coordinate $j$ by $-4j\delta$ and projecting to $E$ gives $\mathcal A_{T-4m\delta}$. The normalized center is an independent motion of variance two. Thus the product of the translated sine product with $\cos(\pi u/(2A))$ is a positive Dirichlet eigenfunction with decay rate
$$
 \rho_m/(T-4m\delta)^2+\pi^2/(4A^2).
$$
The allowed starting cube lies strictly inside the smaller domain. Its closure and the closure of the smaller domain are compact, with the latter lying strictly inside the wider domain. The final unit of return, weak convergence on open events, and iteration are consequently justified exactly as in §5. Their constant per slab is independent of $b$. The true old-entry cost is at most $mL+h(T+m\delta)$ in negative logarithms, apart from the confinement probability, and the fresh comparisons cost $O(m)$. Hence taking $k\to\infty$, then $b\to\infty$, then $\delta\downarrow0$ and $A\to\infty$, gives
$$
 \limsup_{k\to\infty}\frac{-\log p-mL}{h}\le T+\rho_m/T^2.
$$
Minimization at $T=(2\rho_m)^{1/3}$ and division by $m$ give (10). For $m=1$ all old sums coincide and the exact probability is $1/(k+1)$ by exchangeability, consistent with a zero correction.

## 7. Any fixed rational ratio

Fix coprime positive integers $m>q$ and let $N/k=m/q$ exactly, so that $k$ is divisible by $q$. Under the assumptions of §1,
$$
 -\frac{q}{m}\log p(N,k-1)= L+c_m h+o(h).                    \tag{12}
$$
Here $c_m$ is the coefficient in (10), determined by the **reduced numerator** of $N/k$. Both integers are fixed throughout this limit.

### Upper probability bound

Divide the old ring into $m$ blocks of length $a=k/q$. Use the independent processes $P_j$ from §2 on these shorter blocks, each now of duration $h/q$. The same grid step $\Delta=h/k$ and Brownian variance apply. Set
$$
 d_j=\sum_{\ell<j}P_\ell(h/q),\quad V_j=d_j+P_j,\quad
 V_{j+m}=V_j+d_m.
$$
For a start $ja+u$, $0\le u<a$, the $k$-window contains the remainder of the current block, the next $q-1$ complete blocks and a prefix of block $j+q$. Hence
$$
 Z_{ja+u}/h=V_{j+q}(u\Delta)-V_j(u\Delta).                   \tag{13}
$$

Discretize $d_0,\ldots,d_m$ as in §6, writing $T$ for the rounded $d_m$. Each original difference in (13) uses at most three offsets, including at most one wrap since $q<m$. Use $3/h$ in place of $2/h$ in (7). The increments remain independent after the same removal of the rounding event as in §4. In the lifted rounded coordinates consider the ordered list
$$
 V_0,\ V_q,\ V_{2q},\ldots,V_{(m-1)q},\ V_{mq}=V_0+qT.
$$
The first $m$ entries contain every underlying process exactly once, with deterministic shifts, by coprimality. Their successive differences, including the closing difference, are exactly the $m$ rounded gaps from (13), since a common number of wraps cancels in each difference. Their sum is $qT$. Thus the one-slab upper estimate of §6 applies with circumference $qT$. Its supremum over all circumferences is unchanged. There are now $\lfloor h/(qb)\rfloor$ nearly equal slabs of duration tending to $b$, with the same subexponential mesh count and arbitrarily large exceptional rate. The old-entry entropy in (2) is $(m/q)(L-4\log L)$. Consequently
$$
 \liminf_{k\to\infty}
 \frac{-\log p-(m/q)L}{h}
 \ \ge\ \frac1q\min_{D>0}\left(D+\frac{\rho_m}{D^2}\right).    \tag{14}
$$

### Matching construction

Use $kI=L$. Fix $w>0$ and put $T=mw$. On each shorter block define
$$
 f_j(t)=jw+P_j(t)-qw t/h,\quad
 f_{j+m}=f_j+T,\quad e_j=f_j(h/q)-jw=P_j(h/q)-w.
$$
The errors $e_j$ are periodic in $j$. The deterministic lift replaces the random lift in (13) by the exact identity
$$
 Z_{ja+u}/h=f_{j+q}(u\Delta)-f_j(u\Delta)
              +\sum_{\ell=0}^{q-1}e_{j+\ell}.               \tag{15}
$$
Require each cyclic gap of the reordered paths $f_0,f_q,\ldots,f_{(m-1)q}$ at circumference $qT$ to exceed $2\delta$, and every terminal error to have magnitude less than $\delta/q$. Then all $Z_i>0$, including at wraps. The starting vector in that order has entries $\ell q w$, $0\le\ell<m$, spaced equally around the circumference. The deterministic drifts over a fixed slab tend uniformly to zero. Apply the confined-path argument of §6 with circumference $qT$, with a return cube of radius $\delta/q$ around this vector, and with the same center confinement. For sufficiently small $\delta$ the starting cube is strictly inside the smaller domain. The correspondence of terminal errors to endpoints holds because for every integer $\ell$, the lift shifts $f_{\ell q}$ and its target $\ell q w$ by the same multiples of $T$.

The old-entry density cost is at most $(m/q)L+h(T+m\delta/q)$ in negative logarithms on this event, apart from its tilted probability. The fresh cost is $O(m/q)$. Let $k\to\infty$, $b\to\infty$, $\delta\downarrow0$ and the center cutoff tend to infinity in the order of §6. The tilted confinement cost divided by $h$ contributes at most $\rho_m/[q(qT)^2]$ owing to the duration $h/q$. We have proved
$$
 \limsup_{k\to\infty}\frac{-\log p-(m/q)L}{h}
 \le T+\frac{\rho_m}{q^3 T^2}.
$$
Setting $D=qT$ and minimizing agrees with (14). Division by $m/q$ proves (12).

## 8. An interval around each fixed rational ratio

There is no divisibility requirement in the following version. For fixed coprime $m>q\ge1$ suppose
$$
 N/k=m/q+o(h^{-2}).
$$
Then
$$
 -\frac{k}{N}\log p(N,k-1)= L+c_m h+o(h).                      \tag{16}
$$
The factor $k/N$ on the left is the actual ratio. Replacing it by $q/m$ is harmless in this range since $h^{-2}L=h$. No estimate uniform in growing $m,q$ is asserted.

### Tilted perturbation estimate

Use either of the two tilts from §2 for the actual $k$. On the same old entries put $a=\lfloor N/m\rfloor$, $N'=ma$, $k'=qa$. Call the initial $N'$ entries with ring closure the reference ring. Discarding $N-N'<m$ entries here is for comparison only. Put
$$
 D=|k'-k|+2m+1=o(k/h^2).
$$
For each actual start $s<N'$ compare its centered window sum of $Y$'s with the reference width-$k'$ sum starting at $s$. For $s\ge N'$ use reference start zero. Uniformly, their difference is a signed sum of a bounded number of ordinary interval sums of lengths at most $D$. Indeed, delete the extra entries from the actual window. The retained part is a prefix of the reference ring starting at the specified reference start, of length between $k-m$ and $k$. The removed entries, if any, lie in a single short interval. Both widths are strictly below $N'$ for large $k$.

For any fixed $\eta>0$ the tilted probability that **any** such difference exceeds $\eta h$ in absolute value is smaller than $e^{-Rh}$ for every fixed $R>0$ and all sufficiently large $k$. This also holds for the sum of the extra $Y$'s alone. To see this, partition the actual array into blocks of length $D$ and a possible shorter one. Every short nonwrapping interval meets at most two blocks, and its absolute sum is bounded by four times the largest absolute block prefix. For $|t|\le c/\theta$ with fixed small $c>0$, the log mgf of $Y$ under the tilt is at most $C\theta^2t^2$ by Taylor's theorem. The exponential submartingale maximal inequality applied to both signs, optimizing up to that cutoff, bounds the probability by
$$
 C'(1+N/D)\exp\{-c_\eta\min(h^2/(D\theta^2),h/\theta)\}.
$$
Here $h^2/(D\theta^2)\asymp k/(Dh)$, which dominates both $h$ and $\log(k/D)$ since $k/D\gg h^2$ in the sense of a diverging ratio. The other exponent also dominates $h+\log k$. Thus we may use errors $\eta_k h$ with $\eta_k\downarrow0$ and still take the exceptional rate to infinity, by a slow diagonal choice.

### Comparison of the two constructions

On the reference ring use $m$ blocks of length $a$ and the actual step $\Delta=h/k$. Slab convergence is unchanged, as the total duration is now $a\Delta\sim h/q$. In the upper probability calculation drop the last $N-N'$ factors since they are at most one. For the remaining starts replace (13) by the reference identity for the sum of the centered $Y$'s divided by $h$. This sum differs from the actual $Z_i/h$ by at most $\eta_k$ off the exceptional event. Thus the mesh penalty (7) holds with $3/h+\eta_k$ in place of $2/h$. Drop the good event once the inequality is established. The slab proof, including its limiting potential, is unchanged. Account separately for the exceptional probability using the bound one on the product of the actual $H_i$. The exterior factor in (2) is exactly $\exp[-(N/k)(L-4\log L)]$. This proves the required lower bound on the cost.

For the reverse direction use the confined reference paths with deterministic drift $-wt/(a\Delta)$ replacing $-qwt/h$. Their endpoint increments still have target $w$, and the drift is common and tends to zero on a fixed slab. The reference gaps give a margin greater than $\delta$ for **all** normalized reference windows by (15). Intersect this event with the good comparison event. For fixed confinement parameters the first event has probability at least $e^{-Ch}$ for some finite $C$, so discarding the exceptional event does not change the exponential rate. Now every actual window, including the extra starts, has positive $Z_i$. The density bound uses $NI=(N/k)L$ and the sum of the extra centered increments costs at most $\eta_k h$. All other estimates have the limits of §7. This proves (16).

## 9. Optional finite checks

Save each Python 3 block separately and run with assertions enabled. The tests check the identities, constants and sample indexing conventions. They do not check the probabilistic limits.

```python
"""Local checks for Sections 1–5. Python 3 standard library. No asymptotic proof by computation."""
from fractions import Fraction as F
from itertools import product
from math import prod

def ring_checks():
    count=bad_end=bad_turn=0
    confined=0
    # Unit choice h=1. Test all boundaries, including the final wrap.
    w=F(7,4)
    for m,k in ((2,2),(3,2),(2,4),(3,3),(4,3),(5,2)):
        n=m*k
        for z in product((-2,3),repeat=n):
            # P_j and cumulative d_j in (6).
            prefix=[0]
            for x in z:
                prefix.append(prefix[-1]+x)
            p=[[prefix[j*k+u]-prefix[j*k] for u in range(k+1)] for j in range(m)]
            f=[[j*w+p[j][u]-w*u/k for u in range(k+1)] for j in range(m)]
            f.append([x+m*w for x in f[0]])
            xsum=0
            for i in range(n):
                j,u=divmod(i,k)
                observed=sum(z[(i+v)%n] for v in range(k))
                xsum+=observed
                if j<m-1:
                    V0=prefix[j*k]+p[j][u]
                    V1=prefix[(j+1)*k]+p[j+1][u]
                    assert V1-V0==observed
                diff=f[j+1][u]-f[j][u]
                assert diff+f[j][k]-j*w==observed
                bad_end+=diff!=observed
                if j==m-1:
                    bad_turn+=f[0][u]-f[j][u]+f[j][k]-j*w!=observed
                count+=1
            assert xsum==k*sum(z)
        # Check all 2-block concatenation junctions even when several
        # shape fluctuations have opposite signs between blocks.
        delta=F(1,16)
        for ends in product((-1,0,1),repeat=m):
            x=[(w+delta*sgn/2)/k for sgn in ends for _ in range(k)]
            for i in range(n):
                j,u=divmod(i,k)
                g=w+delta*(ends[(j+1)%m]-ends[j])*u/(2*k)
                assert g>4*delta
                assert sum(x[(i+t)%n] for t in range(k))==g+delta*ends[j]/2
                confined+=1
    assert bad_end and bad_turn
    print("ring identities",count,"confined starts",confined)
    print("wrong terminal sign/removal",bad_end,"wrong wrap",bad_turn)

def U(n):
    # Coefficients of U_n(cos t)=sin((n+1)t)/sin t in ascending powers.
    p=[0]
    q=[1]
    for _ in range(n):
        r=[0]+[2*x for x in q]
        for i,c in enumerate(p):
            r[i]-=c
        p,q=q,r
    return q

def radial(q):
    # (sin t)^(-1) d^2/dt^2 [sin t * q(cos t)].
    out=[-((i+1)**2)*c for i,c in enumerate(q)]
    for i,c in enumerate(q):
        if i>=2:
            out[i-2]+=i*(i-1)*c
    return out

def det(A):
    # Exact fraction-free elimination.
    a=[list(row) for row in A]
    n=len(a)
    last=1
    sign=1
    for i in range(n-1):
        if a[i][i]==0:
            t=next((j for j in range(i+1,n) if a[j][i]),None)
            if t is None:return 0
            a[i],a[t]=a[t],a[i]
            sign=-sign
        for j in range(i+1,n):
            for k in range(i+1,n):
                x=a[i][i]*a[j][k]-a[j][i]*a[i][k]
                assert x%last==0
                a[j][k]=x//last
        last=a[i][i]
    return sign*a[-1][-1]

def evaluate(poly,x):
    return sum(c*x**i for i,c in enumerate(poly))

def chamber_checks():
    for n in range(64):
        q=U(n)
        assert q[-1]==2**n
        assert radial(q)==[-((n+1)**2)*c for c in q]
    bad=0
    for m in range(2,13):
        x=[2*m-3*i for i in range(m)]
        polys=[U(n) for n in range(m)]
        A=[[evaluate(p,z) for p in polys] for z in x]
        d=det(A)
        assert d==2**(m*(m-1)//2)*prod(x[i]-x[j] for i in range(m) for j in range(i))
        lap=0
        for i,z in enumerate(x):
            B=A[:]
            B[i]=[evaluate(radial(p),z) for p in polys]
            lap+=det(B)
        exact=m*(m+1)*(2*m+1)//6
        assert lap==-exact*d and d!=0
        bad+=lap!=-sum(j*j for j in range(m))*d
        for i in range(1,m):
            B=A[:]
            B[i]=B[i-1]
            assert det(B)==0
    assert bad==11
    print("Chebyshev radial polynomials 64, chamber determinants 11, wrong zero-based rates",bad)

def atan_bounds(d):
    # Alternating series. Last kept index 39 is odd.
    lo=sum(F((-1)**i,(2*i+1)*d**(2*i+1)) for i in range(40))
    return lo,lo+F(1,81*d**81)

def cube_bounds():
    lo5,hi5=atan_bounds(5)
    lo239,hi239=atan_bounds(239)
    # Machin's identity by the tangent addition formula.
    p0,p1=16*lo5-4*hi239,16*hi5-4*lo239
    # c_*^3 = 9 pi^2 / 4.
    D=10**30
    left,right=2*D,3*D
    while right>left+1:
        mid=(left+right)//2
        if 4*F(mid,D)**3<9*p0**2:left=mid
        else:right=mid
    assert 4*F(left,D)**3<9*p0**2<9*p1**2<4*F(right,D)**3
    print("c_* in",left,right,"scaled by 10^30")
    for w in (F(1),F(5,4),F(3,2),F(9,5),F(2),F(5,2),F(3)):
        assert w+p0**2/(3*w*w)>F(right,D)
    # Factorization of objective drop: scale w by its minimizer.
    for t in (F(i,13) for i in range(1,54)):
        assert 2*t+1/t**2-3==(t-1)**2*(2*t+1)/t**2

if __name__=="__main__":
    ring_checks()
    chamber_checks()
    cube_bounds()
```

```python
"""Rational wrap, cyclic frequencies, and normalizations. Python 3 only."""
from fractions import Fraction as F
from math import gcd
from random import Random

rng=Random(17122026)
seen=equations=missing=badturns=badorder=0
for m in range(2,20):
    rho=4*sum((j-F(m-1,2))**2 for j in range(m))
    assert rho==F(m*(m*m-1),3)
    for q in range(1,m):
        order=[(i*q)%m for i in range(m)]
        if gcd(m,q)!=1:
            assert len(set(order))<m
            badorder+=1
            continue
        seen+=1
        assert sorted(order)==list(range(m))
        # Coefficient cubed after minimization and removal of pi^2.
        assert F(27,4)*rho/q**3*(F(q,m)**3)==F(9,4)*(1-F(1,m*m))
        for a in (1,2,5,9):
            k=q*a
            N=m*a
            y=[rng.randrange(-10,11) for _ in range(N)]
            z=[0]
            for x in y:
                z.append(z[-1]+x)
            w=F(3,5)
            e=[z[(i+1)*a]-z[i*a]-w for i in range(m)]
            for u in range(a):
                def V(j):
                    return z[(j%m)*a+u]+(j//m)*z[-1]
                def f(j):
                    return j*w+z[(j%m)*a+u]-z[(j%m)*a]-w*u/a
                cyc=0
                for t in range(m):
                    i=order[t]
                    observed=sum(y[(i*a+u+b)%N] for b in range(k))
                    gap=V((t+1)*q)-V(t*q)
                    assert gap==observed==V(i+q)-V(i)
                    cyc+=gap
                    err=sum(e[(i+j)%m] for j in range(q))
                    assert f(i+q)-f(i)+err==observed
                    missing+=f(i+q)-f(i)+e[i]!=observed
                    badturns+=V((i+q)%m)-V(i)!=observed
                    equations+=1
                assert cyc==q*z[-1]
assert min(missing,badturns,badorder)>0
print("coprime ratios",seen,"cyclic window checks",equations)
print("wrong single-error correction",missing,"dropped wraps",badturns,
      "non-reduced orbits rejected",badorder)
```

```python
"""Compare reference and actual windows coefficient by coefficient."""
from math import gcd
tests=bad=0
for m in range(2,12):
 for q in range(1,m):
  if gcd(m,q)!=1:continue
  for a in (5,11,17):
   for r in range(m):
    N0=m*a;N=N0+r;k0=q*a
    for k in range(k0-3,min(k0+4,N0)):
     D=abs(k-k0)+2*m+1
     for s in range(N):
      old=[(s+i)%N for i in range(k)]
      new=[((s if s<N0 else 0)+i)%N0 for i in range(k0)]
      retained=[j for j in old if j<N0]
      small=min(len(retained),len(new))
      assert retained[:small]==new[:small]
      assert abs(len(retained)-k0)<=D
      pieces=[new[small:],retained[small:],[j for j in old if j>=N0]]
      assert all(len(p)<=D for p in pieces)
      assert sum(1+sum(a+1!=b for a,b in zip(p,p[1:]))for p in pieces if p)<=3
      assert sum(map(len,pieces))==len(set(old)^set(new))
      if s>N0 and set(new)!={(s+i)%N0 for i in range(k0)}:bad+=1
      tests+=1
assert bad>0
print('PASS reference windows',tests,'wrong extra-start convention detected',bad)
```
