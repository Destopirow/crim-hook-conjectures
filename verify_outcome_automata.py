#!/usr/bin/env python3
"""Finite-state proof of both CRIM outcome rules. Stdlib, no samples needed.

The input alphabet is {0,1}. The automata recognize the score formulas, and
a second exact product exploration checks both game recursions on ALL words.
"""
from collections import deque

def make(misere):
    # (a,b,lpar,spar,kpar,all_left,saturation,length-parity).
    # a,b: 0 = not started, 1 = singleton, 2 = positive even, 3 = odd >=3.
    start=(0,0,0,0,0,True,True,0)
    def completed(a,b,l,s,k,al,sat,p):
        L=(a==1 and b%2==1)
        R=(b==1 and a%2==1)
        return (l^int(al and L), (s^1) if R else 0, k^1,
                al and L, (sat and R) or (al and L))
    def yes(x):
        if x is None:
            return False
        a,b,l,s,k,al,sat,p=x
        if a==b==0:
            return not misere
        if b==0 or p:
            return False
        l,s,k,al,sat=completed(*x)
        if sat:
            return bool(k)==misere
        return l==s
    def incr(n):
        return (1,2,3,2)[n]
    def step(x,c):
        if x is None:
            return None
        a,b,l,s,k,al,sat,p=x
        if c==1 and a==0:
            return None  # leading one, not a canonical input
        if c==0 and b:
            l,s,k,al,sat=completed(*x)
            return (1,0,l,s,k,al,sat,p^1)
        return (a,incr(b),l,s,k,al,sat,p^1) if c else (incr(a),b,l,s,k,al,sat,p^1)
    states=[start]
    idx={start:0}
    tr=[]
    for x in states:
        row=[]
        for c in (0,1):
            y=step(x,c)
            if y not in idx:
                idx[y]=len(states)
                states.append(y)
            row.append(idx[y])
        tr.append(row)
    flags=[yes(x) for x in states]
    classes=[int(f) for f in flags]
    while True:
        sub={}
        new=[sub.setdefault((flags[i],classes[a],classes[b]),len(sub))
             for i,(a,b) in enumerate(tr)]
        if new==classes:
            break
        classes=new
    out=[None]*len(set(classes))
    accepts=[None]*len(out)
    for x,(a,b) in enumerate(tr):
        out[classes[x]]=(classes[a],classes[b])
        accepts[classes[x]]=flags[x]
    return out,accepts,classes[0],len(states)

def proof(misere):
    tr,yes,init,nraw=make(misere)
    # A trim-reader state is (live DFA state, last complete DFA state).
    # Leading ones ignored; trailing zeros update only the live state.
    def feed(x,c):
        live,done=x
        if live<0 and c==1:
            return x
        live=tr[init if live<0 else live][c]
        return (live,live if c else done)
    start=(init,0,(-1,init),())
    seen={start}
    q=deque([start])
    while q:
        f,kind,keep,removed=q.popleft()
        # Kind 0 is empty, 1 ends in zero, 2 ends in one, 3 started with one.
        legal=kind in (0,2)
        expected=legal and not (kind==0 and misere) and all(not yes[x[1]] for x in removed)
        assert yes[f]==expected, (misere,f,kind,keep,removed)
        for c in (0,1):
            ff=tr[f][c]
            if kind==3 or (kind==0 and c==1):
                state=(ff,3,(-1,init),())
            else:
                # Either the deletion occurs now, or it occurred previously.
                opts={keep}
                opts.update(feed(x,c) for x in removed)
                state=(ff,1+c,feed(keep,c),tuple(sorted(opts)))
            if state not in seen:
                seen.add(state)
                q.append(state)
    print('misere' if misere else 'normal', 'raw formula states',nraw,
          'minimal DFA states',len(tr),'proof product states',len(seen))

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Do not use -O')
    proof(False)
    proof(True)
    print('PASS: universal recursion identities for both score formulas.')
