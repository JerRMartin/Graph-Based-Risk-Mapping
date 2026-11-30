"""Minimal hyperparameter tuning for the non-graph baselines (RF, XGBoost, KDE) on the notebook's dataset.

Same data, features, labels and spatial folds as the notebook (loaded through gnn_ablation.load_dataset).

Protocol (no test-fold leakage), repeated for every outer fold f:
  test = fold f; validation = fold (f+1) % N_FOLDS; train = the other three folds.
  1. Fit every grid config on train, score on validation (AUC-PR).
  2. Pick the best config for THIS outer fold from validation alone.
  3. Refit that config on all four non-test folds (train + validation) and score the test fold once.
The same refit-and-test is done for the notebook's default settings, so the two are directly comparable.

Usage (project root, .venv active):
  python laboratory/baseline_tuning.py
  python laboratory/baseline_tuning.py --quick     # 2 outer folds
"""
import argparse, sys, time, warnings
from itertools import product
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from gnn_ablation import load_dataset, aucpr, RESULTS   # noqa: E402

# ---- grids: deliberately small ("minimum" tuning). The notebook default is marked in each grid ----
RF_GRID = {"min_samples_leaf": [1, 3, 10], "max_features": ["sqrt", 0.5], "n_estimators": [300]}      # default: leaf 3, sqrt
XGB_GRID = {"max_depth": [2, 4, 6], "learning_rate": [0.05, 0.1], "n_estimators": [100, 300]}         # default: depth 4, lr .05, 300
KDE_GRID = {"bandwidth": [500, 1000, 2000, 5000, 10000]}                                              # default: 2000 m
DEFAULTS = {"Random forest": {"min_samples_leaf": 3, "max_features": "sqrt", "n_estimators": 300},
            "XGBoost": {"max_depth": 4, "learning_rate": 0.05, "n_estimators": 300},
            "KDE (historical deaths)": {"bandwidth": 2000}}
GRIDS = {"Random forest": RF_GRID, "XGBoost": XGB_GRID, "KDE (historical deaths)": KDE_GRID}


def configs(grid):
    keys = list(grid)
    return [dict(zip(keys, v)) for v in product(*grid.values())]


def fit_score(model, cfg, data, tr, ev):
    """Fit on segments `tr`, return a risk score for segments `ev`. Folds of `tr` define the KDE's training deaths."""
    X, y, seed = data["X"], data["y"], data["seed"]
    if model == "Random forest":
        from sklearn.ensemble import RandomForestClassifier
        m = RandomForestClassifier(class_weight="balanced_subsample", n_jobs=-1, random_state=seed, **cfg).fit(X[tr], y[tr])
        return m.predict_proba(X[ev])[:, 1], True
    if model == "XGBoost":
        from xgboost import XGBClassifier
        spw = (y[tr] == 0).sum() / max(1, (y[tr] == 1).sum())
        m = XGBClassifier(subsample=0.8, colsample_bytree=0.8, scale_pos_weight=spw, eval_metric="aucpr",
                          random_state=seed, n_jobs=-1, **cfg).fit(X[tr], y[tr])
        return m.predict_proba(X[ev])[:, 1], True
    from sklearn.neighbors import KernelDensity
    train_deaths = data["death_xy"][np.isin(data["death_fold"], np.unique(data["fold"][tr]))]
    kde = KernelDensity(bandwidth=cfg["bandwidth"]).fit(train_deaths)
    return kde.score_samples(data["mid_xy"][ev]), False


def metrics(y, s, is_prob):
    order = np.argsort(-s, kind="stable")
    return {"AUC-PR": aucpr(y, s), "P@25": y[order[:25]].mean(), "P@50": y[order[:50]].mean(),
            "Brier": float(np.mean((s - y) ** 2)) if is_prob else np.nan}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--rebuild", action="store_true")
    a = ap.parse_args()

    data = load_dataset(a.rebuild)
    N, fold, y = data["n_folds"], data["fold"], data["y"]
    folds = [0, 1] if a.quick else list(range(N))
    print(f"{len(y)} segments, positives={y.sum()} ({y.mean():.1%}), seed={data['seed']}, outer folds={folds}", flush=True)

    rows, grid_rows = [], []
    for model, grid in GRIDS.items():
        t0 = time.time()
        cfgs = configs(grid)
        for f in folds:
            va_f = (f + 1) % N
            te = np.where(fold == f)[0]; va = np.where(fold == va_f)[0]
            tr = np.where((fold != f) & (fold != va_f))[0]; tr_all = np.where(fold != f)[0]
            val = []
            for c in cfgs:
                s, _ = fit_score(model, c, data, tr, va)
                val.append(aucpr(y[va], s))
                grid_rows.append({"model": model, "fold": f, "config": str(c), "val_AUC-PR": val[-1]})
            best = cfgs[int(np.argmax(val))]
            for name, c in (("default", DEFAULTS[model]), ("tuned", best)):
                s, is_prob = fit_score(model, c, data, tr_all, te)
                rows.append({"model": model, "setting": name, "fold": f, "config": str(c), **metrics(y[te], s, is_prob)})
        print(f"  {model:<24} {len(cfgs)} configs x {len(folds)} folds  ({time.time()-t0:.0f}s)", flush=True)

    df = pd.DataFrame(rows)
    RESULTS.mkdir(exist_ok=True)
    tag = time.strftime("%Y%m%d_%H%M%S") + ("_quick" if a.quick else "")
    df.to_csv(RESULTS / f"baseline_tuning_per_fold_{tag}.csv", index=False)
    pd.DataFrame(grid_rows).to_csv(RESULTS / f"baseline_tuning_grid_val_{tag}.csv", index=False)

    g = df.groupby(["model", "setting"], sort=False)
    summ = pd.DataFrame({"test AUC-PR": g["AUC-PR"].mean(), "std": g["AUC-PR"].std(),
                         "P@25": g["P@25"].mean(), "P@50": g["P@50"].mean(), "Brier": g["Brier"].mean()}).round(3)
    pd.set_option("display.width", 200, "display.max_colwidth", 80)
    print("\n" + summ.to_string())

    p = df.pivot_table(index=["model", "fold"], columns="setting", values="AUC-PR")
    d = (p["tuned"] - p["default"]).groupby("model", sort=False)
    print("\nTuned - default (test AUC-PR):")
    print(pd.DataFrame({"mean diff": d.mean(), "folds tuned wins": d.apply(lambda x: int((x > 0).sum()))}).round(3).to_string())

    print("\nConfig chosen on validation, per outer fold:")
    print(df[df.setting == "tuned"].pivot(index="fold", columns="model", values="config").to_string())
    print(f"\nSaved to {RESULTS}")


if __name__ == "__main__":
    main()
