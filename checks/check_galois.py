"""Exact S_10 field, polytope and weighted-difference checks (Python 3.9+)."""

from fractions import Fraction
from itertools import combinations
from math import gcd, lcm, prod


def require(condition, message):
    if not condition:
        raise ValueError(message)


# Coefficients are in ascending order throughout.
def multiply(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def remainder(a, b, p):
    a = [x % p for x in a]
    inverse = pow(b[-1], -1, p)
    while a:
        if not a[-1]:
            a.pop()
        elif len(a) < len(b):
            break
        else:
            scale = a[-1] * inverse % p
            start = len(a) - len(b)
            for i, x in enumerate(b):
                a[start + i] = (a[start + i] - scale * x) % p
    return a


def gcd_degree(a, b, p):
    while b:
        a, b = b, remainder(a, b, p)
    return len(a) - 1


def check_pattern(f, p, degrees):
    # gcd(f, X^(p^k) - X) counts each irreducible of degree dividing k once.
    # Matching through deg(f), with full degree accounted for, proves squarefreeness.
    require(sum(degrees) == len(f) - 1, "wrong degree total")
    h = [0, 1]
    for k in range(1, len(f)):
        # Frobenius sends each term c X^i to c X^(pi) over F_p.
        lifted = [0] * (p * (len(h) - 1) + 1)
        lifted[::p] = h
        h = remainder(lifted, f, p)
        diff = h + [0, 0]
        diff[1] -= 1
        actual = gcd_degree(f, remainder(diff, f, p), p)
        expected = sum(d for d in degrees if k % d == 0)
        require(actual == expected, f"wrong gcd degree at p={p}, k={k}")


def discriminant(f):
    # For monic f, disc(f) = (-1)^(n(n-1)/2) Res(f, f').
    n = len(f) - 1
    derivative = [i * f[i] for i in range(1, n + 1)]
    size = 2 * n - 1
    matrix = []
    for g in (f, derivative):
        for shift in range(size - len(g) + 1):
            row = [0] * size
            row[shift:shift + len(g)] = reversed(g)
            matrix.append(row)
    # Fraction-free elimination on the Sylvester matrix.
    previous = 1
    for k in range(size - 1):
        pivot = matrix[k][k]
        require(pivot != 0, "zero pivot")
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                value = pivot * matrix[i][j] - matrix[i][k] * matrix[k][j]
                matrix[i][j], r = divmod(value, previous)
                require(r == 0, "inexact division")
        previous = pivot
    return (-1) ** (n * (n - 1) // 2) * matrix[-1][-1]


POINTS = frozenset(range(10))
PAIRS = tuple(combinations(sorted(POINTS), 2))
INDEX = {(i, j): k for k, (i, j) in enumerate(PAIRS)}
INDEX.update({(j, i): k for k, (i, j) in enumerate(PAIRS)})


def vertex(s):
    # 24 pi(c_S) on unordered pairs. M times this vector must vanish.
    w = tuple(24 * (i in s and j in s) - 9 * ((i in s) + (j in s)) + 4
              for i, j in PAIRS)
    for i in POINTS:
        require(sum(w[INDEX[i, j]] for j in POINTS - {i}) == 0, "row sum")
    return w


def check_average(f, vertices):
    # Newton sums s[k] = sum_i r_i^k. Both S_10 and A_10 are four-transitive,
    # so the average of (r_i r_j)(r_k r_l) depends only on pair overlap.
    n = len(f) - 1
    require(n == len(POINTS) and f[n] == 1, "wrong root model")
    s = [n]
    for k in range(1, 5):
        s.append(-k * f[n - k] - sum(f[n - j] * s[k - j] for j in range(1, k)))
    _, s1, s2, s3, s4 = s
    two = n * (n - 1)
    three = two * (n - 2)
    four = three * (n - 3)
    # With four distinct indices, the numerator is 4! times e_4.
    a = (Fraction(24 * f[n - 4], four),
         Fraction((s1*s1 - s2)*s2 - 2*s1*s3 + 2*s4, three),
         Fraction(s2*s2 - s4, two))
    kappa = a[2] - 2*a[1] + a[0]
    require(kappa == 113, "wrong frame constant")
    # Work with the unprojected average on W. Clear denominators once.
    scale = lcm(*(x.denominator for x in a))
    weights = [int(x * scale) for x in a]
    pairs = list(map(frozenset, PAIRS))
    rows = [[weights[len(e & h)] for h in pairs] for e in pairs]
    factor = int(kappa * scale)
    for w in vertices.values():
        for row, x in zip(rows, w):
            require(sum(c*y for c, y in zip(row, w)) == factor*x, "averaging")
    print(f"PASS trace average on {len(vertices)} projected vertices, kappa = {kappa}")


def rank_mod(rows, p):
    basis = {}
    for row in rows:
        v = [x % p for x in row]
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in basis:
                inverse = pow(v[i], -1, p)
                basis[i] = [x * inverse % p for x in v]
                break
            v = [(x - v[i]*y) % p for x, y in zip(v, basis[i])]
    return len(basis)


def check_bases(vertices):
    # Points 0,...,6 are the cyclic part. The other three labels are fixed.
    a, b, c = 7, 8, 9
    common = [frozenset((a, b, c, i)) for i in range(7)]
    common.extend(frozenset((a, b, i, j)) for i, j in combinations(range(7), 2))
    count = 0
    for d in combinations(range(7), 3):
        translated = [frozenset({a} | {(i + j) % 7 for j in d}) for i in range(7)]
        rows = [vertices[s] for s in common + translated]
        # The 10 independent row constraints give dimension at most 45-10.
        require(len(rows) == rank_mod(rows, 101) == 35, f"basis for {d}")
        count += 1
    require(count == 35, "basis count")
    print("PASS all 35 cyclic triples, each basis has rank 35 modulo 101")


def check_edges(vertices):
    directions = set()
    for s, v in vertices.items():
        for t, w in vertices.items():
            if s == t:
                continue
            # The coefficients of d_ST are 8(v_S-v_T), one third of the
            # difference of our scaled vectors. Keep signs for directed edges.
            diff = tuple(x - y for x, y in zip(v, w))
            divisor = gcd(*diff)
            require(divisor > 0 and divisor % 3 == 0, "nonintegral or zero edge")
            direction = tuple(x // divisor for x in diff)
            require(direction not in directions, "repeated directed edge")
            directions.add(direction)

            i = min(s - t)
            k = min(s - {i})
            j, ell = sorted(POINTS - s - t)[:2]
            # (1-(ij))(1-(k ell)) d_ST factors as this coefficient times
            # (r_i-r_j)(r_k-r_ell), a unit at 3 for the certified field.
            rect = (diff[INDEX[i, k]] - diff[INDEX[j, k]]
                    - diff[INDEX[i, ell]] + diff[INDEX[j, ell]])
            require(rect == 3*8, "double contrast")
            # At 2, after factoring out r_i-r_h, both single contrasts
            # must be all ones on the complement of {i,h}. Their difference
            # is r_ell-r_j, a unit because the discriminant is odd.
            for h in (j, ell):
                for r in POINTS - {i, h}:
                    value = diff[INDEX[i, r]] - diff[INDEX[h, r]]
                    require(value % 6 == 3, "single contrast")
    require(len(directions) == 43890, "edge count")
    print("PASS 43,890 distinct directed edges and denominator tests at 2 and 3")


def check_recovery(f, vertices):
    # In the example X^2 = (13/3) d_ST^2. For another candidate to pass,
    # sigma(d_ST) d_UV must equal +/- d_ST sigma(d_UV) for every even sigma.
    # A failed cross-product test modulo 5 disproves the exact equality.
    # Since P is irreducible at 5 we work in F_5[t]/P. Any labeling of the
    # ten distinct reductions is available because the group is S_10.
    def product(x, y):
        r = remainder(multiply(x, y), f, 5)
        return tuple(r + [0] * (10 - len(r)))

    def sub(x, y):
        return tuple((a - b) % 5 for a, b in zip(x, y))

    roots = [(0, 1) + (0,) * 8]
    for _ in range(10):
        r = roots[-1]
        s = product(r, r)
        roots.append(product(product(s, s), r))
    require(roots.pop() == roots[0] and len(set(roots)) == 10, "Frobenius orbit")
    pairs = [product(roots[i], roots[j]) for i, j in PAIRS]
    # 24v_S/3 is 8v_S. The rational translation in beta cancels on edges.
    vals = {s: tuple(2 * sum(x*y for x, y in zip(v, col)) % 5
                     for col in zip(*pairs)) for s, v in vertices.items()}
    # 2 is the inverse of 3 in F_5.
    a = frozenset((0, 1, 2, 3))
    b = frozenset((0, 1, 2, 4))
    edge = sub(vals[a], vals[b])
    require(any(edge), "chosen edge vanished modulo 5")
    candidates = list(combinations(vertices, 2))
    require(len(candidates) == 21945, "candidate count")
    for k in range(2, 10):
        cycle = {0: 1, 1: k, k: 0}
        moved = {s: vals[frozenset(cycle.get(i, i) for i in s)] for s in vals}
        other = sub(moved[a], moved[b])
        left = {s: product(other, val) for s, val in vals.items()}
        right = {s: product(edge, val) for s, val in moved.items()}

        def matches(u, v):
            x = sub(left[u], left[v])
            return x == sub(right[u], right[v]) or x == sub(right[v], right[u])

        candidates = [(u, v) for u, v in candidates if matches(u, v)]
    require(candidates == [(a, b)], "ambiguous recovery")
    print("PASS unique recovery from 21,945 unordered pairs by reduction at 5")


def main():
    labels = (*range(1, 10), 12)
    f = [1]
    for j in labels:
        f = multiply(f, [-j, 1])
    f[0] += 1

    def scaled(t):
        # 2^10 f(t/2)
        return prod(t - 2 * j for j in labels) + 2**10

    for j in labels:
        require(scaled(2 * j - 1) * scaled(2 * j + 1) < 0, f"root near {j}")
    print("Ten real roots in the disjoint open intervals (j-1/2, j+1/2).")
    for p, pattern in ((5, (10,)), (31, (1, 9)), (23, (2, 3, 5))):
        check_pattern(f, p, pattern)
        print(f"mod {p}: squarefree, degrees {pattern}")
    # A 10-cycle gives transitivity, a 9-cycle then gives double transitivity.
    # The 15th power of a (2,3,5)-element gives a transposition, hence S_10.
    disc = discriminant(f)
    q = 89
    require(disc % (q * q) == 3*q and disc % 2 and disc % 3, "wrong valuation")
    require((2 * 3 * 7 * 13) % q != 0, "possible ramification in base field")
    print(f"disc(f) = {disc}, residue mod {q}^2 = {disc % (q * q)}")
    vertices = {s: vertex(s) for s in map(frozenset, combinations(sorted(POINTS), 4))}
    require(len(vertices) == 210, "vertex count")
    check_average(f, vertices)
    check_bases(vertices)
    check_edges(vertices)
    check_recovery(f, vertices)


if __name__ == "__main__":
    main()
