#!/usr/bin/env python3
"""Independent finite tests. All exact integer arithmetic, stdlib only."""
from functools import cache
from itertools import product, groupby
from collections import Counter
import sys

def conjugate(p):
    return tuple(sum(x >= j for x in p) for j in range(1, 1 + (p[0] if p else 0)))

def followers(p):
    for i,x in enumerate(p):
        if i==0 or x!=p[i-1]:
            yield p[:i]+p[i+1:]
    for x in set(p):
        # delete column x (other columns of the same height give same result)
        yield tuple(y-(y>=x) for y in p if y-(y>=x)>0)

@cache
def grundy(p,misere=False):
    if not p:
        return int(misere)
    options={grundy(q,misere) for q in followers(p)}
    g=0
    while g in options:
        g+=1
    return g

def word(p):
    s=[]
    cur=0
    for x in reversed(p):
        s.extend(('0'*(x-cur),'1'))
        cur=x
    return ''.join(s)

def partition(w):
    ans=[]
    n=0
    for ch in w:
        n+=ch=='0'
        if ch=='1':
            ans.append(n)
    return tuple(reversed(ans))

def score(p):
    a=list(len(list(run)) for _,run in groupby(word(p)))
    k=len(a)//2
    l=s=0
    while l<k and a[2*l]==1 and a[2*l+1]%2:
        l+=1
    while s<k and a[2*(k-s-1)]%2 and a[2*(k-s-1)+1]==1:
        s+=1
    return k,l,s,min(k,l+s)

def all_partitions(perimeter):
    yield ()
    for n in range(2,perimeter+1):
        for j in range(2**(n-2)):
            yield partition('0'+(format(j, f'0{n-2}b') if n>2 else '')+'1')

def meld(p,q):
    return tuple(p[0]+x for x in q)+p

def stack(r,c,p):
    assert len(p)<r and (not p or p[0]<c)
    return (c,)+tuple(x+1 for x in p)+(1,)*(r-1-len(p))

def peel_odd_square_hooks(p):
    if p==(1,):
        return True
    if not p or p[0]!=len(p) or p[0]%2!=1:
        return False
    t=tuple(x-1 for x in p[1:] if x>1)
    return (bool(t) and t[0]<p[0] and len(t)<len(p)
            and p==stack(len(p),p[0],t) and peel_odd_square_hooks(t))

def main(N=15):
    tally=Counter()
    thick=[]
    normal=Counter()
    misere=Counter()
    for p in all_partitions(N):
        tally['positions']+=1
        c=p[0] if p else 0
        r=len(p)
        n=r+c
        assert n==len(word(p))
        assert partition(word(p))==p
        assert set(followers(p))=={
            partition((word(p)[:i]+word(p)[i+1:]).lstrip('1').rstrip('0'))
            for i in range(n)
        }
        k,l,s,d=score(p)
        los=grundy(p)==0
        assert los==(n%2==0 and d%2==0)
        normal[n]+=int(los)
        # Also test the new misere outcome formula on all words.
        ml=grundy(p,True)==0
        misere[n]+=int(ml)
        assert ml==(n%2==0 and ((d==k)==(d%2==1)))
        if p:
            q= (p[0],p[0])+p
            assert (grundy(q)==0)==(n%2==0 and l%2==0)
            # Check both bottom-padding branches directly from the pairs.
            aa=[len(list(run)) for _,run in groupby(word(p))]
            a,b=aa[:2]
            if a==1:
                newd=min(k,l+s-int(s==k))
            else:
                t=min(k-1,s)
                newd=t+int(t==k-1 and a%2==0 and b==1)
            assert (grundy(p+(1,1))==0)==(n%2==0 and newd%2==0)
            tally['padding checks']+=2
        pT=conjugate(p)
        if all((a-b)%2==0 for a,b in zip(p+(0,)*c,pT+(0,)*r)):
            assert (not los)==peel_odd_square_hooks(p)
            tally['parity-self-conjugate checks']+=1
        if los and p:
            for rr,cc in product(range(r+1,r+5),range(c+1,c+5)):
                if (rr+cc)%2 or rr+cc>N+2:
                    continue
                assert grundy(stack(rr,cc,p))==0
                tally['stack checks']+=1
        if los and len(set(p))==2 and p[-1]>=2 and p[:2]==(c,c) and n<=9:
            thick.append(p)
    for p,q in product(thick,repeat=2):
        assert grundy(meld(p,q))==0
        tally['thick-hook meld checks']+=1
    for p,q,z in product(thick,repeat=3):
        if len(p)+p[0]+len(q)+q[0]+len(z)+z[0]<=22:
            assert grundy(meld(meld(p,q),z))==0
            tally['three thick-hook meld checks']+=1
    for n in range(N+1):
        if n%2:
            a=b=0
        elif n<=6:
            a=(1,0,2,11)[n//2]
            b=(0,1,3,10)[n//2]
        else:
            a=b=10*4**(n//2-3)
        assert (normal[n],misere[n])==(a,b)
    print('perimeter, normal P, misere P:')
    for n in range(0,N+1,2):
        print(n, normal[n], misere[n])
    for k,v in tally.items():
        print(k+':',v)
    print('PASS')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Do not use -O")
    main(int(sys.argv[1]) if len(sys.argv)>1 else 15)
