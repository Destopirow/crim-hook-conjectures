#!/usr/bin/env python3
"""Independent diagnostics using Ferrers moves and exact series coefficients."""
from functools import cache
from itertools import groupby
from fractions import Fraction
import sys
if not __debug__:
    sys.exit("Do not use -O for the outcome checks.")

@cache
def outcomes(d):
    if not d:
        return True, False
    ns = ms = True
    followers = {d[:i]+d[i+1:] for i in range(len(d))}
    for j in range(1,d[0]+1):
        followers.add(tuple(n-(n>=j) for n in d if j>1 or n>1))
    for f in followers:
        a,b = outcomes(f)
        ns &= not a
        ms &= not b
        if not (ns or ms):
            break
    return ns,ms

def enumerate_boards(length):
    if length == 0:
        yield ()
    elif length >= 2:
        for n in range(1<<(length-2)):
            binary='0'+format(n,f'0{length-2}b')+'1' if length>2 else '01'
            width=0
            rows=[]
            for ch in binary:
                if ch=='0':
                    width+=1
                else:
                    rows.append(width)
            yield tuple(reversed(rows))

def predicted(board):
    a = [(w,len(tuple(rows))) for w,rows in groupby(reversed(board))]
    b = [(w-(a[i-1][0] if i else 0),h) for i,(w,h) in enumerate(a)]
    left = next((i for i,(x,y) in enumerate(b) if x!=1 or y%2!=1),len(b))
    right = next((i for i,(x,y) in enumerate(reversed(b)) if y!=1 or x%2!=1),len(b))
    cut = min(len(b),left+right)
    par = len(board)+(board[0] if board else 0)
    normal_loss = par%2==0 and cut%2==0
    misere_loss = par%2==0 and (cut%2==1 if cut==len(b) else cut%2==0)
    return normal_loss,misere_loss

def count_formula(size):
    if size%2 or size==1: return 0,0
    n=size//2
    if n<4:
        return ((1,0,2,11)[n],(0,1,3,10)[n])
    ans=10*4**(n-3)
    return ans,ans

seen=0
for length in range(17):
    total=[0,0]
    for d in enumerate_boards(length):
        observed=outcomes(d)
        assert observed==predicted(d), (d,observed,predicted(d))
        for j,val in enumerate(observed):
            total[j]+=val
        seen+=1
    assert tuple(total)==count_formula(length),(length,total)
print(f"PASS: direct diagram game outcomes for all {seen} partitions of perimeter at most 16.")

N=64
def basis(*v):
    return list(map(Fraction,v))+[Fraction(0)]*(N-len(v))
def add(a,b):
    return [x+y for x,y in zip(a,b)]
def neg(a):
    return [-x for x in a]
def sub(a,b):
    return add(a,neg(b))
def div2(a):
    return [x/2 for x in a]
def mul(a,b):
    c=basis(0)
    for i,x in enumerate(a):
        for j,y in enumerate(b[:N-i]):
            c[i+j]+=x*y
    return c
def inv(a):
    assert a[0]==1
    c=basis(1)
    for i in range(1,N):
        c[i]=-sum(a[j]*c[i-j] for j in range(1,i+1))
    return c
one=basis(1)
P=[Fraction(max(i-1,0)) for i in range(N)]
F=[Fraction(i>=2 and i%2==0) for i in range(N)]
I=basis(0,0,1)
minus=inv(sub(one,F))
plus=inv(add(one,F))
C=add(add(sub(P,add(F,F)),I),mul(mul(sub(P,F),sub(P,F)),inv(sub(one,P))))
C_even=[x if i%2==0 else 0 for i,x in enumerate(C)]
end_even=div2(add(mul(minus,minus),mul(plus,plus)))
H1=mul(sub(one,I),mul(minus,minus))
Hneg=mul(add(one,I),mul(plus,plus))
normal=add(mul(C_even,end_even),div2(add(H1,Hneg)))
misere=sub(normal,Hneg)
for i in range(N):
    assert (normal[i],misere[i])==count_formula(i),(i,normal[i],misere[i])
print(f"PASS: exact power-series reconstruction through degree {N-1}.")
