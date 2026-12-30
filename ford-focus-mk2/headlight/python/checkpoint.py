"""Run against the early lights.blend checkpoint in a fresh Blender process."""
import bpy
import bmesh

if bpy.context.mode != 'OBJECT':
    bpy.ops.object.mode_set(mode='OBJECT')
source = bpy.data.objects['Headlight Contour'].data
reference = bpy.data.objects['Headlight Cover'].data
assert len(source.vertices) == 30 and len(reference.vertices) == 60

# 01. Recover the trace before subdivision of the long lower edge.
mesh = bpy.data.meshes.new("Reconstructed trace")
points = [v.co[:] for v in source.vertices[:22]]
edges = [(10, 11) if a == 29 else (a, b)
         for a, b in (e.vertices[:] for e in source.edges[:22])]
mesh.from_pydata(points, edges, [])
obj = bpy.data.objects.new("Replay", mesh)
bpy.context.collection.objects.link(obj)
bpy.ops.object.select_all(action='DESELECT')
obj.select_set(True)
bpy.context.view_layer.objects.active = obj
bpy.ops.object.mode_set(mode='EDIT')
bm = bmesh.from_edit_mesh(mesh)
bm.verts.ensure_lookup_table()
lower = bm.edges.get((bm.verts[10], bm.verts[11]))
bmesh.ops.subdivide_edges(bm, edges=[lower], cuts=8)
bmesh.update_edit_mesh(mesh)

# 02. Reproduce the editor's Grid Fill.
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.fill_grid(span=11, offset=2, use_interp_simple=False)
bpy.ops.object.mode_set(mode='OBJECT')

# 03. Grid Fill ordered the interior as ten triples in this checkpoint.
assert (len(mesh.vertices), len(mesh.edges), len(mesh.polygons)) == (60, 103, 44)
for v in mesh.vertices[30:]:
    v.co.z += 0.02
for i in range(34, 56, 3):
    mesh.vertices[i].co.z += 0.01
for i in (30, 31, 32, 57, 58, 59):
    mesh.vertices[i].co.z -= 0.01
mesh.update()


def connectivity(data):
    return ({tuple(sorted(e.vertices)) for e in data.edges},
            {tuple(sorted(f.vertices)) for f in data.polygons})


if "Headlight Housing" not in bpy.data.objects:
    assert connectivity(mesh) == connectivity(reference)
    error = max((v.co - w.co).length for v, w in zip(mesh.vertices, reference.vertices))
    print(f"60 vertices, 103 edges, 44 faces. Maximum local error {error:.10g} BU")
    assert error < 1e-6
