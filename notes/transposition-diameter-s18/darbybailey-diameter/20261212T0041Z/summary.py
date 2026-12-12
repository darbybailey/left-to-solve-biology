from pathlib import Path
from collections import Counter
from hashlib import sha256
import json,sys
def check():
    mode=sys.argv[1]
    if mode=='forward':
        f=[list(map(int,l.split()[:6])) for l in Path("large/total").read_text().splitlines()]
        assert sorted(t[2] for t in f)==list(range(17))
        assert all(t[0:2]==[19,2] for t in f)
        total=[sum(t[k] for t in f) for k in (3,4,5)]
        paths=[json.loads(l) for l in Path("decoded.jsonl").read_text().splitlines()]
        paths.sort(key=lambda t:t['block'])
        assert [r['block'] for r in paths]==list(range(3,17))
        counts=Counter()
        for row in paths:
            j=row['block']
            assert row['classes']==sorted(f)[j][5]==sum(row['lengths'].values())
            assert sha256(Path('cert/x%d.bin'%j).read_bytes()).hexdigest()==row['cuts_sha256']
            assert row['moves']==sum(int(k)*v for k,v in row['lengths'].items())
            counts.update(row['lengths'])
        assert sum(counts.values())==total[2]
        result=dict(totals=total,per_root=sorted(f),paths=paths,supplied_lengths=dict(counts),moves=sum(r['moves'] for r in paths))
    else:
        assert mode=='reverse'
        b=sorted([list(map(int,l.split())) for name in ('left','right') if Path('backscan/'+name).exists() for l in Path('backscan/'+name).read_text().splitlines()])
        assert [t[0] for t in b]==list(range(1,18))
        total=[sum(t[k] for t in b) for k in [1,2,3]]
        result=dict(totals=total,per_root=b,sorted_sha256=[])
        for x,t in enumerate(b,1):
            words=sorted(Path('backscan/x%d.txt'%x).read_bytes().splitlines(keepends=True))
            assert len(words)==t[3]
            result["sorted_sha256"].append(sha256(b''.join(words)).hexdigest())
    assert total==[217613041,97811820,5349494]
    print(json.dumps(result,sort_keys=True,indent=2))
check()
