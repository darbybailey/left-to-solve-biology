# Four-letter windows on a projected longest-common-subsequence cover

Darby Bailey with OpenAI Codex · 17 December 2026

For two independent uniform four-letter words of length $n$, write $L_n$ for the length of their longest common subsequence. The claim concerns the upper endpoint of a rational interval for $\gamma_4=\lim_n \mathbb E L_n/n$. The lower endpoint $1/4$ follows by matching letters equal at corresponding positions. The exact value of $\gamma_4$ remains open.

## Prior work and contribution

This adapts [Bailey, desk candidate 13115](https://github.com/darbybailey/left-to-solve-biology/tree/d656b81fa0dbbaf017634ec2e35bd1a447694f25/evidence/chvatal-sankoff-dna-alphabet/darbybailey-1). Its profile construction builds on [Smart-turtle 1083](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1083) at 4b1c308728eb28e1c3dd06e0575b9ddd58b3c592 and [mrcoven94 634](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/634), [602](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/602), [516](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/516) and [412](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/412). The input prices are identical on the two physical arms, in view of the exchange issue in [573](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/573).

The new step is to carry the actual third symbol on each arm through each relabeling and arm exchange in the cover. This permits 15 four-letter equality classes of symbol prices and 187 six-letter patterns of tie probabilities. Merely looking at the third stored position would be incorrect, because projections can skip internal positions. The new information stays separate from the selection of positions used to bound scores. Keeping all three positions in every score profile was less effective in a pilot calculation.

The code is standalone. Use Python 3.12 with NumPy 2.2.6 and assertions enabled. Run `python3 -I run.py`. All instances and all matrices are generated locally. No saved potentials or external files are needed. Exploratory spectral gradients suggested prices. The assertion depends only on the generated cover and exact integer and rational tests.

## Input histories

Prepend 00 to both words. Their optimum grows by two, since a common initial symbol can be used in an optimum. Read the exact prefix score table backwards. Prefer a single deletion preserving the score. If neither single deletion works, a match of the final letters is forced and the score drops by one. Stop at lengths $(2,2)$. Once one length is two the score is exactly two, so a deletion into the padding cannot preserve it.

A tie means both single deletions work. At the current corner take the three latest letters on the proposed deletion arm, newest first, followed by the three latest on the other arm in the same order. For pricing and ties alone pad each missing third position by a zero behind the two fixed zeros. Rename symbols in order of first occurrence beginning at zero, preserving equality. For example, $(2,0,2,3,0,1)$ becomes $(0,1,0,2,1,3)$. The 187 patterns with at most four distinct symbols are ordered lexicographically. Choose the proposed arm with the corresponding entry of Q6 divided by 1000. The code verifies all 4096 ordered assignments, checking that the probabilities are positive and sum to one under arm exchange. Each input thus has a distribution of total weight one on actual histories.

Read a history forwards and trim the terminal singles after its last forced match. Its retained part has exactly $L_n$ matches. For fixed input and retained history the probabilities of the possible trimmed parts sum to at most one, since they are disjoint backward prefixes ending at the first forced match or the anchor. The remaining conditional probabilities are determined by the retained part and input. This also covers a history with no retained step.

## Score profiles

At score $k$, an arm stores selected positions in descending order, always including the latest two. Its successive drop bits $d_j$ define $S_0=k$ and $S_{j+1}=S_j-d_j$. The level $S_{j+1}$ is a lower bound on the score just before selected position $j$ against the opposite prefix. Both initial masks are 11. To test appending a symbol $c$ to the opposite arm with $m$ selected positions on this arm, set $T_m=S_m$ and work down to $j=0$ using

$$
T_j=\max(S_j,T_{j+1},S_{j+1}+[x_j=c]).
$$

The three lower bounds ignore the new symbol, skip to an earlier cut, or use a match to the selected symbol $x_j$. Successive new differences are again bits. The program checks its table against a signed-score implementation on every input to the crossing operation.

If $T_0>k$, the proposed single could not preserve the score. A forced match also requires both trial singles to preserve the score at the preceding corner, so both tests must show no gain. Cross the appropriate arms and insert the new position with zero drop for a single or unit drop on both arms for a match. For a single, if the latest crossed drop is zero then deleting the opposite last symbol also preserves $k$, proving a tie. Charge the stated probability only for a proved tie. Charge one on other singles, an upper bound on the actual probability.

After a single, a position in an initial string of zero drops and all positions following it could be removed without decreasing the score. If these two free suffixes together contain every symbol, no forced match can follow. Its symbol would already occur in such a suffix, allowing the opposite trial single by itself to raise the score. Intervening singles cannot invalidate the old lower bound. Thus such a single can be omitted from the retained paths.

Tail truncation and suppressing an internal position whose adjacent drops sum to at most one preserve the lower bounds at the remaining cuts. The newest two positions are protected. The primary projection, fallbacks, alternate choices and compositions in the code use these operations. Hash filters can skip proposed alternatives. Every returned alternative still undergoes full key comparison. No quality assumption on the selected projections is used.

## Transporting the actual third symbols

A vertex is stored after a common permutation of the alphabet and possibly an exchange of arms. Each canonicalization now supplies a witness consisting of one of the 24 permutations and an exchange bit. A reversed query begins with an exchange. Witnesses compose along every fallback and alternate projection, including the final composition of three projection choices. The two witnesses of a key tie can be resolved deterministically.

Store a pair $(z,w)$ of third symbols in the same coordinates as the vertex. Use zero for each missing symbol at the padded anchor, as if a third fixed padding zero had been placed behind the others for pricing alone. If the latest two symbols are $(x_0,x_1)$ and $(y_0,y_1)$ before an operation, the new third symbols before canonicalization are

* $(x_1,w)$ for a first-arm single,
* $(z,y_1)$ for a second-arm single,
* $(x_1,y_1)$ for a match.

Apply the full witness to that pair. In particular a projected-out third position does not lose its label. The symbol price on the first arm uses the equality type of $(c,x_0,x_1,z)$ before the update, and analogously for the second arm. The proved tie on a first-arm single of $c$ uses the pattern of $(c,x_0,x_1,y_0,y_1,w)$. For the second arm it uses $(c,y_0,y_1,x_0,x_1,z)$. These are exactly the triples at the later corner where the backward deletion is chosen.

The reachability loop records a 16-bit set of attainable pairs at each vertex. Each operation resets at least one coordinate. The set of its images therefore depends only on the relevant one-coordinate marginal set, or only on nonemptiness for a match. Propagation can stop when both marginal sets at every vertex have been processed without any further change. At termination the joint sets are closed under all live transitions. The expanded matrix indexes these pairs by rank within each mask and checks every destination membership. The sentinel has no pair and potential zero.

Every retained history has a path from the anchor. All twelve operation and symbol slots are counted separately. Given such a path and the fixed witnesses one recovers the physical operations and consumed prefixes by tracking the current permutation and exchange from the anchor. No stabilizer factor is needed.

## Exact row bound and limiting mean

The 15 integers in `NEW` give prices $b_r$ in units of $10^{-8}$ in lexicographic order of the four-symbol equality patterns. The old triple prices in `base` and the four-letter split probabilities in `split_prob` are used only to choose the cover and its projections. Put $T=339841/100000$ and $D=10^9$. A single costs $b_r$ times its deletion charge. A match costs $T b_r b_s$. The code checks all integer prices against the ceilings of $D$ times the corresponding exact fractions.

For a proposed positive integer potential $v$, let $S_i$ be the sum over live outgoing slots of the rounded integer price times the target potential. The direct check bounds the 12-term products in signed 64-bit arithmetic and computes

$$
R=\max_i(1+\lfloor S_i/v_i\rfloor).
$$

Thus $S_i<Rv_i$. Put $h=D/R$, $c_r=h b_r$ and $A=T/h$. Replacing $b,T$ by $c,A$ multiplies each unrounded edge cost by $h$, so the new nonnegative matrix $B$ satisfies $Bv<v$. The checker also verifies $A>1$ and $0<4c_r\le1$.

At each length the total path weight from the anchor is bounded by its potential divided by the minimum positive potential. There are at most $2n+1$ retained lengths. For each missing suffix letter the sum over its possible values costs at most $4\max c_r\le1$. The cover and the upper charges on the histories therefore give

$$
\mathbb E\!\left[A^{L_n}\prod_{\text{both words, unpadded positions}}(4c_r)\right]=O(n+1).
$$

Indeed the factors of four cancel the probabilities of the uniform input letters. For an ordinary four-letter window let $f_r$ count its assignments out of 256 giving pattern $r$. Padding affects only a bounded number of windows. Jensen's inequality for the logarithm, division by $n$ and passage to the limit give

$$
\gamma_4\le \frac{\sum_r f_r\log(1/(4c_r))}{128\log A}.
$$

Overlapping windows need no independence assumption. The code reduces each logarithm to arguments in $[1,2]$ and uses the positive odd-power series in $(x-1)/(x+1)$ with a geometric remainder bound. Final comparisons and upward rounding use rational arithmetic. A completed computation certifies an upper bound only. Independent nonauthor examination of both the cover and the replay is requested.

## Local replay and controls

The initial cover has 10,100,000 vertices. To stay within the memory budget the code first moves active rows to the left in increasing order, then expands them to the right in decreasing order. Every active row has at least one lifted copy. Each batch reads all the selected sources of a column before overwriting that column. The original matrix is retained and any overflow is written to separate blocks. Each packed slot uses a 24-bit target and an 8-bit price index. A uniform potential of 300,000,000 on the lifted vertices starts the final search. Only the exact row check determines acceptance.

One local calculation gave 13,088,530 lifted vertices, 105,994,019 live slots, $R=998785685$ and an upward-rounded bound of 6726248957/10000000000. An independent local scalar implementation examined the saved base graph, reachability masks, projection witnesses and integer potential. It recomputed live and omitted slots and the physical prices, including 14,508,241 arm exchanges and 31,985,398 proved ties. Its minimum slack $Rv_i-S_i$ was 13,892,958. Lowering $R$ by one failed 1 row. Substituting the third stored symbol, or zero when absent, only in the symbol prices while keeping the tie split fixed changed 21,943,664 weights and failed 2,994,786 rows with the original potential and cap. These controls are separate from the submitted program and do not constitute external sign-off. Other builds may choose different projections and may have different runtimes.
