# Drug Formation Hotspot Analysis

This repository contains the end-to-end workflow for my Austin Drug Crime Analytics project analyzing Austin Police Department crime reports to identify geographic and temporal drug formation patterns.

## Repository Layout

```
austin-drug-crime-analytics/
├── data/
│   ├── raw/                # Source CSV (ignored by git)
│   └── processed/          # Derived/compressed datasets
├── notebooks/
│   └── DrugFormation.ipynb # Main analysis notebook
├── reports/
│   └── figures/            # Static visualizations (map.png, etc.)
├── scripts/
│   └── prepare_data.py     # Optional helper for compression/downloads
├── Dockerfile
├── Makefile
├── requirements.txt
└── README.md
```

## Getting Started

```bash
# 1. Create virtual environment and install dependencies
make setup install

# 2. Download the crime dataset into data/raw/
#    (see instructions below or use the helper script)
make data

# 3. Execute the notebook non-interactively
make notebook
```

### Data sourcing
1. Download the `Crime_Reports.csv` extract from the Austin Police Department open data portal. Link is https://catalog.data.gov/dataset/crime-reports-bf2b7
2. Place the file under `data/raw/Crime_Reports.csv` (the directory includes a README reminder and is gitignored).
3. Optionally run `make data` to convert the CSV to Parquet and a zipped archive for faster reuse.

### Notebook workflow
- `notebooks/DrugFormation.ipynb` loads the crime dataset, engineers categorical features, fits a `HistGradientBoostingClassifier`, and evaluates spatial hotspots using ROC/Confusion metrics.
- Results are rendered into `reports/figures/` (e.g., `map.png`) and summarized at the end of the notebook.

### Docker usage
The included Dockerfile ensures a reproducible environment:
```bash
docker build -t austin-drug-crime-analytics .
docker run --rm -it -p 8888:8888 -v "$PWD":/app austin-drug-crime-analytics
```
Then open Jupyter Lab at http://localhost:8888.

### Make targets
- `make setup`: Create `.venv` virtual environment
- `make install`: Install Python dependencies
- `make data`: Run `scripts/prepare_data.py` to compress/download data
- `make notebook`: Execute notebook headlessly via `nbconvert`
- `make clean`: Remove virtual environment and Jupyter temp files
- `make docker-build` / `make docker-run`: Build and run containerized environment

## License
MIT 
