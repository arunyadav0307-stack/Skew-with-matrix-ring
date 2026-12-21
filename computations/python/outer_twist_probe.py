"""PROBE (not a result yet): outer twist Theta = Ad(P) o tau_c on S = M_3(A_k),
tau_c(u) = c u entrywise.  Questions probed computationally:
  Q1 is Theta an automorphism of S, and what is its order (c^2 = 1 => involution)?
  Q2 does Theta act trivially on the centre Z(S) = A_k * I ?  (Inner automorphisms do.)
  Q3 does the reduction z = P^{-1} x (which needs Theta inner) produce a central z?
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from matrix_ring import CoefRing
from fp_linalg import rank_mod_p

P_MAT = [[1, 0, 0], [0, -1, 0], [0, 0, 1]]
out = {"description": "outer twist Ad(P) o tau_c, tau_c(u)=c*u", "cases": []}
for p, k, c in [(3, 2, 2), (5, 2, 4), (3, 3, 2), (7, 2, 6)]:
    rng = np.random.default_rng(p * 31 + k)
    C = CoefRing(p, k, m=3, P=P_MAT, c=c)
    ok_auto = True
    for _ in range(6):
        a, b = C.random(rng), C.random(rng)
        ok_auto &= C.equal(C.theta(C.mul(a, b)), C.mul(C.theta(a), C.theta(b)))
    a = C.random(rng)
    th2 = all(C.equal(C.theta(C.theta(x)), x) for x in [C.random(rng) for _ in range(6)])
    # centre action: scalars s*I with s = s0 + s1 u + ...
    centre_images = []
    for t in range(k):
        s = C.zero(); s[t] = np.eye(3, dtype=np.int64)
        centre_images.append(C.equal(C.theta(s), s))
    trivial_on_centre = all(centre_images)
    # order of Theta on S (check Theta^j = id for j up to 2*ord)
    order = None
    for j in range(1, 2 * p):
        # Theta^j applied to random samples
        samples = [C.random(rng) for _ in range(4)]
        ok = True
        for s_ in samples:
            y = s_.copy()
            for _ in range(j):
                y = C.theta(y)
            ok &= C.equal(y, s_)
        if ok:
            order = j; break
    out["cases"].append({
        "p": p, "k": k, "c": c,
        "Q1_theta_multiplicative_on_samples": bool(ok_auto),
        "Q1_theta_involution_on_samples": bool(th2),
        "Q1_order_of_Theta_on_samples": order,
        "Q2_theta_trivial_on_centre": bool(trivial_on_centre),
        "Q2_conclusion": ("centre action trivial -> cannot be ruled inner by this test"
                          if trivial_on_centre else
                          "Theta acts nontrivially on Z(S)=A_k*I, hence Theta is NOT inner (inner automorphisms fix the centre pointwise)"),
    })
print(json.dumps(out, indent=1))
with open(os.path.join(HERE, '..', '..', 'results', 'pilot', 'outer_twist_probe.json'), 'w') as fh:
    json.dump(out, fh, indent=2)
