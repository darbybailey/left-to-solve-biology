# Improving flips on NK rings at every width

Darby Bailey (@darbybailey) with OpenAI Codex · 17 December 2026

Supplementary mathematical note for [Left to Solve](https://lefttosolve.com/biology/p/nk-model-uniform-local-maxima-growth-constant). Submitted for independent review. All exact arithmetic is local and reproducible. We claim neither external verification nor priority.

**Pairwise comparisons.** At a fixed string, two comparisons with its neighbors use old table entries in common. If a fraction x of each comparison's old entries is shared, the correlation of the two signs exceeds the maximum-entry model by at least x(1−x)/500 whenever 0<x<1, for every log-concave input density. The same quantitative bound holds for a larger class including non-log-concave, asymmetric Gaussian mixtures. In particular, at five sites with K=2 the variance of the number of improving flips for uniform entries is 1373003/665280, exceeding the maximum-entry value by 5233/60480.

**Whole-ring probabilities.** For every fixed width and atomless entry law we prove a local estimate for the count of improving flips that remains valid as either edge is approached. For uniform K=2 we enclose the first two coefficients of the log growth rate at the peak and prove a finite marked error bound. An independent integer-grid method gives exact probabilities in polynomial time at fixed width, replays the open chains used in the certificate, and yields the full five-site distribution.

[Our earlier finite-ring note #13122](https://github.com/darbybailey/left-to-solve-biology/blob/8e562f82895119bba7e0d48408382c30a2c62a7d/notes/nk-model-uniform-local-maxima-growth-constant/darbybailey-2.md) treated the K=1 pair under general laws and gave a K=1 variance formula. [Our subsequent note #13128](https://github.com/darbybailey/left-to-solve-biology/blob/643bb9711f39f749c7421469da408f02930e5d2c/notes/nk-model-uniform-local-maxima-growth-constant/darbybailey-3.md) considered whole-ring minima for K=1 and block upper bounds. Neither earlier proof is needed. This gives no narrower interval for a peak-probability growth constant and does not resolve the whole-ring lower problem for K≥2.

Part I proves the bound. Part II extends the distributions covered and proves an exact threshold for smoothing two independent bounded shifts. Part III applies these comparisons to ring variance. Part IV studies the full marked transfer. Part V counts integer grids and checks the five-site ring. Parts IV–V can be read independently of I–III. Their section numbers run consecutively and their k denotes the width, written n in Parts I–III. Reproducible arithmetic follows the proofs.

# Part I. A quantitative lower bound for every overlapping pair

## Theorem

For a log-concave probability density on the line, compare a sum of n old entries with an independent sum of n fresh entries. Make two comparisons sharing precisely j old entries. All distinct entries are independent and identically distributed. Let d_{n,j} be the correlation of the two comparison signs. For every n≥2 and 0<j<n, setting x=j/n, we have

    d_{n,j} > x/(4−x) + x(1−x)/500.

The joint win probability is (1+d_{n,j})/4 by exchangeability. The first term is the corresponding sign correlation if only the two largest entries, one on each side, are compared in each test. In that model a joint win occurs if the largest of the 4n−j entries is shared, or if the largest lies in an unshared old position and the other test also wins, conditionally with probability 1/2. The second term here is uniform in the input density, with no symmetry or characteristic-function monotonicity requirement.

In the [adjacent NK landscape of Limic and Pemantle (2004)](https://doi.org/10.1214/009117904000000081), n=K+1 and each single flip gives one such comparison at a fixed string. In any family of these tests using pair-specific old overlaps j_{ab} and independent fresh entries, the variance of the number of wins equals the number of tests divided by four plus half the sum of the pair correlations over unordered pairs. Thus the theorem also gives a variance bound. It does not order the probabilities of winning all tests.

We prove a terminal-overlap estimate by projection onto the rank of the shared sum. This reduces a lower bound for the original asymmetric comparisons to an upper bound for an auxiliary symmetric sum. An orthogonal expansion then transfers the terminal estimate to all overlaps. No numerical quadrature is needed.

Write X for the input. Log-concavity gives boundedness and at least exponential decay of the tails by secant bounds on the log density, hence finite variance. We normalize it to mean zero and variance one. Convolution and reflection preserve log-concavity. For the convolution assertion, a nonnegative density f with interval support is log-concave precisely when the kernel f(x−y) has nonnegative two-by-two minors for ordered arguments, by decreasing increments of log f. The corresponding minor of a composition of two kernels is the integral over ordered intermediate arguments of the product of their respective minors, by expanding and interchanging variables. All density statements may use the continuous version on the interior of the support.

## 1. Reducing a lower bound to an upper bound

Let S_m be a sum of m draws and let D_m=S_m−S′_m for an independent copy. Put H_m(t)=Pr(|D_m|≤t) for t≥0. Write D=D₁, and use p_m for the density of D_m and p for p₁. Independent copies are used throughout.

Write h=n−j, d=d_{n,j}, Y=S_j and F for its distribution function. Given Y the two signs are conditionally independent with common conditional mean

    b(Y)=E[sgn(Y−Y′) H_h(|Y−Y′|) | Y].

This follows by writing a sign as that of Y−Y′+D_h. Thus d=E b(Y)². Projecting onto 2F(Y)−1 of second moment 1/3 gives

    d ≥ 3(E[H_h(|Y−Y′|) |F(Y)−F(Y′)|])² = (1−P)²/3,

where P is the probability that the range of three iid Y values is at most |D_h|. The inequality follows by swapping Y,Y′ in the inner product. For the identity insert a third Y between Y,Y′, an event of probability 1/3 independent of their three order statistics.

For fixed u>0 set A(v)=F(F⁻¹(v)+u)−v for 0<v<1. This is a nonnegative concave function because the ratio of the density of Y at x+u to its value at x decreases weakly with x on its support, including after the numerator drops to zero. On compact subintervals of (0,1), A is absolutely continuous with derivative equal almost everywhere to this ratio minus one. By conditioning on the minimum of three or two draws, respectively,

    Pr(range≤u)=3∫₀¹ A(v)² dv ≤ 4(∫₀¹ A(v)dv)² = H_j(u)².

This is the one-dimensional first-to-second moment case of Berwald’s inequality, for which see [Langharst and Putterman](https://arxiv.org/abs/2210.04438). For a direct proof put B=2∫A. The graph lies above a tent from the endpoints to a maximum, so B≥max A using one-sided limits. The lengths L(t) of the superlevel intervals are concave in t for 0≤t≤max A by interpolation of their endpoints. Thus L(t)−(1−t/B)_+ changes sign at most once, from positive to negative, since L(0)=1 and the comparison is nonpositive beyond max A. The integral of the difference is zero, hence its first moment is nonpositive. This gives ∫A²=2∫t L(t)dt≤B²/3.

Consequently

    d ≥ (1−E H_j(|D_h|)²)²/3.                                     (1)

Throughout the next four sections set r=n−1=j, h=1. Thus we will bound

    e=E H_r(|D|)²,    d_{n,n−1} ≥ (1−e)²/3.                            (2)

At n=2 we have e=1/3 by the probability integral transform.

## 2. The three-entry case

Here n=3 and r=2. Write Q for the quantile function of |D| and q(v)=H₂(Q(v)). Since p decreases on the positive side, Q is convex, with Q(0)=0. Relative to independent uniform ranks this implies

    Pr(U+V≤x) ≥ v²/2,      Pr(|U−V|≤x) ≤ 2v−v²,

where U,V are independent copies of |D| and x=Q(v). Indeed sums of ranks at most v suffice in the first event, and differences of ranks at most v are necessary in the second.

In the other direction the survival function of |D| is log-concave. This follows by integrating the decreasing ratio p(t+a)/p(t) for any a>0 against the density conditioned on t≥x, so the survival ratio decreases as x increases. Hence the quantile transformation from a unit exponential to |D| is concave and vanishes at zero. Reversing the two preceding comparisons with exponential inputs yields

    Pr(U+V≤x) ≤ v+(1−v)log(1−v),     Pr(|U−V|≤x) ≥ v.

These right sides are the distribution functions of the sum and absolute difference of two unit exponentials, evaluated at −log(1−v).

The average of the two probabilities is q(v), by the independent fair signs. Under uniform magnitudes in [0,1] the corresponding function is q₀(v)=v−v²/4. Adding the bounds and using log(1−v)≤−v gives

    3v/2 ≤ g(v)=q(v)+q₀(v) ≤ 2v−v²/4.

Consider e−∫q₀²=∫(q−q₀)g. Each term is a weighted probability that one distinguished magnitude beats the absolute signed sum of the other two. At three ordered ranks x<y<z, if the magnitudes form a triangle then every centre wins with probability 1/2. Otherwise only the largest wins and does so surely. By convexity the triangle for Q can occur only if x+y>z, the uniform triangle event. Summing the six orderings, the two permutations of the nondistinguished entries cancel the factor 1/2. Thus the difference is exactly the integral of

    g(z)−g(x)−g(y)

over 0<x<y<z<1 with x+y>z and Q(x)+Q(y)<Q(z). No equality sets of positive measure occur. For t=x+y−z the integrand is at most a(z)−3t/2 with a(z)=z/2−z²/4. For fixed t,z the x-section lies between t and (z+t)/2. Its length is at most (z−t)/2 where the integrand can be positive, since 0<t<2a(z)/3<z there. Integrate the positive part over this enlarged region to obtain

    e ≤ ∫₀¹ q₀² + ∫₀¹ [z a(z)²/6 − a(z)³/27] dz
      = 53/240 + 11/2880 − 1/3780 = 13571/60480.

## 3. An absolute-moment comparison

For n iid copies V_i of D use the notation

    Z_i = sgn(V_i) H_r(|V_i|)/√e.

These are iid symmetric variables with variance one. Conditional on V_i, the expected sign of the sum of the n copies is √e Z_i. Therefore

    n√e = E[sgn(∑V_i) ∑Z_i] ≤ E|∑Z_i|.                              (3)

Let A(t)=E cos(tZ₁). Independently introduce iid reference variables U_i with a symmetric unimodal density, finite first moment and characteristic function B(t). Use the absolute-moment formula

    E|W| = (2/π)∫₀^∞ [1−E cos(tW)] dt/t²,

obtained by Tonelli, scaling and the Dirichlet integral after integration by parts. At an even n the convex tangent gives Aⁿ≥nABⁿ⁻¹−(n−1)Bⁿ. Allowing an integrated correction R_n for odd n, we obtain

    E|∑Z_i| ≤ n E|Z₁+U₂+⋯+U_n| − (n−1) E|∑U_i| + R_n
             ≤ n M(n−1,1) − (n−1) M(n,0) + R_n,                    (4)

where M(m,x)=E|x+U₁+⋯+U_m|. The second bound uses Jensen since u↦M(m,√u) is concave. Its derivative for u>0 is Pr(|∑U_i|≤√u)/(2√u), nonincreasing by symmetric unimodality of the sum. Also the shift sign is immaterial.

Take R_n=0 for every even n. For n=4 through 7 use uniforms on [−a,a] with a=7/4, so B(t)=sin(at)/(at). For n=5,7 the following section proves the valid choice

    R_n = (2/3)[.445ⁿ · .71 + (2n−2) · .23ⁿ · a/3].                (5)

## 4. Odd powers

We first show A(t)≥−.445 for all n≥5. We will use sinc(s)=sin(s)/s≥−.23 on the real line. It suffices to treat π<s<1/.23, where x=s−π<1.23. On [0,1.23] the function sin x−.23x is increasing since cos x≥1−x²/2>.23. At 1.23 the upper Taylor polynomial x−x³/6+x⁵/120 is below .95<.23(π+1.23).

Write |D| as a mixture of uniforms on [0,b] by integrating the level indicators of its decreasing density. For a component of width b, H_r maps this uniform to a law whose density on [0,H_r(b)] is at least 1/(2b p_r(0)), by the derivative bound on H_r. Thus it contains a uniform component of mass H_r(b)/(2b p_r(0)). The mean of these masses is exactly

    E[p_r(|D|)]/p_r(0)=p_{r+1}(0)/p_r(0).

Indeed average the integral of 2p_r over [0,b] divided by 2b p_r(0). Reflection by a fair sign and positive rescaling preserve the same uniform mixture masses, so

    A(t) ≥ −1 + .77 p_{r+1}(0)/p_r(0).

Let b_j=binom(2j,j)/4^j. The ratios p_{m+1}(0)/p_m(0) are nondecreasing for m≥1. In fact p_m(0) is the integral of the mth power of the nonnegative characteristic function of D, divided by 2π. This function equals the squared modulus of the characteristic function of X and is integrable by Plancherel since a log-concave probability density on the line is bounded and square integrable. Apply Cauchy–Schwarz.

Also p_r(0)≥b_{r−1} p(0). To see this rescale so that p(0)=1/2. Log-concavity of the survival of |D|, as in §2, gives Pr(|D|>x)≤exp(−x) from the tangent at zero. Replace each D in the r-fold convolution at zero by a symmetric Laplace variable with this exponential magnitude. This can only lower its value, since the remaining convolution is symmetric unimodal. For r Laplace variables the sum is a difference of two independent Gamma(r,1) variables, giving density at zero b_{r−1}/2 by squaring and integrating the gamma density. Hence

    p_{r+1}(0)/p_r(0) ≥ [p_{r+1}(0)/p(0)]^(1/r) ≥ b_r^(1/r)
                       ≥ (35/128)^(1/4) > .555/.77      (r≥4).

The last comparison uses b₀=1 and the increasing ratios b_{i+1}/b_i=(2i+1)/(2i+2). This proves A≥−.445.

For odd n bound the pointwise defect

    n A Bⁿ⁻¹ − (n−1) Bⁿ − Aⁿ
       ≤ (−A)_+ⁿ + (2n−2)(−B)_+ⁿ.

For A≤0 this follows by dropping the nonpositive first term. For A≥0 and B≥0 use convexity. For A≥0 and B<0 maximize over A at |B|. Now A≥1−t²/2, so the first penalty occurs only for t≥√2 and is at most .445ⁿ. The second occurs only for t≥π/a and is at most (2n−2)·.23ⁿ. Integrate against 2 dt/(πt²) using π>3 and 1/√2<.71 to get (5).

## 5. Terminal bounds at all widths

For 4≤n≤7 repeated integration of the positive part and |x|=2x₊−x give

    M(m,x) = 2 ∑_{i=0}^m (−1)^i binom(m,i) [x+(m−2i)a]_+^(m+1)
                / [(2a)^m (m+1)!] − x.

Divide the right side of (4) by n and square to get an upper bound on e by (3). Together with §§1–2 this gives the following small cases. For clarity the third column reports the smallest gap from the theorem's right side using (2) at j=n−1 and the linear bound of §6 at every j<n−1. The calculations use the unrounded values.

| n | Upper bound on 10⁶ e | Lower bound on 10⁶ times the gap |
|---:|---:|---:|
| 2 | 333334 | 4791 |
| 3 | 224389 | 80 |
| 4 | 165872 | 779 |
| 5 | 133364 | 32 |
| 6 | 109170 | 1090 |
| 7 | 93352 | 1031 |

For n≥8 use standard normals as the reference in (4), so B(t)=exp(−t²/2)≥0. By §4 we may take R_n≤(2/3)·.71·.445ⁿ for odd n. Write c=√(2/π). The normal absolute moment is M(m,0)=c√m. The second derivative in x of M(m,x) is twice the centred normal density of variance m at x, at most c/√m. Therefore M(m,1)≤c(√m+1/(2√m)). Put s=√(1−1/n). Equations (3) and (4) yield

    √(n e) ≤ c[1 + 1/(2 n s (1+s)²)] + R_n/√n ≤ c(1+.15/n).

For the algebra use n(s−1)+1/(2s)=1/[2ns(1+s)²]. For the last bound, s>.935 gives 1/[2s(1+s)²]<.148. At n=9 we have R_n √n/c<.002 by c>.79, and the bound on this quantity decreases thereafter. At even n it is zero.

We conclude that the terminal slope satisfies

    n(1/3−d_{n,n−1}) ≤ n(2e−e²)/3 < 4/(3π) < .4247.              (6)

Indeed u↦2u−u² increases up to one. Substitute the upper bound on e to obtain at most 4/(3π) times

    (1+.15/n)² [1−(1+.15/n)²/(πn)]
       ≤ (1+.303/n)(1−1/(πn)) < 1.

## 6. Orthogonal expansion and a first-order bound

Fix n and let T=2F_n(S_n)−1 with F_n the distribution function of S_n. Thus T is uniform on [−1,1], and its conditional expectation on j old entries is the common conditional mean of the two signs. Use a [Hoeffding decomposition](https://doi.org/10.1214/aoms/1177730196), expanding T by multiplying the commuting factors P_i+(I−P_i), where P_i averages over old entry i. Distinct subsets selecting I−P_i give orthogonal terms, since some coordinate is centred in one term and absent from the other. Permutation symmetry makes equal the squared norms within any one degree. Let w_l denote their total at degree l, the number of centred coordinates. Then

    d_{n,j}=∑_{l=1}^n w_l C_l(j),      C_l(j)=binom(j,l)/binom(n,l),
    ∑ w_l=1/3,        ∑ l w_l = n(1/3−d_{n,n−1}).

Indeed conditional expectation on the j entries retains exactly the subsets contained in them. In particular

    d_{n,j} ≥ w₁ x,     d_{n,j} ≥ 1/3 − (1−x)∑ l w_l.             (7)

For the latter bound, a uniform l-subset has probability at most l(1−x) to use an entry outside the j.

We claim

    w₁ ≥ n b_n².                                                     (8)

The projection onto S_n uses only degree one. Its squared norm is (E|D_n|)²/(4n), since by exchangeability E[T S_n]=E[sgn(D_n)S_n]=E|D_n|/2. We show E|D_n|≥2n b_n.

Let L be a standard Laplace variable with density exp(−|t|)/2. Both D and L have variance two. For convex g with the relevant expectations finite,

    E g(D²) ≤ E g(L²).

Indeed the log ratio of the densities of |D| and |L| is concave on the positive support. Thus the first exceeds the second on an interval. Unless the densities agree, equal mass and equal second moment force negative differences on both sides, with two finite positive crossings, allowing jumps to zero at support endpoints. Subtract the affine line through g at the squares of the crossings. The remainder is nonpositive between the squared crossings and nonnegative outside, proving the claim after integration.

For a sum R of the other n−1 independent symmetric unimodal variables, u↦E|R+√u| is concave as in §3. Since D is symmetric, replacing the differences one by one by L can only decrease the expected absolute value of the sum. The resulting Laplace sum is U−V for independent Gamma(n,1) variables. Then U+V has mean 2n and is independent of U/(U+V), whose density is proportional to t^(n−1)(1−t)^(n−1) on (0,1) by the change of variables. The mean absolute value of twice this ratio minus one equals b_n by integrating the derivative of tⁿ(1−t)ⁿ on (0,1/2). This establishes (8).

## 7. Interpolating all overlaps

The small table in §5 now handles n≤7. For n≥8 the second bound in (7) and (6) prove the theorem for x≥7/8, since

    4/[3(4−x)] − x/500 > .4247

at 7/8 and is increasing. The sequence n b_n² increases by its successive ratio (2n+1)²/(4n(n+1)). For n=8, the remaining x≤3/4 are covered by (8) since 8b₈²>.3085 and 1/(4−x)+(1−x)/500 increases to less than .3085 on that interval.

For n≥9, w₁≥9b₉²>c₀=.3095. Hence x≤.76 is covered directly since 1/(4−.76)+.24/500<c₀. For .76≤x≤7/8 remove mass c₀ at degree one. The remaining mass 1/3−c₀ has mean degree less than five because

    .4247−c₀ < 5(1/3−c₀).

As a function of l the sequence C_l(j) decreases and is convex. Its successive drops are C_l(j)(n−j)/(n−l), and the ratio of successive nonzero drops is (j−l)/(n−l−1)≤1. Jensen on the linearly interpolated sequence now gives

    d_{n,j}/x ≥ c₀ + (1/3−c₀) ∏_{i=1}⁴ (nx−i)/(n−i)
              ≥ c₀ + (1/3−c₀) ∏_{i=1}⁴ (9x−i)/(9−i).

The factors are positive and increasing with n. On [.76,7/8] the derivative of the last polynomial increases to less than .08, whereas the derivative of 1/(4−x)+(1−x)/500 exceeds .09. At 7/8 the polynomial still exceeds this target by 204689/2752512000. This proves the theorem for every overlap.

# Part II. Weaker shape conditions and bounded shifts

## Results

Use the two sum comparisons, width n and shared old count j from Part I. Their sign correlation satisfies

    d_{n,j} > x/(4−x) + x(1−x)/500,     x=j/n,   0<j<n.            (1)

Here are two extensions of its input hypothesis.

* At a given width n, it suffices that X have a bounded probability density, that D=X−X′ have a symmetric unimodal density with log-concave survival on [0,∞), and that the sum of n−1 draws have a bi-log-concave distribution function. The terminology means that its distribution function and survival function are both log-concave, as in [Dümbgen, Kolesnyk and Wilke](https://arxiv.org/abs/1508.07825).
* For every width simultaneously it suffices to take X=G+Z, where G is standard normal and independent of an arbitrary Z supported on an interval of length at most 14/5. The same holds after any common change of location or nonzero scale. For example, a binary shift ±7/5 with both probabilities positive gives a non-log-concave density. With equal probabilities it is bimodal. With unequal probabilities it is asymmetric.

For the second result we prove a separate smoothing statement. For any m≥2 independent shifts Z_i, each supported on an interval of length at most 14/5, their sum plus independent centred Gaussian noise of variance m has a log-concave density. Neither identical shift laws nor symmetry are needed. In the two-shift problem the exact largest half-width ensuring log-concavity is the positive solution a of

    a²=2(1−exp(−2a²)).                                             (2)

This threshold concerns the smoothing statement. It is not a claim of sharpness for (1).

## 1. The weaker criterion

In §1 of Part I let F denote the distribution function of the sum of n−1 draws, the only shared size at which that rank comparison is needed. For u>0 write A(v)=F(F⁻¹(v)+u)−v. Now A(v)/v is nonincreasing and A(v)/(1−v) nondecreasing, by decreasing increments of log F and of the log survival respectively. The distribution function is strictly increasing in the interior of its support. Indeed a plateau at an intermediate level would by log-concavity preclude all subsequent increases.

For t>0 write E_t={v∈[0,1] : A(v)≥t}, using one-sided limits, and let L(t) be its length. If 0<s<t≤max A and r=s/t, the two ratio bounds imply

    r E_t + (1−r)[0,1] ⊆ E_s.

For a point to the left of v in E_t use the first ratio, and to the right use the second. The length of this sum is at least r L(t)+1−r, by retaining r E_t and the additional interval at its rightmost point. Thus (1−L(t))/t is nondecreasing up to the maximum. This yields exactly the single crossing against (1−t/B)_+ for B=2∫A as in Part I, since B≥max A by the same tent bound. In particular 3∫A²≤4(∫A)², the required rank estimate.

The hypotheses on D suffice for §§2–5 of Part I. In particular the survival comparison with the exponential in §§2 and 4 is immediate. Convolution preserves symmetric unimodality by writing symmetric decreasing densities as mixtures of centred uniform densities, whose pairwise convolutions are symmetric unimodal. The bounded input density suffices for Plancherel, and the survival bound gives at least exponential tails of D. This implies finite variance for X by conditioning X′ to lie in a bounded interval of positive probability.

For §6 normalize X to variance one. Write L for the standard symmetric Laplace variable. To compare D² and L², the log survival ratio of |D| against a unit exponential is concave and starts at zero. The survival difference is therefore nonnegative initially and nonpositive finally, unless it vanishes identically. The same sign pattern holds for the survival difference of D² and L². Its integral is zero by equal means. Integrating against a nondecreasing derivative of a convex function now gives a nonpositive difference in expectations. One may first use convex functions with bounded derivative and then approximate from below by affine supporting lines and their finite maxima. This proves the same convex-order comparison. All other steps of §§6–7 apply, giving (1).

## 2. Reduction to binary shifts

For a bounded sum S of independent shifts, let f be its convolution density with a centred Gaussian of variance v. Differentiating under the integral gives the familiar identity

    (log f)″(x) = −1/v + Var_x(S)/v²,

where the subscript weights the product law by exp(−(S−x)²/(2v)) and normalizes it. For related log-Hessian bounds see [Brigati and Pedrotti (2025)](https://doi.org/10.1214/25-ECP717). Thus we need an upper bound v for this weighted variance at every x.

It suffices to prove the variance bound for independent binary shifts before weighting. Fix x and the current weighted mean m₀. Hold all original marginal laws but one fixed. As a function of that remaining coordinate z, let h(z) and k(z) be the conditional weighted means of S and of (S−m₀)², respectively. These are continuous on the supporting compact interval and independent of the choice of the remaining marginal. Every choice of weighted marginal there is attainable by dividing it by the strictly positive continuous conditional normalizer and renormalizing the original marginal.

Among all weighted marginals with average h equal to m₀, the largest average k is attained by one supported on at most two points. Indeed the top of the vertical slice at m₀ of the convex hull of the compact plane curve (h,k) lies on a supporting line. The endpoints of its face belong to the curve. This argument also applies to a degenerate line or point. Replace that original marginal accordingly. Repeat for each coordinate, preserving the mean without lowering the variance. After translating the shifts and x, each coordinate can now be written as a fair or biased sign times an amplitude in [0,a], where a bounds the half-width. Represent a deterministic shift by amplitude zero and a dummy fair sign.

## 3. The exact bound for two shifts

Let α≥β≥0 be the two amplitudes. We prove

    Var_x(S) ≤ a²/(1−exp(−4a²/v))                                    (3)

for α≤a, a>0. For β=0 this is immediate. Otherwise under the weighted law the two signs have means u,w and covariance −δ. Put A=1−u², B=1−w² and r=2αβ/v. The odds ratio of the two diagonal probabilities multiplied together to the two off-diagonal probabilities multiplied together is exp(−2r), by the Gaussian weight. Hence δ>0. Substitution of the four probabilities gives

    δ = C − √(C²−AB),          C=coth r + u w.

Indeed δ²−2Cδ+AB=0 and the smaller root is selected by |δ|≤√(AB). The variance is α²A+β²B−2αβδ. Replacing u,w by their absolute values in the formula can only decrease δ. Use these nonnegative means for an upper bound on variance.

For fixed nonnegative u,w, consider δ as a function of r. It satisfies

    δ′/δ = 1/[sinh²(r) √(C²−AB)] ≤ 1/sinh r ≤ 1/r.

Thus δ(r)/r decreases. With R=2α²/v this yields

    Var_x(S) ≤ α²A + β²(B−2δ(R))
              ≤ α² max(1,A+B−2δ(R)).

Write y=u+w and γ=coth R−1. Since uw≤y²/4,

    A+B−2δ(R)
      = −y²−2γ + 2√(y²+2γ(1+uw)+γ²)
      ≤ −y²−2γ + 2√((1+γ/2)y²+2γ+γ²)
      ≤ 1+γ/2 = 1/(1−exp(−2R)).

For the last inequality bound twice a square root by its argument divided by 1+γ/2 plus 1+γ/2. This proves (3) by monotonicity of s/(1−exp(−4s/v)) in s>0.

At a=7/5 the bound (3) is less than two for v=2 and less than 2.12 for v=3. For general a and v=2 this proves sufficiency through (2). For necessity take two identical fair binary shifts of amplitude a above that root. By varying x the two equal posterior sign means vary continuously from zero to one as x increases from zero to infinity. Choose their common value to satisfy y²=1−3γ/2, which lies in (0,1) since the positive root exceeds 7/5. All inequalities in the equal-amplitude, equal-mean estimate are then equalities, and the variance exceeds two. Existence and uniqueness of the positive root follow by strict concavity in a² of the right side of (2).

## 4. Three shifts

Set v=3 and a=7/5. Write Y for the first two shifts together and ±t for the third, with 0<t≤a. Condition on each value of the third shift under the weighted law. The two conditional variances V_+,V_− of Y are at most 2.12 by (3). Write P,Q for the laws of Y conditional on −t,+t respectively, and put

    D = E_P Y − E_Q Y,      s = V_+ + V_−.

Here D is a local notation for the mean gap. We have 0≤D≤2t because as the centre x changes the weighted mean of Y has derivative Var_x(Y)/3 between zero and one by (3). We will use

    D ≥ (t/7)(s+D²).                                                  (4)

### Proof of (4)

Use all four sign configurations for Y with amplitudes α≥β≥0. Let w_i denote their unnormalized weights when the centre is x, before accounting for the third shift, and y_i their values. Then P and Q have weights w_i exp(±t y_i/3), with the positive exponent for P. For independent draws from P and Q, their mean difference is D and the mean square difference is s+D². For an unordered pair of different indices with absolute value gap 2d>0, its contribution to the latter moment, up to a common normalization, is

    8 w_i w_j d² cosh(2td/3).

The ratio of its contribution to D to this contribution is tanh(2td/3)/(2d). Equal values give no contribution. After dividing this ratio by t it decreases with t d. For d≤7/5 it exceeds .219, for d≤12/5 it exceeds 1/7, and for d≤14/5 it exceeds 1/8.

Only the pair from ++ to −− can have d>12/5. If that happens then d=α+β, αβ>7/5 and β/d>5/12. The weights obey

    w_{++} w_{−−} / (w_{+−} w_{−+}) = exp(−4αβ/3).

The four pairs differing in just one sign have half-gaps α or β. Their combined contribution to the second moment divided by the contribution of the pair from ++ to −− is at least

    β² (w_{++}+w_{−−})(w_{+−}+w_{−+})
        / [d² cosh(2td/3) w_{++} w_{−−}]
      ≥ 4 exp(2αβ/3)(β/d)² / cosh(2td/3) > 1/4.

The last bound uses exp(14/15)>2.54 and cosh(196/75)<7. Combining the four pairs with the exceptional pair gives a weighted average ratio after division by t at least (1/8+.219/4)/(1+1/4)>1/7. This proves (4).

### Bounding the variance

We claim

    2t−D ≤ √(3−V_+) + √(3−V_−).

The right side is at least 3.46−.38s by the endpoint chord bound √(3−u)≥1.73−.38u on [0,2.12]. For t≤1.3 use (4) to bound the left side by 1.3(2−s/7). Otherwise use (4) twice to get the upper bound 1.4(2−s/7−1.3²s²/343). Both upper bounds are below 3.46−.38s on [0,4.24], by checking the right endpoint and derivatives.

The gap of the two conditional means of the full sum is 2t−D. For any conditional mixing probability p of the positive sign the variance of the full sum is therefore at most

    p V_+ + (1−p) V_− + p(1−p)(√(3−V_+) + √(3−V_−))² ≤ 3,

by Cauchy–Schwarz. The case t=0 follows directly from (3).

Thus the required log-concavity holds for two and three shifts. Every integer m≥2 is a sum of twos and threes, so grouping independent Gaussian summands with the shifts and convolving proves the full smoothing statement. In particular for X=G+Z the difference X−X′ and all sums of at least two copies of X are log-concave. This gives (1) for n≥3 by §1. A binary shift ±7/5 in X itself gives a density whose log second derivative at the point of equal posterior sign weights is (7/5)²−1>0, confirming that the class includes non-log-concave inputs.

## 5. Width two for the Gaussian class

Put u=Var Z≤a² with a=7/5. Let W=(Z₁+Z₂−Z₃−Z₄)/2 for iid copies, and let M(x)=E|G+x|, c=√(2/π). Projection onto the sum as in §6 of Part I gives

    d_{2,1} ≥ (E M(W))² / [4(1+u)].

Indeed the difference of two independent two-sums has law 2(G+W). The function M has second derivative c exp(−x²/2). Integrating the degree-three lower Taylor polynomial for exp(−z), z=x²/2, twice gives

    M(x)/c ≥ 1+x²/2−x⁴/24+x⁶/240−x⁸/2688
           ≥ 1+.48x²−(19/600)x⁴                  (|x|≤14/5).

Use 1/240−(14/5)²/2688=1/800 and x⁶≥8x⁴−16x². Also E W²=u and E W⁴≤a²u+3u²/2 by grouping the two independent differences and using E(Z−Z′)⁴≤4a² E(Z−Z′)². Hence E M(W)/c≥1+A u−B u² with A=6269/15000, B=19/400. Dividing this positive quadratic by √(1+u) gives a decreasing function. Its derivative has the sign of (2A−1)+(A−4B)u−3Bu², a quadratic of negative discriminant. At u=49/25 and using π<22/7, the resulting lower bound on d_{2,1} exceeds .143971, sufficient for (1).

# Part III. Ring variance and exact controls

In the adjacent NK model there are N≥n sites, n=K+1. For each table and each input address use independent draws from the common law. Fix a string and compare it to each single-flip neighbor. Only the n affected tables contribute to a comparison after cancellation. Their old input addresses give one common entry per table. Flipping different bits in a table gives distinct fresh addresses, so those fresh entries are independent across comparisons. See [Durrett and Limic (2003)](https://doi.org/10.1214/aop/1068646364) for the adjacent model and [Limic and Pemantle (2004), equation (2.6)](https://arxiv.org/abs/math/0308282) for the maximum-entry comparison.

Let Y be the number of improving flips and Y₀ its counterpart when each comparison is decided by the largest of its old and fresh entries. For 1≤t<N put

    j(t) = max(0,n−t) + max(0,n+t−N),      x(t)=j(t)/n.

These are the overlap and overlap fraction for offset t around the ring. The two terms count the ordinary and wrapped portions of the shifted interval meeting the reference interval. Both signs have mean zero. Their product has expectation d_{n,j(t)}, with d_{n,0}=0 and d_{n,n}=1/3. The latter value follows by comparing a common old sum to two independent fresh sums, each of the three iid sums having the same chance to be largest. Both endpoints agree with the maximum-entry correlation.

Counting ordered pairs by offset and using the factor 1/4 between sign and indicator covariances gives

    Var Y  = (N/4)[1+∑_{t=1}^{N−1} d_{n,j(t)}],
    Var Y₀ = (N/4)[1+∑_{t=1}^{N−1} j(t)/(4n−j(t))].

For every law covered in Parts I or II and N>n≥2, at least one overlap is nontrivial. Hence

    Var Y − Var Y₀ > (N/2000) ∑_{t=1}^{N−1} x(t)(1−x(t)).

For N≥2n−1, each j=1,…,n−1 occurs at two offsets, and the right side is N(n²−1)/(6000n). In particular the wrap-around boundary N=2n−1 has no zero offsets among these pairs. For n≤N<2n−1 write u=N−n. The sum of x(t)(1−x(t)) equals

    [2∑_{t=1}^{u−1} t(n−t) + (n−u+1)u(n−u)]/n²,

with an empty sum interpreted as zero. This follows because the overlap falls from n−1 to n−u, stays at n−u from offset u to offset n when u>0, and then rises. At N=n all the old sets coincide and the two variances are equal.

### A direct uniform calculation

For uniform inputs on [0,1] let F_l and f_l denote the distribution function and density of an l-sum. Given the shared old sum s at overlap j, the conditional mean sign is 2F_{2n−j}(s+n−j)−1. This follows by reflecting the n−j unshared old terms using the uniform law. Thus for 1≤j≤n,

    d_{n,j} = ∫₀ʲ f_j(s) [2F_{2n−j}(s+n−j)−1]² ds.

The distribution function F_l(s) is the sum over 0≤i≤l of (−1)^i binom(l,i)(s−i)₊^l/l!, by subtracting the upper-coordinate violations from a simplex by inclusion-exclusion. Piecewise polynomial integration gives d_{2,1}=103/630, agreeing with #13122. It gives d_{3,1}=2851/26400 and d_{3,2}=3289/15120. For N=5 and n=3 the two nonzero overlaps each occur in five unordered pairs. Consequently

    Var Y₀=87/44,    Var Y=1373003/665280,    Var Y−Var Y₀=5233/60480.

# Part IV. Rare improving flips and the marked growth constant

## Results

Write k=K+1 for the number of consecutive contributions changed by one bit flip, Y for the number of improving single flips at a fixed genotype on an N-site binary ring, and G_N(z)=E z^Y. The local maximum probability is G_N(0). Expected counts of genotypes with m improving flips are 2^N times the probabilities computed below.

1. For fixed k≥2 and any atomless real entry law, the positive exponential base λ(r) of G_N(r) is real analytic for r≥0 and has strictly positive logarithmic curvature for r>0. The coefficient estimate in §2 has relative error tending to zero along **every** sequence with m and N−m tending to infinity.
2. Write log(λ(z)/λ(0))=αz+βz²+O(z³), γ=β/α². For 0≤m=o(N^(2/3)),

       Pr(Y=m) = λ(0)^N (Nα)^m/m! · exp(γm²/N) (1+o(1)).

   This includes fixed m. At m asymptotic to c√N the correction tends to exp(γc²).
3. For uniform entries and K=2, exact bounds give

       .370746651356024 < α < .370746651356025
       .153950576029    < β < .153950576030
       1.120022749573   < γ < 1.120022749574.

   For N≥4 and |z|≤.001, the full marked trace satisfies

       |G_N(z)−λ(z)^N| ≤ 16 λ(0)^N (.36)^N.

   In particular, Pr(Y=m)/λ(0)^N differs from 1, Nα, and Nβ+(Nα)²/2 respectively for m=0,1,2 by at most 16·1000^m·(.36)^N. This follows by Cauchy's coefficient formula.
4. Part V gives a distinct exact method for uniform finite probabilities via integer grids. It works in polynomial time for fixed k and replays all 171 open-chain inputs to the numerical certificate.

**Context.** We use the adjacent ring model of [Durrett and Limic](https://sites.math.duke.edu/~rtd/reprints/paper127.pdf), [Limic and Pemantle](https://doi.org/10.1214/009117904000000081) and [Hwang, Schmiegelt, Ferretti and Krug](https://arxiv.org/abs/1708.06556). [Our earlier #13122](https://github.com/darbybailey/left-to-solve-biology/blob/8e562f82895119bba7e0d48408382c30a2c62a7d/notes/nk-model-uniform-local-maxima-growth-constant/darbybailey-2.md) analyzed the marked distribution for symmetric laws with K=1 using a different spectral structure. Here k is arbitrary, the law may be asymmetric, and the explicit certificate is at K=2. The sharp unmarked results of [mrcoven94 #469](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/469) and [#842](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/842) remain stronger at z=0. This note gives derivatives, uniform complex bounds near zero and finite distributions. It makes no narrower claim for the board's original λ(0).

## 1. Ring trace, simplicity and pressure

Let μ be the atomless common law, F the CDF of the sum of k independent entries, and W_z(t)=F(t)+z(1−F(t)). Assume N≥k. Conditional on the N original entries x_i, a flip compares the corresponding k-term window sum to an independent sum of k fresh entries. In every shared table two different flips access distinct words, both different from the old word, even at N=k. Thus the flip indicators are **conditionally** independent. Their unconditional dependence is retained by integrating

    G_N(z) = ∫ ∏_{i mod N} W_z(x_i+⋯+x_{i+k−1}) dμ^N(x).

Put l=k−1 and work on L²(μ^l). Define

    (T_z h)(x₁,…,x_l) = ∫ W_z(x₁+⋯+x_l+t) h(x₂,…,x_l,t) dμ(t).

By Cauchy–Schwarz, ||T_z||≤max(1,|z|). The l-th power has a bounded kernel given by the product of l successive factors along the concatenation of its input and output tuples. It is Hilbert–Schmidt. Splitting N into two lengths at least l and pairing the two Hilbert–Schmidt kernels proves G_N(z)=Tr(T_z^N) for N≥2l. In particular this does not assume a diagonal trace formula for a merely measurable kernel.

For r≥0 real, A=T_r^l is compact with strictly positive kernel almost everywhere, since F at a sum of k draws is uniform. Its spectral radius R is positive. On the square of the block where all coordinates exceed a median, the kernel is bounded below by 2^(−kl), which gives an exponential lower bound by iteration.

Here are details of the simple leading eigenvalue argument. Compactness gives an eigenvector v of A at modulus R. Since A|v|≥R|v|, for t>R the positive resolvent applied to |v| has norm at least ||v||/(t−R), by its series in A/t. Normalize these outputs and let t decrease to R. Compactness and the resolvent equation give a convergent subsequence with nonnegative unit limit h satisfying Ah=Rh. The adjoint likewise has a nonnegative eigenfunction g at R. Both are strictly positive almost everywhere. Pair A|v|−R|v| with g to get equality. Equality in the integral triangle inequality against the strictly positive kernel forces every peripheral eigenvector to have constant phase almost everywhere, so its eigenvalue is R and it has nonzero pairing with g. This rules out both an independent second eigenvector, by taking a linear combination, and a generalized eigenvector, by pairing its equation with g.

T_r preserves this line and acts there by λ(r)=R^(1/l)>0. On the invariant complement annihilated by g the spectral radius is strictly smaller, by compactness of A. The simple isolated eigenvalue and its projection P_z vary analytically near r by integrating the resolvent on a small enclosing circle. For B_z=T_z−λ(z)P_z the l-th power is Hilbert–Schmidt with locally bounded norm. On a sufficiently small neighborhood of r the spectral radius of B_z is bounded strictly below cλ(r) for some c<1. The power bound follows uniformly by a resolvent circle of radius cλ(r), shrinking the neighborhood if needed. Thus

    G_N(z)=λ(z)^N+O((cλ(r))^N),                                  (1)

since |Tr(B_z^N)|≤||B_z^l||_HS² ||B_z^(N−2l)||. Shrinking again gives exponential relative error. Differentiating the leading eigenvalue equation at zero gives λ′(0)=⟨g,T′₀h⟩/⟨g,h⟩>0, because the fresh comparison has conditional probability 1−F strictly between zero and one almost surely. In particular α>0.

## 2. A local estimate including the approach to both edges

Define a(r)=r∂_r log λ(r), b(r)=r∂_r a(r). For r>0, reweight the joint law by r^Y/G_N(r). Its mean and variance of Y divided by N converge to a(r), b(r), respectively, by (1) and Cauchy estimates. Under this tilt the old entries have density proportional to ∏W_r relative to μ^N. Conditional flips are still independent with success probabilities π_i=r(1−F_i)/W_r, where F_i is F at the i-th old window sum.

Uniformly for r in a compact subinterval of (0,∞), there is c>0 with

    Var_r Y ≥ cN,    |G_N(re^{it})|/G_N(r) ≤ exp(−cN(1−cos t)).   (2)

Indeed select floor(N/k) disjoint k-windows of old entries. In each window let E be the event that all entries lie in the middle half of their rank distribution. Given all old entries outside that window, E has probability at least

    2^(−k) (min(1,r)/max(1,r))^(2k−1)

since at most 2k−1 factors change, including when the ring wraps. On E both F_i and 1−F_i are at least 4^(−k), by comparing to all-low and all-high fresh entries. Thus π_i(1−π_i)≥δ>0 there. The variance bound follows from the conditional variance. The conditional characteristic function is bounded in modulus by exp(−(1−cos t)∑π_i(1−π_i)). Retain just δ times the sum of the selected event indicators. Condition away their disjoint windows successively using the uniform lower probability bound and 1−exp(−δu)≥(1−exp(−2δ))u/2 for 0≤u≤2. This proves (2) without assuming the selected events independent under the tilt.

Consequently b(r)>0. Reflection of the input law gives G_{N,μ}(r)=r^N G_{N,−μ}(1/r), with −μ denoting the law of −X. Hence λ_μ(r)=rλ_{−μ}(1/r). Analyticity at zero now gives a strictly increasing a from zero to one.

For any sequence with min(m,N−m)→∞ let r solve a(r)=m/N. Then

    Pr(Y=m) = λ(r)^N r^(−m) / √(2π N b(r)) · (1+o(1)).             (3)

To prove this, integrate G_N(re^{it})e^(−imt) over [−π,π] with factor r^(−m)/(2π). If r stays in a positive compact interval, finite covers give uniform local analytic estimates from (1) and Taylor expansion. Near t=0 the log eigenvalue difference equals ia(r)t−b(r)t²/2+O(|t|³). On scaling t by 1/√(Nb(r)), the linear term cancels and the integrand normalized by λ(r)^N converges to the standard Gaussian kernel. Inequality (2) and 1−cos t≥2t²/π² dominate the scaled integrand by an integrable Gaussian.

If r tends to zero, use (1) on a disk about zero containing the full circle of integration. Write Λ(z)=log(λ(z)/λ(0))=αz+βz²+⋯ with real coefficients. For all sufficiently small r,

    Re(Λ(re^{it})−Λ(r)) ≤ −(α/2) r(1−cos t),

since 1−cos(jt)≤j²(1−cos t) and the weighted sum of terms of degree at least two is O(r²). The Taylor error in t is now O(r|t|³), and Nb(r) is asymptotic to Nαr and to m. The same scaled Gaussian argument applies, with the exponentially small remainder in (1) negligible even after scaling. Reflection treats r→∞. These cases cover all sequences by subsequences.

For fixed m, Cauchy extraction in (1) gives the leading term λ(0)^N(Nα)^m/m!, by expanding exp(NΛ). For m→∞ and s=m/N→0, the inverse expansion gives r=s/α−2βs²/α³+O(s³). Therefore

    NΛ(r)−m log r = m−m log(s/α)+βm²/(α²N)+O(m³/N²).

Using b(r)∼s and Stirling's formula in (3) proves the stated edge estimate, including sequences with bounded subsequences. Reflection also supplies the opposite-edge formula with the constants of the reflected law.

## 3. A uniform K=2 complex enclosure

For this and the next sections μ is uniform on [0,1] and k=3. On [0,3], 6F(t)=t³−3(t−1)_+³+3(t−2)_+³ by inclusion-exclusion. Let J interchange the two coordinates of a function, and use the bilinear form [v,w]=∫(Jv)w. By relabeling variables [T_z v,w]=[v,T_z w]. In ordinary Hilbert notation T₀*=JT₀J. This is the reflected pairing used by [TheBeems #341](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/341), [#373](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/373) and [mrcoven94 #469](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/469).

Write M_j(z)=∫T_z^j 1 for open-path generating polynomials, g=T₀1, f=g/√M₂(0). Then Jg=g and f is a unit vector. Relative to the orthogonal splitting along f and its complement, write

    A_z=T_z² = ((a_z,b_z),(c_z,D_z)).

Suppress the subscript at zero. The kernel is W_z(x+y+u)W_z(y+u+v). Exact integration as in §6 gives

    a=M₄(0)/M₂(0)=34692509347/88020092160,    .3941<a<.3942,
    s=||Af||²=6264023302667588739881/39344392869224002560000,
    H=||A||_HS²=109424921/653837184.

For the last identity put I(t)=∫₀¹ F(t+x)² dx, and integrate t(I(t)²+I(2−t)²) from 0 to 1 by splitting at the knots of F. Since A*=JAJ and Jf=f, the off-diagonal squared norms coincide. Thus

    ||b||²=||c||²=s−a²<.0622²,     ||D||_HS²=H−2s+a²<.0655².

For |z|≤.001 the Hilbert–Schmidt perturbation is at most 2|z|+|z|² by expanding the two factors. Hence |a_z|>.392, ||b_z||,||c_z||<B=.065, ||D_z||_HS<d=.068. On |u−a_z|=.015, one has

    |b_z(u−D_z)^(−1)c_z| ≤ B²/(.392−.015−d)<.015.

By Rouché's theorem there is exactly one simple root ρ(z) in that circle of

    u=H_z(u)=a_z+b_z(u−D_z)^(−1)c_z.                              (4)

It varies analytically and |ρ(z)|>.377. Its eigenline is spanned by f+y_z with y_z=(ρ(z)−D_z)^(−1)c_z, ||y_z||<.211. In the new splitting along this line and f⊥, T_z is upper triangular because it commutes with A_z and preserves the line. Its diagonal entries are an analytic scalar λ(z) with λ(z)²=ρ(z), and a quotient operator V_z. The latter has norm at most 1.211 by subtracting the top coordinate times y_z after applying T_z. Its square is

    R_z=D_z−y_z b_z,       ||R_z||_HS<.082.

This already proves dominance at zero. The eigenvalue there is the positive λ(0) of §1. The analytic branch agrees locally with §1. The stronger bound in §5 uses no a priori subdominant eigenvalue data.

## 4. The rare-flip constants

Expand (4) as H_z(u)=∑_{j≥0} h_j(z) u^(−j), with h₀=a_z and h_j=b_z D_z^(j−1)c_z for j≥1. Put Q_m(z)=⟨f,A_z^m f⟩. By the reflected pairing and T_z1=z+(1−z)g,

    Q_m=(M_{2m+2}−2z M_{2m+1}+z² M_{2m}) / ((1−z)² M₂(0)).

Resolving the first return to the f-coordinate in block multiplication gives

    h_j=Q_{j+1}−∑_{i=0}^{j−1} h_i Q_{j−i}.

Only coefficients through z² are needed. Keep j through 26. For |u|≥.37 and |z|≤.001 the discarded series is bounded by

    E=B²(d/.37)^26 / (.37−d).

At z=0 the verifier proposes two rational endpoints in (.38,.39), using rounded iteration only to propose them. It checks H₀(u)−u positive at the left and negative at the right even after adding the uncertainty E. Both endpoints are in the Rouché disk, so they enclose ρ=ρ(0). This gives

    .62243605568320926592 < λ(0) < .62243605568320926593.

For h_{ij}=[x^i z^j]H_z(ρ+x), expand the retained powers by the binomial theorem, evaluating each reciprocal power at the interval endpoints. The discarded coefficients are bounded by E·100^i·1000^j by Cauchy on |x|=.01, |z|=.001. Writing ρ(z)=ρ+U z+V z²+⋯ gives

    U=h_{01}/(1−h_{10}),
    V=(h_{02}+Uh_{11}+U²h_{20})/(1−h_{10}),
    α=U/(2ρ),        β=V/(2ρ)−α²,        γ=β/α².

All denominators used for interval division are checked positive. These formulas give the three decimal enclosures in the summary.

## 5. A finite marked trace error

For this bound refine the perturbation to ε=.000668. Each first-order kernel term F₁(1−F₂) has squared integral ≤1/9. Indeed F₁² is increasing in the shared sum and (1−F₂)² decreasing after averaging the separate variables, so the expectation of their product is at most the product of their expectations, each 1/3. The opposite term obeys the same bound. Thus ||A_z−A||_HS≤2|z|/3+|z|²<ε.

Use the fixed deflation L=A−Af f* A/a, extended on the full space. It is zero on f and takes values in f⊥, with restriction D−cb/a. Since |ρ(z)−a|≤.015+ε,

    ||y_z−c/a|| ≤ (ε+(.015+ε+d)·.0622/a)/.309.

This follows by applying (ρ(z)−D_z)^(−1) to c_z−(ρ(z)−D_z)c/a. With R_z also extended by zero on f,

    ||R_z−L||_HS ≤ ε+B||y_z−c/a||+ε·.0622/a < .0037.

For clarity the next bounds use only six low-degree test functions. Put u=T₀³1, M=M₄(0). Then Lh=Ah−u[u,h]/M and

    e₁=||L||_HS²=H−2⟨u,A Ju⟩/M+||u||⁴/M².

Take the six tensor products of normalized shifted Legendre polynomials of total degree at most two on the square. For this orthonormal set S let w_j=∑_{h∈S}||L^j h||². Define e_j=w_j+(e₁−w₁)e_{j−1} for j=2,3,4. Extending S to an orthonormal basis, the omitted vectors contribute at most ||L^(j−1)||²(e₁−w₁). Thus e_j bounds ||L^j||_HS². Exact polynomial integration gives √e_j<r_j for

    (r₀,r₁,r₂,r₃,r₄)=(1,.068,.00307,.000114,.00000341).

Here r₀ is an operator norm bound only. Define p₀=1 and p_j=r_j+.0037∑_{i=0}^{j−1}p_i r_{j−1−i}. Telescoping R_z^j−L^j gives ||R_z^j||_HS≤p_j for 1≤j≤4. With q=.36·.622, the scalar checks give

    p₄<q⁸,    p₁² p_i/q^(4+2i)<3,    1.211 p₁² p_i/q^(5+2i)<16   (0≤i<4).

Write N=4+8j+2i+t with 0≤i<4 and t=0 or 1. The triangular trace splits into λ(z)^N and Tr(V_z^N). The latter is bounded by p₁² p₄^j p_i (1.211)^t using two Hilbert–Schmidt factors and the remaining operator norms. This gives the claimed 16(.36 λ(0))^N.

## 6. Integer transfer used by the verifier

The two triangular charts follow [#37](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/37), [#216](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/216), [#469](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/469) and [#842](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/842). Here we propagate exact integer divided powers with no interpolation or degree truncation in the old entries. Only the mark z is truncated, through degree two.

Store a degree d homogeneous polynomial in the basis

    x^i y^j (1−x−y)^h / (i! j! h!),     i+j+h=d,

on x+y≤1 and in reflected coordinates (1−x,1−y) on the other half. Call the arrays a,b respectively. To compute a lower output from input H(y,u), set t=y+u−1. Then

    F(x+y+u)=P(x+t)−(−x−t)_+³/2,   6P(v)=1+3v+3v²−2v³.

Compute C_l(y)=∫₀¹ (t^l/l!) H(y,u)du for 0≤l≤3 in the one-variable divided basis of degree D=d+l+1. The beta integral on each side of u=1−y adds (−1)^l binom(h+l,l) a_{ij} to slot i and binom(h+l,l) b_{ij} to slot D−i.

For the polynomial part sum x^r C_l/(r!s!) over r+l+s=3 with multiplier −2 if s=0 and 1 otherwise. Multiplication by 1/s! in the one-variable basis is degree elevation by (y+(1−y))^s/s!, implemented by the two binomial factors in the verifier. Expand 1−y=x+(1−x−y) to get the final binom(p,r) factor at slot (p,i). The unweighted integral ∫H is obtained by elevating C₀ by three and multiplying by 6.

For the subtracted term integrate from 0 to 1−x−y. Expand 1−y−u=x+(1−x−y−u), then integrate u by the beta formula. Its correction to slot (p,i) is

    −3 ∑_{j=0}^{d−i−p} binom(d−i−p−j+3,3) a_{ij},

obtained by four prefix sums. The upper output exchanges the two inputs and replaces F by 1−F by reflection. Both marked pieces thus cost O(d²) integer operations per input coefficient and increase d by four. The integral of each basis element is 1/(d+2)!. The inner products in §5 use ordinary binomial multiplication in this basis. The shifted Legendre polynomials before normalization are 1, 2x−1, 6x²−6x+1. Their squared norms are 1, 1/3, 1/5, so no irrational arithmetic is needed.

# Part V. Exact finite distributions by integer grids

## 7. The interpolation theorem

For uniform entries, at every fixed width k≥2 the **whole** distribution of Y on the ring can be computed exactly in polynomial bit complexity in N. The exponent and constants may depend on k. The same conclusion holds for open paths. We give the proof since the arithmetic also supplies an independent check on the two-triangle transfer.

A ring has N old entries and kN private fresh entries, in total D=(k+1)N. An open path of m comparisons has m+k−1 old entries and km fresh ones, so D=(k+1)m+k−1. Replace each entry by an integer from 0 to q, and count assignments with weight z^j when exactly j fresh sums **strictly** exceed the old sums. Write the counted polynomial C(q,z) without normalizing by the number of choices. Thus integer ties count as wins for the old string.

For a ring set P=lcm(1,…,k), and for a path set P=1. Then C(Pt,z) is polynomial in the nonnegative integer t of degree at most D. Consequently, writing Δ for the forward difference in t,

    G_N(z) = Δ^D C(Pt,z)|_{t=0} / (D! P^D)                         (5)

on rings. On paths replace G_N by M_m. All coefficients are rational with denominator dividing D!P^D.

**Determinants.** Expand the weight as

    ∏_i (z+(1−z) 1{fresh sum_i ≤ old sum_i}).

The resulting terms count closed unit-cube polytopes, dilated by q, with any subset of win constraints imposed. These polytopes have interior by taking all old entries near 3/4 and all fresh entries near 1/4. In any square minor of their constraint matrices, first expand along coordinate-bound rows, then along private fresh columns, each supported in at most one remaining row. What remains up to sign is a minor of the old window matrix. Order the selected rows cyclically by window start on the ring, and in ordinary order on the path. Each column is a cyclic interval on the ring and an ordinary interval on the path.

Keep the first row and replace every subsequent row by its difference from the preceding original row. On a path, each column has at most one +1 and one −1. Any square submatrix of a matrix with this property has determinant zero or ±1. Expand along a column of support at most one if possible, otherwise the sum of the rows vanishes. On a ring this property still holds after deleting the first row. That row has at most k nonzero entries, so expanding along it bounds every original minor in absolute value by k.

Thus by Cramer's rule all vertices have denominator dividing P. Applying [Ehrhart's polynomial theorem to the integral dilate, and Ehrhart–Macdonald reciprocity for rational polytopes, Beck and Robins, Chapters 3–4](https://www.math.kth.se/math/GRU/2012.2013/SF2742/texter/BeckRobinsBook.pdf) gives the asserted polynomiality. At q=0 every closed polytope gives one point. The leading coefficient in q is the continuous probability, either by the volume statement or by grid convergence since ties and coordinate boundaries have zero volume. Taking the D-th forward difference proves (5).

For the computations below, we use the equivalent negative-argument rule. On each residue of q modulo P there is a polynomial of degree ≤D with the same leading coefficient. For q≥2, evaluation at −q means the polynomial on the residue of −q, and gives

    C(−q,z) = (−1)^D z^m C(q−2,1/z),                               (6)

where m is the number of comparisons. Indeed apply reciprocity term by term to the closed-polytopes expansion. Interior points have entries in 1,…,q−1 and satisfy each imposed comparison strictly. Subtracting one from every entry preserves each comparison because both sums have length k. The resulting weight counts ties as losses for the old string. Complement every coordinate within 0,…,q−2 to obtain (6). In particular, the leading coefficient can be extracted by D-th differences along *any* residue at consecutive indices, with negative sample arguments handled by (6).

**Algorithm.** No exponential subset expansion is needed in computing the counts. Put

    F_q(s)=∑_{i=0}^k (−1)^i binom(k,i) binom(s−i(q+1)+k,k),

with the binomial zero when its top is smaller than its bottom. This counts k fresh entries of sum at most s by inclusion-exclusion. On states of k−1 consecutive old entries use the shift with one appended entry and weight

    F_q(s)+z((q+1)^k−F_q(s))

at the resulting k-sum s. The sum of all entries of the m-th matrix power counts open paths. Its trace at power N counts rings, with the origin fixed, since a closed shift walk determines the indexed old string and conversely. This finite trace works even if N<2(k−1). For (5), q≤DP, so the number of states (q+1)^(k−1) is polynomial at fixed k. Naive polynomial matrix multiplication already has the asserted complexity. All partial counts have O_k(N log(N+1)) bits, and finite differences and final normalization preserve polynomial bit complexity.

## 8. A second exact replay for all transfer inputs

For k=3, C(q,z) on open paths can be evaluated using fourth differences to accelerate multiplication by the grid matrix. This is independent of the divided-power implementation of §6. Write Q=(q+1)^3. For the polynomial vector B(y,v), the coefficient at mark degree j after a step is

    Q ∑_v B_{j−1}(y,v) + ∑_v F_q(x+y+v) (B_j(y,v)−B_{j−1}(y,v)),

with missing coefficients zero. Start with B=1, keep j=0,1,2, and sum the result over x,y at each length. To fill x=0,…,q for fixed y, initialize differences of orders 0 through 3 at x=0. For order h replace the lower binomial index 3 in F_q by 3−h, using the same truncation convention. The fourth forward difference of binom(s+3,3) with truncation is 1{s=−4}. Hence the fourth difference of the sum uses only terms with v=i(q+1)−x−y−4 in 0,…,q. At most one i contributes. The first, constant term contributes only to order zero. This takes O((q+1)²) integer operations per mark and length for fixed q.

The C++ replay checks the fresh counts and every recurrence entry also by direct summation at q≤5. Across q=0,…,226 it computes the factorial-scaled coefficients (4m+2)! [z^j] M_m(z) by (5) for 0≤m≤56, 0≤j≤2. All 171 integers matched the analytic integration in the Python verifier. This is a local independent algorithm, with no claim of independent nonauthor sign-off.

## 9. The five-site ring

The exceptional size identified in [TheBeems #373](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/373) is especially tractable. For k=3, N=5, the probabilities for Y=0,1,2, in that order, are

    p = 21177583171729 / 227639953981440,
    r = 13230142721903 /  75879984660480,
    s = 26475982826641 / 113819976990720.

The remaining three are s,r,p by reflection. In particular the fifth root of the absolute relative error for peak probabilities satisfies

    .33534797599169889 < (1−p/λ(0)^5)^(1/5) < .33534797599169890.

This uses only the λ(0) enclosure in §4 and two rational fifth-power comparisons. It refines the value at this size. The global ranking proof belongs to [#373](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/373) and [#469](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/469).

Here D=20 and P=6. Two integer algorithms independently evaluate p. Both use the signed sample rule (6), implemented at negative arguments by counting **strict** old wins on the grid with maximum |q|−2. Thus each needed win count at sum s uses F(s−1) instead of F(s) there.

* For grid arguments 6t, −10≤t≤10, sort the five old coordinates. If their multiplicities are m_i, their number of orderings is 120/∏m_i!. Every triple window omits an adjacent pair. Thus for each sorted tuple of total S the weight averaged over all orderings is the average over the 12 undirected Hamilton cycles on its five labeled slots, each cycle contributing the product of the five win counts at S−x_i−x_j over its edges. This uses equal multiplicities under label permutations also in the presence of ties. The code enumerates fresh triples directly and computes the 12 products. Each factor is at most 61³, three fit in 64 unsigned bits and the total before division by 12 is at most 12·61²⁰<2¹²⁸.
* For grid arguments 6t+3, −10≤t≤10, fix the initial entry at a minimum and leave the other four ordered. Multiply by 5 divided by the multiplicity of that minimum, by averaging over the five rotations. The replay uses the inclusion-exclusion win counts a,b,c,d,e for the five consecutive triples and totals both the zero and one loss weights. With Q fresh triple choices, the latter weight is Q times the sum of the five four-factor products minus 5abcde. The four-factor sum is abcd+e((a+b)cd+(c+d)ab). Each factor is at most 64³ and the inner three-factor sum is at most 4·64⁹, fitting in 64 bits. The 128-bit totals are accumulated using twelve times the rotation multiplier, with bounds 12·64²⁰<2¹²⁸. This route uses different grid sizes, a different group action, and a different fresh-sum computation.

Both results are interpolated by the signed twentieth binomial sum divided by 6²⁰·20!. An additional check computes the variance directly from two-window probabilities. For j=1,2 shared entries with sum X, the conditional win probability is F_{6−j}(X+3−j) by reflecting the other 3−j old entries. Here F_d denotes the CDF of a sum of d independent continuous uniforms. Integrating its square against the j-sum density gives J_j. The five pairs of each kind give

    Var Y = 5/4+10(J₁+J₂−1/2) = 1373003/665280 = 12p+4r+1/4.

The rational checker integrates the relevant polynomials on their integer intervals. This also tests the one-loss coefficient independently of the second grid calculation.

# Appendix A. Arithmetic for Parts I–III

For Parts I–III, save each Python block under the name above it. Run with standard Python 3.10 or later, assertions enabled, for example `python3 -I allwidth.py`. Each expected output follows its program. No package installation, input files or network access are needed.

* `allwidth.py` checks the small widths, odd-power correction and interpolation constants in Part I with rational arithmetic and 3.14<π<22/7. An odd tangent without correction fails its negative control.
* `shapes.py` checks Part II by rational arithmetic. Exponential bounds use 25 terms and a geometric majorant for the positive tail. The half-width 3/2 control fails the two-shift smoothing criterion. It is not a counterexample to the correlation inequality.
* `overlap.py` writes k for the width and n for the number of sites. It compares modular sets to the formulas in Part III. For rings of size at most eight it also computes the full maximum-entry win-count law by exposing the largest remaining relevant value. An old value wins every incident comparison and a fresh one loses its own comparison. After deleting these comparisons and irrelevant entries the residual order is uniform. Dropping the wrapped portion gives a wrong variance at five sites.
* `uniform_pairs.py` integrates the uniform polynomials through width seven independently of the general bounds.

### allwidth.py

```python
"""Rational scalar audit for ALLWIDTH.md. No data inputs or dependencies."""
from fractions import Fraction as F
from math import comb, factorial, prod

def M(m,x,a):
    return (2*sum((-1)**i*comb(m,i)*max(0,x+(m-2*i)*a)**(m+1)
                  for i in range(m+1))/((2*a)**m*factorial(m+1))-x)

def first(n):
    return n*F(comb(2*n,n),4**n)**2

def threshold(n,j):
    return F(j,4*n-j)+F(j*(n-j),500*n*n)

def run():
    pi=F(314,100)
    beta,eta=F(23,100),F(445,1000)
    # Sinc bound, negative characteristic bound and Gaussian normalizer
    t=F(123,100)
    assert 1/beta-pi<t
    assert 1-t**2/2>beta
    assert t-t**3/6+t**5/120 < F(95,100)<beta*(t+pi)
    assert F(71,100)**2>F(1,2)
    assert F(35,128)>((1-eta)/(1-beta))**4
    assert F(79,100)**2 < F(2,1)/F(22,7)

    # Small widths
    area=(F(1,4)/4-F(1,4)/5+F(1,16)/6)/6
    second=(F(1,8)/4-F(3,16)/5+F(3,32)/6-F(1,64)/7)/27
    flat=F(1,3)-F(1,8)+F(1,80)
    bounds={2:F(1,3),3:flat+area-second}
    assert second==F(1,3780) and bounds[3]==F(13571,60480)
    a=F(7,4)
    for n in range(4,8):
        err=F(0) if n%2==0 else F(2,3)*(eta**n*F(71,100)+(2*n-2)*beta**n*a/3)
        bounds[n]=((n*M(n-1,1,a)-(n-1)*M(n,0,a)+err)/n)**2
    print('n, ceiling of 1e6 e bound, floor of 1e6 excess over strengthened target')
    for n,e in bounds.items():
        assert 0<e<1
        gaps=[(1-e)**2/3-threshold(n,n-1)]
        gaps.extend(first(n)*j/n-threshold(n,j) for j in range(1,n-1))
        assert min(gaps)>0
        print(n,-(-10**6*e//1),int(10**6*min(gaps)))

    # Large-width tangent
    s=F(935,1000)
    assert s*s<F(7,8)
    assert 1/(2*s*(1+s)**2)<F(148,1000)
    assert F(2,3)*F(71,100)*eta**9*3/F(79,100)<F(2,1000)
    assert eta**2*F(10,9)<1
    assert F(30,100)+F(15,100)**2/8 < F(303,1000) < F(7,22)
    assert F(4,3)/pi < F(4247,10000)

    # Initial and terminal tangent checks
    c=F(3095,10000)
    u,v=F(76,100),F(7,8)
    assert first(8)>F(3085,10000) and first(9)>c
    assert first(8)>1/(4-F(3,4))+F(1,500)*(1-F(3,4))
    assert c>1/(4-u)+F(1,500)*(1-u)
    assert F(4247,10000) < F(4,3)/(4-v)-v/500
    assert F(4247,10000)-c<5*(F(1,3)-c)
    # Middle interval
    prod_at_v=prod((9*v-i)/(9-i) for i in range(1,5))
    derivative=(F(1,3)-c)*prod_at_v*sum(9/(9*v-i) for i in range(1,5))
    assert derivative < F(8,100) < F(9,100) < 1/(4-u)**2-F(1,500)
    gap=c+(F(1,3)-c)*prod_at_v-1/(4-v)-(1-v)/500
    assert gap>0
    print('middle interval gap at 7/8',gap)
    assert (-1)**5 < 5*(-1)*0**4-4*0**5
    print('odd tangent negative control passed')
if __name__=='__main__':
    run()
```

```text
n, ceiling of 1e6 e bound, floor of 1e6 excess over strengthened target
2 333334 4791
3 224389 80
4 165872 779
5 133364 32
6 109170 1090
7 93352 1031
middle interval gap at 7/8 204689/2752512000
odd tangent negative control passed
```

### shapes.py

```python
"""Exact scalar replay for SHAPES.md. No numerical optimization needed."""
from fractions import Fraction as F
from math import factorial

def bounds(x):
    n=25
    v=sum(x**i/factorial(i) for i in range(n))
    return v, v+x**n/factorial(n)/(1-x/(n+1))

def test():
    a=F(7,5)
    for v,c in [(2,F(2)),(3,F(212,100))]:
        low,up=bounds(4*a*a/v)
        cap=a*a/(1-1/low)
        assert cap<c
        print('v',v,'pair cap in millionths at most',-(-10**6*cap//1))
    for y,k in [(a,F(86,100)),(F(12,5),F(97,100)),(2*a,F(98,100))]:
        z=bounds(4*y*a/3)[0]
        assert (z-1)/(z+1)>k
    assert F(86,100)/(2*a*a)>F(219,1000)
    assert F(97,100)/(2*a*F(12,5))>F(1,7)
    assert F(98,100)/(4*a*a)==F(1,8)
    low,up=bounds(4*a*a/3)
    assert (up+1/low)/2<7
    assert bounds(F(14,15))[0]>F(254,100)
    assert 4*F(254,100)*F(5,12)**2/7>F(1,4)
    assert (F(1,8)+F(219,1000)/4)*F(4,5)>F(1,7)
    # Gap between the two conditional means
    d,e=F(173,100),F(38,100)
    v=F(212,100)
    assert d*d<3 and (d-e*v)**2<3-v
    s=2*v
    b=F(13,10)
    assert e>b/7 and b*(2-s/7)<2*d-e*s
    assert e>a/7+2*a*b*b*s/343 and a*(2-s/7-b*b*s*s/343)<2*d-e*s
    # Width two
    assert F(1,240)-4*a*a/2688==F(1,800)
    assert F(1,24)-F(8,800)==F(19,600)
    A,B=F(48,100)-F(19,600)*a*a,F(19,400)
    assert A==F(6269,15000)
    assert (A-4*B)**2+12*B*(2*A-1)<0
    u=a*a
    dmin=(1+A*u-B*u*u)**2/(2*F(22,7)*(1+u))
    assert dmin>F(1,7)+F(1,2000)
    print('n=2 d lower in millionths at least',int(dmin*10**6))
    # Larger offsets can fail the convolution hypothesis via the symmetric
    # two-point posterior at an extremizing common field.
    A=F(9,4)
    assert A>2 and bounds(A)[0]>2
    print('width 3 negative control passed')
if __name__=='__main__':
    test()
```

```text
v 2 pair cap in millionths at most 1999676
v 3 pair cap in millionths at most 2115009
n=2 d lower in millionths at least 143971
width 3 negative control passed
```

### overlap.py

```python
"""Exact overlap, variance and fat comparisons, including adjacent wrap-around."""
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations

def check(n,k):
    sets=[frozenset((i+j)%n for j in range(k)) for i in range(n)]
    counts=Counter(len(a&b)for a,b in combinations(sets,2))
    distances=[max(0,k-t)+max(0,k-n+t) for t in range(1,n)]
    assert all(len(sets[0]&sets[t])==distances[t-1]for t in range(1,n))
    assert 2*sum(j*count for j,count in counts.items())==n*k*(k-1)
    v=F(n,4)+sum(F(j*count,2*(4*k-j))for j,count in counts.items())
    assert v==F(n,4)*(1+sum(F(j,4*k-j)for j in distances))
    shape=sum(F(j*(k-j),k*k) for j in distances)
    if n>=2*k-1:
        assert shape==F(k*k-1,3*k)
    else:
        u=n-k
        assert shape==F(2*sum(t*(k-t) for t in range(1,u))+(k-u+1)*u*(k-u),k*k)
    if n==2*k-1:
        assert counts==Counter({j:n for j in range(1,k)})
        assert max(distances)==k-1 and min(distances)==1
    if n<=8:
        # Uniformly random total ordering of all old and fresh entries.
        # Strip the largest. Edges it loses or wins have no remaining effect.
        @lru_cache(None)
        def dist(mask):
            if mask==0:return (F(1),)
            m=mask.bit_count()
            old=[sum(1<<j for j,S in enumerate(sets)if i in S and (mask>>j)&1)
                 for i in range(n)]
            total=k*m+sum(x!=0 for x in old)
            out=[F(0)]*(m+1)
            for x in old:
                if not x:continue
                for i,z in enumerate(dist(mask^x)):
                    out[i+x.bit_count()]+=z/total
            for j in range(n):
                if (mask>>j)&1:
                    for i,z in enumerate(dist(mask^(1<<j))):
                        out[i]+=k*z/total
            assert sum(out)==1
            return tuple(out)
        p=dist((1<<n)-1)
        assert sum(i*z for i,z in enumerate(p))==F(n,2)
        assert sum((i-F(n,2))**2*z for i,z in enumerate(p))==v
        if n==2*k-1:
            print('K',k-1,'N',n,'pairs',dict(sorted(counts.items())),'var',v,'fat peak',p[-1])
        if n==5 and k==3:assert p[-1]==F(3,40)
    return v
for k in range(2,13):
    for n in range(k,max(9,2*k+3)):check(n,k)
# Wrongly deleting the second term in the circular overlap count misses the last k-1 offsets.
assert F(87,44)!=F(5,4)*(1+sum(F(j,12-j)for j in range(1,3)))
print('PASS all k in [2,12], every N from k through max(8,2k+2). Linear-only overlap rejected.')
```

```text
K 1 N 3 pairs {1: 3} var 27/28 fat peak 1/6
K 2 N 5 pairs {1: 5, 2: 5} var 87/44 fat peak 3/40
K 3 N 7 pairs {1: 7, 2: 7, 3: 7} var 2567/780 fat peak 47/1170
PASS all k in [2,12], every N from k through max(8,2k+2). Linear-only overlap rejected.
```

### uniform_pairs.py

```python
"""Exact uniform pair moments by independent simplex polynomials."""
from fractions import Fraction as F
from math import comb,factorial

def poly(n,d,b):
    # Sum of n independent U[0,1] inputs, derivative d=0 (cdf) or d=1 (density).
    # Evaluate piecewise at b+x with 0<x<1.
    m=n-d
    return [F(comb(m,i)*sum((-1)**r*comb(n,r)*(b-r)**(m-i)
                       for r in range(b+1)),factorial(m)) for i in range(m+1)]

def moment(n,j):
    total=F(0)
    for b in range(j):
        f=poly(j,1,b)
        g=[2*x for x in poly(2*n-j,0,b+n-j)]
        g[0]-=1
        total+=sum(a*c*d/(1+i+l+h)
                   for i,a in enumerate(f)
                   for l,c in enumerate(g)
                   for h,d in enumerate(g))
    return total

for n in range(2,8):
    assert moment(n,n)==F(1,3)
    row=[]
    for j in range(1,n):
        x=F(j,n)
        d=moment(n,j)
        assert d>x/(4-x)+x*(1-x)/500
        row.append(d)
    print('n',n,'first',row[0],'last',row[-1])
    if n==2:
        assert row[0]==F(103,630)
    if n==3:
        v=F(5,4)*(1+2*sum(row))
        print('N=5, K=2, uniform variance',v,'excess over maximum rule',v-F(87,44))
```

```text
n 2 first 103/630 last 103/630
n 3 first 2851/26400 last 3289/15120
N=5, K=2, uniform variance 1373003/665280 excess over maximum rule 5233/60480
n 4 first 658929031/8172964800 last 1061201/4324320
n 5 first 7824752195639/121645100408832 last 181572491/691891200
n 6 first 2058490637484060859/38470263004293120000 last 544888598479/1989225216000
n 7 first 35344827427085105790163/771603560828964864000000 last 297989074622153/1055947052160000
```

# Appendix B. Arithmetic for Parts IV–V

The analytic certificate for Part IV needs only the standard Python library. Save the blocks below by filename and run `python3 -I pressure.py`. To add the independent exact check on all open-path integrals, compile the integer grid recurrence with a C++17 compiler and GMP, as below. On one local CPU the Python certificate took about 25 seconds. The optional open-path grid replay took about five minutes.

```sh
g++ -std=c++17 -O3 lattice.cpp -lgmpxx -lgmp -o lattice
./lattice 56 > paths.txt
python3 -I pressure.py paths.txt
```

For the two five-site ring grids a compiler supporting unsigned 128-bit integers suffices. The final Python script also checks the variance by an independent pair calculation.

```sh
g++ -std=c++17 -O3 five.cpp -o five
g++ -std=c++17 -O3 five_shift.cpp -o five_shift
./five > five.log
./five_shift > five_shift.log
python3 -I five.py
```

The SHA-256 values below describe the three generated integer tables with LF newlines. They are aids to replay only. All computations start from the model parameters, and no endpoint is accepted from a checksum.

```text
c9e687ce74273197bd9f0d4358497e8b76a7e45a0fb4b407ae8ffca7c315767b  paths.txt
cda935c3efa13fb296263f7f93a449e7a640f76b8769a5f58582ff5f72e00a86  five.log
4e7f821e7ccd289474e4e1a4ef104d858293c205e1474f9d9feaeb8f9926487e  five_shift.log
```

Expected Python output, including the first line only when the paths file is supplied, followed by the output for the five-site ring.

```text
exact lattice match 57 lengths, three coefficients each
projected scalar 34692509347/88020092160 squared length 6264023302667588739881/39344392869224002560000 Hilbert-Schmidt square 109424921/653837184
rho 38742664341447118590 38742664341447118592 scale 100000000000000000000
lambda 62243605568320926592 62243605568320926593 scale 100000000000000000000
alpha 370746651356024 370746651356025 scale 1000000000000000
beta 153950576029 153950576030 scale 1000000000000
gamma 1120022749573 1120022749574 scale 1000000000000
block 2 norm square ≤ 9386357117892 scaled by 10^18
block 3 norm square ≤ 12814218817 scaled by 10^18
block 4 norm square ≤ 11546637 scaled by 10^18
marked trace remainder constant 16, rate .36, radius .001
probabilities 21177583171729/227639953981440 13230142721903/75879984660480 26475982826641/113819976990720 26475982826641/113819976990720 13230142721903/75879984660480 21177583171729/227639953981440
variance 1373003/665280
.33534797599169889 < b5 < .33534797599169890
```

### pressure.py

```python
"""Uniform K=2 marked pressure. Run python3 -I pressure.py [lattice-output].
All comparisons are exact. Optional lattice check reads one untrusted table.
"""
import sys
if not __debug__:
    raise RuntimeError("assertions required")
from math import factorial,comb
from fractions import Fraction as F
from itertools import accumulate
def tri(d):
    return [[0]*(d-i+1) for i in range(d+1)]
def elevate(b,s):
    # Multiply y^i(1-y)^(m-i)/(i!(m-i)!) by 1^s/s!.
    m=len(b)-1
    out=[0]*(m+s+1)
    for i,v in enumerate(b):
        for t in range(s+1):
            out[i+t]+=v*comb(i+t,t)*comb(m-i+s-t,s-t)
    return out
def raw(pair):
    # Return [T_0,T_1'] each as a pair of reflected triangle polynomials.
    d=len(pair[0])-1
    D=d+4
    out=[(tri(D),tri(D)) for _ in range(2)]
    for side in [0,1]:
        a,b=pair[side],pair[1-side]
        M=[[0]*(d+l+2) for l in range(4)]
        for i in range(d+1):
            lo=a[i];hi=b[i]
            for j in range(len(lo)):
                k=d-i-j
                for l in range(4):
                    w=comb(k+l,l)
                    M[l][i]+=(-1)**l*w*lo[j]
                    M[l][d+l+1-i]+=w*hi[j]
        U=[6*v for v in elevate(M[0],3)]
        B=[[0]*(D+1) for r in range(4)]
        for r in range(4):
            for l in range(4-r):
                s=3-r-l
                for i,v in enumerate(elevate(M[l],s)):
                    B[r][i]+=v if s else -2*v
        for i in range(D+1):
            run=a[i][:] if i<=d else []
            for _ in range(4):run=list(accumulate(run))
            for p in range(D+1-i):
                main=B[0][i]+p*B[1][i]+comb(p,2)*B[2][i]+comb(p,3)*B[3][i]
                if i+p<=d:
                    main-=3*run[d-i-p]
                out[side][side][p][i]=main
                out[1-side][side][p][i]=U[i]-main
    return out
def merge(pair1,pair2):
    return tuple([[v+w for v,w in zip(row,z)]for row,z in zip(g,h)] for g,h in zip(pair1,pair2))
def step(P,L=2):
    out=[]
    for j,pair in enumerate(P):
        direct,reverse=raw(pair)
        if j:out[j]=merge(out[j],direct)
        else:out.append(direct)
        if j<L:out.append(reverse)
    return out
def integral(A):
    return F(sum(sum(row) for T in A for row in T),factorial(len(A[0])+1))
def seed():return ([[1]],[[1]])
def inner(A,B,J=False):
    d,e=len(A[0])-1,len(B[0])-1
    out=0
    for a,b in zip(A,B):
        for i,row in enumerate(a):
            for j,v in enumerate(row):
                for k,col in enumerate(b):
                    for l,w in enumerate(col):
                        x,y=(l,k) if J else (k,l)
                        out+=v*w*comb(i+x,x)*comb(j+y,y)*comb(d+e-i-j-x-y,e-x-y)
    return F(out,factorial(d+e+2))

def HS():
    # I(s)=int_0^1 F(s+x)^2 dx on s in [0,1] and at 2-s.
    I=[F(0)]*8
    U=[F(0)]*8
    for t in range(2):
        # 6F(t+x),  0<=x<=1
        a=[[0,0,0,1],[1,3,3,-2]][t]
        for i,f in enumerate(a):
            for j,g in enumerate(a):
                p=i+j+1
                h=F(f*g,36*p)
                if t==0:
                    I[0]+=h; I[p]-=h
                    U[0]-=(F(1,3)*f)/(i+1)/4 # sum over 4 values
                    U[i+1]+=F(f,3*(i+1))/4
                    U[0]+=h; U[p]-=h
                else:
                    I[p]+=h
                    U[i+1]-=F(f,3*(i+1))/4
                    U[p]+=h
    U[0]+=1
    return sum((I[i]*I[j]+U[i]*U[j])/(i+j+2) for i in range(8)for j in range(8))

def moments(L,audit=None):
    A=[seed()]
    q=[]
    for m in range(2*L+5):
        if m:
            A=step(A,L=2)
        q.append([integral(a) for a in A]+[F(0)]*(3-len(A)))
        if m==3:
            u=A[0]; g=raw(seed())[0]
            s=inner(u,u)/q[2][0]
            assert inner(g,g)==q[2][0]
            assert inner(g,u)>0
    if audit:
        with open(audit) as f:
            data=[list(map(int,line.split())) for line in f]
        assert len(data)==len(q)
        for m,row in enumerate(q):
            assert data[m]==[m]+[v*factorial(4*m+2) for v in row]
        print("exact lattice match",len(q),"lengths, three coefficients each")
    assert q[2][0]==F(18409,60480)
    assert q[2][0]==(1+F(3289,15120))/4
    a=q[4][0]/q[2][0]
    h=HS()
    assert h==F(109424921,653837184)
    assert F(3941,10000)<a<F(3942,10000)
    assert 0<s-a*a<F(622,10000)**2
    assert 0<h-2*s+a*a<F(655,10000)**2
    print('projected scalar',a,'squared length',s,'Hilbert-Schmidt square',h)
    Q=[]
    for m in range(L+2):
        p,q1,r=q[2*m+2]
        q1-=2*q[2*m+1][0]
        r+=q[2*m][0]-2*q[2*m+1][1]
        Q.append([p/q[2][0],(2*p+q1)/q[2][0],(3*p+2*q1+r)/q[2][0]])
    assert Q[0]==[1,0,0]
    b=[]
    for m in range(L+1):
        b.append([Q[m+1][j]-sum(b[i][t]*Q[m-i][j-t]
                 for i in range(m) for t in range(j+1)) for j in range(3)])
    assert b[0][0]==a
    return b

def floor(x,Q):
    return x.numerator*Q//x.denominator

def interval(A,B=None,S=10**35):
    if B is None:B=A
    assert A<=B
    return (F(floor(A,S),S),F(-floor(-B,S),S))

def add(I,J):
    return interval(I[0]+J[0],I[1]+J[1])

def scale(I,c):
    return interval(min(I[0]*c,I[1]*c),max(I[0]*c,I[1]*c))

def mult(I,J):
    values=[x*y for x in I for y in J]
    return interval(min(values),max(values))

def quot(I,J):
    assert J[0]>0
    return mult(I,interval(1/J[1],1/J[0]))

def show(name,I,n):
    lo=floor(I[0],10**n);hi=-floor(-I[1],10**n)
    print(name,lo,hi,'scale',10**n)
    return hi-lo

def verify(audit=None,L=26):
    b=moments(L,audit)
    w=F(1,1000)
    B,D=F(65,1000),F(68,1000)
    assert F(622,10000)+2*w+w*w<B
    assert F(655,10000)+2*w+w*w<D
    assert F(3941,10000)-2*w-w*w>F(392,1000)
    R=F(15,1000)
    assert B*B<R*(F(392,1000)-R-D)
    assert B/(F(377,1000)-D)<F(211,1000)
    assert F(3942,10000)-F(38,100)<R
    tail=B*B/(F(37,100)-D)*(D/F(37,100))**L
    def H(u):
        return sum(row[0]/u**m for m,row in enumerate(b))
    v=F(39,100)
    for _ in range(27):
        v=F(floor(H(v),10**30),10**30)
    u=interval(v-2*tail-F(1,10**28),v+2*tail+F(1,10**28))
    assert F(38,100)<u[0]<u[1]<F(39,100)
    assert H(u[0])-tail>u[0] and H(u[1])+tail<u[1]
    assert u[0]>F(622,1000)**2
    from math import isqrt
    S=10**30
    l=interval(F(isqrt(floor(u[0],S*S)),S),F(1+isqrt(floor(u[1],S*S)),S))
    def part(i,j):
        # Coefficient of x^i z^j in H(rho+x,z), rho in u.
        ans=interval(-tail*100**i*1000**j,tail*100**i*1000**j)
        for m,row in enumerate(b):
            if i and not m: continue
            a=row[j]*(-1)**i*(comb(m+i-1,i) if i else 1)
            v,w=a/u[0]**(m+i),a/u[1]**(m+i)
            ans=add(ans,interval(min(v,w),max(v,w)))
        return ans
    denom=add(interval(1),scale(part(1,0),-1))
    U=quot(part(0,1),denom)
    V=quot(add(part(0,2),mult(U,add(part(1,1),mult(U,part(2,0))))),denom)
    alpha=scale(quot(U,u),F(1,2))
    beta=add(scale(quot(V,u),F(1,2)),scale(mult(alpha,alpha),-1))
    gamma=quot(beta,mult(alpha,alpha))
    for name,I,n in [('rho',u,20),('lambda',l,20),('alpha',alpha,15),('beta',beta,12),('gamma',gamma,12)]:
        show(name,I,n)
    for I,lo,n in [(l,62243605568320926592,20),(alpha,370746651356024,15),
                   (beta,153950576029,12),(gamma,1120022749573,12)]:
        assert lo<I[0]*10**n<=I[1]*10**n<lo+1
    assert alpha[0]>0
    return u,l,alpha,beta,gamma


def lift(pair,D):
    d=len(pair[0])-1
    for e in range(d+1,D+1):
        result=[]
        for a in pair:
            h=tri(e)
            for i,row in enumerate(a):
                for j,v in enumerate(row):
                    h[i+1][j]+=v*(i+1)
                    h[i][j+1]+=v*(j+1)
                    h[i][j]+=v*(e-i-j)
            result.append(h)
        pair=result
    return pair

def legendre(a,b):
    p=[[1],[-1,2],[1,-6,6]]
    side=tri(2)
    for i,row in enumerate(side):
        for j in range(len(row)):
            for m,c in enumerate(p[a]):
                for n,d in enumerate(p[b]):
                    row[j]+=c*d*comb(i,m)*comb(j,n)*factorial(m)*factorial(n)*factorial(2-m-n)
    return (side,[[(-1)**(a+b)*v for v in r] for r in side])

def A(h):
    return raw(raw(h)[0])[0]

def swap(h):
    return tuple([[p[j][i] for j in range(len(p)-i)] for i in range(len(p))] for p in h)

def block():
    g=raw(seed())[0]
    u=A(g)
    M=inner(g,u)
    a=M/inner(g,g)
    assert F(3941,10000)<a<F(3942,10000)
    H=HS()-2*inner(u,A(swap(u)))/M+(inner(u,u)/M)**2
    H0=F(0)
    mass=[H0]*5
    for i in range(3):
        for j in range(3-i):
            mult=(2*i+1)*(2*j+1)
            h=legendre(i,j)
            assert inner(h,h)*mult==1
            scale=1
            for t in range(1,5):
                g=A(h)
                c=inner(u,h,J=True)/M
                degree=max(len(u[0]),len(g[0]))-1
                U=lift(u,degree)
                G=lift(g,degree)
                h=tuple([[c.denominator*v-c.numerator*w for v,w in zip(row,r)]
                    for row,r in zip(X,Y)] for X,Y in zip(G,U))
                scale*=c.denominator
                mass[t]+=mult*inner(h,h)/scale**2
    assert 0<mass[1]<H
    r=[F(v) for v in ['1','.068','.00307','.000114','.00000341']]
    e=H
    assert e<r[1]**2
    for j in range(2,5):
        e=mass[j]+(H-mass[1])*e
        print('block',j,'norm square ≤',-floor(-e,10**18),'scaled by 10^18')
        assert e<r[j]**2
    eps=F(668,10**6)
    w=F('.001')
    assert F(2,3)*w+w*w<eps
    y=(eps+(F('.015')+eps+F('.068'))*F('.0622')/a)/F('.309')
    error=eps+F('.065')*y+eps*F('.0622')/a
    assert error<F('.0037')
    p=[1]
    for j in range(1,5):
        p.append(r[j]+F('.0037')*sum(p[i]*r[j-1-i] for i in range(j)))
    q=F('.36')*F('.622')
    assert p[4]<q**8
    for j in range(4):
        factor=p[1]**2*p[j]/q**(4+2*j)
        assert factor<3 and factor*F('1.211')/q<16
    print('marked trace remainder constant 16, rate .36, radius .001')

if __name__=='__main__':
    assert len(sys.argv)<=2
    verify(sys.argv[1] if len(sys.argv)==2 else None)
    block()
```

### lattice.cpp

```cpp
// Uniform adjacent NK, k=3. Exact open-path first three coefficients by
// lattice interpolation. g++ -O3 -std=c++17 lattice.cpp -lgmpxx -lgmp
#include <gmpxx.h>
#include <array>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
using std::array;
using std::vector;
using triple = array<mpz_class,3>;
using differences = array<long,4>;
static long binom(int n,int r) {
    if(n<r) return 0;
    long out=1;
    for(int i=0; i<r; ++i) out=out*(n-i)/(1+i);
    return out;
}
static void grid(int q, int mmax, vector<triple>& out) {
    const int n=q+1, square=n*n, cube=n*n*n;
    vector<triple> a(square), b(square);
    vector<differences> coeff(3*q+1);
    constexpr int weight[4]={1,-3,3,-1};
    for(int s=0;s<=3*q;++s){
        for(int j=0;j<4;++j){
            for(int i=0;i<=3;++i)
                coeff[s][j]+=weight[i]*binom(s+3-i*n,3-j);
        }
    }
    if(q<=5){
        for(int s=0;s<=3*q;++s){
            int total=0;
            for(int x=0;x<n;++x)for(int y=0;y<n;++y)for(int z=0;z<n;++z)total+=x+y+z<=s;
            assert(coeff[s][0]==total);
        }
    }
    for(auto& row:a)row[0]=1;
    for(int m=0;m<=mmax;++m){
        int d=4*m+2;
        if(q<=d){
            mpz_class f;
            mpz_bin_uiui(f.get_mpz_t(),d,q);
            if(q%2)f=-f;
            triple total;
            for(const auto& row:a)for(int t=0;t<3;++t)total[t]+=row[t];
            for(int t=0;t<3;++t)out[m][t]+=total[t]*f;
        }
        if(m==mmax)break;
        for(int y=0; y<n; ++y){
            for(int t=0;t<=2;++t){
                array<mpz_class,4> diff;
                mpz_class previous,delta;
                for(int v=0;v<n;++v){
                    const auto &u=a[y*n+v];
                    delta=u[t];
                    if(t){delta-=u[t-1];previous+=u[t-1];}
                    for(int j=0;j<4;++j){
                        long c=coeff[y+v][j];
                        if(c>0)mpz_addmul_ui(diff[j].get_mpz_t(),delta.get_mpz_t(),c);
                        if(c<0)mpz_submul_ui(diff[j].get_mpz_t(),delta.get_mpz_t(),-c);
                    }
                }
                if(t)diff[0]+=previous*cube;
                for(int x=0;x<n;++x){
                    b[x*n+y][t]=diff[0];
                    if(q<=5){
                        mpz_class direct;
                        for(int v=0;v<n;++v){
                            const long c=coeff[x+y+v][0];
                            direct+=c*a[y*n+v][t];
                            if(t)direct+=(cube-c)*a[y*n+v][t-1];
                        }
                        assert(diff[0]==direct);
                    }
                    for(int j=0;j<3;++j)diff[j]+=diff[j+1];
                    const int i=(x+y+4+q)/n;
                    const int v=i*n-x-y-4;
                    if(i<=3){
                        assert(v>=0 && v<n);
                        const auto &u=a[y*n+v];
                        if(t)diff[3]+=weight[i]*(u[t]-u[t-1]);
                        else diff[3]+=weight[i]*u[t];
                    }
                }
            }
        }
        a.swap(b);
    }
}
int main(int argc,char** argv){
    const int m=(argc>=2 ? std::stoi(argv[1]):56);
    if(m<1||m>60||argc>2)return 1;
    vector<triple> out(m+1);
    for(int q=0;q<=4*m+2;++q){
        grid(q,m,out);
        if(q%25==0)std::cerr<<"q="<<q<<" of "<<4*m+2<<" done\n";
    }
    for(int j=0;j<=m;++j){
        std::cout<<j;
        for(int t=0;t<=2;++t){
            assert((out[j][t]>0)==(t<=j));
            std::cout<<" "<<out[j][t];
        }
        std::cout<<"\n";
    }
}
```

### five.cpp

```cpp
// Whole five-site ring. g++ -O3 -std=c++17 five.cpp -o five
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
using u128=__uint128_t;
using u64=uint64_t;
using std::array;
std::string decimal(u128 n) {
    return n<10 ? std::to_string(int(n)) : decimal(n/10)+std::to_string(int(n%10));
}
u128 count(int q,bool strict) {
    assert(0<=q && q<=60);
    u64 F[181]={};
    for(int a=0;a<=q;++a)for(int b=0;b<=q;++b)for(int c=0;c<=q;++c){
        int i=a+b+c+int(strict);
        if(i<=3*q)++F[i];
    }
    for(int i=1;i<=3*q;++i) F[i]+=F[i-1];
    array<int,4> cycles[12];
    {
        int n=0;
        array<int,4> p={1,2,3,4};
        do{if(p[0]<p[3]) cycles[n++]=p;}while(std::next_permutation(p.begin(),p.end()));
        assert(n==12);
    }
    u128 total=0;
    for(int a=0;a<=q;++a)
    for(int b=a;b<=q;++b)
    for(int c=b;c<=q;++c)
    for(int d=c;d<=q;++d)
    for(int e=d;e<=q;++e){
        int x[5]={a,b,c,d,e};
        int order=120,run=1;
        for(int i=1;i<5;++i) {
            run=x[i]==x[i-1]?run+1:1;
            order/=run;
        }
        int sum=a+b+c+d+e;
        u64 h[5][5];
        for(int i=0;i<5;++i)for(int j=0;j<i;++j)
            h[i][j]=h[j][i]=F[sum-x[i]-x[j]];
        u128 w=0;
        for(auto p:cycles){
            u64 left=h[0][p[0]]*h[p[0]][p[1]]*h[p[1]][p[2]];
            u64 right=h[p[2]][p[3]]*h[p[3]][0];
            w+=u128(left)*right;
        }
        total+=w*order;
    }
    assert(total%12==0);
    return total/12;
}
int main() {
    for(int t=-10;t<=10;++t) {
        const bool strict=t<0;
        int q=strict ? -6*t-2 : 6*t;
        std::cout<<t<<" "<<decimal(count(q,strict))<<"\n";
    }
}
```

### five_shift.cpp

```cpp
// Independent residue-3 grid replay, whole ring zero and one improving flip.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
using U=__uint128_t;
using W=uint64_t;
std::string format(U n) {
    std::string s;
    do{s=char('0'+int(n%10))+s; n/=10;}while(n);
    return s;
}
int tri(int n){return n<3?0:n*(n-1)*(n-2)/6;}
int main(){
    for(int j=-10;j<=10;++j){
        int t=6*j+3;
        int q=t>0?t:-t-2;
        int n=q+1;
        assert(0<=q && q<=63);
        W f[190];
        W cube=n*n*n;
        for(int s=0;s<=3*q;++s){
            int h=s+3-int(t<0);
            f[s]=tri(h)-3*tri(h-n)+3*tri(h-2*n)-tri(h-3*n);
            assert(f[s]<=cube);
        }
        U a0=0,a1=0;
        for(int i=0;i<=q;++i)
        for(int j1=i;j1<=q;++j1)
        for(int k=i;k<=q;++k)
        for(int l=i;l<=q;++l){
            W a=f[i+j1+k], b=f[j1+k+l], ab=a*b;
            int tied=1+(j1==i)+(k==i)+(l==i);
            for(int m=i;m<=q;++m){
                W c=f[k+l+m],d=f[l+m+i],e=f[m+i+j1],cd=c*d;
                W w=60/(tied+(m==i));
                U p4=U(ab)*cd;
                U p5=p4*e;
                U four=p4+U(e)*((a+b)*cd+(c+d)*ab);
                a0+=w*p5;
                a1+=w*(four*cube-5*p5);
            }
        }
        assert(a0%12==0 && a1%12==0);
        std::cout<<j<<" "<<format(a0/12)<<" "<<format(a1/12)<<"\n";
    }
}
```

### five.py

```python
"""Run the two binaries first, redirecting to five.log and five_shift.log."""
from math import comb, factorial
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError("assertions required")

def read(file,width):
    with open(file) as stream:
        rows=[list(map(int,r.split())) for r in stream]
    assert all(len(row)==width+1 for row in rows)
    assert [r[0] for r in rows]==list(range(-10,11))
    return [F(sum((-1)**i*comb(20,i)*x for i,x in enumerate(v)),
              6**20*factorial(20)) for v in list(zip(*rows))[1:]]

# Independent pair computation. Given shared old sum S, conditional win
# probability equals F_{6-j}(S+3-j) for j shared entries.
def joint(j):
    n=6-j
    total=F(0)
    for t in range(j):
        # S=t+x, x in [0,1]. Expand F_n(t+x+3-j), f_j(t+x).
        def poly(d,h,den):
            return [F(comb(d,i)*sum((-1)**s*comb(den,s)*(h-s)**(d-i)
                               for s in range(h+1)),factorial(d)) for i in range(d+1)]
        win=poly(n,t+3-j,n)
        pdf=poly(j-1,t,j)
        total+=sum(x*y*w/(a+b+c+1) for a,x in enumerate(win)
                   for b,y in enumerate(win) for c,w in enumerate(pdf))
    return total

p,=read("five.log",1)
q,r=read("five_shift.log",2)
assert p==q==F(21177583171729,227639953981440)
assert r==F(13230142721903,75879984660480)
s=F(1,2)-p-r
assert s==F(26475982826641,113819976990720)
var=F(5,4)+10*(joint(1)+joint(2)-F(1,2))
assert var==12*p+4*r+F(1,4)==F(1373003,665280)
assert F(33534797599169889,10**17)**5<1-p/F(62243605568320926592,10**20)**5
assert F(33534797599169890,10**17)**5>1-p/F(62243605568320926593,10**20)**5
print("probabilities",p,r,s,s,r,p)
print("variance",var)
print(".33534797599169889 < b5 < .33534797599169890")
```
