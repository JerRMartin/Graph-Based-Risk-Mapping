"""Validation-fold tuning of GraphSAGE and GraphSAGE (adjacency only), same protocol as baseline_tuning.py.

Answers R1-C4 / R2-C6 (MJ-09): tune GraphSAGE the same way as the baselines. The notebook's own
"Hyperparameter sensitivity" cell varies settings on the TEST folds (robustness only); this script never
uses the test fold for selection.

Uses the notebook's own pipeline and model code: it executes the notebook's code cells up to and including
the MODELS cell (c34b09bb), so data, features, labels, folds, graph and fit_sage are exactly the notebook's.

Protocol, repeated for every outer fold f:
  test = fold f; validation = fold (f+1) % N_FOLDS; train = the other three folds.
  1. Fit every grid config on train (seed 13), score AUC-PR on validation.
  2. Pick the best config for THIS outer fold from validation alone.
  3. Refit the chosen config and the notebook default on all four non-test folds, once per seed in SEEDS,
     and score the test fold.

Usage (from laboratory/ or the project root, .venv active):
  python laboratory/sage_tuning.py
  python laboratory/sage_tuning.py --quick     # 2 outer folds, dropout grid only
"""
import argparse, contextlib, io, json, os, sys, time, warnings
from itertools import product
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parent.parent
NOTEBOOK = ROOT / "notebooks" / "notebook.ipynb"
RESULTS = Path(__file__).resolve().parent / "results"
LAST_CELL = "c34b09bb"   # MODELS cell; everything the models need is defined by here

GRID = {"dropout": [0.3, 0.5, 0.7], "hidden": [8, 16, 32], "lr": [0.005, 0.01, 0.02]}


def load_notebook():
    import matplotlib
    matplotlib.use("Agg")
    nb = json.load(open(NOTEBOOK, encoding="utf-8"))
    ns = {"display": lambda *a, **k: None}
    cwd = os.getcwd()
    os.chdir(ROOT / "notebooks")            # notebook uses ../data relative paths
    try:
        for c in nb["cells"]:
            if c["cell_type"] != "code":
                continue
            src = "".join(c["source"])
            with contextlib.redirect_stdout(io.StringIO()):
                exec(compile(src, f"<cell {c.get('id')}>", "exec"), ns)
            if c.get("id") == LAST_CELL:
                break
    finally:
        os.chdir(cwd)
        import matplotlib.pyplot as plt
        plt.close("all")
    return ns


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    a = ap.parse_args()

    t0 = time.time()
    ns = load_notebook()
    print(f"notebook pipeline loaded ({time.time()-t0:.0f}s)", flush=True)
    from sklearn.metrics import average_precision_score as aucpr

    fit_sage, y, fold = ns["fit_sage"], np.asarray(ns["y_all"]), np.asarray(ns["fold_of_seg"])
    N, SEED, SEEDS = ns["N_FOLDS"], ns["SEED"], ns["SEEDS"]
    default = {"dropout": ns["SAGE_DROPOUT"], "hidden": ns["SAGE_HIDDEN"], "lr": ns["SAGE_LR"]}
    grid = {"dropout": GRID["dropout"]} if a.quick else GRID
    cfgs = [dict(zip(grid, v)) for v in product(*grid.values())]
    if a.quick:
        cfgs = [{**default, **c} for c in cfgs]
    folds = [0, 1] if a.quick else list(range(N))
    models = {"GraphSAGE": ns["A_MOV"], "GraphSAGE (adj.)": ns["A_EMPTY"]}
    print(f"{len(y)} segments, {y.sum()} positives; {len(cfgs)} configs x {len(folds)} folds x {len(models)} models; "
          f"test refits over seeds {SEEDS}", flush=True)

    val_rows, test_rows = [], []
    for name, A in models.items():
        t1 = time.time()
        for f in folds:
            va_f = (f + 1) % N
            te = np.where(fold == f)[0]; va = np.where(fold == va_f)[0]
            tr = np.where((fold != f) & (fold != va_f))[0]; tr_all = np.where(fold != f)[0]
            val = []
            for c in cfgs:
                s = fit_sage(tr, va, y, A, seed=SEED, **c)
                val.append(aucpr(y[va], s))
                val_rows.append({"model": name, "fold": f, **c, "val_AUC-PR": val[-1]})
            best = cfgs[int(np.argmax(val))]
            for setting, c in (("default", default), ("tuned", best)):
                for sd in SEEDS:
                    s = fit_sage(tr_all, te, y, A, seed=sd, **c)
                    test_rows.append({"model": name, "setting": setting, "fold": f, "seed": sd,
                                      "config": str(c), "AUC-PR": aucpr(y[te], s)})
            print(f"  {name:<18} fold {f}: best on validation {best}  ({time.time()-t1:.0f}s)", flush=True)

    vdf, tdf = pd.DataFrame(val_rows), pd.DataFrame(test_rows)
    RESULTS.mkdir(exist_ok=True)
    tag = time.strftime("%Y%m%d_%H%M%S") + ("_quick" if a.quick else "")
    vdf.to_csv(RESULTS / f"sage_tuning_grid_val_{tag}.csv", index=False)
    tdf.to_csv(RESULTS / f"sage_tuning_per_fold_{tag}.csv", index=False)
    pd.set_option("display.width", 200, "display.max_colwidth", 80)

    # 1) Sensitivity on validation: mean validation AUC-PR per level of each setting (others at default)
    print("\nValidation AUC-PR, one setting varied at a time (others at default), mean over outer folds:")
    rows = []
    for p, levels in grid.items():
        for v in levels:
            c = {**default, p: v}
            m = vdf[(vdf.dropout == c["dropout"]) & (vdf.hidden == c["hidden"]) & (vdf.lr == c["lr"])]
            if len(m):
                rows.append({"setting": p, "value": v, "default": "yes" if v == default[p] else "",
                             **m.groupby("model")["val_AUC-PR"].mean().round(3).to_dict()})
    print(pd.DataFrame(rows).set_index(["setting", "value"]).to_string())

    # 2) Tuned vs default on test (seed-averaged per fold, then mean over folds)
    pf = tdf.groupby(["model", "setting", "fold"])["AUC-PR"].mean().unstack("setting")
    d = pf["tuned"] - pf["default"]
    summ = pd.DataFrame({"default": pf["default"].groupby("model").mean(), "tuned": pf["tuned"].groupby("model").mean(),
                         "mean diff": d.groupby("model").mean(), "max |diff| per fold": d.abs().groupby("model").max(),
                         "folds tuned wins": d.groupby("model").apply(lambda x: f"{int((x > 0).sum())} of {len(x)}")})
    print("\nTest AUC-PR, notebook default vs validation-tuned (mean over folds of the 5-seed mean):")
    print(summ.round(3).to_string())
    print("\nConfig chosen on validation, per outer fold:")
    print(tdf[tdf.setting == "tuned"].drop_duplicates(["model", "fold"]).pivot(index="fold", columns="model", values="config").to_string())
    print(f"\nSaved to {RESULTS} (tag {tag}); total {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
