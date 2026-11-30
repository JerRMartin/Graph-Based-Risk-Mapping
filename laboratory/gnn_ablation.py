"""GCN / GAT fairness ablation on the notebook's own dataset, graph and spatial folds.

What it does
  1. Rebuilds the notebook's data pipeline by executing the notebook's own cells (same roads, telemetry,
     features, labels, graph and spatial-CV folds) and caches the result in laboratory/cache/.
  2. Stage 1: one-factor-at-a-time ablation around the notebook's GNN setup (dropout, early stopping,
     positive-class weight, skip connection, seed averaging, edge choice).
  3. Stage 2: composes the best level of each factor, chosen on VALIDATION AUC-PR only, into a
     "combined" config (pure GCN/GAT, and a variant with a skip connection).

Protocol (no test-fold leakage)
  For outer fold f: test = fold f; validation = fold (f+1) % N_FOLDS; train = the other three folds.
  All choices (early-stopping epoch, which factor level is best) use the validation fold only.
  The test fold is scored once per config and never used for selection.
  The `notebook_exact` row trains on all four non-test folds, 400 fixed epochs, like the notebook, as a
  sanity check against the notebook's table.

Usage (from the project root, with the .venv active)
  python laboratory/gnn_ablation.py                 # full run, both models
  python laboratory/gnn_ablation.py --models gcn    # one model
  python laboratory/gnn_ablation.py --quick         # 2 outer folds, fewer epochs (smoke test)
  python laboratory/gnn_ablation.py --rebuild       # rebuild the cached dataset
"""
import argparse, contextlib, copy, io, json, os, pickle, random, sys, time, warnings
from itertools import product
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parent.parent
LAB = Path(__file__).resolve().parent
NOTEBOOK = ROOT / "notebooks" / "notebook.ipynb"
CACHE = LAB / "cache" / "dataset.pkl"
RESULTS = LAB / "results"

# Notebook cells (by id) that build the dataset, in execution order
PIPELINE_CELL_IDS = ["c67bc422",  # config
                     "bf1881c6",  # load data
                     "3fb8beb2",  # nodes
                     "8959a027",  # adjacency edges
                     "77a2b5e6",  # movement edges
                     "4552826f",  # graph
                     "b5cd57f3",  # features
                     "14b003b4",  # labels
                     "9c6c7db3"]  # folds


# --------------------------------------------------------------------------------------- dataset
def build_dataset():
    """Execute the notebook's pipeline cells and keep only what the models need."""
    import geopandas as gpd
    import matplotlib
    matplotlib.use("Agg")
    nb = json.load(open(NOTEBOOK, encoding="utf-8"))
    src = {c["id"]: "".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code"}
    ns = {"np": np, "pd": pd, "gpd": gpd, "display": lambda *a, **k: None}
    cwd = os.getcwd()
    os.chdir(ROOT / "notebooks")            # the notebook uses ../data relative paths
    try:
        for cid in PIPELINE_CELL_IDS:
            print(f"  running notebook cell {cid} ...", flush=True)
            with contextlib.redirect_stdout(io.StringIO()):
                exec(compile(src[cid], f"<notebook cell {cid}>", "exec"), ns)
    finally:
        os.chdir(cwd)
    data = {
        "X": ns["X"].values.astype(float), "feature_cols": list(ns["X"].columns),
        "y": np.asarray(ns["y_all"]).astype(int), "fold": np.asarray(ns["fold_of_seg"]).astype(int),
        "adj_edges": sorted(ns["adj_edges"]), "move_edges": sorted(ns["move_edges"]),
        "move_w": {k: int(v) for k, v in ns["move_w"].items()},
        "death_xy": np.asarray(ns["death_xy"], dtype=float), "death_fold": np.asarray(ns["death_fold"]).astype(int),
        "mid_xy": np.c_[ns["segs"].mid_x.values, ns["segs"].mid_y.values],   # for the KDE baseline
        "n_folds": int(ns["N_FOLDS"]), "seed": int(ns["SEED"]), "buffer": int(ns["PRIMARY_BUFFER"]),
    }
    assert (ns["segs"].seg_id.values == np.arange(len(ns["segs"]))).all()
    return data


def load_dataset(rebuild=False):
    if CACHE.exists() and not rebuild:
        data = pickle.load(open(CACHE, "rb"))
        if "death_xy" in data:                 # older caches lack the KDE inputs -> rebuild once
            return data
    print("Building dataset from the notebook pipeline (cached afterwards) ...", flush=True)
    data = build_dataset()
    CACHE.parent.mkdir(exist_ok=True)
    pickle.dump(data, open(CACHE, "wb"))
    return data


def make_edges(data, kind):
    """Return (edge_index [2, E] both directions, edge_weight [E] or None)."""
    adj, mov, w = set(data["adj_edges"]), set(data["move_edges"]), data["move_w"]
    if kind == "adjacency":
        und = sorted(adj); wt = None
    elif kind == "union":
        und = sorted(adj | mov); wt = None
    elif kind == "weighted":     # adjacency counts 1; movement adds log(1 + shared steps)
        und = sorted(adj | mov)
        wt = np.array([(e in adj) + (np.log1p(w.get(e, 0)) if e in mov else 0.0) for e in und], dtype=np.float32)
    else:
        raise ValueError(kind)
    e = np.array(und, dtype=np.int64).T
    ei = np.concatenate([e, e[::-1]], axis=1)
    return ei, (None if wt is None else np.concatenate([wt, wt]))


# ------------------------------------------------------------------------------------------ models
def seed_everything(seed):
    import torch
    os.environ["PYTHONHASHSEED"] = str(seed)
    random.seed(seed); np.random.seed(seed)
    torch.manual_seed(seed); torch.cuda.manual_seed_all(seed)
    torch.backends.cudnn.deterministic = True; torch.backends.cudnn.benchmark = False
    torch.use_deterministic_algorithms(True, warn_only=True)


def make_model(kind, d_in, cfg, weighted):
    import torch.nn as nn
    import torch.nn.functional as F
    from torch_geometric.nn import GCNConv, GATConv
    H, heads, p = cfg["hidden"], cfg["heads"], cfg["dropout"]

    class Net(nn.Module):
        def __init__(self):
            super().__init__()
            if kind == "gcn":
                self.c1, self.c2 = GCNConv(d_in, H), GCNConv(H, 1)
            else:
                ed = 1 if weighted else None
                self.c1 = GATConv(d_in, H // heads, heads=heads, dropout=p, edge_dim=ed)
                self.c2 = GATConv(H, 1, heads=1, dropout=p, edge_dim=ed)
            self.skip = nn.Linear(d_in, 1) if cfg["skip"] else None

        def conv(self, c, x, ei, ew):
            if kind == "gcn":
                return c(x, ei, edge_weight=ew)
            return c(x, ei, edge_attr=None if ew is None else ew.view(-1, 1))

        def forward(self, x, ei, ew):
            h = F.dropout(x, p, self.training)
            h = self.conv(self.c1, h, ei, ew)
            h = F.relu(h) if kind == "gcn" else F.elu(h)
            out = self.conv(self.c2, F.dropout(h, p, self.training), ei, ew).squeeze(-1)
            if self.skip is not None:          # node's own features bypass neighbourhood averaging
                out = out + self.skip(x).squeeze(-1)
            return out
    return Net()


def aucpr(y, s):
    from sklearn.metrics import average_precision_score
    return average_precision_score(y, s)


def train_predict(kind, cfg, data, edges, tr, va, te, seed, device):
    """Train on `tr`, optionally early-stop on `va`; return probabilities for va and te."""
    import torch
    import torch.nn.functional as F
    from sklearn.preprocessing import StandardScaler
    seed_everything(seed)
    X_log = np.log1p(data["X"])
    x = torch.tensor(StandardScaler().fit(X_log[tr]).transform(X_log), dtype=torch.float32, device=device)
    y = data["y"]; yt = torch.tensor(y, dtype=torch.float32, device=device)
    ei = torch.tensor(edges[0], device=device)
    ew = None if edges[1] is None else torch.tensor(edges[1], device=device)
    tr_t = torch.as_tensor(tr, device=device)
    ratio = (y[tr] == 0).sum() / max(1, (y[tr] == 1).sum())
    pw = {"full": ratio, "sqrt": np.sqrt(ratio), "none": 1.0}[cfg["pos"]]
    pw = torch.tensor(pw, dtype=torch.float32, device=device)

    model = make_model(kind, x.shape[1], cfg, ew is not None).to(device)
    opt = torch.optim.Adam(model.parameters(), lr=cfg["lr"], weight_decay=cfg["wd"])

    def predict(idx):
        model.eval()
        with torch.no_grad():
            return torch.sigmoid(model(x, ei, ew)[torch.as_tensor(idx, device=device)]).cpu().numpy()

    best, best_state, bad = -1.0, None, 0
    for ep in range(1, cfg["epochs"] + 1):
        model.train(); opt.zero_grad()
        F.binary_cross_entropy_with_logits(model(x, ei, ew)[tr_t], yt[tr_t], pos_weight=pw).backward()
        opt.step()
        if cfg["early_stop"] and va is not None and ep % cfg["eval_every"] == 0:
            score = aucpr(y[va], predict(va))
            if score > best:
                best, best_state, bad = score, copy.deepcopy(model.state_dict()), 0
            else:
                bad += 1
                if bad >= cfg["patience"]:
                    break
    if best_state is not None:
        model.load_state_dict(best_state)
    return (predict(va) if va is not None else None), predict(te), (ep if best_state is None else None)


# ----------------------------------------------------------------------------------- experiments
BASE = dict(hidden=16, heads=4, dropout=0.5, lr=0.01, wd=5e-4, epochs=400, early_stop=False,
            eval_every=5, patience=10, pos="full", skip=False, n_seeds=1, edges="union", use_val=True)

# Factor -> alternative levels (the base level is implied)
FACTORS = {
    "dropout": [0.0, 0.1, 0.2],
    "early_stop": [True],
    "pos": ["none", "sqrt"],
    "skip": [True],
    "n_seeds": [5],
    "edges": ["adjacency", "weighted"],
}


def with_es(cfg, quick):
    """Early stopping runs longer (the point is that the stopping epoch is chosen, not fixed)."""
    cfg = dict(cfg)
    if cfg["early_stop"]:
        cfg["epochs"] = 150 if quick else 500
    return cfg


def run_config(kind, cfg, data, folds, device, edge_cache, trees=None):
    rows = []
    N = data["n_folds"]; fold = data["fold"]; y = data["y"]
    edges = edge_cache[cfg["edges"]]
    for f in folds:
        te = np.where(fold == f)[0]
        if cfg["use_val"]:
            va = np.where(fold == (f + 1) % N)[0]
            tr = np.where((fold != f) & (fold != (f + 1) % N))[0]
        else:                                    # notebook-exact: train on all non-test folds, no validation
            va = None; tr = np.where(fold != f)[0]
        pv, pt = [], []
        for s in range(cfg["n_seeds"]):
            v, t, _ = train_predict(kind, cfg, data, edges, tr, va, te, data["seed"] + s, device)
            pv.append(v); pt.append(t)
        pt = np.mean(pt, axis=0)
        row = {"fold": f, "test_AUC-PR": aucpr(y[te], pt),
               "P@25": y[te][np.argsort(-pt, kind="stable")[:25]].mean(),
               "P@50": y[te][np.argsort(-pt, kind="stable")[:50]].mean(),
               "Brier": float(np.mean((pt - y[te]) ** 2)),
               "val_AUC-PR": aucpr(y[va], np.mean(pv, axis=0)) if va is not None else np.nan}
        rows.append(row)
    return rows


def tree_reference(data, folds):
    """RF / XGBoost with the notebook's settings, trained on all non-test folds (for context)."""
    from sklearn.ensemble import RandomForestClassifier
    from xgboost import XGBClassifier
    rows = []
    X, y, fold, seed = data["X"], data["y"], data["fold"], data["seed"]
    for f in folds:
        te = np.where(fold == f)[0]; tr = np.where(fold != f)[0]
        rf = RandomForestClassifier(n_estimators=300, min_samples_leaf=3, class_weight="balanced_subsample",
                                    n_jobs=-1, random_state=seed).fit(X[tr], y[tr])
        spw = (y[tr] == 0).sum() / max(1, (y[tr] == 1).sum())
        xg = XGBClassifier(n_estimators=300, max_depth=4, learning_rate=0.05, subsample=0.8, colsample_bytree=0.8,
                           scale_pos_weight=spw, eval_metric="aucpr", random_state=seed, n_jobs=-1).fit(X[tr], y[tr])
        for name, m in (("Random forest", rf), ("XGBoost", xg)):
            p = m.predict_proba(X[te])[:, 1]
            rows.append({"model": name, "config": "notebook settings", "fold": f, "test_AUC-PR": aucpr(y[te], p),
                         "P@25": y[te][np.argsort(-p, kind="stable")[:25]].mean(),
                         "P@50": y[te][np.argsort(-p, kind="stable")[:50]].mean(),
                         "Brier": float(np.mean((p - y[te]) ** 2)), "val_AUC-PR": np.nan})
    return rows


def summarize(df):
    g = df.groupby(["model", "config"], sort=False)
    out = pd.DataFrame({
        "val AUC-PR": g["val_AUC-PR"].mean(),
        "test AUC-PR": g["test_AUC-PR"].mean(), "test std": g["test_AUC-PR"].std(),
        "P@25": g["P@25"].mean(), "P@50": g["P@50"].mean(), "Brier": g["Brier"].mean()})
    return out.round(3)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="+", default=["gcn", "gat"], choices=["gcn", "gat"])
    ap.add_argument("--quick", action="store_true", help="2 outer folds, shorter training (smoke test)")
    ap.add_argument("--rebuild", action="store_true", help="rebuild the cached dataset from the notebook")
    ap.add_argument("--no-trees", action="store_true", help="skip the RF/XGBoost reference rows")
    a = ap.parse_args()

    import torch
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    data = load_dataset(a.rebuild)
    folds = [0, 1] if a.quick else list(range(data["n_folds"]))
    print(f"{len(data['y'])} segments, {data['X'].shape[1]} features, positives={data['y'].sum()} "
          f"({data['y'].mean():.1%}), seed={data['seed']}, device={device}, outer folds={folds}", flush=True)
    edge_cache = {k: make_edges(data, k) for k in ("adjacency", "union", "weighted")}
    quick_epochs = 60 if a.quick else None

    all_rows = []
    for kind in a.models:
        print(f"\n=== {kind.upper()} ===", flush=True)
        t0 = time.time()

        def go(name, cfg):
            cfg = with_es(cfg, a.quick)
            if quick_epochs and not cfg["early_stop"]:
                cfg["epochs"] = quick_epochs
            t = time.time()
            rows = run_config(kind, cfg, data, folds, device, edge_cache)
            for r in rows:
                r.update(model=kind.upper(), config=name)
            all_rows.extend(rows)
            m = pd.DataFrame(rows)
            print(f"  {name:<28} val {m['val_AUC-PR'].mean():.3f}  test {m['test_AUC-PR'].mean():.3f}  "
                  f"({time.time()-t:.0f}s)", flush=True)
            return m

        # reference: the notebook's exact setup (all non-test folds for training, fixed 200 epochs)
        go("notebook_exact", {**BASE, "use_val": False})
        # Stage 1: one factor at a time
        base_m = go("base (notebook, 75% train)", BASE)
        val = {}                                   # factor -> {level: mean val AUC-PR}
        for fac, levels in FACTORS.items():
            val[fac] = {BASE[fac]: base_m["val_AUC-PR"].mean()}
            for lv in levels:
                m = go(f"{fac}={lv}", {**BASE, fac: lv})
                val[fac][lv] = m["val_AUC-PR"].mean()
        # Stage 2: best level per factor chosen on validation AUC-PR only
        best = {fac: max(v, key=v.get) for fac, v in val.items()}
        print(f"  selected on validation: {best}", flush=True)
        go("combined (pure)", {**BASE, **best, "skip": False})
        go("combined (+skip)", {**BASE, **best, "skip": True})
        print(f"  {kind.upper()} total {(time.time()-t0)/60:.1f} min", flush=True)

    if not a.no_trees:
        print("\n=== reference: trees (notebook settings) ===", flush=True)
        all_rows.extend(tree_reference(data, folds))

    df = pd.DataFrame(all_rows)
    RESULTS.mkdir(exist_ok=True)
    tag = time.strftime("%Y%m%d_%H%M%S") + ("_quick" if a.quick else "")
    df.to_csv(RESULTS / f"ablation_per_fold_{tag}.csv", index=False)
    summ = summarize(df)
    summ.to_csv(RESULTS / f"ablation_summary_{tag}.csv")
    pd.set_option("display.width", 200, "display.max_rows", 200)
    print("\n" + summ.to_string())
    print(f"\nSaved to {RESULTS}")


if __name__ == "__main__":
    main()
