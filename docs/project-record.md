# Aerospike engine – design and CFD record

Dec 17, 2026 · @Chathumal

## Status at a glance

The engine design is complete on paper and the sea-level CFD validates it: **1,995 N against a 2,000 N target** (Attempt 10, 16 Dec 2026).

- **Done:** concept, configuration (truncated annular aerospike, 8 slot cells), full sizing, CEA runs, cell and slot geometry, plug contour (Angelino), 2D CFD domain and mesh, sea-level CFD, pressure-ratio sweep from 19.74 down to 10 (Attempt 13, steps A–D).
- **Next CFD:** mesh independence study at sea level, then bell-nozzle comparison.
- **Optional:** further sweep points (pressure ratio 5, 3, 50, 100), 3D sector model.
- **Next real engineering:** injector, manifolds, round-to-slot convergent, thermal (Bartz), structures and materials, CAD and machining plan.

## How to use this record

This document is the project’s single source of truth. Nobody has to remember the details; they live here.

1. **Starting a new chat with Claude:** paste this document’s link and say “continue the aerospike project from this record”. Claude reads it and picks up where it says.
2. **After each CFD attempt:** add a row to the attempt log and update Status at a glance.
3. **When a number changes:** change it in Locked design numbers and note why.
4. **Source labels:** \[DECISION\] chosen by us · \[WATNEY\] carried over from the Watney engine · \[CEA\] from NASA CEA · \[ASSUMED\] engineering assumption · \[CALC\] calculated · \[CFD\] from ANSYS Fluent · \[CONST\] physical constant.

## Locked design numbers

Kerolox, 2 kN total from 8 cells at 20 bar chamber pressure; the plug is designed for pressure ratio 100.

| Parameter | Value | Source |
| --- | --- | --- |
| Total thrust (sea level) | 2,000 N | \[DECISION\] |
| Cells | 8 × 250 N, slot cells (XRS-2200 style) | \[DECISION\] |
| Chamber pressure P\_c | 20 bar | \[DECISION\] |
| Mixture ratio O/F | 2.0 | \[WATNEY\] |
| Propellants | LOX at 90.17 K, RP-1 at 298.15 K | \[WATNEY\] |
| Ideal c\* | 1,779.9 m/s | \[CEA\] |
| c\* efficiency | 0.92 | \[WATNEY\] |
| Actual c\* | 1,637.5 m/s | \[CALC\] |
| C\_F ideal (sea level, pressure ratio 19.74) | 1.4059 | \[CEA\] |
| C\_F efficiency | 0.95 | \[ASSUMED\] |
| C\_F design | 1.3356 | \[CALC\] |
| Total throat area A\_t | 748.7 mm² | \[CALC\] |
| Throat area per cell | 93.59 mm² (round equivalent d\_t = 10.92 mm) | \[CALC\] |
| Total mass flow | 0.9145 kg/s (LOX 0.6096, fuel 0.3048) | \[CALC\] |
| Mass flow per cell | 114.3 g/s (LOX 76.2, fuel 38.1) | \[CALC\] |
| Isp (sea level) | 223.0 s | \[CALC\] |
| Propellant for 5 s burn | 4.57 kg | \[CALC\] |
| Plug design pressure ratio | 100 (exit pressure 0.2 bar) | \[DECISION\] |
| Overall area ratio | 11.0 (CEA band 10.585 frozen – 11.438 equilibrium) | \[CEA\] |
| Exit area | 8,236 mm² | \[CALC\] |
| Cell ring diameter | 102.4 mm (lip radius 51.20 mm) | \[CALC\] |
| Cell area ratio | 2.0 | \[DECISION\] |
| Cell exit Mach | 2.080 | \[CALC\] |
| Cell tilt | 38.6° (37.7–41.0° over the γ range) | \[CALC\] |
| Cell exit pressure | 2.31 bar | \[CALC\] |
| γ effective | 1.2356 | \[CALC\] |
| L\* | 1.2 m | \[WATNEY\] |
| Chamber volume per cell | 112.3 cm³ | \[CALC\] |
| Contraction ratio | 8 | \[DECISION\] |
| Chamber diameter | 30.88 mm | \[CALC\] |
| Convergent (30°) | 17.3 mm long | \[CALC\] |
| Cylinder length | 141.5 mm | \[CALC\] |
| Chamber orientation | Parallel to engine axis; flow turned 38.6° in the round-to-slot convergent | \[DECISION\] |
| Engine outer diameter | about 155 mm | \[CALC\] |
| Plug truncation | 25% length: 41.2 mm long, base diameter 44.6 mm, ideal loss 1.05% | \[DECISION\] / \[CALC\] |
| Bell comparison | Bell of the same area ratio loses 15–16% at sea level | \[CALC\] |

Slot cells were chosen because round cells do not fit the ideal annular contour: the exit would be three times too tall and the inner edge would sit at 39.1 mm radius.

## CEA results

NASA CEA (CEARUN), 20 bar, O/F 2.0, for pressure ratios 19.74 (sea level), 50 and 100. Frozen runs freeze the composition at the throat (NFZ = 2).

| Pressure ratio | Area ratio (equilibrium) | C\_F (equilibrium) | γ (equilibrium) | Area ratio (frozen) | C\_F (frozen) |
| --- | --- | --- | --- | --- | --- |
| 19.74 | 3.5841 | 1.4059 | 1.226 | 3.3908 | 1.3852 |
| 50 | 6.8983 | 1.5531 | 1.236 | 6.4551 | 1.5237 |
| 100 | 11.438 | 1.6402 | 1.238 | 10.585 | 1.6048 |

**Throat conditions:** 11.407 bar, 3,021.57 K, viscosity 0.9353 mP, Prandtl number 0.3997, c\_p 3.6519 kJ/kg·K.

**Molar mass check:** R = (c\* · Γ)² / T\_c gives 20.70 g/mol, matching CEA’s 20.655 g/mol.

**CEARUN entry tips:** pressure Low 20 / High 21 / Interval 1; O/F Low 2.0 / High 2.1 / Interval 0.1; pressure ratios one per row.

## Geometry

**Slot cells (hardware):** width 34.33 mm, throat gap 2.73 mm, exit gap 5.45 mm, 2 mm dividing walls, 94.5% ring coverage.

**Plug contour:** Angelino approximate method of characteristics with γ = 1.2355987, A\_t = 748.72436 mm², area ratio 11.0, cell exit Mach 2.07974. Truncated at 25% length.

**2D CFD slot (annular equivalent):** exit gap 4.83 mm, throat gap 2.279 mm, divergent 4.77 mm long, inlet gap 7.97 mm located 12 mm upstream of the throat.

| Key point | x (mm) | r (mm) |
| --- | --- | --- |
| Lip | 0 | 51.2015 |
| Slot exit, inner | −3.017 | 47.426 |
| Throat, inner | −5.943 | 51.399 |
| Throat, outer | −4.520 | 53.179 |
| Inlet, outer | −12.117 | 62.895 |
| Inlet, inner | −17.094 | 56.667 |

**CFD domain:** axisymmetric (x = axis, y = radius). Outlet at x = 1,500 mm, far field at r = 600 mm, left boundary at x = −150 mm, engine body radius 70 mm, cowl top at (−15, 70).

**Boundary names:** axis, outlet, farfield\_top, farfield\_left, wall\_body, wall\_cowl, wall\_slot\_outer, inlet, wall\_slot\_inner, wall\_plug, wall\_base.

**Inlet area (axial projection):** A\_x,in = π(62.895² − 56.667²) mm² = 2.3396 × 10⁻³ m².

## Standard CFD setup

ANSYS 2021 R2: Workbench → SpaceClaim (2D) → Meshing → Fluent. The Attempt 10 settings are the standard for every run.

**Mesh:** quadrilateral dominant (quad/tri), 142,817 elements, max skewness 0.957, min orthogonal quality 0.059.

- Edge sizing 0.1 mm on slot and inlet edges, 0.2 mm on the plug.
- Spheres of influence: lip (0, 51.2) R 15 mm at 0.1 mm; near jet (100, 30) R 120 mm at 0.8 mm; far jet (400, 0) R 450 mm at 3 mm.
- Inflation on 7 edges (not wall\_cowl): first layer 0.002 mm, 20 layers, growth 1.2.
- Mesh defeaturing off; curvature min size 0.05 mm.

**Gas (ideal):** M = 20.85 g/mol, c\_p = 2,060.5 J/kg·K (γ = 1.24), viscosity 8 × 10⁻⁵ Pa·s, conductivity 0.25 W/m·K.

**Solver:** pressure-based **coupled**, pseudo transient, second order for pressure, density, momentum, energy, k and ω. Turbulence k-ω SST. Minimum static temperature 100 K.

**Boundaries:**

| Boundary | Type | Settings |
| --- | --- | --- |
| inlet | pressure-inlet | Total pressure 20 bar, total temperature 3,241.5 K |
| outlet | pressure-outlet | Gauge pressure = ambient, backflow 300 K, 1% / 1, Prevent Reverse Flow on |
| farfield (top + left) | pressure-far-field | Gauge pressure = ambient, Mach 0.05, direction X = 1, 300 K |
| interior-fff\_surface | interior | Must be interior, never wall |

**Operating pressure:** 0 Pa. **Reference Values → Pressure:** always equal to ambient (leave “Compute from” blank).

**Reports:** fx\_walls (X force on all 6 walls, use the **Total** column), mdot\_in, mdot\_net.

**Thrust formula:**

```latex
T = \dot m\,u_{x,in} + (p_{in} - p_a)\,A_{x,in} - F_{x,walls}
```

Inlet static pressure is area-weighted; inlet axial velocity is mass-weighted.

## CFD results

The engine produces 1,995 N at sea level (Attempt 10, the valid solution). The off-design points (13B–13D, 14a) are provisional: the far-field pressure in the stepped runs may not have relaxed to the set ambient, which would inflate their thrust.

| Ambient (Pa) | Pressure ratio | Approached from | fx\_walls Total (N) | Thrust (N) | C\_F | Ideal C\_F (γ 1.24) | η\_Cf | Isp (s) | Attempt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 101,325 | 19.74 | initialisation | 2,510.40 | 1,995.1 | 1.332 | 1.3968 | 0.954 | 237.5 | 10 |
| 101,325 | 19.74 | above (150 → 120 → 101 kPa) | 2,449.82 | 2,055.7 | 1.373 | 1.3968 | 0.983 | 244.7 | 14b |
| 120,000 | 16.7 | below | about 2,480 (from plot) | about 1,980 | – | 1.3667 | – | – | 13A |
| 120,000 | 16.7 | above (150 kPa) | 2,450.71 | 2,011.1 | 1.343 | 1.3667 | 0.983 | 239.4 | 14a |
| 150,000 | 13.33 | below | 2,427.83 | 1,963.8 | 1.311 | 1.3242 | 0.990 | 233.7 | 13B |
| 175,000 | 11.43 | below | 2,422.37 | 1,910.7 | 1.276 | 1.2932 | 0.987 | 227.4 | 13C |
| 200,000 | 10.0 | below | 2,447.24 | 1,827.4 | 1.220 | 1.2648 | 0.965 | 217.5 | 13D |

**Common to all cases:** mass flow 0.85668 kg/s (choked, C\_d 0.991 vs ideal 0.8642 kg/s); inlet static pressure 1,972,221.5 Pa; inlet axial velocity 149.798 m/s; mass imbalance 0.004%.

**Wall forces, Total column (N):**

| Wall | Sea level (10) | Sea level from above (14b) | 120 kPa from above (14a) | 150 kPa | 175 kPa | 200 kPa |
| --- | --- | --- | --- | --- | --- | --- |
| wall\_slot\_outer | +6,477.4 | +6,477.4 | +6,399.1 | +6,273.4 | +6,168.7 | +6,064.0 |
| wall\_slot\_inner | −3,543.8 | −3,543.8 | −3,487.4 | −3,396.7 | −3,321.2 | −3,245.6 |
| wall\_plug | −379.9 | −405.5 | −421.4 | −431.3 | −406.7 | −362.6 |
| wall\_base | −48.3 | −47.0 | +1.6 | +27.3 | +24.8 | +14.0 |
| wall\_cowl | +4.9 | −31.3 | −41.2 | −44.8 | −43.3 | −22.6 |
| wall\_body | +0.1 | +0.03 | +0.02 | +0.03 | +0.05 | +0.09 |

**Second sea-level solution (Attempt 14) is a far-field artifact, not a second flow state.** Approaching sea level from 150 kPa gave 2,055.7 N instead of 1,995.1 N. A far-field pressure check settled the cause:

| Surface (area-weighted static pressure) | Attempt 10 | 14b |
| --- | --- | --- |
| farfield | 101,233 Pa | **105,044 Pa** |
| outlet | 101,325 Pa | 101,325 Pa |
| wall\_cowl | 100,636 Pa | 105,695 Pa |

In 14b the whole outer region still sits about 4 kPa above the set ambient, left over from the higher-pressure starting point; the pressure-far-field boundary lets it drift and it relaxes very slowly. The engine was effectively running in 105 kPa air, which pushes on the cowl (36 N) and recompresses the plug harder (26 N). fx\_walls looked flat, so a flat force is not enough to call a run converged. Attempt 10’s far field is within 0.1% of ambient, so 1,995.1 N and η\_Cf 0.954 stand.

**Wall pressure comparison (wallp\_state1.xy, wallp\_state2.xy).** Integrating the wall pressures reproduces the force table exactly: cowl −36.2 N, plug −25.5 N. On the plug, both runs are identical up to x = 13 mm and follow the design pressure closely to about 18 mm; the gas then overexpands to about 90 kPa, and compression waves from the jet edge push it back up to 150–220 kPa. This rebound is altitude compensation, visible in a single line plot.

**Plug and base.** Plug thrust peaks around 150 kPa and falls off by 200 kPa, where ambient (2.0 bar) nears the cell exit pressure (2.31 bar). The base gives thrust at sea level and a small drag above about 1.3 bar. A real-gas estimate of sea-level thrust is about 2,008 N.

**Against a bell (ideal 1D, attached flow):** a bell with the same area ratio of 11 gives about 1,756 N at sea level (−12%) and about 944 N at 2 bar, where in reality its flow would separate.

## Attempt log

Thirteen attempts so far; Attempt 10 is the reference solution. Newest first.

| # | Date | Case | What changed | Result | Lesson |
| --- | --- | --- | --- | --- | --- |
| 14b | 17 Dec | Sea level, from above | Stepped 120 → 101.325 kPa from 14a; time scale factor 0.25, about 1,000 iterations | Converged. fx\_walls 2,449.8 N, thrust 2,055.7 N, η\_Cf 0.983 (Attempt 10: 1,995.1 N) | Two stable states at sea level; difference on plug and cowl only |
| 14a | 17 Dec | 120 kPa, from above | Loaded 13B checkpoint; stepped 150 → 120 kPa; about 1,000 iterations | Converged. fx\_walls 2,450.7 N, thrust 2,011.1 N, η\_Cf 0.983 | 13A checkpoint had not been exported; always export each step |
| 13D | 17 Dec | 200 kPa (pressure ratio 10) | Pressure stepped from 175 kPa; 1,000 iterations at time scale factor 0.25, then 500 at 1 | Converged. fx\_walls 2,447.2 N, thrust 1,827.4 N, η\_Cf 0.965 | Plug thrust falls once ambient nears the cell exit pressure |
| 13C | 17 Dec | 175 kPa | Pressure stepped from 150 kPa; 1,000 iterations at time scale factor 0.25 | Converged within 1,000 iterations. fx\_walls 2,422.4 N, thrust 1,910.7 N, η\_Cf 0.987 | Steps from a converged checkpoint go smoothly |
| 13B | 17 Dec | 150 kPa | Pressure stepped from 120 kPa; 400 + 600 iterations at time scale factor 0.25, then 600 at 0.1 | Converged. fx\_walls 2,427.8 N, thrust 1,963.8 N, η\_Cf 0.990 | Each step dips then recovers; run until flat for 200 iterations. Use the Total column |
| 13A | 17 Dec | 120 kPa | Pressure stepped from sea level; 400 iterations at 0.25 | Stable, fx\_walls about 2,480 N, thrust about 1,980 N | Steps of about 25 kPa work |
| 13 (step 0) | 17 Dec | Sea level | Imported Attempt 10 case, then data; 50 iterations, no changes | Stable at 0.8567 kg/s and 2,510.4 N | Always import case and data together |
| 12 | 17 Dec | 150 kPa | Attempt 10 data only, into a Workbench case reverted to its last save | Diverged about 100 iterations in; reversed flow on 100% of inlet | Data imported into a mismatched case blows up |
| 11 | 16 Dec | 200 kPa | Ambient jumped from 101 to 200 kPa in one step | Diverged about 150 iterations in; mdot\_in −1 × 10⁵ kg/s | Never jump the ambient pressure; step it |
| 10 | 16 Dec | Sea level | Pressure-based coupled, pseudo transient, second order; outlet pressure-outlet | **Converged** by about 9,500 iterations. Thrust 1,995.1 N | Reference solution and standard setup |
| 09 | 15 Dec | Sea level | Outlet changed to pressure-far-field; 3,000 iterations | Not converged; fx drifted, thrust about 1,875 N | Pressure-far-field is wrong at the jet outlet; reverted |
| 08 | 15 Dec | Sea level | Recreated 03–07 in one go; report averaging; autosave every 500 | Averaged thrust about 2,005 N; 91% reversed flow at outlet | Back up every run to C:\\CFD\_Results |
| 07 | 10 Dec | Sea level | Farfield changed to pressure-far-field, Mach 0.05 co-flow | Thrust about 1,959 N, mdot\_net oscillating | Not saved; lost |
| 06 | 10 Dec | Sea level | Second-order upwind, Courant 0.5, 3,000 iterations | Thrust about 2,007 N (instantaneous) | First thrust calculation |
| 05 | 10 Dec | Sea level | Courant 1.0 | Plots jumped | Courant 1.0 too aggressive |
| 04 | 10 Dec | Sea level | Courant 0.5, 1,000 iterations | Stable, developing | – |
| 03 | 10 Dec | Sea level | Min temperature 100 K, Courant 0.2, FMG initialisation | First physical flow, Mach 2.5 on the plug | FMG initialisation needed |
| 02 | 10 Dec | Sea level | Interior fixed; standard initialisation | Mach 167 at inlet, mass flow doubled | Violent start-up |
| 01 | 9 Dec | Sea level | Density-based, hybrid initialisation | No flow | interior-fff\_surface was typed as wall |

## ANSYS rules

Each rule below cost at least one failed attempt.

1. **Back up every finished run** with File → Export → Case & Data to C:\\CFD\_Results. Workbench saving alone is not reliable.
2. **Restart by importing the case first, then the data,** both from C:\\CFD\_Results. Data alone into a Workbench case can mismatch and blow up.
3. **Never jump the ambient pressure.** Step it about 25 kPa at a time, time scale factor 0.25, and export a checkpoint after each step.
4. **Watch the first 20 iterations** after any change. “Reversed flow on pressure-inlet” or “temperature limited” means cancel at once.
5. **A step is done** when the red (instantaneous) fx\_walls line changes less than 5 N over 200 iterations.
6. **Reference pressure = ambient**, always, in Reference Values.
7. **Use the Total column** of the force report, not Pressure.
8. **Harmless messages:** “Invalid data at line” from report files; “Artificial walls on a few faces of pressure-outlet” from Prevent Reverse Flow.
9. **Workbench prompts:** “settings changed” → current and future calculations; “upstream data changed / refresh” → No; “return to last saved state” → Yes; “changes will not be saved” → Yes, and rely on exports.
10. **In Workbench-hosted Fluent,** Read and Write are called Import and Export.
11. **The averaged (black) plot lines lag;** judge convergence by the red lines.
12. **Opening .out files:** right-click → Open with → Notepad → Ctrl+End. Or skip them and use Results → Reports → Forces → Print.

13) **A flat fx\_walls line is not proof of convergence.** Also check that the far-field area-weighted static pressure matches the set ambient (within about 0.5%), especially after changing the ambient pressure.
14) **Fluent “sopenoutputfile” error on import:** after importing cases from C:\\CFD\_Results, Fluent cannot save the current case’s settings file. Close Fluent (no save), reopen from Workbench, then import.

## Files and locations

The CFD backups in C:\\CFD\_Results are the files to restart from.

| File or folder | What it is |
| --- | --- |
| C:\\CFD\_Results\\aerospike\_NPR19p74\_attempt10.cas.h5 / .dat.h5 | Sea-level solution, state 1 (1,995 N) |
| C:\\CFD\_Results\\aerospike\_SL\_from150k\_attempt14b.cas.h5 / .dat.h5 | Sea-level solution, state 2 (2,056 N) |
| C:\\CFD\_Results\\aerospike\_p120k\_attempt14a.cas.h5 / .dat.h5 | 120 kPa, approached from above |
| C:\\CFD\_Results\\aerospike\_p150k\_attempt13B.cas.h5 / .dat.h5 | 150 kPa |
| C:\\CFD\_Results\\aerospike\_p175k\_attempt13C.cas.h5 / .dat.h5 | 175 kPa |
| C:\\CFD\_Results\\aerospike\_NPR10\_attempt13.cas.h5 / .dat.h5 | 200 kPa (pressure ratio 10) |
| C:\\CFD\_Results\\aerospike\_NPR19p74\_attempt08 and attempt09 | Older runs, keep for history |
| C:\\Users\\Acer\\Desktop\\Ryland Engine\\CFD\\Aerospike\_files\\dp0\\FFF\\Fluent\\ | Workbench Fluent folder; report .out files are written here |
| ANSYS.pdf | Chathumal’s own attempt notes (Attempts 01–07) |
| Aerospike plug contour.png, truncated.csv, full.csv | Plug contour from Claude (x, r, Mach, flow angle, p/pc) |
| Aerospike 2D CFD domain.dxf / .png | 2D domain for SpaceClaim |

No checkpoint exists for step 13A (120 kPa from below); it was not exported.

## Open items and next steps

The next step is a choice: finish the pressure sweep (steps C and D), or stop the CFD here and move on to hardware design.

**CFD (optional)**

- [x] Step C: 175 kPa, time scale factor 0.25, about 1,000 iterations, export 13C
- [x] Step D: 200 kPa (pressure ratio 10), 1,000 iterations, then 500 at time scale factor 1, export as aerospike\_NPR10\_attempt13
- [x] Check 1: approach sea level from above (Attempt 14)
- [x] Far-field pressure check on Attempt 10 and 14b: 14b far field 105 kPa, artifact
- [ ] Far-field pressure check on 13B, 13C, 13D: compare with 150, 175, 200 kPa
- [ ] Add a far-field area-average pressure report as a convergence monitor; rerun any point whose far field is off by more than 0.5%
- [ ] Mesh independence study: sea level on a coarser and a finer mesh
- [ ] Bell nozzle comparison (area ratios 3.58 and 11)
- [ ] Further points: pressure ratios 5, 3, 50, 100
- [ ] Frozen-like case with γ = 1.27
- [ ] 3D sector model (1/16) for slot-wall losses

**Hardware design**

- [ ] Injector: needs Watney’s injector pressure drop, element type and impingement details, discharge coefficient, igniter type
- [ ] Manifolds
- [ ] Round-to-slot convergent; recheck L\*
- [ ] Thermal analysis (Bartz)
- [ ] Structures and materials
- [ ] Split lines and seals
- [ ] Instrumentation
- [ ] Test stand interface
- [ ] Feed system check at 0.9145 kg/s
- [ ] Cold-flow rig (half scale, blowdown): deferred

**Manufacturing constraint:** no metal 3D printing in Sri Lanka; the university’s 5-axis CNC machine is available.
