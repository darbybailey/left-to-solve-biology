# An area-24 certificate for the square-lattice growth constant

The enclosed upper endpoint is **4.480893837**. The lower endpoint 4.00253 is the published result of [Barequet, Rote and Shalah](https://geometry.stanford.edu/lgl_2024/papers/brs-lg4-15/brs-lg4-15.pdf). This submission improves only the upper endpoint. Run `python3 -I run.py` with the standard library. The proof uses integers and rational numbers throughout.

## Provenance and change

The 17 diagram inequalities are those of [Vuong Bui, section 4, Lemma 4 and Theorem 2](https://arxiv.org/html/2511.00461v2#S4). I used the finite-prefix tail idea from woud420 (desk #1366), the row transfer and packed pattern counts from TheBeems ([#206](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/206), desk #1707) and compared against mnewlin's [#238](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/238), which reports 4.485838743. The earlier finite-lattice literature includes [Jensen](https://arxiv.org/abs/cond-mat/0007239). This implementation replaces the history of horizontal cuts by two side flags and a credit computed from the current frontier. It batches equal-cost transitions and applies all pattern tests once at each destination after summing the incoming counts. These changes enable a longer exact prefix. No estimated coefficients or missing-image corrections are used.

## Counting with two side flags

Fix a bounding rectangle of width w and height H with w ≤ H. Every row is nonempty, and a connected spanning set has at least w+H−1 cells by the cuts its spanning tree must cross. Narrow rectangles suffice. For nonsquare boxes we add occurrences of transposed patterns for the other orientation. In a square we use the original patterns once. Translation is the only equivalence in the result.

After h rows, let V be the current number of cells. Retain a partition of the latest occupied row into masks of connected components in the partial drawing. Each component must have a representative in the next row by an edge if the drawing continues. For each admissible new mask, start with its horizontal runs and merge all runs touched by each old component. Two Boolean flags record whether any cell has touched the left and right walls. The final test requires both flags and one component. These are exactly the full-span connected drawings. Partial drawings with identical data have the same possible continuations.

A cut between adjacent columns receives one credit if a single frontier component has live cells on both sides of it. Also credit all cuts strictly to the left of the live columns if the left wall has already been visited, and symmetrically on the right. The latter convention includes the cut just before the leftmost live column, and its counterpart on the right. Count the union once and call the count C. In the code the union of component spans is a bitwise OR. The two exterior intervals are disjoint from these spans.

Use degree D = V − h − C. A newly credited cut must be crossed by a horizontal edge of the incoming row. Indeed, take an uncredited cut without such a new edge. Every old component lies on just one side at its frontier. Thus all new groups are confined to one side each. If the cut becomes exterior, say all new cells lie on the right, every old component must have had its live cells on the right, since each must survive. The left wall cannot have been reached for the first time by that row. If the flag was set earlier the cut was already exterior and credited. The converse orientation is identical.

Consequently a row of r cells in k runs adds at most r−k credits, increasing D by at least k−1. Initially D equals the run count minus one. At completion C = w−1, so the area is D+w+H−1. We discard degrees above 24−w−max(w,h)+1. The graph construction processes reachable states by increasing D, including zero-cost transitions at the same D, retaining every edge affordable from the least arrival degree. The actual counting sweep enforces each history's own budget. Every history has V ≤ 24.

## Motif counts and exact arithmetic

The stencil alphabet uses # for occupied, - for absent and . for free. The remaining five patterns follow from the disjoint splits G=E+Q, F=G+P, H=D+S, T=V+X and R=W+Y. The label V here denotes a motif. Each occurrence is anchored, including those next to a wall. We scan every possible horizontal placement of required cells and clip empty-cell tests at the walls. Three empty rows at each end supply vertical padding. Each pattern has at least one required cell, so there are no entirely exterior occurrences. At each row the first lane starts a new occurrence if its test holds, the intermediate lanes advance matching prefixes by one row, and the last lane accumulates completed occurrences. These operations are linear on the counts, so incoming weights can be added before testing the destination mask.

The first sweep has one counter per degree. For a fixed state, height and degree, V is fixed, hence the binomial coefficient for subsets of the largest rectangle of size min(24, floor(rectangle area/2)) bounds that count. The single-component full-width final sums at a given height and degree have the same V. The sweep measures the maximum over both kinds of counts. In the weighted sweep, a fixed pattern placement has at most H+6 possible starts per history. This factor times the measured maximum fits in each field. Nonnegative partial sums cannot carry into adjacent fields. We also compare the ordinary counts between sweeps. At area 24 the computation gets 5,239,988,770,268 fixed animals and 29,794,283,976,374 occurrences of F. Tables through area 22 agree with the earlier transfer. The ordinary counts are a cross-check, not inputs.

## Rational certificate

Write S for the true series vector, B for its exact degree-24 truncation and P for Bui's nonnegative polynomial vector, so S ≤ P(z,S) coefficientwise. With T the tail, T ≤ [>24]P(z,B+T). At z = 1/4.480893837 the program checks in every coordinate

    0 ≤ P(z,v) − ([≤24]P(z,B))(z) ≤ v − B(z).

For the truncated polynomial calculation the radix exceeds every component of P(1,B(1)), hence every coefficient, so the digits are exact. All evaluations at z use fractions. The supplied numerators give v with denominator 10^15. No numerical root-finding assumption enters verification.

Iterate the high-degree polynomial map on formal tails starting at zero. Each iterate evaluates to at most v−B(z) by monotonicity. At each degree, the terms with a positive shift or at least two series depend only on lower degrees because the constant terms of the series vanish. The five same-degree linear dependencies are acyclic. Thus every true tail coefficient is dominated after finitely many iterations, by induction on degree and dependency order. Every finite partial sum is bounded, giving convergence. Every animal has an F occurrence, for example at its lowest row. Therefore the root growth constant is at most 1/z.
