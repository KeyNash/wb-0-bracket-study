# WB-0 Mechanical Engineering Study — Technical Project Dossier

**Document status:** Phase 2 calculation audit and Phase 3 CAD geometry work documented  
**Project classification:** Personal, AI-assisted synthetic educational engineering study  
**Revision:** 1  
**Date:** 2026-11-26

> This dossier records a synthetic case and the work performed in the project files. The work was developed with AI assistance as a personal educational project; it is not evidence of unaided professional engineering work. It does not represent a real repair, commissioned design, personally encountered failure, client engagement, physical test, or certified engineering design. The CAD model and calculations are not approved for fabrication, installation, or service.

## 1. Executive summary

WB-0 is a practice study of a wall-mounted support bracket for a nominal 15 kg equipment enclosure. The initial project inputs were supplied as assumptions. Geometry not specified by those inputs—such as bracket width, hole patterns, equipment interface, gusset profile, and assembly details—was added as provisional CAD study geometry.

Phase 2 produced baseline elementary calculations and a separate independent calculation audit. The audit reproduced the principal arithmetic within reporting precision, clarified why two preliminary load values differ, and identified limits in the stress combination, fastener model, material basis, and load-path idealization.

Phase 3 generated an editable FreeCAD 1.1.4 assembly and STEP export. The saved native document was reopened and inspected as a CAD document. The STEP was re-imported and checked for component solids, dimensions, hole centers and volume preservation. These are geometry/export checks only; they do not establish structural adequacy.

The study remains incomplete as an engineering design. No governing structural design standard, certified material allowables, actual equipment interface, wall/anchor system, serviceability criterion, physical test, or FEA result is established.

## 2. Background, scope and design objective

### 2.1 Scenario

The study scenario is a nominal 15 kg enclosure supported by a wall-mounted bracket. This is a synthetic practice case; it was not derived from a reported field failure or a physically observed installation. No actual enclosure, wall, anchor, client, or measured load is represented in the project evidence.

### 2.2 Objective

Develop a parametric FreeCAD geometry concept comprising a vertical mounting plate, horizontal support arm, two reinforcing gussets, four nominal wall mounting holes and four equipment-interface holes. Record illustrative calculations, assumptions and CAD geometry checks, while keeping structural and fabrication conclusions out of scope.

### 2.3 Coordinate convention

The provisional specification defines millimetres, newtons and megapascals, with the wall datum at X=0, +X away from the wall, Y across bracket width, and +Z upward. The plate occupies Z=0..160 mm. The assumed vertical load resultant acts downward at X=180 mm and Y=0. This is a study convention, not a measured center of gravity.

## 3. Requirements and assumptions

### 3.1 Inputs supplied for the study

| Item | Study input | Status |
|---|---:|---|
| Equipment mass | 15 kg nominal | Assumed; not measured |
| Load multiplier | 2.0 | Interpreted for calculations as a multiplier on gravity load; not a material factor |
| Horizontal projection | 180 mm | Assumed; datum convention established for the study |
| Vertical mounting height | 160 mm | Assumed; modeled as plate height |
| Material label | Aluminium 6061-T6 | Assumed alloy/temper label; no product certificate |
| Main plate thickness | 8 mm | Assumed |
| Wall fasteners | 4 × M8 nominal | No grade, anchor product or substrate specified |
| Environment | Indoor and dry | Assumed |
| Intended life | 10 years | Target only; no duty cycle, fatigue spectrum or inspection basis |

### 3.2 Provisional geometry choices

The following CAD choices were introduced to complete a model where the initial inputs did not define geometry:

- Backplate width: 100 mm.
- Support arm width: 100 mm; arm spans X=8..180 mm and Z=72..80 mm.
- Two 8 mm-thick gussets with profile vertices (X,Z)=(8,16), (160,72), (8,72), centered at Y=−15 mm and +15 mm.
- Four Ø9 mm wall holes at Y=±35 mm and Z=25 mm, 135 mm.
- Four Ø6.5 mm equipment holes at X=118 mm, 168 mm and Y=±25 mm.
- The CAD assembly represents separate bodies meeting at idealized faces with fixed CAD placement joints. These joints define CAD placement; they are not a physical weld, bolt, or connection design.
- No mating enclosure STEP, interface drawing, wall/substrate model, anchor product, or physical fastener model was supplied.

See the provisional bracket specification, Phase 3 geometry specification, CAD generator and parameter JSON for the complete geometry and dimensional source.

## 4. Phase 2 — calculations and independent audit

### 4.1 Calculation basis

The baseline uses m=15 kg, g=9.80665 m/s², a 2.0 study load multiplier, 180 mm wall-datum projection, and an 8 mm-thick, 100 mm-wide rectangular isolated-arm section. The illustrative modulus is E=68.9 GPa and typical yield reference is 276 MPa, cited in project materials to a NIST wrought-aluminium handbook. These typical values are not certified properties or design allowables for a specific plate.

The calculations model an elementary cantilever point load and a rigid, symmetric fastener group. They do not model the full 3D gusseted assembly or wall/anchor flexibility.

### 4.2 Independently reproduced baseline results

| Quantity | Independent result | Interpretation |
|---|---:|---|
| Service gravity load, W=mg | 147.09975 N (147.10 N rounded) | Assumed 15 kg mass |
| Study load, P=2W | 294.19950 N (294.20 N rounded) | Factor 2.0 treated as a load multiplier |
| Service moment at wall datum | 26.47796 N·m | Load × 0.180 m |
| Study moment at wall datum | 52.95591 N·m | Load × 0.180 m |
| Study moment at isolated arm root, X=8 mm | 50.60231 N·m | Load × 0.172 m; arm-only cantilever root |
| Rectangular arm area | 800 mm² | 100 mm × 8 mm |
| Second moment, I | 4,266.66667 mm⁴ | About the modeled bending axis |
| Section modulus, S | 1,066.66667 mm³ | I/(8/2 mm) |
| Nominal arm bending stress | 47.43967 MPa | Isolated-arm elastic beam result |
| Average / peak rectangular shear | 0.36775 / 0.55162 MPa | Elementary section estimates |
| Cantilever tip deflection, service / study load | 0.84873 / 1.69745 mm | Euler–Bernoulli, tip point load, constant E and I |
| Equipment-hole net width | 87 mm | 100 mm less two 6.5 mm holes at the section |
| Net-section I / S | 3,712 mm⁴ / 928 mm³ | Idealized section through hole locations |
| Hole-section nominal bending stress at X=118 mm | 19.65557 MPa | Moment 18.24037 N·m |
| Hole-section nominal bending stress at X=168 mm | 3.80430 MPa | Moment 3.53039 N·m |
| Idealized wall-group couple | 481.41736 N | 52.95591 N·m / 110 mm row separation |
| Upper-row tension per fastener | 240.70868 N | Equal sharing between two upper positions |
| Direct vertical shear per fastener | 73.54988 N | Equal sharing among four positions |
| Typical-yield / mixed screening stress ratio | 5.8167 (reported about 5.817) | Not a design factor of safety or capacity result |

### 4.3 Audit findings and interpretation

The independent audit script and report recomputed the calculation outputs and compared them with project results.

- The preliminary 294.3 N value uses g=9.81 m/s²; 294.20 N uses g=9.80665 m/s². The difference is 0.101 N (about 0.0342%), a rounding-basis difference.
- Wall-datum moment (52.95591 N·m) and isolated-arm root moment (50.60231 N·m) refer to different sections. The latter uses the 172 mm arm span from X=8 mm to X=180 mm. It is not the whole-bracket critical stress.
- The source calculation’s combined scalar expression combines maximum bending stress and maximum shear from different locations in the rectangular section. The audit recommends reporting pointwise stresses. The elementary pointwise maximum remains bending-controlled at about 47.43967 MPa.
- 276 MPa divided by the mixed screening stress (about 47.4493 MPa) gives about 5.8167; divided by the pointwise maximum (47.43967 MPa) gives about 5.8179. Either is only a ratio to a typical handbook yield value under a simplified elastic model. It does not establish allowable capacity, code safety factor, certified reserve, fatigue life, joint or anchor capacity, or safe use.
- Fastener reactions are demand estimates under rigid-plate, symmetric load-sharing assumptions. They omit plate flexibility, contact, installation variation, prying and other load eccentricities.
- Net-section stresses omit local hole stress concentration, bearing, tear-out, contact and detailed 3D stress fields.

### 4.4 Sensitivity checks

One-at-a-time illustrative perturbations were run in the audit. They are not requirements or design limits.

| Variable | Values examined | Selected result range |
|---|---|---|
| Mass | 12 / 15 / 18 kg | Study load 235.36 / 294.20 / 353.04 N; root stress 37.952 / 47.440 / 56.928 MPa; study-load deflection 1.358 / 1.6975 / 2.0369 mm |
| Projection | 150 / 180 / 210 mm | Root moment 41.776 / 50.602 / 59.428 N·m; root stress 39.165 / 47.440 / 55.714 MPa; deflection 0.95516 / 1.6975 / 2.7496 mm |
| Arm thickness | 6 / 8 / 10 mm | Root stress 84.337 / 47.440 / 30.361 MPa; study-load deflection 4.0236 / 1.6975 / 0.8691 mm |

These perturbations retain the baseline model assumptions; they do not recalculate joint, hole, anchor or full-assembly capacity.

## 5. Phase 3 — parametric FreeCAD model

### 5.1 Modeling method

The project uses FreeCAD 1.1.4. The generator defines named dimensions in a PARAMETERS block; the same values are mirrored in a parameter JSON. Running the FreeCAD macro wrapper regenerates the geometry outputs.

The native FCStd document has editable Part Design features:

- Four component bodies.
- Six sketches, four pads and two pockets.
- Backplate holes created by pockets.
- Equipment-interface holes created by pockets in the arm.
- Two separate gusset bodies with editable sketch/pad features.

The sketches and features are editable in FreeCAD, but are not fully constrained from a linked spreadsheet. The generator’s named parameters are the source used to regenerate consistent geometry; this is not a fully spreadsheet-driven parametric model.

### 5.2 Assembly structure

The saved document contains one FreeCAD Assembly object, four component links, a grounded backplate, and three fixed placement joints (arm-to-backplate and each gusset-to-backplate). The Assembly solver returned 0 on the recorded run.

The bodies’ modeled faces meet at idealized interfaces. The pairwise B-rep common-volume checks found no volumetric interference. Zero common volume is consistent with faces touching; it does not prove a manufacturable or structurally adequate connection.

## 6. Geometry verification and STEP round trip

Phase 3 checks are recorded in the geometry report and native reopen report.

### 6.1 Native document checks

The saved FCStd document was reopened in FreeCAD and inspected. The report records:

- One assembly, four component bodies and four links.
- Three fixed joints and one grounded component.
- Six sketches, four pads and two pockets.
- Each body valid and containing one solid.
- Assembly solver return value 0.
- All recorded native reopen checks passed.

### 6.2 Shape and assembly geometry checks

The geometry report records four valid single-solid component shapes. The six pairwise component common-volume checks each returned zero. A fused union check returned one valid solid, used as a topology/connectedness check; the STEP deliverable remains four separate component solids.

The reported overall model bounds are approximately X=0..180 mm, Y=−50..50 mm and Z=0..160 mm. The report records four Ø9 mm wall-hole centers and four Ø6.5 mm equipment-hole centers at the specified study locations.

### 6.3 STEP export and re-import

The STEP export was re-imported into FreeCAD. The report records:

- Four valid imported single-solid component shapes.
- Overall bounds approximately 180 × 100 × 160 mm.
- Wall and equipment hole centers preserved.
- Summed component volume before export: 330,598.3896435607 mm³.
- Summed imported volume: 330,598.38964359276 mm³.
- Relative volume difference: 9.7013×10⁻¹⁴.

This verifies geometry preservation under the recorded FreeCAD export/import workflow, within the report’s numerical precision. It does not validate structural behavior, tolerances, manufacturing, fit to a real enclosure, or material properties.

## 7. Visual evidence

The project includes four FreeCAD views. They show the study geometry only; they are not controlled engineering drawings.

![WB-0 bracket isometric view](../exports/wb0_phase3_assembly_isometric.png)

- [Isometric view](../exports/wb0_phase3_assembly_isometric.png)
- [Front view](../exports/wb0_phase3_assembly_front.png)
- [Top view](../exports/wb0_phase3_assembly_top.png)
- [Underside view](../exports/wb0_phase3_assembly_underside.png)
- [Study layout SVG](../drawings/wb0_study-layout.svg)

## 8. Limitations and unresolved engineering questions

The following remain open or explicitly outside this study:

- Actual enclosure interface, mounting drawing, supported contact area and center of gravity.
- Total supported mass including accessories; lateral, impact, vibration or seismic loads; duty cycle and load spectrum.
- Meaning and application of the 2.0 load factor in a selected design basis.
- Governing jurisdiction and applicable structural design standard.
- Product form, orientation, certified material properties and design allowables for the supplied aluminium.
- Wall substrate, fastener grade/type, anchor product, embedment, installation, washers, torque and capacity.
- Full gusseted load path, local plate bending, prying, local stress concentrations, hole bearing/tear-out and buckling.
- Fatigue and service-life substantiation; allowable deflection or other serviceability criteria.
- Manufacturing process feasibility, tolerances, radii, finish, inspection and physical joining method.
- Independent qualified engineering review and any physical qualification testing.

No FEA or physical test is reported. No engineering certification, safe-for-service finding, fabrication approval or installation authorization is made.

## 9. Project record and reproducibility

### Primary outputs

- Native document: [WB0_ParametricAssembly.FCStd](../cad/WB0_ParametricAssembly.FCStd)
- STEP assembly: [WB0_Assembly.step](../exports/WB0_Assembly.step)
- Generator: [wb0_phase3_assembly.py](../cad/wb0_phase3_assembly.py)
- Macro wrapper: [wb0_phase3_assembly.FCMacro](../cad/wb0_phase3_assembly.FCMacro)
- Parameters: [wb0_phase3_parameters.json](../cad/wb0_phase3_parameters.json)
- Geometry evidence: [wb0_phase3_geometry_report.json](../verification/wb0_phase3_geometry_report.json), [wb0_phase3_native_reopen.json](../verification/wb0_phase3_native_reopen.json)
- Calculation work: [calculation report](../calculations/wb0_calculation.md), [independent audit](../verification/wb0_independent_calculation_audit.txt), [audit script](../verification/wb0_independent_calculation_audit.py), [audit JSON](../verification/wb0_independent_calculation_audit.json)

The macro wrapper is run in the installed FreeCAD 1.1.4 GUI to regenerate the native model, STEP export and geometry report. The native reopen macro in the verification folder records the document structure and shape checks.

### Historical status records

The original Rev A verification report, verification plan, review, and initial files exports/wb0_build_status.json and exports/wb0_geometry_report.json contain earlier “FreeCAD unavailable/not verified” status. Those statements describe the earlier state and are superseded only for CAD generation, native geometry checks and STEP round-trip by the later Phase 3 reports. Their warnings about structural validation, material certification, anchors, fabrication and physical testing remain applicable.

The Phase 2 calculation audit and underlying CAD model have been preserved. This dossier summarizes their results; it does not replace the source reports.

