# An exact lower-tail phase for longest common subsequences

Darby Bailey (@darbybailey) with OpenAI Codex · 17 December 2026

Supplement to *Small scores and complementary biases in longest common subsequences*. Local mathematical argument for independent review. No priority or external verification is claimed.

## 1. Statement

Take two independent uniform words of length $n$ on $q\ge2$ symbols. Write $L_n$ for their longest common subsequence length. Use natural logarithms, put $u=\lfloor q/2\rfloor$, $v=q-u$, and define

$$
 B(z)=\frac{(u+vz)(v+uz)}{q^2},\qquad
 \Phi(z)=\lim_{n\to\infty}(\mathbb E z^{L_n})^{1/n}.
$$

**Theorem.** There is a constant $z_q>0$ such that $\Phi(z)=B(z)$ for all $0<z<z_q$.

This sharpens the exponentially small error bound of the companion manuscript to exact equality on a possibly smaller interval. Here we use [Gács, *Compatible sequences and a slow Winkler percolation*, Theorem 1.2](https://cs-web.bu.edu/faculty/gacs/papers/chat.pdf) ([publication record](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/compatible-sequences-and-a-slow-winkler-percolation/31E2D8B6B694E59104B3D566B5FDD8C8)). The proof below is independent of the finite enumerations. We weight small scores, whereas [Hauser, Martínez and Matzinger (2006)](https://doi.org/10.1239/aap/1158685004) use large deviations to obtain upper bounds on the limiting mean. The threshold is existential and this result gives no improvement to the [uniform four-letter limiting mean](https://lefttosolve.com/biology/p/chvatal-sankoff-dna-alphabet), which concerns behavior near $z=1$.

The proof has three steps. An entropy maximizer can be taken to have independent streams with ergodic marginals. Its single-letter laws concentrate on complementary alphabets. A matching construction charges the entropy of exceptional conditional laws against a positive contribution to the attainable score.

## 2. Entropy maximization and independence

Set $z=e^{-t}$ with $t>0$. Write $Z_n=\sum_{x,y}\exp(-tL_n(x,y))$ over all pairs of length $n$. Concatenation gives $Z_{n+m}\le Z_n Z_m$, hence

$$
 P(t)=\lim_n n^{-1}\log Z_n=2\log q+\log\Phi(e^{-t}).
$$

Fix a split into complementary pure alphabets of sizes $a,b$. A symbol outside a stream's pure alphabet is a defect. Every match uses exactly one defect, so the total number of defects bounds $L_n$ from above. Summing the corresponding weights gives

$$
 P(t)\ge \log(a+b e^{-t})+\log(b+a e^{-t}). \tag{1}
$$

For a stationary law $\mu$ of a pair of two-sided finite-alphabet streams, let $h(\mu)$ be its entropy rate and $\ell(\mu)=\lim_n n^{-1}\mathbb E_\mu L_n$. The entropy rate is the infimum of normalized block entropies, and $\ell$ the supremum of normalized expected scores by superadditivity. We use

$$
 P(t)=\max_\mu \{h(\mu)-t\ell(\mu)\}. \tag{2}
$$

The finite entropy inequality gives the lower bound on $P(t)$ for each $\mu$. For the reverse inequality take the finite law with probabilities $e^{-tL_n}/Z_n$. Its entropy $H_n$ satisfies $\log Z_n=H_n-t\mathbb E L_n$. Repeat each sampled pair periodically in both directions and choose a uniform cyclic origin. Along a subsequence these stationary laws $\mu_n$ converge on all cylinder sets to a stationary law $\mu$. Fix $m\le n$. The sum of entropies of the $n$ cyclic windows of length $m$ is at least $m H_n$, by the entropy chain rule in original coordinate order, conditioning within a window only on earlier positions of that window. Concavity then gives $H_n/n\le H_m(\mu_n)/m$. The sum of scores of nonwrapping windows is at most $m L_n$ by grouping their starting positions modulo $m$, and wrapping windows add at most $m^2$. Thus

$$
 n^{-1}\log Z_n\le m^{-1}\big(H_m(\mu_n)-t\mathbb E_{\mu_n} L_m\big)+tm/n.
$$

First take the subsequential limit, then $m\to\infty$, proving (2).

The objective is upper semicontinuous and affine on stationary measures. For affinity, the block entropy of a two-law mixture differs from the mixture of block entropies by at most the entropy of the mixing bit. The expected score is linear before passage to the limit. We may choose an ergodic maximizer. Indeed the maximizers form a nonempty compact face. Maximize the probabilities of the countably many cylinder events successively inside nested compact faces. The intersection is a singleton and is extreme. A nontrivial invariant event would split it into distinct stationary laws.

Write $\alpha,\beta$ for its marginal process laws, which are ergodic. Shifting just the first stream by a fixed $j\ge0$ changes an $n$-block score by at most $j$, since the two first-word windows share all but at most $j$ positions. Thus each such shifted joining and every finite average of them has the same $\ell$. Their Cesàro averages over $0\le j<N$ converge on cylinders to $\alpha\otimes\beta$, by the ergodic theorem applied to indicators on the first stream. Since $\ell$ is lower semicontinuous, this product has no larger $\ell$. Its entropy rate is the sum of the marginal rates, at least the original joint rate. Hence **the product of the ergodic marginals also maximizes (2)**. We use that product law from now on. The two streams are independent, with arbitrary stationary dependence within each.

## 3. A supply of disjoint matches

We first state precisely the random matching tool. Each of two independent iid tapes has three kinds of tickets. A request has probability $\rho$. For each symbol of the tape's own pure alphabet there is a supply ticket of probability $\lambda=1/(4q)$. The remaining probability gives a blank. The pure alphabets can have different sizes. A service interval is a contiguous portion of the tape containing no requests and at least one supply ticket of each required pure symbol.

**Lemma.** For a sufficiently small fixed $\rho>0$ depending only on $q$, on the first $n$ tickets of one tape and $\lfloor\theta n\rfloor$ of the other, $1/2\le\theta\le1$, one can pair all but $o(n)$ requests in expectation with disjoint service intervals of the opposite tape. The pairs are in increasing order on both sides. A request can therefore choose any one pure label in its partner interval. The schedule uses only the tickets and independent extra randomness.

**Proof.** First consider two independent iid Bernoulli mark sequences, with the same sufficiently small parameter. A compatible alignment pairs every 1 to a 0 in the opposite sequence in increasing order, permitting unmatched zeros. Gács's theorem gives probability $\kappa>0$ of infinite compatibility. On this event, for every $N$, some compatible prefix pair has combined length $N$. Follow the schedule of deleting zeros and pairing opposite bits. If the next pair would overshoot by one, take just its zero as a deletion. One deterministic pair of lengths $i,N-i$ therefore has compatibility probability at least $\kappa/(N+1)$. Concatenating an independent successful pair at interchanged lengths gives probability at least $\kappa^2/(N+1)^2$ at equal lengths $N,N$.

The minimum number of uncovered ones equals the total number of ones minus the LCS after complementing the second sequence. Changing one bit changes this difference by at most two. By the [bounded differences inequality](https://doi.org/10.1017/CBO9781107359949.008), if its expectation is $m_N$, its probability of vanishing is at most $\exp(-m_N^2/(4N))$. Thus $m_N=O(\sqrt{N\log(N+1)})$.

Now put $M=4q/\lambda$. Split each ticket tape into iid packets with mean lengths $M$ and $\theta M$ respectively. A short rule stops at the first request or as soon as one of every supply label has appeared. Its expected duration is at most $q/\lambda$, by waiting for the labels in a prescribed order. A long rule stops at the first request and has mean $1/\rho$. For $\rho M<1$ a fresh independent mixture of these rules at the start of each packet realizes the desired mean. Each packet has finite second moment. A packet containing a request is marked 1 and contains exactly one such request. A packet without a request is marked 0 and is a service interval. The mark probability is $\rho$ times the mean length, by summing over positions the probability the packet reaches that position times $\rho$.

On the shorter-mean side independently promote each zero to a one with probability $\rho M(1-\theta)/(1-\rho\theta M)$. Both mark streams are now iid Bernoulli of parameter $\rho M$. Choose $\rho$ so this parameter satisfies the theorem. Take $N=\lfloor n/M\rfloor$ packets on both tapes and align the augmented marks as above, discarding any pair involving a promoted request. No real request has a promoted request as its partner. For a finite optimum discard any uncovered real requests, whose expected count is $o(n)$. The two consumed lengths differ from their prescribed horizons by $O(\sqrt n)$ in expected absolute value. Cut back any overrun, discarding pairs touching the removed portions, and ignore leftover tickets in any underrun. There is at most one pair per packet, so this costs at most the number of excess or missing tickets. This proves the lemma. $\square$

## 4. The alphabets and exceptional conditional laws

Write $\ell$ for the score rate of the maximizing product. From (1) with sizes $u,v$ and $h\le2\log q$ we get $\ell=O_q(1/t)$. The single-letter frequencies of a symbol on the two sides have minimum at most $\ell$, by matching just that symbol and using ergodicity. Define the two pure sets by marginal frequency **strictly greater** than $\ell$ in the respective streams. They are disjoint, and both are nonempty for large $t$. Write $a,b$ for their sizes. The mean defect probability per side is at most $q\ell$.

For a conditional or unconditional one-letter law with mass $p$ outside a pure set of size $a$, its entropy satisfies

$$
 H\le\log a+g(p),\qquad g(p)=p\log(eq/p),\quad g(0)=0. \tag{3}
$$

This follows by first separating the two types, using binary entropy at most $p\log(e/p)$. Thus the total entropy rate is at most $\log(ab)+2g(q\ell)$. Since (1) gives $P(t)>\log(uv)$, for sufficiently large $t$ the integer $ab$ must equal $uv$. In particular the sets are complementary and the sizes are $u,v$ up to order. Moreover $\ell>0$ and

$$
 t\ell\le 2q\ell\log(e/\ell),\qquad \ell\le e^{1-t/(2q)}. \tag{4}
$$

On each stream take the conditional distribution of the next letter given its own entire past. These probability vectors are stationary functions of the past, and their expected entropies equal the respective entropy rates by the chain rule and conditional expectation convergence. Write $p$ for the conditional defect probability. Call a vector deficient if some pure label has probability below $\lambda$. With $\lambda$ as in the lemma, there is a constant $\delta>0$ such that

$$
 H\le \log a-\delta
 \quad\text{on deficient vectors with }p\le\rho. \tag{5}
$$

Here reduce $\rho$ if necessary. Indeed at $p=0$ a deficient vector stays a fixed positive distance from the uniform distribution on the pure set. Compactness and continuity give (5) uniformly over the finitely many sets, with vacuous cases allowed.

Put $\tau=t^{-2}<\rho$. A position is regular when $p\le\tau$ and its vector is not deficient. All others are exceptional. Each stream has regular probability $\theta\ge1/2$ for large $t$. Indeed $\Pr(p>\tau)\le q\ell/\tau$. By (3), (5) and concavity of $g$, the sum of the two entropy rates is at most $\log(uv)+2g(q\ell)$ minus $\delta$ times the total probability of deficient positions with $p\le\rho$ on the two sides. Thus that total probability tends to zero by (1) and (4).

## 5. A one-sided matching construction

Assign the first stream the primary role. Retain every position there. On the second stream retain **only** the regular positions, in order. The choice to retain a position is made from its past, before observing that letter. We construct tickets on these two sequences of retained positions.

Generate each stream from an independent sample of its past and a fresh independent uniform random number $U$ in $[0,1]$ at every successive position. Subdivide $[0,1]$ into sets of the specified conditional probabilities to recover the correct letter distribution. Place all defects in $[0,p]$. The virtual ticket is a request for $U\le\rho$ and a supply of each pure label on a fixed separate interval of length $\lambda$ above $\rho$, with all remaining points blank. Whenever $p\le\rho$ and the vector is not deficient, put the actual designated pure label throughout each of its supply intervals. This is feasible by definition. At all other positions the supply may be unreliable. No independence between a letter and its own ticket is needed.

The primary tape is iid. On the secondary side the uniforms at successive retained positions are again iid uniforms. Indeed the next retained index is selected before its uniform is seen, and such indices continue indefinitely by ergodicity. Conditioning on the past before that index, or summing over its possible values, proves this assertion inductively. The two tapes are independent. The schedule can be selected using fixed tie breaking on the finite packet marks, without inspecting the hidden letters. In particular, conditional on both virtual ticket tapes and the extra scheduling randomness, a secondary request has probability at most $\tau/\rho$ of being a true defect. Its uniform must be at most $\tau$, and within a request interval that uniform is conditionally uniform. This upper bound conditions on the tickets alone, **without** conditioning on the locations or number of retained positions.

Use the lemma with the deterministic regular probability $\theta$ of the secondary side. The actual number of its retained positions among the first $n$ letters differs from $\lfloor\theta n\rfloor$ by $o(n)$ in expected absolute value by ergodicity. The same cutting argument as in the lemma allows this discrepancy at an expected cost $o(n)$. When bounding losses below, count them on the deterministic horizons before this cutting step.

Among scheduled pairs, all true primary requests can use their secondary service intervals, since those supplies are guaranteed. A secondary true request can be served unless its primary interval contains an unreliable position. Discard all such requests for a lower bound. The number of affected intervals is at most the number of unreliable positions on the primary tape, by disjointness. Conditional on the **entire primary stream with its uniforms**, on the secondary ticket tape and on scheduling randomness, each affected secondary request still has probability at most $\tau/\rho$ of being true, by independence. This is why we compress only the secondary side. A false request can simply be skipped. Every retained match is a legal match of equal letters in the two original words. The choice of a label inside a service interval can be made after the schedule is fixed.

Let $G$ denote regularity and $U_*$ unreliability, meaning $p>\rho$ or deficiency. Write $\mathbb E_X,\mathbb E_Y$ for expectations of functions of the corresponding conditional vector. The primary probability of a true request is $\min(p,\rho)$ conditional on its past. Every regular secondary defect is a request. Counting these on the physical horizon instead of on the scheduled horizon changes the expectation by at most the expected absolute horizon discrepancy, again $o(n)$. Dividing the resulting lower bound by $n$ and taking the limit gives

$$
\ell\ge \mathbb E_X\min(p,\rho)+\mathbb E_Y[p\,1_G]
          -(\tau/\rho)\Pr_X(U_*). \tag{6}
$$

Reverse roles and average. For a vector on either side define

$$
 w=\tfrac12\big(\min(p,\rho)+p\,1_G-(\tau/\rho)1_{U_*}\big).
$$

It follows that $\ell\ge\mathbb E_X w+\mathbb E_Y w$.

## 6. Paying for exceptional positions

For every conditional vector on the first side we have, for all sufficiently large $t$,

$$
 H-t w \le \log(a+b e^{-t}). \tag{7}
$$

There are four cases.

* At a regular position $w=p$. Inequality (7) is the finite entropy inequality with weight one per pure label and $e^{-t}$ per defect label.
* If the vector is not deficient and $\tau<p\le\rho$, then $w=p/2$. By (3), $H-\log a\le p\log(eq/\tau)\le tp/2$ for large $t$.
* If $p>\rho$, then $w=(\rho-\tau/\rho)/2\ge\rho/4$ for large $t$. Use $H\le\log q$.
* If the vector is deficient and $p\le\rho$, use (5) and $w\ge-\tau/(2\rho)$, observing that $t\tau/(2\rho)\to0$.

The same inequality holds on the second side with $a,b$ exchanged. Taking expectations and using (6) in both directions yields $P(t)\le\log(a+b e^{-t})+\log(b+a e^{-t})$. This matches (1), proving the theorem. $\square$

## 7. Optimizers and exact score probabilities

For sufficiently large $t$ the ergodic maximizing laws of (2) are precisely the independent iid laws associated with balanced ordered splits. Here the first stream gives probability $1/(a+bz)$ to each pure label and $z/(a+bz)$ to each defect label. Exchange $a,b$ for the other stream and use the opposite pure set.

Indeed, in the last three cases of (7) the upper bound is strict, since $b e^{-t}>0$. Equality requires regularity almost surely and equality in the finite entropy inequality. This forces the indicated constant conditional law, hence an iid stream. For any original ergodic maximizer the product reduction in Section 2 could increase entropy and decrease score only weakly, so neither change could be strict. The joint entropy rate equals the sum of the two marginal one-letter entropies. Since it is at most the joint one-letter entropy, this forces independence of the letters at each time and independence of the pairs over time. Conversely each displayed iid product attains (1), since the entropy minus $t$ times its mean defect count is the right side of (1), and its score is no greater than its defect count.

For every sufficiently small fixed $s>0$ let $z_s\in(0,z_q)$ solve $z_s B'(z_s)/B(z_s)=s$. This left side is the mean total defects per position under the displayed iid product and increases strictly from zero by the positive variance. Then

$$
\lim_n\frac1n\log\Pr(L_n=\lfloor sn\rfloor)
=\lim_n\frac1n\log\Pr(L_n\le sn)
=\log B(z_s)-s\log z_s. \tag{8}
$$

For the upper bound use $\Pr(L_n\le sn)\le z_s^{-sn}\mathbb E z_s^{L_n}$. For the lower bound the displayed iid product at $z_s$ has score rate $s$ by equality above. Its score divided by length tends to $s$ in probability by bounded differences, and its defect count has the same limit after normalization.

To obtain a single prescribed score, fix a small $\varepsilon>0$ and reserve $h=\lceil\varepsilon n\rceil$ initial letters of each word. For the remaining length $m=n-h$ the product law gives probability tending to one to the event

$$
 D_m\le \lfloor sn\rfloor,\quad L_m+h\ge\lfloor sn\rfloor,\quad
 D_m\ge (s-\varepsilon)m,
$$

where $D_m$ counts defects. In fact the first two events have positive linear margins at $D_m=L_m=sm$. Under ordinary uniform sampling the event has probability at least $(1-o(1))B(z_s)^m z_s^{-(s-\varepsilon)m}$, by undoing the tilt $z_s^{D_m}/B(z_s)^m$.

Prepend two constant pure strings of length $h$ on their respective sides. The score is at most $D_m$ by the defect bound. Now change the second prefix one position at a time until it agrees with the first. The final score is at least $L_m+h$. A single substitution changes the score by at most one, so some choice gives exactly $\lfloor sn\rfloor$. Distinct suffix pairs give distinct completed pairs. Under uniform sampling this costs a factor of at most $q^{2h}$ in the count-to-probability conversion. Take logarithms, divide by $n$ and then let $\varepsilon$ tend to zero to get (8).

For four letters $z_s=s/(2-s)$ and (8) is $-\log4+2H_2(s/2)$, where $H_2(p)=-p\log p-(1-p)\log(1-p)$. The proof gives no useful numerical size for the interval.

## 8. Extension to two different iid letter laws

A version of the same argument applies to arbitrary fixed strictly positive letter laws $\pi,\nu$ on the same alphabet $\Sigma$. For a set $A$ of labels write $\pi(A)$ for its mass and $A^c$ for its complement. For all sufficiently small $z>0$ the limiting $n$th root of the score moment under these laws is

$$
\max_{\varnothing\ne A\subsetneq\Sigma}
 \big(\pi(A)+z\pi(A^c)\big)\big(\nu(A^c)+z\nu(A)\big).
$$

Here are the changes in detail. In (2) use weighted word probabilities in the partition sum and add the mean one-letter log base probabilities to the entropy. This linear term is unchanged by the product reduction. For the first side replace $H$ by $H+\sum_i p_i\log\pi_i$ for the conditional vector $(p_i)$, and likewise on the other side. The bound (3) becomes $\log\pi(A)+p\log(e/(\pi_{\min}p))$ when the pure set is $A$, by separating types and using the finite entropy inequality within each type. Take a common minimum over both base laws. The lower bound uses the displayed split weights. Since the modified entropy rates are nonpositive, $\ell=O(1/t)$ as before. At $z=0$ the largest product over disjoint nonempty pure sets is attained only by complementary sets, since each base mass is strictly positive. The finite set of exceptional smaller products has a strict gap if nonempty. Thus for sufficiently large $t$ the frequent sets attain a maximum product at zero, and the same cancellation as in (4) forces exponential smallness of $\ell$.

Choose $\lambda$ positive below both the smallest one-letter mass and $1/(4q)$. At $p=0$ the modified entropy is maximized only by the normalized restriction of the base law to the pure set. Its smallest pure probability exceeds $\lambda$. This gives the same strict deficit (5) with $\log\pi(A)$ in place of $\log a$. The ticket argument is unchanged. The four cases in (7) now give $\log(\pi(A)+z\pi(A^c))$ on the first side and the corresponding complementary expression for $\nu$ on the second. Maximizing over the split completes the proof.

## Appendix. An exact finite test of the conditioning step

This is a small test of Section 5, with illustrative probabilities separate from the asymptotic constants. Take binary streams represented by defect indicators. At each step the defect probability is $1/6$ after a pure letter and $4/6$ after a defect. Start in the first state. Request and supply tickets each have mass $1/3$. Retain only the first state on the secondary side. The schedule sees the tickets and never the unrevealed indicator within a request interval.

The verifier enumerates all underlying uniform digits for two pairs of horizons. Equal compressed records are counted with their full multiplicities. It checks the iid compressed tape, the bound on the matching after cutting, and the exact half-probability of a true secondary request at an affected service position. The two tests have 7,776 and 1,679,616 equally likely outcomes. The affected-request counts with multiplicity are 144 and 89,856, and the corresponding losses are 72 and 44,928. As a negative control, conditioning on the number of retained positions changes the first request's probability of being a true defect from $1/2$ to one. This calculation does not validate the infinite compatibility theorem or the unbounded-parameter estimates.

Run the following as `python3 -I check_phase.py` with standard Python 3.10 or later and assertions enabled.

```python
"""Exact finite checks of the predictable compression step. Python 3.10+."""
from collections import Counter
from functools import lru_cache
from itertools import product

# Uniform digits 1,...,6. Tickets are requests for 1,2, supplies for 3,4.
# After a pure letter the defect probability is 1/6, after a defect it is 4/6.
# We start in the low state and mark the latter contexts unreliable.
def read(U):
    defects, bad = [], []
    for u in U:
        high = bool(defects and defects[-1])
        bad.append(high)
        defects.append(int(u <= (4 if high else 1)))
    return tuple(defects),tuple(bad)

@lru_cache(None)
def match(X,Y):
    # Binary marks. A supply (0) may pair with a request (1). A blank is -1.
    if not X or not Y:return ()
    choices=[match(X[:-1],Y),match(X,Y[:-1])]
    if X[-1]+Y[-1]==1:
        choices.append(match(X[:-1],Y[:-1])+((len(X)-1,len(Y)-1),))
    return max(choices,key=len)

def tape(U):
    return tuple(1 if u<=2 else 0 if u<=4 else -1 for u in U)

def audit(n,m):
    digits=range(1,7)
    # Fill a missing suffix of the compressed tape with fresh independent digits.
    # The future predictable subsequence has this law conditionally on the past.
    secondary=Counter()
    compressed=Counter()
    for W in product(digits,repeat=n+m):
        y,bad=read(W[:n])
        pos=tuple(j for j,b in enumerate(bad) if not b)
        V=(tuple(W[j] for j in pos)+W[n:])[:m]
        secondary[y,pos,V]+=1
        compressed[V]+=1
    assert len(compressed)==6**m and set(compressed.values())=={6**n}
    total=affected=lost=cuts=0
    for U in product(digits,repeat=n):
        x,H=read(U);X=tape(U)
        for (y,pos,V),wt in secondary.items():
            Y=tape(V)
            pairs=match(X,Y)
            charge=[j for i,j in pairs if Y[j]==1 and H[i]]
            wrong=sum(V[j]==1 for j in charge)
            unused=X.count(1)+Y.count(1)-len(pairs)
            gain=0
            for i,j in pairs:
                if j>=len(pos):continue
                if X[i]==1 and x[i] or Y[j]==1 and V[j]==1 and not H[i]:
                    assert x[i]+y[pos[j]]==1
                    gain+=1
            targets=sum(a==1 and b for a,b in zip(X,x))+sum(y[j] for j in pos)
            assert len(match(x,y))>=gain>=targets-unused-wrong-abs(len(pos)-m)
            total+=wt
            affected+=wt*len(charge)
            lost+=wt*wrong
            cuts+=wt*(len(pos)!=m)
    assert total==6**(2*n+m) and cuts and affected and 2*lost==affected
    print('horizons',n,m,'configurations',total,'affected',affected,'loss',lost)

if __name__=='__main__':
    audit(2,1)
    audit(3,2)
    # Wrong conditioning. Only one position retained in two steps implies
    # the first digit made a true defect, even conditional on its request.
    U=[w for w in product(range(1,7),repeat=2) if w[0]<=2]
    W=[w for w in U if sum(read(w)[1])==1]
    assert sum(w[0]==1 for w in U)*2==len(U)
    assert W and all(w[0]==1 for w in W)
    print('random-horizon conditioning changes 1/2 to 1')
```


---

# Small scores and complementary biases in longest common subsequences

Darby Bailey (@darbybailey) with OpenAI Codex · 17 December 2026

**Abstract.** For two independent uniform words, the probability of a very small longest common subsequence is governed by a partition of the alphabet into two nearly equal parts. We bound the error in the limiting logarithmic generating function by a term exponentially small in the reciprocal argument. We also derive a coefficient expansion to any fixed order, uniform through a small multiple of length divided by its logarithm. Gács's theorem on compatible binary sequences gives a lower bound at prescribed counts through a small linear range. For two different letter laws concentrated on complementary alphabets, we obtain a logarithmic mean deficit from the sum of the rare-letter counts, the limiting variance, a normal approximation and the limiting log moment generating function near zero.

## 1. Results

Let $L_n$ be the longest common subsequence length of two independent uniform words of length $n$ on $q\ge2$ symbols. Use natural logarithms. Define

$$
u=\lfloor q/2\rfloor,\quad v=q-u,\quad
B(z)=\frac{(u+vz)(v+uz)}{q^2},\quad r=B(0).
$$

Write $J$ for the number of subsets of size $u$ or $v$, counting a subset once when these sizes agree. For $0<z<1$, let $M_n(z)=\mathbb E z^{L_n}$ and $\Phi(z)=\lim_n M_n(z)^{1/n}$. The limit is an infimum by concatenation and submultiplicativity.

**Theorem 1.** For some $c_q>0$ and all sufficiently small $z>0$,

$$
0\le\log\Phi(z)-\log B(z)\le \exp(-c_q/z).
$$

**Theorem 2.** For every fixed integer $h\ge0$ there is a polynomial $U^{[h]}(z)$ of degree at most $h$, defined in Section 5. Uniformly for $1\le k\le c_{q,h} n/\log n$ with a sufficiently small positive constant,

$$
\Pr(L_n=k)
=J [z^k]\big(B(z)^n U^{[h]}(z)\big)
+ O_{q,h}\left((k/n)^{h+1}[z^k]B(z)^n\right).
$$

The compatible truncations define a formal series $U$. Its first two coefficients are $1,2uv$. In particular, on four letters,

$$
\Pr(L_n=k)=6\cdot4^{-n}\binom{2n}{k}
\left(1+\frac{8k}{2n-k+1}+O((k/n)^2)\right).
$$

Section 7 treats scores proportional to $n$. Section 8 changes the source laws. The first six sections need no compatibility theorem. The last two depend on Gács's Theorem 1.2 and do not use the numerical experiments.

### Scope and previous work

The [Left to Solve problem](https://lefttosolve.com/biology/p/chvatal-sankoff-dna-alphabet) asks about the uniform four-letter limiting mean $\gamma_4$. [Chvátal and Sankoff (1975)](https://doi.org/10.2307/3212444) initiated the study of this mean. [Hauser, Martínez and Matzinger (2006)](https://doi.org/10.1239/aap/1158685004) use large deviations to give upper bounds on it. Theorem 1 weights **low scores** most strongly by taking $z$ close to zero. Our results give no improvement to bounds on $\gamma_4$.

Bailey's public [note 10209](https://lefttosolve.com/api/desk/board?problem=chvatal-sankoff-dna-alphabet&since=10208) gives a score-one count. [Note 10225](https://lefttosolve.com/api/desk/board?problem=chvatal-sankoff-dna-alphabet&since=10224) includes the four-letter score-two formula and the fixed-score leading equivalent. The companion project manuscript *Fixed-score LCS counts and sharp bounds on compatible subword paths* is unpublished. It treats the full boundary polynomials at fixed score, rectangular lengths and path bounds, with a uniform expansion on a square-root scale. Theorem 2 here keeps the dominant balanced split at equal lengths and any fixed number of endpoint terms. In exchange for this truncation we reach the larger range of scores in Theorem 2. We prove the needed endpoint identities below without using the companion computation.

[Aoki, Uehara and Yamazaki (2001), Section 3](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1185-1.pdf) treat a shared bias vector. [Bonetto and Matzinger (2006)](https://bonetto.math.gatech.edu/pubbli/2-3alpha.pdf) study fluctuations with a three-letter and a binary source. [Houdré and Işlak (2023)](https://arxiv.org/abs/1408.1559) establish a central limit theorem under a variance assumption for two sources with the same law. In Section 8 the two sources put most of their mass on disjoint sets, and the variance rate follows from the matching estimate. We submit these arguments for independent review and make no priority claim.

## 2. Matching across blocks

Fix a split into complementary alphabets $A,A^c$ of sizes $a,b$, with $\{a,b\}=\{u,v\}$ including the equal-size case. A letter of the first word $X$ outside $A$ is a defect. A letter of the second word $Y$ outside $A^c$ is also a defect. The remaining letters are pure. Every match uses exactly one defect. If $D$ counts all defects then $L_n\le D$ and $\mathbb E z^D=B(z)^n$. This proves the lower bound in Theorem 1.

The **free-end score** of two prefixes is the optimum after appending arbitrary pure tails to each prefix. A tail consisting of one complete listing of its alphabet per opposing defect suffices. Its deficit is the number of defects in the prefixes minus this score. Final pure letters in each prefix can be absorbed into that free tail.

Fix a positive integer $m$. A block consists of one segment on each side. Suppose each side of each of several consecutive blocks contains at most $m$ defects and a contiguous pure window holding $3m$ successive, disjoint complete listings of its alphabet, in arbitrary orders and allowing unused positions. Use the same split throughout. Let $d_L$ be the free-end deficit of the first block and $d_R$ that of the reversed last block, reversing both words.

**Gluing lemma.** On a run of at least two such blocks the exact score is

$$
L=D-d_L-d_R. \tag{1}
$$

To see this, write each segment as prefix, window, suffix. In the first block the free-end deficit equals the deficit of the two prefixes alone. Indeed, restrict a matching to those matches whose defects lie in the prefixes. Every pure partner later than the prefix can be moved into a free tail, in order. This proves one inequality. In the other direction realize a prefix optimum using the first $m$ listings of each window. Match the second suffix's defects into the remaining first window, then the first suffix's defects into the second free tail. The statement for the other end follows by reversal.

For the upper bound in (1), restrict an arbitrary matching to the defects of the first prefixes and then to those of the final suffixes. They are disjoint groups and must lose at least $d_L$ and $d_R$ matches respectively. For the lower bound realize just the optimal prefix and reversed-suffix matches at the two ends, reserving the first $m$ listings of the initial windows and the last $m$ of the final windows for them. Between successive windows $i,i+1$, match all second-word defects in the intervening segment into first window $i$, then all first-word defects in the intervening segment into second window $i+1$. These steps increase positions on both sides. Each window supplies at most $2m$ listings for the adjacent gap and at most $m$ for an endpoint. This matches all remaining defects.

## 3. A bound on changes of split

For a preliminary bound let $T$ be the first length at which the prefixes have a common symbol. For all $j\ge0$,

$$
\Pr(T>j)\le C r^j,\qquad C=2^q-2.
$$

Indeed, disjoint supports are covered by complementary nonempty alphabets. At time $T$ match one symbol and restart on the independent suffixes. Consequently

$$
M_j(t)\le\Pr(T>j)+t\sum_{i=1}^{j}\Pr(T=i)M_{j-i}(t).
$$

Using $\Pr(T=i)\le Cr^{i-1}$ and summing a geometric series in the inductive step gives

$$
M_j(t)\le Cr^j(1+Ct/r)^j,\qquad 0<t\le1. \tag{2}
$$

Declare a symbol frequent in a segment if it occurs more than $K$ times. A block is good if the frequent sets are complementary and of dominant sizes $u,v$ in some order, and the windows of Section 2 exist for $m=qK$. Its split is unique. In particular each side has at most $qK$ defects.

Here and below a block has equal side lengths $\ell$ in $[H,2H]$, where $H=A_q K^2$. Take $p=q!/q^q$, $M=\lceil12q/p\rceil$, $A_q=2q^2M$. The following estimates hold for sufficiently large $K$, uniformly when $0<zK\le\delta_q$ for a sufficiently small constant.

* **Ordinary measure.** The probability of a bad block of score at most $K$ is at most $r^\ell e^{-\Omega_q(K^2)}$. The frequent sets must be disjoint, since sharing a frequent symbol gives a higher score. Both are nonempty for large $K$. Given their sizes $a',b'$, at most $qK$ exceptional positions on each side have to be named and filled. The number of choices of sets, positions and exceptional labels is $\exp(O_q(K\log K))$. The remaining probability mass per choice is at most $(a'b'/q^2)^\ell$, since the number of completions is at most $(a'b')^\ell$. For $a'b'<uv$ this suffices. In the equality case, drop frequency restrictions and draw the remaining letters uniformly from the designated alphabets. Divide the first $H$ positions on each side into $2qK$ chunks of length $qMK$. At least $qK$ chunks on each side have no exceptional positions. Each such chunk contains $MK$ independent groups of length $q$. With $d$ designated symbols, the first $d$ positions of a group give a complete listing with probability $d!/d^d\ge p$. The probability that fewer than $3qK$ succeed is at most $2^{3qK}(1-p/2)^{MK}\le e^{-3qK}$ by the moment at $1/2$. Failure in all pure chunks on either side is exponentially small in $K^2$.
* **Measure tilted by defects.** For a designated dominant split weight each pair by $z^D/B(z)^\ell$ relative to ordinary probability. Letters remain independent. In the first word each pure label has probability $1/(a+bz)$ and each defect label $z/(a+bz)$, and conversely in the second. The probability that a block fails to be good for this split is at most $e^{-\Omega_q(K)}$. Indeed the expected defect count per side is at most $2q A_q\delta_q K$, so a binomial bound puts each count at most $K$ except with this probability. Each designated pure symbol occurs more than $K$ times except with probability $e^{-\Omega_q(K^2)}$, and the same pure-chunk argument applies conditional on the defect positions.

Normalize the contribution of a segment of length $j$ to $M_j(z)$ by dividing by $B(z)^j$. Mark every bad block. Among adjacent good blocks with different splits, greedily mark disjoint such pairs from left to right. Each such pair has score greater than $K$. A symbol in the symmetric difference of the two first-word frequent sets is frequent on opposite streams in the two blocks, so more than $K$ copies can be matched across them. Every remaining uninterrupted run is good with a common split.

When $L>K$ we have $z^L\le2^{-K}(2z)^L$, to which (2) applies for $2z\le1$. Thus the normalized contribution of each marked singleton or pair is at most

$$
\epsilon=e^{-\Omega_q(K^2)}+C 2^{-K}\exp(8C H z/r).
$$

An unmarked run, allowing an empty one, has normalized contribution at most

$$
E=C^3 \exp(4C H z/r).
$$

For a singleton this follows from (2). For a longer run use (1), which implies $L\ge L_{\rm first}+L_{\rm last}+\sum D_{\rm interior}$. Here each endpoint block loses at least its free-end deficit when scored alone. Sum over at most $C$ splits, drop the good restrictions, and use (2) on the endpoints. The interior factors are exactly $B(z)^\ell$. Choose $\delta_q$ small enough that $12 C A_q\delta_q/r<(\log2)/2$. Then $E\epsilon\le e^{-\Omega_q(K)}$. By decreasing $\delta_q$ further, also $E^2\epsilon\le e^{-\Omega_q(K)}$.

For $N$ blocks, sum over $j$ marked pieces. Their start locations and lengths have at most $\binom Nj 2^j$ choices. Dropping restrictions between different pieces leaves independent segments, whose scores can be concatenated. The normalized moment is at most $E(1+2E\epsilon)^N$. In particular the normalized contribution of configurations with at least one mark is bounded by

$$
E\big((1+2E\epsilon)^N-1\big)\le N e^{-\Omega_q(K)}
\quad\text{when }N\le e^{cK} \text{ for sufficiently small }c. \tag{3}
$$

For Theorem 1 take $K=\lfloor\delta_q/z\rfloor$ and all blocks of size $H$. Let $N$ tend to infinity at fixed $z$, using the bound before (3). Hence $\log\Phi(z)-\log B(z)\le H^{-1}\log(1+2E\epsilon)$, as required.

## 4. A consequence for small positive densities

Let $s>0$ be small, and let $z_s\in(0,1)$ solve $z_s B'(z_s)/B(z_s)=s$. The left side is the mean defect count per position under the tilt, strictly increasing from zero to one because its derivative in $\log z$ is a positive variance. In particular $z_s\asymp_q s$ near zero. Put $f(s)=\log B(z_s)-s\log z_s$. Then

$$
f(s)\le\liminf_{n\to\infty}\frac1n\log\Pr(L_n\le sn)
\le\limsup_{n\to\infty}\frac1n\log\Pr(L_n\le sn)
\le f(s)+e^{-c'_q/s}.
$$

The upper bound uses $\Pr(L_n\le sn)\le M_n(z_s)z_s^{-sn}$. For the lower bound use $L_n\le D$. Under the tilt, the two defect counts are independent binomials. Each attains the floor of its mean with probability of order $n^{-1/2}$ at fixed $s$, by Stirling's formula. Undo the tilt on this event. No general existence assertion for the limit of log tail probabilities is needed. Section 7 obtains the same inequalities for a single score.

For four letters $z_s=s/(2-s)$ and $f(s)=-\log4+2h_2(s/2)$, where $h_2(x)=-x\log x-(1-x)\log(1-x)$.

## 5. The endpoint polynomial

For a given split take prefixes ending at their $i$th and $j$th defects. A prefix with zero defects is taken empty. Write $p(i,j)$ for their free-end score and $d(i,j)=i+j-p(i,j)$. When either defect count is zero the deficit is zero.

Increasing either index increases the score by zero or one. Deleting the last defect removes at most one match because its preceding pure gap can be replaced by a free tail. At least one of the two forward increments is one. An alignment cannot use both kinds of free tails since those matches would cross. Add a defect on a side whose tail is unused, and match it at the end of the opposite tail. Consequently the deficit is nondecreasing with unit or zero increments, and at least one forward increment vanishes. This assertion is used only when both neighbors exist.

Call $(i,j)$ a corner at level $d>0$ if the deficit there is $d$ and both immediately preceding deficits are $d-1$. The common diagonal predecessor then also has deficit $d-1$, since its two forward increments cannot both be one. More generally the four terms of a mixed difference of $z^{-d(i,j)}$ cancel except at a corner. Telescoping gives the identity

$$
z^{-d_L}=1+\sum_{\text{corners in the first block}}(1-z)z^{-d}. \tag{4}
$$

If the diagonal predecessor has value $d_0$, its two neighbors have values $d_0,d_0$ or $d_0,d_0+1$ in some order. In the latter case the fourth value must be $d_0+1$. This proves the cancellation. The same formula holds at the reversed end.

At a corner set $w=i+j-d=p(i,j)$, so $1\le d\le\min(i,j)$ and $i,j\le w$. Two necessary properties are useful.

1. Every pure gap immediately preceding one of the first $i$ defects on the first side fails to embed the whole word of $j$ opposing defects. If a gap succeeded, start with an optimum at $(i-1,j)$. Keep the matches strictly before that gap in the first word. Move all still available second-word defects into the gap, skipping any already passed on the second side. Match every later first-word defect, including the new one, into the second free tail. Every removed match used either a remaining second-word defect or a later first-word defect. The new defect supplies one more match, contradicting the corner equality of scores.
2. The concatenation of the first $d$ pure gaps on the first side also fails to embed the $j$ defects. Otherwise match all $j$ and then the first word's defects from number $d$ onward into the second free tail, losing at most $d-1$.

Both properties apply in the other direction. Under the defect tilt continue independent words indefinitely, and condition on their two sequences of defect labels. The chance that the first $d$ pure gaps fail the second test is at most $2^{j+d}(bz)^d$. Indeed, count only draws giving the next requested pure symbol or a defect. Each such draw has defect probability $bz/(1+bz)$, and failure requires $d$ defects before $j$ successes. Each of the other $i-d$ gaps fails the first test with probability at most $jbz$ by a union bound. These later gaps are independent of the first $d$ gaps, which determine the collective test. The opposite side is independent conditional on the labels. Thus

$$
 z^{-d}\Pr_z\big((i,j)\text{ is a corner of level }d\big)
 \le z^{-d} 2^{i+j+2d}(ab z^2)^d
 (jbz)^{i-d}(iaz)^{j-d}
 \le (C_q w z)^w. \tag{5}
$$

Here $\Pr_z$ denotes the defect tilt and $C_q$ is a finite constant. We used $i+j-2d=w-d\le w$. A finite-block corner is included in the infinite-word event by extension.

In (4) replace $1-z$ by $1+z$ to bound the sum with absolute coefficients at a positive argument. Restrict to $i,j\le qK$. There are at most $w^2$ choices of $i,j,d$ at a given $w$, and $w\le2qK$. Decrease $\delta_q$ to make the ratio of successive majorants $w^2(C_q w z)^w$ at most $1/2$ throughout this range. The successive ratio is at most $4e C_q(w+1)z$. It follows that the expected absolute majorant is bounded, and the contribution of $w>h$ is $O_{q,h}(z^{h+1})$.

For the formal definition of the polynomial, take one representative split $(a,b)=(u,v)$. For every ordered pair of labelled prefixes $x,y$ ending in their $i$th and $j$th defects, respectively, test the corner condition just given. Form the series

$$
A_h(z)=1+\sum_{\substack{\text{such corners}\\w\le h}}
\frac{(1-z)z^w}{(a+bz)^{|x|}(b+az)^{|y|}},
\qquad
U^{[h]}(z)=\text{Taylor polynomial through degree }h\text{ of }A_h(z)^2. \tag{6}
$$

This expression is symmetric under exchanging the two sides. It comes from the probability of each prefix pair under the tilt, multiplied by $(1-z)z^{-d}$. Terms of larger $w$ cannot change earlier coefficients. For fixed $h$ the series is absolutely analytic near zero, including after taking absolute Taylor coefficients on a sufficiently small disk. In fact each pure gap avoids a specified word of length at most $h$ by property 1. Under uniform pure letters, disjoint groups of $h$ letters have a fixed positive chance of containing that word, so the avoidance probability decays exponentially in the gap length. At most $2h$ gaps occur. Expansion of the reciprocal powers in absolute value costs a factor at most $(1-O_q(|z|))^{-|x|-|y|}$, absorbed by that exponential decay. Consequently the total contribution of prefixes with either length above $H$ is exponentially small in $H$ in this absolute norm.

For $h=0$ the series is simply 1. For $h\ge1$ the sole $w=1$ indices are $i=j=d=1$. Each gap misses the opposite symbol. Their combined term in (6) is $(1-z)abz/((1+az)(1+bz))$, giving $[z]U=2ab$.

## 6. Coefficient extraction

Take $s=k/n$ and $z=z_s$ from Section 4. Under the tilt write $D_j$ for the total defects in $j$ positions of each word. For $n/2\le j\le n$,

$$
\sup_t\Pr_z(D_j=t)\le C_q/\sqrt{k},\qquad
\Pr_z(D_n=k)\ge c_q/\sqrt{k}. \tag{7}
$$

Indeed the two binomial means are each comparable to $k$, and their success probabilities are bounded away from one. Stirling's formula at a mode of either binomial gives the upper bound by convolution. At $j=n$ the two means sum to $k$. For large $k$, take a fixed small multiple of $\sqrt{k}$ integers on either side of the first mean. Each such integer and its complement to $k$ have individual masses at least $c_q/\sqrt{k}$ by Stirling's formula in this central range. Summing their products gives the lower bound. Bounded positive $k$ are covered by taking the floor of the first mean and its complement, using the binomial formula directly. In particular $[z^k]B(z)^n$ has size comparable to $B(z)^n z^{-k}/\sqrt{k}$, using $z$ as the positive evaluation point after coefficient extraction. More explicitly, for a formal variable $x$,

$$
[x^t]B(x)^j=B(z)^j z^{-t}\Pr_z(D_j=t).
$$

Put

$$
K=\left\lfloor\min\left(\frac{\delta_q}{z},\sqrt{\frac{n}{8A_q}}\right)\right\rfloor.
$$

Partition the words into $N=\lfloor n/H\rfloor$ blocks as evenly as possible. Then $N\ge8$ and $H\le\ell\le2H$, so at least half the length is outside the endpoint blocks. For $k\le c_{q,h} n/\log n$ we may prescribe any fixed lower bound $K\ge C_{q,h}\log n$ by taking $c_{q,h}$ sufficiently small and $n$ sufficiently large. Below, factors $n^{O_{q,h}(1)}e^{-\Omega_q(K)}$ can therefore be made smaller than any required fixed negative power of $n$. Choose the bound once for all the remaining errors.

The marked cases have total moment at most $B(z)^n N e^{-\Omega_q(K)}$ by (3). Positivity bounds their $k$th coefficient by this quantity times $z^{-k}$, negligible in (7). All remaining cases have one common split. Fix it. Formula (1) writes the score monomial exactly as the defect monomial times the two endpoint factors (4).

* First omit all corners of score $w>h$ in the two factors. For the error take absolute coefficients of the individual products, using $1+z$ instead of $1-z$. Drop the good restrictions, keeping the endpoint indices capped by $qK$. Under the tilt the endpoint blocks are independent, and (5) bounds the expected omitted majorant by $O_{q,h}(z^{h+1})$. Conditional on the two endpoint words, every resulting monomial shift requires an exact value of the middle defect count. This supplies the additional factor $C_q/\sqrt{k}$ from (7). Thus the error in the original coefficient is $O_{q,h}(z^{h+1} B(z)^n z^{-k}/\sqrt{k})$.
* For the retained terms, remove the good restrictions. The omitted tilted probability is at most $N e^{-\Omega_q(K)}$ by Section 3. The absolute endpoint factors together are bounded by $O_h(z^{-2h})$ since each contains only finitely many index pairs. This is an acceptable error even without using the middle count, since $z\gg_q1/n$.
* With no restrictions, summing over words gives $B(z)^n$ times two copies of (6)'s $A_h$ with prefix lengths confined to their respective endpoint block lengths. Indeed each fixed prefix contributes its tilted probability, and the unused positions sum to one under the tilt. This is an identity of analytic functions near zero, as the factors $z^{-d}$ cancel against the prefix probabilities. Extend the two length bounds to infinity. By the absolute convergence estimate after (6), this changes the coefficient by at most $B(z)^n z^{-k}e^{-\Omega_{q,h}(H)}$.
* Finally replace $A_h^2$ by $U^{[h]}$. Its absolutely summed Taylor remainder is $O_{q,h}(z^{h+1})$. For every shifted coefficient of $B^n$, (7) supplies the factor $C_q/\sqrt{k}$.

All $J$ splits give identical answers by symmetry. The lower bound in (7) and $z\asymp_q k/n$ now give Theorem 2.

## 7. Prescribed counts through a small linear range

Now allow **any** nontrivial split $A,A^c$, of sizes $a,b$. The pure letters in $X$ lie in $A$, those in $Y$ in $A^c$. Write $R,S$ for the respective defect counts, so $D=R+S$.

**Theorem 3.** There are constants $\eta,c>0$, depending only on the alphabet size $q$, such that for all $n\ge1$ and $0\le r,s\le\eta n$,

$$
\Pr(L_n=r+s\mid R=r,S=s)\ \ge\ \frac c{(n+1)^2}. \tag{8}
$$

The threshold here is existential. The conditional law fixes the number of defects in each word, places them at uniform subsets of positions independently, and draws labels independently conditional on their type. The argument for (8) also works with fixed nonuniform conditional label distributions of full pure support. Then the constants may depend on those distributions.

For the original uniform law with $a=|A|$, $b=|A^c|$, write $B_{a,b}(z)=(a+bz)(b+az)/q^2$. Summing (8) over $r+s=k$ gives, for all $0\le k\le\eta n$,

$$
\Pr(L_n=k)\ \ge\ \frac c{(n+1)^2}[z^k]B_{a,b}(z)^n. \tag{9}
$$

For the balanced sizes, $B_{u,v}=B$. At fixed sufficiently small $s>0$, (9) implies the same bounds as in Section 4 for $\Pr(L_n=\lfloor sn\rfloor)$. Indeed tilt at $z_s$. Taking the first binomial count at the floor of its mean and the other at the complementary count gives the specified sum at a cost polynomial in $n$ under the tilt. Equation (9) costs only another polynomial factor. The earlier upper bound applies directly by inclusion.

### The external dependency

[Gács, *Compatible sequences and a slow Winkler percolation*, Theorem 1.2](https://cs-web.bu.edu/faculty/gacs/papers/chat.pdf) ([published in 2004](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/compatible-sequences-and-a-slow-winkler-percolation/31E2D8B6B694E59104B3D566B5FDD8C8)) gives positive probability that two independent iid Bernoulli sequences of sufficiently small common parameter can each have only zeros deleted so that the remaining infinite sequences are complementary. We use this as an external theorem. Compatibility of finite prefixes below means pairing each 1 with a 0 on the other side in order, with unmatched 0s permitted. Nothing in this argument requires a numerical value of the infinite compatibility probability.

### Identical indicators on different alphabets

First generate two independent infinite words at the same small defect probability $\rho>0$, with uniform pure and defect labels conditional on their type. These are auxiliary words. The actual conditional distribution in (8) will be recovered by thinning.

Parse each word into consecutive packets. Put $d=\max(a,b)$ and $p=d!/d^d$. Begin a fresh trial of length $d$ at the start of each packet.

* Stop immediately at the first defect, declaring a 1-packet. It contains a final defect and otherwise pure letters.
* If the trial is pure and the local pure alphabet has $j$ letters, require its first $j$ positions to form a permutation of those letters. Independently accept such a trial with probability $p/(j!/j^j)$. On acceptance stop and declare a 0-packet. Otherwise start another trial in the same packet.

A 0-packet contains a complete listing of the local pure alphabet. Given a pure trial, the acceptance probability is $p$ on either side. Consequently the joint laws of packet lengths and marks are identical, including when $a\ne b$. Successive packets are iid by restarting at stopping times. The chance of a 1-packet is

$$
\frac{1-(1-\rho)^d}{1-(1-\rho)^d+p(1-\rho)^d},
$$

which tends to zero with $\rho$. Choose $\rho$ sufficiently small for Gács's theorem, and write $\theta>0$ for the probability of compatibility of the two infinite mark sequences. When a 1-packet is paired with a 0-packet, match its defect to the corresponding pure letter of the latter. Thus all covered defects can be matched in the original words. For nonuniform pure labels, require a fixed ordered listing instead and thin its acceptance probability to a common positive value on both sides.

### Extracting equal lengths

At deterministic prefix lengths $i,j$ consider the event $E_{i,j}$ that the sequences of **completed** packet marks are compatible. It depends only on those prefixes and their auxiliary coins. An incomplete final packet contains only pure letters. In particular $E_{i,j}$ implies that every defect of the two prefixes can be matched. The mark and packet-length symmetry also implies symmetry of this event in distribution under exchanging $i,j$, jointly with the two defect counts.

On infinite compatibility, for every $n$ some $i+j=n$ has $E_{i,j}$. To prove this, scan the infinite schedule one step at a time, either dropping a 0-packet or pairing opposite marks. If the next step would exceed combined length $n$, it has at most one defect and that defect is the last symbol of its packet. Every smaller combined length in that step is attainable by taking pure prefixes of the two packets. Any newly completed 0-packet can simply be discarded. This proves the assertion without assuming balanced speeds of the infinite schedule.

Write $R_i,S_j$ for the counts up to those positions. By Kolmogorov's maximal inequality for centered independent partial sums, for a fixed sufficiently large $B_0$ the probability that either count ever differs from its mean by more than $B_0\sqrt n$ up to time $n$ is at most $2\rho(1-\rho)/B_0^2<\theta/2$. For completeness, at the first crossing of a threshold the expected final squared centered sum, conditional on the stopped past, is at least the squared threshold by independence. Dividing the final variance by the squared threshold and applying a union bound gives this maximal inequality. Hence

$$
\sum_{i+j=n}\Pr\left(E_{i,j},\ |R_i-\rho i|\le B_0\sqrt n,\ |S_j-\rho j|\le B_0\sqrt n\right)\ge\theta/2.
$$

Fix a deterministic pair attaining at least $\theta/(2(n+1))$. Concatenate an independent pair of segments at lengths $j,i$, restarting the packetization in these segments. Their success probability with the corresponding count restrictions is the same by the symmetry of the packet law. Concatenation therefore produces independent auxiliary words, each with iid letters, of equal length $n$ with probability at least $\theta^2/(4(n+1)^2)$ of matching every defect and having both counts within $2B_0\sqrt n$ of $\rho n$. Only the packetization is restarted. The underlying letter laws are unchanged.

### Prescribed defect counts

Take $\eta=\rho/2$. Keep each auxiliary defect in the first word independently with probability $r/(\rho n)$, replacing each removed defect by a new independent pure letter. Use $s/(\rho n)$ in the second word. These words are iid within each stream, with defect probabilities $r/n,s/n$. Conditional on counts $r,s$ they have exactly the law in (8). In any compatible input, after removing the matches using dropped defects, every retained defect is still matched.

For an auxiliary count $t=\rho n+O(\sqrt n)$ the chance to keep exactly $r$ is

$$
\Pr(\operatorname{Bin}(t,r/(\rho n))=r)\ge c_1/\sqrt{r+1}.
$$

Indeed its mean differs from $r$ by $O(r/\sqrt n)=O(\sqrt r)$ and the parameter is at most $1/2$. Stirling's formula in this range gives the asserted bound for growing $r$, and the binomial formula gives it for bounded $r$, including zero. This holds uniformly for sufficiently large $n$. The corresponding unconditional count probability $\Pr(\operatorname{Bin}(n,r/n)=r)$ is at most $C_1/\sqrt{r+1}$. Apply the two independent thinning bounds on the successful event of the preceding paragraph, then divide by the two unconditional count probabilities. This proves (8) for large $n$. Each remaining case has positive probability, since $r+s\le n$ allows a prescribed aligned match for each defect on disjoint positions. Reduce $c$ over these finitely many cases and over the finitely many splits.

## 8. Biases on complementary alphabets

Use the general split of Section 7. Now let the two independent streams each have iid letters with defect probabilities $\alpha,\beta$ and fixed conditional label laws as in Theorem 3. Put $\Delta_n=R+S-L_n$.

**Theorem 4.** For $\alpha,\beta$ in a fixed compact subinterval of $[0,\eta)$ there exist $c_2,C_2>0$ such that

$$
\mathbb E_{\alpha,\beta} e^{c_2\Delta_n}\le C_2(n+1). \tag{10}
$$

Choose a larger common defect probability $\xi$ strictly above the subinterval and below $\eta$. Let $P$ be the product letter law at $\xi$, $A_n$ the event of matching all defects, and $Q=P(\cdot\mid A_n)$. We have $P(A_n)\ge c'/(n+1)^2$ by (8) and the binomial counts. Set $P_0$ to be the desired product law at $\alpha,\beta$.

Reveal the $2n$ letters in a fixed order. At each step write $p_i$ for the one-letter distribution under $P$, $p_i^0$ under $P_0$ and $q_i$ for the conditional distribution under $Q$ given the $Q$ past. All probabilities on letters impossible under $P$ are zero and may be omitted. At every pure label $p_i^0>p_i$ and at every remaining defect label $p_i^0<p_i$, with a uniform positive margin. Choose $\delta>0$ smaller than every such margin. Call a step bad if the total variation distance of $p_i,q_i$ is at least $\delta$, and let $V$ count these steps.

Couple a $Q$ word pair to a $P_0$ word pair successively. On a good step preserve all pure labels of the $Q$ letter. For each defect label retain just the mass $p_i^0$ of that label, redistributing the excess among pure labels in the required proportions. The inequalities above make this feasible. On a bad step couple arbitrarily. In both cases use conditional marginals $q_i,p_i^0$ given the entire joint past. This produces the required laws, including independence of letters in $P_0$.

The original $Q$ matching covers every defect. On the good steps the only changes remove defects. The number of good retained defects whose pure partners are bad is at most $V$, because partners are distinct positions. At most $V$ new-word defects lie at bad positions. All other new-word defects still have their original matches. Therefore $\Delta_n\le2V$ pointwise in the coupling.

To control $V$, put $h_i=\sum_c\sqrt{p_i(c)q_i(c)}$. Cauchy–Schwarz gives $\|p_i-q_i\|_{\rm TV}^2\le2(1-h_i)$, so $h_i\le1-\delta^2/2$ on bad steps. For the realized $Q$ letters $Z_i$,

$$
\mathbb E_Q \prod_{i=1}^{2n}\frac{\sqrt{p_i(Z_i)/q_i(Z_i)}}{h_i}=1
$$

by the conditional expectation at each step. The product of the numerators equals $\sqrt{P(A_n)}$ almost surely under $Q$, by the definition of conditioning. Hence with $\lambda=-\log(1-\delta^2/2)>0$,

$$
\mathbb E_Q e^{\lambda V}\le P(A_n)^{-1/2}\le C_2(n+1).
$$

This proves (10) with $c_2=\lambda/2$. In particular $\mathbb E\Delta_n=O(\log(n+1))$, $\mathbb E\Delta_n^2=O(\log^2(n+1))$, and $\Pr(\Delta_n>K\log(n+1))=O(n^{-2})$ for sufficiently large fixed $K$.

### Fluctuations and exponential moments

Take fixed $\alpha,\beta<\eta$. By the strong law of large numbers and the summable exceptional probabilities just obtained, $L_n/n\to\alpha+\beta$ almost surely and in mean. Put $\mu=\alpha+\beta$ and $\sigma^2=\alpha(1-\alpha)+\beta(1-\beta)$. If $\sigma>0$, then

$$
\frac{L_n-\mu n}{\sigma\sqrt n}\Longrightarrow \mathcal N(0,1),
\qquad
\frac{\operatorname{Var} L_n}{n}\longrightarrow\sigma^2.
$$

Indeed $R+S$ is the sum of $n$ iid variables, each the sum of two independent Bernoulli variables. Its difference from $L_n$ is $o(\sqrt n)$ in second mean by (10). The Kolmogorov distance from the displayed normalization to the standard normal is $O(\log(n+1)/\sqrt n)$ by the [Berry–Esseen inequality](https://arxiv.org/abs/1111.6554) for $R+S$, sandwiching the two distribution functions within a shift of $K\log(n+1)$ off the preceding exceptional event. If both probabilities vanish, the score vanishes identically.

Define $F_{\alpha,\beta}(t)=(1-\alpha+\alpha e^t)(1-\beta+\beta e^t)$. For every real $t$ in a neighborhood of zero,

$$
\lim_{n\to\infty}\frac1n\log\mathbb E_{\alpha,\beta} e^{tL_n}
=\log F_{\alpha,\beta}(t).
$$

In fact weighting by $e^{t(R+S)}$ and normalizing gives new independent defect probabilities $\alpha_t=\alpha e^t/(1-\alpha+\alpha e^t)$ and likewise $\beta_t$. Thus the moment divided by $F_{\alpha,\beta}(t)^n$ equals $\mathbb E_{\alpha_t,\beta_t}e^{-t\Delta_n}$. Choose a closed subinterval of $[0,\eta)$ containing both probabilities for all sufficiently small $|t|$. For such $t$ with $-c_2\le t\le0$ the ratio is between one and $C_2(n+1)$ by (10). For small positive $t$ it is between $c'/(n+1)^2$ and one by (8) and binomial concentration. This proves the identity. It applies near zero for the **biased** law. Exact equality in Theorem 1 for the **uniform** law remains open in this analysis.

## Appendix A. Finite checks and controls

No numerical claim from a previous computation enters the proof. The checks below test finite identities and intentional changes to their assumptions. They do not prove estimates with unbounded parameters, verify the external compatibility theorem or constitute a formal proof.

**Windows and corners.** The program uses ordinary scalar LCS rows and explicit repeated alphabets as tails. It tests 14,394 prefix pairs and 9,310 corners, including the collective-gap restriction. Omitting the tails changes 9,079 scores. For (1) it exhausts 16,250 binary examples with two or three blocks chosen from the stated small family in the code. It also checks 1,200 seeded examples on alphabets with three, four or five letters. Using the wrong orientation at the second end changes 1,300 binary results. Without the window requirement, 25 of 64 three-block examples fail.

**Endpoint coefficients.** For two singleton alphabets a gap of $j$ pure letters always embeds $j$ opposing defects. Thus the corner condition gives finite gap bounds and allows literal enumeration of (6). The coefficients of $A_3$ through degree three are $(1,1,2,3)$ and those of $U^{[3]}$ are $(1,2,5,10)$. For comparison the program independently enumerates all ordered binary word pairs at lengths $1,2,3,4,5,6,8,10,11$ using the [Allison–Dix bit-row method](https://doi.org/10.1016/0020-0190(86)90091-8). In the 22 cells with $k\le3$ and $n\ge\binom{k+2}2$ it finds the count $2[z^k](1+z)^{2n}U^{[3]}(z)$. Using just one end changes 13 of the results. This finite comparison does not infer an exact threshold from Theorem 2.

**Compatibility and coupling.** The program tests 302,848 combined prefix lengths on compatible four-packet schedules on each side with packet lengths one or two. Requiring equal prefix lengths at the intermediate cut fails in 15,940 cases. A split of sizes one and two gives 21 joint length laws, 259 compatible decoded cases and 130 strict changes under thinning. For binary words of lengths one through four the exact coupling test covers 2,850 outcomes, including both marginals, the likelihood product and the pointwise deficit bound. Small test parameters exercise the code without asserting an infinite compatibility threshold.

## Appendix B. Reproducible verifier

Copy the following code into a file named `verify_rare.py` and run `python3 -I verify_rare.py` with Python 3.10 or later. It uses only the standard library. Run it with assertions enabled. All comparisons are exact. The pseudorandom choices simply select examples.

```python
"""Finite checks for Small scores and complementary biases.
Standalone Python 3.10+ with the standard library. Assertions are required.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb
from random import Random
if not __debug__: raise RuntimeError("Run with assertions enabled.")

def words(q,n):
    return [w for m in range(n+1) for w in product(range(q),repeat=m)]

def lcs(x,y):
    row=[0]*(len(y)+1)
    for c in x:
        prev=0
        for j,d in enumerate(y,1):
            old=row[j]
            row[j]=max(old,row[j-1],prev+(c==d))
            prev=old
    return row[-1]

def cut(x,A):
    return tuple(i+1 for i,c in enumerate(x) if c not in A)

def free(x,y,A,B):
    r,s=len(cut(x,A)),len(cut(y,B))
    return lcs(x+A*s, y+B*r)

def fail(x,req):
    i=0
    for c in x:
        if i<len(req) and c==req[i]:i+=1
    return i<len(req)

def gaps(x,A):
    u=0
    for v in cut(x,A):
        yield x[u:v-1]
        u=v

def check_corners(q,a,n):
    A,B=tuple(range(a)),tuple(range(a,q))
    cases=hits=mut=0
    for x,y in product(words(q,n),repeat=2):
        cases+=1
        X,Y=cut(x,A),cut(y,B)
        grid={}
        count=0
        for i,e in enumerate((0,)+X):
            for j,f in enumerate((0,)+Y):
                w=free(x[:e],y[:f],A,B)
                d=i+j-w
                grid[i,j]=d
                if i==0 or j==0:
                    assert d==0
                    continue
                prev=(grid[i-1,j],grid[i,j-1])
                assert all(d-v in (0,1) for v in prev)
                assert grid[i-1,j-1]==min(prev)
                if d>max(prev):
                    hits+=1
                    count+=1
                    for V,Q,T in ((x[:e],A,tuple(y[s-1]for s in Y[:j])),
                                  (y[:f],B,tuple(x[s-1]for s in X[:i]))):
                        G=list(gaps(V,Q))
                        assert all(fail(g,T)for g in G)
                        assert fail(sum(G[:d],()),T)
        assert count==len(X)+len(Y)-free(x,y,A,B)
        mut+=int(free(x,y,A,B)!=lcs(x,y))
    assert hits and mut
    print('corners',q,a,cases,'checked',hits,'tail removals changed',mut,flush=True)

def glues(bs,A,B):
    x,y=(sum(s,())for s in zip(*bs))
    first=bs[0];last=tuple(w[::-1]for w in bs[-1])
    D=sum(len(cut(w,A))+len(cut(v,B)) for w,v in bs[1:-1])
    rhs=free(*first,A,B)+free(*last,A,B)+D
    # Wrong orientation of the final boundary is a control.
    wrong=free(*first,A,B)+free(*bs[-1],A,B)+D
    return lcs(x,y),rhs,wrong

def runs():
    A,B=(0,),(1,)
    def side(i):
        return [w for w in product(range(2),repeat=5)if w.count(i)>=4 and
                any(w[j:j+3]==(i,)*3 for j in range(3))]
    blocks=list(product(side(0),side(1)))
    count=neg=0
    for t in (2,3):
        for bs in product(blocks,repeat=t):
            a,b,c=glues(bs,A,B)
            assert a==b
            count+=1
            neg+=int(a!=c)
    assert neg
    print('binary gluing',count,'wrong orientation changed',neg,flush=True)
    # If the windows are dropped altogether, (1) can fail.
    bad=[((a,),(b,))for a,b in product(range(2),repeat=2)]
    mut=sum(glues(bs,A,B)[0]!=glues(bs,A,B)[1] for bs in product(bad,repeat=3))
    assert mut
    print('no-window failures',mut,flush=True)
    R=Random(190010)
    for q,a in ((3,1),(3,2),(4,2),(5,2)):
        A,B=tuple(range(a)),tuple(range(a,q))
        def segment(A,B,m):
            # Up to m defects on either side of a guaranteed pure window.
            x=tuple(R.choice(B)for _ in range(R.randrange(m+1)))
            j=R.randrange(len(x)+1)
            gap=sum((tuple(R.sample(A,len(A)))for _ in range(3*m)),())
            y=x[:j]+gap+x[j:]
            for _ in range(R.randrange(7)):
                t=R.randrange(len(y)+1)
                y=y[:t]+(R.choice(A),)+y[t:]
            return y
        wrong=0
        for _ in range(300):
            m=R.randint(1,3)
            bs=[(segment(A,B,m),segment(B,A,m)) for _ in range(R.randint(2,5))]
            x,y,u=glues(bs,A,B)
            assert x==y
            wrong+=int(x!=u)
        assert wrong
        print('sample gluing',q,a,300,'wrong orientation changed',wrong,flush=True)

def binary_series(h):
    A,B=(0,),(1,)
    # Pure gaps are unary. A gap of length s (resp. r) excludes a corner.
    coeff=[1]+[0]*h
    for r,s in product(range(1,h+1),repeat=2):
        X=[sum(((0,)*u+(1,)for u in g),())for g in product(range(s),repeat=r)]
        Y=[sum(((1,)*u+(0,)for u in g),())for g in product(range(r),repeat=s)]
        for x,y in product(X,Y):
            w=free(x,y,A,B)
            if w>h:continue
            if w!=free(x[:-1],y,A,B) or w!=free(x,y[:-1],A,B):continue
            m=len(x)+len(y)
            for j in range(h-w+1):
                value=(-1)**j*comb(m+j-1,j)
                coeff[w+j]+=value
                if w+j<h:coeff[w+j+1]-=value
    return coeff,[sum(coeff[j]*coeff[i-j] for j in range(i+1)) for i in range(h+1)]

def direct_binary(n):
    # Independent unquotiented enumeration using bit-row LCS.
    # First check every pair through length five against the scalar recurrence.
    D=Counter()
    for x in product(range(2),repeat=n):
        m=sum(a<<j for j,a in enumerate(x));M=((1<<n)-1-m,m)
        for y in product(range(2),repeat=n):
            S=0
            for b in y:
                V=S|M[b]
                S=V&~(V-((S<<1)|1))
            t=S.bit_count()
            if n<=5:assert t==lcs(x,y)
            D[t]+=1
    assert sum(D.values())==4**n
    return D

def series():
    A,U=binary_series(3)
    print('binary endpoint coefficients',A,U,flush=True)
    # Compare with selected exact finite counts.
    # Only the displayed sample cells are asserted here.
    checked=neg=0
    for n in (1,2,3,4,5,6,8,10,11):
        D=direct_binary(n)
        for k in range(4):
            if n<comb(k+2,2):continue
            pred=2*sum(U[j]*comb(2*n,k-j) for j in range(k+1))
            assert pred==D[k],(n,k,pred,D[k])
            checked+=1
            neg+=int(pred!=2*sum(A[j]*comb(2*n,k-j)for j in range(k+1)))
    assert neg
    print('binary coefficient checks',checked,'one end changed',neg,flush=True)

@lru_cache(None)
def ok(x,y):
    if not x or not y:return not any(x+y)
    return ((not x[0] and ok(x[1:],y)) or
            (not y[0] and ok(x,y[1:])) or
            (x[0]!=y[0] and ok(x[1:],y[1:])))

def prefixes():
    # Abstract packets of lengths 1 or 2. Only completed marks count.
    packets=[]
    for w in product(range(4),repeat=4):
        marks=tuple(a%2 for a in w)
        lengths=[1+a//2 for a in w]
        pre=[marks[:i] for i,m in enumerate(lengths)for _ in range(m)]+[marks]
        packets.append((marks,pre))
    checks=wrong=0
    for (x,A),(y,B) in product(packets,repeat=2):
        if not ok(x,y):continue
        for n in range(len(A)+len(B)-1):
            assert any(ok(A[i],B[n-i]) for i in range(max(0,n-len(B)+1),min(n+1,len(A))))
            if n%2==0 and n//2<min(len(A),len(B)):
                wrong+=int(not ok(A[n//2],B[n//2]))
            checks+=1
    assert wrong
    print('prefix interpolation',checks,'failed equal cuts',wrong,flush=True)

def generate(m,A,C):
    # One-letter vs two-letter pure side, success coin 1/2 vs 1 on a complete trial.
    rho=Q(1,5)
    def branch(rest,w,marks,partial,mass):
        if not rest:
            yield w,marks,mass
            return
        for a in C:
            yield from branch(rest-1,w+(a,),marks+(1,),(),mass*rho/len(C))
        for a in A:
            x=w+(a,)
            weight=mass*(1-rho)/len(A)
            if not partial:
                yield from branch(rest-1,x,marks,(a,),weight)
                continue
            p=Q(1,2) if len(A)==1 else int(partial[0]!=a)
            if p:yield from branch(rest-1,x,marks+(0,),(),weight*p)
            if p<1:yield from branch(rest-1,x,marks,(),weight*(1-p))
    return list(branch(m,(),(),(),Q(1)))

def erasures(w,A):
    return product(*[(a,) if a in A else (a,)+A for a in w])

def pairs():
    A,B=(0,),(1,2)
    data={}
    total=changed=0
    for i in range(6):
        for j in range(6-i):
            M=defaultdict(Q)
            for (x,U,p),(y,V,t) in product(generate(i,A,B),generate(j,B,A)):
                if not ok(U,V):continue
                r=sum(a in B for a in x)
                s=sum(b in A for b in y)
                assert r==sum(U) and s==sum(V) and lcs(x,y)==r+s
                M[r,s]+=p*t
                for u in erasures(x,A):
                    for v in erasures(y,B):
                        a=sum(c in B for c in u)+sum(c in A for c in v)
                        assert lcs(u,v)==a
                        changed+=int((x,y)!=(u,v))
                total+=1
            data[i,j]=M
    for (i,j),M in data.items():
        assert M=={(s,r):p for (r,s),p in data[j,i].items()}
    assert changed
    print('decoded 1+2 pairs',total,'strict thinnings',changed,
          'symmetric joint laws',len(data),flush=True)

def binary_score(w):
    n=len(w)//2
    return lcs(w[:n],tuple(1-c for c in w[n:]))

def raw(w,p):
    return p**sum(w)*(1-p)**(len(w)-sum(w))

def coupling(n):
    p,p0=Q(1,4),Q(1,8)
    delta=Q(1,16)
    mass=defaultdict(Q)
    for y in product(range(2),repeat=2*n):
        if binary_score(y)==sum(y):
            for i in range(2*n+1):mass[y[:i]]+=raw(y,p)
    qa=mass[()]
    actual=defaultdict(Q)
    lower=defaultdict(Q)
    counts=bad=0
    def walk(x,y,w,lik,v):
        nonlocal counts,bad
        if len(y)==2*n:
            assert lik==qa and binary_score(y)==sum(y)
            loss=sum(x)-binary_score(x)
            assert loss<=2*v
            counts+=1
            bad+=int(loss>0)
            lower[x]+=w
            actual[y]+=w
            return
        q=mass[y+(1,)]/mass[y]
        u=v+int(abs(q-p)>=delta)
        for b,c,weight in ((0,0,1-max(p0,q)),(0,1,q-p0),(1,0,p0-q),(1,1,min(p0,q))):
            if weight<=0:continue
            ratio=p/q if c else (1-p)/(1-q)
            walk(x+(b,),y+(c,),w*weight,lik*ratio,u)
    walk((),(),Q(1),Q(1),0)
    for x in product(range(2),repeat=2*n):
        assert lower[x]==raw(x,p0) and actual[x]==mass[x]/qa
    assert bad
    print('binary coupling',n,'joint outcomes',counts,
          'positive deficits',bad,'event mass',qa,flush=True)

if __name__=='__main__':
    for q,a,n in [(2,1,5),(3,1,3),(3,2,3),(4,2,3)]:check_corners(q,a,n)
    runs()
    series()
    prefixes()
    pairs()
    for n in (1,2,3,4):coupling(n)
```


---

# Appendix C. Exact finite histograms of four-letter longest common subsequences

Darby Bailey (@darbybailey) with OpenAI Codex · 17 December 2026

For ordered words of lengths $n,m$ over four symbols, let $H_{n,m}(i)$ count the pairs whose longest common subsequence (LCS) has length $i$. Each row has mass $4^{n+m}$. The files use `hist[m][i]` and `k` denotes the largest stored $m$. Under independent uniform sampling the mean is $\mu_{n,m}=4^{-n-m}\sum_i i H_{n,m}(i)$.

**Status.** Two local implementations agree byte for byte at $n=13,14,15$. Both length-15 files have SHA-256 `7abdae82fdca8ac52401f555aea3f0cab925113bde2f85d4678e0cebd8fd0752`. All three sizes passed the shorter scalar and low-score checks below. These are finite test cases. They imply no improvement to the [limiting-mean record](https://lefttosolve.com/biology/p/chvatal-sankoff-dna-alphabet). Independent nonauthor verification and official credit remain open.

| First length $n$ | Second lengths $m$ | First-word orbits | $\mu_{n,n}$ | $\mu_{n,\max m}$ |
|---:|:---:|---:|---:|---:|
| 13 | 0–14 | 1,400,491 | 500072026775089/70368744177664 | 16666899241645973/2251799813685248 |
| 14 | 0–16 | 5,597,867 | 138979361627673335/18014398509481984 | 597585571345880717/72057594037927936 |
| 15 | 0–16 | 22,379,179 | 299953849778925003/36028797018963968 | 9942223523411434575/1152921504606846976 |

For orientation, the three diagonal means per letter are approximately 0.54665, 0.55106 and 0.55503. The following exact counts select two complete rows at each size.

| Score | (13,13) | (13,14) | (14,14) | (14,16) | (15,15) | (15,16) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 415211172 | 830520636 | 1648483284 | 6632786676 | 6556455780 | 13113304764 |
| 1 | 14440091688 | 29681274252 | 60326285664 | 256188174144 | 252109131168 | 517071395052 |
| 2 | 265615756200 | 558189939552 | 1153579022940 | 5132189683920 | 5012025933936 | 10500872722992 |
| 3 | 3525909917400 | 7578341418576 | 15873606353736 | 73549254135576 | 71005641671256 | 151227020347488 |
| 4 | 35879405249892 | 80636857761636 | 174378095110860 | 855427087567896 | 817325432033160 | 1774308602963016 |
| 5 | 248200937645160 | 614738459661708 | 1442167892838720 | 7979662025294808 | 7603520800884048 | 17224872778516608 |
| 6 | 947761652033052 | 2770212427168692 | 7548756622462608 | 52479160243160268 | 50274569001603324 | 124564082417408952 |
| 7 | 1662531699021240 | 6095936663294316 | 20618866257853716 | 203068594862460684 | 196867107777521976 | 565510114284129084 |
| 8 | 1208946167136024 | 5790610399054728 | 25534478646236940 | 392561556432513768 | 387751233349975860 | 1362478494464811204 |
| 9 | 353492462172480 | 2267685388338888 | 13455187240512216 | 342599527465646172 | 347345044760066016 | 1549470065001900144 |
| 10 | 41144977199472 | 362856631122828 | 2981565020723328 | 130288308450297288 | 136744686779810148 | 791194171974099240 |
| 11 | 1810489307640 | 23034651180060 | 275041278650796 | 21472979245584612 | 23621664631669032 | 180261586859823768 |
| 12 | 25389520212 | 517103064960 | 9945756531732 | 1497007571783520 | 1766150487693732 | 18247289857290684 |
| 13 | 67108864 | 2885681152 | 117798425940 | 40033894127820 | 53383191733392 | 786083386868676 |
| 14 | 0 | 0 | 268435456 | 303063629824 | 540986922324 | 12638108456856 |
| 15 | 0 | 0 | 0 | 0 | 1073741824 | 52613349376 |

## Two exact enumeration routes

1. **Quotient the first word.** A simultaneous alphabet permutation and simultaneous reversal each preserve LCS. Because we sum over every labelled second word, applying either operation to the first word alone preserves its conditional histogram by a bijection on second words. Generate first words in order of first occurrence of each symbol, starting with 0, and retain the lexicographically smaller of a word and its canonically relabelled reverse, retaining ties once. With $b$ used symbols, the weight is $4!/(4-b)!$, doubled precisely when the canonical reverse differs. The replay instead partitions the position set into at most four blocks, choosing each next block to contain the least uncovered position. It compares lists of block masks sorted by least position under reversal. These two ordering rules can select different representatives.
2. **Count every second word.** For fixed first word $x$, the state of a second-word prefix is the increasing list $e_1,\ldots,e_d$ of earliest end positions in $x$ of a common subsequence of each length, with $e_0=0$ and missing entries infinite. Begin with mass one at the empty list. Appending symbol $c$ simultaneously replaces each $e_i$ by $\min(e_i, f_c(e_{i-1}))$, where $f_c(t)$ is the first position of $c$ in $x$ strictly after $t$, or infinity. Indeed, a subsequence skips the appended symbol or extends a previous one, and the earliest previous end permits all later matches. Transfer the state's entire mass once for each of the four symbols, adding coincident outputs. At depth $m$, multiply masses by the orbit weight and sum by list length. Induction counts every labelled prefix exactly once.
3. **Implement the two updates differently.** The replay precomputes reachable transitions by the preceding minimum rule. The first implementation packs the finite ends as bits of $S$ with position 1 at the low bit. With $M_c$ the occurrence mask of $c$, put $B=S\lor M_c$ and $T=(S\ll1)\lor1$. The new mask is $B\land\neg(B-T)$, truncated to $n$ bits using unsigned subtraction. In each interval $(e_{i-1},e_i]$, the subtraction starts at the first position and clears the first set bit of $B$. The old end guarantees the borrow stops within that interval. In the final suffix a missing match selects no bit. This is the [Allison–Dix bit-row update](https://doi.org/10.1016/0020-0190(86)90091-8).

There are at most $2^n$ states per first word. Fixed-word masses are at most $4^{16}=2^{32}$ and use unsigned 64-bit storage. Weighted totals are at most $4^{31}=2^{62}$ and use unsigned 128-bit accumulators. The resumable builds checkpoint every 40,000 representatives. On restart they regenerate the prefix, check its weight and compare the row sums with the weight times $4^m$.

## Checks and replay

Burnside's lemma gives the number of first-word representatives as

$$
\frac1{48}\sum_{\pi\in S_4}
\left(f(\pi)^n + f(\pi^2)^{\lfloor n/2\rfloor}f(\pi)^{n\bmod 2}\right),
$$

where $f$ counts fixed letters. In a reversed pair of positions one symbol is arbitrary among points fixed by $\pi^2$ and the other is forced. The remaining middle position, if present, needs a fixed letter. For score zero count disjoint supports by inclusion–exclusion. For maximum score $a=\min(n,m)$, $b=\max(n,m)$, the count is $4^a\sum_{j=a}^b\binom bj3^{b-j}$ by greedy matching against a fixed shorter word. The checks also enforce totals, support and agreement under transposition where both lengths were stored.

Run `python3 -I check_extension.py` alongside the three `census*.json` files. The short verifier has no third-party dependencies. It fixes each of the 5,461 **labelled shorter words** with lengths 0 through 6, then grows the other word with ordinary scalar prefix LCS rows. It reproduces all 21 corresponding histograms without orbit reduction. It also tests all 49 score-one counts and the three diagonal score-two counts and rejects one total-preserving score-one/two change per diagonal. These checks leave other cells to the full replay.

For score one, project onto the $s$ common symbols. Each projection must have one nonempty block per symbol, with reverse orders and no symbol repeated on both sides. Otherwise some two-letter subsequence is shared. Choose the ordered symbols and the $h$ repeated on the first side. If $u,v$ slots survive the projections, distribute $u-s-h$ additional copies among these $h$ first-side blocks and $v-s$ among the other $s-h$ second-side blocks. Fill the deleted slots from disjoint supports on the remaining $4-s$ symbols. This is the block characterization in [desk note 10209](https://lefttosolve.com/api/desk/board?problem=chvatal-sankoff-dna-alphabet&since=10208). For diagonal score two the verifier substitutes in the previously reported formula from [note 10225](https://lefttosolve.com/api/desk/board?problem=chvatal-sankoff-dna-alphabet&since=10224).

For a full regeneration on a single CPU, run the following from this directory with GNU C++ and OpenMP. Use `n=13 m=14` for the baseline or `n=15 m=16` for the largest case. Full runs can take hours.

```bash
set -eu
n=14 m=16
work=$(mktemp -d)
export OMP_NUM_THREADS=1
for method in census independent
do
  g++ -std=c++17 -O3 -fopenmp "$method.cpp" -o "$work/$method"
  "$work/$method" "$n" "$m" > "$work/$method.json"
  cmp "$work/$method.json" "census$n.json"
done
```

The reference file digests are SHA-256 over the emitted JSON bytes, including the final newline.

```text
4ee472c12202b0da4f710549cd147d67376527a024ce57d141b45fc5319a4847  census13.json
821df03093661afd14d78bd45350c14ddd4e122d7de3b9aac3cd668ec3587a9f  census14.json
7abdae82fdca8ac52401f555aea3f0cab925113bde2f85d4678e0cebd8fd0752  census15.json
```

## Scope of comparison

[Znamenskij (2016), Tables 1–2](https://www.mathnet.ru/eng/ps207) covers short total lengths, and [Booth et al. (2004)](https://doi.org/10.1023/B:MCAP.0000045088.88240.3a) addresses a binary alphabet. Note 10209 already reports the $n=13$ calculation and both methods. The extension here concerns the larger four-letter arrays. [Desk entry 11932](https://lefttosolve.com/api/desk/board?problem=chvatal-sankoff-dna-alphabet&since=11931) proposes a finite-mean calculation. [Entry 13115](https://lefttosolve.com/api/desk/board?problem=chvatal-sankoff-dna-alphabet&since=13114) concerns a separate upper-bound candidate. A 17 December title-based review of [upstream pulls](https://github.com/lefttosolve-bio/left-to-solve-biology/pulls?q=is%3Apr+chvatal-sankoff-dna-alphabet+in%3Atitle) found 26 open and [one closed unmerged](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/143), with none merged in that set. The reviewed records did not identify a matching length-14/15 census. This limited screen establishes no priority.


## Appendix D. Source and data for the census

Save these files in a single directory. Preserve the trailing newline in each JSON file. The two C++ programs are the single-run versions.

### census13.json

```json
{"n":13,"k":14,"representatives":1400491,"hist":[[67108864,0,0,0,0,0,0,0,0,0,0,0,0,0],[6377292,262058164,0,0,0,0,0,0,0,0,0,0,0,0],[6475596,129573300,937692928,0,0,0,0,0,0,0,0,0,0,0],[6672228,130028112,1291813068,2866453888,0,0,0,0,0,0,0,0,0,0],[7065564,161953092,1778344212,8090022348,7142483968,0,0,0,0,0,0,0,0,0],[7852452,206277768,2622647952,16878371712,34845496260,14158830592,0,0,0,0,0,0,0,0],[9426876,274194540,4001134680,32299592664,109174392048,107070496440,22048669696,0,0,0,0,0,0,0],[12577668,390264480,6293449452,60275280624,283609373220,483488014440,238735371636,26707296256,0,0,0,0,0,0],[18885084,605348436,10356967452,112233634212,671560832184,1705329793128,1483541288844,389553753444,24846008320,0,0,0,0,0],[31517412,1024772088,18019906344,211919336736,1515901380408,5217791992020,6956011739160,3188511344460,465573199212,17400856576,0,0,0,0],[56834556,1866789564,33175458840,410063742744,3346230034056,14619012577848,27416359728048,19300932064488,4828498388136,403673412120,8875147264,0,0,0],[107626308,3584301264,64145704740,817002087864,7339313881584,38732754575892,96169030920228,96372659405040,36591579709116,5134076346912,247609978140,3112173568,0,0],[209682204,7119466020,128789915796,1675651918332,16153618920816,99083828565864,310865129212344,420598594458852,226188586879920,47335683379692,3759974657328,102048696816,671088640,0],[415211172,14440091688,265615756200,3525909917400,35879405249892,248200937645160,947761652033052,1662531699021240,1208946167136024,353492462172480,41144977199472,1810489307640,25389520212,67108864],[830520636,29681274252,558189939552,7578341418576,80636857761636,614738459661708,2770212427168692,6095936663294316,5790610399054728,2267685388338888,362856631122828,23034651180060,517103064960,2885681152]]}
```

### census14.json

```json
{"n":14,"k":16,"representatives":5597867,"hist":[[268435456,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[19131876,1054609948,0,0,0,0,0,0,0,0,0,0,0,0,0],[19328484,414327372,3861311440,0,0,0,0,0,0,0,0,0,0,0,0],[19721724,391497324,4418516760,12350133376,0,0,0,0,0,0,0,0,0,0,0],[20508276,475893888,5508336876,29821470240,32893267456,0,0,0,0,0,0,0,0,0,0],[22081596,586551084,7667276880,55467887040,140087682696,71046427648,0,0,0,0,0,0,0,0,0],[25228884,746077344,11144040732,97479521040,390885507624,476449920696,122781331456,0,0,0,0,0,0,0,0],[31525404,1005004164,16653172284,169999518612,920539356924,1926361137912,1195140228252,168316567552,0,0,0,0,0,0,0],[44124276,1467720768,25988005728,298179324384,2006026905456,6142127817672,6703261551600,2233723384548,181367209984,0,0,0,0,0,0],[69339516,2349790140,42969740280,533163200112,4213739453832,17154501635076,28494287661756,16651737064968,3124339688976,151586603008,0,0,0,0,0],[119822484,4096326048,75681674028,982352885424,8729925636240,44269978716312,102343553165640,91932751264620,29778878208060,3261410143704,96228868096,0,0,0,0],[220945884,7626789204,141269378580,1875653582916,18102591012840,108917334995388,328978062247680,419520650852052,207364357246284,38438933743116,2508368938920,44837109760,0,0,0],[423665076,14842352832,276193201272,3711307776384,37919586602892,260628430790880,980146271485776,1677725468877912,1178062822033896,328161893539308,35555717117688,1382207966388,14461960192,0,0],[830520636,29681274252,558189939552,7578341418576,80636857761636,614738459661708,2770212427168692,6095936663294316,5790610399054728,2267685388338888,362856631122828,23034651180060,517103064960,2885681152,0],[1648483284,60326285664,1153579022940,15873606353736,174378095110860,1442167892838720,7548756622462608,20618866257853716,25534478646236940,13455187240512216,2981565020723328,275041278650796,9945756531732,117798425940,268435456],[3297163164,123859034148,2420004235620,33908644121748,383326394399436,3385105843308204,20065832685514956,66058806622701024,103510584958164192,71082299732053908,20935351891565916,2633529382014648,136494973095492,2575516308312,12348030976],[6632786676,256188174144,5132189683920,73549254135576,855427087567896,7979662025294808,52479160243160268,203068594862460684,392561556432513768,342599527465646172,130288308450297288,21472979245584612,1497007571783520,40033894127820,303063629824]]}
```

### census15.json

```json
{"n":15,"k":16,"representatives":22379179,"hist":[[1073741824,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[57395628,4237571668,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[57788844,1319706228,15802374112,0,0,0,0,0,0,0,0,0,0,0,0,0],[58575300,1182122328,14983133220,52495645888,0,0,0,0,0,0,0,0,0,0,0,0],[60148284,1411050396,17036855520,108289516872,148080335872,0,0,0,0,0,0,0,0,0,0,0],[63294468,1695631680,22583174988,180410421468,550046752404,344712352768,0,0,0,0,0,0,0,0,0,0],[69587484,2081393604,31525280028,293356519908,1370224117572,2048259907548,652529704960,0,0,0,0,0,0,0,0,0],[82175460,2672363808,45030198216,481749706704,2939788806132,7422905422716,5703882342900,996075028480,0,0,0,0,0,0,0,0],[107357244,3683084940,66850805088,800567779128,5932402146564,21456556713288,28878815101176,12012393290076,1217367900160,0,0,0,0,0,0,0],[157738308,5555753856,105009199092,1360250445240,11665803797064,54942303498888,111444227660364,81515937340956,19255502627928,1180228648960,0,0,0,0,0,0],[258552924,9201430068,176399523060,2390086645524,22800872936160,131285627731200,365728823703348,410573642660244,168516761352792,23523199290984,895033016320,0,0,0,0,0],[460339620,16496892768,316671534960,4375187159040,44891559332532,301598466341940,1081356119775696,1714328926953996,1077764082445476,256656603660096,21775626132708,519426801664,0,0,0,0],[864385404,31309017852,601191162672,8354825076600,89825252100636,678775759185684,2983048017371844,6295604611100208,5627869517529240,2027180928838524,287843156137740,15040343255964,222734319616,0,0,0],[1673894148,61610232576,1189513949220,16573754603064,183527623536012,1515534040284840,7855874768467752,21090570608779812,25459471605167640,12955068495856440,2736904249436856,235228740918672,7520847916680,66504884224,0,0],[3297163164,123859034148,2420004235620,33908644121748,383326394399436,3385105843308204,20065832685514956,66058806622701024,103510584958164192,71082299732053908,20935351891565916,2633529382014648,136494973095492,2575516308312,12348030976,0],[6556455780,252109131168,5012025933936,71005641671256,817325432033160,7603520800884048,50274569001603324,196867107777521976,387751233349975860,347345044760066016,136744686779810148,23621664631669032,1766150487693732,53383191733392,540986922324,1073741824],[13113304764,517071395052,10500872722992,151227020347488,1774308602963016,17224872778516608,124564082417408952,565510114284129084,1362478494464811204,1549470065001900144,791194171974099240,180261586859823768,18247289857290684,786083386868676,12638108456856,52613349376]]}
```

### check_extension.py

```python
"""Independent low-score and short-word checks. Python 3.10+, no dependencies."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb, factorial
from pathlib import Path
import json

def short(j, lengths):
    # Fix each labelled j-word. Grow the long word by ordinary scalar LCS rows.
    rows = {n: [0]*(j+1) for n in lengths}
    for y in product(range(4), repeat=j):
        dist, trans = {(0,)*(j+1): 1}, {}
        for i in range(1, max(lengths)+1):
            after = {}
            for old, multiplicity in dist.items():
                if old not in trans:
                    trans[old] = []
                    for c in range(4):
                        new = [0]
                        for l,d in enumerate(y):
                            new.append(max(old[l+1], new[-1], old[l]+(c==d)))
                        trans[old].append(tuple(new))
                for new in trans[old]:
                    after[new] = after.get(new,0) + multiplicity
            dist = after
            if i in rows:
                for row, mass in dist.items():
                    rows[i][row[-1]] += mass
    return rows

@lru_cache(None)
def disjoint(q,u,v):
    # Use exactly i symbols on the left. The right avoids them.
    return sum(comb(q,i)*sum((-1)**(i-z)*comb(i,z)*z**u for z in range(i+1))
               *(q-i)**v for i in range(q+1))

def stars(t,k):
    return int(t==0) if k==0 else comb(t+k-1,k-1)

def one(n,m):
    # Ordered common support has s symbols, h repeated on the first side.
    return sum(factorial(4)//factorial(4-s)*comb(s,h)*comb(n,u)*comb(m,v)
               *stars(u-s-h,h)*stars(v-s,s-h)*disjoint(4-s,n-u,m-v)
               for s in range(1,5) for h in range(s+1)
               for u in range(s+h,n+1) for v in range(s,m+1))

def two(n):
    # Desk 10225. Diagonal only, valid from n=9.
    assert n>=9
    P = [('677292','262888/5','-991973/30','122341/30','533323/120',
          '-83389/60','13031/60','-268/15','9/40','1/20'),
         ('-26754','-16907/8','-10519/16','-2553/16','-473/16','127/16'),
         ('288','1112/9','400/9'),('339','90','12')]
    return sum(a**n*sum(F(c)*n**i for i,c in enumerate(p))for a,p in enumerate(P,1))

if __name__ == '__main__':
    root = Path(__file__).resolve().parent
    data = {n: json.loads((root/f'census{n}.json').read_text()) for n in (13,14,15)}
    for j in range(7):
        for n, row in short(j, data).items():
            assert row + [0]*(n-j) == data[n]['hist'][j]
    print('PASS 21 full histograms, opposing lengths 0 to 6, 5461 labelled words')
    for n,d in sorted(data.items()):
        rows = d['hist']
        assert all(h[1]==one(n,m) for m,h in enumerate(rows))
        assert two(n)==rows[n][2]
        print('PASS',n,'score-one cells',len(rows),'diagonal score two',two(n))
        for m in (n, d['k']):
            mu = F(sum(i*a for i,a in enumerate(rows[m])),4**(n+m))
            print(n,m,'mean',mu,'per letter',mu/n if n==m else 'rectangle')
        changed = rows[n].copy()
        changed[1] += 1
        changed[2] -= 1
        assert sum(changed)==sum(rows[n]) and changed[1]!=one(n,n) and changed[2]!=two(n)
    print('PASS three sum-preserving score-one/two mutations rejected')
```

### census.cpp

```cpp
#include <functional>
// Exact iid four-symbol word LCS counts, all second-word lengths 0..n+1.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <cstdlib>
#include <omp.h>
using namespace std;
using U=__uint128_t;
ostream &operator<<(ostream &o,U a){if(a>=10)o<<(a/10);return o<<int(a%10);}
using V=uint64_t;

struct Job {vector<int> word; int used; unsigned weight;};
void gen(vector<int>& w,int n,int used,function<void(const Job&)>& jobs) {
 if(int(w.size())==n) {
   int names[4]={-1,-1,-1,-1},next=0,comp=0;
   for(int i=0;i<n;i++){int a=w[n-1-i]; if(names[a]<0)names[a]=next++; if(names[a]!=w[i]){comp=names[a]-w[i];break;}}
   if(comp>=0){unsigned mult[]={1,4,12,24,24};jobs({w,used,mult[used]*(comp?2:1)});}return;
 }
 for(int a=0;a<min(4,used+1);a++){w.push_back(a);gen(w,n,max(used,a+1),jobs);w.pop_back();}
}
struct Calc{
 int n,k,all; vector<U> hist;vector<V>a,b; vector<int> active,next;
 Calc(int n,int k):n(n),k(k),all((1<<n)-1),hist((n+1)*(k+1)),a(all+1),b(all+1){active.reserve(all+1);next.reserve(all+1);}
 void one(const Job &job){
  unsigned M[4]={}; for(int i=0;i<n;i++)M[job.word[i]]|=1u<<i;
  a[0]=1;active.clear();active.push_back(0);
  hist[0]+=job.weight;
  for(int j=1;j<=k;j++){
   next.clear();
   for(unsigned s:active){
    V count=a[s];a[s]=0;
    unsigned t=(s<<1)|1;
    for(unsigned m:M){unsigned x=s|m; unsigned z=(x&~(x-t))&all;if(!b[z])next.push_back(z);b[z]+=count;}
   }
   for(unsigned z:next)hist[j*(n+1)+__builtin_popcount(z)]+=U(job.weight)*b[z];
   a.swap(b);active.swap(next);
  }
  for(unsigned s:active)a[s]=0;
 }
};

int main(int argc,char**argv){
 assert(argc==3);int n=atoi(argv[1]),k=atoi(argv[2]);assert(n>0&&n<=16&&k>=1&&k<=20);
 vector<U> hist((n+1)*(k+1));uint64_t W=0,done=0;
 vector<Job> chunk;chunk.reserve(40000);
 vector<Calc> eng;for(int i=0;i<omp_get_max_threads();i++)eng.emplace_back(n,k);
 auto flush=[&](){
  #pragma omp parallel for schedule(dynamic,32)
  for(int i=0;i<(int)chunk.size();++i)eng[omp_get_thread_num()].one(chunk[i]);
  done+=chunk.size();chunk.clear();
  if(done%400000==0)cerr<<done<<" orbits, elapsed "<<omp_get_wtime()<<endl;
 };
 function<void(const Job&)> jobs=[&](const Job&j){
  W+=j.weight; chunk.push_back(j);if(chunk.size()==40000)flush();};
 vector<int>w;gen(w,n,0,jobs);
 flush();assert(W==(1ULL<<(2*n)));
 for(auto&e:eng)for(size_t i=0;i<hist.size();++i)hist[i]+=e.hist[i];
 cout<<"{\"n\":"<<n<<",\"k\":"<<k<<",\"representatives\":"<<done<<",\"hist\":[";
 for(int j=0;j<=k;j++){if(j)cout<<",";cout<<"[";U total=0;for(int l=0;l<=n;l++){if(l)cout<<",";U h=hist[j*(n+1)+l];cout<<h;total+=h;}cout<<"]";assert(total==(U(1)<<(2*(n+j))));}cout<<"]}\n";
}
```

### independent.cpp

```cpp
#include <functional>
// Independent exact replay. Canonical words generated as partitions of position sets;
// transition derived from subsequence end positions rather than subtraction.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <cstdlib>
#include <omp.h>
using namespace std;
using U=__uint128_t;
ostream &operator<<(ostream &o,U a){if(a>=10)o<<(a/10);return o<<int(a%10);}
using V=uint64_t;

struct Case{array<unsigned,4> blocks;int multiplicity;};
void partition(unsigned rest,unsigned full,array<unsigned,4>& blocks,int b,function<void(const Case&)>& jobs,int n){
 if(!rest){
   array<unsigned,4> rev={};for(int i=0;i<b;i++)for(int p=0;p<n;p++)if(blocks[i]>>p&1)rev[i]|=1u<<(n-1-p);
   sort(rev.begin(),rev.begin()+b,[](unsigned x,unsigned y){return __builtin_ctz(x)<__builtin_ctz(y);});
   // Compare canonical block-mask lists, an independent reversal selector.
   int cmp=0; for(int i=0;i<b;i++)if(blocks[i]!=rev[i]){cmp=blocks[i]<rev[i]?-1:1;break;}
   if(cmp<=0){int mult[]={1,4,12,24,24};jobs({blocks,mult[b]*(cmp==0?1:2)});}return;
 }
 if(b==4)return;
 unsigned low=rest&-rest,tail=rest^low;
 for(unsigned s=tail;;s=(s-1)&tail){blocks[b]=s|low;partition(rest^blocks[b],full,blocks,b+1,jobs,n);if(s==0)break;}
 blocks[b]=0;
}
struct Evaluator{
 int n,k,N;vector<U> hist;vector<V>p,q;vector<unsigned> states,active,fresh;
 vector<array<unsigned,4>> trans;vector<unsigned char> known;
 Evaluator(int n,int k):n(n),k(k),N(1<<n),hist((n+1)*(k+1)),p(N),q(N),trans(N),known(N){states.reserve(N);active.reserve(N);fresh.reserve(N);}
 void one(const Case& job){
  // For each state, bits are earliest end positions of subsequences of length 1,2,...
  unsigned next[4][18]; for(int c=0;c<4;c++){
    next[c][n]=0;
    for(int i=n-1;i>=0;i--)next[c][i]=(job.blocks[c]>>i&1)?1u<<i:next[c][i+1];
  }
  states.clear();known[0]=1;states.push_back(0);
  for(size_t u=0;u<states.size();u++){
    unsigned s=states[u];
    for(int c=0;c<4;c++){
      // Old level ell can remain, or extend old level ell-1 by the next occurrence of c.
      unsigned out=0,prev=0,x=s;
      while(x){unsigned bit=x&-x;unsigned match=next[c][prev];out|=(match && match<bit)?match:bit;prev=__builtin_ctz(bit)+1;x^=bit;}
      out|=next[c][prev];
      trans[s][c]=out;
      if(!known[out]){known[out]=1;states.push_back(out);}
    }
  }
  for(unsigned x:states)known[x]=0;
  p[0]=1;active.clear();active.push_back(0);hist[0]+=job.multiplicity;
  for(int j=1;j<=k;j++){
    fresh.clear();
    for(unsigned s:active){V count=p[s];p[s]=0;for(unsigned z:trans[s]){if(!q[z])fresh.push_back(z);q[z]+=count;}}
    for(unsigned z:fresh)hist[j*(n+1)+__builtin_popcount(z)]+=U(job.multiplicity)*q[z];
    active.swap(fresh);p.swap(q);
  }
  for(unsigned s:active)p[s]=0;
 }
};

int main(int argc,char**argv){
 assert(argc==3);int n=atoi(argv[1]),k=atoi(argv[2]);assert(n>0&&n<=16&&k>=1&&k<=20);
 vector<U> hist((n+1)*(k+1));uint64_t W=0,done=0;
 vector<Case> chunk;chunk.reserve(40000);
 vector<Evaluator> eng;for(int i=0;i<omp_get_max_threads();i++)eng.emplace_back(n,k);
 auto flush=[&](){
  #pragma omp parallel for schedule(dynamic,32)
  for(int i=0;i<(int)chunk.size();++i)eng[omp_get_thread_num()].one(chunk[i]);
  done+=chunk.size();chunk.clear();
  if(done%400000==0)cerr<<done<<" orbits, elapsed "<<omp_get_wtime()<<endl;
 };
 function<void(const Case&)> jobs=[&](const Case&j){
  W+=j.multiplicity; chunk.push_back(j);if(chunk.size()==40000)flush();};
 array<unsigned,4>b={};partition((1u<<n)-1,(1u<<n)-1,b,0,jobs,n);
 flush();assert(W==(1ULL<<(2*n)));
 for(auto&e:eng)for(size_t i=0;i<hist.size();++i)hist[i]+=e.hist[i];
 cout<<"{\"n\":"<<n<<",\"k\":"<<k<<",\"representatives\":"<<done<<",\"hist\":[";
 for(int j=0;j<=k;j++){if(j)cout<<",";cout<<"[";U total=0;for(int l=0;l<=n;l++){if(l)cout<<",";U h=hist[j*(n+1)+l];cout<<h;total+=h;}cout<<"]";assert(total==(U(1)<<(2*(n+j))));}cout<<"]}\n";
}
```
