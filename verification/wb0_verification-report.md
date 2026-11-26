> **Historical status note (2026-11-26):** This Rev A report preserves the project status before Phase 3 FreeCAD execution. Its statements that native CAD and STEP validation had not run are superseded by the later evidence in verification/wb0_phase3_geometry_report.json and verification/wb0_phase3_native_reopen.json. Its calculation and structural/fabrication limitations remain applicable. The original report text follows unchanged.
# WB-0 Verification Report — Rev A

**Status: PARTIAL / NOT COMPLETE. Educational synthetic study only. Not a fabrication or installation release.**  
**Date:** 2026-11-26

## Scope and analysis basis

The project selected an **educational-only elementary elastic screening basis**. No governing structural design standard is selected or claimed applicable. The purpose is to document assumptions and demonstrate traceable geometry and arithmetic, not to establish structural capacity.

## Verification results

| Item | Result | Evidence / limitation |
|---|---|---|
| Wall-hole cutter direction | Source corrected | Cylinder default +Z axis is rotated +90° about Y to +X and placed X=-1, spanning through the X=0..8 mm plate. Native B-rep still requires FreeCAD execution. |
| Shape validity / fused solid count | **Not verified** | FreeCAD Python module/executable not available in the current environment. Script now asserts valid shape and exactly one solid. |
| Wall-hole count, locations and through-thickness extent | **Not verified in B-rep** | Script checks cylindrical-face radius, axis, projected centres, and trimmed B-rep bounds spanning X=0..8 mm for four Ø9 holes. |
| Equipment-hole count, locations and through-thickness extent | **Not verified in B-rep** | Script checks cylindrical-face radius, axis, projected centres, and trimmed B-rep bounds spanning Z=72..80 mm for four Ø6.5 holes. |
| STEP export / round-trip | **Not verified** | Script now exports STEP, re-imports in a new document and asserts valid one-solid shape, matching volume (relative tolerance 1e-6), and expected hole features. No STEP file was generated in this environment. |
| Load arithmetic | Generator executed | 15 kg × 9.80665 = 147.10 N; study multiplier 2 gives 294.20 N. Wall-datum moment is 52.956 N·m; arm-root moment at X=8 mm is 50.602 N·m. |
| Isolated arm elastic screen | Generator executed | 47.440 MPa bending; 0.552 MPa maximum rectangular-beam shear; 47.449 MPa combined screen; 0.849 mm service and 1.697 mm study-load cantilever deflection. Idealized unreinforced arm only; not a capacity check. |
| Equipment-hole net section | Generator executed | Nominal net bending stress estimate at X=118/168 mm is 19.656/3.804 MPa; ignores local stress concentration and load-transfer effects. |
| Wall attachment reactions | Generator executed | Rigid symmetric group demand estimate: 240.71 N tension per upper fastener and 73.55 N direct shear per fastener. No capacity assessment. |
| Drawing | Created | SVG study-layout drawing shows concept views and dimensions; explicitly marked not for fabrication or installation. Not a controlled production drawing. |
| Independent design review | Desk-review record created | Findings and disposition are documented; no independent qualified human reviewer has signed or approved the project. |

## Material and failure-mode treatment

Illustrative elastic comparisons use typical NIST wrought 6061-T6/T651 reference values (276 MPa yield and 68.9 GPa modulus). These are not guaranteed product minima, a certificate, or design allowables. The calculated typical-yield/stress ratio is not a factor of safety, design reserve, or allowable-capacity result.

The failure-mode register is in [calculations/wb0_calculation.json](../calculations/wb0_calculation.json). The arm and equipment-hole checks are limited beam/section screens. Backplate bending/prying, gusset stress and buckling, local stress concentrations, bearing/tear-out, interface load transfer, fatigue, and material/manufacturing variability are not established. Serviceability has no specified acceptance limit.

Wall substrate and anchor capacity are explicitly out of scope. No wall, anchor product, embedment, installation, or certified capacity data are available.

## Required remaining verification

1. Run [cad/wb0_freecad.py](../cad/wb0_freecad.py) in a supported FreeCAD Python runtime and retain the generated FCStd, STEP, and CAD report.
2. Confirm all assertions pass: valid non-empty shape, exactly one solid, four holes of each type at intended centres, and STEP round-trip validity/volume/feature equivalence.
3. Independently inspect the native model and drawing for geometry/dimension consistency. The SVG is a study drawing, not a released manufacturing drawing.
4. If the concept is ever intended for real use, replace this educational scope with requirements, jurisdiction, applicable standard, certified product-form properties, actual interface/load inputs, anchor/substrate definition, reviewed fabrication details, and qualified independent engineering review/testing.

**Completion decision:** project remains incomplete because native CAD and STEP verification could not be executed. No analytical or geometry result in this report authorizes fabrication, installation, or use.

