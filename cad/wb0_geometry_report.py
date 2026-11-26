"""Runtime-independent WB-0 geometry and build report.

This report documents the concept and checks that no FreeCAD native document was claimed.
"""

from pathlib import Path
import json
import importlib.util

ROOT = Path(__file__).resolve().parents[1]

PARAMETERS = {
    "units": "mm",
    "backplate": {"x": [0.0, 8.0], "y": [-50.0, 50.0], "z": [0.0, 160.0]},
    "arm": {"x": [8.0, 180.0], "y": [-50.0, 50.0], "z": [72.0, 80.0]},
    "gussets": [{"y": -15.0, "width": 8.0}, {"y": 15.0, "width": 8.0}],
    "wall_holes": {"diameter": 9.0, "centres_y": [-35.0, 35.0], "centres_z": [25.0, 135.0]},
    "equipment_holes": {"diameter": 6.5, "centres_x": [118.0, 168.0], "centres_y": [-25.0, 25.0]},
}


def main():
    backplate_volume = 8.0 * 100.0 * 160.0
    arm_volume = 172.0 * 100.0 * 8.0
    gusset_profile_area = 0.5 * (160.0 - 8.0) * (72.0 - 16.0)
    gusset_volume_each = gusset_profile_area * 8.0
    nominal_volume_upper_bound = backplate_volume + arm_volume + 2.0 * gusset_volume_each

    freecad_available = importlib.util.find_spec("FreeCAD") is not None
    report = {
        "status": "geometry report only - native CAD not generated",
        "parameters": PARAMETERS,
        "counts": {
            "wall_holes": 4,
            "equipment_interface_holes": 4,
            "gusset_webs": 2,
        },
        "nominal_envelopes_mm3": {
            "backplate": backplate_volume,
            "arm": arm_volume,
            "gusset_each": gusset_volume_each,
            "additive_upper_bound_before_holes_or_fusions": nominal_volume_upper_bound,
        },
        "booleans": {
            "freecad_available": freecad_available,
            "shape_validated": False,
            "step_export_validated": False,
            "wall_hole_cutter_source_corrected": True,
            "wall_hole_cutter_native_result_verified": False,
        },
        "limitations": [
            "FreeCAD native geometry has not been generated or validated in this run.",
            "The volume is an additive upper bound, not a CAD volume.",
            "No fabrication, anchor, wall, or serviceability capacity is established.",
        ],
    }

    output = ROOT / "exports" / "wb0_geometry_report.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
