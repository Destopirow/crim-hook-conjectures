#!/usr/bin/env python3
"""Exact all-parameter proof checker of the five-row misere diagonal family."""
from itertools import product
from verify_structural import grundy, followers

def cut(x,t):
    return x if x<t else t+(x-t)%2

def part(c):
    return tuple(n for i in range(len(c)) if (n:=sum(c[i:])))

def gaps(p,r):
    p=p+(0,)*(r+1-len(p))
    return [p[i]-p[i+1] for i in range(r)]

def mex(gs):
    seen=set(gs)
    g=0
    while g in seen:
        g+=1
    return g

def low(p):
    assert len(p)<=4
    return grundy(part(tuple(cut(a,5) for a in gaps(p,4))),True)

def low_proof():
    # cut_7 represents one decrement neighborhood finer than cut_5.
    count=0
    for c in product(range(9),repeat=4):
        p=part(c)
        assert low(p)==(mex(map(low,followers(p))) if p else 1),p
        count+=1
    print('four-row misere cutoff 5 certified on',count,'fine states')

def rep(a,b,t):
    small=cut(min(a,b),t)
    gap=cut(abs(a-b),t)
    return (small,small+gap) if a<=b else (small+gap,small)

def high(f,a,b):
    a,b=rep(a,b,6)
    return grundy(part((0,f,a,b,1)),True)

def five_options(f,a,b):
    p=part((0,f,a,b,1))
    for i in range(5):
        yield low(p[:i]+p[i+1:])
    yield low(part((0,f,a,b,0)))  # column of height five
    if f:
        yield high(f-1,a,b)
    if a:
        yield high(f,a-1,b)
    if b:
        yield high(f,a,b-1)

def diag(a,b):
    if b<=a+1:
        return 2 if (a+b)%2==0 else 4
    if (a+b)%2:
        return 2
    return 3+2*(a%2)

def high_proof():
    # fine representative: cap min(a,b) and gap at 8/9, hence a,b<=18.
    count=0
    for a,b in product(range(19),repeat=2):
        if (a,b)!=rep(a,b,8):
            continue
        for f in range(4):
            assert high(f,a,b)==mex(five_options(f,a,b)),(f,a,b)
            count+=1
    for a,b in product(range(6,15),repeat=2):
        if (a,b)==rep(a,b,6):
            assert high(3,a,b)==diag(a,b),(a,b)
    # Check a concrete normal-play cutoff failure, no proposed table used.
    large=part((1,3,3,6,0,0,1))
    small=part((1,3,3,4,0,0,1))
    print('threshold-4 normal counterexample:',large,grundy(large),small,grundy(small))
    assert grundy(large)==5 and grundy(small)==6
    # Witness of maximum value 6 in the proved bounded-row domain.
    assert grundy((7,6,5,2,2,1))==6
    print('five-row misere diagonal certified on',count,'fine states')
    for t in range(5,15):
        assert high(3,t-1,t+2)==2 and high(3,t-1,t)==4
    print('PASS')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Do not use -O")
    low_proof()
    high_proof()
