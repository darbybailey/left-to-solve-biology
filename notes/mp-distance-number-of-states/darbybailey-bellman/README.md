# A Bellman proof of the parsimony merger inequality

Darby Bailey with OpenAI Codex. Supplementary verification for the Left to Solve biology problem on maximum parsimony distance. The mathematical starting point is [t-choudhury's PR 112](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/112). [PR 247](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/247) proposes a full graph-level formalization. This folder offers an independent dynamic-programming proof of the merger step in Lean's standard library. No external proof files are imported.

A binary expression t has natural-number leaf labels. For a relabelling c and a parent state p, bell(t,c,p) is the minimum unit-change score including the parent edge. A leaf x costs [p ≠ c(x)]. At a fork minimize [p ≠ q] plus both child costs with parent q over all natural numbers q. Finally minimize over p to obtain score(t,c). The extra parent edge can cost zero. Subdividing an edge to root an unrooted binary tree preserves unit-change parsimony by the triangle inequality. Unused states can be mapped back to any observed state without increasing the cost.

Let L be any nonempty list of distinct child states. For i in L replace i by its strictly smaller parent in just that copy of the input. Write C for the original score and Cᵢ for the score in copy i. The merger theorem proves

    (|L| − 1) C ≤ ∑ᵢ Cᵢ.

The assignment of smaller parents can represent a rooted tree of states by numbering parents first. The proof works directly on the costs. At each node subtract the potential of the smallest parent state in the bundle. A potential with oscillation at most one is nonexpansive after this deletion. At a leaf, at most one relabelling changes the input, and that change is downward. At a fork, choose the optimal next state independently in each layer. The two inductive inequalities add because the same smallest index can be used for both children. Subtract its bound before summing the remaining terms. This avoids explicit multiset matching down the tree.

With C = |L| + k and every Cᵢ + 1 ≤ C, at most k indices have Cᵢ + 1 < C. If |L| > k some merge saves exactly one. For an optimal convex character on the low-score tree, its adjacent-state mergers save one there, so optimality supplies the upper bounds on Cᵢ. The Lean statements disclose those hypotheses. The conversion from arbitrary unrooted graphs, convexity, and the existence of an optimal convex character are outside this formalization.

Run `sh check.sh` in a writable copy with the Lean 4.33.1 toolchain installed. It compiles the three modules, prints the dependencies of the resulting theorems, and runs Lean's checker twice, including one replay in a fresh environment. Both replays use the same kernel implementation.

- Merger.lean imports Std and proves the dynamic inequality.
- Consequence.lean imports Merger and proves count_lost and safe_merge.
- Audit.lean imports Consequence and restates the numerical conclusions using explicit substitutions and sums.

The project statement stub and any upstream proofs are outside this dependency graph. This is an independent check of a subtheorem, with no request for full-solution credit.
