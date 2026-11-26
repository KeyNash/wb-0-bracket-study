"""Generate the WB-0 FreeCAD concept if FreeCAD is installed.

Run with: FreeCADCmd cad/wb0_freecad.py
Without FreeCAD, run cad/wb0_geometry_report.py for a parameter/geometry report.
"""

import os
import json
import sys

PARAMETERS = {
    "unit_system": "mm-N-MPa",
    "wall_plate_thickness": 8.0,
    "wall_plate_width": 100.0,
    "wall_plate_height": 160.0,
    "arm_length": 172.0,
    "arm_thickness": 8.0,
    "arm_width": 100.0,
    "arm_z_bottom": 72.0,
    "gusset_width": 8.0,
    "gusset_y_centres": [-15.0, 15.0],
    "gusset_x_root": 8.0,
    "gusset_x_tip": 160.0,
    "gusset_z_root": 16.0,
    "gusset_z_shoulder": 72.0,
    "wall_hole_diameter": 9.0,
    "wall_hole_y": [-35.0, 35.0],
    "wall_hole_z": [25.0, 135.0],
    "equipment_hole_diameter": 6.5,
    "equipment_hole_x": [118.0, 168.0],
    "equipment_hole_y": [-25.0, 25.0],
}


def write_parameters(root):
    path = os.path.join(root, "exports", "wb0_parameters.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(PARAMETERS, handle, indent=2)


def cylindrical_hole_faces(shape, radius, axis, tolerance=1e-4):
    """Return cylindrical faces matching a hole radius and axis direction."""
    import FreeCAD as App

    faces = []
    expected_axis = App.Vector(*axis)
    for face in shape.Faces:
        surface = getattr(face, "Surface", None)
        if surface is None or not hasattr(surface, "Radius") or not hasattr(surface, "Axis"):
            continue
        if abs(surface.Radius - radius) > tolerance:
            continue
        if abs(abs(surface.Axis.dot(expected_axis)) - 1.0) > tolerance:
            continue
        faces.append(face)
    return faces


def verify_holes(shape, p):
    """Verify expected hole diameters, axes, and centre coordinates on the B-rep."""
    import FreeCAD as App

    wall = cylindrical_hole_faces(
        shape, p["wall_hole_diameter"] / 2.0, (1.0, 0.0, 0.0)
    )
    equipment = cylindrical_hole_faces(
        shape, p["equipment_hole_diameter"] / 2.0, (0.0, 0.0, 1.0)
    )
    expected_wall = [(0.0, y, z) for y in p["wall_hole_y"] for z in p["wall_hole_z"]]
    expected_equipment = [
        (x, y, p["arm_z_bottom"])
        for x in p["equipment_hole_x"]
        for y in p["equipment_hole_y"]
    ]

    def unique_faces(actual, coordinates):
        unique = []
        for face in actual:
            centre = face.Surface.Center
            point = tuple(centre[index] for index in coordinates)
            if not any(
                sum((value - prior_value) ** 2 for value, prior_value in zip(point, prior)) ** 0.5 <= 1e-3
                for prior in unique
            ):
                unique.append(point)
        return unique

    def matches(actual, expected, coordinates, axis_index, axis_start, axis_end):
        actual_points = unique_faces(actual, coordinates)
        expected_points = [tuple(point[index] for index in coordinates) for point in expected]
        if len(actual_points) != len(expected_points) or not all(
            any(
                sum((value - target_value) ** 2 for value, target_value in zip(point, target)) ** 0.5 <= 1e-3
                for point in actual_points
            )
            for target in expected_points
        ):
            return False

        # A cylindrical face at the correct centre is not enough: prove its
        # trimmed B-rep bounds span the entire plate thickness on the hole axis.
        for face in actual:
            bounds = face.BoundBox
            axis_min = (bounds.XMin, bounds.YMin, bounds.ZMin)[axis_index]
            axis_max = (bounds.XMax, bounds.YMax, bounds.ZMax)[axis_index]
            if abs(axis_min - axis_start) > 1e-3 or abs(axis_max - axis_end) > 1e-3:
                return False
        return True

    if not matches(wall, expected_wall, (1, 2), 0, 0.0, p["wall_plate_thickness"]):
        raise RuntimeError(
            f"Wall-hole B-rep check failed: found {len(unique_faces(wall, (1, 2)))} expected {len(expected_wall)} "
            "or hole does not span the wall-plate thickness"
        )
    if not matches(
        equipment,
        expected_equipment,
        (0, 1),
        2,
        p["arm_z_bottom"],
        p["arm_z_bottom"] + p["arm_thickness"],
    ):
        raise RuntimeError(
            f"Equipment-hole B-rep check failed: found {len(unique_faces(equipment, (0, 1)))} "
            f"expected {len(expected_equipment)} or hole does not span the arm thickness"
        )
    return len(unique_faces(wall, (1, 2))), len(unique_faces(equipment, (0, 1)))


def main():
    try:
        import FreeCAD as App
        import Part
    except ImportError as exc:
        print("FREECAD_UNAVAILABLE: " + str(exc))
        return 2

    p = PARAMETERS
    doc = App.newDocument("WB0_Bracket")

    backplate = Part.makeBox(p["wall_plate_thickness"], p["wall_plate_width"], p["wall_plate_height"])
    backplate.translate(App.Vector(0.0, -p["wall_plate_width"] / 2.0, 0.0))

    arm = Part.makeBox(p["arm_length"], p["arm_width"], p["arm_thickness"])
    arm.translate(App.Vector(p["wall_plate_thickness"], -p["arm_width"] / 2.0, p["arm_z_bottom"]))

    gussets = []
    for yc in p["gusset_y_centres"]:
        wire = Part.makePolygon([
            App.Vector(p["gusset_x_root"], yc - p["gusset_width"] / 2.0, p["gusset_z_root"]),
            App.Vector(p["gusset_x_tip"], yc - p["gusset_width"] / 2.0, p["gusset_z_shoulder"]),
            App.Vector(p["gusset_x_root"], yc - p["gusset_width"] / 2.0, p["gusset_z_shoulder"]),
            App.Vector(p["gusset_x_root"], yc - p["gusset_width"] / 2.0, p["gusset_z_root"]),
        ])
        profile = Part.Face(wire)
        gusset = profile.extrude(App.Vector(0.0, p["gusset_width"], 0.0))
        gussets.append(gusset)

    shape = backplate.fuse(arm)
    for gusset in gussets:
        shape = shape.fuse(gusset)

    for y in p["wall_hole_y"]:
        for z in p["wall_hole_z"]:
            cutter = Part.makeCylinder(p["wall_hole_diameter"] / 2.0, p["wall_plate_thickness"] + 2.0)
            # +90 degrees maps the cylinder's +Z axis onto +X; the cutter spans
            # X=-1..9 and therefore passes fully through the X=0..8 backplate.
            cutter.rotate(App.Vector(0.0, 0.0, 0.0), App.Vector(0.0, 1.0, 0.0), 90.0)
            cutter.translate(App.Vector(-1.0, y, z))
            shape = shape.cut(cutter)

    for x in p["equipment_hole_x"]:
        for y in p["equipment_hole_y"]:
            cutter = Part.makeCylinder(p["equipment_hole_diameter"] / 2.0, p["arm_thickness"] + 2.0)
            cutter.translate(App.Vector(x, y, p["arm_z_bottom"] - 1.0))
            shape = shape.cut(cutter)

    if shape.isNull() or shape.Volume <= 0.0:
        raise RuntimeError("Generated bracket shape is null or has non-positive volume")
    if not shape.isValid():
        raise RuntimeError("Generated bracket shape is invalid")
    if len(shape.Solids) != 1:
        raise RuntimeError(f"Expected one fused solid, found {len(shape.Solids)}")
    wall_hole_count, equipment_hole_count = verify_holes(shape, p)

    obj = doc.addObject("Part::Feature", "WB0_Bracket")
    obj.Shape = shape
    doc.recompute()

    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    write_parameters(root)
    fcstd = os.path.join(root, "cad", "WB0_Bracket.FCStd")
    step = os.path.join(root, "exports", "WB0_Bracket.step")
    doc.saveAs(fcstd)
    Part.export([obj], step)

    # Round-trip the actual STEP file in a separate document and compare B-rep
    # validity, solid count, volume, and hole features instead of trusting export.
    import Import
    roundtrip_doc = App.newDocument("WB0_STEP_RoundTrip")
    Import.insert(step, roundtrip_doc.Name)
    roundtrip_shapes = [item.Shape for item in roundtrip_doc.Objects if hasattr(item, "Shape")]
    if not roundtrip_shapes:
        raise RuntimeError("STEP round-trip produced no shape objects")
    roundtrip_shape = roundtrip_shapes[0]
    for item_shape in roundtrip_shapes[1:]:
        roundtrip_shape = roundtrip_shape.fuse(item_shape)
    if roundtrip_shape.isNull() or not roundtrip_shape.isValid() or len(roundtrip_shape.Solids) != 1:
        raise RuntimeError("STEP round-trip shape is null, invalid, or not one solid")
    volume_relative_error = abs(roundtrip_shape.Volume - shape.Volume) / shape.Volume
    if volume_relative_error > 1e-6:
        raise RuntimeError(f"STEP round-trip volume mismatch: relative error {volume_relative_error:.3g}")
    roundtrip_wall_count, roundtrip_equipment_count = verify_holes(roundtrip_shape, p)

    report = {
        "status": "generated",
        "freecad_volume_mm3": round(shape.Volume, 3),
        "shape_valid": shape.isValid(),
        "solid_count": len(shape.Solids),
        "connected_solid_count": len(shape.Solids),
        "wall_hole_count": wall_hole_count,
        "equipment_hole_count": equipment_hole_count,
        "step_round_trip": {
            "validated": True,
            "shape_valid": roundtrip_shape.isValid(),
            "solid_count": len(roundtrip_shape.Solids),
            "wall_hole_count": roundtrip_wall_count,
            "equipment_hole_count": roundtrip_equipment_count,
            "volume_mm3": round(roundtrip_shape.Volume, 3),
            "relative_volume_error": volume_relative_error,
        },
        "native_document": fcstd,
        "step_export": step,
        "limitations": ["Educational concept only", "No wall/anchor capacity established", "No manufacturing joint strength established"],
    }
    with open(os.path.join(root, "exports", "wb0_cad_report.json"), "w", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2)
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
