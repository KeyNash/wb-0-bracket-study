"""Educational-only analytical screening for the WB-0 bracket concept.

No values produced here are design allowables, certified capacities, or approval.
"""

from pathlib import Path
import json

G = 9.80665
MASS_KG = 15.0
LOAD_FACTOR = 2.0
WALL_DATUM_PROJECTION_MM = 180.0
BACKPLATE_THICKNESS_MM = 8.0
ARM_LENGTH_MM = 172.0
ARM_WIDTH_MM = 100.0
ARM_THICKNESS_MM = 8.0
VERTICAL_ROW_SPACING_M = 0.110
TYPICAL_6061_T6_YIELD_MPA = 276.0
TYPICAL_6061_T6_MODULUS_MPA = 68_900.0
WALL_HOLE_DIA_MM = 9.0
EQUIPMENT_HOLE_DIA_MM = 6.5


def main() -> None:
    service_load_n = MASS_KG * G
    factored_load_n = service_load_n * LOAD_FACTOR
    wall_projection_m = WALL_DATUM_PROJECTION_MM / 1000.0
    arm_length_m = ARM_LENGTH_MM / 1000.0
    service_moment_nm = service_load_n * wall_projection_m
    factored_moment_nm = factored_load_n * wall_projection_m
    root_factored_moment_nm = factored_load_n * arm_length_m
    row_couple_n = factored_moment_nm / VERTICAL_ROW_SPACING_M
    tension_per_upper_fastener_n = row_couple_n / 2.0
    shear_per_fastener_n = factored_load_n / 4.0

    arm_second_moment_mm4 = ARM_WIDTH_MM * ARM_THICKNESS_MM**3 / 12.0
    arm_section_modulus_mm3 = ARM_WIDTH_MM * ARM_THICKNESS_MM**2 / 6.0
    root_bending_stress_mpa = root_factored_moment_nm * 1000.0 / arm_section_modulus_mm3
    arm_shear_area_mm2 = ARM_WIDTH_MM * ARM_THICKNESS_MM
    arm_average_shear_mpa = factored_load_n / arm_shear_area_mm2
    arm_max_rectangular_shear_mpa = 1.5 * arm_average_shear_mpa
    arm_von_mises_screen_mpa = (
        root_bending_stress_mpa**2 + 3.0 * arm_max_rectangular_shear_mpa**2
    ) ** 0.5
    material_ratio = TYPICAL_6061_T6_YIELD_MPA / arm_von_mises_screen_mpa
    service_deflection_mm = (
        service_load_n * ARM_LENGTH_MM**3
        / (3.0 * TYPICAL_6061_T6_MODULUS_MPA * arm_second_moment_mm4)
    )
    factored_deflection_mm = service_deflection_mm * LOAD_FACTOR

    perforated_sections = []
    for x_mm in (118.0, 168.0):
        net_width_mm = ARM_WIDTH_MM - 2.0 * EQUIPMENT_HOLE_DIA_MM
        net_i_mm4 = net_width_mm * ARM_THICKNESS_MM**3 / 12.0
        net_s_mm3 = net_width_mm * ARM_THICKNESS_MM**2 / 6.0
        lever_m = (WALL_DATUM_PROJECTION_MM - x_mm) / 1000.0
        moment_nm = factored_load_n * lever_m
        perforated_sections.append({
            "x_mm": x_mm,
            "net_width_mm_ignoring_stress_concentration": net_width_mm,
            "second_moment_mm4": round(net_i_mm4, 2),
            "section_modulus_mm3": round(net_s_mm3, 2),
            "factored_bending_moment_nm": round(moment_nm, 3),
            "nominal_net_section_bending_stress_mpa": round(moment_nm * 1000.0 / net_s_mm3, 3),
        })

    edge_margins = {
        "wall_hole_minimum_side_edge_mm": 100.0 / 2.0 - 35.0 - WALL_HOLE_DIA_MM / 2.0,
        "wall_hole_minimum_vertical_edge_mm": 25.0 - WALL_HOLE_DIA_MM / 2.0,
        "wall_hole_vertical_row_spacing_mm": 110.0,
        "equipment_hole_side_edge_mm": ARM_WIDTH_MM / 2.0 - 25.0 - EQUIPMENT_HOLE_DIA_MM / 2.0,
        "equipment_hole_tip_edge_mm": WALL_DATUM_PROJECTION_MM - 168.0 - EQUIPMENT_HOLE_DIA_MM / 2.0,
        "equipment_hole_root_edge_mm": 118.0 - EQUIPMENT_HOLE_DIA_MM / 2.0 - BACKPLATE_THICKNESS_MM,
    }

    results = {
        "status": "educational screening only - not for fabrication or installation",
        "analysis_basis": "No governing design standard selected; elementary elastic mechanics only, not a code design.",
        "inputs": {
            "gravity_m_s2": G,
            "mass_kg": MASS_KG,
            "load_factor": LOAD_FACTOR,
            "load_factor_interpretation": "multiplier on assumed service gravity load only",
            "wall_datum_projection_mm": WALL_DATUM_PROJECTION_MM,
            "isolated_arm_span_mm": ARM_LENGTH_MM,
            "vertical_fastener_row_spacing_m": VERTICAL_ROW_SPACING_M,
            "material_basis": "NIST typical wrought 6061-T6/T651 reference values; not guaranteed minima or allowables",
            "typical_6061_T6_yield_mpa": TYPICAL_6061_T6_YIELD_MPA,
            "typical_6061_T6_modulus_mpa": TYPICAL_6061_T6_MODULUS_MPA,
        },
        "loads": {
            "service_gravity_load_n": round(service_load_n, 2),
            "factored_gravity_load_n": round(factored_load_n, 2),
            "service_moment_at_wall_datum_nm": round(service_moment_nm, 3),
            "factored_moment_at_wall_datum_nm": round(factored_moment_nm, 3),
            "factored_arm_root_moment_at_x8_nm": round(root_factored_moment_nm, 3),
        },
        "isolated_arm_elastic_screen": {
            "idealization": "Unreinforced 100 x 8 mm cantilever fixed at X=8 mm; gusset stiffness and joint behavior omitted.",
            "second_moment_mm4": round(arm_second_moment_mm4, 2),
            "section_modulus_mm3": round(arm_section_modulus_mm3, 2),
            "factored_root_bending_stress_mpa": round(root_bending_stress_mpa, 3),
            "average_shear_stress_mpa": round(arm_average_shear_mpa, 3),
            "maximum_rectangular_beam_shear_stress_mpa": round(arm_max_rectangular_shear_mpa, 3),
            "combined_von_mises_screen_mpa": round(arm_von_mises_screen_mpa, 3),
            "typical_yield_to_screen_stress_ratio": round(material_ratio, 3),
            "ratio_is_not_a_design_factor_or_reserve": True,
            "service_tip_deflection_mm": round(service_deflection_mm, 3),
            "factored_elastic_tip_deflection_mm": round(factored_deflection_mm, 3),
            "deflection_acceptance_limit": "not specified; no pass/fail conclusion",
        },
        "equipment_hole_net_section_screens": perforated_sections,
        "geometric_edge_margins_mm_not_capacity_checks": edge_margins,
        "idealized_wall_fastener_demands": {
            "model": "rigid symmetric plate; equal sharing at the assumed four-point pattern",
            "row_couple_n": round(row_couple_n, 2),
            "upper_fastener_tension_demand_each_n": round(tension_per_upper_fastener_n, 2),
            "direct_vertical_shear_demand_each_n": round(shear_per_fastener_n, 2),
            "capacity_status": "out of scope; no anchor, fastener grade/product, wall substrate, or installation definition",
        },
        "failure_mode_register": [
            {
                "mode": "isolated arm gross-section elastic bending and shear",
                "status": "screened by beam idealization only; no capacity approval",
                "remaining_inputs": ["certified product-form properties", "validated boundary/load path", "allowable deflection criterion"],
            },
            {
                "mode": "equipment-hole net-section nominal bending",
                "status": "screened at hole stations without notch factor; local strength not established",
                "remaining_inputs": ["local stress concentration analysis", "actual interface/contact loads", "certified material properties"],
            },
            {
                "mode": "backplate bending, prying, and local deformation",
                "status": "not checked; wall/anchor restraint and contact unavailable",
                "remaining_inputs": ["anchor layout and stiffness", "wall/contact conditions", "plate/washer details", "design basis"],
            },
            {
                "mode": "gusset yielding, buckling, and load transfer",
                "status": "not checked; load sharing and manufactured continuity are not established",
                "remaining_inputs": ["validated gusset load path", "local radii and geometry", "material minimums", "process/joint details"],
            },
            {
                "mode": "M8 fastener/anchor tension, shear, interaction, pull-out, and breakout",
                "status": "demand only; product, substrate, embedment, and installation absent",
                "remaining_inputs": ["anchor/fastener manufacturer and grade", "wall substrate", "embedment and edge distances", "installation specification"],
            },
            {
                "mode": "wall-hole bearing, tear-out, and block failure",
                "status": "not checked; no applicable standard or certified properties selected",
                "remaining_inputs": ["selected design standard", "certified plate properties", "fastener bearing/contact geometry", "load distribution"],
            },
            {
                "mode": "M6 equipment-interface bearing, slip, and fastener failure",
                "status": "not checked; mating interface and load distribution absent",
                "remaining_inputs": ["mating equipment drawing", "fastener grade and engagement", "contact/friction conditions", "interface load distribution"],
            },
            {
                "mode": "fatigue, impact, vibration, lateral, or eccentric load",
                "status": "out of scope; load spectrum not defined",
                "remaining_inputs": ["load spectrum and duty cycle", "environment", "design life", "selected fatigue method"],
            },
            {
                "mode": "serviceability",
                "status": "elastic estimate reported; acceptance limit not specified",
                "remaining_inputs": ["deflection/rotation limit", "supported equipment tolerance", "actual stiffness and support conditions"],
            },
            {
                "mode": "manufacturing defects/material variability",
                "status": "not checked; no certified material or inspection plan",
                "remaining_inputs": ["purchase specification and mill certificate", "manufacturing tolerances", "inspection/acceptance plan"],
            },
        ],
        "limitations": [
            "Typical handbook properties are not guaranteed minima or a material certificate.",
            "The factor 2.0 is not a material factor or code load factor.",
            "The isolated arm calculation omits gusset stiffness and is not asserted conservative for the fused structure.",
            "No design standard, design allowable, code compliance, or certified capacity is claimed.",
            "Wall, anchor, interface, fatigue, stress-concentration, fabrication, and physical-test capacities are unverified.",
        ],
    }

    output_dir = Path(__file__).resolve().parent
    (output_dir / "wb0_calculation.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")

    md = [
        "# WB-0 Educational Analytical Screening",
        "",
        "**Educational synthetic case only; not a code check, certified design, fabrication release, or installation approval. No governing structural design standard is selected.**",
        "",
        "## Basis and load case",
        "",
        f"- Assumed service load: $W = 15 \\times 9.80665 = {service_load_n:.2f}$ N",
        f"- Study load: $P = 2.0W = {factored_load_n:.2f}$ N; 2.0 is only a multiplier, not a material factor.",
        f"- Wall-datum moment at $X=0$: service {service_moment_nm:.3f} N m; study {factored_moment_nm:.3f} N m.",
        f"- Isolated-arm root at $X=8$ mm: study moment {root_factored_moment_nm:.3f} N m, span 172 mm.",
        "- Material screen uses typical NIST wrought 6061-T6/T651 reference values (276 MPa yield, 68.9 GPa modulus), not guaranteed minima, a certificate, or design allowables.",
        "",
        "## Isolated arm elastic screen",
        "",
        "Unreinforced 100 x 8 mm rectangular cantilever; gusset stiffness, joint behavior, local effects, and support compliance omitted.",
        f"- $I = {arm_second_moment_mm4:.2f}$ mm^4; $S = {arm_section_modulus_mm3:.2f}$ mm^3.",
        f"- Nominal root bending stress: {root_bending_stress_mpa:.3f} MPa.",
        f"- Average / maximum rectangular-beam shear: {arm_average_shear_mpa:.3f} / {arm_max_rectangular_shear_mpa:.3f} MPa.",
        f"- Combined elastic von Mises screen: {arm_von_mises_screen_mpa:.3f} MPa; typical-yield/stress ratio {material_ratio:.3f}, **not** a design factor or reserve.",
        f"- Cantilever tip deflection: service {service_deflection_mm:.3f} mm; study-load elastic estimate {factored_deflection_mm:.3f} mm. No acceptance criterion is specified.",
        "- This isolated beam result is not claimed conservative for the gusseted fused geometry.",
        "",
        "## Equipment-hole net-section screen",
        "",
    ]
    for section in perforated_sections:
        md.append(
            f"- $X={section['x_mm']:.0f}$ mm: net width {section['net_width_mm_ignoring_stress_concentration']:.1f} mm, study moment {section['factored_bending_moment_nm']:.3f} N m, nominal stress {section['nominal_net_section_bending_stress_mpa']:.3f} MPa. Hole stress concentration, bearing, tear-out, and load transfer are excluded."
        )
    md.extend([
        "",
        "## Wall-fastener demand estimate (not a capacity check)",
        "",
        f"- Rigid symmetric group estimate: row couple {row_couple_n:.2f} N; upper-fastener tension {tension_per_upper_fastener_n:.2f} N each; direct vertical shear {shear_per_fastener_n:.2f} N each.",
        "- Anchor/fastener/wall capacity is explicitly out of scope because product, grade, substrate, embedment, edge distance, and installation are not defined.",
        "- Geometry-only edge margins are listed in the JSON file and do not imply acceptance.",
        "",
        "## Failure-mode disposition",
        "",
        "Typical handbook values support only illustrative elastic calculations here; they do not establish guaranteed plate strength. No failure mode is represented as a certified design-capacity pass. The table identifies the work and evidence still needed to close each mode; wall/anchor capacity remains explicitly out of scope.",
        "",
        "| Failure mode | Current disposition | Remaining inputs/checks |",
        "|---|---|---|",
    ])
    for mode in results["failure_mode_register"]:
        remaining = "; ".join(mode["remaining_inputs"])
        md.append(f"| {mode['mode']} | {mode['status']} | {remaining} |")
    (output_dir / "wb0_calculation.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
