"""Full unit group R^x of R = A_k[z;tau_c]/(z^2-1) (exact).  Replaces phase9_invariance_audit.units, which only
kept elements with nonzero constant term (it misses e.g. z), so Phase 9 unit sets were a proper subset of R^x.
x is a unit iff its left-multiplication map on R (2k x 2k over F_p) is invertible."""
import itertools
from phase9_counterexample_check import mul, rank


def full_units(p, k, c=None):
    if c is None: c = p - 1
    n = 2 * k
    out = []
    for x in itertools.product(range(p), repeat=n):
        if not any(x):
            continue
        cols = []
        for i in range(2):
            for t in range(k):
                b = [0] * n; b[i * k + t] = 1
                cols.append(mul(list(x), b, p, k, c))
        if rank(cols, p, n) == n:
            out.append(list(x))
    return out
