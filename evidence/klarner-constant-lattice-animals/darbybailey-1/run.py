"""Fixed animals and rooted local counts by frontier translation and cut credits."""
import json
from math import comb
from fractions import Fraction

# A slash separates lines, # occupied, - vacant, . arbitrary.
templates = dict(C='-.-/-#-/---',D='-../-#-/---',E='-#-/---',
                 P='##./---', Q='-##/---', S='-../-##/---',
                 U='.##./----',V='-###/----',W='-.../-###/----',
                 X='-##-/----',Y='-.../-##-/----',Z='-..-/-##-/----')
partitions = dict(F='GP', G='EQ', H='DS', T='VX', R='WY')

def mask_tests(w):
    # The transpose handles rectangles whose longer side runs horizontally.
    for key,raw in templates.items():
        rows=raw.split('/')
        for which,seq in enumerate((rows,list(zip(*rows)))):
            filled=[j for line in seq for j,t in enumerate(line) if t=='#']
            for off in range(-min(filled),w-max(filled)):
                def bits(line,t):
                    return sum(1<<(j+off) for j,v in enumerate(line) if 0<=j+off<w and v==t)
                yield key,which,tuple((bits(line,'#'),bits(line,'-')) for line in seq)

def runs(t):
    a=[]
    while t:
        one=t&-t
        last=(t+one)&~t
        a.append(last-one)
        t^=last-one
    return tuple(a)

def span(t):
    return (1<<(t.bit_length()-1))-(t&-t)

def data(w,cap):
    end=1<<w
    lines=[runs(t) for t in range(end)]
    wall=[(1 if t&1 else 0)|(2 if t&(end>>1) else 0) for t in range(end)]
    pieces=[t.bit_count()-1 for t in range(end)]
    def credit(p,t,flags):
        c=0
        for x in p:c |= span(x)
        return c.bit_count()+((t&-t).bit_length()-1 if flags&1 else 0)+(w-t.bit_length() if flags&2 else 0)
    # Any newly credited cut is crossed by an edge in the incoming row.
    # A row with k runs therefore spends at least k-1 units.
    by_room=[[z for z in range(1,end) if len(lines[z])<=room+1]
             for room in range(cap+1)]
    states=[]
    loc={}
    def index(p,t,flags):
        key=p,flags
        if key not in loc:
            loc[key]=len(states)
            states.append((p,t,flags,credit(p,t,flags)))
        return loc[key]
    start=[(index(lines[t],t,wall[t]),len(lines[t])-1)
           for t in range(1,end) if len(lines[t])-1<=cap]
    # Build only extensions reachable without exceeding the budget.
    reachable=[[] for _ in range(cap+1)]
    for i,d in start:reachable[d].append(i)
    adj={}
    scheduled={i:d for i,d in start}
    for dist,queue in enumerate(reachable):
        for src in queue:
            if src in adj:continue
            p,t,flags,old=states[src]
            batches={}
            for s in by_room[cap-dist]:
                if not s&t:continue
                blocks=list(lines[s])
                for group in p:
                    if not s&group:break
                    joined=0
                    others=[]
                    for f in blocks:
                        if f&group:joined|=f
                        else:others.append(f)
                    others.append(joined)
                    blocks=others
                else:
                    edges=flags|wall[s]
                    inc=pieces[s]+old-credit(blocks,s,edges)
                    if inc<0:raise ValueError('nonmonotone')
                    if dist+inc>cap:continue
                    j=index(tuple(sorted(blocks)),s,edges)
                    batches.setdefault(inc,[]).append(j)
                    if dist+inc<scheduled.get(j,cap+1):
                        scheduled[j]=dist+inc
                        reachable[dist+inc].append(j)
            adj[src]=tuple(sorted(batches.items()))
        queue.clear()
    return states,start,[adj[i] for i in range(len(states))]

def transfer(w,limit):
    cap=limit-2*w+1
    last=limit-w+1
    states,start,adj=data(w,cap)
    masks=[t for p,t,s,c in states]
    done=[i for i,(p,t,s,c) in enumerate(states) if s==3 and len(p)==1]
    def sweep(bits,tagged):
        unit=(1<<bits)-1
        length=bits*(cap+1)
        lane=(1<<length)-1
        ops=[]
        initial=1
        if tagged:
            # Each lane carries an entire truncated polynomial. All incoming
            # histories are added BEFORE applying the destination's row test.
            slots=[]
            base=1
            persist=lane
            for key,flip,tests in mask_tests(w):
                slots.append((key,flip,base,tests))
                base+=len(tests)
                persist |= lane<<((base-1)*length)
            for row in range(1<<w):
                begin=inc=0
                for key,flip,j,tests in slots:
                    for k,(yes,no) in enumerate(tests):
                        if row&(yes|no)==yes:
                            if not k:begin|=1<<(j*length)
                            else:inc|=lane<<((j+k)*length)
                ops.append((begin,inc))
            def read(z,t):
                f,m=ops[t]
                return (z&persist)+((z<<length)&m)+((z&lane)*f)
            for _ in range(3):initial=read(initial,0)
            spread=((1<<(base*length))-1)//lane
        else:spread=1
        clips=[spread*((1<<((k+1)*bits))-1) for k in range(cap+1)]
        curr=[0]*len(states)
        for i,inc in start:
            curr[i]=(initial&clips[cap-inc])<<(bits*inc)
        peak=0
        series={}
        for h in range(1,last+1):
            budget=limit-w+1-max(h,w)
            if tagged:
                curr=[read(z,t) if z else 0 for z,t in zip(curr,masks)]
            else:
                for z in curr:
                    while z:
                        peak=max(peak,z&unit);z>>=bits
            if h>=w:
                val=sum(curr[i] for i in done)
                if tagged:
                    for _ in range(3):val=read(val,0)
                for d in range(budget+1):
                    n=w+h-1+d
                    count=(val>>(bits*d))&unit
                    peak=max(peak,count)
                    series['A',n]=series.get(('A',n),0)+count*(1 if h==w else 2)
                    if tagged:
                        for key,flip,j,tests in slots:
                            if h==w and flip:continue
                            ans=(val>>((j+len(tests)-1)*length+bits*d))&unit
                            series[key,n]=series.get((key,n),0)+ans
            if h==last:break
            nxt=[0]*len(states)
            budget=limit-w+1-max(h+1,w)
            for i,z in enumerate(curr):
                if not z:continue
                for add,ids in adj[i]:
                    if add>budget:break
                    pack=(z&clips[budget-add])<<(bits*add)
                    if not pack:break
                    for j in ids:nxt[j]+=pack
            curr=nxt
        return peak,series
    # A binomial bound for each fixed partial area, followed by exact sizing.
    rect=w*last
    peak,plain=sweep(comb(rect,min(rect//2,limit)).bit_length(),False)
    bits=((last+6)*peak).bit_length()
    _,weighted=sweep(bits,True)
    if any(weighted[k]!=v for k,v in plain.items()):raise ArithmeticError('lane check')
    return weighted

def prefix(limit):
    a={key:[0]*(limit+1) for key in ['A',*templates]}
    for w in range(1, (limit+1)//2+1):
        for (key,n),v in transfer(w,limit).items():a[key][n]+=v
    for k in 'GHTRF':
        x,y=partitions[k]
        a[k]=[i+j for i,j in zip(a[x],a[y])]
    return a

# Bui's Section 4 diagram system, in order C D E F G H P Q R S T U V W X Y Z.
keys="CDEFGHPQRSTUVWXYZ"
def bui(z,o):
    c,d,e,f,g,h,p,q,r,s,t,u,v,w,x,y,b=o
    zz=z*z
    return [z*(1+e),z*(1+g),z*(1+f),g+p,e+q,d+s,
            e*h+q*d+x*r+v*y+u*y*b,z*g*(1+e)+zz*(u+t*g+r*u),w+y,
            z*(g+e*e)+zz*(t+x*g+y*u),v+x,
            d*h+s*d+y*r+w*y+u*b*b,z*s+zz*(g*g+t*e+r*t),
            z*s+zz*(e*g+x*e+y*t),z*d+zz*(g+u),z*c+zz*(g+t),z*c+zz*(e+x)]

def certify(a,upper,numerators):
    z=1/Fraction(upper)
    v=[Fraction(x,10**15) for x in numerators]
    b=[[int(t) for t in a[k]] for k in keys]
    N=len(b[0])-1
    # Exact low-degree part of P(z,B), by polynomial arithmetic in
    # Z[t]/(t**(N+1)), encoded as base 2**bits. No float operations.
    # At t=1 all coefficients are nonnegative and sum to less than radix.
    radix=1<<max(bui(1,[sum(p) for p in b])).bit_length()
    def at(p,r):
        ans=0
        for h in reversed(p):ans=ans*r+h
        return ans
    values=bui(z,v)
    low=bui(radix,[at(p,radix) for p in b])
    slacks={}
    for k,row,val,y,poly in zip(keys,b,v,values,low,strict=True):
        truncated=[]
        for _ in row:
            poly,term=divmod(poly,radix)
            truncated.append(term)
        cap=val-at(row,z)
        req=y-at(truncated,z)
        if not 0<=req<=cap:raise ArithmeticError(k)
        slacks[k]=cap-req
    return slacks

# Only the supersolution is supplied. Every count is computed from the stencils.
if __name__=="__main__":
    x=prefix(24)
    endpoint="4.480893837"
    numerators=[
        348589430275216,
        427807254383307,
        563168771792552,
        1540581887219744,
        923634443872809,
        725776353448440,
        616947443317346,
        360465672050668,
        233501679179277,
        297969099035544,
        282257056649740,
        483036880673698,
        117795398505384,
        97036242571834,
        164461658114767,
        136465436577854,
        112812234294691
    ]
    if any(k*o<f or f<o for k,(o,f) in enumerate(zip(x["A"],x["F"]))):
        raise ArithmeticError("ordinary and rooted counts disagree")
    certify(x,endpoint,numerators)
    print(json.dumps({"interval":["4.00253",endpoint]}))
