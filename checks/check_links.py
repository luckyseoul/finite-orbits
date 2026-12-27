"""Finite exact tests of the arguments connecting Sections 1, 2, 3 and 5."""
from collections import Counter
from fractions import Fraction as Q


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def radius_test(m):
    a = Q(1, 3)
    original = list(zip((3, -3, 1, 1, -1, -1), (-3, 3, 1, 1, -1, -1),
                        (1, -1, 3, -1, -3, 1), (1, -1, -1, 3, 1, -3)))
    modified = [tuple(Q(x-1, 2) for x in row) for row in original]
    require(modified[2][2:] == (1, -1), "selected outputs")
    modified[2] = modified[2][:2] + (0, 0)
    t = [Q(0), Q(1)]
    for j in range(1, m+1):
        t.append(2*a*t[j] - t[j-1])

    # Multiply all weights by eight, including those for swapped or negated rows.
    rows = []

    def add(row, multiplicity):
        r, l, u, d = row
        require(u+d == (1+a)*r+(1-a)*l, "affine equation")
        rows.extend([(r, l, u, d), (r, l, d, u),
                     (-r, -l, -u, -d), (-r, -l, -d, -u)] * multiplicity)

    for j in range(1, m+1):
        add((t[j], -t[j], t[j-1], t[j+1]), 2)
    for row in modified:
        add(tuple(t[-1]*x for x in row), 1)
    for x in (t[1], t[m]):
        add((Q(0), Q(0), x, -x), 1)
    r, l, u, d = zip(*rows)
    require(len(r) == 8*m + 32, "cleared multiplicities")
    require(Counter(r) == Counter(l) == Counter(u) == Counter(d), "marginals")
    require(sum(r) == 0, "centering")
    require(sum((x-y)*(z-w) for x, y, z, w in rows) == 0, "orthogonality")
    h2 = sum((x-y)**2 for x, y in zip(r, l))/4
    c2 = sum((x+y)**2 for x, y in zip(r, l))/4
    k2 = sum((x-y)**2 for x, y in zip(u, d))/4
    r2 = sum(x*x for x in r)
    require(h2 > 0 and k2 == (1-a*a)*h2 and r2 == h2+c2, "normalization")
    require(r2 > h2, "no equality for 1/3")
    if m == 512:
        require(r2/h2 < Q(101, 100), "near-unit radius")
        # Constant rows +/-s add 2s^2 to r^2, leaving all distances unchanged.
        target = Q(3, 2)
        s2 = (target**2*h2-r2)/2
        require(s2 > 0 and (r2+2*s2)/h2 == target**2, "exact radius adjustment")
    return len(r)


def chord_tests():
    for a, radicand, A, least in ((Q(-2, 3), Q(13, 3), 3, 3),
                                  (Q(-1, 4), Q(7, 2), 2, 2)):
        require(3-2*a == radicand, "squared chord frequency")
        for c in range(-32, 33):
            integral = (c*c*radicand).denominator == 1
            require(integral == (c*c % A == 0), "divisibility")
        require(next(c for c in range(1, A+1)
                     if (c*c*radicand).denominator == 1) == least, "least multiplier")
    require(3-2*Q(3, 8) == Q(3, 2)**2 and (2*Q(3, 8)).denominator != 1,
            "rational span does not detect a unit-radius host")
    require(3-2*Q(-1, 2) == 2**2, "hexagon")


def exposed_edges():
    for n in (10, 14, 16):
        q = Q(9, n-2)
        g = [t*(t-1)//2-q*t for t in range(5)]
        gap = g[4] + min(g[:4]) - 2*max(g[:4])
        require(gap == (Q(1, 4) if n == 10 else q) and gap > 0, "exposed edges")


if __name__ == '__main__':
    chord_tests()
    print("PASS chord parameters and exact multipliers 3, 2")
    for m in (1, 8, 32, 128, 512):
        print(f"PASS radius construction M={m}, {radius_test(m)} rows")
    print("PASS at M=512, squared radius below 101/100 and adjustment to radius 3/2")
    exposed_edges()
    print("PASS strict exposing gaps for n=10, 14, 16")
