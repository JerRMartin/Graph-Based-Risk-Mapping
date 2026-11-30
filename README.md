# Graph-Based Risk Mapping

**Mining Road Networks to Rank Vehicular Mortality Risk for Florida Panthers**
George Alenchery, Marcelo Amorim, and Jeremy Martin, Florida Gulf Coast University (FLAIRS paper, CAI 6107, Fall 2026)

We ask whether a graph neural network that links road segments by observed panther movement ranks segments by
collision risk better than models without graph structure. The road network of four southwest Florida counties is
split into 2,631 segments, joined by physical adjacency and by movement edges built from FWC telemetry, and every model
is scored against 399 recorded vehicular deaths under spatial block cross-validation.

## Contents

| Path | What it holds |
|---|---|
| `notebooks/notebook.ipynb` | The single notebook that runs every experiment in the paper, from raw data to figures. All parameters are set in its configuration cell. |
| `results/SUPPLEMENTARY_TABLES.md` | Results the paper summarizes or points to: per-fold scores, bootstrap intervals, the length-budget table, neighbor-feature baselines, movement-edge settings, telemetry-years labels, block-size and buffer sensitivity, and the Brier comparison. |
| `laboratory/` | Validation-fold tuning of the baselines (`baseline_tuning.py`), the GCN/GAT variant study (`gnn_ablation.py`), and the GraphSAGE tuning check (`sage_tuning.py`), with their output CSVs in `laboratory/results/`. |
| `data/`, `geoJSON/`, `LRS Routes with Measures TDA/` | Input data: FWC panther telemetry and mortality, the FDOT LRS road layer, and the FDOT Statewide Wildlife Crossings layer (used only for evaluation). `data/README.txt` gives each dataset's source, version, access date, size, columns, target and preprocessing. |
| `paper/figures/` | Figures used in the paper. |
| `requirements.txt` | Pinned package versions. |

## Running

```bash
python -m venv .venv
.venv/Scripts/activate        # Windows; on macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook notebooks/notebook.ipynb
```

Run the notebook top to bottom. Every model is trained with five seeds (13, 1, 2, 3, 4) on the same five spatial folds
(15 km blocks); the label buffer is 100 m for the main results. The cells that refit models for each seed (main
results, length-budget recall, bootstrap intervals, movement-edge settings) take the longest.

## Data sources

- Florida Fish and Wildlife Conservation Commission: Florida Panther Telemetry and Florida Panther Mortality.
- Florida Department of Transportation: LRS Routes with Measures, and Statewide Wildlife Crossings Public (January 2026).

Full citations are in the paper.
