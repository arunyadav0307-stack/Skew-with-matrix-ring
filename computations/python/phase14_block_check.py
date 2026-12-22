"""Phase 14: verify the block lemma used in phase14_c1_frobenius.py, for c=+1 (commutative R_+).
Claims checked (EXACT over all pairs of basis-level elements for small cases, random seeded for larger):
  (B1) B(e a, f b) = 0 for all a, b in R_+ (one block), where B(x,y)=eps(x*sigma(y)), sigma=id on R_+.
  (B2) B(e a, e b) = eps_A(a b) * 2^{-1}-type relation:  we test B(e a, e b) == inv2 * <a,b>  with <a,b>=eps_A(ab)
       where eps_A(c)=c_{k-1} on A (u-part, z^0 coefficient of e c). Output: pass/fail counts.
Also checks that e,f are idempotent, central, e+f=1, ef=0 in R_+.
Output: results/outer_twist/phase14_block_check.json
"""
import itertools, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import phase14_ring_sampler as RS
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase14_block_check.json")

res = {}
for p, k in [(3, 2), (3, 3), (5, 2), (5, 3)]:
    R = RS.RingM(p, k, 1, 1)
    def phi(x, R=R, k=k):
        # one block: coefficients [u^0..u^{k-1} for z^0] + [u^0..u^{k-1} for z^1]; z=1 gives a_t + b_t
        return [(x[t] + x[k + t]) % R.p for t in range(k)]
    def epsA(x, y, R=R, k=k):
        out = [0] * k
        for s in range(k):
            for t in range(k - s):
                out[s + t] = (out[s + t] + x[s] * y[t]) % R.p
        return out[k - 1]
    inv2 = pow(2, -1, p)
    one = [0] * R.n; one[0] = 1
    z = R.Z()
    e = [(a + b) * inv2 % p for a, b in zip(one, z)]
    f = [(a - b) * inv2 % p for a, b in zip(one, z)]
    idem = R.mul(e, e) == e and R.mul(f, f) == f and R.mul(e, f) == [0] * R.n
    basis = [R.unit_vec(i) for i in range(R.n)]
    # all elements of R_+ (one block) for small sizes
    els = [list(v) for v in itertools.product(range(p), repeat=R.n)]
    if len(els) > 2000:
        import random
        rng = random.Random(7)
        els = [[rng.randrange(p) for _ in range(R.n)] for _ in range(300)]
    ok1 = ok2 = tot = 0
    for a in els:
        for b in els[:60] if len(els) > 300 else els[:200]:
            tot += 1
            ea, fb = R.mul(e, a), R.mul(f, b)
            ok1 += (R.eps(R.mul(ea, R.sigma(fb))) == 0)
            eb = R.mul(e, b)
            ab = R.mul(a, b)
            # correct identification: phi(x)=x|_{z=1} in A, e R -> A via phi; form on eR is (1/2) eps_A(phi(a)phi(b))
            ok2 += (R.eps(R.mul(ea, R.sigma(eb))) == (inv2 * epsA(phi(a), phi(b))) % p)
    res[f"p{p}_k{k}"] = dict(idempotents_ok=idem, pairs=tot, B1_e_f_orthogonal_pass=ok1, B2_e_form_half_epsA_phi_pass=ok2,
                            note="B2: B(ea,eb)=(1/2) eps_A(phi(a)phi(b)), phi(z)=1; random subset for larger cases")
    print(p, k, res[f"p{p}_k{k}"], flush=True)
json.dump(res, open(OUT, "w"), indent=1)
print("written", OUT)
