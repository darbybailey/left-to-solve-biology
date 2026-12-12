"""Independent replay. Run with python3, without -O, after the two scans."""
from collections import Counter
from pathlib import Path
import json, hashlib, itertools, sys
if not __debug__: raise SystemExit("Assertions are required")
N=19
identity=bytes(range(N))
decode=lambda w: bytes(x-65 for x in w)
def inverse(p):
    q=bytearray(N)
    for i,j in enumerate(p):q[j]=i
    return bytes(q)
def images(p):
    for q in (p,inverse(p)):
        for sign in (1,-1):
            w=q[::sign]*2
            for start in range(N):
                yield w[start:start+N].translate(tables[sign,w[start]])
tables={(s,i):bytes((s*(j-i))%N for j in range(256)) for i in range(N) for s in [-1,1]}
def cover(p):
    q=inverse(p)
    return [(q[(x+1)%N]-1)%N for x in p]
def check():
    a=[list(map(int,x.split()[:8])) for x in Path('counts.txt').read_text().splitlines()]
    b=[list(map(int,x.split())) for x in Path('reverse-counts.txt').read_text().splitlines()]
    assert sorted(x[:3]+x[4:] for x in a)==b
    sizes={tuple(x[:3]):x[3:] for x in b}
    assert len(b)==len(sizes)==21
    weights=Counter()
    for x,y,z in itertools.combinations(range(N),3):
        parts=tuple(sorted((y-x-1,z-y-1,N+x-z-1)))
        if min(parts)>0: weights[parts]+=1
    assert set(sizes)==set(weights) and sum(weights.values())==665
    totals=[sum(x[i] for x in sizes.values()) for i in range(4)]
    weighted=[sum(sizes[k][i]*v for k,v in weights.items()) for i in range(4)]
    assert weighted[0]==6454716005
    raw=sorted(Path('words.txt').read_bytes().splitlines())
    assert raw==sorted(Path('reverse-words.txt').read_bytes().splitlines())
    assert len(raw)==totals[-1]==162980
    remain=set(map(decode,raw))
    unique=len(remain)
    assert unique==len(raw)
    # Rebuild the two covers and validate every orientation sign by actual circular intervals.
    grp=Counter()
    for p in remain:
        assert p[0]==0 and bytes(sorted(p))==identity
        g=cover(p)
        s=g[0];r=g[s]
        assert g[r]==0 and 0<r<s
        grp[r-1,s-r-1,N-1-s]+=1
        for h in [g,cover(inverse(p))]:
            for i,j in enumerate(h):
                k=h[j]
                assert i!=j and (k==i or (k-i)%N<(j-i)%N)
    assert all(grp[k]==v[-1] for k,v in sizes.items())
    # Prove coverage, uniqueness and supplied lengths by explicit orbits.
    lengths=Counter();orbit_sizes=Counter();origins=Counter();moves=0;hits=0
    data=Path("certificate.txt").read_bytes()
    for row in data.splitlines():
        word,flag,*trace=row.split()
        p=decode(word)
        assert len(p)==N and p[0]==0 and bytes(sorted(p))==identity
        assert flag in (b'0',b'1') and 1<=len(trace)<=10
        group=set(images(p))
        assert min(group)==p
        covered=group&remain
        assert covered
        hits+=len(covered);remain-=covered
        orbit_sizes[len(group)]+=1;lengths[len(trace)]+=1;origins[int(flag)]+=1
        q=p if flag==b'0' else inverse(p)
        for t in trace:
            i,j,k=decode(t)
            assert 1<=i<j<k<=N
            q=q[:i]+q[j:k]+q[i:j]+q[k:]
            moves+=1
        assert q==identity
    assert not remain and hits==len(raw)
    assert sum(lengths.values())==39136
    result=dict(gap_classes=len(b),weights=sum(weights.values()),marked_stages=totals,
      weighted_stages=weighted,raw_words=unique,classes=sum(lengths.values()),orbit_sizes=dict(orbit_sizes),
      all_labelled_in_orbits=sum(k*v for k,v in orbit_sizes.items()),directions=dict(origins),
      supplied_lengths=dict(lengths),moves=moves,
      sorted_raw_sha256=hashlib.sha256(b'\n'.join(raw)+b'\n').hexdigest(),
      certificate_sha256=hashlib.sha256(data).hexdigest())
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__': check()
