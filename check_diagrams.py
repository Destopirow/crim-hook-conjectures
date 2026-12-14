#!/usr/bin/env python3
"""Independent finite diagnostics, not part of the all-size proofs.
No encoding from the Lean source is used to evaluate the game.
"""
from functools import cache
from itertools import product, zip_longest
import sys
if not __debug__:
    sys.exit('Do not run this script with Python -O.')

@cache
def nim(board):
    """Delete one actual row or column; compute mex."""
    if not board:
        return 0
    values = {nim(board[:i] + board[i+1:]) for i in range(len(board))}
    for j in range(1, board[0]+1):
        next_board = tuple(q - (q >= j) for q in board if q != 1 or j != 1)
        values.add(nim(next_board))
    value = 0
    while value in values:
        value += 1
    return value

@cache
def partitions(w,h):
    return ((),) if w*h==0 else ((),) + tuple((a,)+t for a in range(1,w+1) for t in partitions(a,h-1))

def parity_self(board):
    if not board:
        return True
    heights = tuple(sum(r>=j for r in board) for j in range(1,board[0]+1))
    return all((x-y)%2==0 for x,y in zip_longest(board,heights,fillvalue=0))

def odd_nested(board):
    if board==(1,):
        return True
    if not board or len(board)!=board[0] or len(board)%2==0:
        return False
    return odd_nested(tuple(x-1 for x in board[1:] if x>1))

boards=partitions(9,9)
tested=0
for b in boards:
    if parity_self(b):
        tested+=1
        assert (nim(b)>0)==odd_nested(b),b
print(f'C9 direct Young diagrams: {tested} parity self-conjugate boards of {len(boards)}; all passed')

def meld(a,b):
    return tuple(a[0]+q for q in b)+a

thick = {(c,)*a+(b,)*(r-a) for r,c in product(range(2,7),repeat=2)
         for a in range(2,r+1) for b in range(2,c+1)}
losing_thick=sorted(b for b in thick if nim(b)==0)
for a,b in product(losing_thick,repeat=2):
    assert nim(meld(a,b))==0,(a,b)
print(f'C7 direct Young diagrams: {len(losing_thick)**2} ordered losing-thick-hook pairs; all passed')

tested=0
for r,c in product(range(1,10),repeat=2):
    outer=(c,)+(1,)*(r-1)
    if nim(outer)!=0:
        continue
    for inner in partitions(c-1,r-1):
        if nim(inner)!=0:
            continue
        stacked=(c,)+tuple(q+1 for q in inner)+(1,)*(r-1-len(inner))
        assert nim(stacked)==0,(r,c,inner)
        tested+=1
print(f'C8 direct Young diagrams: {tested} valid losing-hook and losing-board stacks; all passed')

def pairs(board):
    from itertools import groupby
    previous = 0
    out = []
    for width, rows in groupby(reversed(board)):
        out.append((width-previous, sum(1 for _ in rows)))
        previous = width
    return out

def left(xs):
    return next((i for i,(a,b) in enumerate(xs) if a!=1 or not b%2),len(xs))

def right(xs):
    return left([(b,a) for a,b in reversed(xs)])

odd_perimeter = 0
for b in boards:
    if not b:
        assert nim((1,1))>0
        continue
    p = pairs(b)
    a0,b0=p[0]
    k=len(p)
    L,R=left(p),right(p)
    even=(len(b)+b[0])%2==0
    odd_perimeter += not even
    assert (nim((b[0],b[0])+b)==0) == (even and L%2==0),b
    if a0==1:
        L2=L
        R2=k-1 if R==k else R
    else:
        L2=0
        t=right(p[1:])
        R2=t+int(t==k-1 and a0%2==0 and b0==1)
        k+=1
    assert (nim(b+(1,1))==0) == (even and min(k,L2+R2)%2==0),b
print(f'Both padding formulas checked against {2*(len(boards)-1)} direct nonempty-diagram games, including {odd_perimeter} odd-rank starting positions.')
