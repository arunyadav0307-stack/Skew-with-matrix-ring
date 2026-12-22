"""Phase 17: convention robustness of the n=1 Theorem 15 test (k=2).

Runs the Joshi-pairing Theorem 15 test on all left ideals under both cyclic-algebra
presentations: CONV=+1 (a e = e sigma(a), Joshi eq. (1)) and CONV=-1 (a e = e sigma^{-1}(a)).
Also re-verifies Psi multiplicativity and associativity under each convention.
Writes results/outer_twist/phase17_convention_robustness.json.
"""
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(__file__))
import phase17_gray_model as gm  # noqa: E402
import phase17_theorem15_check as t15  # noqa: E402
from phase17_gray_verify import B_matmul  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'results', 'outer_twist', 'phase17_convention_robustness.json')


def run(conv):
    gm.set_convention(conv)
    k = 2
    S = gm.SK(k)
    rng = random.Random(55)
    mul_fail = 0
    for _ in range(300):
        x = tuple(rng.randrange(3) for _ in range(S.dim))
        y = tuple(rng.randrange(3) for _ in range(S.dim))
        if S.psi(S.mul(x, y)) != B_matmul(S.psi(x), S.psi(y), k):
            mul_fail += 1
    assoc_fail = 0
    for _ in range(300):
        x, y, z = (tuple(rng.randrange(3) for _ in range(S.dim)) for _ in range(3))
        if S.mul(S.mul(x, y), z) != S.mul(x, S.mul(y, z)):
            assoc_fail += 1
    G = gm.gray_F3_matrix(k, 'phi')
    subs, _ = t15.B_submodules(k)
    ok = 0
    fails_containment = 0
    for N in subs:
        L = t15.span_basis(t15.left_ideal_basis(S, [list(v) for v in N], k), S.dim)
        r = t15.check_T15(S, G, L, S.dim)
        if r['T15_equal']:
            ok += 1
        if not r['phi_Cperp_subset_dual_phiC']:
            fails_containment += 1
    pw = t15.pointwise_test(S, G, random.Random(9), 1500)
    return {
        'CONV': conv,
        'psi_multiplicative_fails_of_300': mul_fail,
        'associativity_fails_of_300': assoc_fail,
        'left_ideals_total': len(subs),
        'left_ideals_T15_equal': ok,
        'left_ideals_phi_Cperp_not_subset_phiC_perp': fails_containment,
        'pointwise_pairs_tested': pw['pairs_tested'],
        'pointwise_pairing_nonzero': pw['fails'],
    }


def main():
    out = {'phase': 17, 'task': 'convention robustness of n=1 Theorem 15 test (k=2)'}
    out['CONV_plus1_joshi'] = run(1)
    out['CONV_minus1_opposite'] = run(-1)
    gm.set_convention(1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w') as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
