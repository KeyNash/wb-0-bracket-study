# WB-0 Phase 3 Parametric CAD Geometry Specification

**Status:** completed geometry study for a synthetic engineering case. This is not structural validation, a fabrication drawing, or release for installation.

## Confirmed brief inputs

These are the supplied study inputs, not independently verified product requirements:

| Input | Value |
|---|---:|
| Equipment nominal mass | 15 kg |
| Design load multiplier | 2.0 |
| Horizontal projection | 180 mm |
| Vertical mounting height | 160 mm |
| Material designation | Aluminium 6061-T6 |
| Main plate thickness | 8 mm |
| Wall fasteners | 4 × M8 |
| Environment / intended life | Indoor dry / 10 years |

## Provisional geometry choices

The brief did not define a complete interface drawing or detailed bracket geometry. These choices are explicit placeholders:

- Plate width: 100 mm.
- Backplate occupies x=0..8 mm, y=-50..50 mm, z=0..160 mm.
- Arm occupies x=8..180 mm, y=-50..50 mm, z=72..80 mm.
- Wall holes: four Ø9 mm clearance holes centered at y=±35 mm and z=25, 135 mm.
- Equipment interface: four Ø6.5 mm holes centered at x=118, 168 mm and y=±25 mm.
- Two 8 mm thick triangular gussets use the profile (x,z)=(8,16), (160,72), (8,72), placed at y=-19..-11 mm and 11..19 mm.
- The model represents the backplate, arm and gussets as separate editable CAD components. Their CAD faces meet ideally; no welded, bolted or other physical connection detail is specified.
- M8 wall holes are geometry only. Anchor type, substrate, embedment, washers and installation details are not defined.
- Equipment-hole size and pattern are not based on a supplied enclosure drawing.

## CAD construction and regeneration

The native document contains four Part Design bodies, six sketches, four pads and two pockets. It also contains one Assembly object, four component links, a grounded backplate and three fixed CAD placement joints.

Named dimensions are held in cad/wb0_phase3_assembly.py (PARAMETERS) and mirrored for inspection in cad/wb0_phase3_parameters.json. To change a dimension, edit the generator parameters and rerun cad/wb0_phase3_assembly.FCMacro using the installed FreeCAD 1.1.4 GUI. Sketches and features are editable in the saved FCStd document, but the sketches are not fully constrained from a linked spreadsheet; rerunning the macro is the reliable way to regenerate from parameter changes.

## Geometry validation performed

The saved native document was reopened by FreeCAD and checked. The report confirms one assembly, four bodies, four links, one grounded component, three fixed joints, six sketches, four pads and two pockets. Each body was valid and contained one solid; the assembly solver returned 0.

The STEP file was imported back into FreeCAD. It contained four valid component solids. The returned overall bounds were approximately 180 × 100 × 160 mm, the eight hole centers were preserved, and relative summed-volume difference was approximately 9.70e-14. All six component-pair common-volume checks returned zero. The union check returned one valid solid. These checks establish CAD topology and export/import preservation only.

Evidence is recorded in verification/wb0_phase3_geometry_report.json and verification/wb0_phase3_native_reopen.json. Views are in exports/wb0_phase3_assembly_isometric.png, exports/wb0_phase3_assembly_front.png, exports/wb0_phase3_assembly_top.png, and exports/wb0_phase3_assembly_underside.png.

## Limitations and open engineering inputs

No stress, deflection, fatigue, fastener capacity, anchor capacity, prying, local plate bending, stress-concentration, tolerance-stack, manufacturing, corrosion, or service-life analysis was performed in this CAD phase. The CAD fixed joints are not a physical connection design. No FEA or physical test was performed.

Before treating this geometry as a design, obtain the actual enclosure mounting interface and center of gravity, load directions and duty spectrum, wall/substrate and anchor data, applicable design standard, material certificate/temper and allowables, manufacturing process, fit/tolerance needs, and serviceability limits. Review the Phase 2 audit before using any analytical result. No engineering certification or fabrication approval is implied.
