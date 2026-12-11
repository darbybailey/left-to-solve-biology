"""Exact finite lemmas for triangle decomposition. Python 3.10+, no dependencies."""
from itertools import combinations, combinations_with_replacement, product
from functools import lru_cache
from collections import Counter
import json
if not __debug__: raise RuntimeError("enable Python assertions")
K=(2,3,4)
def vertices(n):return frozenset(range(n))
def components(n,E):
    blocks=[{v} for v in range(n)]
    for x,y in E:
        A=next(p for p in blocks if x in p)
        B=next(p for p in blocks if y in p)
        if A==B:return []   # cycle
        A.update(B);blocks.remove(B)
    return blocks
def span(n):
    for es in combinations(combinations(range(n),2),n-1):
        if components(n,es):yield es
def union(sets):
    return frozenset().union(*sets)
def val(ids):
    return sum(1<<j for j in ids)
def bits(x):
    return [i for i in range(x.bit_length()) if x>>i&1]
def common(L):
    v=-1
    for u in L:v&=u
    return v
def cuts(n,E):
    return [frozenset(components(n,[e for e in E if e!=f])[0])for f in E]
T={n:list(span(n)) for n in K}
C={n:[cuts(n,f)for f in T[n]]for n in K}
F={n:(1<<len(T[n]))-1 for n in K}
@lru_cache(None)
def demand(n,S):
    return val(i for i,t in enumerate(T[n]) if sum(u in S and v in S for u,v in t)==len(S)-1)
U={n:sorted({demand(n,frozenset(s))for k in range(2,n)for s in combinations(range(n),k)})for n in K}
def flip(r,n):return tuple(frozenset(i for i,x in enumerate(r)if j in x)for j in range(n))
def incidence(r,m):
    return [(i,len(r)+j)for i,L in enumerate(r)for j in L]
def endpoint(h):
    # One tuple per orbit of endpoint labels, including repeated neighbourhoods.
    cols=[frozenset(bits(i))for i in range(1,1<<h)]
    for n in K:
        for lists in combinations_with_replacement(cols,n):
            if union(lists)!=vertices(h):continue
            cc=components(h+n,incidence(lists,h))
            if len(cc)<2 or len(cc)==n==h:continue
            def ok(X,Y):
                A=union(lists[i]for i in X);B=union(lists[i]for i in vertices(n)-X)
                return not(A&Y and A-Y and B&Y and B-Y)
            M=tuple(val(i for i,b in enumerate(C[h])if all(ok(x,y)for x in a for y in b))for a in C[n])
            yield n,lists,M
@lru_cache(None)
def links(n,m):
    # All connected, acyclic endpoint tables. Neighbourhoods give the exact unary filters.
    out=[]
    for E in combinations(product(range(n),range(m)),n+m-1):
        if not components(n+m,[(i,n+j) for i,j in E]):continue
        r=tuple(frozenset(j for i,j in E if i==a)for a in range(n))
        c=flip(r,m)
        A=common(demand(n,x)for x in c);B=common(demand(m,y)for y in r)
        out.append((tuple(val(row)for row in r),A,B))
    assert len(out)==n**(m-1)*m**(n-1)
    return out
def paths(h):
    P=list(endpoint(h));flags=set();cnt=Counter()
    for (a,L,M),(b,R,N) in combinations_with_replacement(P,2):
        if not any(x&~y and y&~x for x in set(M)for y in set(N)):continue
        cnt['tested']+=1
        # A connected table E must be covered by triangles of observed pairs.
        masks=tuple(val(j for j,B in enumerate(R)if A&B)for A in L)
        if sum(x.bit_count() for x in masks)<a+b-1:continue
        boxes=[(bits(val(X)),val(Y)) for X,Y in zip(flip(L,h),flip(R,h))]
        for E,A,B in links(a,b):
            if any(s&~t for s,t in zip(E,masks)):continue
            for X,Y in boxes:
                got=0
                for i in X:
                    if not E[i]&Y:break
                    got|=E[i]
                if Y&~got or any(not E[i]&Y for i in X):break
            else:
                cnt['supported']+=1
                for x in {M[i]for i in bits(A)}:
                    for y in {N[i]for i in bits(B)}:
                        if x&~y and y&~x:
                            assert (x.bit_count(),y.bit_count(),(x&y).bit_count())==(3,3,1)
                            flags.add(tuple(sorted((x,y))))
                            cnt['incomparable']+=1
    V=sorted(set(t for e in flags for t in e))
    assert all((bool(x&y)==((x,y)in flags))for x,y in combinations(V,2))
    assert all(not(u&x and u&y) or u&x&y for x,y in flags for u in U[h])
    cliques=Counter()
    for k in range(2,len(V)+1):
        for s in combinations(V,k):
            if all(x&y for x,y in combinations(s,2)):
                assert common(s).bit_count()==1
                cliques[k]+=1
    return dict(endpoint_types=len(P),counts=dict(cnt),vertices=len(V),cliques=dict(cliques),pairs=sorted(flags))
def tiny(n):
    for k in range(len(U[n])+1):
        for s in combinations(U[n],k):
            w=common(s)&F[n]
            p=[common(s[:j]+s[j+1:])&F[n] for j in range(k)]
            if all(y!=w for y in p):
                yield w,p,k
def cores(h):
    c=Counter()
    for n,L,M in endpoint(h):
        if n<h:continue
        @lru_cache(None)
        def project(d):
            v=0
            for i in bits(d):v|=M[i]
            return v
        for x,X,i in H[n]:
            if not x:continue
            v=project(x);lo=[project(w)for w in X]
            if v in lo:continue
            for y,Y,j in H[h]:
                if y and not y&v and all(t&v for t in Y)and all(t&y for t in lo):
                    assert i+j<=3
                    c[2+i+j]+=1
    return dict(c)
if __name__=='__main__':
    H={a:list(tiny(a))for a in K};data={}
    for h in K:
        unary=Counter(1+i for v,p,i in H[h]if not v)
        assert max(unary,default=0)<=5
        data[h]=dict(paths=paths(h),unary=dict(unary),edges=cores(h))
    print(json.dumps(data,indent=2,sort_keys=True))
