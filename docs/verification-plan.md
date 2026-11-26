> **Status note (2026-11-26):** The initial verification plan and its Rev A CAD-unavailable statements are historical. Phase 3 later generated and reopened the native FreeCAD model and completed the recorded STEP round-trip checks. See verification/wb0_phase3_geometry_report.json and verification/wb0_phase3_native_reopen.json. Structural, material, anchor, serviceability and fabrication checks remain unverified.
# Preliminary verification plan

## Evidence classes

- **Analytical:** equations and hand calculations with units, dimensions, and declared boundary conditions.
- **Simulated:** FreeCAD/FEM results, with solver, mesh, contacts, constraints, and convergence context recorded.
- **Measured:** only physical measurements from an actual test. None are planned or claimed for WB-0.

## Planned checks

| Check | Intended evidence | Current blocker |
|---|---|---|
| Service weight and factored design load | Arithmetic calculation with cited g and explicit interpretation of factor 2.0 | Confirm factor semantics and included mass |
| Bending moment | Load resultant and projection with defined datums | Confirm projection and center of gravity |
| Bending/shear stress | Beam/section idealization plus local stress review | Freeze section geometry, load path, and material property basis |
| Deflection | Elastic calculation and optionally validated FEA | Freeze section geometry and serviceability limit |
| Fastener loading | Group equilibrium for specified layout and load eccentricity | Specify hole coordinates, fastener type, and interface load |
| Fastener/anchor capacity | Standard/manufacturer checks | Specify grade, anchor product, wall substrate, embedment, edge distance, installation |
| Geometric fit and CAD integrity | FreeCAD shape checks, hole counts/locations, interference and export checks | FreeCAD runtime and interface geometry unavailable |
| Stress concentrations and gusset behavior | Local analytical assessment and/or FEA with sensitivity checks | Freeze geometry, joints, constraints and suitable solver availability |
| Manufacturing feasibility | Review against selected process and tolerances | Select fabrication route and material form |

## Acceptance policy

- A missing input is recorded as unresolved; it is not silently replaced by a guessed manufacturer rating.
- A failed or unavailable tool is reported as unverified, not as a passing check.
- No code-compliance, safe-for-installation, or physical-test claim is made from this educational study.
- A later review must check equations independently, inspect CAD geometry, and review each design weakness and limitation.

## Rev A status (2026-11-26)

The wall-hole cutter source is corrected: the cylinder axis is rotated +90° about Y to pass along +X through the backplate. The FreeCAD generator now asserts non-null/positive-volume/valid B-rep, exactly one fused solid, four wall holes and four equipment holes by cylindrical face radius/axis/centre and full-thickness B-rep bounds, and a STEP round-trip with valid one-solid shape, matching volume, and preserved through-holes.

These CAD checks are **not executed or passed** in the current environment: neither a FreeCAD Python module nor a FreeCAD executable was found. Source assertions are not execution evidence. The calculation and geometry-only report generators did execute. See [verification/wb0_verification-report.md](../verification/wb0_verification-report.md) for results, evidence, and remaining gates.

The analysis basis is educational-only; no governing structural standard is selected. Wall and anchor capacity are explicitly out of scope. See the failure-mode register in the generated calculation JSON for screening versus unchecked modes. The study layout SVG is not a controlled fabrication drawing.


## Phase 3 execution status update — 2026-11-26

The earlier plan table and Rev A status record describe the state before a FreeCAD runtime was used. Phase 3 execution has since produced the FCStd and STEP files. The native document reopen report records four valid single-solid bodies, one assembly, four links, three fixed joints, a grounded backplate, and a successful solver return. The geometry report records four valid STEP-imported component solids, preserved hole centers, and relative summed-volume difference of about 9.70e-14. These checks cover CAD geometry/export preservation only; they do not close the structural or manufacturing checks in the original plan.
