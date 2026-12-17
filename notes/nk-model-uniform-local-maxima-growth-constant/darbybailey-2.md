# Finite rings in the adjacent NK model

Darby Bailey with OpenAI Codex (GPT-6), 17 December 2026. Mathematical supplement for independent review.

The growth constant describes a limit. What can one certify on the ring of size N itself? This note gives six answers for the two-site model, K=1.

1. For uniform entries we normalize the known scalar equation as a Fredholm determinant. Integer coefficients give exact probabilities at every size. The spectrum is simple, strictly alternating in modulus and explicitly indexed. Appendix A gives the first two phase corrections.
2. For any atomless symmetric entry law we give a sharp lower bound for the three-site probability and a rate uniform in the law. The only finite enumeration for this theorem is a seven-variable inequality.
3. For every atomless symmetric law, the polynomial recording the number of improving flips has only simple zeros on the unit circle with real parts below −1/5. This implies an exact representation as a sum of independent variables, a rate formula and local estimates. Part IV computes an extreme signed limit by two methods.
4. Among symmetric atomless laws the signed log-uniform limit gives the sharp infimum at every mark s≥0, both for the growth constant and for every finite ring. We give quantitative gaps in Parts V and VI.
5. For N=3 we can drop the symmetry hypothesis entirely. We prove the infimum 1/6 in Conjecture 2 of Limic and Pemantle for N=3 and K=1, and a sharp gap for the conditional counts. Part VII stands alone. Other sizes in that conjecture are outside this result.
6. For any atomless law the two-edge open path probability is strictly above 2/7. The bound is sharp. Part VIII uses a packing argument independent of the finite certificates.

Parts II and III can be read independently of Part I except for the uniform polynomial recurrence. Appendix B contains executable checks for each part. This is a mathematical note for human review, separate from the site's precision contracts.

# Part I. A Fredholm determinant, exact cyclic counts and the indexed spectrum of the uniform adjacent NK model

## Results

For the uniform adjacent two-site operator in the [NK problem](https://lefttosolve.com/biology/p/nk-model-uniform-local-maxima-growth-constant), we give a factorial formula for every coefficient of the Fredholm determinant. A quadratic number of integer operations then recovers all finite ring probabilities through a prescribed size. We locate every positive and negative eigenvalue between two consecutive auxiliary roots, prove strict sign alternation and give the two asymptotic phase shifts. The executable supplement encloses the first 1,024 signed eigenvalues in intervals of width 10⁻⁶⁴ each. This addresses the uniform K=1 model. The principal-eigenvalue precision records and the K=2 question are separate.

The model is from [Durrett and Limic, 2003](https://doi.org/10.1214/aop/1068646364). See also [Hwang et al.](https://arxiv.org/abs/1708.06556). The scalar equation below comes from [skippyssk #620](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/620), with the centred boundary determinant and transcendence argument in [mrcoven94 #876](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/876). See the earlier [Zjjj10 #178](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/178) as well. For Gaussian K=1, [green87945 #276](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/276) and [mrcoven94 #488](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/488) use rank-one interlacing and finite spectral corrections. We apply the related symmetry to the uniform law. We use standard trace-class determinant rules, as reviewed in [Bornemann §3](https://arxiv.org/abs/0804.2543). No priority claim is intended.

## 1. Transfer and determinant

For n≥2 write pₙ for the fixed-string probability of being a strict local maximum. Condition on its n independent table values. A flip replaces the two incident values by fresh independent uniforms. The ordered entries used by distinct flips are disjoint, also when n=2. Thus the expected number of maxima is 2ⁿpₙ and pₙ is the cyclic integral, equivalently Tr(Tⁿ), for the operator with kernel

    K(u,v) = (u+v)²/2 − max(0,u+v−1)²,     0≤u,v≤1.

Use centred coordinates x=2u−1, y=2v−1 with probability measure dy/2. Then K=1/2+(x+y)/2−(x+y)|x+y|/8. The operator is compact self-adjoint, T+RTR=e⊗e with Rf(x)=f(−x) and e=1, and Tr(T²)=1/3 since a continuous sum evaluated in its own CDF is uniform. We take p₁=Tr(T)=1/2 as a formal initialization.

In these coordinates (4Tf)'''(x)=−f(−x). Let V denote integration from 0 to x. It is Hilbert–Schmidt. Put J=−V³R. It is trace class with spectrum {0}, since RJ=−JR and powers of V have the usual factorial upper bound from the iterated integral on each half interval. More directly RV=−VR gives Jᵐ=±V^(3m)Rᵐ. Hence 4T=J+EB with E the embedding of triples as quadratic Taylor polynomials and Bf the three unscaled derivatives of 4Tf at zero, of orders 0,1,2. These functionals are bounded. This also proves T is trace class. Taking traces in the reflection identity gives the stated p₁.

For D(z)=det(I−zT), set z=4t³ with t≠0. Factor the invertible Volterra part out and use the finite-rank determinant identity. Since det(I−t³J)=1,

    D(4t³) = det₃(I − t³ B (I−t³J)⁻¹ E).

For initial Taylor data a, g=(I−t³J)⁻¹Ea solves g'''=−t³Rg with those initial data. The small determinant is the determinant of the map from the initial data of g to the initial data of the quadratic q=g−4t³Tg. We may scale the j-th input and output coordinate by the same factor t^(−j).

Put gⱼ=g^(j)/tʲ and mⱼ=(gⱼ(−1)+gⱼ(1))/2. The three forms of #876, in the order used here, are

    A=m₂,     B₁=m₁−t g₂(−1),     C=m₀−t g₁(−1)−t²g₂(−1).

The endpoint derivatives of T satisfy (Tg)''(1)=−(Tg)''(−1) and (Tg)'(1)+(Tg)'(−1)=2(Tg)''(−1). Thus A=q₂(0), B₁=q₁(0)−tq₂(0). Integration by parts in 4t³Tg(−1)=−∫(1−y)²g'''(y)dy/4 gives C=q(−1)=q₀(0)−tq₁(0)+t²q₂(0)/2. This last change of coordinates has determinant −1. Consequently the scalar equation of #620/#876 is normalized as a Fredholm determinant, including multiplicities.

Explicitly take c=cos t, s=sin t, h=cosh(√3t), j=√3 sinh(√3t). Then

    12 D(4t³) = F(t)
      = 3 + (3−2t²)cos(2t) − 4t(1+t)sin(2t)
        + (6+2t²)hc + 4t(1−t)jc − 4t(1+t)hs − 2t²js.

For a direct expansion, take w=i,(√3+i)/2,(√3−i)/2 and columns g=exp(wtx)−w³exp(−wtx). These solve the reflection equation. The initial scaled column has entries w^a(1−(−1)^a w³), a=0,1,2. Their determinant is −6√3(1−i). In the boundary column use mₐ=gₐ(0)cosh(wt) and gₐ(−1)=w^a(exp(−wt)−(−1)^a w³exp(wt)). Expanding the three forms and dividing by the initial determinant gives −F/12. This is the boundary identity in #876. Continuity covers t=0.

## 2. Integer recurrence

Let ω be a primitive cube root of unity. F is unchanged by t↦ωt by Section 1. In its exponential expansion the terms with exponents ±2it are exactly

    G(t)=(3−2t²)cos(2t)−4t(1+t)sin(2t).

The other nonzero frequencies are their two rotations, with no overlap. Independence of distinct exponential functions over polynomials gives F(t)=3+G(t)+G(ωt)+G(ω²t). Equivalently this follows by direct substitution. Collecting the powers divisible by three gives

    D(z)=Σₙ Hₙ zⁿ/(3n)!,   H₀=1,
    m=3n, ε=(−1)^floor(m/2),
    Hₙ = ε 2ⁿ(m²+3m+6)/8    for even n≥2,
    Hₙ = ε 2ⁿ m(m−1)/4       for odd n≥1.

In particular all Hₙ are integers. Use −zD'(z)=D(z)Σ_{n≥0} pₙ₊₁ z^(n+1), with the sum running over n≥0. Then Aₙ=(3n)! pₙ is an integer and

    Aₙ = −n Hₙ − Σ_{i=1}^{n−1} binom(3n,3i) Hᵢ Aₙ₋ᵢ.

This computes the entire list through n in O(n²) integer operations with binomial entries generated successively along each row. The operands have O(n log n) bits, using pₙ≤1. For example p₂=1/3, p₃=313/1680, p₄=1066199/9979200. The normalization is at labelled rings, without identifying rotations.

## 3. Simple eigenvalues and strict order

The identity T+RTR=e⊗e implies T−e⊗e=−RTR. Since T is injective by its third derivative identity, it has infinite rank. Both signs occur infinitely often, since the rank-one change exchanges the positive and negative lists up to unitary conjugacy. Let p⁺ⱼ>0 and qⱼ>0 denote positive eigenvalues and magnitudes of negative eigenvalues, each in decreasing order with multiplicities. Rank-one interlacing gives p⁺ⱼ≥qⱼ≥p⁺ⱼ₊₁.

There are no simultaneous nonzero real roots of F(t) and F(−t). It suffices to consider t>0. The odd part is

    (F(t)−F(−t))/2=−4t²(sin(2t)+jc+hs).

It cannot vanish on (0,π/2]. Subsequently h>7. At a zero of the odd part, s(h+2c)=−jc. Hence s,c have opposite signs and |s/c|≤√3 h/(h−2)<√8, so |c|>1/3. The even part has hyperbolic terms

    (6+2t²)hc +4tjc −4ths −2t²js.

They all have the sign of c and total magnitude greater than (7/3)(6+2t²). The remaining terms have magnitude at most 6+2t²+4t, which is smaller. Thus the even part cannot vanish there. Interlacing is now strict, proving simplicity too. In particular no eigenvector is orthogonal to e, as such a vector would also be an eigenvector of T−e⊗e with the same eigenvalue, implying an opposite partner for T.

## 4. Exact indexing and the high modes

Let S be the compression of T to e-perpendicular. It anticommutes there with R. Its nonzero eigenvalues therefore occur in pairs ±rⱼ. The determinant of I−zS is the cofactor in the e direction. In detail,

    D(−z) = det(I−zT+z e⊗e) = D(z)+z det(I−zS).

One may first verify the finite-dimensional cofactor identity after projecting onto nested finite-dimensional spaces containing e and then take the trace-norm limit. Thus the odd part locates exactly the reciprocal spectrum of S. Ordinary codimension-one interlacing, with no common eigenvalue by Section 3 and the cofactor identity, gives

    p⁺ⱼ > qⱼ > rⱼ > p⁺ⱼ₊₁.

Set s₀=0 and sⱼ=(4rⱼ)^(−1/3). There is exactly one sⱼ in ((j−1/2)π,jπ). Away from cos t=0 the equation is

    tan t + √3 tanh(√3 t) + 2 sin t / cosh(√3 t) = 0.

For t≥π/2 the last two terms together are strictly positive. The derivative of their last summand has absolute value ≤4/h by Cauchy–Schwarz. Thus the left side has derivative ≥1−4/h>0 on each branch. At a pole the original odd part is nonzero. The sign change on each indicated half period and Section 3 give the claim.

Consequently in each interval (sⱼ₋₁,sⱼ) there is exactly one tⱼ with F(tⱼ)=0 and one uⱼ with F(−uⱼ)=0. They satisfy

    sⱼ₋₁ < tⱼ < uⱼ < sⱼ,     p⁺ⱼ=1/(4tⱼ³),     qⱼ=1/(4uⱼ³).

For the high modes write α=arctan((4√3−2)/(4+2√3)) and β=arctan((4√3+2)/(4−2√3)), in (0,π/2). Then

    sⱼ=jπ−π/3+O(exp(−√3πj)),
    tⱼ=(j−1)π−α+O(1/j),        uⱼ=jπ−β+O(1/j).

Indeed the auxiliary tangent equation gives the first estimate. On dividing F(±t) by t²h, the leading sinusoids are (2∓4√3)cos t + (∓4−2√3)sin t, with errors O(1/t). Their zeros are simple and α<π/3<β. Each specified interval contains a unique leading zero for each sign, bounded away from both ends for large j. This proves the two phase estimates. In particular the sum of the squares of all eigenvalues beyond the first 2m is asymptotic to 1/(40π⁶ m⁵) by summing the two j⁻⁶ tails.

## 5. Finite ring brackets

Write λ=p⁺₁. For even n≥2, pₙ^(1/n) decreases strictly to λ by the sequence norm inequality. For odd n≥3 it increases strictly to λ. To see this, normalize the absolute eigenvalues by λ and write them as 1>a₂>a₃>... . Then 1−pₙ/λⁿ is the strictly positive alternating sum a₂ⁿ−a₃ⁿ+... . Since λ≥1/2 by the constant test function and Tr(T²)=1/3, a₂≤1/√3. The map x↦xⁿ(1−x²) is strictly increasing on [0,1/√3]. Thus the odd deficit strictly decreases by comparison with the corresponding alternating sum for n+2. It tends to zero. The case n=1 follows from p₁³<p₃. These bounds certify the growth constant directly from the integer recurrence with no transcendental evaluations.

## 6. Rational verification of 1,024 eigenvalue intervals

Use Q=10⁶⁴. Row j of the generated table contains the lower integer endpoints k for p⁺ⱼ and qⱼ in that order, each representing the interval [k/Q,(k+1)/Q]. The table has SHA-256 `1585bfc126cd8f9fe77273fb99e9bd93a5272b350515f8e6e5d18c325d8aea58` with the formatting of the proposal script. For example the first three magnitudes begin .57166775290498935357542446, .08014346640499975143793053 and .00992059546529230930036760.

Floating point is used only to propose the integers. At each endpoint k the first verifier encloses 8P D(±Q/k) using integer arithmetic with P=10³⁰⁰. It encloses the unsigned factors vₙ=P(2Q/k)ⁿ/(3n)! by rounding outwards at every step and multiplies by the signed weights in §2 after removing the factor 2ⁿ/8. For m=3n≥3 the weights are bounded in modulus by 2m². The majorant 2m²vₙ has decreasing consecutive ratio

    (2Q/k)(m+3)² / (m²(m+1)(m+2)(m+3)).

Once this ratio is at most 1/2, all later terms together have modulus at most the current majorant. The same test applies to the odd part at the positive argument.

For x=(Q/(4k))^(1/3), the rational bounds 333/106<π<355/113 certify

    max(0,j−3/2)π < x < jπ.

The only possible positive auxiliary roots there are sⱼ₋₁ and sⱼ (ignore s₀). Since the odd part is negative just to the right of 0 and changes sign at each simple auxiliary root, the tested sign (−1)ʲ places x inside (sⱼ₋₁,sⱼ). Evaluating at k and k+1 gives opposite signs of D at the chosen signed reciprocal arguments. This brackets exactly the indexed eigenvalue by §4. Independently, index.py checks all 2,048 endpoints by normalized elementary functions with outward rounding. The two evaluators reject nine altered inputs between them.

For an additional check subtract the squared intervals from Tr(T²)=1/3. The residual after 512 pairs lies strictly between 7.4149·10⁻¹⁹ and 7.4150·10⁻¹⁹. The moment recurrence through n=160 also agrees through n=30 with direct integration, independently of the scalar equation.

### Direct checks

Write K_n for the kernel of T^n. Its two pieces A_n and B_n apply respectively below and above y=r_n(x), with r_n=1−x at odd n and r_n=x at even n. The seed pieces for T are L=(x+y)²/2 and U=L−(x+y−1)². For the integral of K_n(x,t)T(t,y) put r=r_n(x), s=1−y. On r≤s the three integrands on successive intervals with endpoints 0,r,s,1 are

    A_n L, B_n L, B_n U.

On s≤r the endpoints are 0,s,r,1 and the integrands are

    A_n L, A_n U, B_n U.

Here the pieces of K_n take arguments (x,t), and those of T take (t,y). Since r≤s means y≤1−r, the cut alternates and the maximum total degree increases from 3n−1 to at most 3n+2. Termwise integration evaluates the antiderivative at 1,x,1−x,1−y by binomial expansion. A common scale using lcm(1,…,3n+2) clears every integration denominator. Only after both pieces are assembled are common factors removed.

For even n integrate A_n(x,x) over [0,1]. For odd n integrate A_n and B_n on the two halves, respectively. Trace pairing gives the cyclic integrals (use the reflection identity for n=1). The direct implementation checks the two pieces for symmetry. It also checks that their difference is a power of the distance to the cut times a constant. This check follows by integrating the product of the two differences between the two cut points, a beta integral.

## Separate root replay

`python3 -B index.py` reads the generated 64-place cells from `brackets.json`. It does not solve for the roots. It encloses both inverse-cube endpoints of every proposed magnitude cell, using integer Newton iteration and checking the floor inequalities. On the mesh 10^(−106), each basic operation is rounded outwards. Use real Taylor polynomials of degree 84 at t/2^14 for sine and cosine and at −√3 t/2^14 for the exponential. All arguments have magnitude less than one. The remainders are each bounded by 1/85!, below one unit at this scale. Repeated squaring and double-angle identities rebuild the functions. For q=exp(−√3 t) use sech(√3 t)=2q/(1+q²) and √3 tanh(√3 t)=√3(1−q²)/(1+q²).

Use the equation F of [PR 876](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/876), normalized by cosh(√3 t), at signed arguments. The signs must differ across every bracket. To test the proposed index interval, the auxiliary equation

    tan t+√3 tanh(√3 t)+2 sin(t) sech(√3 t)=0

has exactly one root on ((k−1/2)π,kπ), k≥1. The function increases from negative infinity to a positive value there. Its derivative is bounded below by 1−(2+2√3)/7>0 since cosh(√3 π/2)>7. Evaluate its sign after multiplication by cos t whenever an endpoint lies in an auxiliary half-period. Machin's formula gives an independent π enclosure. This checks membership in the claimed pair of adjacent auxiliary intervals and the existence of the two signed roots. Uniqueness in those intervals requires the separate analytic interlacing proof.

All 2,048 signed endpoints passed for 512 index pairs. The smallest certified absolute value of F/cosh exceeded 3.89·10^(−64). A wrong adjacent cell, opposite sign, wrong position and wrong scale are rejected. `index.json` identifies the exact input and minimum margin.

## Direct determinant expansion

The standalone check `python3 -B determinant.py` starts with the centred kernel in §1. At x=0 on the half-interval of sign s it is 1/2+y/2−s y²/8. Its first and second x-derivatives agree there with the corresponding y-derivatives. For each exponential e^(wty) in the three trial solutions, integrate each differentiated monomial using the primitive

    e^(wty) Σ_{l=0}^m (−1)^l m! y^(m−l) / ((m−l)! (wt)^(l+1)).

Multiplication by 2t^(3−j), for derivative j of order 0 to 2, leaves only nonnegative powers of t. The factor 2 includes the density dy/2. All resulting entries are Laurent polynomials in X=exp(√3 t/2), Y=exp(it/2), with coefficients in Q[i,√3,t]. If A is the determinant of scaled initial data and B that of scaled initial data after applying I−4t³T, the exact expansions give A=−6√3(1−i) and 12B=AF. A second identity checks F=3+Σ_{ω³=1}G(ωt) by substitution. This checks the normalization directly at the centre without the intermediate endpoint forms.

# Part II. A sharp seven-variable inequality and uniform rates for all symmetric laws

## A distribution-free statement

Let X₁,…,X₇ be iid with an atomless real distribution symmetric about 0. No moments or density are required. Then

    d = P(|X₁| > max(|X₂+X₃+X₄|, |X₅+X₆+X₇|)) > 1/7.

The infimum is exactly 1/7. More generally, take seven fixed positive magnitudes in generic position (distinct, with no signed sum of any four equal to zero), permute them uniformly and give them independent fair signs. Then 1/7 ≤ d ≤ 5/28, and both endpoints are attained in this fixed-magnitude experiment. These assertions use a finite computation below.

Equivalently in the iid setting d is the correlation between the signs of the two four-term sums having only X₁ in common. Indeed their conditional means given X₁ are both sign(X₁) times the probability that an independent three-term sum has smaller absolute value. The signs have mean zero and are conditionally independent. The same averaging works with the magnitudes and centre fixed, taking the product of the two possibly different probabilities for their assigned triples.

### Seven magnitudes

Condition on the order statistics of the absolute values. Generic position holds almost surely by conditioning on one variable in any proposed equality. The signs are independent fair coins, also independent of the ordering. Choose a centre and an unordered split of the other six positions into two triples. There are 70 equiprobable choices. For a fixed centre of magnitude x and one triple b,c,d, let w count how many of the four values

    |b+c+d|, |b+c−d|, |b−c+d|, |b−c−d|

are less than x. This gives a success probability w/4. Put W equal to the sum of the products of the two w's over all 70 choices. Then d conditional on the ordered magnitudes equals W/1120.

On a sorted quadruple a>b>c>d'>0 the four w's, with the centre following the same order, are

    (4,0,0,0)   if a>b+c+d',
    (3,1,1,1)   otherwise if a+d'>b+c,
    (2,2,2,0)   otherwise.

One can see this by taking the sign of the four-term sum. The centre is decisive when its sign changes the result. The first case is dictatorship by a. In the second case a determines the sign in a two-against-two tie, and in the third the majority of the three largest determines it. Counting sign patterns gives the displayed weights.

The initial local calculation obtained 94,581 open chambers, with 160 ≤ W ≤ 200. It intersected each chamber closure with successive halfspaces, maintaining its extreme rays. In a full-dimensional pointed cone two rays span an edge of a transverse polytope precisely when no third extreme ray lies on every facet common to them. Intersect the crossing edges and retain all rays on the appropriate side. This is the usual double-description update. A second calculation used a different subdivision, increasing order and the literal four magnitudes per centre. Its full source is in Appendix B. It covered 3,520,823 simplicial regions and gave the same bounds. For example a largest magnitude exceeding the sum of the other six gives 160. The decreasing vector (92,88,37,29,21,12,2) gives 200.

If all magnitudes lie within a factor less than three, no four-set has a dictator. **Strictness for iid laws** follows already by considering a smaller open set of positive probability where W>160. Here is a direct way to arrange this for every atomless law. Choose seven distinct positive support points successively closer to a positive one-sided limit point of the support. Take all points on the same side and within a factor less than three, with successive distances to the limit decreasing by a factor of at least four. In any two-against-two comparison the point farthest from the limit dominates the deviation. Hence all quadruples have the second type if the points approach from above, or all have the third type if they approach from below. Both patterns give W=180, as can also be checked by the 70 choices. These strict comparisons persist in sufficiently small open neighbourhoods, each of positive probability. Such a limit point and side exist by atomlessness and compactness on a bounded positive interval of positive mass.

For sharpness take independent signs times exp(LU) with U uniform on [0,1]. As L→∞, almost surely the largest of the seven magnitudes eventually exceeds the sum of the others. Either it is the centre or it prevents one triple from succeeding. Dominated convergence gives the limit 1/7.

### Consequences for the two-site model

Let T have kernel F₂(x+y) in L² of the base law, where F₂ is the CDF of two independent summands. Write e=1, P=e⊗e and R for reflection. Define B=2T−P. Then RBR=−B, and Be is the conditional mean of the sign of a four-term sum given its first summand. Thus

    ||Be||²=d,    Tr(T²)=1/3,    Tr(B²)=1/3.

The last two identities use the uniform probability transform. The cyclic trace pₙ=Tr(Tⁿ) for n≥2 is the fixed-string probability. This general transfer representation follows [Durrett and Limic](https://doi.org/10.1214/aop/1068646364) and [Hwang et al., §3.2.3](https://arxiv.org/abs/1708.06556). Expanding Tr((P+B)³), odd terms in B vanish by reflection. Consequently

    p₃=(1+3d)/8 > 5/28,

and this infimum is sharp. The expected count on a three-site ring therefore has infimum 10/7.

Let λ be the largest eigenvalue of T. Compression to e and Be/√d gives the symmetric two-by-two matrix with diagonal 1/2,0 and off-diagonal √d/2. Hence

    λ ≥ 1/4 + √(1/16+d/4) > 1/4+√(11/112) > .56339158.

For positive eigenvalues aⱼ and negative magnitudes bⱼ in decreasing order, padded with zeros if necessary, a₁=λ and aⱼ≥bⱼ≥aⱼ₊₁. This is the reflection and rank-one argument of [green87945 #276](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/276) and follows from T−P=−RTR. The following gap identity needs no trace-class assumption on T itself.

    Σⱼ (bⱼ−aⱼ₊₁) = λ−1/2.

Indeed compress T to increasing reflection-invariant finite-dimensional spaces containing e with dense union. Each compression satisfies the same reflection relation and has trace 1/2. The finite telescoping identity has tail after j=m bounded by bₘ₊₁ ≤ 1/√(3(m+1)) uniformly by Hilbert–Schmidt norm. Take the norm limit for the leading eigenvalues and then m→∞.

In particular b₁≥λ−1/2 and a₂≥b₁−λ+1/2, so

    λ²+(λ−1/2)² ≤ 1/3,      λ ≤ 1/4+√(5/48) < .57274862,
    λ²+b₁²+(b₁−λ+1/2)² ≤ 1/3,       b₁/λ < .20431.

For the last comparison the left side is increasing in λ for fixed b₁ in the range of interest, since 2λ>b₁+1/2. Substitute .56339158 for λ and then .20431 times that for b₁ to exceed 1/3. A bound for the full remainder, valid for every n≥2, is

    0 < (−1)ⁿ (pₙ/λⁿ−1) < (.224)² (.20431)^(n−2).

For even n sum the positive powers after the first. For odd n pair bⱼ with aⱼ₊₁ and use at least one strict gap. In both cases use (1/3−λ²)/λ² < (.224)². These estimates give the probability growth constant and strict bracketing. Even roots pₙ^(1/n) decrease strictly by the sequence norm inequality. Odd roots increase strictly, since the normalized odd deficit decreases by pairing the differences under x↦xⁿ(1−x²), strictly increasing on [0,.20431] for n≥3.

The bound on λ here is preliminary. Part V obtains the sharp infimum from a weighted refinement.

## Independent subdivision certificate

Compile the following with g++ -std=c++17 -O3 and assertions enabled. For additional checking use -fsanitize=undefined -fno-sanitize-recover=all.

The seven rays are the columns generating the cone 0≤x₁≤…≤x₇, corresponding to the seven consecutive increments. Every initial direction is a nonnegative combination of them. For each four-set only two hyperplanes can change a decisive count. With increasing entries i,j,k,l these are x_l−x_k−x_j±x_i=0. A form having no opposite signs on the rays has fixed strict sign in the interior, so it may be removed for the entire subsequent recursion.

Take a form that changes sign. Its positive and negative rays U,V with values a,−b give a new ray bU+aV, divided by its gcd. Replacing U or V in turn by that ray gives two simplicial cones with disjoint interiors covering the parent. Indeed subtract as much of bU+aV as possible from the U,V coefficients, leaving one zero coefficient. Both children have full rank. To see finiteness, if the chosen product of positive and negative counts is minimal among crossing forms, that product strictly decreases for this form in either child, or the form stops crossing. A form that stops crossing cannot recur. Hence an infinite branch is impossible.

The sum of the seven rays is a strict interior point. Every decisive indicator is constant on such a terminal cone. Generic points on introduced subdivision walls have the same signs as nearby interior points, so omitting the walls loses no case. The code evaluates the 70 choices directly. All comparisons are exact. Intersections use signed 128-bit intermediate products and check a 56-bit bound before narrowing. All other coordinate sums fit signed 64-bit integers under this bound. The largest observed reduced coordinate was 3,395,548,560,714 and the maximum depth was 81.

# Part III. The improving-flip polynomial for every atomless symmetric law

Darby Bailey with OpenAI Codex, 17 December 2026. Local mathematical argument for independent review, [adjacent NK model](https://lefttosolve.com/biology/p/nk-model-uniform-local-maxima-growth-constant).

We use the seven-magnitude inequality in Part II. The only computational input to this argument is its finite statement that the conditional score W ranges from 160 to 200. All scalar comparisons below also have a short exact replay. 

**Theorem.** Take independent table entries from any atomless real law symmetric about some centre. On a two-site binary ring of size N≥2, fix one genotype and let X_N count its strictly improving single flips. Every zero of the polynomial F_N(s)=E[s^(X_N)] is simple, has modulus one, and has real part strictly below −1/5.

In particular the independent-factor representation, one-dimensional rate integral, local estimates and edge asymptotics in §§4 and 6 below hold for the entire class. The phase in those formulas is specified below. The assertions concern the distribution at a fixed genotype averaged over independent tables.

## 1. Transfer and a conditional variance

Translate the entries to a law μ symmetric about zero. Let T have kernel K(x,y)=Pr(U+V≤x+y) on L²(μ), with U,V independent of law μ. Set e=1, P=e⊗e, B=2T−P and Rf(x)=f(−x). We have RBR=−B, and Tr(B²)=1/3 by the uniform probability transform. The operators B and T are self-adjoint and Hilbert–Schmidt. Given the N table entries used by the fixed genotype, a single flip replaces its two incident entries by independent fresh entries. Distinct flips use disjoint fresh addresses even at N=2. These comparisons are conditionally independent. Ties have probability zero. Multiplication and integration around the cycle gives

    Q_N(h)=Tr((B+hP)^N),
    F_N(s)=((1−s)/2)^N Q_N((1+s)/(1−s)).

The trace formula follows by pairing two Hilbert–Schmidt factors. The right side is interpreted as a polynomial at s=1. Q_N is real, monic and has the parity of N by reflection. This is the marked version of the transfer for the model of [Durrett and Limic](https://doi.org/10.1214/aop/1068646364).

Put

    m=Be,       g=B²e,       d=⟨e,g⟩=||m||²,       v=||g−de||.

Take seven iid entries. Choose a centre and split the remaining six positions uniformly into two triples. Call it a success if the centre magnitude exceeds the absolute value of each signed triple sum, using the signs of the entries themselves. Conditional on the seven magnitudes the success probability is A=W/1120. By the finite inequality,

    1/7 ≤ A ≤ 5/28,        E A=d.

To see the second equality, take the product of the signs of the two four-term sums sharing the centre. Averaging the signs within each triple, conditional on the centre and all magnitudes, gives the success probability for the pair. Averaging instead given only the centre value x gives m(x)², since μ is symmetric. Additionally g(y) is the conditional success probability given the magnitude of one specified noncentre entry. Indeed if that entry is y the sign product averaged over the other variables equals the integral of B(y,x)m(x) over x. This is g(y), even in y. Averaging the sign of y gives the asserted conditional probability.

It follows that for every integrable function f of a magnitude, E[g f] is the expected value of the success indicator times the average of f over the six noncentres. For f≥0 this is at most E[A Σᵢ f(|Xᵢ|)/6]≤(5/24)E f. Thus g≤5/24 almost everywhere.

Now let f=g−d and M be the average of the six largest among the seven f-values. Every possible noncentre average is at most M. Hence

    v² = E[g f] ≤ E[A M]
       ≤ (1/7) E M + (5/24−d)(d−1/7).

The expectation of M is minus the expected minimum divided by 6. With q(u) the quantile of f, which has mean zero and second moment v²,

    E M = (1/6)∫₀¹ q(u) [1−7(1−u)⁶] du ≤ v/√13.

This follows from the distribution of the smallest of seven independent uniforms, even when f has atoms. The squared integral of the bracket is 36/13. We have proved

    v² ≤ v/(7√13)+(5/24−d)(d−1/7).                            (1)

In particular v<(11/30)(2d−1/6). Indeed 1/(7√13)<1/25. Set b=(11/30)(2d−1/6), which exceeds 1/50. The polynomial

    b²−b/25−(5/24−d)(d−1/7)

in d has leading coefficient 346/225 and discriminant −42757/1323000000. It is strictly positive. Since x²−x/25 increases for x>1/50, (1) gives the claim.

## 2. Leading spectral weight

The nonzero eigenvalues of B occur in opposite pairs, and the squares counted once per pair sum to 1/6. Let a=||B||²≥d≥1/7. Thus the leading pair ±√a is simple. Let w₁ be its total spectral mass at e. All remaining squared magnitudes are at most 1/6−a<d, so w₁>0. Define

    t=(1−w₁)/w₁,       c=(1/6−a)/a.

We claim

    0≤t<.108,       0≤c≤(1−6t)/(6−t)≤1/6.                    (2)

If t=0 this follows at once. Otherwise let p be the mean of the remaining squared magnitudes in the spectral measure at e, normalized within the remainder. Then

    a−d=t(d−p),      d−p≥d+a−1/6=2d−1/6+t(d−p),
    v²≥t(d−p)².

The last line is the variance of the squared magnitudes, bounded below by the variance between the leading pair and the remainder. Thus t<1 and

    t/(1−t)² ≤ v²/(2d−1/6)² < (11/30)².

The left side is increasing and exceeds this upper bound at .108. Finally (1−t)a≥(1+t)d−t/6≥(1+t)/7−t/6, yielding the asserted bound on c.

## 3. The leading pair along an imaginary perturbation

Scale C=B/√a. Write c₁=1 and list the remaining squared magnitudes cᵢ once per opposite pair, including the zero atom if needed. Thus Σ_{i>1} cᵢ=c. Let wᵢ be the paired spectral weights of e, and tᵢ=wᵢ/w₁ for i>1. The scalar resolvent is

    M(z)=⟨e,(zI−C)⁻¹e⟩=Σ wᵢ z/(z²−cᵢ).

Reflection gives equal weights within each pair. For z outside the spectrum of C the eigenvalue condition for C+ibP is 1=ib M(z), by the rank-one equation.

Write z=√y exp(iφ), 0≤φ≤π/2, u=sin²φ. For y≥.22 define

    D(y,q)=(y−q)²+4yqu,
    H(y,u)=Σ_{i>1} tᵢ (y−cᵢ)/D(y,cᵢ),
    L(y,u)=y−1+D(y,1)H(y,u).

In the open quadrant Re M(z)=w₁ √y cos φ L(y,u)/D(y,1). We establish two sign facts.

**First**, L(y,u)<0 for .22≤y≤.52. In the expression D(y,1)H/(1−y), the ratio D(y,1)/D(y,cᵢ) is fractional linear in u and hence maximized at an endpoint. Evaluating both endpoints and using cᵢ≤c gives

    D(y,1) H/(1−y)
       ≤ max{ t(1−y)/(y−c), t(1+y)²/[y(1−y)] } <1.

For the first term use c≤1/6−(35/36)t from (2). For the second term, y(1−y)/(1+y)² increases up to y=1/3 and decreases thereafter. Both endpoint values at .22 and .52 exceed .108.

**Second**, at every zero with .52<y≤1 we have ∂L/∂y>0. The individual derivative in H is at least the negative of the corresponding summand divided by y−c. Indeed the derivative numerator for (y−q)/D(y,q) is 4q²u−(y−q)². Thus H_y≥−H/(y−c). Use y D_y(y,1)=D(y,1)−(1−y²), H≤t/(y−c) and D(y,1)H=1−y at a zero. We obtain

    L_y ≥ 1/y−(1−y²)H/y−(1−y)/(y−c)
        ≥ [y²−c−t(1−y²)]/[y(y−c)] >0.

The numerator exceeds .52²−1/6−.108(1−.52²)>0. The series and their first derivatives converge uniformly on the indicated compact ranges by c≤1/6. Since L(1,u)≥0, there is precisely one zero y in [.22,1] at each u. It varies continuously with u and lies above .52.

At this zero set

    b(φ) = [√y sin φ Σ wᵢ(y+cᵢ)/D(y,cᵢ)]⁻¹,       0<φ≤π/2,
    b(0)=0.

We have b=−1/Im M(z), so z is an eigenvalue of C+ibP. Continuity at zero follows from y(0)=1, 1−y=O(u) and D(y,1)=O(u), by implicit differentiation. At zero the unperturbed eigenvalue is 1.

The function b is strictly increasing. In the open quadrant write M=U+iV and r=√y. Along the curve U=0 and U_r>0 from the derivative just proved. The polar Cauchy–Riemann equations yield

    dV/dφ = r (U_r²+V_r²)/U_r >0,

so −1/V increases strictly. At φ=π/2 put r_*=√y and b_*=b(π/2). For √.22≤r≤1 write

    G(r)=−Im M(ir)=Σ wᵢ r/(r²+cᵢ).
    G'(r)=−w₁ L(r²,1)/(1+r²)².

Consequently G increases strictly from √.22 to r_* and decreases from r_* to 1 if r_*<1. In particular b_*=1/G(r_*)≤1/G(1)≤2.

## 4. Counting roots

For every b∈[0,b_*] the circle |z|=√.22 contains no eigenvalue. Indeed Re M(z) is nonzero on its nonimaginary points by L(.22,u)<0. At its imaginary points b G(√.22)<1. The spectrum of C itself avoids the circle since c≤1/6. Thus the exterior spectral projection has constant rank two along the perturbation, by integrating the resolvent on this circle and a fixed large outer circle. This proves that z and −conj(z) from §3 exhaust the exterior eigenvalues, counted with algebraic multiplicities. The second root follows from reflection and conjugation. Coalescence at the endpoint follows by continuity of the isolated pair.

The squared moduli of the eigenvalues sum to at most the squared Hilbert–Schmidt norm 1/(3a)+b². For N≥6 the absolute contribution of all other eigenvalues to Tr((C+ibP)^N) is at most

    (7/3+4−2·.52) (.22)^((N−2)/2) < 2(.52)^(N/2) < 2y^(N/2).

This holds at N=6 and persists by .22<.52. The trace sum is valid by the spectral trace theorem applied to the trace-class Nth power.

For even N the exterior contribution is 2y^(N/2)cos(Nφ). At the successive angles kπ/N for k=0,…,N/2 it alternates sign. For odd N the exterior contribution is 2i y^(N/2)sin(Nφ). Use instead angles (k+1/2)π/N for k=0,…,(N−1)/2 and compare imaginary parts. The remainder cannot change any of these signs. Thus each successive interval contains at least one positive zero in b. Reflection supplies the corresponding negative zeros and for odd N there is also the zero at b=0. The degree is N, so these are all the roots and all are simple. Rescaling gives |h|<2√a.

For the four small sizes put d'=Σ wᵢ cᵢ, e'=Σ wᵢ cᵢ² and p'=Σ cᵢ². By (2), .9<d'≤1, (d')²≤e'≤1, and p'≤1+1/36. Cyclic expansion of Tr((C+hP)^N) for N=2,…,5 gives

    h²+2Σ cᵢ,       h³+3d'h,       h⁴+4d'h²+2p',       h⁵+5d'h³+5e'h.

For N=4,5 put h=i√x and divide out h at odd size. The two monic quadratics in x have positive discriminants since 16(.9)²>8(1+1/36) and 25(.9)²>20. Their roots are positive and below 4. At size four their sum is at most 4. At size five the vertex is below 4 and the value at 4 is at least 16−20d'+5(d')²≥1. Sizes two and three are immediate. This gives |h|<2√a in the original scaling throughout.

Finally s=(h−1)/(h+1) has modulus one and real part (|h|²−1)/(|h|²+1)<−1/5 because a≤1/6.

For the uniform law on [0,1], reflection is about 1/2 and Be(x)=−2/3+x+x²−2x³/3, giving d=103/630. For Gaussian entries d is the expected product of the signs of two centered normal differences with one shared summand and three independent unshared summands each. Their correlation is 1/4. In an isotropic Gaussian plane the probability of opposite signs is the angle between the two normals divided by π. Thus d=2 arcsin(1/4)/π>4/25 by the first two positive terms of arcsin and π<22/7.

For N≥3, two distinct adjacent flip signs have correlation d, and nonadjacent signs are independent. Consequently

    E X_N=N/2,    Var X_N=N(1+2d)/4.

For N=2 the generating polynomial is (1+s+s²)/3. This case uses the same two original entries in both comparisons.

Set G_s=T+s(P−T). From now on let b(φ) denote the unscaled phase, meaning √a times the b(φ) of §3. In particular it is bounded by 2/√6 < .87.

Write b₁,…,bₘ for the positive imaginary parts of the zeros h of the unscaled Q_N at size N and ε=N−2m. Factoring and using F_N(1)=1 gives the exact identity

    F_N(s)=((1+s)/2)^ε ∏_{l=1}^m [(1+s)²+b_l²(1−s)²]/4.        (2)

Each factor of the product is a probability polynomial on {0,1,2}, with probabilities (1+b_l²)/4, (1−b_l²)/2, (1+b_l²)/4. This proves the distributional representation. For N≥3 the variance yields Σ b_l²=Nd.

## 5. An exact polynomial recurrence for uniform entries

Use D(z)=det(I−zT) and the coefficients H_n=(3n)![zⁿ]D(z) from Part I. Here H₀=1 and for m=3n, n≥1,

    H_n=(−1)^floor(m/2) · 2^n ·
          (m²+3m+6)/8      if n is even,
          m(m−1)/4         if n is odd.

At fixed z, det(I−z(B+hP)) is affine in h by its rank-one dependence. At h=±1 it is respectively D(2z) and D(−2z), by reflection. Therefore

    det(I−z(B+hP)) = [(1+h)D(2z)+(1−h)D(−2z)]/2,
    det(I−zG_s) = [D((1−s)z)−sD(−(1−s)z)]/(1−s).

The second formula has a removable singularity at s=1. Define J_n(s)=H_n (1−s)^(n−1)(1−(−1)^n s) for n≥1. Taking the logarithmic derivative gives integer polynomial coefficients A_n=(3n)! F_n by

    A_n=−n J_n−Σ_{j=1}^{n−1} binom(3n,3j) J_j A_(n−j).

At n=1 use F₁=(1+s)/2 as a trace initialization. Replacing J_n by 2ⁿ H_n h^(n mod 2) yields the same recurrence for (3n)! Q_n. The latter needs O(N³) scalar integer operations through N by shifting coefficient arrays. The marked probabilities follow by polynomial substitution, or evaluate the same recurrence at N+1 distinct rational s and interpolate.

For a run of j marked constraints with free neighboring boundaries let W_j=⟨e,Tʲe⟩, W₀=1. The rank-one determinant formula gives

    Σ W_j zʲ = (D(−z)−D(z))/(zD(z)).

Indeed D(−z)=det(I−zT+zP). The alternative expansion G_s=(1−s)T+sP gives another independent way to obtain all coefficients, described in §7.

## 6. Rate function and local masses

Set s=exp(t)>0. Define

    f(b,t)=log(((1+s)²+b²(1−s)²)/4),
    Λ(t)=(1/π) ∫₀^(π/2) f(b(φ),t) dφ.

The function b is that of §3. It depends on the table law and is independent of N. We first show Λ(t)=lim N⁻¹ log F_N(exp t). In fact for N≥6,

    |log F_N(exp t)−NΛ(t)| ≤ log(1+.87² tanh²(t/2)).

By §4, for N≥6 each b_l has angle in one of the successive intervals of length π/N, starting at zero for even N or at π/(2N) for odd N. In the odd case the initial half interval uses b=0 with weight 1/2, giving exactly the fair-bit term of (2). The sum of the oscillations over the intervals is at most the total variation of f in b, which is the displayed bound by monotonicity.

A useful sharpening holds uniformly in all real t. Put λ(s)=||G_s||. Its kernel is strictly positive almost everywhere for s≥0, also at the limit after dividing by 1+s as s tends to infinity. Indeed K(U,V) is uniform, so 0<K<1 almost everywhere. For this compact symmetric operator the top eigenvalue is positive, simple and strictly dominates all other moduli. Taking the absolute value of a real extremal eigenvector in the Rayleigh quotient proves this. Equality forces constant sign almost everywhere, which excludes both a negative extremal eigenvalue and an orthogonal second extremal eigenvector. The family G_s/(1+s) extends continuously to the compact parameter s/(1+s) in [0,1]. Its top eigenvalue is bounded below by 1/2 by the constant test, and the ratio of the second singular value to the first is bounded by some η<1 by continuity. The squared Hilbert–Schmidt norm is bounded by 1. Hence

    Λ(t)=log λ(exp t),       F_N(exp t)=exp(NΛ(t))(1+O(η^N)),

uniformly, by summing all remaining Nth powers. In particular λ(0)=||T|| and Pr(X_N=0)∼λ(0)^N.

The limiting function is strictly convex. Its first and second derivatives are the integrals of the mean and variance of the individual three-valued laws tilted by exp(t k). Their extreme means are 0 and 2, hence Λ' ranges from 0 to 1. For 0<x<1 let t_x be the unique solution of Λ'(t_x)=x. The rate function on [0,1] is

    I(x)=x t_x−Λ(t_x),        I(0)=I(1)=−log λ(0).

It is continuous at the endpoints since for t≤0, Λ'(t)=O(exp t), and Λ(t)=t+Λ(−t). The upper large-deviation bound for a closed subset follows by bounding each point mass at k by exp(−N I(k/N))(1+O(η^N)) using the optimal tilt and summing at most N+1 terms. For an open subset use the local masses below at any interior point and continuity. This also proves the claim for sets touching the endpoints.

**Local estimate.** For any sequence with min(k,N−k) tending to infinity, put x=k/N. Then

    Pr(X_N=k) ∼ exp(−N I(x)) / √(2πN Λ''(t_x)).                 (3)

By symmetry take s=exp(t_x)≤1. In each tilted factor of (2) the three masses are proportional to (a,cs,as²), where a=(1+b²)/4 and c=(1−b²)/2 are bounded above and below by positive constants on 0≤b≤.87. The mean and variance are each between positive constants times s. Their total variation as functions of b is O(s), since division by s leaves rational functions smooth on this compact rectangle. Thus the same quadrature argument applied to both derivatives shows that the tilted mean and variance are k+O(s) and V=NΛ''(t_x)+O(s), respectively, with V comparable to Ns and hence to k. The initial half interval represents the tilted fair bit exactly.

For clarity, Fourier inversion gives a uniform local normal estimate here. A single tilted factor with probabilities p₀,p₁,p₂ and characteristic function χ satisfies

    |χ(u)|² ≤ 1−4p₀p₁ sin²(u/2) ≤ exp(−c₀ s sin²(u/2))

for a constant c₀>0. The centered third absolute moments are O(s) because the variables are bounded and their variances are O(s). On writing u=v/√V, a Taylor expansion of the logarithm of the centered characteristic product gives −v²/2+O(Ns |u|³) for fixed v, with the fair bit included when present. The difference between k and the mean contributes a phase tending to zero. The preceding modulus estimate supplies an integrable bound exp(−c₁ v²) on the scaled inversion interval |v|≤π√V by the chord bound for sine. Dominated convergence gives tilted mass (2πV)^(−1/2)(1+o(1)). Undo the tilt using the uniform trace estimate to obtain (3).

**Edge estimate.** In particular set

    c_*=(1/π) ∫₀^(π/2) 2(1−b(φ)²)/(1+b(φ)²) dφ.

For fixed k, and even for k=o(√N),

    Pr(X_N=k) ∼ λ(0)^N (N c_*)^k/k!.

Indeed divide (2) by its constant term. The product factors become 1+c_l s+s², with c_l=2(1−b_l²)/(1+b_l²), and possibly 1+s. The sum L of linear coefficients is Nc_*+O(1) by monotone quadrature. Selecting k distinct linear terms gives L^k/k! times 1−O(k²/N) by sampling with replacement and bounding collision probability. Choices with j quadratic terms are bounded by binom(m,j)L^(k−2j)/(k−2j)!. Their total for j≥1 divided by L^k/k! is at most exp(mk²/L²)−1. This tends to zero. Reflection handles k near N.

## 7. Independent computation and scope

From the replay directory run `python3 -B direct.py` and `python3 -B flips.py`. `flip_masses.json` records the numerators with denominator (3N)! for N=2,…,48. The scalar check in universal.py covers the comparisons used for the variance, phase and trace estimates in §§1–4. For each polynomial through N=48 it certifies the required number of sign changes on a rational grid in 0≤b≤.87 after removing the odd zero when present. It checks integrality, positivity, symmetry, normalization and variance.

An independent calculation uses only the cyclic integrals from direct polynomial convolution in Part I and open-chain integrals. It forms W_j by repeatedly applying T to the constant function, taking the lower polynomial over the whole interval and subtracting the upper-tail correction. For the monomial y^l this correction is

    ∫_(1−x)^1 y^l (y+x−1)² dy = Σ_{k=0}^l (−1)^k binom(l,k) 2x^(k+3)/[(k+1)(k+2)(k+3)].

Writing W(z)=Σ W_j zʲ and p_N=Tr(T^N), the rank-one expansion is

    F_N(s)=(1−s)^N p_N + Σ_{k=1}^N sᵏ(1−s)^(N−k) (N/k) [z^(N−k)] W(z)^k.

Choose one of the k copies of P as a distinguished start around the labelled ring. There are N choices of its location and an ordered list of k intervening runs. Each cyclic word is counted k times. The resulting coefficients agree with the determinant calculation for all N through 30. Omitting the rank-one insertions or assuming independent flips fails the small controls.

A scalar bound d≥1/7 alone in the broader class of reflection-odd self-adjoint operators with Tr(B²)=1/3 would be insufficient. For a three-dimensional example, take B diagonal with entries √a,−√a,0 and a=1/6. Reflection swaps the first two basis vectors. Give e squared coordinates 3/7,3/7,1/7 with positive entries. Then d=1/7. With x=b²/a we have

    Q₈(ib)/a⁴=x⁴−48x³/7+768x²/49−624x/49+2.

Its Sturm signs at zero and positive infinity are (+,−,+,−,−) and (+,+,+,+,−), giving only two positive roots. The script reproduces this negative control. The example is an abstract operator. The conditional variance bound in §1 rules it out for symmetric table laws.

# Part IV. The signed log-uniform limit

## Limiting operator

Take X=ε exp(LU) with ε a fair independent sign and U uniform on [0,1]. Identify the Hilbert spaces for all L using (ε,U). Given two entries (ε,x),(η,y), let L→∞. In the sum of the two entries and two independent symmetric comparison entries, the sign almost surely agrees eventually with that of the largest magnitude. A fresh largest entry has fair sign. Thus the limiting kernel of B is

    ε x² 1{x>y}+η y² 1{y>x}.

The convergence is in Hilbert–Schmidt norm by dominated convergence. The limiting kernel is odd under simultaneous sign reversal, takes values strictly between −1 and 1 almost everywhere and retains Tr(B²)=1/3.

Decompose functions as f(x)+ε g(x). In these coordinates B maps (f,g) to (V* g,V f), where

    V f(x)=x² ∫₀ˣ f(y)dy,       J=V*V,      J(x,y)=(1−max(x,y)^5)/5.

The constant vector e is in the even component. We have d=||V1||²=1/7 and J1=(1−x⁶)/6. Therefore

    a=||J|| ≥ ||J1||²/⟨1,J1⟩ = 2/13.

The inequality is strict. Equality would force the spectral support of 1 to lie in {0,a}, but J is injective and J1 is nonconstant.

There is an exact relation between the eigenvalues and the spectral weights. Let J f=ρ f, ρ>0, with f real and normalized. Set g(x)=∫₀ˣ f. Differentiating the eigenvalue equation yields

    ρ g''+x⁴ g=0,     g(0)=g'(1)=0.

Each positive eigenvalue is simple by uniqueness of this second-order initial value problem. Also ∫ (g')²=1 and ∫ x⁴ g²=ρ. Multiply the equation by xg' and integrate by parts. This gives −ρ/2+(g(1)²−5ρ)/2=0, hence

    |⟨1,f⟩|² = 6ρ.

The mass at the leading opposite pair of B is therefore w₁=6a>12/13. In fact, the conclusions of Part III hold at the limit. Its proof from §2 on only requires d≥1/7, Tr(B²)=1/3, the strict upper bound v<(11/30)(2d−1/6), reflection and the transfer properties. Inequality (1) of Part III passes to the limit by norm convergence and implies the same strict bound on v. The kernel of (P+B)/2 remains strictly between zero and one almost everywhere. This gives the phase construction, simple roots and local estimates at the limit.

## Marked distribution

Compare [Limic and Pemantle (2004), Eq. (2.5) and Theorem 2.6](https://doi.org/10.1214/009117904000000081). Their limiting event compares two maxima. Here the winning sign is random, including for a magnitude in the original table. These probabilities and the corresponding growth constants differ. The general Conjecture 2 is outside this calculation. Part VII treats its three-site, K=1 case. This calculation takes independent fair signs times exp(LU), U uniform on [0,1], and sends L to infinity **at fixed ring size** before studying the resulting sequence as the size grows.

Use the notation of Part III and Part IV above. At any fixed size there are almost surely no equal magnitudes. Each comparison in the limit is decided by the largest participating magnitude and its sign. The limit has n-site flip probability polynomial F_n(s). Put q=(1+s)/2 and r=(1+s²)/2.

## 1. Eliminate the largest entry

For an open path of n comparisons write L_n(s) for its probability polynomial, L₀=1. The path uses n+1 consecutive original entries and two independent fresh entries per edge. Let L(z)=Σ L_n(s) zⁿ. Then for n≥1,

    (3n+1)L_n = 2q [z^(n−1)] (L²+L) + r [z^(n−2)]L².

A coefficient with negative exponent is zero. To prove the recursion, the largest magnitude among the 3n+1 is uniformly located. If it is one of the two fresh entries on edge j, it determines that comparison with a fair sign. The remaining paths have lengths j−1 and n−j. If it is a boundary original entry it determines one comparison and leaves one path of length n−1. An interior original entry sets two adjacent comparisons to the same result, with factor r. The remaining paths have total length n−2. All these path products are valid because relative orders on disjoint subsets of a uniform random ordering are independent and uniform, even after fixing the largest entry. The signs are independent of this ordering.

On a ring of n≥2 comparisons the largest magnitude is fresh with probability 2/3 and original with probability 1/3. Removing the determined comparisons leaves a path, giving

    F_n(s) = (2q L_(n−1)(s)+r L_(n−2)(s))/3.

For n=2, removal of both comparisons indeed leaves the empty path. Thus F₂=(1+s+s²)/3, F₃=(5+9s+9s²+5s³)/28.

## 2. An independent determinant calculation

Recall the limiting off-diagonal operator V f(x)=x²∫₀ˣ f(y)dy. Its square in the even sector is J=V*V with continuous kernel (1−max(x,y)^5)/5. Put

    E(v)=det(I−vJ)= Σ_{k≥0} (−v)^k / ∏_{l=1}^k [(6l)(6l−5)],
    H(v)=−6E'(v)= Σ_{k≥0} (−v)^k / ∏_{l=1}^k [(6l)(6l+1)].

For the first identity use the Fredholm series on ordered points 0<x₁<…<x_k<1. Its kernel determinant by consecutive row differences equals the product of (x_(j+1)^5−x_j^5)/5, setting x_(k+1)=1. Integrating the first k−1 variables gives the previous integral times x_k^(6k−6) by scaling. The final integral contributes 1/[(6k−5)(6k)]. This use of the Fredholm series also follows by approximating the kernel of V by interval-step kernels, with the induced J kernels converging uniformly and in trace norm. For example project the indicators 1{y<x} by rounding x down to a multiple of 1/m. The Hilbert–Schmidt convergence of the resulting V and the uniform convergence of the corresponding J kernels give both limits. The formula for H follows by differentiation.

If ρᵢ are the positive eigenvalues of J, Part IV above gives the spectral weights 6ρᵢ of the constant vector. Thus

    W(z)=⟨e,(I−zB)⁻¹e⟩=Σ 6ρᵢ/(1−z²ρᵢ)=H(z²)/E(z²).

For the limiting B the opposite pairs are ±√ρᵢ. Without assuming B is trace class, define a series by setting the first trace of B+hP equal to h and using the actual power traces Q_n(h) for n≥2. Then

    exp(−hz−Σ_{n≥2} Q_n(h) zⁿ/n) = E(z²)−hz H(z²).

Indeed the cyclic words with no P contribute log E(z²) in the exponent by the paired spectrum. Words with k≥1 copies of P contribute −(hz W(z))^k/k by distinguishing one marked position and multiplying the intervening open runs, as in Part III §7. Summing the logarithm gives precisely the stated identity near zero.

Consequently for G_s=qP+(1−s)B/2, put v=(1−s)²z²/4. The marked cycle function is

    D_s(z)=E(v)−qz H(v)=E(v)+3(1+s)z E'(v),
    −z D_s'(z)/D_s(z)=qz+Σ_{n≥2} F_n(s) zⁿ.

When s is real this entire D_s is exp(−qz) times the product of (1−zλᵢ)exp(zλᵢ) over the nonzero eigenvalues of G_s. The product converges locally uniformly by square summability. Its logarithm at zero gives the previous series and hence the identity by analytic continuation. Thus its positive zeros are precisely the reciprocals of the positive eigenvalues, with multiplicity.

## 3. Growth and the edge coefficient

Let λ=||G₀||. Its kernel is positive almost everywhere, so λ is strictly dominant and simple. At z₀=1/λ the function D₀ vanishes. The constant λ is between the two adjacent 51-place decimals

    0.563889389100168410652235009295805861797452141854715
    0.563889389100168410652235009295805861797452141854716.

The positive root in 3/2<z<2 is unique. Indeed λ≥1/2 by the constant test and the squared spectral sum is 1/3, so every other modulus is at most √(1/12). Opposite signs in the displayed cell give existence.

The edge parameter c_* of Part III §6 is (d/ds) log ||G_s|| at zero from the right, by differentiating its integral. We can evaluate it directly. The coefficient recurrence gives

    36v E''(v)+6 E'(v)+E(v)=0.

At the root v=z₀²/4 we have E(v)=−3z₀ E'(v). Substitution and differentiation therefore give

    ∂_z D₀(z₀)=(z₀+2) E'(v),     ∂_s D_s(z₀)|_{s=0}=z₀(4−z₀) E'(v).

Implicit differentiation of the simple zero yields

    c_* = (4−z₀)/(z₀+2)=(4λ−1)/(1+2λ)=.59007899188778312604….

In particular for k=o(√n) the limiting-law mass satisfies Pr(X_n=k)∼λⁿ(n c_*)^k/k!. This concerns the signed log-uniform limit, without exchanging the two limits.

## 4. Replay

Run `python3 -B limit.py` from the replay directory, with Python 3.10+ and assertions enabled. The rank-elimination and spectral recurrences agree as rational polynomials at every size 2 through 36. `limit_masses.json` records their probabilities. The program also verifies rational sign changes for the polynomial roots through 36, and the variance and symmetry identities. It rejects a uniform-law value substituted at n=3.

To check the decimal cells, enclose E and H between alternating partial sums of orders 36 and 37. At all tested arguments 0<v<7 the magnitudes decrease from index one onward. Evaluate D₀ on both reciprocal endpoints. For the leading squared magnitude a=||J||, similarly evaluate E at both reciprocal endpoints in (6,13/2). All other positive eigenvalues of J are at most 1/6−2/13=1/78. This proves the unique index for a as well. The first proposed lower endpoint for a was one cell too small and failed the sign test. It is retained as a negative control in the replay.

# Part V. Sharp marked growth bounds for all symmetric atomless laws

For a symmetric atomless law μ, translate its centre to zero and set

    T(x,y)=Pr(U+V≤x+y),     e=1,     P=e⊗e,     B=2T−P,
    G_s=T+s(P−T),            λ_μ(s)=||G_s||,    d=||Be||².

The operators act on L²(μ) and U,V are iid of law μ. The marked trace Tr(G_s^N) is the probability generating function of the number of strictly improving single flips of one fixed genotype, as in Part III. Its Nth root tends to λ_μ(s) for real s≥0 by positivity and compactness.

Use ∞ for the signed log-uniform limiting kernel defined below. The same fixed kernel minimizes the marked growth rate simultaneously for every s≥0. More precisely,

    λ_μ(s) ≥ λ_∞(s) + (27/784) · (1−s)²/(1+s) · (d−1/7).        (1)

Here d>1/7. Thus the infimum is strict except when s=1, where all laws give one. This identifies the sharp infimum of the peak probability growth constant over the full symmetric atomless class. By Part IV it lies in

    (0.563889389100168410652235009295805861797452141854715,
     0.563889389100168410652235009295805861797452141854716).

The proof also yields the sharp infimum 2λ_∞(0) for the expected-count base. There is no assertion here for asymmetric laws or for higher-order neighborhoods.

## The weighted seven-magnitude comparison

Use coordinates (ε,u), where ε is a fair independent sign and u is the uniform quantile of the magnitude. Atomlessness ensures a measure-preserving identification up to null sets even if the law has gaps. Reflection in ε anticommutes with B, and Tr(B²)=1/3. Let f be any measurable function of u with 6/7≤f≤1. We claim

    ||B f||²−||B_∞ f||² ≥ (9/98)(d−1/7).                      (2)

Fix seven generic ordered magnitudes, assigning to each its corresponding f-value. Choose a centre i and split the remaining six indices into two unordered triples A,C. For a triple A of magnitudes b,c,d' and centre x, let w(i,A) count how many of the four values |b±c±d'| are below x. Let W_i be the sum of w(i,A)w(i,C) over the ten splits at i, let W=Σ W_i, and write M for the index of the largest magnitude.

In addition to W≥160, both finite enumerations give the following refinement on every chamber.

    W−W_M ≤ 14 (W−160).                                        (3)

The factor 14 is attained at W=168, W_M=56. The proof of (3) is the same subdivision as in Part II. The code in Appendix B checks both inequalities together.

Define W_f by weighting each product w(i,A)w(i,C) by the product of the averages of f on the two triples. Its expectation over the seven unordered iid magnitudes, sorted before applying the rule, satisfies

    E W_f /1120 = ||B f||².

Indeed each B(x,y) is the expected sign of the four-term sum consisting of x,y and two independent fresh entries of symmetric law. Expand the square using two independent triples sharing centre x. Conditional on the centre and all magnitudes, averaging the signs of each triple gives sign(x) times w/4. The entry carrying the factor f is uniformly selected among the three in each triple, independently between triples. Averaging over these choices multiplies by the two triple averages. Finally there are 70 equally likely centre and split choices. Taking f=1 also gives E W/1120=d.

In the infinite-spacing limit, the largest entry determines every relevant sign. Only the largest centre contributes and all its ten products equal 16. Let W_f^∞ denote this reference score on the same quantiles. Its expectation divided by 1120 is ||B_∞ f||².

Write m for the average f-value of the six indices other than M. At centre M each product of triple averages is at most m². The difference in coefficients there has sign w(M,A)w(M,C)−16≤0. Hence this part of W_f−W_f^∞ is bounded below by (W_M−160)m².

For any other centre the average of the six f-values is at least m−1/42 by exchanging two entries from [6/7,1]. The product of the two triple averages is the square of that mean minus one quarter of their squared difference. It is therefore at least

    (m−1/42)²−1/196 ≥ m² (1−1/18−1/144),

using m≥6/7. Summing both contributions and applying (3) gives

    W_f−W_f^∞ ≥ m²[(W−160)−(W−W_M)(1/18+1/144)]
                ≥ m² (W−160)/8 ≥ (9/98)(W−160).

Taking expectations proves (2). The strictness argument of Part II gives d>1/7 for every atomless law. In brief, a positive one-sided support accumulation point permits seven support points on the same side, with successive distances to the limit decreasing by factors of at least four and the magnitudes all within a factor less than three. Both possible resulting comparison patterns give W=180. These strict patterns persist on a set of positive probability.

## The limiting test vector

Under μ_L take X=ε exp(Lu). The kernel of B converges pointwise almost everywhere in the sign and quantile coordinates to

    B_∞((ε,x),(η,y))= ε x² 1{x>y} + η y² 1{y>x}.

Indeed a fresh largest summand gives mean sign zero. For x>y, the entry of quantile x beats both fresh magnitudes with probability x². Bounded convergence gives Hilbert–Schmidt convergence. On even and odd components B_∞ maps (f,g) to (V* g,V f), where

    V f(x)=x² ∫₀ˣ f(u)du,          J=V*V,
    J(x,y)=(1−max(x,y)^5)/5.

For −1≤τ≤1 let ℓ=||P+τ B_∞||. Its kernel is strictly positive almost everywhere. Choose a positive principal eigenvector and write its even and odd components as f,g. The eigen-equation gives

    g=τ V f/ℓ,      ℓ f = (∫ f)e + τ² J f/ℓ.

Thus f has a positive continuous representative, decreasing weakly. Normalize by f(0)=1. Differentiating gives

    f'(x)=−(τ²/ℓ²) x⁴ ∫₀ˣ f(u)du,
    f(x)≥1−τ²/(6ℓ²).

Reflection makes the principal eigenvalue even in τ. For 0≤|τ|≤1 the form inequality P+|τ|B_∞ ≥ |τ|(P+B_∞) shows ℓ≥2|τ|λ_∞(0). Moreover λ_∞(0)>11/20 by compression of (P+B_∞)/2 to the span of e and B_∞ e. Its diagonal in the normalized basis is 1/2,0 and its off-diagonal is √(1/7)/2. Hence τ²/(6ℓ²)≤1/(24 λ_∞(0)²)<1/7, giving the required 6/7≤f≤1.

## Variational conclusion

For the actual law, use the vector f+τ Bf/ℓ with the same even f. The second term is odd. Its Rayleigh numerator for P+τB minus ℓ times its squared norm equals

    (∫ f)²−ℓ ||f||² + τ² ||Bf||²/ℓ
       = τ² (||Bf||²−||B_∞ f||²)/ℓ.

The equality follows from the limiting even equation. Also 1≤ℓ≤√(1+τ²/3)<7/6 by the constant test and the Hilbert–Schmidt norm. Since the nonzero eigenvalues of B come in opposite pairs and Tr(B²)=1/3, we have ||B||²≤1/6. Consequently

    ℓ ||f||² + τ² ||Bf||²/ℓ ≤ 7/6+1/6=4/3.

Use (2), divide by the test-vector norm and take τ=(1−s)/(1+s). Multiplication by (1+s)/2 gives (1). The Hilbert–Schmidt convergence of μ_L kernels implies convergence of each marked radius, proving sharpness without interchanging the ring-size and L limits.

In particular the limiting law has the largest large-deviation rate at each x∈[0,1] in this class augmented by the signed limit. Indeed the log moment generating function is log λ_μ(exp t). For x strictly between 0 and 1 and different from 1/2, use the finite law's unique maximizing t≠0 in the Legendre transform and apply (1). At either endpoint use λ_μ(0) and reflection. All rates are zero at x=1/2. See Part III for the local probability statements.

# Part VI. Extremal marked probabilities at every ring size for symmetric laws

The sharpness for symmetric atomless laws extends from the growth rate to the whole family of finite rings. Let F_N(s) be the probability generating function of the number of strictly improving flips on an adjacent K=1 ring, and F_N^∞(s) its signed log-uniform limit at fixed N. For every N≥3 and every real s≥0 put q=(1+s)/2 and t=((1−s)/(1+s))². Then

    F_N(s) − F_N^∞(s) ≥ (2/45) N q^N t (d−1/7).

This gives the sharp infimum for each N and s and a strict inequality unless s=1. In particular s=0 gives the fixed-genotype peak probability. For N=2 the identity Tr(T²)=1/3 and reflection give equality for every mark. The inequality is pointwise in s, with no assertion of coefficientwise domination. The signed limit is distinct from the one-sided limit used for the unrestricted three-site comparison.

## The second-moment kernel

Write a symmetric entry as its fair sign times its magnitude, using the uniform quantile of the magnitude in [0,1]. In even and odd coordinates the centered operator B has blocks (0,V*;V,0). Here V(z,x) is the mean sign of the four-term sum conditional on a positive centre of magnitude quantile z and one other magnitude of quantile x. The other signs are fair, so averaging gives the probability that the absolute sum of the other three entries is below the centre magnitude. In particular V is nonnegative.

Write J=V*V, let J₀ be the corresponding operator of the signed limit with kernel (1−max(x,y)^5)/5, and set D=J−J₀, δ=⟨e,De⟩=d−1/7>0. Three estimates suffice, with a₋=max(0,−a) and e the unit constant function.

    0≤Je≤(5/24)e,    ∫(De)₋≤2δ,     ∬D₋≤(11/3)δ.               (1)

For the first estimate fix x and condition on its magnitude and six other iid magnitudes. Average over the six other roles, including the centre. In the seven-magnitude notation of Part II this gives (W−W_x)/960 where W_x denotes the contribution with centre x. Indeed there are six possible centres and ten ways to choose the two companions of x among the other five, with conditional weight w w'/16. Thus the upper bound follows from W≤200.

For the other estimates use the same seven magnitudes for J and J₀. At centre i with unordered split A,C of the other positions let

    r=w(i,A)w(i,C)−16·1{i is the largest}.

Start a seven by seven integer matrix L at zero. Add r to L_ab and L_ba for every a in A and b in C. Let R_a be its row sums and H their total. Then H=18(W−160). The finite check gives

    Σ_a (R_a)₋ ≤ 2H,            3 Σ_ab (L_ab)₋ ≤ 11H.             (2)

To see why these are the right weights, let U_a denote the ordered magnitude quantiles. For any bounded measurable test function h,

    ∬ h(x,y) D(x,y) dx dy = E[Σ_ab L_ab h(U_a,U_b)]/(18·1120).

Indeed each triple has three choices of distinguished coordinate and either triple can come first. Conditional on the centre and triple magnitudes, sign averaging gives w/4 for each, independently. In the limiting rule only the largest centre contributes. Taking h=1, the indicator of D<0, or the indicator of (De)(x)<0 proves the last two assertions of (1) from (2). All statements ignore null sets of ties.

## A trace identity

Let J_u=(1−u)J₀+uJ, 0≤u≤1, and C=tJ_u. Define A_m as the coefficient of z^m in

    (I−zP−z²C)^(−1),             P=e⊗e.

Define L_N(C) as the trace of the Nth power of the self-adjoint block matrix with diagonal P,0 and both off-diagonal entries √C. For N≥2 all contributing products are trace class. At u=1 and 0, q^N L_N(C) equals F_N and F_N^∞ respectively. Indeed a cyclic word with P visits uses an excursion from the even space to the odd space and back as tV*V. A word with no P visits contributes 2 Tr(C^(N/2)) when N is even. The sign of the off-diagonal entries therefore drops out.

For N≥3,

    d L_N(C)/du = N t Tr(D A_{N−2}).                            (3)

For a direct verification, expand the cyclic trace using blocks P of length one and C of length two. Differentiation distinguishes one excursion. Choose its starting position among N positions. Its weight becomes tD. The remaining N−2 steps run from even to even, giving exactly all ordered words enumerated by A_{N−2}. The same rule counts the two alternating pure-excursion loops when N is even, with N/2 choices apiece. This proves (3) by finite products without differentiating square roots.

Put b_i=⟨e,A_i e⟩ for i≥0 and b_{−1}=1. If m=N−2≥1 and k=⌊(m−1)/2⌋, the terms with at least one P in A_m are

    Σ_{i+j≤k} b_{m−2−2i−2j} (C^i e)⊗(C^j e).                  (4)

This groups words by the initial and final C blocks and uses P A_l P=b_l P, with b_{−1} covering a single P. Only for even m is there another term, C^(m/2).

## Bounding the loss in the rank-one terms

Write c=5t/24. By (1) and J₀e=(1−x⁶)/6, the nonnegative kernel C satisfies 0≤C^j e≤c^j e. For l≥1 one has

    b_l=Σ_{i=0}^{⌊l/2⌋} ⟨e,C^i e⟩ b_{l−1−2i},

by counting up to the first P, again including the term with no P. Thus b_l≥b_{l−1} and b_l≤(1+c)b_{l−1}. For the upper bound retain i=0 and compare all terms with i≥1 to c times the formula for b_{l−2}, using C^i e≤c C^(i−1)e. At l=2 use b₂=1+⟨e,Ce⟩ directly.

For the reverse estimate put μ_j=⟨e,C^j e⟩. The spectral measure of the positive semidefinite C at e is a probability on the nonnegative half-line. The functions x and x^j have nonnegative covariance there, as is seen by averaging (x−y)(x^j−y^j) over two independent samples. Thus μ_{j+1}≥μ₁μ_j. Comparing the entire sum with i≥1 to μ₁b_{l−2}, and taking l=2 directly, gives b_l≥b_{l−1}+μ₁b_{l−2} for l≥2. For l≥3, using μ₁≥t/7 twice gives

    b_l ≥ b_{l−1}+(t/7)b_{l−2}
        ≥ (1+t/7+t/(7(1+c))) b_{l−2} ≥ (1+t/4) b_{l−2}.

Consequently c b_{l−2}/b_l≤1/6 for l≥3, and it is at most 5/24 for l=1,2. These estimates include t=0.

The term i=j=0 in (4) pairs with D to give b_{m−2}δ. At i+j=h≥1 each of the two terms having a zero exponent costs at most 2δ c^h times its b coefficient, by the row bound of (1). Each of the other h−1 terms costs at most (11/3)δ c^h times its b coefficient. Iterating the ratio bound shows that after division by b_{m−2}δ the total possible loss is at most

    Σ_{h=1}^k a_h/6^h + a_k/(4·6^k),       a_h=(11h+1)/3,

where the last summand is omitted for k=0. Only the last ratio can require the factor 5/4.

## The pure excursion and the conclusion

For even m we need one more estimate in (3). For p=m/2 the function Tr(J_u^(p+1)) is convex. Indeed its second derivative is (p+1) times the sum of Tr(D J_u^i D J_u^(p−1−i)) for 0≤i<p. Each is a squared Hilbert–Schmidt norm. Hence Tr(D J_u^p)≥Tr(D J₀^p) even pointwise. The nonnegative kernel of J₀^p is at most (1/5)(1/6)^(p−1) by iteration. Using t≤1 and b_{m−2}≥1, the additional normalized loss is at most (11/15)·6^(−k), since p=k+1.

For k=0 the total loss is at most 11/15. For k≥1, even including the pure-term allowance at odd m, it is at most

    Σ_{h=1}^k a_h/6^h + (a_k/4+11/15)/6^k
       = 71/75 + (55k−39)/(300·6^k) ≤ 43/45.

The final fraction decreases from k=1. Thus Tr(D A_m)≥(2/45)b_{m−2}δ≥(2/45)δ. Integrate (3) and restore q^N. Sharpness follows from bounded convergence at each fixed ring size for the signed log-uniform sequence. The finite inputs (2) use the same subdivision as Part II and are checked in Appendix B.

# Part VII. Three-site peaks without symmetry of the table law

This concerns the N=3, K=1 instance of [Limic and Pemantle, 2004, Conjecture 2, p. 2154](https://doi.org/10.1214/009117904000000081). No claim is made for the general conjecture.

## The bound

For the adjacent model take any atomless table law F on the real line. Let x₀<…<x₈ be the order statistics of nine independent samples. The probability that a fixed genotype is a strict local maximum satisfies

    p_F(3,1) ≥ 1/6 + Pr(x₀+x₈ < x₆+x₇)/1080 > 1/6.

Its infimum over such F is 1/6. More generally consider the abstract comparison experiment in which the score h(x,y) of a pair is symmetric and nondecreasing in each coordinate, and h on independent draws has atomless law. The bound then holds with the corresponding pair-score comparison and denominator 1260, allowing equality at 1/6. In uniform quantile coordinates equality holds precisely when the rank transform of the pair score is max(u,v)² almost everywhere.

## Nine ranks and a polynomial

For N=3, the three old entries of the fixed genotype contribute all three edges of a triangle. Each single flip compares its old edge to two fresh entries. These six new entries use distinct addresses, including the two different changes within each original table, and are independent of the original three. This is the conditional representation in [Limic and Pemantle, equation (2.6)](https://arxiv.org/abs/math/0308282). Ties between disjoint pair scores occur with probability zero.

Condition on the nine ordered entries. There are 84 choices of the three old entries, 15 perfect matchings of the other six, and six assignments of the matched pairs to the three old edges. These 7,560 arrangements are equiprobable by symmetry of the pair score. Let S count the arrangements where all three old edges win.

Use one bit X_abcd for each a<b<c<d. It is one when h(x_a,x_d)<h(x_b,x_c). For a comparison on disjoint pairs either both ordered coordinates move in the same direction, determining the winner, or the comparison uses this bit or its complement. In all cases we have the monotone implications

    X_abcd ⇒ X_ABCD    if A≤a, B≥b, C≥c and D≤d.                 (1)

For additive scores only we will also use

    X_0236 and X_3678 ⇒ X_0278.                                  (2)

This is transitivity of x₂−x₀>x₆−x₃>x₈−x₇.

Fix a triangle i<j<k and a matching. Its old edges in nondecreasing order are ij, ik, jk. Let C₁,C₂,C₃ count the matching edges strictly below each respective old edge. The winning assignments number

    C₁ (C₂−1) (C₃−2).

Indeed assign in the displayed order. If any step is impossible, that step or an earlier one has a zero factor. Each C is affine in the 126 bits. Summing these products gives the integer polynomial S of degree at most three. Reduce squares by X²=X and drop any factor implied by another using (1). The resulting polynomial has constant term 1,260, value 1,440 at all ones, and 1,360 nonconstant terms. Every nonconstant term contains a bit involving index 8, which in turn implies X_0678.

## Two small finite certificates

The exact verifier `three.py` in Appendix B proves the two inequalities

    S ≥ 1260 + 6 X_0678     using (1),
    S ≥ 1260 + 7 X_0678     using (1) and (2).

Start with S minus the proposed lower bound. In a decision node [i,left,right], i labels a bit by the zero-based lexicographic order of the four-subsets of {0,…,8}. The left branch sets that bit and all its predecessors under implication to zero. The right branch sets the bit and all its successors to one. Substitute and collect coefficients. This is exhaustive by (1). In the additive tree a single leaf labelled “gap” has both antecedents of (2) true and its consequent false, and so is impossible.

Each ordinary leaf uses only the following nonnegativity argument. Expand each coefficient as unit copies. A negative monomial can be paired with a distinct positive monomial if every factor of the latter is implied by some factor of the former. Their sum is then nonnegative on all allowed bit patterns. Charge each unpaired negative unit to one unit of the constant term. The program finds such a matching by augmenting paths, then checks its distinctness, the implications and the remaining constant budget.

Run `python3 -B three.py` in the replay directory. It uses only standard Python 3.10+ with assertions enabled. It contains the first tree, with 85 leaves at maximum depth 17, and the second, with 96 leaves at maximum depth 19. The verifier constructs its polynomial independently from the search by grouped matching products. It rejects the split-free control, an unsupported increase in the first tree's margin and omission of the extra implication for the second tree. The tree search is not needed to trust the certificates.

## Sharpness and equality

The additive coefficient seven cannot be increased in the conditional inequality. For x=(0,2,3,17,27,31,35,40,74) all disjoint sums are untied, X_0678=1 and S=1267. The code checks this by testing all 9! permutations. The factor from ordering the old triangle and ordering the three fresh pairs internally is 6·8=48.

Divide by 7,560 and average. For sums the comparison X_0678 has strictly positive probability. Choose two separated support points and sufficiently small disjoint open intervals about them, with the upper interval shorter than the gap between the intervals. One draw in the lower interval and eight in the upper give the desired strict inequality. This event has positive probability by independence.

Take X=exp(LU) with U uniform on [0,1]. At fixed sample size, almost surely every comparison eventually agrees with comparing the larger entry on each side. Then all bits vanish, so S=1,260. Bounded convergence gives the infimum 1/6, equal to the fat-tail probability in this instance. This construction uses positive entries. A symmetric sign would change the comparison rule.

For the general pair-score experiment, equality at 1/6 holds exactly when X_0678 vanishes almost surely, by the certificate and the stated structure of every nonconstant monomial. This is equivalent to the outer pair always winning on four ordered iid draws, almost surely. Indeed any strict loss on four ordered draws has a positive conditional probability of being extended to the indicated nine-rank loss by placing five more draws between the first and second ranks in uniform quantile coordinates. The converse follows by a union bound over four-subsets.

Thus a comparison of independent pairs is decided by the larger of their maxima, almost surely, using also coordinatewise monotonicity. Conditioning on one pair of quantiles u,v shows that its score rank is max(u,v)², the probability that both fresh quantiles fall below its maximum. Conversely that rank transform gives the same comparisons. This proves the equality characterization.

# Part VIII. A seven-variable variance bound without a symmetry assumption

This concerns a length-two open path in the adjacent model of [Durrett and Limic](https://doi.org/10.1214/aop/1068646364). It also yields a strict universal lower bound for the growth constant. This calculation does not by itself decide the four-site cycle.

Let μ be an arbitrary atomless probability measure on the real line. With X,Y iid of law μ write

    K(x,y)=Pr(X+Y≤x+y),           m(x)=∫ K(x,y) dμ(y),
    d=4 Var(m(X)).

Then

    d>1/7,             E m(X)²>2/7,

and the infima are sharp. The second quantity is the probability of winning both comparisons on a length-two open path with independent fresh entries. Symmetry, a density and finite moments of μ are unnecessary.

## 1. A short-interval packing inequality

For r≥0 put H(r)=Pr(|X−Y|≤r). For a,b≥0,

    Pr(b<X−Y≤b+a) ≤ H(a).

Indeed take n iid points on the line. Count ordered short pairs of distance at most a, including the diagonal. Also count the directed pairs with difference in (b,b+a]. Remove a point of maximal current short degree D, including itself. Its two directed neighbour sets lie individually in intervals of length a. Each has size at most D since its members form a short clique. Thus at most 2D directed pairs disappear, against exactly 2D−1 ordered short pairs. Repeating gives at most n more directed than short pairs. Take expectations, divide by n(n−1) and let n increase. In particular

    H(a+b) ≤ H(b)+2H(a).

Interchanging a,b and using monotonicity now yields

    |H(a)+H(b)−H(a+b)| ≤ min(H(a),H(b)).                        (1)

## 2. Three points on the line

For any threshold r>0 call distances at most r short. Set t=H(r). For three iid points we prove

    Pr(all three distances exceed r) ≤ 1−3t+2t^(3/2),           (2)

strictly when 0<t<1.

Let q be a nondecreasing quantile function for μ. In uniform quantile coordinates put

    p(x)=measure{y>x : q(y)−q(x)≤r},        b(x)=x+p(x),
    A(x)=2∫_x^1 p(y) dy.

Thus A(x) is the area of the short pairs in the tail [x,1]² and A(0)=t. The interval [x,b(x)] is a short clique up to endpoints. All its links to the remaining tail end in a single short clique there. Indeed the linked quantiles in the tail have values between q(x)+r and q(x)+2r. Therefore their mass is at most √A(b(x)). Counting pairs in the two blocks and between them gives

    A(x) ≤ p(x)²+2p(x)√A(b(x))+A(b(x)),
    A(b(x)) ≥ (√A(x)−p(x))².                                  (3)

The last step uses √A(x)≥p(x). Consequently

    p(x)²/2 + ∫_x^b(x) p(y)dy ≤ p(x)√A(x).                     (4)

In a sorted triple, two or more short edges occur exactly when both consecutive edges are short. Three occur exactly when the extreme points are short as well. If K₃ counts the short edges, then

    E[(K₃−1)₊] = Pr(K₃≥2)+Pr(K₃=3)
       = 6∫₀¹ [∫_x^b(x) p(y)dy + p(x)²/2] dx
       ≤ 6∫₀¹ p(x)√A(x)dx = 2t^(3/2).

Here the leftmost quantile is x, the other two are sorted, and A'=−2p almost everywhere. Since E K₃=3t this gives (2).

For strictness, when t<1 there is a positive-measure set of x with b(x)<1. At almost every such x the quantile is continuous and p(x)>0. Write U for the part of the remaining tail with values at most q(x)+2r. If its complement in that tail has positive measure, it contains a positive measure of short pairs, by a countable cover with intervals of length r. Thus the measure of U is strictly smaller than √A(b(x)). Otherwise U has full measure in the tail, but the cross links fail to fill the rectangle. Indeed a positive mass of tail values exceeds q(x)+r+ε for some ε>0, and continuity at x gives positive mass in the first block within ε of q(x). In either case (3) and then (4) are strict on a set of positive measure.

## 3. Antisymmetric kernel and the variance

The signed difference X−Y is symmetric and atomless even for an asymmetric law μ. Define

    W(x,y)=sgn(x−y)H(|x−y|)=2 Pr(X−Y≤x−y)−1.

Integrating W against y gives 2m(x)−1 by rearranging the independent summands. Also E m(X)=1/2. Thus, for iid X,Y,Z,

    d=E[W(X,Y)W(X,Z)].

Sort these three points. Let a,b be the ranks H of their consecutive distances and c the rank of their total span. Each of the three points is equally likely to play the shared role, hence

    3d=E[ac−ab+bc],          6d=1−E[(a+b−c)²].

The second equality uses E[a²+b²+c²]=1, since each unsorted distance rank is uniform on [0,1]. By (1) the square is at most min(a,b)². For 0<t<1 choose r with H(r)=t, possible by continuity. Up to probability-zero ties at rank t, min(a,b)>t says that all three distances exceed r. By (2),

    E[min(a,b)²] < ∫₀¹ 2t(1−3t+2t^(3/2)) dt = 1/7.

This proves d>1/7 and E m(X)²=(1+d)/4>2/7.

For sharpness take X=exp(LU), with U uniform on [0,1]. The limiting rank of a pair sum of quantiles x,y is max(x,y)². This follows by comparing maxima against an independent fresh pair and applying bounded convergence. Its row average is (1+2x³)/3 and the second moment of that average is 2/7.

## 4. Transfer consequence

For the compact self-adjoint operator T of kernel K, the unit constant vector e gives ||Te||²=E m(X)². Therefore the probability growth constant for the two-site ring satisfies

    ||T|| > √(2/7).

Indeed the positive almost-everywhere kernel has a simple positive top eigenvalue of strictly dominant modulus, so the cyclic traces have this limiting Nth-root growth. The variance argument concerns an open path and gives a necessary input for larger cycle comparisons. It makes no optimality claim for this last operator bound.

# Appendix A. Explicit high-mode bounds and an alternating exponential correction

Darby Bailey with OpenAI Codex, 17 December 2026. Local supplement to Part I using the uniform K=1 equation of [#620](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/620) and [#876](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/876). The argument assumes the signed roots have been indexed as in §4 of that proof.

For σ=+1 or −1 let x=xⱼ be respectively tⱼ or uⱼ. Then F(σx)=0, sⱼ₋₁<x<sⱼ, and the signed eigenvalue is σ/(4x³). Put

    a=√3,    θ=π/6−σ arctan 2,      w=(j−1)π+θ,
    α=(1+2σa)/5,                  β=(27a+14σ)/100.

For every j≥3 we have

    |x−w−α/w−β/w²| < 5/w³,
    |(w/x)³−1+3α/w²+3β/w³| < 38/w⁴.

The next coefficient of x, at w⁻³, is −148/375−4σa/25. The full algebraic part of the expansion is convergent near 1/w=0. Below we isolate an exponentially small error with a strict alternating sign.

## Phase equation

For real t>0 put v=1/t, q=exp(−at) and H=sech(at)=2q/(1+q²). Then a tanh(at)=a−a q H. Define

    A=2−4σa+4av+6v²,       B=4σ+2a+4v,
    Z(v)=B+iA=4 exp(iπ/6)(1−2iσ)+(4+4ia)v+6iv²,
    b₁=(4+4ia)/Z(0),         b₂=6i/Z(0),
    φ(t)=Im log(1+b₁v+b₂v²),
    C(t)=3v²+(3v²−2)cos(2t)−4(v+σ)sin(2t),
    E(t)=C(t)−a q [4(v−σ)cos t−2sin t].

Use the principal logarithm when |b₁v+b₂v²|<1. Direct substitution gives

    F(σt)/(t² cosh(at)) = |Z(v)| sin(θ+φ(t)−t) + H E(t).

Here |Z(0)|=√80, |b₁|<.9, |b₂|<.68. For t≥4.7 one has q<1/3000 by the degree-15 exponential sum at 8.1. Also

    |b₁v+b₂v²| < 1.05/t < .224,
    |φ(t)| < 1.36/t < .29,          |φ'(t)| < .08,
    6.5 < |Z| < 12,                  |E| < 7+13q.

The logarithm and derivative bounds follow by dividing 1.05/t and .9/t²+1.36/t³ by 1−.224, respectively. The last bound follows from |C|≤2+4(1+v).

At the auxiliary root sₖ, k≥2, we have sₖ>3π/2>4.7. Its tangent equation and the Lipschitz bound for arctangent give

    |sₖ−kπ+π/3| < 5 exp(−a sₖ) < .002.

In fact expansion at kπ−π/3 gives the leading correction (−1)ᵏ(a/2)exp(−a(kπ−π/3)) with error O(exp(−2aπk)), since the tangent derivative there is 4.

Now x>4.7, so |sin(θ+φ(x)−x)|<15 exp(−ax)/6.5. Thus x is within 4 exp(−ax) of θ+φ(x) plus an integer multiple of π, by the chord bound for sine. That integer is j−1. Indeed x−(j−1)π belongs to (−π/3−.002,2π/3+.002) and θ is at least arctan(1/2)>.46 from both endpoints of (−π/3,2π/3). Consequently, with q=exp(−ax),

    |x−w−φ(x)| < 4q,               |x−w| < 1.5/x.

## Uniform errors

Expanding the logarithm gives α=Im b₁ and β=Im(b₂−b₁²/2). The tail satisfies

    x³ |φ(x)−α/x−β/x²|
     ≤ .9·.68+.68²/(2x)+1.05³/[3(1−.224)] < 1.2.

Since 4x³q<.14 by monotonicity, we may replace φ(x) by x−w here with bound 1.4. We have .93 x<w<1.07 x, |α|<.9 and |β|<.61. Replacing x by w in the two denominators adds at most

    1.5 [ .9/.93 + .61·2.07/(.93²·4.7) ] < 2

to the scaled error. Since 3.4(1.07)³<5, the first bound follows. Now w>5.69 and |z|=|(x−w)/w|<1.61/w²<.05. The remainder in (1+z)⁻³ after the linear term is at most 6z²/(1−.05)⁵. Combining with the first bound gives the second since 15+6(1.61)²/.95⁵<38.

## Exponentially small correction and its sign

Define y as the fixed point of y=w+φ(y) on [w−.4,w+.4]. This interval lies in [4.7,∞) and the preceding estimates give a contraction taking it into itself. Moreover |x−y|<5 exp(−ax). The implicit equation for y−w as a function of 1/w is real analytic at zero, with derivative of the residual in y−w equal to one there. Hence the power series converges locally. Its cubic coefficient is Im(−b₁b₂+b₁³/3)−α², as stated above.

Write D=x−w−φ(x). Then sin D=(−1)^(j−1)H E(x)/|Z|, where all quantities on the right use t=x. As w increases,

    E(x)=−2cos(2θ)−4σsin(2θ)+O(1/w)
        =(11+2σa)/5+O(1/w).

Because |Z|=√80+O(1/w), H=2 exp(−aw)(1+O(1/w)) and φ'=O(1/w²) near x, we obtain

    x−y = (−1)^(j−1) [2(11+2σa)/(5√80)] exp(−aw) (1+O(1/w)).

The sign is already strict for j≥3. Hold v=1/x fixed and evaluate only the trigonometric factors of C at w+φ(x). Multiplying this value of C by |Z|² gives

    3v² |Z|²+(3v²−2)(B²−A²)−8(v+σ)AB
       = 176+32σa+(−384σ+96a)v+(−168−224σa)v²
         +(−192σ−32a)v³−24v⁴.

For σ=+1 the expression exceeds 230−220/4−560/16−250/64−24/256>100. For σ=−1 the constant exceeds 120 and all nonconstant coefficients except the last are positive. Thus the value of C at the phase exceeds 100/144. Changing the trigonometric argument by |D|<4q costs at most 56q by the derivative bound 14. The remaining correction to E costs at most 13q. This proves E(x)>0, so D has sign (−1)^(j−1) and x−y has the same sign by strict monotonicity of t−w−φ(t).

## Replay

Run `python3 -B index.py` followed by `python3 -B asymptotics.py` in this directory. The latter checks the two error estimates on all 1,020 supplied modes with 3≤j≤512 using outward integer arithmetic. The largest scaled absolute errors are below .967826 and 8.276125, respectively. It also checks positivity of B sin x−A cos x through j=20 for both signs. Beyond that finite check the exponential correction soon becomes too small to distinguish from zero at the supplied precision. The proof of the sign covers every j≥3. Controls reverse α, omit β or displace the phase by one period. Each is rejected at j=512 for both signs.

# Appendix B. Reproducible verification

Copy the named blocks to a clean directory and run them in order. All Python checks use ordinary Python 3.12 with assertions enabled. Only propose.py imports mpmath (1.3.0), which serves solely to propose integers. The two interval proofs are exact and check these integers independently. Use a fresh directory to avoid overwriting output files. The C++ calculation is independent of the Python scripts.

    python3 -B determinant.py
    python3 -B direct.py
    python3 -B moments.py
    python3 -B universal.py
    python3 -B flips.py
    python3 -B limit.py
    python3 -B propose.py
    python3 -B certify.py
    python3 -B index.py
    python3 -B asymptotics.py
    python3 -B three.py
    g++ -std=c++17 -O3 subdivide.cpp -o subdivide
    ./subdivide

The finite tests of the flip polynomials check examples. The proof for arbitrary N is in Part III. Part II relies on the seven-variable enumeration. Its expected terminal count is 3,520,823 with W ranging from 160 to 200.

### determinant.py

```python
"""Independent Laurent identity using kernel integration at x=0.
Avoids endpoint boundary formulas and any use of the cyclic moments.
Integer exponents of X=exp(sqrt(3)t/2), Y=exp(i t/2), t, i, sqrt(3).
"""
from fractions import Fraction as F
from itertools import permutations
from math import factorial as fac
assert __debug__
class Poly(dict):
 def __init__(self,z):
  if type(z) in (int,F):super().__init__({(0,0,0,0,0):F(z)} if z else {})
  else:super().__init__((k,v)for k,v in z.items() if v)
 def __add__(self,b):
  out=dict(self)
  for k,a in Poly(b).items():out[k]=out.get(k,0)+a
  return Poly(out)
 __radd__=__add__
 def __neg__(self):return Poly({k:-a for k,a in self.items()})
 def __sub__(self,b):return self+(-b)
 def __rsub__(self,b):return b+(-self)
 def __mul__(self,b):
  out={}
  for (x,y,z,i,h),a in self.items():
   for (X,Y,Z,I,H),c in Poly(b).items():
    k=(x+X,y+Y,z+Z,(i+I)%2,(h+H)%2)
    out[k]=out.get(k,0)+a*c*(-1)**((i+I)//2)*3**((h+H)//2)
  return Poly(out)
 __rmul__=__mul__
 def __pow__(self,k):
  assert type(k)==int and k>=0
  v=Poly(1)
  for _ in range(k):v*=self
  return v
def mon(x=0,y=0,z=0,i=0,h=0):return Poly({(x,y,z,i,h):F(1)})
I=mon(i=1);H=mon(h=1);t=mon(z=1)
def det(cols):
 total=0
 for order in permutations(range(3)):
  term=(-1)**sum(order[i]>order[j]for i in range(3)for j in range(i+1,3))
  for j,k in enumerate(order):term*=cols[j][k]
  total+=term
 return total

def transformed(w,u,v,j):
 # 4 t^(3-j) integral K^(j)(0,y) e^(wty) dy/2. On y<0 and y>0
 # the differentiated kernel is a polynomial. Integrate by parts directly.
 assert w**6==Poly(-1)
 inv=-(w**5)
 total=Poly(0)
 for s in [-1,1]:
  for k,c in enumerate((F(1,2),F(1,2),F(-s,8))):
   if k<j:continue
   m=k-j
   for l in range(m+1):
    base=2*c*fac(k)/fac(m-l)*(-1)**l*inv**(l+1)*t**(2-j-l)
    total+=s*base*(s**(m-l)*mon(s*u,s*v)-int(m==l))
 return total

def residual():
 initial=[];final=[]
 for u,v in ((0,2),(1,1),(1,-1)):
  w=(u*H+v*I)*F(1,2)
  col=[w**j- w**3*((-w)**j)for j in range(3)]
  initial.append(col)
  final.append([a-transformed(w,u,v,j)+w**3*transformed(-w,-u,-v,j) for j,a in enumerate(col)])
 A=det(initial);B=det(final)
 assert A==-6*H*(1-I)
 assert B
 print('initial determinant monomials',dict(A))
 return A,B

def equation():
 c=(mon(y=2)+mon(y=-2))*F(1,2)
 s=(mon(y=2)-mon(y=-2))*I*F(-1,2)
 h=(mon(x=2)+mon(x=-2))*F(1,2)
 j=(mon(x=2)-mon(x=-2))*H*F(1,2)
 return 3+(3-2*t*t)*(c*c-s*s)-8*t*(1+t)*s*c+(6+2*t*t)*h*c+4*t*(1-t)*j*c-4*t*(1+t)*h*s-2*t*t*j*s

def rotations():
 z=Poly(3)
 for u,v in ((0,4),(-2,-2),(2,-2)):
  # u sqrt(3)/2 +v i/2=2 i omega
  w=(v-u*H*I)*F(1,4)
  assert w**3==Poly(1)
  c=(mon(u,v)+mon(-u,-v))*F(1,2)
  s=(mon(u,v)-mon(-u,-v))*I*F(-1,2)
  z+=(3-2*(w*t)**2)*c-4*w*t*(1+w*t)*s
 return z
if __name__=='__main__':
 A,B=residual();f=equation()
 assert 12*B==A*f
 assert f==rotations()
 print('nominal monomials',len(f),'residual determinant terms',len(B))
 assert 12*B!=A*(f+1)
 print('PASS direct centred kernel, normalized determinant and all three frequencies')
```

### direct.py

```python
"""Exact monomial convolution on the two moving subintervals, Python 3.10+.
No determinant, spectral approximation or scalar moment recurrence is used.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd,lcm,comb
from hashlib import sha256
import json,sys
assert __debug__
# Coefficients of twice the base kernel. First exponent is the integration variable.
L={(2,0):1,(1,1):2,(0,2):1}
U={(2,0):-1,(1,1):-2,(0,2):-1,(1,0):4,(0,1):4,(0,0):-2}
unit={(0,0):1}
def combine(*terms):
 d={}
 for w,Q in terms:
  for ij,a in Q.items():d[ij]=d.get(ij,0)+w*a
 return {ij:a for ij,a in d.items() if a}

@lru_cache(None)
def binomial(k):
 return tuple((-1)**z*comb(k,z)for z in range(k+1))
def primitive(P,Q,cut,scale):
 # At t=cut evaluate an antiderivative vanishing at t=0 of P(x,t) Q(t,y).
 # A common scale clears every t-power integration denominator.
 d={}
 for (i,j),p in P.items():
  for (a,b),q in Q.items():
   k=1+j+a
   assert not scale%k
   w=p*q*(scale//k)
   if cut in ['X','1']:
    ij=(i+k if cut=='X' else i,b)
    d[ij]=d.get(ij,0)+w
   elif cut=='1-X':
    for z,B in enumerate(binomial(k)):
     ij=(i+z,b);d[ij]=d.get(ij,0)+w*B
   else:
    assert cut=='1-Y'
    for z,B in enumerate(binomial(k)):
     ij=(i,b+z);d[ij]=d.get(ij,0)+w*B
 return {ij:a for ij,a in d.items()if a}
def advance(n,K,raw=False,wrong=False):
 A,B,den=K
 low=L;high=L if raw else U
 scale=lcm(*range(1,3*n+3))
 r='1-X' if n%2 or wrong else 'X';s='1-Y'
 last=primitive(B,high,'1',scale)
 # Low branch has r<=s. Integrate A*low on 0:r, B*low on r:s, B*high on s:1.
 lowpiece=combine((1,primitive(A,low,r,scale)),(-1,primitive(B,low,r,scale)),
                  (1,primitive(B,low,s,scale)),(-1,primitive(B,high,s,scale)),(1,last))
 # High branch has s<=r. Integrate A*low on 0:s, A*high on s:r, B*high on r:1.
 highpiece=combine((1,primitive(A,low,s,scale)),(-1,primitive(A,high,s,scale)),
                   (1,primitive(A,high,r,scale)),(-1,primitive(B,high,r,scale)),(1,last))
 den*=2*scale
 g=gcd(den,*lowpiece.values(),*highpiece.values())
 return ({ij:v//g for ij,v in lowpiece.items()},{ij:v//g for ij,v in highpiece.items()},den//g)
def diag(P,bound):
 return sum(F(a,i+j+1)*bound**(i+j+1) for (i,j),a in P.items())
def trace(n,K):
 A,B,den=K
 ans=diag(A,F(1)) if n%2==0 else diag(A,F(1,2))+diag(B,F(1))-diag(B,F(1,2))
 return ans/den
def check(n,K,jump):
 A,B,den=K
 D=3*n-1
 assert max(i+j for i,j in A.keys()|B.keys())==D
 swap=lambda P:{(j,i):v for (i,j),v in P.items()}
 assert (A==swap(A) and B==swap(B)) if n%2 else (A==swap(B))
 diff=combine((1,B),(-1,A))
 # Check every coefficient in the jump polynomial c (y-r_n(x))^(3n-1).
 for j in range(D+1):
  coeff=den*jump*comb(D,j)
  if n%2:
   for i,z in enumerate(binomial(D-j)):
    assert diff.pop((i,j),0)==coeff*z*(-1)**(D-j)
  else:assert diff.pop((D-j,j),0)==coeff*(-1)**(D-j)
 assert not diff
 assert all(isinstance(v,int)for v in list(A.values())+list(B.values()))
def kernel_hash(K):
 A,B,den=K
 return sha256(repr((sorted(A.items()),sorted(B.items()),den)).encode('ascii')).hexdigest()
def run(N):
 assert N>=4
 K=L,U,2;jump=F(-1);rows=[];traces=[]
 for n in range(1,N+1):
  check(n,K,jump)
  v=trace(n,K)
  assert F(1,2**n)<v if n>1 else v==F(1,2)
  if n>1:assert v<traces[-1]
  if n==2:assert v==F(1,3)
  traces.append(v)
  meta={'n':n,'trace':str(v),'degree':3*n-1,'terms':[len(K[0]),len(K[1])],
        'denominator':str(K[2]),'kernel_sha256':kernel_hash(K)}
  rows.append(meta);print(n,str(v) if n<=12 else float(v),meta['terms'],flush=True)
  if n==2:wrong=trace(3,advance(n,K,wrong=True))
  if n<N:
   K=advance(n,K)
   d=3*n-1;jump*=F(2*(-1)**d,(d+1)*(d+2)*(d+3))
 assert wrong!=traces[2]
 raw=(L,L,2)
 assert trace(1,raw)==F(2,3) and trace(2,advance(1,raw,raw=True))==F(31,60)
 doc={'kernel':'T(x,y)=(x+y)^2/2−max(x+y−1,0)^2','method':'exact monomial convolution',
      'controls':{'untruncated p1':'2/3','untruncated p2':'31/60','wrong parity p3':str(wrong)},'moments':rows}
 with open('moments.json','w')as f:json.dump(doc,f,indent=2,ensure_ascii=False);f.write('\n')
 with open('moments.tsv','w')as f:
  f.write('N\tnumerator\tdenominator\n')
  for n,v in enumerate(traces,1):f.write(f'{n}\t{v.numerator}\t{v.denominator}\n')
 print('PASS',N,'traces. Wrong parity p3:',wrong)
if __name__=='__main__':run(int(sys.argv[1])if len(sys.argv)>1 else 30)
```

### moments.py

```python
"""Integer Fredholm recurrence. Python 3.11+, no numerical approximations."""
from fractions import Fraction as Q
from math import comb,factorial
from pathlib import Path
import json,sys
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(50000)

def h(n):
    """(3n)! times [z^n] det(I-zT)."""
    if n==0:return 1
    m=3*n
    s=(-1)**(m//2)
    if n%2:return s*(1<<n)*m*(m-1)//4
    return s*(1<<n)*(m*m+3*m+6)//8

def masses(N,flip=0):
    c=[h(n) for n in range(N+1)]
    if flip:c[flip]*=-1
    a=[0]
    for n in range(1,N+1):
        a.append(-n*c[n]-sum(comb(3*n,3*j)*c[j]*a[n-j] for j in range(1,n)))
    return a

def check(a,b,p):
    k=10**p
    # a odd, b even.
    n,d=a[1].as_integer_ratio()
    def floor_root(x,m):
        lo=0;hi=k+1
        while lo+1<hi:
            u=(lo+hi)//2
            if u**m*x.denominator<=k**m*x.numerator:lo=u
            else:hi=u
        return lo
    l=floor_root(a[1],a[0]);u=floor_root(b[1],b[0])+1
    assert 0<l<u<=k
    return str(l),str(u),p

def run(N=160):
    assert N%2==0 and N>=30
    a=masses(N)
    v=[Q(u,factorial(3*n))for n,u in enumerate(a)]
    truth=[(int(n),Q(int(x),int(y)))for n,x,y in [row.split() for row in (Path('moments.tsv')).read_text().splitlines()[1:]]]
    assert len(truth)>=30 and all(v[n]==q for n,q in truth if n<=N)
    for bad in (1,2,3,9,21):
        d=masses(30,bad)
        assert next(i for i in range(1,31)if a[i]!=d[i])==bad
    for n in range(3,N-1):
        assert (v[n]**(n+2)<v[n+2]**n)==bool(n%2)
    print('PASS direct convolution through',min(N,len(truth)),'negative controls',5,'powers through',N,flush=True)
    brackets=[]
    for i in sorted(set((6,10,20,30,N))):
        l,r,p=check((i-1,v[i-1]),(i,v[i]),i)
        print('N',i,'L',l,'U',r,'over 10^',p)
        brackets.append(dict(n=i,p=p,lo=l,hi=r))
    Path(f'cyclic{N}.json').write_text(json.dumps(dict(brackets=brackets,scaled_traces=list(map(str,a)),scaled_determinant=[h(i) for i in range(N+1)]),indent=2)+'\n')
if __name__=='__main__':run(int(sys.argv[1])if len(sys.argv)>1 else 160)
```

### universal.py

```python
"""Exact scalar audit of Part III. Standard Python 3.10+, run with assertions."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
assert __debug__

def main():
 d0=F(1,7);M=F(5,28);U=F(5,24)
 assert F(160,1120)==d0 and F(200,1120)==M and 7*M/6==U
 # Integrate [1-7(1-u)^6]^2 in powers of u.
 a=[-6]+[(-1)**(j+1)*7*comb(6,j)for j in range(1,7)]
 assert sum(F(v*w,i+j+1) for i,v in enumerate(a)for j,w in enumerate(a))==F(36,13)
 eps=F(1,25)
 assert 1 < 49*13*eps*eps
 b=lambda d:F(11,30)*(2*d-F(1,6))
 assert b(d0)>eps/2
 P=lambda d:b(d)**2-b(d)*eps-(U-d)*(d-d0)
 A=(P(1)+P(-1))/2-P(0);B=(P(1)-P(-1))/2
 assert A==F(346,225) and B**2-4*A*P(0)==-F(42757,1323000000)
 print('PASS variance quadratic',A,B,P(0),'discriminant',B**2-4*A*P(0))
 t=F(108,1000);c=F(1,6)
 assert t/(1-t)**2>F(11,30)**2
 # 1/6 - (1-6t)/(6-t) = 35t/(6(6-t)); lower slope 35/36.
 assert c-(1-6*t)/(6-t)==35*t/(6*(6-t))
 r=F(22,100);y=F(52,100)
 assert (1-r)<F(35,36) and c<r<F(1,3)<y
 for x in [r,y]:
  margin=x*(1-x)/(1+x)**2-t
  assert margin>0
  print('PASS phase margin at',x,'=',margin)
 assert y*y-c-t*(1-y*y)>0
 assert (F(7,3)+4-2*y)*r**2<2*y**3
 assert r<y
 # Small-degree and final map.
 d=F(9,10)
 assert 1/(1+t)>d and (1+c)*2<4
 assert 16*d*d>8*(1+c*c) and 25*d*d>20
 assert 16-20+5==1 and (4*c-1)/(4*c+1)==-F(1,5)
 # Controls: removing the variance estimate would allow both the rank-two
 # t=1/6 obstruction and a lower phase crossing at the upper test endpoint.
 assert F(1,6)>=y*(1-y)/(1+y)**2
 assert F(109,1000)>=y*(1-y)/(1+y)**2
 print('PASS scaled spectral, phase derivative, trace and small-degree inequalities')
 print('PASS looser t=1/6 and t=.109 fail the upper phase margin control')
if __name__=='__main__':main()
```

### flips.py

```python
"""Independent integer and rational checks for the marked model. Python 3.10+."""
from math import comb, factorial
from fractions import Fraction as F
from pathlib import Path
import json
assert __debug__

def h(n):
 m=3*n;sign=(-1)**(m//2)
 return sign*(2**n*m*(m-1)//4 if n%2 else 2**n*(m*m+3*m+6)//8)

def centered(N):
 # (3n)! [h^j] Q_n(h). Odd coefficients of the determinant carry h.
 A=[[]]
 for n in range(1,N+1):
  p=[0]*(n+1)
  for i in range(1,n+1):
   c=-(1<<i)*h(i)
   if i==n:p[i%2]+=n*c;continue
   c*=comb(3*n,3*i)
   for j,t in enumerate(A[n-i]):
    if t:p[j+i%2]+=c*t
  assert p[-1]==factorial(3*n) and all(p[j]==0 for j in range((n+1)%2,n+1,2))
  A.append(p)
 return A

def probabilities(p):
 n=len(p)-1;out=[0]*(n+1)
 for j,u in enumerate(p):
  if u:
   for a in range(j+1):
    v=u*comb(j,a)
    for b in range(n-j+1):out[a+b]+=v*(-1)**b*comb(n-j,b)
 assert all(x>0 and x%(1<<n)==0 for x in out)
 ans=[x>>n for x in out]
 assert ans==ans[::-1] and sum(ans)==factorial(3*n)
 if n>=3:
  assert sum((2*j-n)**2*t for j,t in enumerate(ans))==n*F(418,315)*sum(ans)
 return ans

def open_chain(N):
 # Apply the uncentered unit-square kernel to a polynomial by termwise integration.
 # Start from the lower piece over [0,1], subtract the positive-part correction
 # ∫_(1-x)^1 y^j(y+x-1)^2 dy written with t=1-y.
 f=[F(1)];w=[]
 for i in range(N):
  w.append(sum(z/(j+1)for j,z in enumerate(f)))
  g=[F(0)]*(len(f)+3)
  for j,z in enumerate(f):
   if z:
    g[0]+=z/(2*(j+3));g[1]+=z/(j+2);g[2]+=z/(2*(j+1))
    for k in range(j+1):g[k+3]-=z*(-1)**k*comb(j,k)*F(2,(k+1)*(k+2)*(k+3))
  f=g
 return w

def direct(N):
 # Independent transfer expansion. Inputs only ordinary cyclic trace integrals
 # and open-chain integrals computed above. Never reads centered coefficients.
 w=open_chain(N)
 p={int(n):F(int(a),int(b)) for n,a,b in (line.split() for line in Path('moments.tsv').read_text().splitlines()[1:])}
 runs=[[F(1)]+[F(0)]*N];out=[]
 for k in range(1,N+1):
  runs.append([sum(w[i]*runs[k-1][j-i]for i in range(j+1)) for j in range(N-k+1)])
 for n in range(1,N+1):
  z=[F(0)]*(n+1)
  for k in range(n+1):
   c=p[n] if k==0 else F(n,k)*runs[k][n-k]
   for l in range(n-k+1):z[k+l]+=c*comb(n-k,l)*(-1)**l
  out.append([v*factorial(3*n)for v in z])
 return out

def root_count(p):
 # Evaluate i^(-n) Q_n(ib) / b^(n mod 2) at b=87*j/(100*g).
 n=len(p)-1;c=[u*(-1)**i for i,u in enumerate(p[::-2])]
 def sign(j,g):
  x=(87*j)**2;d=(100*g)**2
  a=c[0];v=1
  for t in c[1:]:v*=d;a=a*x+t*v
  return int(a>0)-int(a<0)
 g=2*n
 while g<=2**16:
  prev=sign(0,g);assert prev!=0
  changes=0
  for j in range(1,g+1):
   cur=sign(j,g)
   if cur:
    changes+=prev!=cur;prev=cur
  if changes==n//2:return g
  g*=2
 raise AssertionError((n,changes))

def abstract_control():
 # Abstract rank-two sufficient-data failure for d=1/7, a=1/6.
 # z^3−b z²+z−b/7 is characteristic after scaling and rotating.
 p=[[F(3)],[0,F(1)],[-2,F(0),F(1)]]
 for n in range(3,9):
  v=[F(0)]*(n+1)
  for j,c in enumerate(p[-1]):v[j+1]+=c
  for j,c in enumerate(p[-2]):v[j]-=c
  for j,c in enumerate(p[-3]):v[j+1]+=F(c,7)
  p.append(v)
 f=p[8][::2]
 assert f==[2,-F(624,49),F(768,49),-F(48,7),1]
 # Sturm chain in ascending powers, unnormalized.
 seq=[f,[j*c for j,c in enumerate(f) if j]]
 while len(seq[-1])>1:
  a=seq[-2][:];b=seq[-1]
  while len(a)>=len(b):
   t=a[-1]/b[-1];j=len(a)-len(b)
   for k,v in enumerate(b):a[j+k]-=t*v
   assert a.pop()==0
   while a and a[-1]==0:a.pop()
  seq.append([-c for c in a])
 assert [v[0]>0 for v in seq]==[True,False,True,False,False]
 assert [v[-1]>0 for v in seq]==[True,True,True,True,False]
 print('PASS abstract rank-two control N=8 gives two positive squared roots')

def main():
 abstract_control()
 N=48
 base=direct(30)
 C=centered(N);A=[probabilities(p)for p in C[1:]]
 assert A[:30]==base
 assert A[1]==[240,240,240]
 g=max(root_count(p)for p in C[2:])
 print('PASS direct-chain integrals through 30, exact shape and variance through',N)
 print('PASS unit-circle zeros through',N,'by sign variations, max grid',g)
 # Negative controls. Missing rank-one insertions and independent uniform flips.
 assert base[1]!=[240,-480,240] and base[1]!=[180,360,180]
 assert base[2]!=[z*factorial(9)//8 for z in [1,3,3,1]]
 print('PASS wrong-mark and two binomial controls rejected')
 path=Path('flip_masses.json')
 path.write_text(json.dumps(dict(denominator='(3n)!',n0=2,n1=N,rows=A[1:]),separators=(',',':'))+'\n')
 print('first three rows n=2..4',A[1:4])
if __name__=='__main__':main()
```

### limit.py

```python
"""Two exact replays for the log-uniform limit. Python 3.10+, standard library."""
from fractions import Fraction as F
from math import comb,factorial
from pathlib import Path
from flips import root_count
import json
assert __debug__
Z=F(0);O=F(1)

def convolution(L,n):
 z=[Z]*(n+1)
 if n<0:return []
 for j in range(n+1):
  for a,u in enumerate(L[j]):
   for b,v in enumerate(L[n-j]):z[a+b]+=u*v
 return z

def paths(N):
 # Eliminate the largest magnitude, leaving one or two independent paths.
 L=[[O]];cycles=[]
 for n in range(1,N+1):
  p=[Z]*(n+1)
  for j,v in enumerate(convolution(L,n-1)):
   w=v+L[-1][j]
   p[j]+=w;p[j+1]+=w
  for j,v in enumerate(convolution(L,n-2)):
   p[j]+=v/2;p[j+2]+=v/2
  L.append([v/(3*n+1)for v in p])
  assert sum(L[-1])==1
  if n<2:continue
  c=[Z]*(n+1)
  for j,v in enumerate(L[-2]):c[j]+=v/3;c[j+1]+=v/3
  for j,v in enumerate(L[-3]):c[j]+=v/6;c[j+2]+=v/6
  assert sum(c)==1 and c==c[::-1]
  cycles.append(c)
 return cycles

def transformed(N):
 # D_h(z)=E(z²)+6hz E'(z²). Compute the formal power traces.
 E=[O]
 for i in range(1,N//2+1):E.append(-E[-1]/(6*i*(6*i-5)))
 def d(j):return E[j//2] if j%2==0 else -E[j//2]/(3*j-2)
 A=[[]]
 for n in range(1,N+1):
  p=[Z]*(n+1);p[n%2]=-n*d(n)
  for j in range(1,n):
   v=d(j)
   for k,u in enumerate(A[n-j]):
    if u:p[k+j%2]-=u*v
  assert p[-1]==O
  A.append(p)
 return A

def flip_poly(p):
 n=len(p)-1;out=[Z]*(n+1)
 for j,v in enumerate(p):
  if v:
   for k in range(j+1):
    q=v*comb(j,k)
    for l in range(n-j+1):out[k+l]+=q*(-1)**l*comb(n-j,l)
 return [v/(1<<n)for v in out]

def eh(x,N=36):
 assert 0<x<7 and N%2==0
 a=b=E=H=O
 for k in range(1,N+2):
  a=-a*x/(6*k*(6*k-5));b=-b*x/(6*k*(6*k+1))
  E+=a;H+=b
 return E,E-a,H,H-b

def enclose(kind,seed):
 # Input proposed cells are decimal guesses only. All endpoints are replayed.
 D=10**len(seed);k=int(seed)
 out=[]
 for u in (k,k+1):
  z=F(D,u)
  if kind=='a':
   assert 6<z<F(13,2)
   l,h,_,_=eh(z)
  else:
   assert F(3,2)<z<2
   e,E,g,G=eh(z*z/4)
   l,h=e-z*G/2,E-z*g/2
  assert (h<0 if u==k else l>0)
  out.append(F(u,D))
 print('PASS',kind,'in (0.'+seed+',0.'+str(k+1)+')')
 return out

def main():
 N=36;v=transformed(N)
 z=paths(N)
 assert [flip_poly(p)for p in v[2:]]==z
 assert z[0]==[F(1,3)]*3 and z[1][0]==F(5,28)
 for n,row in enumerate(z,2):
  if n>=3:assert sum((2*i-n)**2*c for i,c in enumerate(row))==F(9,7)*n
  assert all(x>0 for x in row)
 print('PASS limit determinant and rank elimination, symmetry, variance through',N)
 print('PASS full rational grid root checks, maximum grid',max(root_count(p)for p in v[2:]))
 try:enclose('a','154146812033866377935833803896145163881997631403795')
 except AssertionError:print('PASS adjacent a cell rejected')
 else:raise AssertionError('false adjacent a cell')
 a=enclose('a','154146812033866377935833803896145163881997631403796')
 L,U=enclose('lambda','563889389100168410652235009295805861797452141854715')
 c=lambda x:(4*x-1)/(1+2*x)
 print('PASS edge coefficient cell numerator',int(c(L)*10**48),'denominator 10^48')
 assert int(c(L)*10**48)==int(c(U)*10**48)
 # Wrong-law control: a uniform-entry cyclic mass cannot equal the limiting one.
 assert z[1][0]!=F(313,1680)
 path=Path('limit_masses.json')
 path.write_text(json.dumps(dict(first=2,last=N,rows=[[str(x)for x in row]for row in z]),separators=(',',':'))+'\n')
 print('first rows',*[list(map(str,row))for row in z[:3]])
if __name__=='__main__':main()
```

### propose.py

```python
"""Floating root proposals only. Exact integer verification uses certify.py separately."""
import mpmath as m
import json
from pathlib import Path
m.mp.dps=98
rt=m.sqrt(3)
def f(x):
 c=m.cos(x);s=m.sin(x);k=m.sech(rt*x);q=rt*m.tanh(rt*x)
 return k*(3+(3-2*x*x)*(c*c-s*s)-8*x*(1+x)*s*c)+(6+2*x*x)*c+4*x*(1-x)*q*c-4*x*(1+x)*s-2*x*x*q*s
def o(x):
 return m.sin(x)*(1+2*m.cos(x)*m.sech(rt*x))+rt*m.tanh(rt*x)*m.cos(x)
def find(g,left,right):
 try:
  r=m.findroot(g,(left+(right-left)*m.mpf('0.31'),left+(right-left)*m.mpf('0.64')),verify=False)
  if left<r<right and abs(g(r))<m.mpf('1e-81'):return r
 except (ValueError,ZeroDivisionError):pass
 a=g(left)
 assert a*g(right)<0
 for _ in range(300):
  mid=(left+right)/2
  if g(mid)*a>0:left=mid
  else:right=mid
 return (left+right)/2
def propose(n):
 prev=m.mpf(0);r=[]
 for j in range(1,n+1):
  v=find(o,(j-m.mpf('.5'))*m.pi,j*m.pi)
  t=find(f,prev,v);u=find(lambda x:f(-x),prev,v)
  assert prev<t<u<v
  r.append([int(10**64/(4*x**3))for x in (t,u)])
  if j in (1,2,3,4) or j%64==0:print(j,r[-1],flush=True)
  prev=v
 return r
if __name__=='__main__':
 r=propose(512);p=Path('brackets.json')
 if not p.exists():p.write_text(json.dumps(r)+'\n')
 else:assert r==json.loads(p.read_bytes())
```

### certify.py

```python
"""Rational enclosure via determinant Taylor coefficients. No numerical dependencies."""
from pathlib import Path
import json,hashlib,time

Q=10**64
P=10**300
def signs(k,side):
    # Evaluate D(side*Q/k) and the odd part at the positive argument.
    # v_n = P (2 Q / k)^n/(3n)! on an integer interval.
    num=2*Q
    l=r=P
    dl=dr=8*P
    ol=orr=0
    for n in range(1,6200):
        m=3*n
        den=k*m*(m-1)*(m-2)
        l,r=l*num//den,-((-r*num)//den)
        sign=(-1 if m&2 else 1)
        b=sign*((m*m+3*m+6) if n%2==0 else 2*m*(m-1))
        x,y=(l*b,r*b) if b>0 else (r*b,l*b)
        if n%2:
            ol+=x;orr+=y
            if side<0:x,y=-y,-x
        dl+=x;dr+=y
        # Both coefficient magnitudes <=2 m^2 for m>=3. Ratio for the
        # majorant decreases in m. Once <= 1/2, all unseen terms together
        # are bounded by the last majorant (including the first missing term).
        if n%8 or 2*num*(m+3)**2>m*m*k*(m+1)*(m+2)*(m+3):continue
        err=2*m*m*r
        d=1 if dl>err else -1 if dr < -err else 0
        o=1 if ol>err else -1 if orr < -err else 0
        if d and o:return d,o,n
    raise AssertionError(('no sign separation',k,side))
def bracket(j,pair):
    assert type(j)==int and j>=1 and len(pair)==2
    assert all(type(v)==int and v>0 for v in pair)
    assert pair[0]>pair[1]+1
    count=0
    for side,k0 in zip((1,-1),pair):
        for add in (0,1):
            k=k0+add
            # max(0,j-3/2) pi < (Q/(4k))^(1/3) < j pi,
            # using the classical bounds 333/106 < pi < 355/113.
            assert Q*226**3>4*k*(max(0,2*j-3)*355)**3
            assert Q*106**3<4*k*(j*333)**3
            d,o,m=signs(k,side)
            assert o==(-1)**j and d==(-1)**(j-add)
            count+=m
    return count

def check(pairs):
    assert len(pairs)==512
    total=sum(bracket(j,pair)for j,pair in enumerate(pairs,1))
    # Positive lower and upper squared tail bounds.
    gap=[Q*Q-3*sum((k+a)**2 for v in pairs for k in v)for a in (1,0)]
    assert 0<gap[0]<gap[1]
    print('PASS',len(pairs)*2,'eigenvalues',total,'terms','gap numerators',gap,'denominator',3*Q*Q)
    return gap

def controls(pairs):
    for j,pair in [(1,[pairs[0][0]+1,pairs[0][1]]),(2,pairs[3]),(10,pairs[9][::-1]),(70,[pairs[69][0],pairs[69][1]-1]),(512,[pairs[-1][0]+1,pairs[-1][1]])]:
        try:bracket(j,pair)
        except AssertionError:continue
        raise RuntimeError('accepted a damaged interval')
    print('PASS rejected five corruptions')
if __name__=='__main__':
    start=time.process_time()
    data=Path(__file__).with_name('brackets.json').read_bytes()
    print('SHA256',hashlib.sha256(data).hexdigest(),flush=True)
    pairs=json.loads(data)
    check(pairs)
    controls(pairs)
    print('CPU',time.process_time()-start)
```

### index.py

```python
"""Independently test external 64-place root cells by normalized elementary functions.
All arithmetic is integer with outward rounding. Requires no numerical libraries.
"""
from math import isqrt, factorial
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json,sys
assert __debug__
S=10**106
CELL=10**64
class I:
 __slots__=('l','u')
 def __init__(self,l,u):
  assert type(l)==type(u)==int and l<=u
  self.l=l;self.u=u
 def __add__(x,y):
  if type(y)==int:return I(x.l+S*y,x.u+S*y)
  return I(x.l+y.l,x.u+y.u)
 __radd__=__add__
 def __neg__(x):return I(-x.u,-x.l)
 def __sub__(x,y):return x+(-y)
 def __rsub__(x,y):return y+(-x)
 def __mul__(x,y):
  if type(y)==int:return I(x.l*y,x.u*y)if y>=0 else I(x.u*y,x.l*y)
  p=x.l*y.l,x.l*y.u,x.u*y.l,x.u*y.u
  return I(min(p)//S,-(-max(p)//S))
 __rmul__=__mul__
 def __truediv__(x,y):
  if type(y)==int:
   assert y>0
   return I(x.l//y,-(-x.u//y))
  assert y.l>0
  return x*I(S*S//y.u,-(-S*S//y.l))
 def __lt__(x,y):return x.u<(y*S if type(y)==int else y.l)
 def __gt__(x,y):return x.l>(y*S if type(y)==int else y.u)
 def sign(x):
  if x.l>0:return 1
  if x.u<0:return -1
  raise AssertionError('zero enclosed')
 def margin(x):
  x.sign()
  return min(abs(x.l),abs(x.u))
ONE=I(S,S)
def atan(d):
 # Alternating series at 1/d. Last included term is negative.
 k=100
 a=sum(Q((-1)**j,(2*j+1)*d**(2*j+1))for j in range(k))
 b=a+Q(1,(2*k+1)*d**(2*k+1))
 return I(a*S//1,-(-b*S//1))
PI=16*atan(5)-4*atan(239)
ROOT=I(isqrt(3*S*S),isqrt(3*S*S)+1)
def invcube(cell):
 assert type(cell)==int and 0<cell<CELL
 M=S**3*CELL//(4*cell)
 z=1<<((M.bit_length()+2)//3)
 while True:
  t=(2*z+M//(z*z))//3
  if t>=z:break
  z=t
 assert z**3<=M<(z+1)**3
 return I(z,z+1)

def elementary(t):
 k=14;x=t/(1<<k);y=ROOT*x
 assert 0<x<1 and 0<y<1
 # Direct degree-84 real Taylor polynomials, plus the derivative remainder.
 # No reduction modulo pi. Rebuild full arguments by double angles.
 assert factorial(85)>S
 a=b=ONE;c=q=ONE;s=I(0,0)
 for j in range(1,85):
  a=(a*x)/j;b=-(b*y)/j
  q=q+b
  if j%2:s=s+(a if j%4==1 else -a)
  else:c=c+(a if j%4==0 else -a)
 e=I(-1,1)
 c,s,q=c+e,s+e,q+e
 for _ in range(k):
  c,s,q=c*c-s*s,2*c*s,q*q
 # Intersection with [0,1] is valid for exp of a nonpositive argument.
 q=I(max(q.l,0),min(q.u,S))
 H=2*q/(1+q*q);J=ROOT*(1-q*q)/(1+q*q)
 return c,s,H,J

def evaluate(t,sigma):
 c,s,H,J=elementary(t)
 # F(sigma*t)/cosh(sqrt(3)*t), directly from #876. T=evaluated signed argument.
 T=sigma*t;S1=sigma*s;J1=sigma*J
 g=H*(3+(3-2*T*T)*(c*c-S1*S1)-8*T*(1+T)*S1*c)
 g=g+(6+2*T*T)*c+4*T*(1-T)*J1*c-4*T*(1+T)*S1-2*T*T*J1*S1
 f=s+c*(J+2*s*H)
 return g,f,c

def inside(t,j,f,c):
 # Auxiliary root s_k lies in ((k-1/2)pi,k pi) where its tangent equation
 # is strictly increasing. Compare the equation after multiplying by cosine.
 if not t>(j-1)*PI:
  assert j>1 and t>(2*j-3)*PI/2 and t<(j-1)*PI
  assert f.sign()*c.sign()==1
 if not t<(2*j-1)*PI/2:
  assert t>(2*j-1)*PI/2 and t<j*PI
  assert f.sign()*c.sign()==-1

def verify(j,cell,sigma):
 lo=invcube(cell+1);hi=invcube(cell)
 assert lo<hi
 results=[]
 for t in (lo,hi):
  g,f,c=evaluate(t,sigma)
  inside(t,j,f,c)
  results.append(g)
 assert results[0].sign()*results[1].sign()==-1,(j,cell,sigma)
 return min(z.margin()for z in results)

def main(path):
 data=path.read_bytes();arr=json.loads(data)
 assert arr and all(len(pair)==2 for pair in arr)
 # At t>=pi/2, cosh(sqrt(3)*t)>7, so sec^2(t)+3 sech^2(sqrt(3)t)
 # minus the two derivative errors is strictly positive.
 x=ROOT*PI/2
 assert 1+x*x/2+x*x*x*x/24+x*x*x*x*x*x/720>7 and 2+2*ROOT<7
 minval=None;loc=None
 for j,(a,b) in enumerate(arr,1):
  assert a>b+1 and (j==1 or arr[j-2][1]>a+1)
  for cell,sigma in [(a,1),(b,-1)]:
   v=verify(j,cell,sigma)
   if minval is None or v<minval:minval=v;loc=[j,sigma]
 # Controls: wrong adjacent cell, wrong sign, wrong mode index, wrong scale.
 a=arr[0][0]
 controls=[]
 for name,j,cell,sign in [('adjacent',1,a+1,1),('opposite',1,a,-1),('index',2,a,1),('scale',1,a//10,1)]:
  try:verify(j,cell,sign)
  except AssertionError:controls.append(name)
 assert len(controls)==4
 meta={'source_sha256':sha256(data).hexdigest(),'pairs':len(arr),'decimal_places':64,
       'sign_checks':4*len(arr),'smallest_absolute_F_over_cosh_lower_numerator':str(minval),
       'denominator':'10^106','min_position':loc,'negative_controls_rejected':controls}
 print(meta)
 Path('index.json').write_text(json.dumps(meta,indent=2)+'\n')
 print('PASS all endpoints and index intervals, given uniqueness between auxiliary roots')
if __name__=='__main__':main(Path(sys.argv[1]) if len(sys.argv)>1 else Path('brackets.json'))
```

### asymptotics.py

```python
"""Outward replay of the two signed expansions on the supplied spectrum."""
import json
from pathlib import Path
from fractions import Fraction as F
from math import factorial
from index import I, PI, ROOT, ONE, S, CELL, atan, invcube, elementary
assert __debug__

def constants():
 t=F(47,10);a=F(1732,1000);y=F(81,10)
 p=F(9,10);q=F(68,100);m=F(224,1000);M=F(105,100)
 assert a*t>y and sum(y**j/factorial(j) for j in range(16))>3000
 assert t**3*4/3000<F(14,100)
 assert p+q/t<M and M/t<m
 assert M/(1-m)<F(136,100) and F(136,100)/t<F(29,100)
 assert (p+2*q/t)/(1-m)/t**2<F(8,100)
 assert p*q+q*q/(2*t)+M**3/(3*(1-m))<F(12,10)
 b=F(93,100);c=F(107,100)
 assert F(3,2)*(p/b+F(61,100)*(c+1)/(t*b*b))<2
 assert F(34,10)*c**3<5
 assert F(161,100)/F(569,100)**2<F(5,100)
 assert 15+6*F(161,100)**2/F(95,100)**5<38
 assert atan(2)>46*ONE/100 and 2*PI+PI/6-PI/2+atan(2)>569*ONE/100

def norm(x):
 return max(-x.l,x.u)

def main():
 constants()
 path=Path('brackets.json')
 pairs=json.loads(path.read_text())
 largest=[0,0];positions=[None,None]
 shift=[];rejected=[0,0,0];total=0
 for j,(p,q) in enumerate(pairs,1):
  if j<3:continue
  for sig,k in [(1,p),(-1,q)]:
   x=I(invcube(k+1).l,invcube(k).u)
   lam=I(k*(S//CELL),(k+1)*(S//CELL))
   w=(j-1)*PI+PI/6-sig*(PI/2-atan(2))
   alpha=(1+2*sig*ROOT)/5;beta=(27*ROOT+14*sig)/100
   e1=(x-w)*w*w*w-alpha*w*w-beta*w
   e2=(4*w*w*w*lam-1)*w*w*w*w+3*alpha*w*w+3*beta*w
   for i,e in enumerate([e1,e2]):
    z=norm(e)
    if z>largest[i]:largest[i]=z;positions[i]=(j,sig)
   assert norm(e1)<5*S and norm(e2)<38*S
   total+=1
   if j<=20:
    c,s,H,J=elementary(x)
    v=ONE/x;A=2-4*sig*ROOT+4*ROOT*v+6*v*v;B=4*sig+2*ROOT+4*v
    # (B sin x - A cos x) / |Z| = sin(x-theta-phi(x))
    assert B*s-A*c>0
    shift.append((j,sig))
   if j==len(pairs):
    for i,z in enumerate([e1+2*alpha*w*w,e1+beta*w,e1+PI*w*w*w]):
     assert z>5 or z< -5
     rejected[i]+=1
 assert total==2*(len(pairs)-2) and all(k==2 for k in rejected)
 print('analytic constants and',total,'signed modes j>=3 pass')
 print('scaled errors bounded above at',positions,'by millionths',[(z*10**6+S-1)//S for z in largest])
 print('phase correction sign verified through j=20 for',len(shift),'signed modes')
 print('controls rejected for both signs: opposite alpha, omitted beta, misplaced phase')
if __name__=='__main__':main()
```

### three.py

```python
"""Order-only certificate for the unrestricted three-site peak law.
Python 3.10+. No LP solver, geometric enumeration or numerical rounding.
"""
from collections import Counter
from itertools import combinations
import json
assert __debug__
Q=list(combinations(range(9),4))
def implies(i,j):
 a,b,c,d=Q[i];A,B,C,D=Q[j]
 return A<=a and D<=d and b<=B and c<=C
F=[frozenset(j for j in range(126)if implies(i,j))for i in range(126)]
Z=[frozenset(j for j in range(126)if implies(j,i))for i in range(126)]
X=Q.index((0,6,7,8))

def canonical(v):
 # Squarefree monomial, deleting factors already implied by another.
 k=set(v)
 return tuple(sorted(i for i in k if Z[i].intersection(k)=={i}))

def partition(S):
 if not S:yield ();return
 a=min(S)
 for b in sorted(S-{a}):
  for p in partition(S-{a,b}):yield ((a,b),)+p

def factor(pair,M,j):
 a,b=pair
 # Number of smaller matched pairs, minus the number already assigned.
 q=Counter({():-j})
 for c,d in M:
  if a>c and b>d:q[()]+=1
  if a>c and b<d:q[(Q.index((c,a,b,d)),)]+=1
  if a<c and b>d:q[()]+=1;q[(Q.index((a,c,d,b)),)]-=1
 return q

def polynomial():
 p=Counter();groups=0
 for tri in combinations(range(9),3):
  for M in partition(set(range(9))-set(tri)):
   groups+=1;g={():1}
   for j,edge in enumerate(combinations(tri,2)):
    t=Counter()
    for k,v in factor(edge,M,j).items():
     for h,w in g.items():
      if v*w:t[canonical(k+h)]+=v*w
    g=t
   p.update(g)
 assert groups==1260
 p={k:v for k,v in p.items() if v}
 assert p[()]==1260 and sum(p.values())==1440
 assert all(not k or any(Q[i][-1]==8 for i in k)for k in p)
 print('groups',groups,'nonconstant reduced terms',len(p)-1)
 return p

def fix(p,i,b):
 q=Counter()
 for k,v in p.items():
  if b:q[tuple(j for j in k if j not in F[i])]+=v
  elif Z[i].isdisjoint(k):q[k]+=v
 return {k:v for k,v in q.items()if v}

def witness(p):
 # For each negative unit find a distinct unit of positive coefficient
 # implied by the negative monomial. The constants can cover any leftover.
 c=p.get((),0)
 if c<0:return False
 pos=[set(k)for k,v in p.items()if k and v>0 for _ in range(v)]
 neg=[set().union(*(F[i]for i in k))for k,v in p.items()if v<0 for _ in range(-v)]
 if c>=len(neg):return True
 graph=[[j for j,w in enumerate(pos)if w<=v]for v in neg]
 mate={}
 def place(i,seen):
  for j in graph[i]:
   if j not in seen:
    seen.add(j)
    if j not in mate or place(mate[j],seen):
     mate[j]=i
     return True
  return False
 for i in sorted(range(len(neg)),key=lambda i:len(graph[i])):
  place(i,set())
 assert len(mate)==len(set(mate.values()))
 assert all(pos[j]<=neg[i] for j,i in mate.items())
 return len(neg)-len(mate)<=c

def check(tree,p,one=frozenset(),zero=frozenset(),additive=False):
 if tree=="gap":
  assert additive and Q.index((0,2,3,6)) in one and Q.index((3,6,7,8)) in one and Q.index((0,2,7,8)) in zero
  return 1,0
 if tree is None:
  assert witness(p)
  return 1,0
 i,left,right=tree
 assert type(i)==int and 0<=i<126
 n,h=check(left,fix(p,i,False),one,zero|Z[i],additive)
 m,k=check(right,fix(p,i,True),one|F[i],zero,additive)
 return n+m,max(h,k)+1

def main():
 p=polynomial()
 p[()]-=1260;p[(X,)]-=6
 tree=json.loads('[119,[54,[124,[120,[55,null,[75,null,[102,null,[96,null,[92,null,null]]]]],[81,null,[76,null,null]]],[40,null,[76,null,[72,null,[30,null,[101,null,[63,[96,[27,null,null],[27,null,[125,[65,null,null],[93,[8,null,null],[31,null,[112,null,[62,null,[23,null,null]]]]]]]],[125,null,[96,null,[93,[112,null,[24,null,null]],[112,[24,null,null],[24,null,null]]]]]]]]]]]],[110,[50,[104,null,[121,null,[76,null,null]]],[34,null,null]],[109,[72,[50,[89,null,[102,null,null]],[44,null,null]],[124,[102,[50,null,null],null],[76,[102,null,null],null]]],[44,[102,[88,[84,null,[36,null,null]],[108,null,null]],[124,null,[76,null,null]]],null]]]],[124,[84,[108,[44,null,null],null],[34,[102,[88,[27,null,null],[118,null,null]],null],null]],[122,[76,[108,[44,[84,[27,null,null],[27,[41,null,null],[8,null,null]]],null],[23,[26,null,null],null]],[72,null,[93,null,[23,null,null]]]],null]]]')
 n,h=check(tree,p)
 print('PASS rank score >= 1260 + 6 X_0678 with',n,'leaves and depth',h)
 assert n==85
 # Omitting the split tree or raising the coefficient at this fixed tree fails.
 assert not witness(p)
 p[(X,)]-=1
 try:check(tree,p)
 except AssertionError:pass
 else:raise AssertionError('stronger tree control unexpectedly passed')
 print('PASS split-free and raised-margin controls rejected')
 tree=json.loads('[119,[54,[120,[55,null,[75,null,[102,null,[96,null,[92,null,[73,null,null]]]]]],[81,null,[72,[102,null,[40,null,[124,null,null]]],[76,null,[124,null,[30,null,[101,null,[63,[96,[27,null,[112,null,[65,null,null]]],[27,null,[125,[65,null,[15,null,null]],[93,[8,[65,null,null],null],[31,null,[112,null,[62,null,[23,null,[28,null,null]]]]]]]]],[125,null,[96,null,[93,[112,null,[24,null,null]],[112,[24,null,null],[24,[23,null,null],[59,null,"gap"]]]]]]]]]]]]]],[110,[50,[104,null,[121,null,[76,null,null]]],[34,null,null]],[109,[72,[50,[89,null,[102,null,null]],[44,null,null]],[124,[102,[50,null,null],null],[76,[102,[41,null,null],null],null]]],[44,[102,[88,[84,null,[36,null,null]],[108,null,null]],[124,null,[76,null,null]]],null]]]],[124,[84,[108,[44,null,null],null],[34,[102,[88,[27,null,null],[118,null,null]],null],null]],[122,[76,[108,[44,[84,[27,null,null],[27,[41,null,null],[8,null,null]]],null],[23,[26,null,null],null]],[72,null,[93,[28,null,null],[23,null,null]]]],null]]]')
 assert str(tree).count('gap')==1
 n,h=check(tree,p,additive=True)
 print('PASS additive score >= 1260 + 7 X_0678 with',n,'leaves and depth',h,'including one impossible leaf')
 try:check(tree,p)
 except AssertionError:print('PASS missing gap implication rejected')
 else:raise AssertionError('gap implication missing')
if __name__=='__main__':main()

"""Directly test all 9! assignments, with labelled positions and pair ordering."""
from itertools import combinations,permutations
from math import factorial
assert __debug__
x=(0,2,3,17,27,31,35,40,74)
assert len({a+b for a,b in combinations(x,2)})==36
assert x[0]+x[8]<x[6]+x[7]
n=sum(a+b>d+e and b+c>f+g and c+a>h+i for a,b,c,d,e,f,g,h,i in permutations(x))
assert n==1267*48 and factorial(9)==7560*48
print('PASS',x,n,'wins in',factorial(9),'labelled assignments','score',n//48)
```

### subdivide.cpp

```cpp
long long tight=0;
/* Independent exact replay by triangulation, no face lattice.
   Magnitudes increasing. All signed triple tests at each oriented centre. */
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
#include <map>
using namespace std;
using R=array<long long,7>;
using Simplex=array<R,7>;
using K=__uint128_t;

vector<array<int,4>> tests;
vector<array<int,7>> parts;
map<int,long long> histogram;
unsigned long long visits=0,terminals=0;
long long largest=1,depth=0;
int lowest=1121,highest=0;
int wins(long long a,long long b,long long c,long long d){
 int y=0;
 for(int h:{-1,1})for(int k:{-1,1}){
  auto s=abs(b+h*c+k*d);assert(s!=a);y+=s<a;
 }
 return y;
}
void leaf(const Simplex&A){
 ++terminals;
 R x{};
 for(auto&r:A)for(int i=0;i<7;++i)x[i]+=r[i];
 int val=0;
 for(auto [i,a,b,c,d,e,f]:parts)
  val+=wins(x[i],x[a],x[b],x[c])*wins(x[i],x[d],x[e],x[f]);
 int delta[7][7]={};

  for(auto [i,a,b,c,d,e,f]:parts){
   int w=wins(x[i],x[a],x[b],x[c])*wins(x[i],x[d],x[e],x[f])-(i==6?16:0);
   for(int l:{a,b,c})for(int r:{d,e,f}){
    delta[l][r]+=w;delta[r][l]+=w;
   }
  }

  int mass=0,negative=0,rows=0;
  for(auto& row:delta){
   int q=0;
   for(int y:row){q+=y;negative+=max(0,-y);}
   rows+=max(0,-q);mass+=q;
  }
  assert(mass==18*(val-160));
  assert(3*negative<=11*mass && rows<=2*mass);
  assert(val>=160 && val<=200);
  int maximal=0;
  for(auto [i,a,b,c,d,e,f]:parts)if(i==6)
   maximal+=wins(x[i],x[a],x[b],x[c])*wins(x[i],x[d],x[e],x[f]);
  assert(val-maximal<=14*(val-160));
  if(val>160 && val-maximal==14*(val-160)){
   assert(val-maximal>13*(val-160));
   assert(val==168 && maximal==56);
   ++tight;
  }
 if(val<lowest||val>highest){
  lowest=min(lowest,val);highest=max(highest,val);
  cout<<"extremum "<<val<<" on";
  for(auto z:x)cout<<" "<<z;
  cout<<endl;
 }
 histogram[val]++;
}
long long form(const R&r,unsigned k){
 auto [i,j,l,m]=tests[k/2];
 return r[m]-r[l]-r[j]+((k&1)?-r[i]:r[i]);
}
void refine(Simplex&A,K remain,int d){
 if((++visits%50000000)==0)cout<<"visited "<<visits<<" terminal "<<terminals<<" height "<<largest<<endl;
 depth=max(depth,(long long)d);
 int best=100,chosen=-1,u=-1,v=-1;
 for(K bits=remain;bits;bits&=bits-1){
  unsigned k=uint64_t(bits)?__builtin_ctzll(bits):64+__builtin_ctzll(bits>>64);
  int m=0,n=0,plus=-1,minus=-1;
  for(int i=0;i<7;++i){
   long long t=form(A[i],k);
   if(t>0){++m;plus=i;}
   if(t<0){++n;minus=i;}
  }
  assert(m+n);
  if(m*n==0){remain^=K(1)<<k;continue;}
  if(m*n<best){best=m*n;chosen=k;u=plus;v=minus;if(best==1)break;}
 }
 if(chosen==-1){leaf(A);return;}
 R U=A[u],V=A[v],edge{};
 auto a=form(U,chosen),b=-form(V,chosen);assert(a>0&&b>0);
 long long g=0;
 for(int i=0;i<7;i++){
  __int128 t=(__int128)a*V[i]+(__int128)b*U[i];
  assert(t>=0 && t<(__int128(1)<<56));
  edge[i]=(long long)t;g=gcd(g,edge[i]);
 }
 assert(g>0);
 for(auto &z:edge)z/=g;
 largest=max(largest,edge[6]);
 assert(form(edge,chosen)==0);
 A[u]=edge;refine(A,remain,d+1);A[u]=U;
 A[v]=edge;refine(A,remain,d+1);A[v]=V;
}
int main(){
 for(int q=0;q<128;q++)if(__builtin_popcount(q)==4){
  array<int,4> t{};int b=0;
  for(int i=0;i<7;i++)if((q>>i)&1)t[b++]=i;
  tests.push_back(t);
 }
 for(int i=0;i<7;i++)for(int q=0;q<128;q++)if(__builtin_popcount(q)==3&&!(q&(1<<i))){
  int s=q^(127^(1<<i));if(q>s)continue;
  array<int,7> p{};p[0]=i;
  int b=1;for(int t:{q,s})for(int j=0;j<7;j++)if((t>>j)&1)p[b++]=j;
  parts.push_back(p);
 }
 assert(parts.size()==70&&tests.size()==35);
 Simplex A{};
 for(int i=0;i<7;i++)for(int j=i;j<7;j++)A[i][j]=1;
 refine(A,(K(1)<<70)-1,0);
 assert(tight==3);
 assert(lowest==160&&highest==200&&terminals==3520823);
 cout<<"PASS range "<<lowest<<" "<<highest<<" total "<<terminals<<" depth "<<depth<<" max "<<largest<<endl;
 for(auto p:histogram)cout<<p.first<<" "<<p.second<<endl;
}
```
