"""IFC4 export: IfcProject > IfcSite > IfcBuilding > IfcBuildingStorey > IfcFurniture typed by
IfcFurnitureType. Geometry is a tessellated body (one IfcTriangulatedFaceSet per material
slot) with a surface colour per slot, in metres. Catalogue data goes in Pset_AssetLibrary."""
import numpy as np
import ifcopenshell, ifcopenshell.api, ifcopenshell.guid

A = ifcopenshell.api.run


def write(path, code, name, verts, tris_by_slot, colours, props, predefined="NOTDEFINED"):
    f = A("project.create_file", version="IFC4")
    proj = A("root.create_entity", f, ifc_class="IfcProject", name="Asset Library")
    A("unit.assign_unit", f, length={"is_metric": True, "raw": "METRE"})
    ctx = A("context.add_context", f, context_type="Model")
    body = A("context.add_context", f, context_type="Model", context_identifier="Body",
             target_view="MODEL_VIEW", parent=ctx)
    site = A("root.create_entity", f, ifc_class="IfcSite", name="Site")
    bld = A("root.create_entity", f, ifc_class="IfcBuilding", name="Building")
    sto = A("root.create_entity", f, ifc_class="IfcBuildingStorey", name="Level 0")
    A("aggregate.assign_object", f, relating_object=proj, products=[site])
    A("aggregate.assign_object", f, relating_object=site, products=[bld])
    A("aggregate.assign_object", f, relating_object=bld, products=[sto])

    ftype = A("root.create_entity", f, ifc_class="IfcFurnitureType", name=code, predefined_type=predefined)
    occ = A("root.create_entity", f, ifc_class="IfcFurniture", name=code)
    occ.Description = name
    A("spatial.assign_container", f, relating_structure=sto, products=[occ])

    slots = list(tris_by_slot)
    items = []
    for s in slots:
        t = tris_by_slot[s]
        used, inv = np.unique(t.ravel(), return_inverse=True)
        pl = f.createIfcCartesianPointList3D([tuple(map(float, p)) for p in np.round(verts[used], 6)])
        idx = [tuple(int(i) + 1 for i in tri) for tri in inv.reshape(-1, 3)]
        items.append(f.createIfcTriangulatedFaceSet(pl, None, True, idx, None))
    rep = f.createIfcShapeRepresentation(body, "Body", "Tessellation", items)
    styles = []
    for s in slots:
        st = A("style.add_style", f, name=f"{code}__{s}")
        r, g, b = colours.get(s, (0.7, 0.7, 0.7))
        A("style.add_surface_style", f, style=st, ifc_class="IfcSurfaceStyleShading",
          attributes={"SurfaceColour": {"Name": None, "Red": r, "Green": g, "Blue": b}})
        styles.append(st)
    A("style.assign_representation_styles", f, shape_representation=rep, styles=styles)
    A("geometry.assign_representation", f, product=ftype, representation=rep)
    A("type.assign_type", f, related_objects=[occ], relating_type=ftype)
    A("geometry.edit_object_placement", f, product=occ)

    mset = A("material.add_material_set", f, name=code, set_type="IfcMaterialConstituentSet")
    for s in slots:
        m = A("material.add_material", f, name=f"{code}__{s}", category=s)
        A("material.add_constituent", f, constituent_set=mset, material=m)
    A("material.assign_material", f, products=[ftype], material=mset)

    ps = A("pset.add_pset", f, product=ftype, name="Pset_AssetLibrary")
    A("pset.edit_pset", f, pset=ps, properties={k: v for k, v in props.items() if v is not None})
    f.write(path)
    return path
