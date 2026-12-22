"""Phase 14 tests: fast checks of the c=+1 Frobenius reduction and of the (3,3,2) dimension gap."""
import itertools, json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "python"))
import phase14_ring_sampler as RS
import phase14_c1_frobenius as FR


def test_block_lemma_B1_B2_small():
    p, k = 3, 2
    R = RS.RingM(p, k, 1, 1)
    inv2 = pow(2, -1, p)
    one = [1, 0, 0, 0]; z = R.Z()
    e = [(a + b) * inv2 % p for a, b in zip(one, z)]
    f = [(a - b) * inv2 % p for a, b in zip(one, z)]
    assert R.mul(e, e) == e and R.mul(f, f) == f and R.mul(e, f) == [0] * R.n
    def phi(x): return [(x[t] + x[k + t]) % p for t in range(k)]
    def epsA(x, y):
        out = [0] * k
        for s in range(k):
            for t in range(k - s):
                out[s + t] = (out[s + t] + x[s] * y[t]) % p
        return out[k - 1]
    for a in itertools.product(range(p), repeat=R.n):
        a = list(a)
        for b in itertools.product(range(p), repeat=R.n):
            b = list(b)
            ea, fb, eb = R.mul(e, a), R.mul(f, b), R.mul(e, b)
            assert R.eps(R.mul(ea, R.sigma(fb))) == 0
            assert R.eps(R.mul(ea, R.sigma(eb))) == (inv2 * epsA(phi(a), phi(b))) % p


def test_frobenius_S_known_values():
    assert FR.run(3, 2, 1)["S"] == [1, 2]
    assert FR.run(3, 3, 1)["S"] == [2, 3]
    r = FR.run(3, 3, 2)
    assert r["S"] == [4, 5, 6]                      # gap: dimension 3 missing
    assert 6 not in r["predicted_c1_dual_containing_dims"]
    assert 7 not in r["predicted_c1_dual_containing_dims"]


def test_sampled_c1_336_has_no_dim6_or_7():
    # Seeded sample of the actual ring (not the Frobenius model): c=+1, (p,k,m)=(3,3,2).
    rng = random.Random(1)
    R = RS.RingM(3, 3, 1, 2)
    seen = set()
    for _ in range(400):
        gens = [RS.random_sparse_vec(R, rng, density=0.3) for _ in range(rng.choice([1, 2, 3]))]
        N = RS.closure_left(R, gens)
        if 0 < len(N) < R.n and RS.is_dual_containing(R, N):
            seen.add(len(N))
    assert seen <= {8, 9, 10, 11}, seen
