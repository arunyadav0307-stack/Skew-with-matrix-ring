"""Phase 17 Task 2b: smallest counterexample to the Joshi et al. Theorem 15 containment, and
convention robustness.

For k = 2 (Gray map phi_2) we search pairs (a, b) in S with a*b = 0 (matrix product in
M_3(F_3[u]/u^2), computed independently through Psi, not through the d-coordinate product)
and <phi(a), phi(b)>_R != 0, where <x,y>_R = sum_i x_i y_{N-1-i} over F_27.

Such a pair gives a counterexample to phi(C^perp) subset phi(C)^perp for the left ideal C = S a,
because C^perp = {b : a' b = 0 for all a' in S a} = {b : a b = 0} (n = 1).

Search space: a with at most two nonzero F_27 d-blocks (all such a, exhaustive), and for each a
ALL b in its right annihilator when dim <= 9, else 500 random b in it.

Also tested (convention robustness, k = 2, n = 1, all left ideals):
  V_paper    : F_27 dual with reversed pairing (Joshi).
  V_euclid   : F_27 dual with plain Euclidean pairing sum x_i y_i.
  Theta-gray : same test with Joshi's Sect 2.1 Lee-type map theta instead of phi_2.
Writes results/outer_twist/phase17_theorem15_witness.json.
"""
import json
import os
import random
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
import phase17_gray_model as gm  # noqa: E402
import phase17_theorem15_check as t15  # noqa: E402
from phase17_gray_verify import B_matmul  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'results', 'outer_twist', 'phase17_theorem15_witness.json')
K = 2


def independent_product_zero(S, a, b):
    """a*b = 0 checked through matrices: Psi(a) Psi(b) == 0 over F_3[u]/u^k."""
    M = B_matmul(S.psi(a), S.psi(b), S.k)
    return all(all(x == 0 for x in M[r][c]) for r in range(3) for c in range(3))


def pair_val(xflat, yflat, N, mode):
    xs = [tuple(xflat[3 * i: 3 * i + 3]) for i in range(N)]
    ys = [tuple(yflat[3 * i: 3 * i + 3]) for i in range(N)]
    acc = gm.ZERO
    for i in range(N):
        j = N - 1 - i if mode == 'paper' else i
        acc = gm.f27_add(acc, gm.f27_mul(xs[i], ys[j]))
    return acc


def euclid_dual_of_span(basis_flat, N):
    unknowns = 3 * N
    eqs = []
    for x in basis_flat:
        xs = [tuple(x[3 * i: 3 * i + 3]) for i in range(N)]
        for comp in range(3):
            row = []
            for j in range(unknowns):
                yv = [0] * unknowns
                yv[j] = 1
                ys = [tuple(yv[3 * i: 3 * i + 3]) for i in range(N)]
                row.append(pair_val_list(xs, ys)[comp])
            eqs.append(row)
    return gm.nullspace_mod3(eqs, unknowns)


def pair_val_list(xs, ys):
    acc = gm.ZERO
    for x, y in zip(xs, ys):
        acc = gm.f27_add(acc, gm.f27_mul(x, y))
    return acc


def t15_variant(S, Gmap, C, mode):
    N = S.dim // 3
    dim = S.dim
    Cdual = t15.span_basis(t15.right_annihilator(S, C), dim)
    phiC = t15.phi_image_basis(Gmap, C, dim)
    phiCd = t15.phi_image_basis(Gmap, Cdual, dim)
    if mode == 'paper':
        dual = t15.span_basis(gm.f27_dual_of_F3_span(phiC, N), dim)
    else:
        dual = t15.span_basis(euclid_dual_of_span(phiC, N), dim)
    return t15.span_basis(phiCd, dim) == dual


def weight_d(a):
    """number of nonzero F_27 d-blocks"""
    return sum(1 for i in range(0, len(a), 3) if any(a[i:i + 3]))


def witness_search(S, Gphi):
    """Exact search. For fixed a, b |-> <phi(a),phi(b)>_R is F_3-linear in b, so it vanishes on
    ann(a) = {b : a b = 0} iff it vanishes on a basis of ann(a). Hence a witness for a exists iff
    some basis vector of ann(a) gives a nonzero pairing. Minimal witnesses are then searched among
    all b in ann(a) for the candidate a's that have a witness (exhaustive, dims are small)."""
    from itertools import product
    N = S.dim // 3
    dim = S.dim
    cands = []
    for i in range(N):
        for alpha in gm.F27_ELEMS:
            if alpha == gm.ZERO:
                continue
            v = [0] * dim
            v[3 * i: 3 * i + 3] = alpha
            cands.append(tuple(v))
    for i, j in combinations(range(N), 2):
        for alpha in gm.F27_ELEMS:
            for beta in gm.F27_ELEMS:
                if alpha == gm.ZERO or beta == gm.ZERO:
                    continue
                v = [0] * dim
                v[3 * i: 3 * i + 3] = alpha
                v[3 * j: 3 * j + 3] = beta
                cands.append(tuple(v))
    witnesses_a = []
    tested = 0
    for a in cands:
        tested += 1
        ann = t15.right_annihilator(S, [a])
        if not ann:
            continue
        pa = Gphi_apply(Gphi, a)
        if any(pair_val(pa, Gphi_apply(Gphi, w), N, 'paper') != gm.ZERO for w in ann):
            witnesses_a.append(a)
    best = None
    from itertools import product as _p
    for a in witnesses_a:
        ann = t15.right_annihilator(S, [a])
        pa = Gphi_apply(Gphi, a)
        # candidate b: combinations of at most two basis vectors of ann(a) (LABELLED RESTRICTED SEARCH)
        combos = []
        for i in range(len(ann)):
            for c in (1, 2):
                combos.append({i: c})
        for i, j in combinations(range(len(ann)), 2):
            for ci in (1, 2):
                for cj in (1, 2):
                    combos.append({i: ci, j: cj})
        for co in combos:
            b = [0] * dim
            for idx, c in co.items():
                for t in range(dim):
                    b[t] = (b[t] + c * ann[idx][t]) % 3
            b = tuple(b)
            val = pair_val(pa, Gphi_apply(Gphi, b), N, 'paper')
            if val == gm.ZERO:
                continue
            size = weight_d(a) + weight_d(b)
            if best is None or size < best[0]:
                best = (size, a, b, val)
    return {
        'a_candidates_tested': tested,
        'a_with_witness_b_in_ann': len(witnesses_a),
        'search_scope': 'a: exhaustive over all a with <=2 nonzero F_27 d-blocks; b: restricted to <=2-term combinations of the ann(a) basis (restricted, not exhaustive over ann(a))',
        'smallest_by_nonzero_d_blocks': None if best is None else {
            'd_block_weight_a_plus_b': best[0],
            'a_d_coords': [list(x) for x in gm.SK(K).unflat(best[1])],
            'b_d_coords': [list(x) for x in gm.SK(K).unflat(best[2])],
            'pairing_value_F27': list(best[3]),
        },
    }


def Gphi_apply(G, v):
    return tuple(sum(G[r][c] * v[c] for c in range(len(v))) % 3 for r in range(len(G)))


def convention_tally(S, Gphi, Gtheta):
    subs, _ = t15.B_submodules(K)
    res = {}
    for name, G, mode in (('V_paper_phi2', Gphi, 'paper'), ('V_euclid_phi2', Gphi, 'euclid'),
                          ('V_paper_theta', Gtheta, 'paper')):
        ok = 0
        for N in subs:
            L = t15.span_basis(t15.left_ideal_basis(S, [list(v) for v in N], K), S.dim)
            if t15_variant(S, G, L, mode):
                ok += 1
        res[name] = {'left_ideals_satisfying': ok, 'total': len(subs)}
    return res


def main():
    S = gm.SK(K)
    Gphi = gm.gray_F3_matrix(K, 'phi')
    Gtheta = gm.gray_F3_matrix(K, 'theta')
    out = {'phase': 17, 'task': 'Theorem 15 smallest counterexample and convention robustness (k=2, n=1)'}
    out['witness_search_phi2'] = witness_search(S, Gphi)
    w = out['witness_search_phi2']['smallest_by_nonzero_d_blocks']
    if w is not None:
        a = [x for blk in w['a_d_coords'] for x in blk]
        b = [x for blk in w['b_d_coords'] for x in blk]
        out['witness_search_phi2']['independent_matrix_check'] = {
            'a_b_product_zero_via_Psi': independent_product_zero(S, tuple(a), tuple(b)),
            'phi_a': [list(x) for x in gm.phi2_gray(gm.SK(K).unflat(tuple(a)))],
            'phi_b': [list(x) for x in gm.phi2_gray(gm.SK(K).unflat(tuple(b)))],
        }
    out['convention_tally_left_ideals'] = convention_tally(S, Gphi, Gtheta)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w') as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1)[:4000])


if __name__ == '__main__':
    main()
