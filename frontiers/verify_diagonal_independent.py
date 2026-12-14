#!/usr/bin/env python3
"""Independently verify the diagonal by direct small-game recursion.

The finite domains represent all inputs, not just the rows enumerated here.
See the proof for how the two parities, minimum, and gap preserve options.
"""
from functools import cache
from itertools import product
import sys
if not __debug__: sys.exit("Do not disable assertions.")

def moves(b):
    a={b[:i]+b[i+1:] for i in range(len(b))}
    for j in range(1,b[0]+1):
        a.add(tuple(x-(x>=j) for x in b if j>1 or x>1))
    return a

def mex(nums):
    s=set(nums)
    return next(i for i in range(len(s)+1) if i not in s)

@cache
def direct(b,misere):
    return int(misere) if not b else mex(direct(x,misere) for x in moves(b))

def project(x,t):
    return x if x<t else t+(x-t)%2

def rows(cols):
    count=0
    out=[]
    for c in reversed(cols):
        count+=c
        if count:out.append(count)
    return tuple(reversed(out))

def small(b):
    assert len(b)<=4
    c=[0]*4
    for i,a in enumerate(b):
        c[i]=a-(b[i+1] if i+1<len(b) else 0)
    return direct(rows([project(x,5) for x in c]),True)

def gap_rep(a,b,t):
    lo=project(min(a,b),t)
    hi=lo+project(abs(a-b),t)
    return (lo,hi) if a<=b else (hi,lo)

def top(f,a,b):
    u,v=gap_rep(a,b,6)
    return direct(rows((0,f,u,v,1)),True)

def entire_candidate(board):
    if len(board)<=4:
        return small(board)
    assert len(board)==5 and board[-1]==1
    c=[board[i]-(board[i+1] if i<4 else 0) for i in range(5)]
    assert c[0]==0 and 0<=c[1]<=3 and c[4]==1
    return top(*c[1:4])

def fine_pairs(t):
    for u,v in product(range(t+2),repeat=2):
        yield u,u+v
        if v>0:yield u+v,u

checked=0
for a,b in fine_pairs(8):
    for f in range(4):
        source=rows((0,f,a,b,1))
        assert entire_candidate(source)==mex(map(entire_candidate,moves(source))),(f,a,b)
        checked+=1
assert checked==760
assert direct((7,6,5,2,2,1),False)==6
assert direct((14,13,10,7,1,1,1),False)==5
assert direct((12,11,8,5,1,1,1),False)==6
for a,b in fine_pairs(6):
    if min(a,b)<6:continue
    if b<=a+1: target=2+2*((a+b)%2)
    else: target=(2 if (a+b)%2 else 3+2*(a%2))
    assert top(3,a,b)==target,(a,b)
print('PASS: 760 representatives of the five-row misère diagonal, decoded as actual Young diagrams.')
print('PASS: direct exact counterexample to the smaller normal cutoff and witness attaining 6.')
