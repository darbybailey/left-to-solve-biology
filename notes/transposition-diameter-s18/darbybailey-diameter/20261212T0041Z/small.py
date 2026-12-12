from itertools import permutations, combinations
from pathlib import Path
import subprocess
import sys
if not __debug__:raise RuntimeError("Enable checks")
def brute(n):
    raw={i:set() for i in range(2,n//2+1)}
    def passone(p):
        inv=[p.index(i) for i in range(n)]
        g=[(inv[(j+1)%n]-1)%n for j in p]
        chords=[]
        for i,j in enumerate(g):
            k=g[j]
            if i==j or g[k]==i:return None
            if k==i:
                if i<j:chords.append((i,j))
            elif (j-i)%n<(k-i)%n:return None
        for (a,b),(c,d) in combinations(chords,2):
            if a<c<b<d:return None
        return [(i-j)%n for i,j in enumerate(g)]
    for tail in permutations(range(1,n)):
        p=(0,)+tail
        ds=passone(p)
        if not ds:continue
        inv=tuple(p.index(i) for i in range(n))
        es=passone(inv)
        if not es:continue
        if ds[0]==min(ds+es):raw[ds[0]].add(bytes(x+65 for x in p))
    return raw
for n in range(5,11):
    rows=brute(n)
    for d,ans in rows.items():
        subprocess.run(['./path',str(n),str(d),'-1','small.txt'],check=True,stdout=subprocess.DEVNULL)
        got=Path('small.txt').read_bytes().splitlines()
        assert len(got)==len(ans) and set(got)==ans,(n,d,len(ans),len(got),next(iter(ans-set(got)),None))
        if d==2:
            subprocess.run(['./large-run',str(n),'2','-1','small.txt'],check=True,stdout=subprocess.DEVNULL)
            roots=Path('small.txt').read_bytes().splitlines()
            def orbit(p):
                for q in [p,tuple(p.index(i) for i in range(n))]:
                    for s in [-1,1]:
                        for a in range(n):
                            yield bytes((s*(q[(a+s*i)%n]-q[a]))%n+65 for i in range(n))
            assert {min(q for q in orbit([x-65 for x in w]) if q[-1]==66) for w in ans}==set(roots)
    print(n,{k:len(v) for k,v in rows.items()})
print("PASS direct permutations and canonical root selection")
