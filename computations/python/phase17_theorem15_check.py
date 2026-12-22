"""Phase 17 Task 2: exhaustive audit of Joshi et al. Theorem 15 at length n = 1 (k = 2, 3).

Setting (matrix ring, not the Phase 13-15 product ring):
  S = M_3(F_3[u]/u^k), coordinates from phase17_gray_model.SK.
  Left ideals of M_3(B), B = F_3[u]/u^k, are in bijection with B-submodules N of B^{1x3}
  via L = {X : every row of X lies in N}   (Phase 17 Morita lemma, proved in
  mathematics/proofs/phase17_gray_map_audit.md; verified on samples here).
  Right ideals likewise with columns in a B-submodule of B^3.

  Dual at n = 1 (Joshi's <a,b>_R = a_0 b_0 = a b): C^perp = { b in S : a b = 0 for all a in C }.
  Gray image: phi = phi_1 (k=3) or phi_2 (k=2), F_3-linear.
  Dual on F_27^{3k}: <x,y>_R = sum_i x_i y_{N-1-i}, N = 3k, evaluated as F_3-linear conditions.

  Test T15(C):  phi(C^perp) == phi(C)^perp   (as F_3-subspaces of F_27^{3k}).
  Also recorded: dim C, dim C^perp, C^perp subset C, phi(C) closed under F_27 scalars?,
  and the pointwise claim "ab = 0 => <phi(a),phi(b)>_R = 0" tested on random pairs.
"""
import json
import os
import random
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(__file__))
from phase17_gray_model import (SK, ZERO, rref_mod3, gray_F3_matrix, apply_F3,  # noqa: E402
                                psi_inverse, f27_dual_of_F3_span, F27_scalar_closed,
                                f27_pair_reversed, nullspace_mod3, in_span, _psi_table)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'results', 'outer_twist', 'phase17_theorem15_n1.json')


def B_submodules(k):
    """All B-submodules of B^3 (B = F_3[u]/u^k), vectors indexed c*k+t, as RREF keys.
    BFS over joins with cyclic submodules B*v; a join is only formed when v is not already
    in the current module (containment pruning)."""
    dim = 3 * k
    from itertools import product

    def u_act(v):
        out = [0] * dim
        for c in range(3):
            for t in range(k - 1):
                out[c * k + t + 1] = v[c * k + t]
        return out

    def cyclic_vecs(v):
        vecs = [list(v)]
        cur = list(v)
        for _ in range(k):
            cur = u_act(cur)
            vecs.append(cur)
        return vecs

    gen_of = {}
    for t in product(range(3), repeat=dim):
        key = tuple(map(tuple, rref_mod3(cyclic_vecs(list(t)), dim)[0]))
        if key not in gen_of:
            gen_of[key] = list(t)
    gens = list(gen_of.values())
    print('distinct cyclic submodules of B^3:', len(gens), flush=True)

    def in_module(v, basis):
        b2, _ = rref_mod3([list(x) for x in basis] + [list(v)], dim)
        return len(b2) == len(basis)

    seen = {()}
    frontier = [()]
    while frontier:
        new_frontier = []
        for M in frontier:
            for v in gens:
                if in_module(v, M):
                    continue
                joined = tuple(map(tuple, rref_mod3([list(x) for x in M] + cyclic_vecs(v), dim)[0]))
                if joined not in seen:
                    seen.add(joined)
                    new_frontier.append(joined)
        print('frontier size', len(new_frontier), 'total', len(seen), flush=True)
        frontier = new_frontier
    return sorted(seen, key=lambda s: (len(s), s)), dim


def left_ideal_basis(S, N_basis, k):
    """Basis (S-coords) of L_N = {X in M_3(B): rows of X in N}."""
    mats = []
    for r in range(3):
        for nv in N_basis:
            # matrix coords M[r][c][t] = nv[c*k+t] in row r; other rows zero
            M = [[[0] * k for _ in range(3)] for _ in range(3)]
            for c in range(3):
                for t in range(k):
                    M[r][c][t] = nv[c * k + t]
            mats.append(M)
    return [psi_inverse(S, M) for M in mats]


def right_ideal_basis(S, N_basis, k):
    """Basis of R_N = {X: columns of X in N} (N subset of column vectors B^3)."""
    mats = []
    for col in range(3):
        for nv in N_basis:
            M = [[[0] * k for _ in range(3)] for _ in range(3)]
            for r in range(3):
                for t in range(k):
                    M[r][col][t] = nv[r * k + t]
            mats.append(M)
    return [psi_inverse(S, M) for M in mats]


def span_basis(vecs, dim):
    return rref_mod3([list(v) for v in vecs], dim)[0]


def right_annihilator(S, A_basis):
    """{b in S : a b = 0 for all a in A_basis} as F_3-basis (S-coords)."""
    n = S.dim
    rows = []
    for a in A_basis:
        # matrix of b -> a*b : column j = a * e_j
        cols = []
        for j in range(n):
            e = [0] * n
            e[j] = 1
            cols.append(S.mul(a, tuple(e)))
        # M[r][j] = cols[j][r]
        for r in range(n):
            rows.append([cols[j][r] for j in range(n)])
    return nullspace_mod3(rows, n)


def phi_image_basis(Gphi, basis, dim):
    return span_basis([apply_F3(Gphi, b) for b in basis], dim)


def check_T15(S, Gphi, C_basis, dim):
    """Return dict with T15 result for one code C (S-coords basis)."""
    Cdual = right_annihilator(S, C_basis)
    Cdual = span_basis(Cdual, S.dim)
    phiC = phi_image_basis(Gphi, C_basis, dim)
    phiCd = phi_image_basis(Gphi, Cdual, dim)
    dual_of_phiC = f27_dual_of_F3_span(phiC, S.dim // 3)
    dual_of_phiC = span_basis(dual_of_phiC, dim)
    eq = (span_basis(phiCd, dim) == dual_of_phiC)
    res = {
        'dim_C': len(span_basis(C_basis, S.dim)),
        'dim_Cperp': len(Cdual),
        'dim_phiC': len(phiC),
        'dim_phiCperp_F3': len(dual_of_phiC),
        'T15_equal': eq,
        'phiC_F27_linear': F27_scalar_closed(phiC, S.dim // 3),
        'Cperp_subset_C': all(in_span(v, span_basis(C_basis, S.dim), S.dim) for v in Cdual),
    }
    res['phi_Cperp_subset_dual_phiC'] = all(in_span(v, dual_of_phiC, dim) for v in phiCd)
    res['dual_phiC_subset_phi_Cperp'] = all(in_span(v, span_basis(phiCd, dim), dim) for v in dual_of_phiC)
    return res


def pointwise_test(S, Gphi, rng, trials):
    """Test: a b = 0 (S-product, n=1) => <phi(a), phi(b)>_R = 0.  Random a, b in ann(a)."""
    dim = S.dim
    N = S.dim // 3
    fails = 0
    done = 0
    witness = None
    for _ in range(trials):
        a = tuple(rng.randrange(3) for _ in range(dim))
        if all(x == 0 for x in a):
            continue
        ann = right_annihilator(S, [a])
        if not ann:
            continue
        coeffs = [rng.randrange(3) for _ in ann]
        b = [0] * dim
        for c, v in zip(coeffs, ann):
            for i in range(dim):
                b[i] = (b[i] + c * v[i]) % 3
        b = tuple(b)
        assert S.mul(a, b) == tuple([0] * dim)
        pa = apply_F3(Gphi, a)
        pb = apply_F3(Gphi, b)
        xs = [tuple(pa[3 * i: 3 * i + 3]) for i in range(N)]
        ys = [tuple(pb[3 * i: 3 * i + 3]) for i in range(N)]
        val = f27_pair_reversed(xs, ys)
        done += 1
        if val != (0, 0, 0):
            fails += 1
            if witness is None:
                witness = {'a': list(a), 'b': list(b), 'pairing': list(val)}
    return {'pairs_tested': done, 'fails': fails, 'first_witness': witness}


def sampled_morita(S, k, rng, trials):
    """Check L = L_{rowmodule(L)} for random cyclic left ideals L = S x."""
    dim = S.dim
    base = [tuple(1 if i == j else 0 for i in range(dim)) for j in range(dim)]
    ok = 0
    bad = 0
    for _ in range(trials):
        x = tuple(rng.randrange(3) if rng.random() < 0.5 else 0 for _ in range(dim))
        if all(v == 0 for v in x):
            continue
        L = span_basis([S.mul(s, x) for s in base], dim)
        # row module of L: rows of matrix form
        rows = []
        psiL = [S.psi(v) for v in L]
        for M in psiL:
            for r in range(3):
                vec = []
                for c in range(3):
                    vec.extend(M[r][c][t] for t in range(k))
                rows.append(vec)
        N = span_basis(rows, 3 * k)
        Lprime = span_basis(left_ideal_basis(S, N, k), dim)
        if Lprime == span_basis(L, dim):
            ok += 1
        else:
            bad += 1
    return {'trials': ok + bad, 'L_equals_C_of_rowmodule': ok, 'mismatch': bad}


def main():
    rng = random.Random(15015)
    out = {'phase': 17, 'task': 'Theorem 15 audit at n=1'}
    for k in (2, 3):
        S = SK(k)
        dim = S.dim
        Gphi = gray_F3_matrix(k, 'phi')
        Bsubs, _ = B_submodules(k)
        out['k%d_num_B_submodules' % k] = len(Bsubs)
        left = []
        right = []
        for N in Bsubs:
            Nb = [list(v) for v in N]
            left.append(span_basis(left_ideal_basis(S, Nb, k), dim))
            right.append(span_basis(right_ideal_basis(S, Nb, k), dim))
        out['k%d_left_ideals_distinct' % k] = len(set(map(tuple, left)))
        out['k%d_right_ideals_distinct' % k] = len(set(map(tuple, right)))
        for side, family in (('left', left), ('right', right)):
            tally = Counter()
            examples = []
            fail_ex = None
            for C in family:
                r = check_T15(S, Gphi, C, dim)
                key = (r['T15_equal'], r['phiC_F27_linear'], r['Cperp_subset_C'])
                tally[str(key)] += 1
                if not r['T15_equal'] and fail_ex is None:
                    fail_ex = {'dim_C': r['dim_C'], 'basis': [list(b) for b in C]}
            out['k%d_%s_T15_tally' % (k, side)] = {
                'key=(T15_equal, phiC_F27_linear, Cperp_subset_C)': dict(tally),
                'total': len(family)}
            out['k%d_%s_first_T15_failure' % (k, side)] = fail_ex
        out['k%d_pointwise' % k] = pointwise_test(S, Gphi, rng, 4000)
        out['k%d_morita_sampled' % k] = sampled_morita(S, k, rng, 300)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w') as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1)[:6000])


if __name__ == '__main__':
    main()
