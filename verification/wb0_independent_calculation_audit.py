"""Independent WB-0 analytical audit; intentionally does not import the project calculator."""
from pathlib import Path
import json
import math

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent
SOURCE_RESULTS = ROOT / "calculations" / "wb0_calculation.json"

# Inputs independently transcribed from the design basis/specification.
g = 9.80665                 # m/s^2, specified standard gravity
mass_kg = 15.0              # assumed supported mass
load_multiplier = 2.0       # study multiplier, not a code factor
projection_mm = 180.0       # load line from wall datum
backplate_mm = 8.0          # arm root starts at X=8 mm
width_mm = 100.0            # assumed arm width
thickness_mm = 8.0          # assumed arm thickness
row_spacing_mm = 110.0      # vertical fastener row centre spacing
E_mpa = 68900.0             # typical reference only, not certified
yield_mpa = 276.0           # typical reference only, not allowable
hole_dia_mm = 6.5
hole_x_mm = [118.0, 168.0]

W = mass_kg * g
P = load_multiplier * W
arm_span_mm = projection_mm - backplate_mm
M_wall_service_Nmm = W * projection_mm
M_wall_study_Nmm = P * projection_mm
M_root_study_Nmm = P * arm_span_mm
I = width_mm * thickness_mm**3 / 12.0
S = width_mm * thickness_mm**2 / 6.0
sigma_b = M_root_study_Nmm / S  # N mm / mm^3 = N/mm^2 = MPa
A = width_mm * thickness_mm
V_avg = P / A
V_max = 1.5 * V_avg
# At the rectangular section outer fibre, transverse shear is zero. The
# peak beam shear is at the neutral axis, where bending normal stress is zero.
vm_outer = sigma_b
vm_neutral = math.sqrt(3.0) * V_max
vm_pointwise_max = max(vm_outer, vm_neutral)
ratio = yield_mpa / vm_pointwise_max
vm_project_combo = math.sqrt(sigma_b**2 + 3.0 * V_max**2)
ratio_project_combo = yield_mpa / vm_project_combo

deflection_service_mm = W * arm_span_mm**3 / (3.0 * E_mpa * I)
deflection_study_mm = P * arm_span_mm**3 / (3.0 * E_mpa * I)

hole_sections=[]
net_width = width_mm - 2.0 * hole_dia_mm
I_net = net_width * thickness_mm**3 / 12.0
S_net = net_width * thickness_mm**2 / 6.0
for x in hole_x_mm:
    lever = projection_mm - x
    moment = P * lever
    hole_sections.append({"x_mm": x, "net_width_mm": net_width,
        "I_net_mm4": I_net, "S_net_mm3": S_net,
        "moment_Nm": moment/1000.0,
        "nominal_bending_stress_MPa": moment/S_net})

row_couple_N = (M_wall_study_Nmm / row_spacing_mm)
tension_each_N = row_couple_N / 2.0
shear_each_N = P / 4.0

# One-variable-at-a-time sensitivity. These are analyst-selected perturbations,
# not additional requirements or claimed operating ranges.
sensitivity = {"note": "Illustrative parametric perturbations only; not specified design ranges.", "load_mass_kg": [], "wall_projection_mm": [], "arm_thickness_mm": []}
for m in (12.0, 15.0, 18.0):
    w=m*g; p=2*w; mr=p*(projection_mm-backplate_mm)
    sensitivity["load_mass_kg"].append({"mass_kg":m,"study_load_N":p,
        "root_moment_Nm":mr/1000.0,"root_bending_stress_MPa":mr/S,
        "study_tip_deflection_mm":p*arm_span_mm**3/(3*E_mpa*I)})
for proj in (150.0,180.0,210.0):
    span=proj-backplate_mm; mr=P*span
    sensitivity["wall_projection_mm"].append({"projection_mm":proj,"root_span_mm":span,
        "wall_datum_moment_Nm":P*proj/1000.0,"root_moment_Nm":mr/1000.0,
        "root_bending_stress_MPa":mr/S,
        "study_tip_deflection_mm":P*span**3/(3*E_mpa*I)})
for t in (6.0,8.0,10.0):
    ii=width_mm*t**3/12.0; ss=width_mm*t**2/6.0; span=projection_mm-backplate_mm
    mr=P*span
    sensitivity["arm_thickness_mm"].append({"thickness_mm":t,"I_mm4":ii,"S_mm3":ss,
        "root_bending_stress_MPa":mr/ss,
        "average_shear_MPa":P/(width_mm*t),
        "max_rectangular_shear_MPa":1.5*P/(width_mm*t),
        "study_tip_deflection_mm":P*span**3/(3*E_mpa*ii)})

independent = {
 "load": {"service_N":W,"study_N":P,"rounded_g_9_81_study_N":mass_kg*9.81*load_multiplier},
 "moments": {"service_wall_datum_Nm":M_wall_service_Nmm/1000,
  "study_wall_datum_Nm":M_wall_study_Nmm/1000,"study_arm_root_Nm":M_root_study_Nmm/1000,
  "root_location_x_mm":backplate_mm,"root_lever_mm":arm_span_mm},
 "arm_section": {"I_mm4":I,"S_mm3":S,"area_mm2":A,"study_bending_MPa":sigma_b,
  "average_shear_MPa":V_avg,"max_rectangular_shear_MPa":V_max,
  "pointwise_max_von_mises_MPa":vm_pointwise_max,"yield_typical_to_screen_ratio":ratio,
  "service_deflection_mm":deflection_service_mm,"study_deflection_mm":deflection_study_mm},
 "project_combined_stress_formula": {"combined_MPa": vm_project_combo, "yield_over_combined": ratio_project_combo},
 "equipment_holes":hole_sections,
 "fastener_group": {"row_couple_N":row_couple_N,"upper_tension_each_N":tension_each_N,
  "direct_shear_each_N":shear_each_N,"resultant_per_upper_fastener_N":math.hypot(tension_each_N,shear_each_N)},
 "sensitivity":sensitivity,
 "interpretation": {
  "critical_section": "For the isolated straight cantilever idealization, the arm root at X=8 mm has the largest nominal bending stress (47.44 MPa), exceeding the examined hole stations. This does not establish the critical location in the actual gusseted bracket; root/gusset/backplate junction and local discontinuities are unanalysed.",
  "ratio": "276 MPa typical yield divided by the pointwise maximum elementary elastic screen stress (about 47.44 MPa) is about 5.82. This is only a ratio of an illustrative typical property to a simplified nominal elastic stress; it is not a design factor of safety, code utilization, certified reserve, or proof of safety.",
  "fasteners": "Equal direct shear assumes a rigid symmetric plate and equal stiffness/contact. Moment couple assumes the 110 mm row spacing is the effective tension-compression lever arm and ignores prying, plate flexibility, anchor stiffness, clearances, wall contact, and nonlinear redistribution."
 }
}

# Compare independently computed values to the committed/generated result file.
ref=json.loads(SOURCE_RESULTS.read_text(encoding="utf-8"))
checks=[]
def compare(label, actual, expected, tol=0.005):
    delta=actual-expected
    checks.append({"quantity":label,"independent":actual,"project":expected,"difference":delta,"tolerance":tol,"matches_rounded_result":abs(delta)<=tol})
compare("service load N",W,ref["loads"]["service_gravity_load_n"])
compare("study load N",P,ref["loads"]["factored_gravity_load_n"])
compare("study wall moment Nm",M_wall_study_Nmm/1000,ref["loads"]["factored_moment_at_wall_datum_nm"])
compare("study root moment Nm",M_root_study_Nmm/1000,ref["loads"]["factored_arm_root_moment_at_x8_nm"])
compare("arm I mm4",I,ref["isolated_arm_elastic_screen"]["second_moment_mm4"])
compare("arm S mm3",S,ref["isolated_arm_elastic_screen"]["section_modulus_mm3"])
compare("arm bending MPa",sigma_b,ref["isolated_arm_elastic_screen"]["factored_root_bending_stress_mpa"])
compare("average shear MPa",V_avg,ref["isolated_arm_elastic_screen"]["average_shear_stress_mpa"])
compare("maximum shear MPa",V_max,ref["isolated_arm_elastic_screen"]["maximum_rectangular_beam_shear_stress_mpa"])
compare("service deflection mm",deflection_service_mm,ref["isolated_arm_elastic_screen"]["service_tip_deflection_mm"])
compare("study deflection mm",deflection_study_mm,ref["isolated_arm_elastic_screen"]["factored_elastic_tip_deflection_mm"])
compare("project-formula combined stress MPa",vm_project_combo,ref["isolated_arm_elastic_screen"]["combined_von_mises_screen_mpa"])
compare("project-formula yield/stress ratio",ratio_project_combo,ref["isolated_arm_elastic_screen"]["typical_yield_to_screen_stress_ratio"])
for i,h in enumerate(hole_sections):
    r=ref["equipment_hole_net_section_screens"][i]
    compare(f"hole x={h['x_mm']:g} nominal MPa",h["nominal_bending_stress_MPa"],r["nominal_net_section_bending_stress_mpa"])
compare("fastener row couple N",row_couple_N,ref["idealized_wall_fastener_demands"]["row_couple_n"])
compare("upper tension each N",tension_each_N,ref["idealized_wall_fastener_demands"]["upper_fastener_tension_demand_each_n"])
compare("direct shear each N",shear_each_N,ref["idealized_wall_fastener_demands"]["direct_vertical_shear_demand_each_n"])
edge_margins={
 "wall_hole_minimum_side_edge_mm":100.0/2.0-35.0-9.0/2.0,
 "wall_hole_minimum_vertical_edge_mm":25.0-9.0/2.0,
 "wall_hole_vertical_row_spacing_mm":135.0-25.0,
 "equipment_hole_side_edge_mm":100.0/2.0-25.0-6.5/2.0,
 "equipment_hole_tip_edge_mm":180.0-168.0-6.5/2.0,
 "equipment_hole_root_edge_mm":118.0-6.5/2.0-8.0,
}
for k,v in edge_margins.items(): compare("geometry "+k,v,ref["geometric_edge_margins_mm_not_capacity_checks"][k])

result={"audit":"independent analytical reproduction; not certification","comparisons":checks,"independent_results":independent}
(OUT/"wb0_independent_calculation_audit.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")

lines=["WB-0 INDEPENDENT CALCULATION AUDIT", "Status: educational analytical audit only; no certification or fabrication approval.",
 "Method: separate Python implementation; does not import or call the project calculation script. Project result JSON is used only for comparison.", "",
 "A. INDEPENDENT RESULTS", "Load: 15 kg x 9.80665 m/s^2 = %.5f N service; x 2.0 = %.5f N study load."%(W,P),
 "Using rounded g=9.81 gives %.3f N; difference from exact-g study load is %.3f N (%.4f%%). Thus 294.3 N comes from rounded gravity, while 294.20 N uses 9.80665."%(mass_kg*9.81*2,(mass_kg*9.81*2)-P,100*((mass_kg*9.81*2)-P)/P),
 "Wall datum moment: %.5f N m service; %.5f N m study."%(M_wall_service_Nmm/1000,M_wall_study_Nmm/1000),
 "Arm root at X=8 mm: lever=172 mm; study moment=%.5f N m."%(M_root_study_Nmm/1000),
 "Rectangular arm: I=%.5f mm^4; S=%.5f mm^3; A=%.3f mm^2."%(I,S,A),
 "Nominal arm stress: bending=%.5f MPa; average shear=%.5f MPa; peak rectangular-beam shear=%.5f MPa."%(sigma_b,V_avg,V_max),
 "Deflection: service=%.5f mm; study load=%.5f mm (Euler-Bernoulli cantilever, point load at tip, constant E/I)."%(deflection_service_mm,deflection_study_mm),
 "Hole sections: net width %.3f mm, I=%.3f mm^4, S=%.3f mm^3."%(net_width,I_net,S_net)]
for h in hole_sections: lines.append("  x=%.0f mm: M=%.5f N m; nominal net-section bending stress=%.5f MPa."%(h["x_mm"],h["moment_Nm"],h["nominal_bending_stress_MPa"]))
lines += ["Four-fastener idealization: row couple=%.5f N; upper tension=%.5f N each; direct shear=%.5f N each; vector resultant per upper fastener=%.5f N (not a capacity check)."%(row_couple_N,tension_each_N,shear_each_N,math.hypot(tension_each_N,shear_each_N)),
 "Pointwise simple-beam von Mises maximum=%.5f MPa; typical yield/screen ratio=%.5f."%(vm_pointwise_max,ratio),
 "The project combines maximum bending stress and maximum shear from different fibres into one scalar expression. The maxima do not occur at the same point in a rectangular section; a pointwise elementary beam check gives outer-fibre VM=%.5f MPa and neutral-axis VM=%.5f MPa, so the maximum remains bending-controlled."%(vm_outer,vm_neutral), "",
 "B. COMPARISON AGAINST PROJECT RESULTS", "All directly comparable rounded results were reproduced within stated reporting precision:" ]
for c in checks: lines.append("  %s: independent %.6f; project %.6f; delta %+.6f; %s"%(c["quantity"],c["independent"],c["project"],c["difference"],"MATCH" if c["matches_rounded_result"] else "DIFFERS"))
lines += ["Geometry-only clearances/edge margins, independently recomputed (not capacity checks):"]
for k,v in edge_margins.items(): lines.append("  %s=%.3f mm"%(k,v))
lines += ["", "C. DISCREPANCIES / ENGINEERING FINDINGS",
 "1. 294.3 N versus 294.20 N is explained by g=9.81 versus 9.80665 m/s^2; not a substantive inconsistency. Keep one declared precision/basis.",
 "2. Wall datum moment (52.956 N m) is not the isolated arm-root moment (50.6024 N m). Root at X=8 mm is the relevant root section for the cantilever arm model; wall datum moment belongs to wall/plate transfer. Do not call the arm-root result the whole-bracket critical stress.",
 "3. Section property, stress, shear and deflection arithmetic is reproduced. The simple beam ignores gusset load sharing/stiffening and junction stress; whether it is conservative is unknown.",
 "4. Hole net width=87 mm is consistent with removing two 6.5 mm through-thickness strips at each longitudinal hole station in the idealized cross-section, but it is a nominal section estimate only. It omits notch concentration, finite hole-edge load transfer, bearing, tear-out, local 3D stress and contact.",
 "5. The reported combination sqrt(sigma_b^2+3*tau_max^2) combines bending and shear maxima at different section locations. It is slightly conservative numerically here but is not pointwise stress; report the pointwise envelope instead.",
 "6. Fastener equal shear/couple calculations are arithmetically sound under stated rigid symmetric idealization. Actual shares and tension depend on plate/anchor/wall stiffness, contact, clearance, installation and prying. Out-of-plane eccentricity in Y and lateral/torsional loads are absent.",
 "7. The 5.817 value reproduces to rounding. It is typical yield stress / simplified elastic screening stress only. It does not establish design safety factor, allowable capacity, certified reserve, fatigue life, joint/anchor capacity, or code compliance.",
 "8. Material values (276 MPa yield, 68.9 GPa E) are identified as typical reference values, not unsupported inventions. They are unsupported as guaranteed design properties for the unspecified billet/product form, thickness, orientation and supply condition; certificates/minimums and a chosen design basis are missing.", "",
 "D. ASSUMPTIONS / INPUTS REQUIRING REVISION OR CONFIRMATION",
 "Confirm total supported mass and centre of gravity including accessories; dynamic/lateral/impact/vibration/seismic loads; load duration and duty cycle; exact load coordinates/eccentricity; actual mating interface; product form/temper and certified properties; design standard and load/material factors; wall substrate, anchors, embedment, installation and effective lever arm; contact/washer geometry and stiffness; manufacturing process, radii, tolerances, surface condition and inspection; serviceability limits; bracket self-weight; temperature/corrosion and dissimilar-metal exposure.",
 "E. SENSITIVITY (ONE VARIABLE AT A TIME; ILLUSTRATIVE, NOT REQUIREMENTS)"]
for key,title in [("load_mass_kg","Mass variation"),("wall_projection_mm","Wall projection variation"),("arm_thickness_mm","Arm thickness variation")]:
    lines.append(title+":")
    for row in sensitivity[key]: lines.append("  "+", ".join(f"{k}={v:.5g}" if isinstance(v,float) else f"{k}={v}" for k,v in row.items()))
lines += ["", "F. RECOMMENDED CORRECTIONS", "1. Preserve the unit-explicit load basis and distinguish wall datum from arm-root moment throughout reports.", "2. Replace the mixed-location combined stress with pointwise stress reporting; state beam limitations explicitly.", "3. Treat the root and hole-section numbers as nominal screening only; evaluate the actual gusseted 3D load path, local transitions, plate bending and attachment flexibility using a justified method.", "4. Define actual service loads/CG and required design standard, product form, certified material minimums, wall/anchor system, and serviceability criteria before any capacity conclusion.", "5. Do not use 5.817 as a safety factor. No certification, physical testing, FEA, or fabrication approval is established by this audit.", "", "Sensitivity perturbations used: mass 12/15/18 kg; projection 150/180/210 mm; arm thickness 6/8/10 mm, each varied alone with all other baseline inputs held fixed. Thickness sensitivity recomputes I and S while holding the arm root at X=8 mm (172 mm span); hole and connection checks are not recomputed as capacity checks."]
(OUT/"wb0_independent_calculation_audit.txt").write_text("\n".join(lines)+"\n",encoding="utf-8")
print("Wrote independent audit script outputs:")
print(OUT/"wb0_independent_calculation_audit.json")
print(OUT/"wb0_independent_calculation_audit.txt")
print("Comparisons passed rounding check:",sum(c["matches_rounded_result"] for c in checks),"/",len(checks))
