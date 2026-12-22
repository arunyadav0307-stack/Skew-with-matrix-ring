"""Phase 15: collect enumerator summaries into one machine-readable JSON with derived checks.
Reads results/outer_twist/phase15_enum_summaries/*.txt (output of phase15_enum.c; see phase15_generalise.sh),
results/outer_twist/phase15_python_crosscheck/*.json, results/outer_twist/phase15_frobenius_S_values.json.
Writes results/outer_twist/phase15_exact_counts.json with, per (p,k,m,twist):
  total submodules, submodules per dim, dual-containing per dim (proper nonzero, and whole module separately),
  dimension SET, multiset equality with the other twist, and the duality-symmetry check count(d)=count(n-d).
"""
import glob, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "..", "results", "outer_twist")


def parse(fn):
    txt = open(fn).read()
    m = re.search(r"p=(\d+) k=(\d+) m=(\d+) n=(\d+) maxdim=(\d+) total_submodules_dim<=maxdim=(\d+)", txt)
    p, k, mm, n, maxdim, total = map(int, m.groups())
    subs, dc = {}, {}
    for d, s, c in re.findall(r"dim (\d+): submodules (\d+) dual_containing (\d+)", txt):
        subs[int(d)] = int(s); dc[int(d)] = int(c)
    return dict(p=p, k=k, m=mm, n=n, maxdim=maxdim, total=total, submodules_by_dim=subs, dual_containing_by_dim=dc)


if __name__ == "__main__":
    out = {"description": "Phase 15 exact enumeration summaries (C enumerator phase15_enum.c; exhaustive; full lattice unless maxdim<n)",
           "convention": "dual-containing = N^perp subset N (CSS); dim 0 and dim n counted in the per-dim table; 'proper' excludes them",
           "cases": {}}
    for fn in sorted(glob.glob(os.path.join(RES, "phase15_enum_summaries", "*_summary.txt"))):
        name = os.path.basename(fn).replace("_summary.txt", "")
        r = parse(fn)
        if "full" in name:
            tw = "c=-1" if name.endswith("cm1") else "c=+1"
        else:
            tw = "c=-1" if name.endswith("m1") else "c=+1"
        r["twist"] = tw
        r["proper_dc_multiplicities"] = {d: v for d, v in r["dual_containing_by_dim"].items() if 0 < d < r["n"] and v}
        r["whole_module_dual_containing"] = r["dual_containing_by_dim"].get(r["n"], 0)
        r["dimension_set_proper"] = sorted(r["proper_dc_multiplicities"])
        r["duality_symmetric_counts"] = all(r["submodules_by_dim"].get(d, 0) == r["submodules_by_dim"].get(r["n"] - d, 0) for d in range(r["n"] + 1)) if r["maxdim"] >= r["n"] else None
        out["cases"][name] = r
    # pair up twists
    pairs = {}
    for name, r in out["cases"].items():
        key = f"p{r['p']}_k{r['k']}_m{r['m']}"
        pairs.setdefault(key, {})[r["twist"]] = r
    out["twist_comparison"] = {}
    for key, d in sorted(pairs.items()):
        if "c=+1" in d and "c=-1" in d and d["c=+1"]["maxdim"] >= d["c=+1"]["n"]:
            a, b = d["c=+1"], d["c=-1"]
            out["twist_comparison"][key] = dict(
                dimension_set_equal=a["dimension_set_proper"] == b["dimension_set_proper"],
                dimension_multiset_equal=a["proper_dc_multiplicities"] == b["proper_dc_multiplicities"],
                dims_c_plus=a["dimension_set_proper"], dims_c_minus=b["dimension_set_proper"],
                mult_c_plus={str(k_): v for k_, v in a["proper_dc_multiplicities"].items()},
                mult_c_minus={str(k_): v for k_, v in b["proper_dc_multiplicities"].items()})
    # python cross-checks
    py = []
    for fn in sorted(glob.glob(os.path.join(RES, "phase15_python_crosscheck", "*.json"))):
        for run in json.load(open(fn))["runs"]:
            py.append(run)
    out["python_crosscheck_runs"] = py
    # Frobenius S values (c=+1 reduction)
    fp = os.path.join(RES, "phase15_frobenius_S_values.json")
    if os.path.exists(fp):
        out["frobenius_c_plus_reduction_S_values"] = json.load(open(fp))
    json.dump(out, open(os.path.join(RES, "phase15_exact_counts.json"), "w"), indent=1, sort_keys=True)
    print("written", len(out["cases"]), "cases;", len(out["twist_comparison"]), "twist pairs;", len(py), "python runs")
