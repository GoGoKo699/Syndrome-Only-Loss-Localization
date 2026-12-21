"""Exact integer-amplitude checks of the CSS moment and history claims."""

from itertools import combinations
from geometry import bitset, correctable

X = [bitset(range(6)), bitset(range(3, 9))]
Z = [bitset([i, i+1]) for i in (0, 1, 3, 4, 6, 7)]


def logical_word(logical):
    # Unnormalized ((|000> +/- |111>)^tensor 3), with norm squared 8.
    return {sum(7 << (3*j) for j in range(3) if g & (1 << j)):
            (-1)**(logical*g.bit_count()) for g in range(8)}


def norm2(v):
    return sum(a*a for a in v.values())


def inner(u, v):
    return sum(u.get(b, 0)*a for b,a in v.items())


def apply_word(v, x, z):
    # X^x Z^z (Z acts first), real signed permutation.
    return {b ^ x: (-1)**((b & z).bit_count() % 2)*a for b,a in v.items()}


def project_unnormalized(v, pauli, s):
    # Multiply by I+sP; the true projector includes an additional /2.
    x,z = pauli
    out = v.copy()
    for b,a in apply_word(v,x,z).items():
        out[b] = out.get(b,0) + s*a
    return {b:a for b,a in out.items() if a}


def supports_for_mask(loss):
    return [(x & ~loss,0) for x in X]+[(0,z & ~loss) for z in Z]


def moment_check():
    logicals = (logical_word(0),logical_word(1))
    masks = [bitset(c) for r in range(3) for c in combinations(range(9),r)]
    count = 0
    for loss in masks:
        assert correctable(X,Z,loss)
        checks = supports_for_mask(loss)
        for exponents in range(1 << len(checks)):
            x,z = 0,0
            for j,(xx,zz) in enumerate(checks):
                if exponents & (1 << j):
                    x ^= xx
                    z ^= zz
            radical = all(((x & zz).bit_count()+(z & xx).bit_count())%2==0
                          for xx,zz in checks)
            images = [apply_word(v,x,z) for v in logicals]
            # Entire logical 2 x 2 compression on two orthogonal code words:
            # radical -> identity, nonradical -> zero, including cross terms.
            for i,left in enumerate(logicals):
                for j,right in enumerate(images):
                    assert inner(left,right) == (8 if radical and i==j else 0)
            count += 1
    print(f'Shor: {len(masks)} correctable masks x {1<<len(X+Z)} canonical words = {count} full logical-compression checks.')


def gauge_branch(last_axis,last_sign,fair,check,sign):
    # For the specific equal-signature Shor pair, only X0 and Z1 are active.
    axis = {0: 'X', 3: 'Z'}.get(check)
    if axis is None:
        return None if sign == -1 else (last_axis,last_sign,fair)
    if axis == last_axis:
        return None if sign != last_sign else (last_axis,last_sign,fair)
    return (axis,sign,fair+1)


def history_check():
    masks = [bitset([0,1]),bitset([2])]
    logicals = [logical_word(j) for j in (0,1)]
    checks = [supports_for_mask(mask) for mask in masks]
    # Four vectors: both masks x both logical basis inputs.
    start = [v for _ in masks for v in logicals]
    counts = [0,0,0,0,0]

    def recurse(depth, vectors, gauge):
        if depth == 4:
            return
        for check in range(len(X)+len(Z)):
            for sign in (-1,1):
                branch = gauge_branch(*gauge,check,sign)
                outputs = [project_unnormalized(v,checks[j//2][check],sign)
                           for j,v in enumerate(vectors)]
                counts[depth+1] += 1
                for v in outputs:
                    if branch is None:
                        assert norm2(v) == 0
                    else:
                        assert norm2(v)*(1 << branch[2]) == 8*4**(depth+1)
                # Zero probability entails all longer continuations also zero.
                if branch is not None:
                    recurse(depth+1,outputs,branch)
    recurse(0,start,(None,None,0))
    print(f'Shor equal-signature pair: exact direct vs abstract-gauge branch tests at depths 1..4 = {counts[1:]}; each tested for both masks and both logical basis inputs.')

    # Distinguishable signature: X0, Z0, X0 on singleton losses at sites 0 vs 2.
    for site,expected in [(0,1),(2,0)]:
        checks0=supports_for_mask(1<<site)
        mismatch_weight=0
        for a in (-1,1):
            for b in (-1,1):
                v=logical_word(0)
                for j,s in [(0,a),(2,b),(0,-a)]:
                    v=project_unnormalized(v,checks0[j],s)
                mismatch_weight+=norm2(v)
        assert mismatch_weight == expected * 8 * 4**3 // 2
    print('Shor singleton ABA: exact mismatch probabilities 1/2 and 0 for distinct signatures checked.')


if __name__ == '__main__':
    moment_check()
    history_check()
