# WB-0 Decisions Register

This register records the project’s study decisions and their associated assumptions. Entries remain provisional unless explicitly verified; listing a decision does not make it a confirmed requirement.

Every entry is an explicit study assumption, not a measured fact. `Open` means it must be resolved or intentionally carried as a limitation before final verification.

| ID | Assumption or decision | Basis | Status / required action |
|---|---|---|---|
| A-01 | The 15 kg enclosure mass is a nominal design input. | Project brief | Open: confirm whether cables/accessories or contents add mass. |
| A-02 | A factor of 2.0 may be applied to the service gravity load. | Project brief | Open: confirm whether this is a load multiplier or another design factor; do not double count it. |
| A-03 | Gravity acts vertically downward. | Study load-case definition | Open: confirm if lateral, impact, vibration, or seismic loads are in scope. |
| A-04 | Study load resultant is at X=180 mm from wall datum X=0, Y=0. | Rev A study convention | Closed for calculation geometry only; actual supported-item CG is unverified. |
| A-05 | Backplate is Z=0..160 mm; 160 mm is its study height. | Rev A study convention | Closed for model only; site/equipment envelope is unverified. |
| A-06 | 6061-T6 is the intended nominal alloy/temper. | Project brief | Open: product form, certified minimum and design property basis remain unavailable. |
| A-07 | Backplate, arm and gussets are each 8 mm thick/width as defined in the concept geometry. | Project brief plus explicit study assumptions | Closed for study geometry only; thickness is not strength-validated. |
| A-08 | Four Ø9 mm holes at the specified locations represent nominal M8-clearance geometry. | Rev A study decision | Hole layout closed for model; actual fastener/anchor product, substrate and installation remain out of scope. |
| A-09 | The environment is indoor and dry. | Project brief | Open: define temperature range and dissimilar-metal contact/coating. |
| A-10 | Design life target is 10 years. | Project brief | Open: define duty cycle, load spectrum and inspection assumptions. |
| A-11 | No physical prototype test is part of this study. | Project instructions | Fixed: never report physical test results. |
| A-12 | CAD can be generated with FreeCAD Python. | Project instructions | Geometry study completed in FreeCAD 1.1.4: native document reopened and shape checks passed; STEP round trip checked. Structural, fit, manufacturing and spreadsheet-linked parametric validation remain open. |
| A-13 | No design code is selected for this synthetic case. | Rev A scope decision | Closed as educational-only; no code-level claim is allowed. |
| A-14 | Retain provisional M6-clearance interface and use a one-piece CNC-machining concept. | Rev A study decision | Closed for concept only; mating interface and manufacturing release details remain unresolved. |

## Rev A study dispositions

| ID | Decision | Status / boundary |
|---|---|---|
| D-01 | Retain 100 mm plate/arm width as a study assumption. | Closed for the model only; no fit requirement confirms it. |
| D-02 | Retain four Ø9 mm wall holes at Y=±35 mm, Z=25/135 mm. | Closed for the model only; nominal M8-clearance geometry, no anchor/wall capacity. |
| D-03 | Retain four Ø6.5 mm equipment holes at X=118/168 mm, Y=±25 mm. | Closed for the model only; nominal M6-clearance geometry, no mating product data. |
| D-04 | Retain two 8 mm gusset webs with the documented triangle profile. | Closed for geometry only; no structural load-sharing or buckling verification. |
| D-05 | Analysis basis is educational-only elastic screening; no governing standard selected. | Closed scope decision; no code compliance or strength approval. |
| D-06 | Fabrication concept is one-piece CNC machining from nominal 6061-T6 billet. | Concept only; material certification, production feasibility, tolerances, radii, finish and inspection are not approved. No fabrication release. |
| D-07 | Wall and anchor capacity are out of scope. | Explicit exclusion until substrate, anchor product, embedment, installation and relevant design basis are specified. |
| D-08 | Typical NIST 6061-T6/T651 properties are used only for illustrative elastic screening. | Typical values are neither guaranteed minima nor design allowables; no certified plate strength is established. |


## Phase 3 status note — 2026-11-26

This update supersedes only the earlier A-12 statement that FreeCAD/native/STEP checks were unavailable. See the Phase 3 geometry and native reopen reports. It does not change the open assumptions about strength, actual interfaces, material certification, wall/anchors, serviceability, manufacturing or physical testing.

