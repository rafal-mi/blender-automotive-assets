"""Build the idealised reflector in memory. Run in Blender Object Mode."""
from math import atan2, degrees, tau
import bpy
import bmesh
from mathutils import Vector

f, r, R = 0.15, 0.05, 0.45
intervals, steps = 8, 64
bm = bmesh.new()
profile = []
for k in range(intervals + 1):
    x = r + k * (R - r) / intervals
    profile.append(bm.verts.new((x, x*x/(4*f), 0)))
for a, b in zip(profile, profile[1:]):
    bm.edges.new((a, b))

mesh = bpy.data.meshes.new("Reflector Profile")
bm.to_mesh(mesh)
bm.free()
mesh.update()
obj = bpy.data.objects.new("Python Reflector", mesh)
bpy.context.scene.collection.objects.link(obj)
screw = obj.modifiers.new("Revolution", "SCREW")
screw.axis = "Y"
screw.angle = tau
screw.screw_offset = 0
screw.iterations = 1
screw.steps = screw.render_steps = steps
screw.use_merge_vertices = False
screw.use_smooth_shade = True

focus = Vector((0, f, 0))
axis = Vector((0, 1, 0))
marker = bpy.data.objects.new("Ideal focus", None)
marker.parent = obj
marker.location = focus
marker.empty_display_type = "SPHERE"
marker.empty_display_size = 0.012
marker.show_in_front = True
bpy.context.scene.collection.objects.link(marker)


def deviation(point, normal):
    """Angle in degrees between the reflected ray and local +Y."""
    incident = (point - focus).normalized()
    n = normal.normalized()
    ray = incident - 2 * incident.dot(n) * n
    return degrees(atan2(ray.cross(axis).length, ray.dot(axis)))


evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
counts = (len(evaluated.vertices), len(evaluated.edges), len(evaluated.polygons))
print("Reflector V/E/F", counts)
assert counts == ((intervals+1)*steps, (2*intervals+1)*steps, intervals*steps)
ideal = []
for vertex in evaluated.vertices:
    x, y, z = vertex.co
    assert abs(x*x + z*z - 4*f*y) < 1e-6
    ideal.append(deviation(vertex.co, Vector((x, -2*f, z))))
assert max(ideal) < 0.001
print("Ideal maximum (degrees)", max(ideal))
angles = []
for face in evaluated.polygons:
    assert face.normal.y > 0
    for i in face.vertices:
        point = face.center.lerp(evaluated.vertices[i].co, 0.9)
        angles.append(deviation(point, face.normal))
print("Flat face samples", len(angles), "maximum (degrees)", max(angles))
