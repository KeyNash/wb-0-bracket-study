# Preliminary engineering requirements

## Purpose and status

This is an educational synthetic case study. Values below are assumed project inputs, not field measurements or customer requirements. No physical product, repair, or test is represented. This draft is not an approved fabrication design.

## Initial design inputs supplied

| ID | Input | Value | Status |
|---|---|---:|---|
| R-01 | Supported equipment mass | 15 kg nominal | Assumed input; verify load distribution and center of gravity |
| R-02 | Design load factor | 2.0 | Assumed input; load combinations and intended meaning need confirmation |
| R-03 | Horizontal projection | 180 mm | Assumed input; reference point for projection is unspecified |
| R-04 | Vertical mounting height | 160 mm | Assumed input; exact datum and usable plate height need definition |
| R-05 | Material | Aluminium 6061-T6 | Assumed input; product form, temper certification, and property basis unresolved |
| R-06 | Main plate thickness | 8 mm | Assumed input; component extent and manufacturing tolerance unresolved |
| R-07 | Wall fasteners | 4 x M8 | Nominal size only; grade, type, anchor, spacing, edge distance, and installation unresolved |
| R-08 | Environment | Indoor, dry | Assumed input; temperature and galvanic contact not specified |
| R-09 | Intended design life | 10 years | Assumed input; duty cycle, inspection, and fatigue spectrum unspecified |

## Functional requirements

- FR-01: Support an equipment enclosure with a nominal mass of 15 kg under the explicitly defined gravity load case.
- FR-02: Transfer the supported load through the arm and reinforcement into the vertical mounting plate and its four nominal M8 attachment locations.
- FR-03: Provide an equipment mounting interface. Its geometry, fasteners, and contact conditions remain TBD.
- FR-04: Keep the assembly in the handout/project coordinate system. The coordinate datum and axes remain TBD.
- FR-05: Produce an editable native FreeCAD document and STEP export if the available FreeCAD runtime supports and validates those exports.

## Geometric requirements

- GR-01: Nominal horizontal projection is 180 mm, pending definition of its start and end datums.
- GR-02: Nominal vertical mounting height is 160 mm, pending definition of its datum.
- GR-03: Main mounting plate thickness is 8 mm.
- GR-04: Include a vertical plate, horizontal support arm, reinforcement gusset, four wall mounting holes, and an equipment mounting interface.
- GR-05: Define all model dimensions as named parameters; avoid repeated hard-coded dimensions.
- GR-06: Mount-hole pattern, hole clearances, edge distances, fillets, gusset dimensions, and equipment interface are unresolved and must be recorded as assumptions or supplied before final CAD.

## Loads and verification obligations

- LR-01: Establish the service gravitational load from the specified 15 kg mass using an explicitly cited gravitational acceleration.
- LR-02: Apply the stated factor of 2.0 only after defining whether it multiplies the service load as a design load factor. It is not automatically a material safety factor.
- LR-03: Calculate the root bending moment only after the load location and the 180 mm projection datum are defined.
- LR-04: Calculate bending stress, shear, and deflection using a documented idealization and section properties of the actual modeled load path.
- LR-05: Resolve load distribution among fasteners from the actual load eccentricity, hole coordinates, and plate/anchor assumptions. Do not assume equal load sharing for moment without a stated model.
- LR-06: Report a clearly defined yield-based reserve/safety ratio only when a traceable material allowable and applicable design method are available.
- LR-07: Evaluate stress concentrations, plate bending, gusset/load transfer, fastener bearing/tear-out, and plausible failure modes. Simple beam equations do not verify all of these.
- LR-08: Finite-element results, if available, are simulated results and require mesh, boundary-condition, and convergence notes. They do not substitute for anchor qualification or physical testing.

## Materials and manufacturing

- MR-01: Use the supplied 6061-T6 assumption only with an explicit product-form and property source. Typical handbook values must not be presented as guaranteed minimums.
- MR-02: Identify the selected fabrication route before assigning joint strength. If welding is selected, heat-affected-zone strength and weld sizing require separate support; parent-metal T6 properties cannot simply be applied through the weld region.
- MR-03: State tolerances, finish, deburring, and inspection assumptions in drawings only after the process is selected.
- MR-04: Consider corrosion/contact compatibility of the aluminium bracket and steel fasteners even in the assumed indoor, dry environment.

## Mounting and interface

- MT-01: Four nominal M8 wall attachment locations are required by the initial input.
- MT-02: Wall substrate, through-fastener versus anchor arrangement, anchor product, grade, embedment, washer/head/nut arrangement, torque, and installation conditions are TBD. Wall/anchor capacity is not verified until these are specified.
- MT-03: Equipment interface geometry, hole pattern, supported contact area, and center of gravity are TBD.

## Missing information that blocks final verification

1. Governing jurisdiction/design basis and exact standard edition to use.
2. Wall substrate and selected attachment/anchor system, including manufacturer data or a clear boundary that excludes substrate capacity.
3. Equipment mounting interface, fastener pattern, and equipment center of gravity.
4. Load direction, lateral/impact/vibration loads, duty cycle, and intended meaning of the factor 2.0.
5. Fabrication route, connection details, product form and certified material properties.
6. Coordinate frame and exact datums for the 180 mm projection and 160 mm height.
7. Acceptable deflection/serviceability criterion and inspection/maintenance assumptions.

## Information requiring verification before any real use

All assumed inputs above; current edition and applicability of any selected standard; material certification; fastener/anchor manufacturer ratings and installation requirements; wall substrate capacity; interface compatibility; manufacturing tolerances and joint details; environmental compatibility; and every calculation/model assumption. This synthetic study is not an installation approval.

## WB-0 study decisions (Rev A)

These decisions close the concept-study questions only; they do not convert the assumptions into verified product requirements.

| Topic | Study decision | Boundary |
|---|---|---|
| Analysis basis | **Educational-only elementary elastic screening. No governing design standard selected.** | No code compliance, capacity approval, or safe-use conclusion. A jurisdiction and application are unavailable, so no standard is declared applicable. |
| Plate width | Retain the assumed 100 mm width. | Parameterized study value; not confirmed by an equipment or site interface. |
| Wall-hole pattern | Retain four Ø9 mm holes at Y=±35 mm and Z=25/135 mm (nominal M8 clearance concept). | Geometric assumption only; no anchor, edge-distance, substrate, or capacity validation. |
| Equipment interface | Retain four Ø6.5 mm holes at X=118/168 mm and Y=±25 mm (nominal M6 clearance concept). | No mating-product drawing or actual load distribution is supplied; compatibility and capacity are unverified. |
| Gussets | Retain two 8 mm webs at Y=±15 mm with the provisional triangular profile. | Study geometry; strength, buckling, stress concentrations, and load sharing are not verified. |
| Material properties | Use NIST typical wrought 6061-T6/T651 reference values only for illustrative elastic calculations. | Not a product-form guarantee, design allowable, or material certificate. Certified plate strength cannot be inferred. |
| Fabrication route | Conceptually model a one-piece CNC-machined 6061-T6 billet part, with no weld or separate gusset joint. | Process feasibility, stock/product form, internal radii, tolerances, material certification, finish, and inspection remain unapproved. No fabrication release. |
| Wall and anchors | Keep wall/anchor capacity explicitly **out of scope**. | Substrate, anchor product, embedment, installation, and manufacturer data are absent. Fastener reactions are demand estimates only. |

The decisions above are recorded in [docs/provisional-bracket-spec.md](provisional-bracket-spec.md), the calculation report, the study drawing, and the review/verification records. Reopen them if any real installation or production use is proposed.
