"""Exact stabilizer updates vs isolated-site gauge law; no floating point."""

from random import Random
from geometry import torus, bitset, correctable


def anticommutes(p,q):
    x,z,_=p
    xx,zz,_=q
    return ((x & zz).bit_count()+(z & xx).bit_count())%2


def mul(p,q):
    # Representation i^phase X^x Z^z, with multiplication in displayed order.
    x,z,s=p
    xx,zz,t=q
    return x^xx,z^zz,(s+t+2*((z & xx).bit_count()%2))%4


def signed(p,s):
    return p[0],p[1],(p[2]+(2 if s==-1 else 0))%4


class StabilizerState:
    def __init__(self, n, generators):
        self.n=n
        self.gs=[]
        for p in generators:
            q=self.predict(p)
            assert q in (None,1)  # original + checks, including redundancy
            self.update(p,1)

    def key(self,p):
        return p[0] | (p[1]<<self.n)

    def predict(self,p):
        # None denotes an exactly fair outcome. A sign is deterministic.
        if any(anticommutes(p,q) for q in self.gs):
            return None
        # Build phase-retaining binary elimination pivots from commuting gens.
        pivots={}
        for g in self.gs:
            q=g
            while self.key(q):
                j=self.key(q).bit_length()-1
                if j in pivots:
                    q=mul(q,pivots[j])
                else:
                    pivots[j]=q
                    break
            else:
                assert q==(0,0,0)
        q=p
        while self.key(q):
            j=self.key(q).bit_length()-1
            if j not in pivots:
                return None
            q=mul(q,pivots[j])
        assert q[2] in (0,2)
        return 1 if q[2]==0 else -1

    def update(self,p,s):
        anti=[i for i,q in enumerate(self.gs) if anticommutes(p,q)]
        if anti:
            pivot=self.gs[anti[0]]
            for j in anti[1:]:
                self.gs[j]=mul(self.gs[j],pivot)
            self.gs[anti[0]]=signed(p,s)
        else:
            fixed=self.predict(p)
            assert fixed is None or fixed==s
            if fixed is None:
                self.gs.append(signed(p,s))


def run(d):
    xs,zs,e=torus(d)
    n=2*d*d
    originals=[(x,0,0) for x in xs]+[(0,z,0) for z in zs]
    sites=[e(0,3*i,3*j) for i in range(d//3) for j in range(d//3)]
    assert correctable(xs,zs,bitset(sites))
    sites_for_check=[]
    for x,z,_ in originals:
        support=x|z
        touched=[i for i,site in enumerate(sites) if support & (1<<site)]
        assert len(touched)<=1
        sites_for_check.append(touched[0] if touched else None)
    targeted=[j for j,i in enumerate(sites_for_check) if i is not None]
    comparisons=0
    for subset in range(1<<len(sites)):
        loss=bitset(q for i,q in enumerate(sites) if subset & (1<<i))
        punctured=[(x & ~loss,z & ~loss,s) for x,z,s in originals]
        for trial in range(4):
            rng=Random(100000*d+1000*subset+trial)
            state=StabilizerState(n, originals)
            gauges={}
            report=1
            for step in range(64):
                # Mix active candidates and other checks; next check depends on
                # previous noisy report to exercise conditional adaptive paths.
                pool=targeted if (report==1 or step%3!=0) else range(len(originals))
                j=pool[rng.randrange(len(pool))]
                site=sites_for_check[j]
                axis='X' if j<len(xs) else 'Z'
                if site is None or not subset & (1<<site):
                    expected=1
                elif site not in gauges or gauges[site][0]!=axis:
                    expected=None
                else:
                    expected=gauges[site][1]
                observed=state.predict(punctured[j])
                assert observed==expected,(d,subset,trial,step,j,observed,expected)
                ideal=observed if observed is not None else rng.choice((-1,1))
                state.update(punctured[j],ideal)
                if site is not None and subset & (1<<site):
                    gauges[site]=(axis,ideal)
                report=ideal*(-1 if rng.randrange(4)==0 else 1)
                comparisons+=1
    print(f'd={d}: all {1<<len(sites)} isolated-site masks; {comparisons} exact ideal-conditionals vs gauge oracle on fixed-seed report-adaptive paths.')


if __name__=='__main__':
    run(3)
    run(6)
