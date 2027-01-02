"""Check the manually refined reflector. Never save the input scene."""
from math import degrees, atan2
from mathutils import Vector
from pathlib import Path
import runpy
import sys
import bpy

folder = Path(__file__).parent
checks = runpy.run_path(str(folder / "verify_reflector.py"))
compare = checks["compare"]
fresh = checks["fresh"]
manual = bpy.data.objects["Low Beam Reflector 16"]
original = bpy.data.objects["Low Beam Reflector"]
profile = sorted(manual.data.vertices, key=lambda v: v.co.x)
old = sorted(original.data.vertices, key=lambda v: v.co.x)
assert len(profile) == 17 and len(old) == 9
assert max((a.co-b.co).length for a, b in zip(profile[::2], old)) < 1e-6

# Construct a direct 16-interval reference, independent of the midpoint edit.
mesh = fresh.data
mesh.clear_geometry()
xs = [0.05 + i * 0.4 / 16 for i in range(17)]
mesh.from_pydata([(x, x*x/0.6, 0) for x in xs], [(i, i+1) for i in range(16)], [])
mesh.update()
assert all(abs(v.co.x-x) < 1e-6 for v, x in zip(profile, xs))
moves = [(old[i].co.y + old[i+1].co.y)/2 - v.co.y - 1/960
         for i, v in enumerate(profile[1::2])]
print("Remaining midpoint Y moves (BU)", min(moves), max(moves))



def measure(label, data):
    focus = Vector((0, 0.15, 0))
    worst = 0
    for face in data.polygons:
        normal = face.normal.normalized()
        for i in face.vertices:
            point = face.center.lerp(data.vertices[i].co, 0.9)
            incident = (point-focus).normalized()
            ray = incident - 2*incident.dot(normal)*normal
            worst = max(worst, degrees(atan2((ray.x**2+ray.z**2)**0.5, ray.y)))
    print(label, "sample maximum (degrees)", worst)


graph = bpy.context.evaluated_depsgraph_get()
measure("Saved original", original.evaluated_get(graph).data)
measure("Saved refinement", manual.evaluated_get(graph).data)
preview = "--" in sys.argv and "--preview" in sys.argv[sys.argv.index("--")+1:]
if preview:
    manual = manual.copy()
    manual.data = manual.data.copy()
    bpy.context.scene.collection.objects.link(manual)
    points = sorted(manual.data.vertices, key=lambda v: v.co.x)
    dy = sum(moves) / len(moves)
    print("Preview common Y adjustment", dy)
    for v in points[1::2]:
        v.co.y += dy
    manual.data.update()
    graph.update()
    measure("Corrected copy", manual.evaluated_get(graph).data)

label = "Preview" if preview else "Saved"
compare(label + " profile", manual.data, mesh)
compare(label + " screw", manual.evaluated_get(graph).data,
        fresh.evaluated_get(graph).data)
