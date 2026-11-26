"""WB-0 Phase 3 parameter-driven assembly generator for FreeCAD 1.1.4.

Synthetic geometry study only. The native document keeps four editable component
objects and fixed assembly joints. The script PARAMETERS block is the geometry
source of truth; changing a value and rerunning rebuilds the output files.
"""
import json
import os

import FreeCAD as App
import Part

PARAMETERS = {
    "units": "mm",
    "backplate_thickness": 8.0,
    "backplate_width": 100.0,
    "backplate_height": 160.0,
    "arm_projection_from_wall_datum": 180.0,
    "arm_width": 100.0,
    "arm_thickness": 8.0,
    "arm_z_bottom": 72.0,
    "gusset_thickness_y": 8.0,
    "gusset_y_centres": [-15.0, 15.0],
    "gusset_vertices_xz": [[8.0, 16.0], [160.0, 72.0], [8.0, 72.0]],
    "wall_hole_diameter": 9.0,
    "wall_hole_y_centres": [-35.0, 35.0],
    "wall_hole_z_centres": [25.0, 135.0],
    "equipment_hole_diameter": 6.5,
    "equipment_hole_x_centres": [118.0, 168.0],
    "equipment_hole_y_centres": [-25.0, 25.0],
}

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def v(x, y, z):
    return App.Vector(float(x), float(y), float(z))


def make_backplate(p):
    t,w,h=p["backplate_thickness"],p["backplate_width"],p["backplate_height"]
    shape=Part.makeBox(t,w,h,v(0,-w/2,0))
    for y in p["wall_hole_y_centres"]:
        for z in p["wall_hole_z_centres"]:
            shape=shape.cut(Part.makeCylinder(p["wall_hole_diameter"]/2,t+2,v(-1,y,z),v(1,0,0)))
    return shape.removeSplitter()


def make_arm(p):
    span=p["arm_projection_from_wall_datum"]-p["backplate_thickness"]
    z0,t,w=p["arm_z_bottom"],p["arm_thickness"],p["arm_width"]
    shape=Part.makeBox(span,w,t,v(p["backplate_thickness"],-w/2,z0))
    for x in p["equipment_hole_x_centres"]:
        for y in p["equipment_hole_y_centres"]:
            shape=shape.cut(Part.makeCylinder(p["equipment_hole_diameter"]/2,t+2,v(x,y,z0-1),v(0,0,1)))
    return shape.removeSplitter()


def make_gusset(p,y_centre):
    pts=p["gusset_vertices_xz"]; y0=y_centre-p["gusset_thickness_y"]/2
    wire=Part.makePolygon([v(x,y0,z) for x,z in pts]+[v(pts[0][0],y0,pts[0][1])])
    return Part.Face(wire).extrude(v(0,p["gusset_thickness_y"],0)).removeSplitter()


def add_profile(body, name, label, placement, geometry):
    import Sketcher
    sketch = body.newObject("Sketcher::SketchObject", name)
    sketch.Label = label
    sketch.Placement = placement
    for item in geometry:
        if item[0] == "line":
            _, x1, y1, x2, y2 = item
            sketch.addGeometry(Part.LineSegment(v(x1,y1,0),v(x2,y2,0)), False)
        elif item[0] == "circle":
            _, x, y, radius = item
            sketch.addGeometry(Part.Circle(v(x,y,0),v(0,0,1),radius), False)
    return sketch


def rectangle_profile(x0,y0,x1,y1):
    return [("line",x0,y0,x1,y0),("line",x1,y0,x1,y1),("line",x1,y1,x0,y1),("line",x0,y1,x0,y0)]


def make_parametric_backplate(doc,p):
    body=doc.addObject("PartDesign::Body","MountingBackplate")
    body.Label="Vertical mounting backplate"
    rot=App.Rotation(v(1,1,1),120)  # sketch X/Y map to world Y/Z; normal maps to +X
    base=add_profile(body,"BackplateOutline","Backplate outline (editable sketch)",App.Placement(v(0,-p["backplate_width"]/2,0),rot),rectangle_profile(0,0,p["backplate_width"],p["backplate_height"]))
    pad=body.newObject("PartDesign::Pad","BackplatePad"); pad.Label="Backplate thickness pad"; pad.Profile=base; pad.Length=p["backplate_thickness"]
    doc.recompute(); base.Visibility=False
    holes=[]
    for y in p["wall_hole_y_centres"]:
        for z in p["wall_hole_z_centres"]:
            holes.append(("circle",y+p["backplate_width"]/2,z,p["wall_hole_diameter"]/2))
    hole_sketch=add_profile(body,"WallHoleLayout","Four wall mounting holes (editable sketch)",App.Placement(v(p["backplate_thickness"],-p["backplate_width"]/2,0),rot),holes)
    pocket=body.newObject("PartDesign::Pocket","WallMountingHoles"); pocket.Label="Wall mounting holes pocket"; pocket.Profile=hole_sketch; pocket.Length=p["backplate_thickness"]
    doc.recompute(); pad.Visibility=False; hole_sketch.Visibility=False
    body.Tip=pocket
    body.addProperty("App::PropertyLength","NominalThickness","Study parameters"); body.NominalThickness=p["backplate_thickness"]
    body.addProperty("App::PropertyLength","NominalWidth","Study parameters"); body.NominalWidth=p["backplate_width"]
    body.addProperty("App::PropertyLength","NominalHeight","Study parameters"); body.NominalHeight=p["backplate_height"]
    body.addProperty("App::PropertyString","GeometryBasis","WB-0"); body.GeometryBasis="Thickness/height from brief; width and hole layout provisional."
    return body,pocket


def make_parametric_arm(doc,p):
    body=doc.addObject("PartDesign::Body","SupportArm"); body.Label="Horizontal support arm"
    span=p["arm_projection_from_wall_datum"]-p["backplate_thickness"]
    x0=p["backplate_thickness"]; z0=p["arm_z_bottom"]; w=p["arm_width"]
    outline=add_profile(body,"ArmOutline","Arm outline (editable sketch)",App.Placement(v(0,0,z0),App.Rotation()),rectangle_profile(x0,-w/2,x0+span,w/2))
    pad=body.newObject("PartDesign::Pad","ArmPad"); pad.Label="Arm thickness pad"; pad.Profile=outline; pad.Length=p["arm_thickness"]
    doc.recompute(); outline.Visibility=False
    circles=[("circle",x,y,p["equipment_hole_diameter"]/2) for x in p["equipment_hole_x_centres"] for y in p["equipment_hole_y_centres"]]
    holes=add_profile(body,"EquipmentHoleLayout","Four equipment interface holes (editable sketch)",App.Placement(v(0,0,z0+p["arm_thickness"]),App.Rotation()),circles)
    pocket=body.newObject("PartDesign::Pocket","EquipmentHoles"); pocket.Label="Equipment interface holes pocket"; pocket.Profile=holes; pocket.Length=p["arm_thickness"]
    doc.recompute(); pad.Visibility=False; holes.Visibility=False; body.Tip=pocket
    body.addProperty("App::PropertyLength","NominalSpan","Study parameters"); body.NominalSpan=span
    body.addProperty("App::PropertyLength","NominalWidth","Study parameters"); body.NominalWidth=w
    body.addProperty("App::PropertyLength","NominalThickness","Study parameters"); body.NominalThickness=p["arm_thickness"]
    body.addProperty("App::PropertyString","GeometryBasis","WB-0"); body.GeometryBasis="Projection/thickness from study basis; width, height and equipment interface provisional."
    return body,pocket


def make_parametric_gusset(doc,p,index):
    yc=p["gusset_y_centres"][index]; thickness=p["gusset_thickness_y"]
    body=doc.addObject("PartDesign::Body",f"ReinforcingGusset{index+1}"); body.Label=f"Reinforcing gusset {index+1}"
    # Local sketch X/Y map to global X/Z; pad normal is -Y.
    rot=App.Rotation(v(1,0,0),90)
    placement=App.Placement(v(0,yc+thickness/2,0),rot)
    pts=p["gusset_vertices_xz"]
    lines=[("line",*pts[i],*pts[(i+1)%len(pts)]) for i in range(len(pts))]
    profile=add_profile(body,"GussetProfile","Gusset triangle (editable sketch)",placement,lines)
    pad=body.newObject("PartDesign::Pad","GussetPad"); pad.Label="Gusset thickness pad"; pad.Profile=profile; pad.Length=thickness
    doc.recompute(); profile.Visibility=False; body.Tip=pad
    body.addProperty("App::PropertyLength","NominalThickness","Study parameters"); body.NominalThickness=thickness
    body.addProperty("App::PropertyDistance","CentreY","Study parameters"); body.CentreY=yc
    body.addProperty("App::PropertyString","GeometryBasis","WB-0"); body.GeometryBasis="Gusset profile and placement provisional; no joint capacity implied."
    return body,pad


def axis_hole_centres(shape, radius, axis):
    found = []
    expected_axis = v(*axis)
    for face in shape.Faces:
        surf = getattr(face, "Surface", None)
        if surf is None or not hasattr(surf, "Radius") or not hasattr(surf, "Axis"):
            continue
        if abs(surf.Radius - radius) > 1e-5 or abs(abs(surf.Axis.dot(expected_axis)) - 1.0) > 1e-5:
            continue
        c = surf.Center
        if axis[0]:
            pt = (round(c.y, 5), round(c.z, 5))
        elif axis[2]:
            pt = (round(c.x, 5), round(c.y, 5))
        else:
            continue
        if pt not in found:
            found.append(pt)
    return sorted(found)


def check_centres(actual, expected, label):
    a = sorted((round(float(x), 5), round(float(y), 5)) for x, y in actual)
    e = sorted((round(float(x), 5), round(float(y), 5)) for x, y in expected)
    if a != e:
        raise RuntimeError(f"{label} hole centres mismatch: got {a}, expected {e}")
    return a


def global_bbox(shape):
    b = shape.BoundBox
    return {"xmin": b.XMin, "xmax": b.XMax, "ymin": b.YMin, "ymax": b.YMax, "zmin": b.ZMin, "zmax": b.ZMax}


def assert_bbox(shape, expected, label, tol=1e-5):
    actual = global_bbox(shape)
    for key, val in expected.items():
        if abs(actual[key] - val) > tol:
            raise RuntimeError(f"{label} bbox {key}: {actual[key]} != {val}")
    return actual


def make_fixed_joint(doc, joint_group, label, object1, object2, point):
    import JointObject
    joint = joint_group.newObject("App::FeaturePython", label.replace(" ", ""))
    joint.Label = label
    JointObject.Joint(joint, 0)  # Built-in Assembly fixed joint.
    joint.Detach1 = True
    joint.Detach2 = True
    joint.Reference1 = (object1, ["", ""])
    joint.Reference2 = (object2, ["", ""])
    connector = App.Placement(v(*point), App.Rotation())
    joint.Placement1 = object1.Placement.inverse() * connector
    joint.Placement2 = object2.Placement.inverse() * connector
    return joint


def count_solids(shape):
    return len(shape.Solids)


def screenshot_if_gui(output_dir):
    if not App.GuiUp:
        return {}
    try:
        import FreeCADGui as Gui
        active_doc = Gui.activeDocument()
        if active_doc is None:
            return {}
        view = active_doc.activeView()
        if view is None:
            return {}
        Gui.activateWorkbench("AssemblyWorkbench")
        screenshots={}
        for name,method in (("isometric",view.viewAxonometric),("front",view.viewFront),("top",view.viewTop),("underside",view.viewBottom)):
            method()
            view.fitAll()
            path=os.path.join(output_dir,f"wb0_phase3_assembly_{name}.png")
            view.saveImage(path,1800,1350,"Current")
            screenshots[name]=path if os.path.exists(path) and os.path.getsize(path)>1000 else None
        return screenshots
    except Exception as exc:
        App.Console.PrintWarning("Screenshot capture incomplete: " + str(exc) + "\n")
        return {}


def main():
    p = PARAMETERS
    if App.ActiveDocument:
        App.closeDocument(App.ActiveDocument.Name)
    doc = App.newDocument("WB0_Phase3_Assembly")
    doc.Label = "WB-0 Parametric Geometry Assembly | Synthetic Study"

    # Build editable sketch/Pad/Pocket feature trees in the existing handed coordinates.
    # Independently construct raw reference solids and compare volumes after recompute.
    reference_shapes=[make_backplate(p),make_arm(p)]+[make_gusset(p,yc) for yc in p["gusset_y_centres"]]
    parts_group = doc.addObject("App::DocumentObjectGroup", "ComponentLibrary")
    parts_group.Label = "Editable source components"
    plate, plate_feature = make_parametric_backplate(doc,p)
    arm, arm_feature = make_parametric_arm(doc,p)
    gussets=[make_parametric_gusset(doc,p,i) for i in range(2)]
    for body,_feature in [(plate,plate_feature),(arm,arm_feature)]+gussets:
        parts_group.addObject(body)
    component_bodies=[plate,arm,gussets[0][0],gussets[1][0]]
    components=[body.Shape.copy() for body in component_bodies]
    labels=["backplate","arm","gusset_1","gusset_2"]
    for label,actual,reference in zip(labels,components,reference_shapes):
        volume_error=abs(actual.Volume-reference.Volume)/reference.Volume
        if volume_error>1e-8:
            raise RuntimeError(f"{label} parametric feature tree volume differs from independent primitive build: {volume_error}")
    plate_shape,arm_shape=components[0],components[1]
    gusset_shapes=components[2:]

    # Assembly links keep the four component solids separate and movable by fixed joints.
    assembly = doc.addObject("Assembly::AssemblyObject", "WB0Assembly")
    assembly.Label = "WB-0 geometry assembly"
    assembly.Type = "Assembly"
    joint_group = assembly.newObject("Assembly::JointGroup", "Joints")
    links=[]
    for source, name, label in [
        (plate,"PlateInstance","Backplate"), (arm,"ArmInstance","Support arm"),
        (gussets[0][0],"Gusset1Instance","Gusset 1"), (gussets[1][0],"Gusset2Instance","Gusset 2")]:
        link=assembly.newObject("App::Link", name)
        link.LinkedObject=source
        link.Label=label
        links.append(link)

    import JointObject
    ground = joint_group.newObject("App::FeaturePython", "GroundBackplate")
    ground.Label = "Ground backplate"
    JointObject.GroundedJoint(ground, links[0])
    fixed_joints = [
        make_fixed_joint(doc,joint_group,"Fixed arm to backplate",links[0],links[1],(p["backplate_thickness"],0,p["arm_z_bottom"]+p["arm_thickness"]/2)),
        make_fixed_joint(doc,joint_group,"Fixed gusset 1 to backplate",links[0],links[2],(p["backplate_thickness"],p["gusset_y_centres"][0],(p["gusset_vertices_xz"][0][1]+p["gusset_vertices_xz"][2][1])/2)),
        make_fixed_joint(doc,joint_group,"Fixed gusset 2 to backplate",links[0],links[3],(p["backplate_thickness"],p["gusset_y_centres"][1],(p["gusset_vertices_xz"][0][1]+p["gusset_vertices_xz"][2][1])/2)),
    ]
    doc.recompute()
    solve_result = assembly.solve()
    doc.recompute()

    # Hide source-library bodies; expose assembly instances in GUI.
    if App.GuiUp:
        import FreeCADGui as Gui
        for source in (plate,arm,gussets[0][0],gussets[1][0]):
            view_object = getattr(source, "ViewObject", None)
            if view_object is not None:
                view_object.Visibility = False
        for link in links:
            view_object = getattr(link, "ViewObject", None)
            if view_object is not None:
                view_object.Visibility = True
        for group in (parts_group, joint_group):
            view_object = getattr(group, "ViewObject", None)
            if view_object is not None:
                view_object.Visibility = False

    # Shape and feature validation.
    for label,shape in zip(labels,components):
        if shape.isNull() or not shape.isValid() or count_solids(shape)!=1 or shape.Volume<=0:
            raise RuntimeError(f"{label} shape invalid, empty, or not one solid")

    expected_wall=[(y,z) for y in p["wall_hole_y_centres"] for z in p["wall_hole_z_centres"]]
    expected_equipment=[(x,y) for x in p["equipment_hole_x_centres"] for y in p["equipment_hole_y_centres"]]
    wall_centres=check_centres(axis_hole_centres(plate_shape,p["wall_hole_diameter"]/2,(1,0,0)),expected_wall,"Wall")
    equipment_centres=check_centres(axis_hole_centres(arm_shape,p["equipment_hole_diameter"]/2,(0,0,1)),expected_equipment,"Equipment")
    boxes={
        "backplate":assert_bbox(plate_shape,{"xmin":0,"xmax":8,"ymin":-50,"ymax":50,"zmin":0,"zmax":160},"Backplate"),
        "arm":assert_bbox(arm_shape,{"xmin":8,"xmax":180,"ymin":-50,"ymax":50,"zmin":72,"zmax":80},"Arm"),
        "gusset_1":assert_bbox(gusset_shapes[0],{"xmin":8,"xmax":160,"ymin":-19,"ymax":-11,"zmin":16,"zmax":72},"Gusset 1"),
        "gusset_2":assert_bbox(gusset_shapes[1],{"xmin":8,"xmax":160,"ymin":11,"ymax":19,"zmin":16,"zmax":72},"Gusset 2"),
    }

    pair_intersections=[]
    for i in range(len(components)):
        for j in range(i+1,len(components)):
            common=components[i].common(components[j])
            common_volume=common.Volume if not common.isNull() else 0.0
            pair_intersections.append({"pair":[labels[i],labels[j]],"common_volume_mm3":common_volume,"volumetric_interference":common_volume>1e-6})
            if common_volume>1e-6:
                raise RuntimeError(f"Unexpected component overlap: {labels[i]} / {labels[j]} = {common_volume} mm3")
    fused=components[0].fuse(components[1])
    for shape in components[2:]:
        fused=fused.fuse(shape)
    fused=fused.removeSplitter()
    if fused.isNull() or not fused.isValid() or len(fused.Solids)!=1:
        raise RuntimeError(f"Coincident component geometry does not fuse to one valid solid ({len(fused.Solids)} solids)")

    if len(links)!=4 or len(fixed_joints)!=3 or not hasattr(ground,"ObjectToGround"):
        raise RuntimeError("Assembly completeness or constraints check failed")
    if any(not link.Shape.isValid() or len(link.Shape.Solids)!=1 for link in links):
        raise RuntimeError("An assembly link is invalid or is not one solid")
    # The assembly solver must preserve the handed coordinates within tolerance.
    placements={link.Label:{"base_mm":[link.Placement.Base.x,link.Placement.Base.y,link.Placement.Base.z]} for link in links}
    expected_link_bases=[[0,0,0],[0,0,0],[0,0,0],[0,0,0]]
    if any((link.Placement.Base-v(*expected)).Length>1e-5 for link,expected in zip(links,expected_link_bases)):
        raise RuntimeError("Assembly solver moved a component away from its source coordinate frame")

    # Save native document and STEP assembly; source component library stays in FCStd,
    # while STEP receives the four source component solids in the same coordinate frame; FreeCADCmd STEP export does not accept Assembly App::Link wrappers.
    cad_dir=os.path.join(ROOT,"cad")
    exports_dir=os.path.join(ROOT,"exports")
    verify_dir=os.path.join(ROOT,"verification")
    os.makedirs(cad_dir,exist_ok=True); os.makedirs(exports_dir,exist_ok=True); os.makedirs(verify_dir,exist_ok=True)
    native_path=os.path.join(cad_dir,"WB0_ParametricAssembly.FCStd")
    step_path=os.path.join(exports_dir,"WB0_Assembly.step")
    report_path=os.path.join(verify_dir,"wb0_phase3_geometry_report.json")
    screenshot_paths={name:os.path.join(exports_dir,f"wb0_phase3_assembly_{name}.png") for name in ("isometric","front","top","underside")}
    params_path=os.path.join(cad_dir,"wb0_phase3_parameters.json")

    # Add parameter/reference table to the native model as a spreadsheet.
    sheet=doc.addObject("Spreadsheet::Sheet","WB0Parameters")
    sheet.Label="WB-0 geometry parameters and status"
    rows=[("Parameter","Value","Units","Basis")]
    rows += [
        ("Backplate thickness",str(p["backplate_thickness"]),"mm","Brief value"),
        ("Backplate height",str(p["backplate_height"]),"mm","Brief value"),
        ("Wall datum projection",str(p["arm_projection_from_wall_datum"]),"mm","Brief value"),
        ("Design study load mass","15","kg","Brief assumption"),
        ("Load multiplier","2.0","-","Brief assumption"),
        ("Backplate and arm width",str(p["backplate_width"]),"mm","Provisional geometry"),
        ("Arm thickness",str(p["arm_thickness"]),"mm","Study assumption"),
        ("Arm lower Z",str(p["arm_z_bottom"]),"mm","Provisional geometry"),
        ("Wall holes",f"4 x dia {p['wall_hole_diameter']}","mm","Provisional pattern"),
        ("Equipment holes",f"4 x dia {p['equipment_hole_diameter']}","mm","Provisional M6 pattern"),
        ("Gussets",str(len(gussets)),"count","Provisional geometry"),
    ]
    for r,row in enumerate(rows,1):
        for c,val in enumerate(row):
            sheet.set(f"{chr(65+c)}{r}",str(val))
    sheet.setColumnWidth("A",210); sheet.setColumnWidth("B",130); sheet.setColumnWidth("C",70); sheet.setColumnWidth("D",220)
    sheet_view = getattr(sheet, "ViewObject", None)
    if sheet_view is not None:
        sheet_view.Visibility=False
    doc.recompute()
    doc.saveAs(native_path)
    Part.export([plate_feature,arm_feature,gussets[0][1],gussets[1][1]],step_path)

    # STEP round trip: retain four solids, valid B-reps and summed volume.
    import Import
    rt=App.newDocument("WB0_STEP_RoundTrip")
    Import.insert(step_path,rt.Name)
    # The STEP importer creates four component features and also an aggregate
    # compound object. Count the individual single-solid component features once.
    rt_shapes=[obj.Shape for obj in rt.Objects if hasattr(obj,"Shape") and not obj.Shape.isNull() and obj.Shape.Volume>0 and len(obj.Shape.Solids)==1]
    if not rt_shapes:
        raise RuntimeError("STEP import produced no non-empty single-solid component shapes")
    for shape in rt_shapes:
        if not shape.isValid():
            raise RuntimeError("STEP round-trip contains an invalid shape")
    rt_object_count=len(rt.Objects)
    rt_compound=Part.makeCompound(rt_shapes)
    rt_wall_centres=check_centres(axis_hole_centres(rt_compound,p["wall_hole_diameter"]/2,(1,0,0)),expected_wall,"STEP wall")
    rt_equipment_centres=check_centres(axis_hole_centres(rt_compound,p["equipment_hole_diameter"]/2,(0,0,1)),expected_equipment,"STEP equipment")
    rt_bbox=assert_bbox(rt_compound,{"xmin":0,"xmax":180,"ymin":-50,"ymax":50,"zmin":0,"zmax":160},"STEP assembly",tol=1e-4)
    rt_solid_count=sum(len(shape.Solids) for shape in rt_shapes)
    rt_volume=sum(shape.Volume for shape in rt_shapes)
    source_volume=sum(shape.Volume for shape in components)
    relative_volume_error=abs(rt_volume-source_volume)/source_volume
    if rt_solid_count!=4:
        details=[(obj.Name,obj.Label,len(obj.Shape.Solids),obj.Shape.Volume) for obj in rt.Objects if hasattr(obj,"Shape") and not obj.Shape.isNull() and obj.Shape.Volume>0]
        raise RuntimeError(f"STEP round-trip has {rt_solid_count} solids; expected 4 component solids; imported objects={details}")
    if relative_volume_error>1e-6:
        raise RuntimeError(f"STEP round-trip volume mismatch: relative error {relative_volume_error}")
    App.closeDocument(rt.Name)
    App.setActiveDocument(doc.Name)
    if App.GuiUp:
        screenshots=screenshot_if_gui(exports_dir)
        screenshot_ok=len(screenshots)==4 and all(screenshots.values())
        doc.recompute()
        doc.save()
    else:
        screenshots={}
        screenshot_ok=False

    report={
        "status":"completed_geometry_validation",
        "classification":"synthetic educational geometry study; not structural validation or manufacturing release",
        "freecad_version":"1.1.4",
        "coordinate_units":"mm",
        "component_count":len(links),
        "components":[{"name":name,"valid":shape.isValid(),"solid_count":len(shape.Solids),"volume_mm3":shape.Volume,"bounding_box_mm":boxes[name]} for name,shape in zip(labels,components)],
        "assembly":{"type":"FreeCAD Assembly workbench","grounded_component":"Backplate","fixed_joints":[joint.Label for joint in fixed_joints],"solver_called":True,"solver_return":str(solve_result),"link_count":len(links),"placement_bases_mm":placements},
        "holes":{"wall":{"diameter_mm":p["wall_hole_diameter"],"count":len(wall_centres),"centres_yz_mm":wall_centres},"equipment":{"diameter_mm":p["equipment_hole_diameter"],"count":len(equipment_centres),"centres_xy_mm":equipment_centres}},
        "component_pair_intersections":pair_intersections,
        "fused_geometry_check":{"valid":fused.isValid(),"solid_count":len(fused.Solids),"volume_mm3":fused.Volume,"purpose":"topology/connectedness check only; assembly STEP remains four separate solids"},
        "step_round_trip":{"imported_document_object_count":rt_object_count,"imported_single_solid_component_count":len(rt_shapes),"solid_count":rt_solid_count,"summed_volume_mm3":rt_volume,"source_components_summed_volume_mm3":source_volume,"relative_volume_error":relative_volume_error,"valid_shapes":all(s.isValid() for s in rt_shapes),"overall_bounding_box_mm":rt_bbox,"wall_hole_centres_yz_mm":rt_wall_centres,"equipment_hole_centres_xy_mm":rt_equipment_centres,"hole_centres_preserved":rt_wall_centres==wall_centres and rt_equipment_centres==equipment_centres},
        "outputs":{"native_fcstd":native_path,"step_assembly":step_path,"geometry_report":report_path,"screenshot":screenshots.get("isometric"),"screenshots":screenshots,"parameter_json":params_path,"generator_script":os.path.join(ROOT,"cad","wb0_phase3_assembly.py")},
        "screenshot_created":screenshot_ok,
        "editability":"Four PartDesign bodies contain editable sketches and Pad/Pocket features. The PARAMETERS block in the generator is the dimensional source of truth; change it and rerun the macro to regenerate. Feature sketches are not fully dimension-driven by a linked spreadsheet.",
        "assumptions":["100 mm width is provisional","gusset profile and placement are provisional","hole diameters/patterns are provisional","equipment interface is not based on an actual enclosure drawing","components meet at idealized faces; no physical fasteners, joint design, tolerances, or manufacturing details are represented; Assembly fixed joints only constrain CAD placement","geometry validation is not structural verification"],
    }
    with open(params_path,"w",encoding="utf-8") as f: json.dump(p,f,indent=2)
    with open(report_path,"w",encoding="utf-8") as f: json.dump(report,f,indent=2)
    print(json.dumps(report,indent=2))
    return report


if __name__ == "__main__":
    main()



