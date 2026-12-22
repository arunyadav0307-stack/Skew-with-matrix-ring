"""Phase 14 randomised search (SAMPLED, seeded): dual-containing left ideals of R_c^2 for (p,k)=(3,3).

Seed: 1414.  Generates left ideals as closures of 1-3 random sparse vectors and records the dimensions of
the dual-containing ones.  This is a SAMPLE: absence of a dimension in the sample is NOT evidence of
absence in the ring.  Any dual-containing ideal found is an EXISTENCE certificate (verified exactly).
Output: results/outer_twist/phase14_random_336.json
"""
import json, os, platform, random, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import phase14_ring_sampler as RS
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase14_random_336.json")


def main(trials=int(os.environ.get("P14_TRIALS", "4000")), seed=1414):
    rng = random.Random(seed)
    out = dict(description="Phase 14 SAMPLED search: dual-containing left ideals of R_c^2, (p,k)=(3,3), seed 1414",
               meta=dict(python=platform.python_version(), numpy=np.__version__, seed=seed, trials=trials),
               results={})
    t0 = time.time()
    for c in (2, 1):                       # c = -1 (=2 mod 3) and c = +1
        R = RS.RingM(3, 3, c, 2)
        counts = {}
        examples = {}
        for t in range(trials):
            ng = rng.choice([1, 2, 2, 3])
            gens = [RS.random_sparse_vec(R, rng, density=rng.choice([0.15, 0.3, 0.5])) for _ in range(ng)]
            N = RS.closure_left(R, gens)
            d = len(N)
            if d in (0, R.n):
                continue
            if RS.is_dual_containing(R, N):
                counts[d] = counts.get(d, 0) + 1
                if d not in examples:
                    examples[d] = [list(map(int, x)) for x in N]
        out["results"][f"c={'-1' if c == 2 else '+1'}"] = dict(dual_containing_dim_counts=dict(sorted(counts.items())),
                                                                 example_bases={str(k_): v for k_, v in examples.items()})
        print("c", c, dict(sorted(counts.items())), round(time.time() - t0, 1), flush=True)
        json.dump(out, open(OUT, "w"), indent=1)
    print("written", OUT)


if __name__ == "__main__":
    main()
