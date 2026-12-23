"""Exact cofactor and threshold calculations for arborescence ratios."""
from fractions import Fraction as F


def cofactor(arcs):
    """Root zero, vertices 0 through 23. Use fraction-free elimination."""
    a = [[0] * 24 for _ in range(24)]
    for u, v in arcs:
        a[u][u] += 1
        a[u][v] -= 1
    a = [row[1:] for row in a[1:]]
    previous = 1
    for k in range(22):
        pivot = a[k][k]
        assert pivot
        for i in range(k + 1, 23):
            for j in range(k + 1, 23):
                a[i][j], rem = divmod(pivot*a[i][j] - a[i][k]*a[k][j], previous)
                assert not rem
        previous = pivot
    return a[-1][-1]


forward, mixed = [], []
for i in range(12):
    j, v = (i + 1) % 12, i + 12
    forward.extend([(i, j), (i, v), (v, j)])
    mixed.extend([(i, j), (j, v), (v, i)])
circulant = [(i, (i + d) % 24) for i in range(24) for d in (-3, -2, -1, 1, 2, 3)]
h, l, t = map(cofactor, (forward, mixed, circulant))
assert h == 2048 and l == 12 and t == 5284358088818688
assert F(6**23, t) < 150 < F(h, l)
print("Order 24 cofactors", h, l, t)


def b(n):
    m = n // 2
    return F(49, 81)*7*F(33, 25)**n*m / (3*n*(1-F(1, 2)**n)**4*2**(m-1))


a = F(441, 100)
assert (a + 1/a - 2)**2 < 7
assert (6/a/F(33, 25))**12 < F(13, 9)
assert 1-F(8,27)-F(12,27)*F(2,9) == F(49,81)
assert (F(49,81)*F(6**6,7**5)*F(3,4))**12 < F(85,49)**7
assert b(8) < F(83,100) and b(9) < F(97,100)
assert F(33,25)**2 / 2 * F(5,4)*F(9,11) == F(891,1000)
print("Rational bounds at orders 7, 8 and 9 and the two-step factor hold.")
