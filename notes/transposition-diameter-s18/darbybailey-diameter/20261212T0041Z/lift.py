"""Optional path discovery for stubborn rows. No part of verification depends on it."""
import subprocess,sys
from pathlib import Path
N=19
def enc(q):return ''.join(chr(65+x) for x in q)
def dec(s):return [ord(x)-65 for x in s]
def inverse(q):return [q.index(x) for x in range(N)]
def rotate(q,i,s):
    return [(s*(q[(i+s*j)%N]-q[i]))%N for j in range(N)]
def swap(q,cut):
    i,j,k=cut
    assert 1<=i<j<k<=N
    return q[:i]+q[j:k]+q[i:j]+q[k:]
def get(word):
    original=dec(word)
    for width in (96,480,2600):
        for sign in (-1,1):
            for i in (0,6,13,3,15,10,8,1,17,9,4,7,14,16,18,5,11,12,2):
                for flag in (1,0):
                    w=inverse(original) if flag else original[:]
                    offset=w[i]
                    q=rotate(w,i,sign)
                    raw=subprocess.check_output(['./beam',str(width)],input=enc(q)+'\n',text=True,stderr=subprocess.DEVNULL).split()
                    if len(raw)==1:continue
                    assert raw[:2]==[enc(q),'0']
                    out=[word,str(flag)]
                    for token in raw[2:]:
                        cut=dec(token)
                        proj=sorted(1+w.index((offset+sign*q[(j-(sign==1))%N])%N) for j in cut)
                        w=swap(w,proj)
                        q=swap(q,cut)
                        assert rotate(w,w.index(offset),sign)==q
                        out.append(enc(proj))
                    assert w==list(range(N)) and len(out)<=12
                    return ' '.join(out)
    return word
for word in sys.stdin.read().split():print(get(word),flush=True)
