"""Small, dependency-free tests: Mann-Whitney U (normal approx., tie-corrected, continuity) and two-sided Fisher exact."""
import math


def mw(a, b):
    allv = sorted([(v, 0) for v in a] + [(v, 1) for v in b]); n = len(allv)
    ranks = [0] * n; i = 0
    while i < n:
        j = i
        while j + 1 < n and allv[j + 1][0] == allv[i][0]:
            j += 1
        for k in range(i, j + 1):
            ranks[k] = (i + j) / 2 + 1
        i = j + 1
    r1 = sum(r for r, (v, g) in zip(ranks, allv) if g == 0); n1, n2 = len(a), len(b)
    u = r1 - n1 * (n1 + 1) / 2; mu = n1 * n2 / 2
    cnt = {}
    for v, _ in allv:
        cnt[v] = cnt.get(v, 0) + 1
    tie = sum(t ** 3 - t for t in cnt.values())
    sd = math.sqrt(n1 * n2 / 12 * ((n + 1) - tie / (n * (n - 1))))
    if sd == 0:
        return 1.0
    z = (abs(u - mu) - 0.5) / sd
    return min(1.0, 2 * (1 - 0.5 * (1 + math.erf(max(z, 0) / math.sqrt(2)))))


def fisher(a, b, c, d):
    """2x2 table [[a,b],[c,d]], two-sided."""
    n = a + b + c + d; r1 = a + b; c1 = a + c
    lf = lambda k: math.lgamma(k + 1)
    def p(x):
        return math.exp(lf(r1) + lf(n - r1) + lf(c1) + lf(n - c1) - lf(n) - lf(x) - lf(r1 - x) - lf(c1 - x) - lf(n - r1 - c1 + x))
    p0 = p(a); lo = max(0, r1 + c1 - n); hi = min(r1, c1)
    return min(1.0, sum(p(x) for x in range(lo, hi + 1) if p(x) <= p0 * (1 + 1e-7)))


def q(v):
    v = sorted(v); n = len(v)
    if not n:
        return '-'
    def p(f):
        k = (n - 1) * f; i = int(k); return v[i] + (v[min(i + 1, n - 1)] - v[i]) * (k - i)
    return f'{p(.5):.0f}（{p(.25):.0f}–{p(.75):.0f}）'
