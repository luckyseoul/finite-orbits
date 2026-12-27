"""Standalone exact checks for the four component proofs. Python 3.9+, standard library.
The finite certificates use lemmas stated in finite-orbits.tex. No network or data files.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb, gcd, isqrt


def require(condition, reason):
    if not condition:
        raise ArithmeticError(reason)


def is_prime(p):
    return p >= 2 and all(p % f for f in range(2, isqrt(p) + 1))


# First-principles finite-field tests. Group all remaining indices by their
# whole square-character signature at each selected split prime.
@lru_cache(maxsize=None)
def embeddings(d, p):
    # Return all generators of the order-d subgroup of F_p^*.
    require(is_prime(p) and (p-1) % d == 0, (d, p))
    group = {pow(x, (p-1)//d, p) for x in range(1, p)}
    require(len(group) == d, (d, p))
    prime_factors = [j for j in range(2, d+1) if d % j == 0 and is_prime(j)]
    return tuple(sorted(x for x in group
                        if all(pow(x, d//j, p) != 1 for j in prime_factors)))


def certify(n, indices):
    if len(indices) <= 2:
        return 0  # Klein–Gordon Lemma 4.3, with the frequency 2 removed.
    common = gcd(n, *indices)
    d = n // common
    indices = [k // common for k in indices]
    for p in range(1+d, 1+201*d, d):
        if p == 2 or not is_prime(p):
            continue
        # At each embedding use the two square classes. A zero residue gives
        # no separation, so discard the entire embedding if it occurs.
        classes = [indices]
        for z in embeddings(d, p):
            signs = {}
            for k in indices:
                x = pow(z, k, p)
                y = (3 - x - pow(x, -1, p)) % p
                if not y:
                    break
                signs[k] = pow(y, (p-1)//2, p)
            else:
                classes = [[k for k in group if signs[k] == tag]
                           for group in classes for tag in (1, p-1)]
                classes = [group for group in classes if group]
                if max(map(len, classes)) <= 2:
                    break
        if len(classes) > 1:
            require(sorted(sum(classes, [])) == indices, (n, indices))
            return len(classes)-1 + sum(certify(d, g) for g in classes)
    raise ArithmeticError(('inconclusive at reduced period', d, indices))


def kg():
    count = 0
    for n in range(1, 601):
        indices = [k for k in range(n//2+1) if 3*k != n]
        count += certify(n, indices)
    print('PASS Klein-Gordon periods 1 through 600, binary splits', count)


# Ascending coefficient lists. No floating point or symbolic packages.
def trim(a):
    while a and not a[-1]:
        a.pop()
    return a


def gcd_mod(a, b, p):
    a = trim([v % p for v in a])
    b = trim([v % p for v in b])
    while b:
        inv = pow(b[-1], -1, p)
        while len(a) >= len(b):
            t = a[-1] * inv % p
            offset = len(a)-len(b)
            for i, v in enumerate(b):
                a[offset+i] = (a[offset+i] - t*v) % p
            trim(a)
        a, b = b, a
    inv = pow(a[-1], -1, p)
    return [v*inv % p for v in a]


def ideal_test():
    # v = zeta_17 and w = v^4. Clear the Laurent denominator v^5.
    f = [1]*17
    h = [int(i in (10, 8, 5, 2, 0)) for i in range(11)]
    g = gcd_mod(f, h, 2)
    require(g == [1, 1, 1, 0, 1, 0, 1, 1, 1], g)
    print('PASS order 17, shared factor degree 8 of 16 over F_2')


def strip(poly, root):
    # Exact division by X-root over the integers.
    b = poly[:]
    for j in range(len(b)-1, 0, -1):
        b[j-1] += root * b[j]
    require(b[0] == 0, 'nonzero remainder')
    return b[1:]


def billiards():
    primes = (257, 263, 269, 271)
    require(all(is_prime(p) for p in primes), 'bad prime')
    polys = {}
    for k in range(2, 129):
        g = gcd(k-1, k+1)
        a, b = (k-1)//g, (k+1)//g
        f = [-a, b] + [0]*(k-2) + [-b, a]
        for x in [1]*3 + [-1]*(k % 2):
            f = strip(f, x)
        require(sum(f) and sum(v*(-1)**j for j,v in enumerate(f)), k)
        require(f[-1] == a < min(primes), k)
        polys[k] = f
    counts = Counter()
    for n, m in combinations(polys, 2):
        for p in primes:
            if gcd_mod(polys[n], polys[m], p) == [1]:
                counts[p] += 1
                break
        else:
            raise ArithmeticError(('inconclusive pair', n, m))
    require(sum(counts.values()) == 8001, counts)
    print('PASS Gutkin 8001 pairs through index 128, certificates by prime', dict(counts))


def polytopes():
    for n in [10, 14, 16]:
        edges = list(combinations(range(n), 2))
        loc = {e:i for i,e in enumerate(edges)}
        def contrast(x, a, b):
            return (x[loc[a,b]] - x[loc[a+1,b]]
                    - x[loc[a,b+1]] + x[loc[a+1,b+1]])
        scale = (n-1)*(n-2)
        basis = {}
        p = 1009
        require(is_prime(p), p)
        for s in combinations(range(n), 4):
            # Clear the projection denominators. Zero row sums and the
            # rank over a prime field yield matching real rank bounds.
            x = [scale*int(i in s and j in s)
                 - 3*(n-1)*((i in s)+(j in s)) + 12 for i,j in edges]
            sums = [0]*n
            for value, (i, j) in zip(x, edges):
                sums[i] += value
                sums[j] += value
            require(not any(sums), (n, s))
            require(contrast(x,0,2)*contrast(x,4,6) ==
                    contrast(x,0,4)*contrast(x,2,6), (n,s))
            for j in range(len(x)):
                c = x[j] % p
                if not c:
                    continue
                if j not in basis:
                    inv = pow(c, -1, p)
                    basis[j] = [v*inv % p for v in x]
                    break
                x = [(v-c*w) % p for v,w in zip(x, basis[j])]
        require(len(basis) == n*(n-3)//2, (n, len(basis)))
        print('PASS projected ranks and vanishing quadric', n, len(basis), comb(n,4))


def kites():
    # Each triple denotes a+b*t+c*t^2, where t^3=1-t.
    def neg(x):
        return tuple(-v for v in x)
    def add(x, y):
        return tuple(a+b for a,b in zip(x, y))
    def mul(x, y):
        a,b,c = x
        d,e,f = y
        return (a*d+b*f+c*e, a*e+b*d-b*f-c*e+c*f, a*f+b*e+c*d-c*f)
    one, t, tt = (1,0,0), (0,1,0), (0,0,1)
    h, j = add(t,neg(one)), add(tt,neg(t))
    seeds = [(one,one,h), (t,t,j), (t,t,j), (tt,one,neg(t)),
             (h,tt,neg(t)), (j,neg(h),neg(tt))]
    rows = []
    for s,x,y in seeds:
        require(add(x,y) == mul(t,s), (s,x,y))
        for u,d in [(x,y),(y,x)]:
            rows.extend([(s,neg(s),u,d), (neg(s),s,neg(u),neg(d))])
    r,l,u,d = zip(*rows)
    require(len(rows)==24 and all(Counter(v)==Counter(r) for v in [l,u,d]), 'orbit')
    norm = cross = (0,0,0)
    for a,b,c,d in rows:
        norm = add(norm, mul(a,a))
        cross = add(cross,mul(add(a,neg(b)), add(c,neg(d))))
    require(norm==(0,8,8) and cross==(0,0,0), (norm,cross))
    print('PASS radius-one kite in 24 coordinates with 2a=t, t^3+t=1')


if __name__ == '__main__':
    ideal_test()
    kites()
    polytopes()
    billiards()
    kg()
