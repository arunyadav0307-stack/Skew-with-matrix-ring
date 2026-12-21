"""Check of Example 2.1 of Jitman-Ling-Udomkavanich (arXiv:1008.0327v2):
in (F_3+uF_3)[x; Theta_{id,2}] with Theta(a+bu) = a+2bu, the claimed identities

    x^6 - 1 = (x+1)^3 (x+2)^3 = (x^2 + u x + 2)^3

Computed exactly in the free skew polynomial ring (no reduction of x^6).
"""
import json, sys, platform
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from matrix_ring import CoefRing, free_skew_mul

p, k = 3, 2
A = CoefRing(p, k, m=1, c=2)          # A_2 = F_3[u]/(u^2), Theta(u) = 2u (beta = 2)
def const(a0, a1=0):
    z = A.zero(); z[0, 0, 0] = a0 % p; z[1, 0, 0] = a1 % p; return z
def poly_mul(f, g): return free_skew_mul(A, f, g)
def poly_pow(f, e):
    r = [const(1)]
    for _ in range(e): r = poly_mul(r, f)
    return r
def norm(f):
    f = [x.copy() for x in f]
    while len(f) > 1 and not f[-1].any(): f.pop()
    return [tuple(int(v) for v in x.reshape(-1)) for x in f]

x1 = [const(1), const(1)]            # x + 1
x2 = [const(2), const(1)]            # x + 2
q  = [const(2), const(0, 1), const(1)]   # x^2 + u x + 2
lhs1 = poly_mul(poly_pow(x1, 3), poly_pow(x2, 3))
lhs2 = poly_pow(q, 3)
xn1 = [const(p - 1)] + [A.zero() for _ in range(5)] + [const(1)]  # x^6 - 1 = x^6 + 2
xn1[-1] = const(1); xn1[0] = const(2)
res = {
    "ring": "(F_3+uF_3)[x;Theta], Theta(u)=2u (Theta_{id,2})",
    "x6_minus_1_eq_(x+1)^3(x+2)^3": norm(lhs1) == norm(xn1),
    "x6_minus_1_eq_(x^2+ux+2)^3": norm(lhs2) == norm(xn1),
    "(x+1)^3(x+2)^3_coeffs": norm(lhs1),
    "(x^2+ux+2)^3_coeffs": norm(lhs2),
    "x6_minus_1_coeffs": norm(xn1),
}
print(json.dumps(res, indent=2))
with open(__file__.rsplit('/', 2)[0] + '/../results/pilot/paper1_example21_check.json', 'w') as fh:
    json.dump(res, fh, indent=2)
