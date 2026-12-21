"""Small exact probability checks and numerical endpoint diagnostics."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import ceil, comb, exp, inf, log, log1p


def schedule(reports):
    j=len(reports)
    if j==0:
        return (0,'X')
    if j==1:
        return (0,'X' if reports[-1]==0 else 'Z')
    if j==2:
        return (1,'Z')
    if j==3:
        return (0,'Z' if reports[-1]==0 else 'X')
    if j==4:
        return (1,'Z' if reports[-1]==0 else 'X')
    return (1,'X' if reports[-1]==0 else 'Z')


def exact_reports(loss,p,oracle):
    result=defaultdict(Fraction)

    def walk(reports,cache,weight):
        if len(reports)==6:
            result[reports]+=weight
            return
        site,axis=schedule(reports)
        # Direct experiment: intact sites always have outcome zero. Oracle:
        # generate potential signs as if all sites were lost. Cache same type.
        if oracle or loss[site]:
            old=cache.get(site)
            choices=[(old[1],Fraction(1))] if old and old[0]==axis else [(0,Fraction(1,2)),(1,Fraction(1,2))]
        else:
            choices=[(0,Fraction(1))]
        for potential,wp in choices:
            next_cache=cache.copy()
            if oracle or loss[site]:
                next_cache[site]=(axis,potential)
            # potential=1: a fresh oracle BSC(p) observation of the actual loss
            # bit. potential=0: an independent BSC(p) observation of zero.
            ideal=potential*loss[site] if oracle else potential
            for bit,wq in ((ideal,1-p),(1-ideal,p)):
                if wq:
                    walk(reports+(bit,),next_cache,weight*wp*wq)
    walk((),{},Fraction(1))
    assert sum(result.values())==1
    return dict(result)


def test_oracle():
    for hidden in product((0,1),repeat=2):
        for p in (Fraction(0),Fraction(1,32),Fraction(1,4),Fraction(49,100)):
            assert exact_reports(hidden,p,False)==exact_reports(hidden,p,True)
    print('BSC stronger-oracle simulation: exact full 6-report distributions, 4 hidden masks x 4 flip rates, adaptive schedule with first/switch/repeat measurements.')


def test_map():
    for s in range(1,4):
        for m in range(1,4):
            actual=Fraction(0)
            for observation in product(range(1<<m),repeat=s):
                best=Fraction(0)
                for hidden in product((0,1),repeat=s):
                    weight=Fraction(1,1<<s)
                    for bit,value in zip(hidden,observation):
                        weight*=Fraction(1,1<<m) if bit else int(value==0)
                    best=max(best,weight)
                actual+=best
            assert actual==(1-Fraction(1,1<<(m+1)))**s
    print('Noiseless independent-coin oracle: exact MAP success formula for s,m=1..3.')


def kl(a,b):
    return a*(log(a)-log(b))+(1-a)*(log1p(-a)-log1p(-b))


def discrimination(p):
    return inf if p==0 else (1-2*p)*(log1p(-p)-log(p))


def test_pair_mismatch():
    for p in (Fraction(0),Fraction(1,32),Fraction(1,4),Fraction(49,100)):
        for odd in (False,True):
            mismatch=Fraction(0)
            for a,b in product((0,1),repeat=2):
                # Optional initial ideal A fair here; mismatch independent of it.
                w=Fraction(1,4) if odd else Fraction(int(a==b),2)
                for f,g in product((0,1),repeat=2):
                    if (a^f)!=(b^g):
                        mismatch+=w*(p if f else 1-p)*(p if g else 1-p)
            assert mismatch==(Fraction(1,2) if odd else 2*p*(1-p))
    print('Exact pair mismatch: commute -> 2p(1-p); anticommute -> 1/2, at 4 rational flip rates.')


def test_numeric_bounds():
    assert discrimination(0)==inf
    small=[1/32]+[2.0**(-j) for j in range(5,101)] + [10.0**(-j) for j in range(2,301)]
    ratios=[]
    for p in small:
        q=2*p*(1-p)
        rat=kl(.25,q)/discrimination(p)
        assert 0.035<rat<.26  # finite diagnostic only; not a proved uniform estimate
        ratios.append(rat)
    high=[1/32+(0.5-1/32)*j/1000 for j in range(1000)]+[.5-2.0**(-j) for j in range(2,51)]
    ratios_hi=[discrimination(p)/(1-2*p)**2 for p in high]
    assert min(ratios_hi)>1.99 and max(ratios_hi)<4
    # Repeated reports: choose the advertised conservative odd majority size.
    for p in (0.03125,.1,.2,.3,.4,.45,.49,.499,.49999,.5-2**-20):
        bias=1-2*p
        m=ceil(2*log(8)/(bias*bias))
        m+=1-m%2
        assert exp(-m*bias*bias/2) <= .125*(1+1e-14)
        if m<=500:
            exact=sum(comb(m,j)*p**j*(1-p)**(m-j) for j in range(m//2+1,m+1))
            assert exact<=.125
    assert kl(.25,.5)>0 and kl(3/8,.25)>0 and kl(3/8,.5)>0
    print('Finite numeric diagnostics: D(1/4 || 2p(1-p))/D(p) on low-p grid '
          f'in [{min(ratios):.5f},{max(ratios):.5f}]; D(p)/(1-2p)^2 on high-p grid '
          f'in [{min(ratios_hi):.5f},{max(ratios_hi):.5f}]; majority/Chernoff endpoint checks passed.')


if __name__=='__main__':
    test_oracle()
    test_map()
    test_pair_mismatch()
    test_numeric_bounds()
