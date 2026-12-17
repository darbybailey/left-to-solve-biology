# Reweighting the four-letter LCS profile cover

Darby Bailey with OpenAI Codex · December 2026

For independent uniform four-letter words, let gamma be the limit of the expected LCS length divided by word length. Aligned equal letters give the elementary lower endpoint 1/4. Only the upper endpoint is the subject of this certificate. The exact rational enclosure is in claim.json. A successful run must print an enclosure contained in that claim.

## Origin and changes

This is a derivative contribution to the [same problem](https://lefttosolve.com/biology/p/chvatal-sankoff-dna-alphabet). It adapts the Python graph code, signed prefix check and rational log check of [Smart-turtle #1083](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1083) at 4b1c308728eb28e1c3dd06e0575b9ddd58b3c592. That submission builds on [mrcoven94 #634](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/634), [#602](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/602), [#516](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/516) and [#412](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/412). I use the same symbol prices for both physical streams throughout, as required by the exchange issue in [#573](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/573).

My changes are a new split in four exchange orbits, use of these prices during state selection, and a shorter vector proposal. An exploratory left/right eigenvector search suggested the split. There is no reliance on its floating point estimates. A control run of #1083 gave row multiplier 999920100 and upper endpoint 0.672792857. Changing only the split and warm start yielded 0.6727715865 on the identical graph. Using the split already in state selection at 11.8 million states gave 0.6727702811 locally. Selection among equal keys may differ across builds. Acceptance depends on the exact inequalities for the graph constructed on that run.

## Reproduction settings

This candidate uses 11,800,000 states. It changes the weaker arm penalty contribution from one fifth to one third, uses six hint iterations, revisits choices after updates 1, 4 and 7, and proposes the final vector starting at iteration 28. The cap is an integer inequality on the actual vector, independent of the heuristic that suggested it. The hash prefilter rejects only potential alternate projections. Its bits are set by the same key hash used at lookup. Every admitted alternate is verified by full-key comparison and the fallbacks do not use that filter. The largest timing risk is the projection search.

The checker uses one process and one numerical thread. It requires Python 3.12 with NumPy 2.2.6. Run `python3 -I run.py` with the official package versions. The time limit and exact file checks are those of the biology repository. This is a proposed upper bound, subject to independent replay and human examination of the covering argument.

## Input mass and paths

Prefix both words with 00. The optimum increases by two, since a common initial symbol can always be used in an optimum. At a prefix pair, read the exact dynamic programming table backwards. Prefer a single deletion that preserves its score. If there is no such deletion, a match at the two last letters is forced and the score drops by one. Stop at lengths (2,2). The two padding positions are always available because a prefix of length two has score two against any padded opposite prefix, so deleting into the padding would lose a point.

When both single deletions work, use the equality pattern of the latest two symbols on the proposed deletion arm followed by the latest two on the other, newest first. Rename symbols by order of first appearance. Use probabilities 999/1000, 1/1000, 580/1000 and 999/1000 at 0001, 0010, 0012 and 0112 respectively. Give the exchanged patterns the complements, all others 1/2. The program checks all letters and common permutations. This is a probability distribution on actual histories for each input regardless of slot exchanges in storage.

In forward order trim all singles after the last forced match. A retained history has exactly the original unpadded LCS number of matches. The trimmed portion, for fixed completed words and retained history, had total probability at most one. Indeed the initial backward walks down to their first forced match or the anchor are disjoint alternatives. This also covers the empty retained history.

## Why projection covers every retained history

At exact score k, each arm lists selected positions in decreasing order including the latest two. Its successive stored drops d_j give levels S_0=k and S_(j+1)=S_j−d_j. The latter level is a lower bound for the score just before stored position j against the current opposite prefix. Initially the drops are 11 on both arms. The comparison for appending letter c to the opposite word starts at T_a=S_a for a stored positions and works downward by

    T_j = max(S_j, T_(j+1), S_(j+1)+[letter_j=c]).

These alternatives ignore c, ignore intervening positions, or match c. Consecutive new differences are bits. This gives valid lower bounds at all selected cuts. The code tests the equivalent bit calculation on the entire local table. A predicted gain at the corner precludes a score-preserving single. For a forced match both trial singles must predict no gain. Cross the appropriate arms, then insert the new position with a zero drop on a single or a unit drop on each arm for a match. For an admissible single the latest crossed drop being zero proves the other deletion also works. Only these proved ties receive the split price. The remaining singles pay one, an upper bound on any actual probability.

After a single, the initial zero-drop letters of each arm could be removed individually with their more recent suffix while keeping score k. If together they contain every letter then no later match can be forced. In fact at the next forced match its symbol already appears in one of these free suffixes, so appending the other matching letter alone gives at least k+1, a contradiction. Further intervening singles cannot invalidate the older lower bounds. This justifies excluding such singles from retained paths.

Dropping older positions or suppressing an internal position with merged adjacent drops at most one retains the lower bounds at surviving positions. The newest two positions are protected. Thus the primary projection, shorter fallbacks, ordered alternate choices and subsequent compositions remain valid. A missing candidate in a search screen can only affect the choice of available projection. Every retained transition has a destination. Canonicalization applies a common permutation to the labels and may exchange arms. Each of the twelve letter/operation slots is counted separately. Choose one valid projection witness for each slot. Starting at the padded anchor the successive choices then recover the physical prefixes and operations from a path. No extra orbit or stabilizer factor is necessary.

## Exact acceptance and the limiting mean

Let D=10^9 and T=339841/100000. In newest-first order the three-symbol patterns 000,001,010,011,012 have respective prices b=(18937073,16731275,16809111,16731275,15922344)/10^8. A single costs b times the deletion charge. A match costs T times both b values. All prices are rounded upwards at scale D and cross-checked against fractions. Candidate vectors may be found heuristically. The final acceptance recomputes every scaled row sum s_i exactly with multiplicity. The sentinel has zero entry, all actual entries are positive integers at most 2^31, and twelve times the largest scaled price times the cap fits in signed 64 bits. The checker requires positive slack at R=max_i(1+floor(s_i/v_i)).

Set h=D/R, c=hb and A=T/h. Actual prices with c and A multiply every original price by h, so the resulting matrix B satisfies Bv<v. For any fixed length the sum of path weights from the anchor is bounded by the ratio of the initial potential to its minimum. There are at most 2n+1 possible retained lengths. Summing over arbitrary unconsumed suffixes of length j costs at most (4 max c)^j≤1. Consequently the expectation of A^L times the product of 4c over the two full strings is O(n+1), where L denotes the unpadded LCS length. The uniform label probabilities cancel the factors of four.

Jensen's inequality applied to the logarithm and division by n give

    gamma ≤ sum_r f_r log(1/(4 c_r)) / (8 log A),     f=(1,3,3,3,6).

Each ordinary triple has probabilities f/16 and there are two streams. Padding affects only boundedly many terms. The checker verifies A>1 and 0<c_r≤1/4. For the logarithm it reduces the arguments into [1,2], uses the positive odd-power series in (x−1)/(x+1), and bounds the remainder by a geometric tail. All final comparisons and strict upward grid rounding are rational. No sampling, numeric logarithm, external data or online service enters the checker.
