# WB-0 Provisional Bracket CAD Specification

**Status: concept geometry for an educational CAD/analysis exercise only.** These dimensions are proposed study assumptions, not a certified design, fabrication drawing, or authorization to install hardware. Do not use this sheet to build a load-bearing physical bracket. Wall/anchor capacity, design-code compliance, material certification, and manufacturing joints are not established.

## 1. Coordinate system and datums

- Units: millimetres, newtons, megapascals.
- Wall datum: plane `X = 0`.
- `+X`: horizontal, away from wall; `Y`: bracket width; `+Z`: vertical upward.
- Centre plane: `Y = 0`.
- Backplate lower edge: `Z = 0`; upper edge: `Z = 160`.
- Bracket load resultant for the study case: `X = 180`, `Y = 0`, vertically downward.
- All parts are positioned in this one coordinate frame.

## 2. Main model geometry

All dimensions in this section are nominal CAD values. New dimensions not in the original WB-0 input are explicit study assumptions.

| Feature | Specification | Status |
|---|---|---|
| Backplate | `X: 0..8`, `Y: -50..50`, `Z: 0..160`; envelope 8 x 100 x 160 | 8 mm thickness and 160 mm height from brief; 100 mm width assumed |
| Support arm | `X: 8..180`, `Y: -50..50`, `Z: 72..80`; envelope 172 x 100 x 8 | 8 mm thickness assumed from main plate; 172 mm arm length makes 180 mm wall-datum projection |
| Gussets | Two webs, each 8 mm wide in Y; centres at `Y = -15` and `+15`. Side-profile vertices `(X,Z) = (8,16), (160,72), (8,72)` | Entire gusset geometry assumed for the CAD study |
| Wall holes | Four through holes, provisional diameter 9.0; centres `(Y,Z) = (-35,25), (35,25), (-35,135), (35,135)` | M8 nominal and count from brief; 9 mm clearance and pattern assumed, verify hole series before any drawing release |
| Equipment interface | Four provisional 6.5 mm through holes in the horizontal arm; centres `(X,Y) = (118,-25), (118,25), (168,-25), (168,25)`; nominal M6 interface | Assumed interface only; no real enclosure interface data were supplied |
| Gusset joins | Gusset webs meet the outer face of the backplate and underside of the arm; Boolean-fuse into one idealized solid for CAD | Geometric idealization, not a manufacturing/joint specification |

Do not add undocumented dimensions. Keep each dimension in a named parameter block. Do not add fillets or chamfers unless they are separate parameters and their effects are recorded; sharp internal corners are a known stress-concentration limitation in the initial model.

## 3. Material and manufacturing boundary

- Nominal material label: aluminium 6061-T6, as supplied in the WB-0 assumptions.
- For an educational elastic calculation only, NIST's wrought-aluminium handbook lists typical bare 6061-T6/T651 yield strength 276 MPa in its typical-property table, and 68.9 GPa tensile elastic modulus. These are typical reference values, not guaranteed minimum properties for a particular plate, not a material certificate, and not design allowables. Use them only with that limitation stated. See the source register and [NIST handbook, Table 83 and 6061 properties](https://materialsdata.nist.gov/bitstream/handle/11115/179/Properties%20of%20Wrought%20Aluminum.pdf?isAllowed=y&sequence=3).
- Model the bracket as a fused idealized volume for geometric analysis only. Do not call this geometry monolithic, welded, or manufacturable until a process and joint design are selected.
- No manufacturing tolerances, finish, weld, heat-affected-zone, fastener torque, or inspection requirements are defined yet.

## 4. Study load case

Use standard gravity `g = 9.80665 m/s^2` (NIST conventional exact value) for this calculation.

- Assumed supported mass: `m = 15 kg`.
- Service gravitational load: `W = m g = 147.10 N`.
- Interpret the supplied factor 2.0 as a multiplier on this service load for the preliminary study: `P_design = 2 W = 294.20 N`.
- Applied at `X = 180 mm`, `Y = 0`, downward `-Z`.
- Service bending moment at the wall datum: `M_service = W x 0.180 = 26.48 N m`.
- Preliminary factored bending moment: `M_design = P_design x 0.180 = 52.96 N m`.
- This factor is a load multiplier, not a material factor of safety. It does not include bracket self-weight, lateral load, impact, vibration, seismic load, or load eccentricity in Y.

NIST source for standard gravity: [NIST SI conversion factors](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8).

## 5. Fastener reaction idealization (not capacity)

For the specified 110 mm vertical row spacing, the factored moment creates an idealized row couple of `52.96 N m / 0.110 m = 481.4 N`; with equal sharing, this is 240.7 N tension per upper fastener and a corresponding compression resultant at the lower row. The direct vertical shear is `294.20 N / 4 = 73.55 N per fastener` under equal sharing.

These are reaction estimates under a rigid-plate, symmetric-load idealization. They do not establish bolt, anchor, wall, pull-out, breakout, prying, bearing, or installation capacity. No anchor product or wall substrate has been specified.

## 6. Checks for the CAD study

1. Backplate, arm, and two gussets exist in the stated coordinate system and dimensions.
2. Four wall holes and four equipment-interface holes exist at the stated centres and diameters.
3. The model is valid, non-empty, and forms one connected solid after fusing; report any failed Boolean or invalid topology.
4. Export STEP and reopen/check it if a compatible FreeCAD runtime is available. Preserve the native FCStd document and the generating script.
5. Run the hand calculations independently from the CAD geometry. Report section idealization and load path; do not infer stress capacity from a visually plausible shape.
6. If finite-element analysis is available, report constraints, contact/joint assumptions, mesh convergence, and stress singularities. Do not report an unvalidated peak at a sharp corner as a design stress.
7. State plainly that the wall/anchor connection and all physical installation use remain unverified.

## 7. Required limits in any presentation

- Synthetic educational case only; no real-world repair, commissioned work, or physical test.
- Not certified and not suitable for fabrication or installation.
- The 100 mm width, hole patterns, M6 interface, gusset geometry, and fused-solid idealization are study assumptions added to make a model possible; they are not supplied product requirements.
- NIST typical 6061 properties are not guaranteed plate minima. Obtain a product-form-specific specification/certificate and selected design standard before making strength claims.
- A code-level factor of safety, wall-anchor capacity, manufacturing joint strength, fatigue life, and serviceability acceptance criterion remain open.

## 8. Rev A study decisions (not a release)

- **Analysis basis:** educational-only elementary elastic screening. No governing structural design standard is selected or claimed applicable. This is not a code check or strength certification.
- **100 mm width:** retain as an explicit geometric assumption for this study; not confirmed by an equipment envelope or site requirement.
- **Wall pattern:** retain four Ø9 mm holes at Y=±35 mm and Z=25/135 mm as nominal M8-clearance geometry only. Wall and anchor capacity are explicitly out of scope.
- **Equipment pattern:** retain four Ø6.5 mm holes at X=118/168 mm and Y=±25 mm as a nominal M6-clearance interface assumption only. No actual mating interface is available.
- **Gussets:** retain the two 8 mm webs and provisional triangular profile for the geometric exercise; strength, stability, load sharing, and local stress are not approved.
- **Fabrication concept:** one-piece CNC machining from a nominal 6061-T6 billet, with no weld or separate gusset joint. Feasibility, product form, stock condition, corner radii, tolerances, material certification, finish, and inspection are unresolved. Do not fabricate from this study sheet.
- **Material basis:** use typical NIST wrought 6061-T6/T651 values only for illustrative elastic screening; they are not guaranteed minima, a certificate, or design allowables. The apparent stress-to-typical-yield comparison is not a design reserve.
- **Mounting boundary:** no wall substrate or anchor system is specified. The project reports only idealized fastener demand; substrate, anchor, installation, and capacity remain explicitly excluded.

The dimensions are retained to keep the parametric educational model coherent—not because they have passed a product-fit, code, or strength design review.
