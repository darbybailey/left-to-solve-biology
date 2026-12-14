# Strict local maxima in symmetric games with 18, 22 and 23 strategies

For the [finite-dimensional target](https://lefttosolve.com/biology/p/max-number-of-ess), three symmetric integer matrices give the following lower bounds.

| Strategies | Catalog | Earlier candidate | This construction | Support size |
|---:|---:|---:|---:|---:|
|18|1,164|1,273 in #4040|**1,278**|8|
|22|6,300|6,678 in #4040|**6,680**|9|
|23|9,060|9,500 in #2593|**9,506**|9|

The reported interval $[1278,48620]$ encloses $U_{18}$. All three optima remain open. We claim no improvement to the asymptotic growth rate.

## Construction and attribution

The starting matrices and support lists are from [lucasfreund2-cmd's candidate #4040](https://github.com/lucasfreund2-cmd/left-to-solve-biology/tree/79750192d0b42cda00bbdc49b7673ad8fdc80543/evidence/max-number-of-ess/lucasfreund2-cmd-1). That work builds on [woud420's candidate #2593](https://github.com/woud420/left-to-solve-biology/tree/fe3f8197256bacc59f941f8ff1c026d3ae68a758/evidence/max-number-of-ess/woud420-5). The grid ideas go back to [PR 53](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/53). Indices start at zero.

**18 strategies.** We retained 1,259 of the earlier 1,273 supports. We removed 14 and inserted 19. Each move fixes a seven-element set H and replaces the existing supports containing H with all other eight-element extensions of H. In order, the three moves were

| H | Removed | Added |
|---|---:|---:|
|1, 2, 3, 7, 9, 14, 15|5|6|
|1, 2, 4, 6, 9, 14, 15|5|6|
|2, 4, 5, 7, 10, 12, 16|4|7|

**22 strategies.** A further move fixes the eight-element set $\{0,1,5,8,11,13,16,18\}$, removes all six old extensions and inserts the eight complementary extensions. This retains 6,672 of the earlier 6,678 supports. The new matrix certifies the resulting 6,680 together.

**Discovery for 18 and 22.** We used the simplex-section method of #2593 and #4040. For discovery only, factor the numerical seed into a reward Q and a penalty on $G^T x$, with seven columns in G at 18 and eight columns at 22. A small singular value of the rows indexed by H suggests a nearby change of supports. We tried perturbations in the corresponding singular directions and refitted G and Q by minimizing squared violations of positive masses and strict inactive gaps on the proposed supports. Rounding a multiple of $Q-TGG^T$ gave the new integer matrices. All entries and supports are supplied directly. The numerical fit provides no premise for verification.

**23 strategies.** Among the 6,680 listed supports of the new 22-strategy game, the largest incidence of a strategy is 2,826, attained at indices 5, 8, 11, 14 and 21. Following the copy construction of [green87945's PR 272](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/272), append a copy of strategy 5 as strategy 22. Retain its diagonal payoff and reduce the two cross entries between original and copy by one. Keep the 6,680 supports and also replace 5 by 22 in each of the 2,826 that contain 5.

The active face for any such choice is unchanged up to relabeling. When one version is active, the other earns strictly less by the mass of the active version. When neither is active, both inherit the original strict gap. The program checks the resulting 9,506 supports individually against the full new matrix.

## Exact replay

Run `python3 -I run.py`. All quantities are integers and all divisions must be exact. Each input stores the upper triangle including the diagonal. A mask has bit i set for an active index i. For each seed, permute the five successive three-bit blocks in the low 15 bits and keep higher bits fixed. Form the union, remove the listed deletions and insert the listed additions. This compresses the support list without assuming any symmetry of the payoff matrix.

For each distinct support S put $b=\max S$ and let E have columns $e_i-e_b$ for $i\in S$ other than b. With $x=e_b+Ey$, stationary coordinates satisfy

$$Hy=E^TAe_b,\qquad H=-E^TAE.$$

Fraction-free elimination on the augmented system checks all leading principal minors of H. By the Bareiss determinant identity each successive pivot equals the corresponding leading minor. Positivity proves strict negative curvature of the payoff on the face and uniqueness of its stationary point. Back substitution recovers $z=\det(H)x$. We check unit sum after scaling, positive masses on S and all original payoffs against z. Active payoffs agree and every inactive payoff is strictly lower.

For sufficiently small mass t moved off the face, write the perturbed point as $(1-t)p+tq$ with p on the face near x and q supported off S. The derivative at zero equals $2(q^TAp-p^TAp)$, uniformly negative by the strict gaps and continuity. The quadratic remainder is uniformly bounded by a constant times $t^2$. Thus the perturbed payoff is strictly lower than the payoff at p, itself at most that at x. This proves strict local maximality on the simplex.

For the upper endpoint, a strict local maximum forces strict negative curvature in every nonzero tangent direction to its supporting face. Otherwise the payoff would be flat or have positive second derivative along a line through that relative interior point. Strict concavity on the face rules out any other local maximum with support contained in it. Hence the supports form an antichain, giving $U_{18}\le\binom{18}{9}=48620$ by Sperner's theorem.
