# WB-0 Mechanical Engineering Design Study

## Current status

WB-0 is a **personal, AI-assisted synthetic engineering study** created for educational practice. It is not a client or commissioned project, real repair, personally encountered failure, or physically tested product. It is not approved for fabrication, installation, or service.

The Phase 2 independent calculation audit is complete. Phase 3 generated an editable FreeCAD 1.1.4 assembly and STEP export. The saved FCStd document was reopened and its assembly structure and component shapes checked. The STEP file was re-imported and geometry preservation was checked. These results establish CAD geometry/export checks only, not structural adequacy.

Read the [technical project dossier](docs/wb0_technical_project_dossier.md) for the documented inputs, assumptions, calculations, audit, CAD method, verification evidence and open issues.

## Current limitations

- No governing structural design standard has been selected or applied.
- Loads, center of gravity, hole patterns, width, equipment interface, and other added dimensions are assumptions or provisional study choices.
- Typical reference properties for 6061-T6/T651 are not certified product properties or design allowables.
- Wall substrate, anchor system and attachment capacity are unspecified and unverified.
- Elementary beam/fastener calculations do not verify the full gusseted 3D load path, prying, local stresses, fatigue, buckling or serviceability.
- No FEA, physical test, qualified independent engineering approval, fabrication release or installation approval is reported.

## Project records

- [Technical project dossier](docs/wb0_technical_project_dossier.md) — current consolidated account of completed work.
- [Requirements](docs/requirements.md) and [decisions register](docs/decisions-register.md).
- [Provisional bracket specification](docs/provisional-bracket-spec.md) and [Phase 3 geometry specification](docs/wb0_phase3_geometry_spec.md).
- [Calculation report](calculations/wb0_calculation.md) and [independent calculation audit](verification/wb0_independent_calculation_audit.txt).
- [Native FreeCAD assembly](cad/WB0_ParametricAssembly.FCStd), [generator](cad/wb0_phase3_assembly.py), and [STEP export](exports/WB0_Assembly.step).
- [Phase 3 geometry report](verification/wb0_phase3_geometry_report.json) and [native reopen report](verification/wb0_phase3_native_reopen.json).
- [Screenshots](exports/wb0_phase3_assembly_isometric.png), [front](exports/wb0_phase3_assembly_front.png), [top](exports/wb0_phase3_assembly_top.png), and [underside](exports/wb0_phase3_assembly_underside.png).
- [Study layout](drawings/wb0_study-layout.svg), [technical source register](references/source-register.md), and [design review](review/wb0-independent-design-review.md).

## Historical status snapshots

The Rev A verification report/plan and the initial exports/wb0_build_status.json and exports/wb0_geometry_report.json preserve the earlier state in which FreeCAD was unavailable and CAD/STEP checks had not run. They have not been deleted; their CAD status is superseded by the Phase 3 evidence linked above. Their structural and fabrication limitations remain current.

## Release status

**Not approved for fabrication, installation or service.** Geometry validation is not structural validation. Resolve the open engineering inputs and obtain an appropriate qualified review before any real-world use.


