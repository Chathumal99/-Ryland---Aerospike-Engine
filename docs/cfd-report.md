# Aerospike engine – CFD report

Dec 17, 2026 · @Chathumal

## Summary

A 2D axisymmetric ANSYS Fluent model of the 2 kN kerolox truncated annular aerospike predicts **1,995 N at sea level against a 2,000 N design target**, at 95.4% of ideal thrust, with a choked throat passing 0.857 kg/s (discharge coefficient 0.991).

- **Design validated:** thrust within 0.25% of target; mass flow within 1% of ideal; Mach numbers along the plug match the design.
- **Altitude compensation shown directly:** the plug wall pressure follows the design curve, overexpands below ambient, then is pushed back up by compression waves from the jet’s free edge.
- **Plug and base carry 21% of the thrust** at sea level (428 N of 1,995 N).
- **Off-design sweep (pressure ratio 19.7 down to 10):** thrust falls from 1,995 to about 1,830 N, tracking ideal theory. These points are provisional: their far-field pressure was not checked for full relaxation.
- **Method learned the hard way:** 15 attempts, from a mesh with skewness 1.0 to a fully converged coupled solution, plus a far-field check that caught a false result.

## Objective

The CFD had to confirm, before any metal is cut, that the hand-designed engine delivers its design thrust and behaves like an aerospike.

1. **Does it make 2,000 N at sea level?** The design chain (CEA, c\* efficiency 0.92, assumed C\_F efficiency 0.95) predicts it; the CFD checks it independently.
2. **Does the throat choke at the design mass flow?** A choked throat fixes the mass flow regardless of what happens downstream.
3. **Does the plug contour do what it was designed to do?** The Angelino contour sets a pressure and Mach distribution along the plug; the CFD should reproduce it.
4. **Does the engine compensate for altitude?** Thrust should track the ideal adapted-nozzle curve as ambient pressure changes, which a fixed bell cannot do.

**Engine in one line:** 8 slot cells on a 102.4 mm ring, 20 bar chamber pressure, LOX/RP-1 at O/F 2.0, plug designed for pressure ratio 100 (area ratio 11.0), truncated at 25% length.

## Physics

An aerospike replaces the outer wall of a bell nozzle with the surrounding air, so the jet’s outer edge adjusts itself to ambient pressure.

**1. Choked throat.** Gas accelerates through the converging slot until it reaches Mach 1 at the throat. Beyond that point, pressure signals cannot travel upstream, so the mass flow depends only on chamber conditions and throat area:

```latex
\dot m = \frac{P_c A_t}{c^*}
```

This is why the CFD mass flow stayed at 0.857 kg/s at every ambient pressure.

**2. Supersonic expansion in the cell.** The short diverging part of each slot (area ratio 2.0) expands the gas to Mach 2.08 and 2.31 bar before it reaches the lip.

**3. Prandtl–Meyer expansion at the lip.** At the cowl lip the gas meets the outside air and turns sharply around the corner. A supersonic flow turns through a fan of expansion waves, gaining Mach number as it turns. The cells are tilted 38.6° so that this turning lines the jet up with the axis by the end of the plug.

**4. The plug as the inner wall, the air as the outer wall.** The plug is shaped so that, at the design pressure ratio of 100, every expansion wave from the lip lands on the plug and is cancelled. The outer edge of the jet is a free boundary held at ambient pressure. That free boundary is the whole trick.

**5. Altitude compensation.** Below the design altitude, ambient pressure is higher than the plug was designed for. The gas on the plug still overexpands below ambient, but the free jet edge is pushed inward by the higher outside pressure and sends compression waves back onto the plug, raising its pressure and recovering thrust. A bell’s rigid wall cannot do this. Its exit pressure is fixed by its area ratio, and the thrust error is:

```latex
F_{bell} = F_{design} - (p_a - p_e) A_e
```

For an area ratio of 11 at sea level that penalty is about 12%. Below about 0.4 p\_a (the Summerfield criterion) the bell’s flow also separates from the wall, which brings large side loads.

**6. Truncation and base flow.** Cutting the plug at 25% length leaves a flat base. Behind it, gas recirculates in a trapped bubble whose pressure acts on the base. If base pressure is above ambient it adds thrust; below ambient it is drag.

**7. Ideal benchmark.** Every CFD result is compared with an imaginary perfect nozzle that expands exactly to ambient pressure, with no friction or losses:

```latex
C_{F,ideal} = \sqrt{\frac{2\gamma^2}{\gamma - 1}\left(\frac{2}{\gamma + 1}\right)^{\frac{\gamma+1}{\gamma-1}}\left[1 - \left(\frac{p_a}{P_c}\right)^{\frac{\gamma-1}{\gamma}}\right]}
```

The ratio of CFD thrust to ideal thrust (C\_F,ideal × P\_c × A\_t) is the thrust efficiency η\_Cf, the score used throughout this report.

## Model and setup

The eight slot cells are modelled as one continuous annular slot of the same throat area, solved as a 2D axisymmetric problem in ANSYS 2021 R2 (SpaceClaim, Meshing, Fluent).

| Item | Choice | Why |
| --- | --- | --- |
| Geometry | Annular-equivalent slot: throat gap 2.279 mm, exit gap 4.83 mm, divergent 4.77 mm; Angelino plug truncated at 25% (base at x = 45.3 mm) | Same throat area and exit area as the 8 cells |
| Domain | 1.5 m long, 0.6 m radius, starting 150 mm upstream of the lip | Far enough that boundaries do not disturb the jet |
| Mesh | 142,817 cells, quad-dominant; 0.1 mm on slot edges, 0.2 mm on plug; spheres of influence at the lip, near jet and far jet | Resolve the throat, lip expansion fan and shock pattern |
| Boundary layer | 20 inflation layers, first layer 0.002 mm, growth 1.2 | y+ about 1 for wall friction |
| Mesh quality | Max skewness 0.957, min orthogonal quality 0.059 | Accepted after fixing a skewness-1.0 first mesh |
| Gas | Ideal gas, M = 20.85 g/mol, c\_p = 2,060.5 J/kg·K (γ = 1.24), μ = 8 × 10⁻⁵ Pa·s | Matches CEA combustion products near the throat |
| Turbulence | k-ω SST | Standard for nozzle flows with separation and shear layers |
| Solver | Pressure-based coupled, pseudo transient, second order throughout | Density-based solver would not converge the far field |
| Inlet | Pressure inlet: 20 bar total, 3,241.5 K | Chamber conditions |
| Outlet | Pressure outlet at ambient, reverse flow prevented | Lets the jet leave cleanly |
| Far field (top, left) | Pressure far field at ambient, Mach 0.05 co-flow, 300 K | Quiet surrounding air the jet can entrain |
| Operating / reference pressure | 0 Pa / ambient | Forces reported relative to ambient |

## Thrust from CFD

Thrust is the net axial force on all engine hardware, found from a momentum balance on a control volume that starts at the domain inlet inside the slot.

```latex
T = \dot m\,u_{x,in} + (p_{in} - p_a)\,A_{x,in} - F_{x,walls}
```

- **ṁ u\_x,in:** momentum the gas carries into the domain (mass-weighted axial velocity at the inlet).
- **(p\_in − p\_a) A\_x,in:** the chamber pressure acting on the part of the engine upstream of the inlet, which is not in the domain. A\_x,in = π(62.895² − 56.667²) mm² = 2.3396 × 10⁻³ m².
- **F\_x,walls:** the axial force the gas exerts on the six modelled walls (slot outer, slot inner, plug, base, cowl, body), relative to ambient pressure, pressure plus viscous. A positive value pushes the engine downstream and subtracts from thrust.

Forces are measured relative to ambient by setting the reference pressure equal to ambient, so surfaces outside the domain (such as the back of the engine) contribute nothing.

## Sea-level results

At sea level (101,325 Pa, pressure ratio 19.74) the converged solution (Attempt 10) gives **1,995.1 N**, 99.75% of the 2,000 N target.

| Quantity | CFD | Reference | Comment |
| --- | --- | --- | --- |
| Thrust | 1,995.1 N | 2,000 N design | −0.25% |
| Mass flow | 0.8567 kg/s | 0.8642 kg/s ideal (CFD gas) | Discharge coefficient 0.991 |
| Thrust coefficient C\_F | 1.332 | 1.3968 ideal | η\_Cf = 0.954; design assumed 0.95 |
| Specific impulse | 237.5 s | – | Ideal gas, perfect combustion |
| Inlet static pressure | 1,972,221.5 Pa | 20 bar total | Low-speed chamber-side flow |
| Mach along the plug | about 2.5 | 2.55 design | From the Mach contour |
| Base pressure | about 1.32 bar | 1.013 bar ambient | Base adds thrust at sea level |
| Convergence | fx\_walls steady to ±0.01 N, mass imbalance 0.004% | – | About 9,500 iterations |

**Figure 1. The jet at sea level.** Static pressure (top) and axial velocity (bottom) around the lip and plug. The jet leaves the slot at the lip, hugs the plug at up to about 2,500 m/s, and leaves a recirculating bubble behind the flat base (blue in the velocity plot: gas flowing backwards towards the base). Downstream, the alternating red and white islands in the pressure plot are shock cells, the “diamonds” seen in rocket exhaust.

![Static pressure around the lip and plug at sea level, Attempt 10](images/fig1a-static-pressure-sea-level.png)

![Axial velocity around the lip and plug at sea level, Attempt 10](images/fig1b-axial-velocity-sea-level.png)

**Figure 2. Where the thrust comes from.** Most of the force acts inside the slot: chamber pressure pushes forward on the inner slot wall and backward on the outer one, and their difference, plus the inlet terms, gives about 1,570 N. The plug adds 380 N and the base 48 N, so the parts that make it an aerospike carry 21% of the thrust.

![Waterfall of sea-level thrust contributions](images/fig2-thrust-breakdown.png)

**Figure 3. The plug works as designed, and then some.** From the lip to about 18 mm the CFD plug pressure follows the design curve from the Angelino contour. The plug is designed for pressure ratio 100, so at sea level the gas keeps expanding until it reaches about 89 kPa, below ambient. The outer edge of the jet is free, so the surrounding air pushes it inward; compression waves travel back to the plug and raise its pressure to 150–200 kPa over the rear half. A fixed wall would have stayed near the design curve. This rebound is altitude compensation, measured directly.

![Plug wall pressure at sea level against the design pressure](images/fig3-plug-wall-pressure.png)

## Off-design sweep

Raising the ambient pressure from 1.0 to 2.0 bar (pressure ratio 19.7 down to 10) lowers thrust from 1,995 N to about 1,830 N, following the ideal curve; these three points are provisional.

| Ambient | Pressure ratio | CFD thrust | Ideal thrust | η\_Cf | Bell, area ratio 11, ideal |
| --- | --- | --- | --- | --- | --- |
| 101.3 kPa | 19.74 | 1,995.1 N (verified) | 2,091.8 N | 0.954 | 1,756 N, flow separated |
| 150 kPa | 13.33 | 1,963.8 N (provisional) | 1,983.3 N | 0.990 | 1,355 N, flow separated |
| 175 kPa | 11.43 | 1,910.7 N (provisional) | 1,936.7 N | 0.987 | 1,150 N, flow separated |
| 200 kPa | 10.0 | 1,827.4 N (provisional) | 1,894.1 N | 0.965 | 943 N, flow separated |

The off-design runs were reached by stepping the ambient pressure about 25 kPa at a time from a converged solution (stepping it in one jump made the solver diverge). Their far-field pressure was not checked, and the same check on a later run showed it can stay several kPa above the set ambient (see The far-field finding). Their efficiencies of 0.987–0.990, higher than at sea level, fit that explanation. They show the right trend but should not be quoted as exact.

**Figure 4. Thrust against pressure ratio.** The dashed line is the ideal adapted nozzle, the best any nozzle could do. A bell with the same expansion (area ratio 11) would fall far below it at sea level, and in practice its flow would separate from the wall (dotted). The aerospike stays close to the ideal curve because its outer boundary adapts. A bell sized for sea level (area ratio 3.42) does well here too, but would lose out at altitude, where the aerospike keeps gaining towards its design point at pressure ratio 100.

![Thrust against pressure ratio: aerospike CFD, ideal and bell nozzles](images/fig4-thrust-vs-pressure-ratio.png)

**What the plug and base do as ambient pressure rises (provisional points):** plug thrust grows from 380 N at sea level to about 430 N at 150 kPa, then falls to 363 N at 200 kPa, where ambient pressure (2.0 bar) approaches the cell exit pressure (2.31 bar) and there is little expansion left for the plug to use. The base changes from adding thrust at sea level to a small drag above about 1.3 bar.

## Verification

The sea-level result passes every independent check made on it; the one check not yet done is mesh independence.

| Check | Result | Verdict |
| --- | --- | --- |
| Thrust against design | 1,995.1 N vs 2,000 N | Pass, −0.25% |
| Mass flow against choked-flow theory | 0.8567 vs 0.8642 kg/s | Pass, C\_d 0.991 is typical of a real throat |
| Mass conservation | Inlet and outlet balance to 0.004% | Pass |
| Thrust efficiency against the design assumption | η\_Cf 0.954 vs 0.95 assumed | Pass, the design assumption holds |
| Plug pressure against the design contour | Matches the Angelino curve from the lip to about 18 mm | Pass |
| Force bookkeeping | Integrating the exported wall pressures reproduces the force report to within 0.1 N | Pass |
| Mass flow independent of ambient | 0.8567 kg/s at every ambient pressure | Pass, throat choked |
| Far field at the set ambient | 101,233 Pa vs 101,325 Pa | Pass, within 0.1% |
| Convergence | fx\_walls steady to ±0.01 N | Pass |
| Mesh independence | Not done | Open |

A real-gas estimate (accounting for the change in γ through the expansion) puts sea-level thrust at about 2,008 N.

## The far-field finding

A second sea-level run gave 2,055.7 N instead of 1,995.1 N; a pressure check showed it was a numerical leftover, not a second way the flow can settle.

**What happened.** To test whether the sea-level answer was unique, the solution at 150 kPa was stepped back down to 120 kPa and then to sea level (Attempt 14). The force settled flat, but 60.6 N higher than Attempt 10. Wall pressure plots placed the whole difference on the cowl (36.2 N) and the rear half of the plug (25.5 N).

**The check.** Area-weighted static pressure on the outer boundaries:

| Surface | Attempt 10 | Attempt 14 | Set value |
| --- | --- | --- | --- |
| Far field | 101,233 Pa | 105,044 Pa | 101,325 Pa |
| Outlet | 101,325 Pa | 101,325 Pa | 101,325 Pa |
| Cowl | 100,636 Pa | 105,695 Pa | – |

In Attempt 14 the still air around the engine was about 4 kPa above ambient, left over from the higher-pressure start. The outlet boundary fixes its pressure exactly, but the far-field boundary lets it float, and in nearly still air it relaxes very slowly. The engine was effectively firing into 105 kPa air: that pressure pushed on the cowl and squeezed the jet harder against the plug.

**What it taught.**

- A flat force history is not proof of convergence; the far-field pressure must also match the set ambient.
- Attempt 10’s far field matches ambient to 0.1%, which strengthens confidence in the 1,995 N result.
- An unexpected result deserves the boring explanation first. The check took ten minutes and overturned a conclusion that looked convincing.

## Development history

Getting from an empty project to a converged, checked solution took 15 attempts between 9 and 17 December 2026; each failure fixed one specific problem.

| Stage | Attempts | Problem | Fix |
| --- | --- | --- | --- |
| Mesh | before 01 | Max skewness 1.0, orthogonal quality 0.003 | Quad-dominant mesh, no inflation on the cowl, curvature sizing → skewness 0.957 |
| No flow | 01 | The interior zone was typed as a wall | Set to interior |
| Violent start | 02 | Mach 167 at the inlet, temperature collapsed | 100 K temperature floor, small time steps, FMG initialisation |
| First physical flow | 03–06 | Oscillating forces | Courant 0.5, second-order schemes; thrust about 2,007 N |
| Far-field treatment | 07–09 | Oscillating mass balance; outlet as far field drifted | Pressure far field on the sides, pressure outlet downstream |
| Converged solution | 10 | Density-based solver would not settle | Pressure-based coupled solver: 1,995.1 N, fully converged |
| Off-design sweep | 11–13 | One-step pressure change diverged; case and data mismatch | Steps of about 25 kPa, import case and data together |
| Uniqueness check | 14 | Second sea-level answer 60 N higher | Traced to far-field pressure not relaxed; Attempt 10 confirmed |

Two working habits came out of it: export every finished run to a backup folder, and check both the forces and the far-field pressure before calling a run converged.

## Limitations and next steps

The model is idealised, so its absolute numbers are an upper bound; the trends and the comparison with design are what it establishes.

- **2D axisymmetric:** the 8 separate slot cells and their 2 mm dividing walls are smeared into one annular slot. Wall losses and gaps between cells are not captured.
- **Ideal gas, fixed γ = 1.24, perfect combustion:** the injector’s real c\* efficiency (0.92 assumed in the design) and chemistry changes through the expansion are not modelled.
- **Adiabatic walls:** no heat loss to the plug and slot walls.
- **Steady RANS:** start-up transients and any unsteadiness in the base region are not resolved.
- **Mesh independence not shown:** one mesh only.
- **Off-design points provisional:** far-field pressure not verified.

**If the CFD is ever extended, in order of value:**

1. Check the far-field pressure on the three off-design points; continue iterating any that are off.
2. Mesh independence at sea level (coarser and finer meshes).
3. Bell nozzle CFD at the same conditions, to replace the 1D bell curve in Figure 4.
4. High-altitude points (pressure ratio 50 and 100), where the plug was designed to work.

## Portfolio figures and talking points

Figures 3 and 4 carry the story; Figures 1 and 2 support it.

| Figure | What it shows | Best use |
| --- | --- | --- |
| 1. Pressure and velocity contours | The jet, the plug, the base bubble, shock cells | First picture on a project page |
| 2. Thrust breakdown | Where the 1,995 N comes from; plug and base give 21% | Shows you understand force bookkeeping |
| 3. Plug wall pressure | CFD matches the design contour, then the jet edge recompresses the plug | The single strongest technical figure |
| 4. Thrust against pressure ratio | Aerospike against ideal and bell | The “why an aerospike” figure |

**One-line summary:** “CFD of my 2 kN kerolox truncated aerospike predicts 1,995 N at sea level, within 0.25% of the design target, with the plug pressure following its method-of-characteristics design and showing altitude compensation directly.”

**Talking points for an interview:**

- **Design check, not decoration:** the CFD was used to test the hand calculations (thrust, choked mass flow, the assumed 0.95 thrust efficiency), and it confirmed them.
- **Physics read off the results:** the plug pressure plot shows the expansion, overexpansion below ambient, and recompression from the free jet boundary.
- **Debugging a solver:** from a skewness-1.0 mesh and a Mach-167 blow-up to a converged coupled solution in 15 documented attempts.
- **Questioning your own result:** a second, more flattering answer (2,056 N) was traced to an unrelaxed far-field boundary and rejected, and a new convergence check was added because of it.
- **Knowing the limits:** 2D, ideal gas, no mesh study yet; off-design points labelled provisional rather than oversold.
