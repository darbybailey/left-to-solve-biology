
"""A second lower certificate using literal words and all 969 swaps."""
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import json
if not __debug__:raise SystemExit('Assertions required')
d=json.loads(Path('lower.json').read_text())
p=bytes([0]+d['permutation'])
assert sorted(p)==list(range(19))
def odd(w):
    # Map on positions using labels, with current order 0->1->2->...
    a=[0]*19
    for i,x in enumerate(w):a[x-1]=(i-1)%19
    used=0
    count=0
    for i in range(19):
        if used>>i&1: continue
        u=i;k=0
        while True:
            used|=1<<u
            u=a[w[u]]
            k^=1
            if u==i: break
        count+=k
    return count
cuts=list(combinations(range(1,20),3))
def step(w,t):
    i,j,k=t
    return w[:i]+w[j:k]+w[i:j]+w[k:]
@lru_cache(None)
def possible(w,t):
    if not t:return w==bytes(range(19))
    for c in cuts:
        v=step(w,c)
        if odd(v)>=19-2*(t-1) and possible(v,t-1):return True
    return False
assert odd(p)==1
assert not possible(p,9)
assert len(d['moves'])==10
for move in d['moves']:
    assert tuple(move) in cuts
    p=step(p,move)
assert p==bytes(range(19))
a=possible.cache_info()
print('PASS distance ten',a.misses,'states',len(cuts)*a.misses,'swaps',a.hits+a.misses-1,'admissible edges')

