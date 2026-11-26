# WB-0 Educational Analytical Screening

**Educational synthetic case only; not a code check, certified design, fabrication release, or installation approval. No governing structural design standard is selected.**

## Basis and load case

- Assumed service load: $W = 15 \times 9.80665 = 147.10$ N
- Study load: $P = 2.0W = 294.20$ N; 2.0 is only a multiplier, not a material factor.
- Wall-datum moment at $X=0$: service 26.478 N m; study 52.956 N m.
- Isolated-arm root at $X=8$ mm: study moment 50.602 N m, span 172 mm.
- Material screen uses typical NIST wrought 6061-T6/T651 reference values (276 MPa yield, 68.9 GPa modulus), not guaranteed minima, a certificate, or design allowables.

## Isolated arm elastic screen

Unreinforced 100 x 8 mm rectangular cantilever; gusset stiffness, joint behavior, local effects, and support compliance omitted.
- $I = 4266.67$ mm^4; $S = 1066.67$ mm^3.
- Nominal root bending stress: 47.440 MPa.
- Average / maximum rectangular-beam shear: 0.368 / 0.552 MPa.
- Combined elastic von Mises screen: 47.449 MPa; typical-yield/stress ratio 5.817, **not** a design factor or reserve.
- Cantilever tip deflection: service 0.849 mm; study-load elastic estimate 1.697 mm. No acceptance criterion is specified.
- This isolated beam result is not claimed conservative for the gusseted fused geometry.

## Equipment-hole net-section screen

- $X=118$ mm: net width 87.0 mm, study moment 18.240 N m, nominal stress 19.656 MPa. Hole stress concentration, bearing, tear-out, and load transfer are excluded.
- $X=168$ mm: net width 87.0 mm, study moment 3.530 N m, nominal stress 3.804 MPa. Hole stress concentration, bearing, tear-out, and load transfer are excluded.

## Wall-fastener demand estimate (not a capacity check)

- Rigid symmetric group estimate: row couple 481.42 N; upper-fastener tension 240.71 N each; direct vertical shear 73.55 N each.
- Anchor/fastener/wall capacity is explicitly out of scope because product, grade, substrate, embedment, edge distance, and installation are not defined.
- Geometry-only edge margins are listed in the JSON file and do not imply acceptance.

## Failure-mode disposition

Typical handbook values support only illustrative elastic calculations here; they do not establish guaranteed plate strength. No failure mode is represented as a certified design-capacity pass. The table identifies the work and evidence still needed to close each mode; wall/anchor capacity remains explicitly out of scope.

| Failure mode | Current disposition | Remaining inputs/checks |
|---|---|---|
| isolated arm gross-section elastic bending and shear | screened by beam idealization only; no capacity approval | certified product-form properties; validated boundary/load path; allowable deflection criterion |
| equipment-hole net-section nominal bending | screened at hole stations without notch factor; local strength not established | local stress concentration analysis; actual interface/contact loads; certified material properties |
| backplate bending, prying, and local deformation | not checked; wall/anchor restraint and contact unavailable | anchor layout and stiffness; wall/contact conditions; plate/washer details; design basis |
| gusset yielding, buckling, and load transfer | not checked; load sharing and manufactured continuity are not established | validated gusset load path; local radii and geometry; material minimums; process/joint details |
| M8 fastener/anchor tension, shear, interaction, pull-out, and breakout | demand only; product, substrate, embedment, and installation absent | anchor/fastener manufacturer and grade; wall substrate; embedment and edge distances; installation specification |
| wall-hole bearing, tear-out, and block failure | not checked; no applicable standard or certified properties selected | selected design standard; certified plate properties; fastener bearing/contact geometry; load distribution |
| M6 equipment-interface bearing, slip, and fastener failure | not checked; mating interface and load distribution absent | mating equipment drawing; fastener grade and engagement; contact/friction conditions; interface load distribution |
| fatigue, impact, vibration, lateral, or eccentric load | out of scope; load spectrum not defined | load spectrum and duty cycle; environment; design life; selected fatigue method |
| serviceability | elastic estimate reported; acceptance limit not specified | deflection/rotation limit; supported equipment tolerance; actual stiffness and support conditions |
| manufacturing defects/material variability | not checked; no certified material or inspection plan | purchase specification and mill certificate; manufacturing tolerances; inspection/acceptance plan |
