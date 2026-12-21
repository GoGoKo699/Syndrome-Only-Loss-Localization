"""Toric linear seam-potential classifier vs the binary erasure criterion."""

from collections import defaultdict
from random import Random
from geometry import bitset, correctable, torus


def no_winding(d, mask, edge, dual):
    adj=defaultdict(list)

    def add(u,v,label):
        adj[u].append((v,label))
        adj[v].append((u,label))
    for x in range(d):
        for y in range(d):
            if mask & (1<<edge(0,x,y)):
                if dual:
                    add((x,y),(x,(y-1)%d),2*int(y==0))
                else:
                    add((x,y),((x+1)%d,y),int(x==d-1))
            if mask & (1<<edge(1,x,y)):
                if dual:
                    add((x,y),((x-1)%d,y),int(x==0))
                else:
                    add((x,y),(x,(y+1)%d),2*int(y==d-1))
    potential={}
    for v in adj:
        if v in potential:
            continue
        potential[v]=0
        stack=[v]
        while stack:
            u=stack.pop()
            for w,label in adj[u]:
                new=potential[u]^label
                if w in potential:
                    if potential[w]!=new:
                        return False
                else:
                    potential[w]=new
                    stack.append(w)
    return True


def main():
    rng=Random(20261221)
    count=0
    for d in range(3,8):
        n=2*d*d
        xs,zs,e=torus(d)
        # Explicit nontrivial cycles in primal-horizontal, primal-vertical,
        # dual-horizontal and dual-vertical directions. A single edge crossing
        # a seam is not a nontrivial cycle.
        for dual,sites in [
            (False,[e(0,x,0) for x in range(d)]),
            (False,[e(1,0,y) for y in range(d)]),
            (True,[e(1,x,0) for x in range(d)]),
            (True,[e(0,0,y) for y in range(d)]),
        ]:
            mask=bitset(sites)
            assert not no_winding(d,mask,e,dual)
            assert not correctable(xs,zs,mask)
        for site in [e(0,d-1,0),e(1,0,d-1),e(0,0,0),e(1,0,0)]:
            mask=1<<site
            assert no_winding(d,mask,e,False) and no_winding(d,mask,e,True)
            assert correctable(xs,zs,mask)
        for size in range(n+1):
            for _ in range(25):
                mask=bitset(rng.sample(range(n),size))
                topological=no_winding(d,mask,e,False) and no_winding(d,mask,e,True)
                assert topological==correctable(xs,zs,mask),(d,mask,topological)
                count+=1
    print(f'Toric seam potentials: explicit primal/dual winding and single seam-edge tests; {count} reproducibly sampled masks (25 per weight), d=3..7, agree with binary erasure criterion.')


if __name__=='__main__':
    main()
