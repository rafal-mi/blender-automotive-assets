"""Compare Chapter 7's Blender samples with the ideal flat-sector prediction."""
from math import atan2, cos, degrees, hypot, pi, sin
from pathlib import Path
import runpy
import bpy

base = runpy.run_path(str(Path(__file__).with_name("reflector.py")))
f, r, R = (base[k] for k in ("f", "r", "R"))
obj, screw, deviation = (base[k] for k in ("obj", "screw", "deviation"))


def prediction(n, m, fraction):
    """Use one sector, centred on +X. Its two sides are mirror images."""
    c, s = cos(pi / m), sin(pi / m)
    h = (R - r) / n
    worst = 0.0
    for j in range(n):
        a = r + j*h
        b = a + h
        ya, yb = a*a/(4*f), b*b/(4*f)
        k = (a+b)/(4*f*c)
        for u, y in ((a, ya), (b, yb)):
            x = c*((1-fraction)*(a+b)/2 + fraction*u)
            dy = (1-fraction)*(ya+yb)/2 + fraction*y - f
            z = fraction*u*s
            t = 2*(dy-k*x)/(1+k*k)
            worst = max(worst, degrees(atan2(hypot(x+k*t, z), dy-t)))
    return worst


def measure(n, m):
    mesh = obj.data
    mesh.clear_geometry()
    radii = [r + j*(R-r)/n for j in range(n+1)]
    mesh.from_pydata([(u, u*u/(4*f), 0) for u in radii],
                     [(j, j+1) for j in range(n)], [])
    mesh.update()
    screw.steps = screw.render_steps = m
    graph = bpy.context.evaluated_depsgraph_get()
    data = obj.evaluated_get(graph).data
    assert len(data.polygons) == n*m
    return max(deviation(face.center.lerp(data.vertices[i].co, 0.9), face.normal)
               for face in data.polygons for i in face.vertices)


print("intervals steps faces Blender_deg predicted_deg corner_limit_deg")
for n, m in ((8, 64), (8, 128), (16, 64), (32, 64), (64, 64),
             (16, 128), (32, 256), (64, 512)):
    actual = measure(n, m)
    predicted = prediction(n, m, 0.9)
    limit = prediction(n, m, 1.0)
    print(n, m, n*m, f"{actual:.5f} {predicted:.5f} {limit:.5f}")
    assert predicted <= limit < 90
    assert abs(actual-predicted) < 0.01, (n, m, actual, predicted)
