"""Phase 11 Task 3: d>=2 search for sigma-dual-containing ideals at (p,k,m)=(3,4,1), n=8 (frames SAMPLED).
For each dual-containing ideal N (exhaustive list, 12 ideals), try random Euclidean frames M (M^T M = G) and
record the best distance found (exact min weight of M(N\\N^B)). Output results/outer_twist/phase11_search_k4.json
"""
import json, os, sys, random, platform
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import phase11_frames as pf
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase11_search_k4.json")

def main():
    p, k, m = 3, 4, 1
    ideals, G, n = pf.dual_containing_ideals(p, k, m)
    rng = random.Random(7)
    frames = []
    for _ in range(150):
        M = pf.random_frame(G, p, n, rng, tries=20)
        if M is not None:
            frames.append(M)
    out = []
    for idx, I in enumerate(ideals):
        N = I["N"]; best = None; cnt2 = 0; valid = 0
        for M in frames:
            d = pf.code_distance(N, G, M, p)
            if d is None: continue
            valid += 1
            best = d if best is None else max(best, d)
            cnt2 += (d >= 2)
        rec = dict(index=idx, dimN=I["dimN"], k_quantum=2 * I["dimN"] - n, frames_tested=len(frames),
                   valid_frames=valid, best_distance_found=best, frames_with_d_ge_2=cnt2)
        out.append(rec); print(json.dumps(rec), flush=True)
    json.dump({"description": "Phase 11 d>=2 search, (p,k,m)=(3,4,1), frames sampled",
               "meta": {"python": platform.python_version()}, "ideals": out}, open(OUT, "w"), indent=2)
    print("written")

if __name__ == "__main__":
    main()
