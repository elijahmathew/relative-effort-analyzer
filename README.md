
# Relative Effort Analyzer

Small Python library to normalize ride effort (1–5 scale) from **power**, **grade**, and **heart rate**.
Useful for comparing flats vs. climbs without obsessing over watts alone.

## Install (local)
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -U pip numpy matplotlib
```

## Quick start
```bash
from rel_effort import rolling_effort, EffortConfig
scores = rolling_effort(power, grade, hr, EffortConfig(ftp=260, hr_max=190), fs_hz=1.0)
```

Run the example plot:
```bash
python examples/example_run.py
```

## Inputs
- `power_w`  — watts (array)
- `grade`    — road grade as decimal (0.05 = 5%)
- `hr_bpm`   — heart rate in bpm (optional)

## How it works (heuristic)
- Boosts effective power slightly on positive grades (configurable bias)
- Compresses power vs. FTP via logistic curve → 0..5
- Blends with HR proportion of HRmax → 0..5
- Smooths with a short rolling window

## Repo Layout
```
relative-effort-analyzer/
├── rel_effort/
│   ├── __init__.py
│   └── effort.py
├── data/
│   └── sample_ride.csv
├── examples/
│   └── example_run.py
└── README.md
```
