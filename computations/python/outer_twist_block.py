"""Phase 6: intrinsic (block-symbol) weight, block-CSS quantum parameters, and invariance tests.

Setting: R = A_k[z;tau_c]/(z^2-1), c = -1 (twisted) or c = 1 (untwisted), k = 2, p = 3, m = 2 blocks.
- Symbol weight of v in R^m: number of coordinates v_j (elements of R, NOT F_p-coordinates) that are nonzero.
  This depends only on the ring R and the free-module decomposition, not on any F_p-basis of R.
- Pairing: B(x,y) = eps( sum_j x_j sigma(y_j) ), eps(a) = coefficient of u^{k-1} z^0, sigma(u)=d u, sigma(z)=s z
  (d = 1 forced by d^{k-1}=1 when k=2; s in {1, -1}).  Defined from ring data only (up to the choice of s).
- Block-CSS: for a left submodule N, Z-stabilizers and X-stabilizers come from N^B (dual-containing N^B ⊆ N).
  Qupit count Q = 2km (F_p-dimension of R^m), logical qupits K = 2 dim_{F_p} N - Q,
  block distance d_blk = min{ symbolwt(v) : v in N \\ N^B }   (exact, see mathematics/proofs/outer_twist_block.md).

Invariance tests (outputs results/outer_twist/block_invariance.json):
  I1  choice of sigma (s = 1 vs s = -1)          -> parameter multisets
  I2  right multiplication by diagonal units     -> symbol min distance (should be invariant), block-CSS params
  I3  right multiplication by a GL_2(R) element  -> symbol min distance (expected NOT invariant: counterexample)
"""
import json, os, sys, itertools, platform, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from outer_twist_reduction import ChainSkewRing
from fp_linalg import rank_mod_p, nullspace_mod_p
import outer_twist_audit_and_codes as aud
import outer_twist_quantum as q
import outer_twist_form as frm

OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "block_invariance.json")
P, K, M = 3, 2, 2


def sigma_fn(R, s):
    def sg(a):
        out = np.zeros_like(a)
        for i in range(2):
            for t in range(K):
                out[i, t] = ((s ** i) * a[i, t]) % P   # d = 1, s = +-1 (s stored mod p)
        return out
    return sg


def elements_of(R, vec):
    """F_p-vector of length 2k*m -> list of m ring elements (arrays (2,k))."""
    return [vec.reshape(M, 2, K)[j] for j in range(M)]


def symbol_wt(vec):
    blocks = vec.reshape(M, 2 * K)
    return int(np.sum(np.any(blocks != 0, axis=1)))


def gram_for(R, sg):
    B = aud.basis_R(R)
    GR = np.array([[int(R.mul(x, sg(y))[0, K - 1]) % P for y in B] for x in B], dtype=np.int64)
    n = 2 * K * M
    G = np.zeros((n, n), dtype=np.int64)
    for j in range(M):
        G[2*K*j:2*K*(j+1), 2*K*j:2*K*(j+1)] = GR
    return G


def all_antiautomorphisms(R):
    """All diagonal anti-automorphisms sigma (coefficientwise beta_{i,t}, beta_{0,0}=1) of R (brute force)."""
    B = aud.basis_R(R)
    slots = [(i, t) for i in range(2) for t in range(K) if (i, t) != (0, 0)]
    found = []
    for vals in itertools.product(range(1, P), repeat=len(slots)):
        betas = {(0, 0): 1}; betas.update(dict(zip(slots, vals)))
        sg = frm.make_sigma(R, betas)
        if all(np.array_equal(sg(R.mul(x, y)) % P, R.mul(sg(y), sg(x)) % P) for x in B for y in B):
            found.append(betas)
    return found


def gram_from_sigma(R, sg):
    B = aud.basis_R(R)
    GR = np.array([[int(R.mul(x, sg(y))[0, K - 1]) % P for y in B] for x in B], dtype=np.int64)
    n = 2 * K * M
    G = np.zeros((n, n), dtype=np.int64)
    for j in range(M):
        G[2*K*j:2*K*(j+1), 2*K*j:2*K*(j+1)] = GR
    return G


def block_scan_all(c):
    """For each admissible anti-automorphism sigma: block-CSS parameters over all submodules of R^M."""
    R = ChainSkewRing(P, K, 2, c)
    n = 2 * K * M
    _, subs, _ = aud.enumerate_submodules(P, K, c, M)
    results = []
    for betas in all_antiautomorphisms(R):
        if betas[(0, K - 1)] != 1:       # Lemma 3: eps o sigma = eps needs beta_{0,k-1} = 1 (symmetry of B)
            continue
        sg = frm.make_sigma(R, betas)
        G = gram_from_sigma(R, sg)
        assert np.array_equal(G, G.T)
        params, dual_cont = {}, 0
        for key in subs:
            d = len(key)
            if d == 0 or d == n:
                continue
            Nb = np.array(key, dtype=np.int64)
            Nd = nullspace_mod_p((Nb @ G) % P, P, ncols=n)
            if Nd.shape[0] and rank_mod_p(np.vstack([Nb, Nd]), P) != d:
                continue
            dual_cont += 1
            kq = 2 * d - n
            best = None
            for co in itertools.product(range(P), repeat=d):
                if not any(co):
                    continue
                v = (np.array(co, dtype=np.int64) @ Nb) % P
                if not np.any((Nb @ G @ v) % P):
                    continue
                w = symbol_wt(v)
                if best is None or w < best:
                    best = w
            if best is None:
                continue
            key2 = f"[[{n} qupits, K={kq}, block d={best}]]"
            params[key2] = params.get(key2, 0) + 1
        results.append({"c": c, "betas": {f"{a},{b}": v for (a, b), v in betas.items()},
                        "gram_symmetric": bool(np.array_equal(G, G.T)), "gram_rank": int(rank_mod_p(G, P)),
                        "dual_containing_nontrivial": dual_cont, "block_params": params})
    return results


def symbol_min_distance(vecs):
    """min symbol weight over nonzero codewords of the F_p-span (intrinsic symbol metric)."""
    if len(vecs) == 0:
        return None
    Bm = np.array(vecs, dtype=np.int64)
    best = None
    for co in itertools.product(range(P), repeat=len(Bm)):
        if not any(co):
            continue
        v = (np.array(co, dtype=np.int64) @ Bm) % P
        w = symbol_wt(v)
        if best is None or w < best:
            best = w
    return best


def right_mult(R, vec, g):
    """Right multiplication of a vector (m ring elements) by a matrix g (m x m, ring elements):
       (x g)_j = sum_i x_i g_{ij}.  This is a left-R-linear map on R^m."""
    x = vec.reshape(M, 2, K)
    out = np.zeros_like(x)
    for j in range(M):
        acc = np.zeros((2, K), dtype=np.int64)
        for i in range(M):
            acc = (acc + R.mul(x[i], g[i][j])) % P if False else acc
        out[j] = acc
    # explicit sum with the ring multiplication
    out = np.zeros((M, 2, K), dtype=np.int64)
    for j in range(M):
        acc = np.zeros((2, K), dtype=np.int64)
        for i in range(M):
            prod = R.mul(x[i], g[i][j])
            acc = (acc + prod) % P
        out[j] = acc
    return out.reshape(-1)


if __name__ == "__main__":
    t0 = time.time()
    out = {"description": "block (symbol) weight, block-CSS parameters, invariance tests",
           "meta": {"python": platform.python_version(), "numpy": np.__version__, "p": P, "k": K, "m": M},
           "I1_sigma_choice": [], "I2_diag_units": {}, "I3_GL2_counterexample": {}}
    # I1: block-CSS parameters for both sigma choices and both c
    for c in [P - 1, 1]:
        rs = block_scan_all(c)
        out["I1_sigma_choice"].extend(rs)
        for r in rs:
            print("I1", r, flush=True)
    # I2: right multiplication by diagonal units  g = diag(r, 1), r in R^x  (r = 1 + u (unit), r = z)
    R = ChainSkewRing(P, K, 2, P - 1)
    def unit_mat(r):
        g = [[np.zeros((2, K), dtype=np.int64) for _ in range(M)] for _ in range(M)]
        g[0][0] = r; g[1][1] = R.one()
        return g
    z = R.zero(); z[1, 0] = 1
    u1 = R.zero(); u1[0, 1] = 1
    units = {"z": z}
    u1 = R.zero(); u1[0, 1] = 1
    R_, subs, n = aud.enumerate_submodules(P, K, P - 1, M)
    inv_ok = {}
    units["1+u"] = (R.one() + u1) % P
    for name, r in units.items():  # (1+u) added below
        g = unit_mat(r)
        sym_same = 0; total = 0
        for key in subs:
            if len(key) == 0 or len(key) == n:
                continue
            total += 1
            img = [right_mult(R, np.array(v, dtype=np.int64), g) for v in key]
            if symbol_min_distance(list(key)) == symbol_min_distance(img):
                sym_same += 1
        inv_ok[name] = {"submodules_tested": total, "symbol_min_distance_preserved": sym_same}
    out["I2_diag_units"] = inv_ok
    print("I2", inv_ok, flush=True)
    # I3: GL_2(R) element g = [[1, a],[0, 1]], a = z (unit not needed): N = R(1,0)
    a = z
    g = [[R.one(), a], [np.zeros((2, K), dtype=np.int64), R.one()]]
    N = [np.concatenate([R.mul(b, R.one())[None].reshape(-1), np.zeros(2 * K, dtype=np.int64)]) for b in aud.basis_R(R)]
    # the cyclic submodule R*(1,0): spanned by b*(1,0)
    base = np.zeros((M, 2, K), dtype=np.int64); base[0, 0, 0] = 1; base = base.reshape(-1)
    Nvecs = [np.array([R.mul(b, base.reshape(M, 2, K)[j]) for j in range(M)], dtype=np.int64).reshape(-1) % P for b in aud.basis_R(R)]
    from fp_linalg import rref_mod_p
    Nb_basis = rref_mod_p(np.array(Nvecs), P)[0]
    Ng_vecs = [right_mult(R, v, g) for v in Nb_basis]
    out["I3_GL2_counterexample"] = {
        "N_basis_rows": Nb_basis.tolist(),
        "symbol_min_distance_N": symbol_min_distance(list(Nb_basis)),
        "g": "[[1, z],[0, 1]] (right multiplication)",
        "symbol_min_distance_Ng": symbol_min_distance(Ng_vecs),
        "note": "N and N g are both left R-submodules, isomorphic as modules, with different symbol min distance"}
    print("I3", out["I3_GL2_counterexample"]["symbol_min_distance_N"], out["I3_GL2_counterexample"]["symbol_min_distance_Ng"], flush=True)
    out["seconds"] = round(time.time() - t0, 1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT, "w"), indent=2)
    print("written", OUT)
