# A distance potential for Random-Edge on abstract cubes

Darby Bailey with OpenAI Codex (GPT-6) · 17 December 2026

## Statement and scope

Orient the edges of a Boolean cube acyclically with exactly one sink on each nonempty face, including the whole cube. Start at any vertex. At each step choose uniformly among its outgoing edges until the sink is reached. The following computer-assisted bound is proposed for independent mathematical review.

**Theorem.** In dimension $n\ge0$, the expected number of edges traversed is at most $(83/50)^n$.

This concerns the unrestricted acyclic unique-sink orientation (AUSO) problem. It is a uniform upper estimate with leading factor one. It leaves the subexponential question open. For asymptotic estimates see especially the stronger second bound of [PR 696](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/696). This note is a proof and replay proposal. The board's settlement route requires a reviewed Lean statement and a formal proof.

### Relation to earlier work

Hansen, Paterson and Zwick ([SODA 2014](https://doi.org/10.1137/1.9781611973402.65)) address the upper bound. See Hansen and Zwick ([ICALP 2016](https://doi.org/10.4230/LIPIcs.ICALP.2016.51)) for a lower bound and [their October 2026 preprint](https://arxiv.org/abs/2610.22546) for related algorithms.

The immediate starting point is jamesl34j's [PR 696 at 546db78](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/696/commits/546db78e46fca4ca80dab7a91c63cfd7e0efbd16), which reports $1.729^n$ uniformly and $O(n(5/4)^n)$, and the companion [PR 690](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/690). These build on the statement of [PR 12](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/12), the cube arguments in [441](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/441) and [447](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/447), and the entropy and transport ideas of tgg6956g2z-bot and UplinkDimitri. See [the public desk](https://lefttosolve.com/api/desk/board?problem=random-edge-auso-semismooth-fitness-landscape), especially notes 7388, 7391, 9586, 11228, 11255, 12965, 13022 and 13023. See also [PR 1067](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1067) on dimension four.

The topological probability sweep and suffix-label entropy argument come from that line of work. Our main change is to exploit distances between occupied vertices, with a spline in the single-vertex mass and a certified stopping test over short prefixes. The large-dimension calculation is included to make the combination auditable without importing a Lean result. This estimate uses no periodicity or layering assumption.

## 1. Cube facts

In a face of dimension $n$ write $d_i$ for the outdegree of vertex $i$ in that face. Counting $k$-faces by their sinks gives

$$
 \sum_i {n-d_i\choose k}={n\choose k}2^{n-k}.
$$

Triangular inversion, or collecting coefficients of $(1+z)^{n-d_i}$, gives exactly $\binom nd$ vertices of outdegree $d$. In particular every face has a unique source. Every vertex in a finite acyclic graph can be reached from some source and can reach some sink.

Take any topological order. In the face spanned at $i$ by its incoming coordinates, all vertices other than $i$ precede it, since $i$ is the unique sink of this face. In the face spanned by its outgoing coordinates, all others follow it. We use both necessary conditions, allowing the search to include prefixes with no valid completion.

## 2. Cost of processing one vertex

Process vertices in topological order from a distribution initially concentrated at the chosen start. The mass $q$ at a nonsink when processed is the probability of a visit. Add $q$ to a running reward and send $q/d$ to each of the $d$ successors along edges. The sink is last, absorbs unit mass and earns nothing.

For dimensions up to six use Hamming distance $\delta$, $z_+=\max(z,0)$ and

$$
\begin{aligned}
1000 F(z)={}&3618z^2-516(z-1/20)_+^2-571(z-5/20)_+^2\\
 &-467(z-9/20)_+^2-2793(z-11/20)_+^2-370(z-12/20)_+^2,\\
(K_1,\ldots,K_6)={}&(1365,0,-620,-993,-1241,-1489),\\
\Phi(p)={}&\sum_i F(p_i)+10^{-3}\sum_{i<j}K_{\delta(i,j)}p_i p_j.
\end{aligned}
$$

Let $y$ be the total pre-transfer mass on recipients. The derivative $F'$ is concave since $F''$ is piecewise constant and nonincreasing. Thus $z\mapsto F(z+q/d)-F(z)$ is concave. Jensen bounds the combined increment on recipients by $d(F((y+q)/d)-F(y/d))$.

All other neighbors have already been processed. Distinct recipients have distance two, whose coefficient is zero. Removing the sender's interactions with the recipients costs $-1365qy/1000$. Translate the sender to zero and put outgoing axes first. For a nonrecipient $v$ at distance at least two, the kernel change against its mass is at most $q u_d/(1000d)$, where

$$
u_d =\max_{\substack{d\le n\le6,\ v\in\{0,1\}^n\\|v|\ge2}}
\sum_{j=1}^d(K_{|v\oplus e_j|}-K_{|v|}).
$$

The six values are $1365,2730,2110,1492,1244,1488$. Consequently

$$
q+\Delta\Phi \le q-F(q)+d\left(F((q+y)/d)-F(y/d)\right)
 -\frac{1365 q y}{1000}+\frac{u_d q(1-q-y)}{1000d}
 \le \frac{C_d}{10^6},
$$

where $(C_1,\ldots,C_6)=(1024420,531281,265365,170755,137680,131557)$ and $C_0=0$.

Appendix A checks the second inequality throughout $q,y\ge0,\ q+y\le1$. All break lines are among the grid lines $20q,20y,20(q+y)\in\mathbb Z$, understood as three families. On a grid triangle the expression is quadratic. Its six degree-two Bernstein coefficients are its three corner values and, for each edge, twice the midpoint value minus the mean of the endpoint values. In barycentric coordinates the associated weights are the three squares and twice the three pair products, nonnegative and summing to one. Subdivide into four similar triangles whenever the coefficient test is inconclusive. The deepest subdivision used was eight. Decreasing each charge in turn by one millionth yields a violating point. Explicit witnesses for the six decrements, in increasing degree, are the following $(q,y)$ numerators over 10,000. Substitution in the displayed two-variable expression suffices to check them.

$$(8510,85),\ (4364,3479),\ (3222,1497),\ (2548,153),\ (2278,0),\ (2178,0).$$

## 3. Certifying all starts by prefixes

The initial and final potentials are $F(1)$. With accumulated reward $W$, current mass vector $p$ and unprocessed charge $R$ in millionths, an upper bound on the whole walk is

$$
 W+\Phi(p)-F(1)+R/10^6.
$$

This follows by telescoping §2 over the remaining nonsinks. Initially $R=\sum_{d=1}^n\binom nd C_d$. Subtract the charge for each processed vertex, regardless of the mass present. For a start yet to be processed, the bound is simply $R/10^6$.

Use target $L=\lfloor 10^6(83/50)^n\rfloor$. Appendix B traverses only prefixes for which some start still needs checking. It retains old starts whose upper bound exceeds $L/10^6$, and creates a fresh start at the next vertex only if the previous $R>L$. It continues if there is a retained start or the new $R>L$. At a sink there is no additional reward. The traversal for $2\le n\le6$ never needs to process a sink. An assertion would stop the program if it did. Dimensions zero and one are immediate.

### Why the prefix reductions preserve coverage

Translate the unique source to zero. Among all permutations of axes and all topological orders of a fixed orientation so translated, choose a lexicographically first sequence under the vertex order (Hamming weight, integer value).

* After the source, any next vertex has an earlier neighbor. It can therefore introduce at most one coordinate not previously seen. If this happens, exchanging unused coordinates shows that it uses the lowest unused position. Thus, when $k$ coordinates have been used, the next integer must be less than $2^{k+1}$.
* A candidate cannot be smaller than any earlier vertex strictly after its last earlier neighbor. It could otherwise be moved in front of that vertex across nonneighbors by consecutive adjacent swaps in the sequence. Such swaps preserve the orientation and topological order. The earlier portion stays fixed and the sequence decreases. In the program the set named `wait` gains all vertices smaller than the processed vertex, then loses its still unprocessed neighbors.
* The two tests on coordinate faces are the necessary conditions of §1. The available vertices are precisely the unprocessed vertices with at least one earlier neighbor after the initial step.

This argument needs only the existence of one retained representative. It does not assume that every remaining prefix can extend to an AUSO. Relabeling preserves the transition probabilities, and we consider every start on the selected order.

### Integer accounting

The denominator $D$ starts at 20 and is multiplied by $d$ at each nonzero transfer. The density and reward numerators scale with it. The quantity `head` is $10^6D^2(W+\Phi(p)-F(1))$. The comparison is with $(L-R)D^2$. The code recomputes the full potential and verifies total mass after each positive transfer. A zero transfer leaves all quantities except $R$ unchanged.

Keep assertions enabled. Recursion checks depth at most 20. At entry $D<10^{14}$. Thus the next denominator at most $6D$ and the scaled reward at most $21\cdot 6D$ fit in signed 64 bits before checking the new denominator. The absolute inner distance sum is at most $1489D$. The absolute univariate sum is bounded by $8335D^2$ using the sum of absolute spline coefficients. All scaled potential and comparison expressions are below $10^{36}$ in absolute value, inside signed 128 bits. The mask shifts have indices from 0 through 63. The dimension-six run visited 38,688,591 prefix nodes, with the last calls at depth 17.

## 4. Entropy for the remaining dimensions

Write the nonsinks in topological order $1,\ldots,m$ with sink $*$ last. A sink start is trivial. For a nonsink start $s$, let $w_i$ be the visit probability divided by $d_i$. Thus $w_i$ is the flow on each edge out of $i$. For any real function $f$ on vertices, flow conservation gives

$$
 \sum_{i\to j}w_i(f_j-f_i)=f_*-f_s,\qquad
 E=\sum_i d_iw_i.
$$

Here $E$ denotes the expected number of steps from this start. Use natural logarithms, with $0\ln0=0$. Choose $t>0$ and put

$$
 \beta=t\ln(1+1/t),\qquad c=\ln(1+t)+\beta(1-\ln t),\qquad
 x_i=w_i/\beta,\qquad P_i=\prod_{a\le i}(1+x_a),\quad P_0=1.
$$

### Suffix distributions

For each $l=1,\ldots,m$ put mass $P_{l-1}x_i/P_i$ on nonsink $i\ge l$, zero on earlier vertices, and $P_{l-1}/P_m$ at the sink. These are probability distributions by telescoping $x_i/P_i=1/P_{i-1}-1/P_i$. Take their weighted sum with weights $\lambda_1=1+x_1$ and $\lambda_l=x_l$ for $l>1$. Since $\sum_{l\le i}\lambda_lP_{l-1}=P_i$, the aggregate masses are $x_i$ and 1 respectively.

For a probability distribution $a$ on the cube,

$$
 H(a)=-\sum_i a_i\ln a_i \ \ge\ \sum_{i\to j} h(a_i,a_j),\quad
 h(A,B)=(A+B)\ln(A+B)-A\ln A-B\ln B .
$$

Indeed the entropy chain rule conditions each bit on earlier bits. Further conditioning each on all the other bits can only decrease the sum. The two endpoints of each edge are the two choices of the remaining bit.

The function $z\mapsto h(1,\exp z)$ is convex. Its second derivative at $z=\ln t$ equals $t(\ln(1+1/t)-1/(1+t))>0$. The tangent there gives $h(A,B)\ge A(c+\beta\ln(B/A))$ for positive $A,B$. Every outgoing neighbor of a positive-mass nonsink has positive mass in the same suffix. For a zero-mass tail the edge contributes zero. Use $f_i=\ln(x_i/P_i)$ on visited vertices, any finite values on unvisited nonsinks, and $f_*=-\ln P_m$. The log ratio on each charged edge is $f_j-f_i$ independently of $l$.

Weighting and summing, the lower bound on the entropy sum becomes $c\sum_i d_ix_i+f_*-f_s$. Its exact value is

$$
 \sum_i x_i\ln(P_i/x_i)+\ln P_m-\sum_l\lambda_l\ln P_{l-1}
 =\sum_i\big((1+x_i)\ln(1+x_i)-x_i\ln x_i\big).
$$

The normalization term is essential. It equals $\sum_i x_i\ln P_{i-1}$. Also $P_{s-1}=1$ and $x_s=1/(\beta d_s)$, so $f_s=-\ln(1+\beta d_s)$. With $B(x)=(2+x)\ln(1+x)-x\ln x$ we get

$$
 \sum_i \big(B(x_i)-c d_ix_i\big)\ \ge\ \ln(1+\beta d_s). \tag{1}
$$

### From (1) to numerical inequalities

Choose $\theta>0$. Since $B'(x)=\ln(1+1/x)+1/(1+x)$ is decreasing, use its supporting tangent at $X_d>0$ and $0\le x_i\le1/(\beta d_i)$. An upper bound on $B(x_i)-(c-\theta)d_ix_i$ for outdegree $d$ is

$$
 R_d=2\ln(1+X_d)-\frac{X_d}{1+X_d}
 +\frac{\max\{0,\ln(1+1/X_d)+1/(1+X_d)-(c-\theta)d\}}{\beta d}.
$$

It follows that

$$
 E\le\frac{\beta}{\theta}
 \left(\sum_{d=1}^n\binom nd R_d-\ln(1+\beta d_s)\right). \tag{2}
$$

In fact, we may omit charges for known unvisited vertices, since their actual contribution is zero. For dimensions 8–10 even dropping the starting logarithm suffices. For dimension 7 use a deduction of $\ln(1+2\beta)$. If $d_s\ge2$ this is immediate. If $d_s=1$, the six-dimensional incoming face has six vertices of face-outdegree one, all preceding the start. Their full degrees are one or two. In Appendix C the rounded-up charges for these six vertices together with the smaller start logarithm cover the deduction. This argument omits six **rounded** charges in the exceptional case, without needing lower bounds on the exact $R_d$.

| Dimension | $t$ | $\theta$ | Upper bound rounded up |
|---|---:|---:|---:|
| 7 | .464 | .406 | 34.571162 |
| 8 | .492 | .384 | 50.893461 |
| 9 | .520 | .362 | 71.729288 |
| 10 | .547 | .342 | 99.763565 |

For $n\ge11$ take $t=1,\theta=\ln(8/5),X_d=4(2/5)^d$. Now $\beta=\ln 2$ and $c=\ln4$. The tangent slope after subtracting the linear term is

$$
 \ln((1+X_d)/4)+1/(1+X_d)\le\ln(13/20)+5/13<0
$$

by monotonicity in $X_d\le8/5$. Also $2\ln(1+X)-X/(1+X)\le X$ since its derivative is at most one and it vanishes at zero. Hence

$$
 E\le\frac{4\ln 2}{\ln(8/5)}(7/5)^n<(83/50)^n
$$

by checking the ratio at 11. Together with the prefix certificate this proves the proposed bound.

## 5. Reproduction and checks

Save the next three code blocks separately in order. Use Python 3.11 or later with assertions enabled for A and C. Compile B with GCC or Clang supporting signed 128-bit integers and C++20, for example with the command below. No external packages or network are required.

    python3 -I triangles.py
    g++ -O3 -std=c++20 other.cpp -o sweep
    ./sweep
    python3 -I rational.py

Appendix C bounds binary logarithms by normalizing the mantissa to $[1,2]$, then extracting 64 digits by repeated squaring. Each integer lower and upper mantissa is rounded outwards in units of $2^{-192}$. Each threshold decision is certified on the whole interval. For the conversion to natural logs, use $\ln2=2\sum_{j\ge1,\ j\text{ odd}}3^{-j}/j$. The tail after the term with $j=51$ is at most $2\cdot3^{-53}/(53(1-1/9))<10^{-25}$. All binary logarithms in this computation have absolute value below 100. The $10^{-16}$ allowance covers both the last binary digit and the $10^{-22}$ uncertainty in $\ln2$. All parameters $t$ used are at most one, so the lower rounding of $c$ is conservative.

We also checked the step costs by enumerating vertices and stationary points on polynomial cells, and the prefix bound in a separate implementation with integer order on vertices and downward-rounded mass plus a bound on lost mass. A separate logarithm calculation used the odd series with interval scaling. These are local cross-checks. External replication and formal verification remain outstanding.

### A. Step inequalities

~~~python
"""Second step-cost verification by triangular Bernstein subdivision over a fixed grid."""
from itertools import combinations
from math import comb
cost=(0,1024420,531281,265365,170755,137680,131557)
K=(0,1365,0,-620,-993,-1241,-1489)
def kernel(d):
 # Relax even the unprocessed-vertex restriction
 u=-100000
 for n in range(d,7):
  for v in range(1,1<<n):
   l=v.bit_count()
   if l==1:continue
   u=max(u,sum(K[(v^1<<j).bit_count()]-K[l]for j in range(d)))
 return u
def F(x,t):
 return 3618*x*x-sum(c*max(0,x-b*t)**2 for b,c in [(1,516),(5,571),(9,467),(11,2793),(12,370)])
def audit(d,cap):
 u=kernel(d)
 # q=i/m, y=j/m, m=20h. Evaluate the upper bound times 1000*d*m^2.
 def score(h,a):
  i,j=a;m=20*h
  return 1000*d*i*m - d*F(i,h)+F(i+j,d*h)-F(j,d*h) + i*((m-i-j)*u-1365*d*j)
 calls=[0]*17
 def tri(h,a,b,c,k):
  assert k<17;calls[k]+=1
  v=(a,b,c);lim=cap*d*(20*h)**2
  f=[score(h,w)for w in v]
  assert max(f)*1000<=lim
  mid=[];ok=True
  for i,j in ((0,1),(1,2),(2,0)):
   m=(v[i][0]+v[j][0],v[i][1]+v[j][1]);mid.append(m)
   if 1000*(score(2*h,m)-f[i]-f[j])>2*lim:ok=False
  if ok:return
  for i,(x,y) in enumerate(v):tri(2*h,(2*x,2*y),mid[i],mid[i-1],k+1)
  tri(2*h,*mid,k+1)
 for i in range(20):
  for j in range(20-i):
   tri(1,(i,j),(i+1,j),(i,j+1),0)
   if i+j<19:tri(1,(i+1,j+1),(i+1,j),(i,j+1),0)
 return sum(calls),max(i for i,t in enumerate(calls) if t)
if __name__=='__main__':
 for d in range(1,7):
  print(d,kernel(d),audit(d,cost[d]))
  try:audit(d,cost[d]-1)
  except AssertionError:pass
  else:raise RuntimeError('decrement not detected')
 print('PASS 6 step costs, rejected all 6 decrements')
~~~

### B. Prefixes

~~~cpp
// Direct rational hats, dynamic integer denominators, greedy Hamming-weight order.
#include <bit>
#include <algorithm>
#include <cstdint>
#include <array>
#include <cassert>
#include <cstdio>
using namespace std;
using Set=uint64_t;
using Number=__int128;
using L=int64_t;
const int charge[]={0,1024420,531281,265365,170755,137680,131557};
const int rate[]={0,1365,0,-620,-993,-1241,-1489};
int n,N;
Set adj[64],lesser[64],face[64][64],permitted[7];int weights[64][64];
constexpr Set bit(int k){return Set(1)<<k;}
constexpr Number sq(L p){return Number(p)*p;}
constexpr Number un(L p,L unit){
  auto ht=[&](int k){return sq(max(L(0),p-unit*k));};
  return 3618*sq(p)-516*ht(1)-571*ht(5)-467*ht(9)-2793*ht(11)-370*ht(12);
}
struct Chance{
 array<L,64> density;
 Set live;
 L den,pay;
 Number head;
 void move(int v,Set T,int d){
   if(!density[v])return;
   L passed=density[v];
   den*=d;pay=(pay+passed)*d;
   assert(den<100000000000000LL);
   density[v]=0;live^=bit(v);
   for(Set z=live;z;z&=z-1)density[countr_zero(z)]*=d;
   for(Set z=T;z;z&=z-1)density[countr_zero(z)]+=passed;
   live|=T;
   L s=0;Number h=0;
   for(Set z=live;z;z&=z-1){
     int a=countr_zero(z);L p=density[a];s+=p;
     L g=0;
     for(Set y=z&(z-1);y;y&=y-1){int b=countr_zero(y);g+=weights[a][b]*density[b];}
     h+=un(p,den/20)+Number(p)*g;
   }
   assert(s==den);head=1000*(h-un(den,den/20)+1000*Number(pay)*den);
 }
};
long long calls[65],moves[65];
int target=20924183;
void dfs(int depth,int seen,Set in,Set avail,Set wait,int R,Chance *curr,int cnt){
 assert(depth<=20);
 auto cntThis=++calls[depth];
 if(cntThis%10000000==0)fprintf(stderr,"%d depth %d count %lld\n",n,depth,cntThis);
 for(Set opts=avail&~wait&permitted[seen];opts;opts&=opts-1){
   int v=countr_zero(opts),k=0;
   Set T=adj[v]&~in;
   for(Set z=T;z;z&=z-1)k+=v^countr_zero(z);
   if((face[v][k]&in)||(face[v][N-1-k]&~(in|bit(v))))continue;
   int d=popcount(T);assert(d>0);
   int rem=R-charge[d];assert(rem>=0);
   Chance temp[24];int nc=0;
   for(int j=0;j<cnt+(R>target);j++){
     Chance& q=temp[nc];
     if(j==cnt){
       q={};q.density[v]=20;q.den=20;q.live=bit(v);
     }else q=curr[j];
     q.move(v,T,d);moves[depth]++;
     if(q.head>Number(target-rem)*sq(q.den))nc++;
   }
   if(nc||rem>target)dfs(depth+1,max(seen,(int)bit_width(unsigned(v))),in|bit(v),
         (avail|T)&~bit(v),(wait|lesser[v])&~T,rem,temp,nc);
 }
}
void check(int dim){
 n=dim;N=1<<n;int total=0;
 for(int i=0;i<=n;i++)permitted[i]=0;
 for(int a=0;a<N;a++){
   adj[a]=lesser[a]=0;
   int i=popcount((unsigned)a);total+=charge[i];
   for(int k=0;k<=n;k++)if(a<(2<<k))permitted[k]|=bit(a);
   for(int b=0;b<N;b++){
    int j=popcount((unsigned)b);int d=popcount((unsigned)(a^b));
    if(d==1)adj[a]|=bit(b);
    if(j<i||(j==i&&b<a))lesser[a]|=bit(b);
    weights[a][b]=rate[d];
    face[a][b]=0;
    for(int u=0;u<N;u++)if(!((u^a)&~b))face[a][b]|=bit(u);
   }
 }
 target=1000000;
 L num=1,den=1;
 for(int i=0;i<n;i++){num*=83;den*=50;}
 target=1000000LL*num/den;
 fill(calls,calls+65,0);fill(moves,moves+65,0);
 dfs(0,0,0,1,0,total,nullptr,0);
 for(int h=0;h<N;h++)if(calls[h])printf("%d %d %lld %lld\n",n,h,calls[h],moves[h]);
 printf("EXACT n=%d limit %d PASS\n",n,target);fflush(stdout);
}
int main(){for(int i=2;i<=6;i++)check(i);}
~~~

### C. Logarithms and large dimensions

~~~python
"""Log bounds via binary mantissas and exact outward integer rounding."""
from fractions import Fraction as Q
from math import comb
BITS=64
def logs(x):
 m=1<<192
 a=x.numerator*m//x.denominator;b=a+1;z=0
 while b<m:a*=2;b*=2;z-=1
 while a>=2*m:a//=2;b=(b+1)//2;z+=1
 assert m<=a<=b<=2*m
 for _ in range(BITS):
  a=a*a//m;b=(b*b+m-1)//m;z*=2
  if a>=2*m:a//=2;b=(b+1)//2;z+=1
  else:assert b<=2*m
 y=Q(z,1<<BITS)
 e=Q(6931471805599453094172,10**22)
 return y*e-Q(1,10**16),y*e+Q(1,10**16)
def lo(x):return logs(x)[0]
def hi(x):return logs(x)[1]
def row(n,T,U,pts):
 t=Q(T,1000);theta=Q(U,1000)
 b=t*lo(1+1/t);B=t*hi(1+1/t)
 c=lo(1+t)+b*(1-lo(t)-Q(1,10**14))
 fee=[]
 for d,q in enumerate(pts,1):
  x=Q(q,10**6)
  s=hi(1+1/x)+1/(1+x)-d*(c-theta)
  fee.append(2*hi(1+x)-x/(1+x)+max(0,s)/(b*d))
 R=sum(v*comb(n,d+1)for d,v in enumerate(fee))
 if n==7:
  # for d=1, six outdegree-one vertices in the incoming face have global degree at most two
  assert 6*min(fee[:2])+lo(1+b)>hi(1+2*B)
  R-=lo(1+2*b)
 val=B*R/theta
 print(n,'upper',-(-val*1000000//1),'/ 1000000')
 assert val<Q(83,50)**n
if __name__=='__main__':
 e=Q(6931471805599453094172,10**22)
 z=2*sum(Q(1,3**i*i)for i in range(1,52,2))
 assert e<z and z+Q(1,10**25)<e+Q(1,10**22)
 row(7,464,406,[1483959,462279,175382,69343,27647,11039,4409])
 row(8,492,384,[1414075,431321,159322,61140,23633,9146,3540,1370])
 row(9,520,362,[1351250,403767,145313,54176,20325,7633,2867,1077,404])
 row(10,547,342,[1298570,380886,133901,48645,17770,6497,2376,869,318,116])
 assert hi(Q(13,20))+Q(5,13)<0 and 4*hi(2)<lo(Q(8,5))*Q(83,70)**11
 print('PASS all dimensions at least 7')
~~~

This adaptation is shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
