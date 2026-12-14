#!/usr/bin/env python3
"""Exact all-shapes checks through small area, plus q-series coefficients."""
from math import isqrt
from verify_structural import score, grundy
import sys

def parts(n, maxpart=None):
    if n==0:
        yield ()
        return
    for i in range(1, min(n,n if maxpart is None else maxpart)+1):
        for p in parts(n-i,i):
            yield (i,)+p

def qseries(N):
    L=isqrt(2*N)+1
    # coef[k][j] is [z^j] Π_{i=1}^k 1/(1-z^i); z=q².
    coef=[[1]+[0]*(N//2)]
    for k in range(1,L+1):
        v=coef[-1].copy()
        for j in range(k,len(v)):
            v[j]+=v[j-k]
        coef.append(v)
    a=[[0]*(N+1) for _ in range(4)]
    for k in range(L+1):
        base=k*(k+1)//2
        for t in range(k+1):
            u=base+2*t
            if u>N:
                break
            p,r=coef[k-t],coef[t]
            M=(N-u)//2
            for i in range(M+1):
                if p[i]:
                    for j in range(M-i+1):
                        if r[j]:
                            a[k%4][u+2*(i+j)]+=p[i]*r[j]
    return a

def main(N=50):
    series=qseries(N)
    ls=[]
    M=min(37,N)
    print('area, partitions, normal P, misere P, normal-only, misere-only')
    for n in range(M+1):
        a=0
        s=[0,0,0,0]
        e=[0]*4
        for p in parts(n):
            a+=1
            k,l,r,d=score(p)
            even=(not p or (p[0]+len(p))%2==0)
            normals=even and d%2==0
            miseres=even and ((k==d)==(d%2==1))
            if n<=24:
                assert normals==(grundy(p)==0)
                assert miseres==(grundy(p,True)==0)
            s[0]+=normals
            s[1]+=miseres
            s[2]+=normals and not miseres
            s[3]+=miseres and not normals
            if k==d:
                e[k%4]+=1
        assert e==[series[j][n] for j in range(4)]
        assert s[0]-s[1]==s[2]-s[3]
        assert s[2]==e[0]+e[2] and s[3]==e[1]+e[3]
        print(n,a,*s,sep=',')
    print('PASS: exact coefficient counts through',M)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Do not use -O')
    main(int(sys.argv[1]) if len(sys.argv)>1 else 50)
