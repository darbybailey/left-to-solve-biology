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
    raw=[]
    totals={}
    for d in range(3,10):
        a=sorted(Path('d%d.txt'%d).read_bytes().splitlines())
        assert a==sorted(Path('a%d.txt'%d).read_bytes().splitlines())
        totals[d]=len(a)
        raw.extend(a)
    assert len(raw)==378101
    remain=set(map(decode,raw))
    unique=len(remain)
    assert unique==len(raw)
    for p in remain:
        assert p[0]==0 and bytes(sorted(p))==identity
        ds=[]
        for g in [cover(p),cover(inverse(p))]:
            for i,j in enumerate(g):
                k=g[j]
                ds.append((i-j)%N)
                assert i!=j and (k==i or (k-i)%N<(j-i)%N)
                assert g[k]!=i
        assert min(ds)==(-cover(p)[0])%N>=3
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
    assert sum(lengths.values())==62781
    result=dict(per_root=totals,
      raw_words=unique,classes=sum(lengths.values()),orbit_sizes=dict(orbit_sizes),
      all_labelled_in_orbits=sum(k*v for k,v in orbit_sizes.items()),directions=dict(origins),
      supplied_lengths=dict(lengths),moves=moves,
      sorted_raw_sha256=hashlib.sha256(b'\n'.join(raw)+b'\n').hexdigest(),
      certificate_sha256=hashlib.sha256(data).hexdigest())
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__': check()
