"""Compare both saved reflectors with a fresh build, in local coordinates."""
from collections import Counter
from pathlib import Path
import runpy

import bpy
from mathutils.kdtree import KDTree


def winding(indices):
    # Rotate to a common first vertex while preserving traversal direction.
    start = indices.index(min(indices))
    return indices[start:] + indices[:start]


def compare(label, actual, expected, tolerance=1e-6):
    tree = KDTree(len(expected.vertices))
    for v in expected.vertices:
        tree.insert(v.co, v.index)
    tree.balance()
    matches = [tree.find(v.co) for v in actual.vertices]
    mapping = [hit[1] for hit in matches]
    assert len(mapping) == len(expected.vertices) == len(set(mapping)), label
    error = max(hit[2] for hit in matches)
    assert error <= tolerance, (label, error)
    edges = Counter(tuple(sorted(mapping[i] for i in e.vertices)) for e in actual.edges)
    assert edges == Counter(tuple(sorted(e.vertices)) for e in expected.edges), label
    faces = Counter(winding(tuple(mapping[i] for i in p.vertices)) for p in actual.polygons)
    assert faces == Counter(winding(tuple(p.vertices)) for p in expected.polygons), label
    print(label, (len(mapping), len(actual.edges), len(actual.polygons)),
          "maximum local error", error, "BU")


# Capture these references before Blender assigns a suffix to the new object.
saved = [bpy.data.objects[name] for name in ("Low Beam Reflector", "Python Reflector")]
fresh = runpy.run_path(str(Path(__file__).with_name("reflector.py")))["obj"]
graph = bpy.context.evaluated_depsgraph_get()
for obj in saved:
    compare(obj.name + " profile", obj.data, fresh.data)
    compare(obj.name + " screw", obj.evaluated_get(graph).data,
            fresh.evaluated_get(graph).data)
