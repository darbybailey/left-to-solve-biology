"""Depth-11 tanglegram. All scores are calculated from the matching."""
import json
import numpy as np

N = 2048

def twist(d, x, y):
    if d > 5:
        d, x, y = 10-d, y, x
    if d < 4:
        return (y >> x) & 1 if x+1 < (1 << d) else 0
    if d == 4:
        mask = (0, 232, 6184, 9408)[y // 16]
        return ((x & y).bit_count() ^ (mask >> x)) & 1
    return (x & y).bit_count() & 1

def partner(x):
    y = 0
    for d in range(10, -1, -1):
        bit = ((x >> (10-d)) & 1) ^ twist(d, x >> (11-d), y)
        y = 2*y + bit
    return y

def tree(i=1):
    if i >= N:
        return str(i-N)
    return '(' + tree(2*i) + ',' + tree(2*i+1) + ')'

def signs(r):
    q = np.arange(1 << r, dtype=np.int64)[:, None]
    return (1 - 2*((q >> np.arange(r)) & 1)).astype(np.int16)

def maximum(M):
    if len(M) > M.shape[1]:
        M = M.T
    if len(M) <= 16:
        return int(abs(signs(len(M)) @ M).sum(axis=1).max())
    H = np.ones((1,1), dtype=np.int16)
    while len(H) < 16:
        H = np.block([[H,H],[H,-H]])
    if not np.array_equal(M, np.block([[H,H],[H,-H]])):
        raise ArithmeticError('unexpected central panel')
    # For a ternary vector with support S, maximize by fixing the
    # column signs first. Duplicate absolute score vectors are equivalent.
    Z = signs(16)
    V = np.unique(abs(Z @ H), axis=0)
    F = np.concatenate([(Q @ V.T).max(axis=1)
                        for Q in np.array_split((1-Z)//2, 256)])
    return 2*int((F + F[::-1]).max())

p = np.array([partner(i) for i in range(N)], dtype=np.int64)
if not np.array_equal(np.sort(p), np.arange(N)):
    raise ArithmeticError('matching')
levels = []
for a in range(11):
    u = np.arange(N) >> (10-a)
    for b in range(11):
        v = p >> (10-b)
        cells = np.bincount((u << (b+1)) + v, minlength=1 << (a+b+2))
        t = cells.reshape((2 << a, 2 << b))
        M = t[::2,::2]*t[1::2,1::2] - t[1::2,::2]*t[::2,1::2]
        if a+b != 10:
            if M.any():
                raise ArithmeticError('coupling between levels')
        else:
            if not np.all(abs(M) == 1):
                raise ArithmeticError('entry')
            levels.append(maximum(M))
twice = N*(N-1)//2 - sum(levels)
if twice % 2:
    raise ArithmeticError('parity')
T = tree() + ';'
print(json.dumps(dict(L=T, R=T, matching=p.tolist(), panel_maxima=levels)))
print(json.dumps({'interval': [str(twice//2)]*2}))
