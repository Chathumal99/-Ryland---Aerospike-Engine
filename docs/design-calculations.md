# Aerospike engine – design calculations

Dec 17, 2026 · @Chathumal

## How to read this document

Every number carries a label that says where it came from, and the calculations run in the order they were done: each step uses only values from the steps before it.

| Label | Meaning | Can it change? |
| --- | --- | --- |
| **\[DECISION\]** | Chosen by us as a design requirement | Only if we change the requirement |
| **\[WATNEY\]** | Carried over from the Watney engine | If Watney’s value is updated |
| **\[CEA\]** | Output of NASA CEA (CEARUN) | Only if inputs change |
| **\[ASSUMED\]** | Engineering assumption, not yet measured | Yes, after testing |
| **\[CALC\]** | Calculated here from the values above it | Follows its inputs |
| **\[CFD\]** | Result of the ANSYS Fluent simulation | If the model changes |
| **\[CONST\]** | Physical constant | No |

**Status:** every value marked **final** is the current design value. Values that were used earlier and later replaced are listed in Superseded values, so you can see what changed and why.

## Final numbers at a glance

These are the current design values; every one is derived step by step in the sections below.

| Group | Quantity | Final value | Label | Step |
| --- | --- | --- | --- | --- |
| Requirement | Thrust, sea level | 2,000 N | \[DECISION\] | 0 |
| Requirement | Chamber pressure P\_c | 20 bar | \[DECISION\] | 0 |
| Requirement | Mixture ratio O/F | 2.0 | \[WATNEY\] | 0 |
| Requirement | Cells | 8 × 250 N, slot type | \[DECISION\] | 0 |
| Requirement | Plug design pressure ratio | 100 | \[DECISION\] | 0 |
| Performance | Actual c\* | 1,637.5 m/s | \[CALC\] | 2 |
| Performance | Design thrust coefficient C\_F | 1.3356 | \[CALC\] | 2 |
| Performance | Total throat area A\_t | 748.7 mm² | \[CALC\] | 2 |
| Performance | Total mass flow | 0.9145 kg/s | \[CALC\] | 2 |
| Performance | LOX / fuel flow | 0.6096 / 0.3048 kg/s | \[CALC\] | 2 |
| Performance | Isp, sea level | 223.0 s | \[CALC\] | 2 |
| Cell chamber | Throat area per cell | 93.59 mm² (round equivalent 10.92 mm) | \[CALC\] | 3 |
| Cell chamber | Mass flow per cell | 114.3 g/s | \[CALC\] | 3 |
| Cell chamber | Chamber volume per cell | 112.3 cm³ | \[CALC\] | 3 |
| Cell chamber | Chamber diameter | 30.88 mm | \[CALC\] | 3 |
| Cell chamber | Convergent length (30°) | 17.3 mm | \[CALC\] | 3 |
| Cell chamber | Cylinder length | 141.5 mm | \[CALC\] | 3 |
| Cell nozzle | Exit Mach | 2.080 | \[CALC\] | 4 |
| Cell nozzle | Exit pressure | 2.31 bar | \[CALC\] | 4 |
| Cell nozzle | Tilt towards the axis | 38.6° | \[CALC\] | 4 |
| Plug | Overall area ratio | 11.0 | \[CEA\] / \[DECISION\] | 5 |
| Plug | Exit area | 8,236 mm² | \[CALC\] | 5 |
| Plug | Lip radius / ring diameter | 51.20 mm / 102.4 mm | \[CALC\] | 5 |
| Plug | Truncated length from lip / base diameter | 45.3 mm / 44.6 mm | \[CALC\] | 5 |
| Slot | Width × throat gap × exit gap | 34.33 × 2.73 × 5.45 mm | \[CALC\] | 6 |
| Validation | CFD thrust, sea level | 1,995.1 N | \[CFD\] | 8 |
| Validation | CFD thrust efficiency η\_Cf | 0.954 | \[CFD\] | 8 |

## Step 0: decisions and inputs

Everything else is calculated from these choices and constants.

| Input | Value | Label | Reason |
| --- | --- | --- | --- |
| Configuration | Truncated annular aerospike, 8 clustered slot cells | \[DECISION\] | Machinable on a 5-axis CNC; no metal 3D printing available in Sri Lanka |
| Thrust F | 2,000 N at sea level (8 × 250 N) | \[DECISION\] | Big enough to be meaningful, small enough for a student test stand |
| Chamber pressure P\_c | 20 bar | \[DECISION\] | Same class as Watney; manageable feed pressures |
| Propellants | LOX (90.17 K) / RP-1 (298.15 K) | \[WATNEY\] | Same propellants and team experience as Watney |
| Mixture ratio O/F | 2.0 | \[WATNEY\] | Watney’s operating point |
| c\* efficiency η\_c\* | 0.92 | \[WATNEY\] | Typical for a first injector of this size |
| C\_F efficiency η\_Cf | 0.95 | \[ASSUMED\] | Typical nozzle losses; checked later by CFD |
| Plug design pressure ratio | 100 (exit pressure 0.2 bar) | \[DECISION\] | Gives a high-altitude expansion, so the aerospike’s compensation actually matters |
| Cell area ratio | 2.0 | \[DECISION\] | Short internal expansion; the plug does the rest |
| L\* | 1.2 m | \[WATNEY\] | Kerolox combustion residence length used on Watney |
| Contraction ratio | 8 | \[DECISION\] | Low chamber velocity for good mixing |
| Convergent half-angle | 30° | \[DECISION\] | Standard |
| Plug truncation | about 25% of full length | \[DECISION\] | Large length saving for about 1% ideal loss |
| Dividing wall between slots | 2 mm | \[DECISION\] | Minimum practical machined wall |
| Standard gravity g₀ | 9.80665 m/s² | \[CONST\] | – |
| Universal gas constant | 8,314.46 J/kmol·K | \[CONST\] | – |

## Step 1: CEA results used

NASA CEA (CEARUN) was run for LOX/RP-1 at 20 bar and O/F 2.0, for pressure ratios 19.74 (sea level), 50 and 100, with both equilibrium and frozen-at-throat (NFZ = 2) expansion.

| Quantity | Value | Label | Used in |
| --- | --- | --- | --- |
| Ideal c\* | 1,779.9 m/s | \[CEA\] | Step 2 |
| Chamber temperature T\_c | 3,242 K | \[WATNEY\] / \[CEA\] | Cross-checks, CFD inlet (3,241.5 K) |
| γ in the chamber | 1.162 | \[WATNEY\] / \[CEA\] | Cross-checks |
| Molar mass | 20.655 g/mol | \[CEA\] | CFD gas (20.85 g/mol) |
| Throat pressure / temperature | 11.407 bar / 3,021.57 K | \[CEA\] | Reference |
| Throat viscosity / Prandtl number / c\_p | 0.9353 mP / 0.3997 / 3.6519 kJ/kg·K | \[CEA\] | Reference for CFD gas |

**Expansion results:**

| Pressure ratio | Area ratio, equilibrium | C\_F, equilibrium | γ, equilibrium | Area ratio, frozen | C\_F, frozen |
| --- | --- | --- | --- | --- | --- |
| 19.74 (sea level) | 3.5841 | **1.4059** | 1.226 | 3.3908 | 1.3852 |
| 50 | 6.8983 | 1.5531 | 1.236 | 6.4551 | 1.5237 |
| 100 (plug design) | **11.438** | 1.6402 | 1.238 | **10.585** | 1.6048 |

The bold values are the ones carried forward: C\_F = 1.4059 for sizing at sea level, and the area ratio band 10.585–11.438 at pressure ratio 100, from which 11.0 was chosen in Step 5. Real combustion products sit between the frozen and equilibrium limits.

## Step 2: efficiencies, throat area, mass flow, Isp

The whole engine is sized here: real c\* and C\_F give the throat area that makes 2,000 N at 20 bar, and the throat area gives the mass flow.

**2.1 Actual characteristic velocity** \[CALC\]

```latex
c^* = \eta_{c^*} \times c^*_{ideal} = 0.92 \times 1779.9 = 1637.5\ \text{m/s}
```

**2.2 Design thrust coefficient** \[CALC\]

```latex
C_F = \eta_{C_F} \times C_{F,ideal} = 0.95 \times 1.4059 = 1.3356
```

**2.3 Total throat area** \[CALC\], from F = C\_F × P\_c × A\_t:

```latex
A_t = \frac{F}{C_F P_c} = \frac{2000}{1.3356 \times 20\times10^5} = 7.487\times10^{-4}\ \text{m}^2 = 748.7\ \text{mm}^2
```

**2.4 Total mass flow** \[CALC\], from the definition of c\*:

```latex
\dot m = \frac{P_c A_t}{c^*} = \frac{20\times10^5 \times 7.487\times10^{-4}}{1637.5} = 0.9145\ \text{kg/s}
```

**2.5 Propellant split** \[CALC\], with O/F = 2.0:

```latex
\dot m_{LOX} = \dot m \frac{O/F}{1 + O/F} = 0.9145 \times \frac{2}{3} = 0.6096\ \text{kg/s} \qquad \dot m_{fuel} = \frac{0.9145}{3} = 0.3048\ \text{kg/s}
```

**2.6 Specific impulse at sea level** \[CALC\]

```latex
I_{sp} = \frac{F}{\dot m\, g_0} = \frac{2000}{0.9145 \times 9.80665} = 223.0\ \text{s}
```

The same result follows from Isp = c\* × C\_F / g₀ = 1637.5 × 1.3356 / 9.80665 = 223.0 s.

**2.7 Propellant for a 5 s burn** \[CALC\]: 0.9145 × 5 = 4.57 kg (3.05 kg LOX, 1.52 kg RP-1).

## Step 3: per-cell chamber sizing

Each of the 8 cells is a small round combustion chamber, sized from its share of the throat area and Watney’s L\*; the chambers sit parallel to the engine axis.

**3.1 Throat area and flow per cell** \[CALC\]

```latex
A_{t,cell} = \frac{748.7}{8} = 93.59\ \text{mm}^2 \qquad \dot m_{cell} = \frac{0.9145}{8} = 114.3\ \text{g/s}\ (76.2\ \text{LOX},\ 38.1\ \text{fuel})
```

**3.2 Round-equivalent throat diameter** \[CALC\]

```latex
d_t = \sqrt{\frac{4 A_{t,cell}}{\pi}} = \sqrt{\frac{4 \times 93.59}{\pi}} = 10.92\ \text{mm}
```

**3.3 Chamber volume** \[CALC\], from L\* = V\_c / A\_t:

```latex
V_c = L^* \times A_{t,cell} = 1.2\ \text{m} \times 93.59\ \text{mm}^2 = 112.3\ \text{cm}^3
```

**3.4 Chamber diameter** \[CALC\], from contraction ratio 8:

```latex
A_c = 8 \times 93.59 = 748.7\ \text{mm}^2 \qquad D_c = \sqrt{\frac{4 \times 748.7}{\pi}} = 30.88\ \text{mm}
```

**3.5 Convergent length** \[CALC\], 30° half-angle:

```latex
L_{conv} = \frac{D_c - d_t}{2 \tan 30^\circ} = \frac{30.88 - 10.92}{2 \times 0.5774} = 17.3\ \text{mm}
```

**3.6 Convergent volume** \[CALC\], as a cone frustum with R\_c = 15.44 mm and R\_t = 5.46 mm:

```latex
V_{conv} = \frac{\pi L_{conv}}{3}\left(R_c^2 + R_c R_t + R_t^2\right) = \frac{\pi \times 17.3}{3}(238.4 + 84.3 + 29.8) = 6.38\ \text{cm}^3
```

**3.7 Cylinder length** \[CALC\]: the rest of the volume sits in the cylinder.

```latex
L_{cyl} = \frac{V_c - V_{conv}}{A_c} = \frac{112.3 - 6.38\ \text{cm}^3}{748.7\ \text{mm}^2} = 141.5\ \text{mm}
```

In hardware the round convergent blends into a slot throat (Step 6) instead of a round one; that round-to-slot transition also turns the flow 38.6° inward. Its exact shape, and an L\* recheck including it, are still open.

## Step 4: cell nozzle, exit pressure and tilt

Each cell expands the gas to Mach 2.08 internally; the cells are then tilted 38.6° inward so the plug’s expansion turns the flow back to axial.

**4.1 Effective γ for the expansion** \[CALC\]. One value of γ is needed for the 1D relations below. It is chosen so that ideal isentropic flow reproduces the chosen area ratio of 11.0 at pressure ratio 100 (Step 5), which places it between CEA’s frozen and equilibrium results: **γ\_eff = 1.2356**.

**4.2 Cell exit Mach number** \[CALC\], from the area–Mach relation with cell area ratio 2.0:

```latex
\frac{A}{A_t} = \frac{1}{M}\left[\frac{2}{\gamma + 1}\left(1 + \frac{\gamma - 1}{2}M^2\right)\right]^{\frac{\gamma+1}{2(\gamma-1)}} = 2.0 \;\Rightarrow\; M_c = 2.080
```

**4.3 Cell exit pressure** \[CALC\], isentropic:

```latex
\frac{p_c}{P_c} = \left(1 + \frac{\gamma - 1}{2}M_c^2\right)^{-\frac{\gamma}{\gamma-1}} = 0.1154 \;\Rightarrow\; p_c = 0.1154 \times 20 = 2.31\ \text{bar}
```

**4.4 Mach number at the plug design condition** \[CALC\]: at pressure ratio 100, the same isentropic relation gives M\_e = 3.455 (area ratio 11.0, as intended).

**4.5 Tilt angle** \[CALC\], from the Prandtl–Meyer function. A supersonic flow turning around a corner gains Mach number along ν(M):

```latex
\nu(M) = \sqrt{\frac{\gamma + 1}{\gamma - 1}}\arctan\sqrt{\frac{\gamma - 1}{\gamma + 1}(M^2 - 1)} - \arctan\sqrt{M^2 - 1}
```

```latex
\delta = \nu(M_e) - \nu(M_c) = 71.71^\circ - 33.08^\circ = 38.6^\circ
```

The flow must turn 38.6° while expanding from Mach 2.08 to 3.455, so the cells point 38.6° towards the axis and the flow ends parallel to it. Across the CEA γ range the tilt varies from 37.7° to 41.0°.

## Step 5: plug sizing, contour and truncation

The plug is sized for pressure ratio 100: its lip radius sets the exit area, Angelino’s method sets its shape, and it is cut at about 25% of its full length.

**5.1 Overall area ratio** \[CEA\] / \[DECISION\]: CEA gives 10.585 (frozen) to 11.438 (equilibrium) at pressure ratio 100; **11.0** is taken between them.

**5.2 Exit area** \[CALC\]

```latex
A_e = \varepsilon \times A_t = 11.0 \times 748.7 = 8236\ \text{mm}^2
```

**5.3 Lip radius** \[CALC\]. For an annular aerospike the exit area is the full circle inside the lip, because the ideal plug runs to the axis:

```latex
R_e = \sqrt{\frac{A_e}{\pi}} = \sqrt{\frac{8236}{\pi}} = 51.20\ \text{mm} \qquad \text{ring diameter} = 102.4\ \text{mm}
```

**5.4 Plug contour** \[CALC\], Angelino’s approximate method of characteristics. For each Mach number M from M\_c = 2.080 to M\_e = 3.455, a Mach wave leaves the lip, and the plug surface point on that wave is placed so the flow area between lip and plug equals the isentropic area for M:

```latex
\theta = \nu(M_e) - \nu(M), \quad \mu = \arcsin\frac{1}{M}, \quad \alpha = \theta + \mu
```

```latex
l = \frac{R_e}{\sin\alpha}\left[1 - \sqrt{1 - \frac{\varepsilon(M)}{\varepsilon_e} M \sin\alpha}\right], \qquad x = l\cos\alpha, \qquad r = R_e - l\sin\alpha
```

Here θ is the local flow angle, μ the Mach angle, l the distance from the lip along the Mach wave, and x, r the plug coordinates measured from the lip. 401 points were computed. The contour starts at x = 4.12 mm, r = 41.31 mm (Mach 2.080), and the full plug would end in a point on the axis at x = 169.3 mm, 165.2 mm further on.

**5.5 Truncation** \[DECISION\] / \[CALC\]: the plug is cut at x = 45.3 mm from the lip, 41.2 mm of contour, about 25% of the full length.

| Truncated plug | Value |
| --- | --- |
| End of plug from lip | 45.3 mm |
| Base radius / diameter | 22.32 mm / 44.6 mm |
| Ideal thrust lost (pressure force on the removed part, base at ambient) | 1.05% |
| Length saved | 75% |

Files: Aerospike plug contour full.csv and truncated.csv (x, r, Mach, flow angle, p/P\_c).

## Step 6: slot cell geometry

Each cell ends in a rectangular slot, not a round nozzle, because the plug needs a thin ring of gas at the lip.

**6.1 Why slots** \[CALC\]: a round cell with area ratio 2.0 would have an exit diameter of √2 × 10.92 = 15.4 mm, about three times the 5 mm gap the plug contour needs at the lip, and its inner edge would sit at 39.1 mm radius, inside the plug contour.

**6.2 Slot width** \[CALC\]: 8 slots plus 8 dividing walls of 2 mm fill the ring circumference.

```latex
8 \times (w + 2) = 290.6\ \text{mm} \;\Rightarrow\; w = 34.33\ \text{mm}, \qquad \text{coverage} = \frac{34.33}{36.33} = 94.5\%
```

The 290.6 mm circumference corresponds to a radius of 46.3 mm. This basis should be confirmed against the final cell layout when the cells are modelled in CAD.

**6.3 Throat gap** \[CALC\]

```latex
g_t = \frac{A_{t,cell}}{w} = \frac{93.59}{34.33} = 2.73\ \text{mm}
```

**6.4 Exit gap** \[CALC\], cell area ratio 2.0: g\_e = 2 × 2.73 = 5.45 mm.

**Check:** 8 × 34.33 × 2.73 = 749.8 mm², matching A\_t = 748.7 mm² to 0.15%.

**6.5 CFD equivalent slot** \[CALC\]. The 2D model replaces the 8 slots with one continuous annular slot of the same areas, placed at the lip:

| Feature | Hardware (8 slots) | CFD annular equivalent |
| --- | --- | --- |
| Throat gap | 2.73 mm | 2.279 mm (full ring at r = 52.3 mm) |
| Exit gap | 5.45 mm | 4.83 mm |
| Divergent length | – | 4.77 mm (15° half-angle) |
| Inlet | Round chamber | Gap 7.97 mm, 12 mm upstream of the throat (4 × A\_t) |

The CFD gaps are smaller because they run around the full circle at a larger radius, with no dividing walls; the areas are the same.

## Step 7: bell comparison

A bell nozzle with the same area ratio of 11 would lose about 16% of its thrust at sea level, and its flow would separate from the wall.

**7.1 Bell thrust coefficient at sea level** \[CALC\]. A fixed bell’s exit pressure is set by its area ratio, so the thrust carries a pressure penalty when ambient pressure is higher:

```latex
C_{F,bell} = C_{F,design} - \left(\frac{p_a - p_e}{P_c}\right)\varepsilon
```

Using the CEA equilibrium values at pressure ratio 100 (C\_F = 1.6402, area ratio 11.438, p\_e = 0.2 bar):

```latex
C_{F,bell} = 1.6402 - \frac{1.01325 - 0.2}{20} \times 11.438 = 1.6402 - 0.4651 = 1.1751
```

Against the ideal adapted value at sea level, 1.4059:

```latex
\text{loss} = 1 - \frac{1.1751}{1.4059} = 16.4\%
```

With the CFD gas (γ = 1.24, area ratio 11.0) the same calculation gives 1,756 N against 2,092 N ideal, a 16.0% loss.

**7.2 Separation check** \[CALC\], Summerfield criterion (flow separates when p\_e < 0.4 p\_a): 0.2 bar < 0.4 × 1.013 = 0.405 bar, so the bell’s flow would separate inside the nozzle at sea level, with side loads.

**7.3 The aerospike instead:** the CFD gives 1,995 N at sea level, 95.4% of ideal (Step 8), with the same expansion built in for altitude.

## Step 8: values from ANSYS CFD

The 2D axisymmetric Fluent model (Attempt 10) confirms the sea-level design: 1,995.1 N against 2,000 N.

**8.1 CFD gas** \[CALC\] from CEA: M = 20.85 g/mol, c\_p = 2,060.5 J/kg·K. Its γ follows from R = 8,314.46 / 20.85 = 398.8 J/kg·K:

```latex
\gamma = \frac{c_p}{c_p - R} = \frac{2060.5}{2060.5 - 398.8} = 1.240
```

**8.2 Values read from Fluent** \[CFD\]:

| Quantity | Value |
| --- | --- |
| Mass flow at the inlet | 0.85668 kg/s |
| Inlet static pressure (area-weighted) | 1,972,221.5 Pa |
| Inlet axial velocity (mass-weighted) | 149.798 m/s |
| Axial wall force F\_x,walls (Total column) | 2,510.40 N |
| Far-field pressure | 101,233 Pa (set 101,325 Pa) |

**8.3 Thrust** \[CALC\] from the CFD values, with A\_x,in = π(62.895² − 56.667²) mm² = 2.3396 × 10⁻³ m²:

```latex
T = \dot m u_x + (p_{in} - p_a)A_{x,in} - F_{x,walls}
```

```latex
T = 0.85668 \times 149.80 + (1972221.5 - 101325) \times 0.0023396 - 2510.40 = 128.3 + 4377.2 - 2510.4 = 1995.1\ \text{N}
```

**8.4 Derived performance** \[CALC\]:

| Quantity | Calculation | Value |
| --- | --- | --- |
| C\_F | 1995.1 / (20×10⁵ × 748.7×10⁻⁶) | 1.332 |
| Ideal C\_F (γ = 1.24, pressure ratio 19.74) | Ideal formula | 1.3968 |
| η\_Cf | 1.332 / 1.3968 | **0.954** (design assumed 0.95) |
| Ideal mass flow (CFD gas) | Choked-flow formula | 0.8642 kg/s |
| Discharge coefficient | 0.85668 / 0.8642 | 0.991 |
| Isp | 1995.1 / (0.85668 × 9.80665) | 237.5 s |

The CFD mass flow (0.857 kg/s) is lower than the design mass flow (0.9145 kg/s) because the CFD uses ideal combustion (c\* about 1,750 m/s) rather than the design’s 0.92 c\* efficiency; that also explains its higher Isp.

**8.5 Wall force breakdown at sea level** \[CFD\], Total column (positive = pushes the engine downstream):

| Wall | Force |
| --- | --- |
| Slot outer | +6,477.4 N |
| Slot inner | −3,543.8 N |
| Plug | −379.9 N |
| Base | −48.3 N |
| Cowl | +4.9 N |
| Body | +0.1 N |
| **Total** | **+2,510.4 N** |

Plug and base together supply 428 N, 21% of the thrust.

**8.6 Off-design points** \[CFD\], provisional (far-field pressure not verified): 1,963.8 N at 150 kPa, 1,910.7 N at 175 kPa, 1,827.4 N at 200 kPa ambient.

## Cross-checks

Each check computes a value a second, independent way; all agree within 1%.

**Molar mass from c\*** \[CALC\]. With γ = 1.162 and T\_c = 3,242 K:

```latex
\Gamma = \sqrt{\gamma}\left(\frac{2}{\gamma + 1}\right)^{\frac{\gamma+1}{2(\gamma-1)}} \qquad R = \frac{(c^*_{ideal}\,\Gamma)^2}{T_c} = 401.6\ \text{J/kg\,K} \qquad M = \frac{8314.46}{401.6} = 20.70\ \text{g/mol}
```

CEA gives 20.655 g/mol: agreement within 0.2%.

| Check | First way | Second way | Agreement |
| --- | --- | --- | --- |
| Isp | F / (ṁ g₀) = 223.0 s | c\* C\_F / g₀ = 223.0 s | Exact |
| Slot throat area | 8 × 34.33 × 2.73 = 749.8 mm² | A\_t = 748.7 mm² | 0.15% |
| Plug design Mach | Area ratio 11.0 → M\_e = 3.455 | Pressure ratio 100 → M\_e = 3.455 | Exact (by choice of γ\_eff) |
| Sea-level thrust | Design: 2,000 N | CFD: 1,995.1 N | 0.25% |
| Thrust efficiency | Assumed η\_Cf = 0.95 | CFD: 0.954 | 0.4% |
| CFD force bookkeeping | Force report: plug and cowl differences | Integrated exported wall pressures | Within 0.1 N |

**Why the CFD thrust matches even though its combustion is ideal:** at fixed chamber pressure, thrust depends only on C\_F × P\_c × A\_t. The c\* efficiency changes the mass flow needed to hold 20 bar, not the thrust. So the CFD tests the nozzle (C\_F) part of the design, which is what it was meant to test.

## Superseded values

These numbers appeared earlier in the project and are no longer used; none of them should appear in the design.

| Old value | Replaced by | Why |
| --- | --- | --- |
| c\* = 1,700 m/s, γ = 1.22 (placeholders) | c\* = 1,637.5 m/s (Watney η × CEA), CEA γ values | First-pass guesses before the CEA data was available |
| Molar mass check 24.1 g/mol | 20.70 g/mol | Arithmetic error: divided by γ instead of using (c\* Γ)² / T\_c |
| Round cell nozzles | Slot cells (Step 6) | Round exits are three times too tall for the plug and would cut into it |
| CFD thrust 2,007 / 1,959 / 2,005 / 1,875 N (Attempts 06–09) | 1,995.1 N (Attempt 10) | Earlier runs were not converged or used a wrong outlet boundary |
| CFD sea-level thrust 2,055.7 N (Attempt 14) | 1,995.1 N (Attempt 10) | Far field had not relaxed to ambient (105 kPa instead of 101.3 kPa) |
| Off-design η\_Cf of 0.987–0.990 as final | Provisional | Same far-field check not yet done on those runs |

## Not yet calculated

The next calculation is the injector; the items after it depend on its results.

| Item | What it needs | Depends on |
| --- | --- | --- |
| Injector (next) | Element type, injector pressure drop, discharge coefficients, orifice sizes, impingement geometry; Watney’s injector data | Flow per cell: 76.2 g/s LOX, 38.1 g/s fuel |
| Igniter | Type and energy | Injector layout |
| Manifolds | LOX and fuel distribution to 8 cells | Injector pressure drop |
| Round-to-slot transition | Shape of the convergent from the 30.88 mm chamber to the 34.33 × 2.73 mm slot throat; L\* recheck including it | Steps 3 and 6 |
| Cell layout radius | Confirm the 46.3 mm basis of the slot width | CAD |
| Thermal | Heat flux at the slot throats and plug (Bartz), wall temperatures for a 5 s burn | Geometry and gas properties |
| Structures and materials | Wall thicknesses, material choice, bolt loads | Thermal results |
| Seals and split lines | How the engine comes apart for machining and assembly | CAD |
| Feed system | Tank pressures for 0.9145 kg/s plus injector and line losses | Injector pressure drop |
| Instrumentation and test stand | Pressure, temperature and thrust measurement points | Whole design |
