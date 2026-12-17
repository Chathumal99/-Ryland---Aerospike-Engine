# CFD results

Exported data from ANSYS Fluent (2021 R2). The solution files themselves (`.cas.h5`, `.dat.h5`) are kept offline in `C:\CFD_Results`.

| File | What it is |
|---|---|
| `wall-pressure-attempt10-sea-level.xy` | Static pressure along wall_cowl and wall_plug, sea level, Attempt 10 (the valid sea-level solution) |
| `wall-pressure-attempt14b-REJECTED.xy` | Same, Attempt 14b. Rejected: its far field had not relaxed to ambient (105 kPa instead of 101.3 kPa). Kept for the record |

Add here:

- Report files from Fluent: `fx_walls-rfile.out`, `mdot_in-rfile.out`, `mdot_net-rfile.out` (one subfolder per attempt, e.g. `attempt10/`)
- Force report tables (screenshots or text)
- `ANSYS.pdf`, the hand-written attempt notes for Attempts 01–07
