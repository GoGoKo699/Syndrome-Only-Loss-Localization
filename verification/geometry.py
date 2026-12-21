"""Independent binary-support and erasure-correctability checks; standard library."""



def bitset(sites):
    return sum(1 << j for j in set(sites))


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            j = row.bit_length() - 1
            if j in pivots:
                row ^= pivots[j]
            else:
                pivots[j] = row
                break
    return len(pivots)


def torus(d):
    def edge(direction, x, y):
        return direction * d * d + (x % d) * d + y % d

    xs, zs = [], []
    for x in range(d):
        for y in range(d):
            xs.append(bitset([edge(0, x, y), edge(0, x-1, y),
                              edge(1, x, y), edge(1, x, y-1)]))
            zs.append(bitset([edge(0, x, y), edge(0, x, y+1),
                              edge(1, x, y), edge(1, x+1, y)]))
    return xs, zs, edge


def rotated(d):
    xs, zs = [], []
    for i in range(-1, d):
        for j in range(-1, d):
            coords = [(x, y) for x in (i, i+1) for y in (j, j+1)
                      if 0 <= x < d and 0 <= y < d]
            parity = (i+j) % 2
            if (len(coords) == 4 or
                len(coords) == 2 and ((i in (-1, d-1) and parity == 0) or
                                     (j in (-1, d-1) and parity == 1))):
                (xs if parity == 0 else zs).append(bitset(x*d+y for x,y in coords))
    return xs, zs


def signature(xs, zs, loss):
    return tuple((x & z & loss).bit_count() % 2 for x in xs for z in zs)


def random_vertices(xs, zs, loss):
    return (tuple(i for i, x in enumerate(xs)
                  if any((x & z & loss).bit_count() % 2 for z in zs)),
            tuple(j for j, z in enumerate(zs)
                  if any((x & z & loss).bit_count() % 2 for x in xs)))


def correctable(xs, zs, loss):
    # Pure-Pauli normalizer dimension supported on loss vs stabilizer subspace.
    for own, other in [(xs, zs), (zs, xs)]:
        normalizer = loss.bit_count() - rank(r & loss for r in other)
        stabilizer = rank(own) - rank(r & ~loss for r in own)
        assert normalizer >= stabilizer
        if normalizer != stabilizer:
            return False
    return True


def audit_graph(xs, zs, n, expected_k):
    assert all((x & z).bit_count() % 2 == 0 for x in xs for z in zs)
    assert n-rank(xs)-rank(zs) == expected_k
    edges = {x & z for x in xs for z in zs if x & z}
    assert all(r.bit_count() == 2 for r in edges)
    assert rank(edges) == n-1  # binary M kernel exactly {0, all ones}
    adj = [set() for _ in range(n)]
    for r in edges:
        a = (r & -r).bit_length()-1
        b = (r ^ (1 << a)).bit_length()-1
        adj[a].add(b)
        adj[b].add(a)
    seen = {0}
    stack = [0]
    while stack:
        for j in sorted(adj[stack.pop()] - seen):
            seen.add(j)
            stack.append(j)
    assert len(seen) == n
    # Recover a fixed nontrivial mask via independent graph propagation.
    mask = bitset(j for j in range(n) if (j*j+3*j+1) % 11 < 3)
    assigned = {0: 0}
    stack = [0]
    while stack:
        i = stack.pop()
        for j in sorted(adj[i]):
            q = assigned[i] ^ ((mask >> i) & 1) ^ ((mask >> j) & 1)
            if j in assigned:
                assert assigned[j] == q
            else:
                assigned[j] = q
                stack.append(j)
    estimate = bitset(j for j in assigned if assigned[j])
    assert estimate in (mask, mask ^ ((1 << n)-1))
    return len(edges)


def main():
    for d in range(3, 15):
        xs, zs, e = torus(d)
        n = 2*d*d
        edge_count = audit_graph(xs, zs, n, 2)
        xx, zz = rotated(d)
        assert len(xx)+len(zz) == d*d-1
        rotated_count = audit_graph(xx, zz, d*d, 1)
        candidates = bitset(e(0,3*i,3*j) for i in range(d//3) for j in range(d//3))
        assert candidates.bit_count() == (d//3)**2
        assert all((r & candidates).bit_count() <= 1 for r in xs+zs)
        for j in range(n):
            site = 1 << j
            if candidates & site:
                assert sum(bool(r & site) for r in xs) == 2
                assert sum(bool(r & site) for r in zs) == 2
        assert correctable(xs, zs, candidates)  # all subsets then correctable
        if d >= 4:
            a = bitset([e(0,0,0), e(0,-1,1), e(1,-1,1)])
            b = bitset([e(0,0,0), e(1,0,0), e(1,-1,1)])
            assert correctable(xs, zs, a) and correctable(xs, zs, b)
            assert a != b and a.bit_count() == b.bit_count() == 3
            assert random_vertices(xs, zs, a) == random_vertices(xs, zs, b)
            expected = (tuple(sorted([0,1,d,(d-1)*d+1,(d-1)*d+2])),
                        tuple(sorted([0,d-1,(d-2)*d+1,(d-1)*d,(d-1)*d+1])))
            assert random_vertices(xs,zs,a) == expected
            assert signature(xs, zs, a) != signature(xs, zs, b)
            assert ((xs[0] & zs[0] & a).bit_count() % 2 !=
                    (xs[0] & zs[0] & b).bit_count() % 2)
        print(f'd={d}: toric {edge_count} and rotated {rotated_count} graph edges; rank and BFS checked; isolated candidates={candidates.bit_count()}' + ('; equal-vertex collision checked' if d>=4 else ''))
    xs = [bitset(range(6)),bitset(range(3,9))]
    zs = [bitset([i,i+1]) for i in (0,1,3,4,6,7)]
    a,b = bitset([0,1]),bitset([2])
    assert correctable(xs,zs,a) and correctable(xs,zs,b)
    assert signature(xs,zs,a) == signature(xs,zs,b)
    print('Shor: GF(2) correctability and unequal-mask/equal-signature collision checked.')


if __name__ == '__main__':
    main()
