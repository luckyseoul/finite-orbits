"""An exact check of the K_(1/3) permutation orbit in finite-orbits.tex."""
from fractions import Fraction
from itertools import combinations, permutations


def check(ok, message):
    if not ok:
        raise ArithmeticError(message)


def squared_distance(x, y):
    return sum((a-b)**2 for a, b in zip(x, y))


if __name__ == "__main__":
    r = (3, -3, 1, 1, -1, -1)
    l = (-3, 3, 1, 1, -1, -1)
    u = (1, -1, 3, -1, -3, 1)
    d = (1, -1, -1, 3, 1, -3)
    orbit = set(permutations(r))
    check(len(orbit) == 180 and {r, l, u, d} <= orbit, "host")
    zero = (0,) * 6
    check(tuple(map(sum, zip(*orbit))) == zero, "centroid")
    check(all(squared_distance(w, zero) == 22 for w in orbit), "radius")
    for x, y, z, t in zip(r, l, u, d):
        check(3*(z+t) == 4*x+2*y, "affine identity")
    expected = [4, Fraction(4, 3), Fraction(4, 3),
                Fraction(8, 3), Fraction(8, 3), Fraction(32, 9)]
    observed = [Fraction(squared_distance(x, y), 18)
                for x, y in combinations((r, l, u, d), 2)]
    check(observed == expected, "all six distances")
    print("PASS 180-point permutation orbit, squared radius 11/9 after scaling")
