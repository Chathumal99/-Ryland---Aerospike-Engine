# Ryland - Aerospike Engine

A 2 kN kerolox truncated annular aerospike rocket engine, designed in Sri Lanka for the first time.

![Plug wall pressure at sea level against the design pressure](docs/images/fig3-plug-wall-pressure.png)

## The engine

| | |
|---|---|
| Thrust | 2,000 N at sea level (8 cells × 250 N) |
| Propellants | LOX / RP-1, O/F 2.0 |
| Chamber pressure | 20 bar |
| Configuration | Truncated annular aerospike, 8 clustered slot cells |
| Plug | Angelino contour for pressure ratio 100 (area ratio 11.0), truncated at 25% length |
| Throat area | 748.7 mm² total |
| Mass flow | 0.9145 kg/s |
| Isp (sea level, design) | 223 s |

## Status

- [x] Concept and configuration
- [x] Performance sizing (NASA CEA)
- [x] Cell chambers, cell nozzles and tilt
- [x] Plug contour and truncation
- [x] 2D axisymmetric CFD (ANSYS Fluent): **1,995 N at sea level against a 2,000 N target**
- [ ] Injector
- [ ] Thermal and structural analysis
- [ ] CAD and machining
- [ ] Testing

## Key result

CFD of the engine at sea level gives 1,995 N (95.4% of ideal thrust), with the throat choked at the design flow. The plug wall pressure follows its method-of-characteristics design, overexpands below ambient, and is then pushed back up by compression waves from the jet's free edge: altitude compensation, seen directly. Full details in the [CFD report](docs/cfd-report.md).

## Repository layout

| Folder | Contents |
|---|---|
| [`docs/`](docs) | [Design calculations](docs/design-calculations.md), [CFD report](docs/cfd-report.md), [project record](docs/project-record.md) |
| [`design/cea/`](design/cea) | NASA CEA input and output files |
| [`design/plug-contour/`](design/plug-contour) | Plug contour coordinates (CSV), plot and generating script |
| [`cfd/geometry/`](cfd/geometry) | 2D CFD domain (DXF) and the script that builds it |
| [`cfd/results/`](cfd/results) | Exported Fluent data (wall pressures, report files, force tables) |
| [`cfd/figures/`](cfd/figures) | CFD figures |
| [`cfd/scripts/`](cfd/scripts) | Post-processing scripts |
| [`injector/`](injector) | Injector design (next) |
| [`cad/`](cad) | CAD models and drawings (to come) |

ANSYS case and data files (`.cas.h5`, `.dat.h5`) are too large for GitHub and are kept offline.

## Author

Chathumal Ranganayaka (hello@chathumal.blog)
