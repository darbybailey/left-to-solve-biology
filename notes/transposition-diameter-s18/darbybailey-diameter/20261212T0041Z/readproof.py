"""Independent decoding and literal slice replay for the descending-bond branch."""
from pathlib import Path
import itertools, hashlib, json, sys
from collections import Counter
if not __debug__:raise SystemExit("Run without -O")
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def verify(x):
    target=b'ABCDEFGHIJKLMNOPQRS'
    choices=[None]+list(itertools.combinations(range(1,20),3))
    cert=Path('cert/x%d.bin'%x)
    src=Path('large/x%d.txt'%x)
    ordered=sorted(src.read_bytes().splitlines())
    counts=Counter()
    prev=b''
    moves=0
    data=cert.read_bytes()
    assert len(ordered)*13==len(data)
    for i,p in enumerate(ordered):
        assert p>prev and p[0]==65 and p[18]==66 and p[x+1]==67
        prev=p
        v=int.from_bytes(data[i*13:i*13+13],'little')
        if v&1:
            inv=bytearray(19)
            for j,t in enumerate(p):inv[t-65]=j+65
            p=bytes(inv)
        v>>=1
        k=0
        while v:
            c=v&1023
            assert 1<=c<=969
            a,b,e=choices[c]
            p=p[:a]+p[b:e]+p[a:b]+p[e:]
            k+=1
            v>>=10
        assert p==target and 1<=k<=10
        counts[k]+=1
        moves+=k
    return dict(block=x,classes=len(ordered),lengths=dict(counts),moves=moves,
       cuts_sha256=sha(cert),sorted_words_sha256=hashlib.sha256(b''.join(w+b'\n' for w in ordered)).hexdigest())
for x in map(int,sys.argv[1:]):
    print(json.dumps(verify(x),sort_keys=True),flush=True)
