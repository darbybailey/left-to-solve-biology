"""CETRISx2 | exact minimum crossing counts on five matched pairs of binary trees.
Python 3.12 and NumPy. Numerical inputs and derivations are in README.md.
"""
import base64
import hashlib
import json
import lzma
from functools import cache
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

# First two sets from dotneet PR 513. Last two in native orbit order, PR 615.
P16 = [0,1,2,4,8,16,32,64,128,256,512,679,978,633,461,387]
P32 = {
    9: (0,1,2,4,8,16,32,64,128,256,45,116,147,429,71,479,
        480,444,285,54,248,451,235,65,314,245,226,442,404,90,139,303),
    10: (768, 0, 234, 65, 92, 159, 104, 358, 494, 324, 341, 409, 214, 62, 116, 37, 185, 814, 948, 981, 825, 886, 758, 654, 676, 533, 713, 310, 382, 292, 437, 473),
    11: (1024, 1792, 68, 105, 94, 229, 150, 347, 483, 402, 333, 359, 1617, 1775, 1690, 1612, 1640, 546, 573, 695, 635, 723, 1806, 1797, 1798, 1796, 1801, 1112, 1249, 1183, 1098, 1132)
}

# Middle words carried over from Darby Bailey #1144.
PERM = ((0,1,2),(0,2,1),(1,0,2),(2,1,0))
DESIGN = {
    128: (28,20,"32100202232210012030022323322201230323033032001230233113002210222020311013303013302332303320201020032222302033030232331012033321"),
    256: (44,28,"0032323223303331233300210330332030322232002231332221232300301233213231020032230031030213022321302323031020320130320210333030223202212003330220200112232211331222023310003212213233222031022101302132002033033231200213133303203333230213222222010120001012010312"),
}


@cache
def walsh_spectra():
    # All 32-coordinate spectra, divided by two and in absolute value,
    # encoded by their cumulative histograms at 0 through 15.
    H=np.array([[1-2*((i&j).bit_count()&1) for i in range(16)] for j in range(16)],dtype=np.int16)
    U=1-2*((np.arange(65536)[:,None]>>np.arange(16))&1).astype(np.int16)
    V=np.unique(abs(U@H),axis=0)
    assert len(V)==2261
    # A common character translates the two spectra. Permuting the four
    # bits jointly also preserves the resulting multiset of magnitudes.
    reps=[]
    import itertools
    permutations=np.array([[sum(((j>>q)&1)<<p[q] for q in range(4)) for j in range(16)] for p in itertools.permutations(range(4))])
    for t in V:
        if max(t)!=t[0]:continue
        if tuple(t)==max(tuple(w) for w in t[permutations]):reps.append(t)
    catalog=set()
    for u in reps:
        Z=np.sort(np.c_[u+V,abs(u-V)]//2,axis=1)
        catalog.update(map(tuple,np.unique(Z,axis=0)))
    assert len(catalog)==40
    return (np.array(sorted(catalog))[:,:,None]<=np.arange(16)).sum(axis=1)

def score_bound(G):
    # The row and column spectra are partitioned into sixteen bins of two.
    # A threshold on one side gives a vector with entries 0,1,2. For
    # fixed total, a minimum of a linear objective is attained at a
    # vertex, with at most one 1. For an odd total we interpolate.
    S=((np.arange(65536)[:,None]>>np.arange(16))&1).astype(np.int16)
    k=S.sum(axis=1)
    G=G.astype(np.int16)
    F=walsh_spectra()
    def lower(T):
        a=np.sort(S@T,axis=1)
        costs=np.c_[np.zeros(len(a),int),np.repeat(2*a,2,axis=1).cumsum(axis=1)]
        D=np.zeros((33,33),int)
        for j in range(17):D[2*j]=costs[k==j].min(axis=0)
        D[1::2]=(D[::2][:-1]+D[::2][1:]+1)//2
        loss=D[F[:,None,:],F[None,:,:]].sum(axis=2)
        # For the semibent spectrum, repeat the SAME subset of bins
        # across thresholds 0..3 before minimizing jointly.
        i,=np.flatnonzero(np.all(F==[16]*4+[32]*12,axis=1))
        shared=costs[k==8]
        loss[i]=shared[:,F[:,:4]].sum(axis=2).min(axis=0)+D[32,F[:,4:]].sum(axis=1)
        return loss
    d=np.maximum(lower(G),lower(G.T).T)
    return int(4*(16*4*int(G.sum())-d.min()))

@cache
def graph_block(copies):
    # All pairs of Walsh columns across bins connected in the graph.
    if copies==12:
        J=1-2*np.eye(4,dtype=int)
        G=(1-np.kron(J,J))//2
        chosen=[1,2,3,4,6,7,8,9]
        x=902170368
    else:
        x=100008704
        if copies==24:
            G=np.array([[int((i-j)%16 not in (0,1,4,6)) for j in range(16)] for i in range(16)])
            chosen=list(range(8))
        else:
            assert copies==48
            G=np.array([[1+int((i-j)%16 in (0,1,2,3,4,7,9,12)) for j in range(16)] for i in range(16)])
            chosen=[0,1,2,4,5,6,7,8]
    y=859574016
    C=char_table(range(32),32)
    def assign(t,order):
        seq=sorted(C,key=lambda m:abs(16-(m^t).bit_count()))
        parts=[None]*16
        for j,b in enumerate(order):parts[b]=seq[2*j:2*j+2]
        return parts
    left=assign(x,sorted(range(16),key=lambda i:int(G[i,chosen].sum())))
    right=assign(y,sorted(range(16),key=lambda j:j not in chosen))
    cols=[]
    for i,row in enumerate(left):
        for j,col in enumerate(right):
            for u in row:
                for v in col:
                    m=u+(v<<32)
                    cols.extend([m,m^(2**32-1)]*int(G[i,j]))
    assert len(cols)==64*copies
    peak=score_bound(G)
    assert peak=={12:5344,24:10496,48:20864}[copies]
    return cols,peak,x+(y<<32)

def paired_columns(m,n,g):
    # For a signed input consisting of masks m,n, pair two Walsh lists
    # so that g largest absolute outputs have prescribed maximal sum.
    def amplitude(x,c):
        return abs(32-2*(x^c).bit_count())
    cols=char_table(range(32),32)
    U=sorted(cols,key=lambda c:-amplitude(m,c))
    V=sorted(cols,key=lambda c:-amplitude(n,c))
    # a doubles dominated by the first list, b by the second, t singles.
    a,b,t={30:(4,6,10),34:(6,6,10)}[g]
    Q=U[:a]+U[a+t:a+t+b]+U[a:a+t]+U[a+b+t:]
    R=V[b+t:b+t+a]+V[:b]+V[b:b+t]+V[a+b+t:]
    assert len(Q)==len(R)==32
    out=[]
    for i,j in zip(Q,R):
        z=i+(j<<32)
        out.extend((z,z^(2**32-1)))
    return sorted(out,key=lambda c:-abs(64-2*((m+(n<<32))^c).bit_count()))

@cache
def fold128(copies):
    F=walsh_spectra()
    # Since all columns have even weight, Walsh magnitudes have
    # residue zero or two modulo four according to input parity.
    pools=[[],[]]
    for row in F:
        P=[2*sum(min(k,32-int(t)) for t in row) for k in range(33)]
        parity=(P[1]//2)%2
        assert all((P[k+1]-P[k])%4==2*parity for k in range(32))
        pools[parity].append(P)
    J=[[[max(P[a]+P[a+t] for P in pool) for t in range(33-a)]
         for a in range(33)] for pool in pools]
    W=[[0]*65 for _ in (0,1)]
    for a in range(33):
        for b in range(33-a):
            for t in range(33-a-b):
                k=2*(a+b)+t
                for i in range(2):
                    for j in range(2):
                        W[i^j][k]=max(W[i^j][k],J[i][a][t]+J[j][b][t])
    bounds=[2*max(W[i][k]+W[i^p][64-k] for i in range(2) for k in range(65))
            for p in range(2)]
    assert bounds==[1408,1416]
    m,n=58589440,205456128
    mask=m+(n<<32)+(n<<64)+(n<<96)
    R=paired_columns(n,n,34)[::-1]
    groups=[]
    for flip in (0,512):
        L=paired_columns(m^flip,n,30)
        cols=[]
        for i,j in zip(L,R):
            z=i+(j<<64)
            cols.extend((z^flip,z^flip^(2**64-1)))
        assert sum(abs(128-2*(mask^c).bit_count()) for c in cols)==bounds[(mask^flip).bit_count()%2]
        groups.append(cols)
    return (groups[0]+groups[1])*(copies//2)+groups[0]*(copies%2),copies//2*sum(bounds)+(copies%2)*max(bounds),mask

DATA={3: ([60, 3, 52, 0, 40, 58, 4, 24, 22, 56, 25, 27], [[59, 45, 57, 7, 23, 17, 33, 19, 56, 8, 30, 25, 14, 31, 20, 5, 54, 48, 46, 3, 6, 61, 21, 49, 62, 53, 42, 18, 29, 1, 58, 44, 37, 34, 16, 36, 60, 40, 12, 51, 32, 52, 13, 41, 47, 38, 27, 15, 2, 4, 24, 26, 43, 11, 39, 0, 9, 63, 10, 55, 35, 22, 50, 28], [21, 61, 16, 56, 51, 27, 17, 63, 34, 25, 55, 59, 29, 9, 31, 37, 6, 53, 38, 10, 58, 42, 57, 47, 41, 23, 5, 60, 36, 26, 52, 54, 0, 4, 35, 15, 43, 45, 49, 8, 22, 1, 3, 39, 28, 44, 14, 62, 40, 48, 20, 30, 11, 50, 46, 33, 32, 12, 2, 18, 19, 24, 7, 13]]), 4: ([9, 28, 16, 59, 39, 47, 32, 38, 60, 51, 54, 15, 21, 29, 41, 20], [[28, 41, 38, 11, 1, 35, 15, 39, 5, 44, 32, 27, 51, 57, 9, 49, 13, 55, 61, 46, 23, 34, 47, 50, 29, 7, 22, 53, 42, 62, 40, 10, 31, 59, 45, 58, 54, 36, 48, 25, 17, 4, 0, 12, 14, 21, 52, 26, 2, 6, 20, 43, 56, 8, 37, 3, 30, 16, 19, 63, 18, 60, 24, 33], [40, 47, 46, 39, 52, 7, 22, 51, 37, 13, 54, 31, 28, 18, 29, 30, 35, 49, 34, 59, 58, 26, 14, 53, 62, 50, 3, 32, 61, 6, 2, 44, 55, 56, 63, 25, 11, 9, 23, 45, 20, 36, 33, 8, 15, 57, 43, 19, 21, 16, 0, 1, 5, 48, 42, 60, 10, 4, 12, 38, 24, 27, 17, 41], [30, 7, 54, 60, 51, 3, 63, 20, 0, 56, 49, 35, 42, 34, 36, 31, 23, 10, 38, 4, 57, 37, 62, 52, 26, 27, 18, 6, 48, 5, 41, 28, 8, 39, 2, 17, 61, 50, 47, 22, 14, 33, 55, 9, 45, 25, 11, 46, 24, 19, 1, 59, 15, 21, 58, 12, 13, 29, 16, 53, 43, 40, 32, 44]])}
def check_gram(rows,s):
    # Show the second squared singular value is <s/4 by positive
    # definiteness on differences e_i-e_63. Bareiss with exact division.
    n=64
    A=[[int(i in row) for i in range(n)]for row in rows]
    B=[[w[k]-w[-1] for k in range(n-1)]for w in A]
    P=[[s*(1+int(i==j))-4*sum(w[i]*w[j] for w in B)
        for j in range(n-1)]for i in range(n-1)]
    den=1
    for i in range(n-1):
        h=P[i][i]
        assert h>0
        for j in range(i+1,n-1):
            for k in range(i+1,n-1):
                q,r=divmod(P[j][k]*h-P[j][i]*P[i][k],den)
                assert r==0
                P[j][k]=q
        den=h
def quadratic(rows):
    monomials=[j for j in range(1,64) if j.bit_count()<=2]
    def table(series):
        t=np.zeros((1,len(rows[0])-1),dtype=np.uint64)
        for j in series:
            row=np.zeros(len(rows[0])-1,dtype=np.uint64)
            for i,r in enumerate(rows):
                for k,u in enumerate(r[1:]):
                    if ((u&j)==j)!=((i&j)==j):row[k]|=np.uint64(1<<i)
            t=np.vstack((t,t^row))
        return t
    A,B=table(monomials[:13]),table(monomials[13:])
    h=65
    for i,x in enumerate(A):
        v=np.bitwise_or.reduce(B^x,axis=1)
        if not i:v=v[1:]
        c=np.unpackbits(v.view(np.uint8)).reshape(len(v),64).sum(axis=1)
        h=min(h,int(c.min()))
    return h
@cache
@cache
def lifted(d):
    swaps,P=DATA[d]
    assert len(P)==d-1 and len(swaps)==4*d
    a=list(range(64))
    assert all(sorted(u)==a for u in P)
    B=P[0]
    triples=[[i,B[i],B[B[i]]] for i in swaps]
    assert all(B[q[2]]==q[0] for q in triples)
    assert len(set(sum(triples,[])))==12*d
    base=list(zip(a,*P))
    dual=list(zip(a,*[[p.index(i) for i in a] for p in P]))
    assert all(len(set(u))==d for u in base)
    check_gram(base,29 if d==3 else 44)
    assert min(quadratic(base),quadratic(dual))>=8*d
    # Directly check the scalar bounds for the allowed residues.
    def cost(x,y):return x*x+y*y+256-32*max(x,y)
    for k in range(1,d):
        for x in range(0,129,2):
            v=min(cost(x,y) for y in range(0,129,32))
            w=min(cost(x,y) for y in range(16,129,32))
            t=(d-k)*v+k*w
            assert t>=({0:256,2:172,4:176,6:172,8:192,10:172,12:176,14:172} if d==3 else
                       {0:256,2:208,4:192,6:208,8:256,10:208,12:192,14:208})[x%16]
            if x%16 in (2,14):assert t>=(204 if d==3 else 208)
            v=min(cost(x,y) for y in range(0,129,2) if y%32 in (2,30))
            w=min(cost(x,y) for y in range(0,129,2) if y%32 in (14,18))
            assert (d-k)*v+k*w>=(182 if d==3 else 208)
    H=[sum(((i&j).bit_count()&1)<<i for i in range(128)) for j in range(128)]
    cols=[]
    for i,row in enumerate(base):
        for e in (0,1):
            for k,j in enumerate(row):
                f=e^int(k==0 and i in swaps)
                c=H[i+64*e]+(H[j+64*f]<<128)
                cols.extend((c,c^(2**128-1)))
    z=sum(((i&(i>>1)&21).bit_count()&1)<<i for i in range(64))
    mask=z+(z<<64)+(z<<128)+(((1<<64)-1-z)<<192)
    assert len(cols)==256*d
    assert sum(abs(256-2*(mask^c).bit_count())for c in cols)==3968*d
    return cols,3968*d,mask

def char_table(points, count):
    return [sum(((x & j).bit_count() % 2) << i for i,x in enumerate(points))
            for j in range(count)]

def max_score(r, cols):
    # Quotient by sign translations. Verify each generator on the full set.
    full = (1 << r) - 1
    signed = set(cols) | {full ^ c for c in cols}
    assert 0 in signed and len(signed) == 2*len(cols)
    pivots = {}
    for g in sorted(signed, reverse=True):
        z = g
        while z and z.bit_length()-1 in pivots:
            z ^= pivots[z.bit_length()-1]
        if z and all(c ^ g in signed for c in signed):
            pivots[z.bit_length()-1] = z
    f = [i for i in range(r) if i not in pivots]
    assert len(f) <= 25
    a = np.array([[1-2*((c >> i) & 1) for c in cols] for i in range(r)],
                 dtype=np.int8)
    def sums(ix):
        bits = (np.arange(1 << len(ix))[:,None] >> np.arange(len(ix))) & 1
        return (1-2*bits).astype(np.int8) @ a[ix]
    cut = len(f)//2
    left, right = sums(f[:cut]), sums(f[cut:])
    left += a[list(pivots)].sum(axis=0,dtype=np.int8)
    peak, mask = -1, 0
    for start in range(0,len(left),2):
        s = np.abs(left[start:start+2,None,:] + right[None,:,:]).sum(axis=2,dtype=np.int32)
        v = int(s.max())
        if v > peak:
            u,w = divmod(int(s.argmax()),len(right))
            number = (start+u) | (w << cut)
            mask = sum(((number >> b) & 1) << i for b,i in enumerate(f))
            peak = v
    return peak, mask


@cache
def base_block(r,d):
    if r < 16:
        cols = list(range(0,1 << r,2))
        mask,peak = 0,max(sum(abs(r-2*(x^c).bit_count()) for c in cols)
                          for x in range(1 << r))
    elif r==16:
        if d==9:
            cols = [m ^ c for m in (0,1,10) for c in char_table(P16,1024)]
        else:
            cols = [c for c in range(0,65536,2)
                    if all((c&m).bit_count()%2==0 for m in (0xaaaa,0xcccc,0xf0f0,0xff00))]
        peak,mask = max_score(r,cols)
        assert peak==(9672 if d==9 else 6440)
    elif r==32:
        # Search chose separate translates in place of repeated copies.
        shifts = {9:(0,3358383,4109915), 10:(0,1908457,1091810),
                  11:(0,1489156,317888), 13:(0,5508,1091381,1094321),
                  14:(0,5508,1091381,1094321,1865228,1860488,839993,836797)}[d]
        orbit = char_table(P32[min(d,11)],1<<min(d,11))
        cols = [m ^ c for m in shifts for c in orbit]
        peak,mask = max_score(r,cols)
        assert peak=={9:7048,10:13960,11:27764,13:36944,14:73724}[d]
    elif r==64:
        cols,peak,mask=graph_block(d)
    elif r==128:
        cols,peak,mask=fold128(d)
    else:
        assert r==256 and d==3
        cols,peak,mask=lifted(3)
    dots=[r-2*(mask^c).bit_count() for c in cols]
    assert sum(map(abs,dots))==peak
    return cols,peak,mask,[int(v<0) for v in dots]


def layers(bits,n):
    ans=[]
    for k in range(bits):
        r = 1<<k
        d = (n//192).bit_length()-1 if r in (16,32) else (n//(2*r*r) if r>=64 else 0)
        cols,val,x,y=base_block(r,d)
        m,rem = divmod(n,2*r*len(cols))
        assert m>0 and not rem
        ans.append((cols*m,val*m,x,y*m))
    return ans


def ternary_check(A):
    P,Q,word=DESIGN[A]
    M = []
    for letter in word:
        p = PERM[int(letter)]
        a = [[0,0],[0,0]]
        for x,y in ((0,1),(0,2),(1,2)):
            a[x][min(p[x],p[y])] += 1 if p[x]<p[y] else -1
        assert a[1][0]==a[0][1]
        M.append((a[0][0],a[0][1],a[1][1]))
    assert len(M)==A
    for h in range(A):
        u,v,w = [sum(m[k]*(-1)**((h & i).bit_count()) for i,m in enumerate(M))
                 for k in range(3)]
        for s in [-1,1]:
            a,c = P+s*u,Q+s*w
            assert min(a,c)>=0 and a*c>=v*v
        if not h:
            assert u+2*v+w==P+Q
    return A*(P+Q)


def bottom_map(bundle,blocks):
    # Invertible rule between opposite top labels and positions in a bundle.
    size = 1 << len(blocks)
    out = []
    for i in range(size):
        w = 0
        for l,(cols,_,_,_) in enumerate(reversed(blocks)):
            col = (bundle << l) | w
            toggle = (cols[col] >> (i >> (l+1))) & 1
            w = 2*w + (((i >> l) & 1) ^ toggle)
        out.append(w)
    for l in range(len(blocks)+1):
        assert len({(i >> l, w >> (len(blocks)-l)) for i,w in enumerate(out)})==size
    return out


def positions(top,other):
    out = []
    for i in range(1 << len(top)):
        a = 0
        for k,(_,_,x,_) in enumerate(top):
            d = len(top)-1-k
            a = 2*a + (((i >> d) ^ (x >> (i >> (d+1)))) & 1)
        for c in range(3):
            bundle = 3*i+c
            for w in range(1 << len(other)):
                b = 0
                for l,(_,_,_,y) in enumerate(reversed(other)):
                    d = len(other)-1-l
                    j = (bundle << l) | (w >> (d+1))
                    b = 2*b + (((w >> d) & 1) ^ y[j])
                out.append(((3*a+c) << len(other)) + b)
    assert sorted(out)==list(range(len(out)))
    return out


def inversions(a):
    bit = [0]*(len(a)+1)
    inv = 0
    for x in reversed(a):
        k = x
        while k:
            inv += bit[k]
            k -= k & -k
        k = x+1
        while k<len(bit):
            bit[k] += 1
            k += k & -k
    return inv


def tree(groups,width):
    n=3*groups*width
    p=np.zeros(2*n-1,dtype='<u4')
    nxt=n
    def pair(u,v):
        nonlocal nxt
        z=np.arange(nxt,nxt+len(u),dtype='<u4')
        nxt+=len(u)
        p[u]=p[v]=z
        return z
    level=np.arange(n,dtype='<u4')
    while len(level)>3*groups:
        level=pair(level[::2],level[1::2])
    level=pair(level[::3],pair(level[1::3],level[2::3]))
    while len(level)>1:
        level=pair(level[::2],level[1::2])
    assert nxt==2*n-1 and level[0]==2*n-2
    assert np.all(p[:-1]>np.arange(2*n-2))
    assert np.all(np.bincount(p[:-1])[n:]==2)
    return p[:-1]


def certify(a,b,expected):
    A,B = 1 << a,1 << b
    n = 3*A*B
    L,H = layers(a,n),layers(b,n)
    U = [bottom_map(u,H) for u in range(3*A)]
    V = [bottom_map(v,L) for v in range(3*B)]
    match = [-1]*n
    for i in range(A):
        for j in range(B):
            for c,d in enumerate(PERM[int(DESIGN[A][2][(i ^ j)%A])]):
                u,v = 3*i+c,3*j+d
                x,y = u*B+U[u][j],v*A+V[v][i]
                assert match[x]==-1
                match[x] = y
    assert sorted(match)==list(range(n))
    scores = [t[1] for t in L]+[ternary_check(A)*(B//A)]+[t[1] for t in reversed(H)]
    X,Y = positions(L,H),positions(H,L)
    order = [None]*n
    for i,j in enumerate(match):
        order[X[i]] = Y[j]
    crt = inversions(order)
    assert crt==expected and 2*crt+sum(scores)==n*(n-1)//2
    # Negative control: interchange two neighboring left leaves (siblings).
    # Their relative order changes once. The chosen order must be optimal.
    order[0],order[1] = order[1],order[0]
    changed = inversions(order)
    assert changed == crt + 1
    print(n,scores,sum(scores),crt,'one cherry reversed:',changed,flush=True)
    # Store every edge as a pair of leaf IDs. Sorting by bundle and
    # right group makes the lossless encodings smaller.
    labels=np.arange(n,dtype='<u4')
    partners=np.asarray(match,dtype='<u4')
    key=(labels//B)*B+(partners//(3*A))
    idx=np.argsort(key)
    assert np.all(key[idx]==labels)
    arrays=[tree(A,B),tree(B,A),labels[idx],partners[idx]]
    return record(arrays,scores,crt)


def record(arrays,scores,value):
    n=len(arrays[2])
    assert list(map(len,arrays))==[2*n-2,2*n-2,n,n]
    encoded=[]
    for number,t in enumerate(arrays):
        step=1 if number<2 else (1024 if n>=524288 else (512 if n==393216 else 256))
        words=t.astype('<u4').reshape(-1,step)
        raw=words.tobytes()
        delta=words.copy()
        delta[1:]^=words[:-1]
        # Reversible bit-plane shuffle. No reconstruction from the design.
        bits=np.unpackbits(delta.view(np.uint8)).reshape(-1,32).T
        z=lzma.compress(np.packbits(bits).tobytes(),preset=3)
        check=np.unpackbits(np.frombuffer(lzma.decompress(z),dtype=np.uint8))
        decoded=np.packbits(check.reshape(32,-1).T).view('<u4').reshape(-1,step)
        assert np.bitwise_xor.accumulate(decoded,axis=0).astype('<u4').tobytes()==raw
        encoded.append(dict(step=step,sha256=hashlib.sha256(raw).hexdigest(),
                            data=base64.b64encode(z).decode()))
    return dict(n=n,L=encoded[0],R=encoded[1],matching=encoded[2:],scores=scores,minimum=value)


@cache
def profile_pairs():
    # Magnitudes for a full 32-point Walsh spectrum and the spectrum
    # after negating sign zero. All magnitudes are divided by two.
    H=np.array([[1-2*((i&j).bit_count()%2) for j in range(16)] for i in range(16)],dtype=np.int16)
    U=np.ones((2048,16),np.int16)
    free=[i for i in range(16) if i.bit_count()>1]
    U[:,free]=1-2*((np.arange(2048)[:,None]>>np.arange(11))&1)
    V=1-2*((np.arange(65536)[:,None]>>np.arange(16))&1).astype(np.int16)
    P=np.unique(abs(V@H),axis=0)
    assert len(P)==2261
    pairs=set()
    import itertools
    T=np.array([[sum(((j>>q)&1)<<p[q] for q in range(4)) for j in free] for p in itertools.permutations(range(4))])
    for u in U:
        if tuple(u[free])!=max(tuple(w) for w in u[T]):continue
        s=u@H
        prev=abs(np.c_[s+P,s-P])//2
        after=abs(np.c_[s-2+P,s-2-P])//2
        prev.sort(axis=1);after.sort(axis=1)
        pairs.update(map(tuple,np.unique(np.c_[prev,after],axis=0)))
    assert len(pairs)==156
    return np.array(sorted(pairs)).reshape(-1,2,32)


def batch64(four):
    Y=profile_pairs()
    # Direct comparison on every possible pair of profile pairs.
    peak=0
    for y in Y:
        if four:
            score=np.maximum(y[:,None,:,None],Y[:,None,:,None,:]).sum(axis=(1,2,3,4))
        else:
            score=np.maximum(y[:,:,None],Y[:,:,None,:]).sum(axis=(1,2,3))
        peak=max(peak,4*int(score.max()))
    assert peak==(53888 if four else 27104)
    H=char_table(range(32),32)
    cols=[]
    for flip,other in ([(0,0),(0,1),(1,0),(1,1)] if four else [(0,0),(1,1)]):
        for u in H:
            for v in H:
                q=(u^flip)+((v^other)<<32)
                cols.extend((q,q^(2**32-1)))
    return cols,peak,(902432352+(449255008<<32) if four else 1993125306775699560)

def weighted_profiles(A,limit):
    # For each sorted list of 32 weights with values 0..8 retain the
    # least deficit 3072 + sum_i (24 w_i^2 - 17 a_i w_i), up to limit.
    result={}
    for i,a in enumerate(A):
        C=[[24*w*w-17*x*w for w in range(9)] for x in a]
        R=[0]*33
        for j in range(31,-1,-1):
            R[j]=R[j+1]+min(C[j])
        assert R[0]+3072>=0
        def generate(j,p,w,b):
            if b+R[j]>limit:
                return
            if j==32:
                v=tuple(p.count(q) for q in range(9))
                if v not in result or result[v][0]>b:
                    result[v]=(b,i)
                return
            for q in range(w+1):
                generate(j+1,p+[q],q,b+C[j][q])
        generate(0,[],8,3072)
    return result


def parent_profiles(u,v,need=False):
    # Match equal-parity weights i,j with i+j <= r. Replace each pair
    # by (i+j)/2 and |i-j|/2 in the parent list.
    r=len(u)-1
    S=[0]*(r//2+1)
    seq=[]
    V=list(v)
    def choose(i):
        if i<=1:
            if sum(V[::2])!=u[0] or sum(V[1::2])!=u[1]:
                return
            L=S.copy()
            for j,t in enumerate(V):
                L[j//2]+=t
                L[(j+1)//2]+=t
            tail=[(j%2,j,t) for j,t in enumerate(V) if t]
            yield tuple(L),tuple(seq+tail) if need else None
            return
        if u[i]==0:
            yield from choose(i-1)
            return
        def split(j,n):
            if not n:
                yield from choose(i-1)
                return
            if j<0:
                return
            low=max(0,n-sum(V[i%2:j:2]))
            hi=min(V[j],n)
            for h in range(low,hi+1):
                V[j]-=h
                S[(i+j)//2]+=h
                S[abs(i-j)//2]+=h
                if need and h:
                    seq.append((i,j,h))
                yield from split(j-2,n-h)
                if need and h:
                    seq.pop()
                V[j]+=h
                S[(i+j)//2]-=h
                S[abs(i-j)//2]-=h
        yield from split(r-i,u[i])
    if sum(u[1::2])==sum(v[1::2]):
        yield from choose(r)


def weight_merge(P,limit):
    groups={}
    out={}
    for x,item in P.items():
        groups.setdefault(sum(x[1::2]),[]).append((item[0],x))
    for grp in groups.values():
        grp.sort()
        for j,(hi,v) in enumerate(grp):
            for i in range(j+1):
                lo,u=grp[i]
                c=lo+hi
                if c>limit:
                    break
                for w,_ in parent_profiles(u,v):
                    if w not in out or c<out[w][0]:
                        out[w]=(c,u,v)
    return out


@cache
def matrix512():
    A=sorted(tuple(2*sum(int(t)<32-j for t in row) for j in range(32))
             for row in walsh_spectra())
    P=weighted_profiles(A,112)
    Q=weight_merge(P,112)
    R=weight_merge(Q,112)
    assert min(t[0] for t in R.values())==68
    S=weight_merge(R,224)
    assert tuple(map(len,(P,Q,R,S)))==(4857,1450,91,19)
    best,start=min((S[w][0]+S[w[::-1]][0],w) for w in S if w[::-1] in S)
    assert best==316
    peak=2*(98304-best)//17
    assert 17*peak==2*(98304-best) and peak==11528

    # Materialize the pairing tree. At a leaf, larger magnitudes are
    # assigned larger weights. All ties are resolved deterministically.
    known={1:859574016,2:902170368,9:205456128,20:66846720,23:104464640}
    def construct(depth,w):
        if depth==0:
            i=P[w][1]
            mask=known[i]
            L=char_table(range(32),32)
            L.sort(key=lambda c:abs(32-2*(c^mask).bit_count()))
            assert tuple(abs(32-2*(c^mask).bit_count()) for c in L[::-1])==A[i]
            seq=[]
            for count in w:
                seq.append(L[:count])
                del L[:count]
            return mask,seq
        if depth==4:
            u,v=start,start[::-1]
            pairs=[(1,0,u[1]),(0,1,u[0])]
        else:
            _,u,v=(P,Q,R,S)[depth][w]
            pairs=next(t for z,t in parent_profiles(u,v,True) if z==w)
        left,B=construct(depth-1,u)
        right,C=construct(depth-1,v)
        r=32<<(depth-1)
        mask=left+(right<<r)
        seq=[[] for _ in w]
        for i,j,count in pairs:
            for _ in range(count):
                x=B[i].pop()+(C[j].pop()<<r)
                y=x^((1<<r)-1)
                if abs(r-(x^mask).bit_count())<abs(r-(y^mask).bit_count()):
                    x,y=y,x
                if depth==4:
                    seq[0].extend((x,y))
                else:
                    seq[(i+j)//2].append(x)
                    seq[abs(i-j)//2].append(y)
        assert all(not t for t in B+C) and tuple(map(len,seq))==w
        return mask,seq
    mask,(cols,)=construct(4,(512,))
    return cols,peak,mask


def block(k,height):
    r=1<<k
    if r<=8:
        C=list(range(0,1<<r,2))
        b=max(sum(abs(r-2*(x^c).bit_count())for c in C)for x in range(1<<r))
        t=0
    elif r==16 and height==20:
        C=list(range(0,1<<r,2))
        t=0
        b=sum(abs(r-2*c.bit_count()) for c in C)
        assert b==102960
    elif r<=32:
        C,b,t,_=base_block(r,height-6 if r==32 else 11)
    elif r==64:C,b,t=batch64(height==20)
    elif r==128:C,b,t=fold128(1<<(height-15))
    elif r==256:C,b,t=lifted(4)
    else:
        assert r==512
        C,b,t=matrix512()
    v,rem=divmod(1<<(height-1),r*len(C));assert v and not rem
    C=C*v;b*=v
    numbers=[r-2*(t^c).bit_count()for c in C]
    assert sum(map(abs,numbers))==b
    codes=np.frombuffer(b''.join(c.to_bytes((r+7)//8,'little') for c in C),dtype=np.uint8).reshape(len(C),-1)
    matrix=np.unpackbits(codes,axis=1,bitorder='little')[:,:r]
    return b,matrix,np.array([(t>>i)&1 for i in range(r)]),np.array([int(w<0)for w in numbers])


def power(height):
    T=[block(k,height) for k in range(10)]
    if height==19:
        expected=[262144,131072,98304,71680,51520,36944,27104,22592,15872,11528]
    else:
        assert height==20
        expected=[524288,262144,196608,143360,102960,73724,53888,45184,31744,23056]
    assert [q[0] for q in T]==expected
    n=1<<height
    scores=expected+expected[:height-10][::-1]
    assert len(scores)==height
    agreement=sum(scores)
    L=np.arange(n)
    R=np.zeros(n,int)
    left=L.copy();right=R.copy()
    for h in range(height):
        k=height-1-h
        _,M,x,y=T[min(k,h)]
        i=L>>(height-k)
        j=R
        q=M[j,i] if k<=h else M[i,j]
        R=R*2+(((L>>h)&1)^q)
        # Every opposite-prefix pair at complementary depths is covered once.
        assert np.all(np.bincount((i<<(h+1))+R,minlength=n)==1)
        left^=(x[i] if k<=h else y[i])<<h
        right^=(y[j] if k<=h else x[j])<<k
    assert np.array_equal(np.sort(R),L)
    right^=R
    assert np.array_equal(np.sort(left),L) and np.array_equal(np.sort(right),L)
    order=np.empty(n,int);order[left]=right
    actual=inversions(order.tolist())
    assert 2*actual+agreement==n*(n-1)//2
    assert actual==(68718622668 if height==19 else 274876187844)
    order[0],order[1]=order[1],order[0]
    assert inversions(order.tolist())==actual+1
    print(n,scores,agreement,actual,'one cherry reversed:',actual+1,flush=True)
    parents=n+np.arange(2*n-2)//2
    assert np.all(parents>np.arange(2*n-2))
    assert np.all(np.bincount(parents)[n:]==2)
    # Sorting the full pairs on complementary prefixes improves compression.
    key=((L>>10)<<10)+(R>>(height-10))
    idx=np.argsort(key)
    assert np.array_equal(key[idx],L)
    del T,left,right,order,key
    return record([parents,parents,L[idx],R[idx]],scores,actual)


if __name__=='__main__':
    records=[certify(7,8,2415758600),certify(8,8,9663354600),
             certify(8,9,38654056364),power(19),power(20)]
    payload=json.dumps(records,separators=(',',':'))
    assert len(payload)<980000
    print(payload)
    print(json.dumps(dict(interval=[str(records[-1]['minimum'])]*2)))
