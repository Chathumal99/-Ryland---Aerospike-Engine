# Post-processing scripts

| Script | What it does |
|---|---|
| `make_report_figures.py` | Builds figures 2–4 of the CFD report (thrust breakdown, plug wall pressure, thrust against pressure ratio) |
| `integrate_wall_pressure.py` | Integrates the exported wall pressures into axial forces, to check the Fluent force report |

The file paths inside the scripts point to the workspace where they were first run; change them to the files in this repository before running. Requires Python with numpy, scipy and matplotlib.
