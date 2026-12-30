"""Reconstruct the Focus assembly in memory from the trace in e3c2d6f."""
import runpy
from pathlib import Path
import bpy
import bmesh
from mathutils import Vector
from mathutils.kdtree import KDTree

early = runpy.run_path(str(Path(__file__).with_name("checkpoint.py")))
cover = early["obj"]
cover.name = "Replay Cover"
manual = bpy.data.objects["Headlight Cover"]
assert early["connectivity"](cover.data) == early["connectivity"](manual.data)


def verify(label, actual, expected, tolerance=0.00002):
    """Match positions bijectively and compare incidence independent of numbering."""
    counts = lambda m: (len(m.vertices), len(m.edges), len(m.polygons))
    assert counts(actual) == counts(expected), (label, counts(actual), counts(expected))
    tree = KDTree(len(expected.vertices))
    for v in expected.vertices:
        tree.insert(v.co, v.index)
    tree.balance()
    matches = [tree.find(v.co) for v in actual.vertices]
    mapping = [hit[1] for hit in matches]
    error = max(hit[2] for hit in matches)
    print(label, counts(actual), "maximum error", error, "BU")
    assert len(set(mapping)) == len(mapping) and error < tolerance, label
    for group in ("edges", "polygons"):
        actual_sets = {tuple(sorted(mapping[i] for i in item.vertices))
                       for item in getattr(actual, group)}
        expected_sets = {tuple(sorted(item.vertices)) for item in getattr(expected, group)}
        assert actual_sets == expected_sets, (label, group)
    by_vertices = {tuple(sorted(p.vertices)): p for p in expected.polygons}
    def oriented(indices):
        start = indices.index(min(indices))
        return indices[start:] + indices[:start]

    for p in actual.polygons:
        indices = [mapping[i] for i in p.vertices]
        original = by_vertices[tuple(sorted(indices))]
        assert oriented(indices) == oriented(list(original.vertices)), (label, p.index)


# 04. Equivalent applied orientation and UV sphere.
for v in cover.data.vertices:
    x, y, z = v.co
    v.co = (-x, z, y)
for face in cover.data.polygons:
    face.use_smooth = True
cover.data.update()
verify("Control mesh", cover.data, manual.data)
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1,
                                    location=(-1.8357754945755005, -4.047734260559082, 0))
sphere = bpy.context.object
sphere.name = "Replay Sphere"
sphere.scale = (4, 4, 4)
sphere.modifiers.new("Subdivision", "SUBSURF").levels = 3
sphere.hide_render = True
sphere.hide_set(True)
sub = cover.modifiers.new("Subdivision", "SUBSURF")
sub.levels = sub.render_levels = 2
wrap = cover.modifiers.new("Shrinkwrap", "SHRINKWRAP")
wrap.target = sphere
wrap.wrap_method = "PROJECT"
wrap.use_project_y = True
wrap.use_negative_direction = True
wrap.use_positive_direction = False

# 05. Capture the surface before thickness, then evaluate the whole shell.
deps = bpy.context.evaluated_depsgraph_get()
surface = bpy.data.meshes.new_from_object(cover.evaluated_get(deps))
solid = cover.modifiers.new("Solidify", "SOLIDIFY")
solid.thickness = 0.003
solid.offset = -1
solid.use_even_offset = True
solid.use_rim = True
deps.update()
verify("Solid cover", cover.evaluated_get(deps).data, manual.evaluated_get(deps).data)

# 06. Keep only the perimeter. Walk two extrusions without flattening.
bm = bmesh.new()
bm.from_mesh(surface)
interior = [v for v in bm.verts if not v.is_boundary]
bmesh.ops.delete(bm, geom=interior, context="VERTS")
assert len(bm.edges) == len(bm.verts) == 120 and not bm.faces
ring = list(bm.edges)
for distance in (0.15, 0.10):
    result = bmesh.ops.extrude_edge_only(bm, edges=ring)
    verts = [v for v in result["geom"] if isinstance(v, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=verts, vec=(0, -distance, 0))
    ring = [e for e in result["geom"] if isinstance(e, bmesh.types.BMEdge)
            and all(v in verts for v in e.verts)]
    assert len(ring) == len(verts) == 120
centre = sum((v.co for v in verts), Vector()) / len(verts)
for v in verts:
    for axis in (0, 2):
        v.co[axis] = centre[axis] + 0.85 * (v.co[axis] - centre[axis])
bmesh.ops.reverse_faces(bm, faces=list(bm.faces))
bm.to_mesh(surface)
bm.free()
surface.update()
housing = bpy.data.objects.new("Replay Housing", surface)
bpy.context.collection.objects.link(housing)
verify("Open housing", surface, bpy.data.objects["Headlight Housing"].data)
