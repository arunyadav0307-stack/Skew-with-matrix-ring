"""Phase 13 Task 2 (E3, limitation check): does the invariant tuple (k, d, WE(C), WE(C^perp)) separate the EXACT
monomial classes of all exhaustively enumerated isotropic families?  Output results/outer_twist/phase13_tuple_separation.json"""
import itertools, json, os, platform, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import phase13_isotropic as iso
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase13_tuple_separation.json")

def wenum(B, p, n):
    """Weight distribution of the span of the rows of B (exhaustive over F_p^dim)."""
    B = np.array(B, dtype=np.int64).reshape(-1, n)
    co = np.array(list(itertools.product(range(p), repeat=B.shape[0])), dtype=np.int64)
    W = (co @ B) % p
    return tuple(np.bincount(np.count_nonzero(W, axis=1), minlength=n + 1).tolist())


def main():
    out = dict(description="Exact class vs invariant-tuple separation for exhaustively enumerated isotropic families",
               meta=dict(python=platform.python_version(), numpy=np.__version__), cases=[])
    cases = [(3, 4, 1), (5, 4, 1), (3, 6, 1), (3, 6, 2), (5, 6, 1), (5, 6, 2), (3, 8, 1), (3, 8, 2), (3, 8, 3)]
    for (p, n, r) in cases:
        p_ = p
        fam = iso.isotropic_subspaces(p, n)[r]
        classes = {}
        for D in fam:
            key = iso.canon_monomial(list(D), p, n)
            classes.setdefault(key, D)
        tuples = {}
        for key, D in classes.items():
            C = iso.perp_basis(D, p, n)                       # C = D^perp; C^perp = D
            t = (n - 2 * r, iso.dist_CSS(list(D), p, n), wenum(C, p, n), wenum(D, p, n))
            tuples.setdefault(json.dumps(t), []).append(key)
        rec = dict(p=p, n=n, r=r, num_monomial_classes=len(classes), num_distinct_tuples=len(tuples),
                   tuple_separates_all_classes=(len(tuples) == len(classes)))
        out["cases"].append(rec); print(json.dumps(rec), flush=True)
        json.dump(out, open(OUT, "w"), indent=1)      # incremental: a timeout keeps completed cases
    print("written")

if __name__ == "__main__":
    main()
