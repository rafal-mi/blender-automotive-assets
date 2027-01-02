# Ford Focus Mk2 headlight

The [manual scene at cf9081f](https://github.com/rafal-mi/blender-automotive-assets/blob/cf9081fe0c2faa86d27a3dcbacfb5ed86073794d/lights/lights.blend) preserves a useful intermediate result. The cover still lies over the XY plane. Its depth is local Z. All distances below use Blender units (BU). The trace is 2.97066 BU wide and has no physical calibration.

1. [Trace and refine the perimeter](docs/01-contour.md)
2. [Build the quadrilateral grid](docs/02-topology.md)
3. [Shape and check the shallow cover](docs/03-curvature.md)

## Replay the early checkpoint

From the repository root in Bash, extract the historical scene to a temporary file. The script runs in memory and leaves the working scene alone.

```bash
scene=$(mktemp --suffix=.blend)
git show cf9081fe0c2faa86d27a3dcbacfb5ed86073794d:lights/lights.blend > "$scene"
blender -b -Y "$scene" --python-exit-code 1 -P ford-focus-mk2/headlight/python/checkpoint.py
```

The [script](python/checkpoint.py) reads the artist's 22 retained points and edge order, then reconstructs the cuts, fill and depth edits. It uses the saved cover only for comparison. The input file was saved with Blender 4.5. A read-only test in 4.3.2 produced zero maximum coordinate error and matching connectivity. Blender reported a newer-file warning. The test depends on vertex ordering and does not check winding, materials or shading.

## Replay the assembly

4. [Orient and project onto a sphere](docs/04-spherical-projection.md)
5. [Give the cover thickness](docs/05-cover.md)
6. [Extract the collar and taper the open housing](docs/06-housing.md)

Use the [second checkpoint](https://github.com/rafal-mi/blender-automotive-assets/blob/e3c2d6f4f071fd9d3b0124fa937fcdc9b6194492/lights/lights.blend) for the complete [replay](python/replay.py). From the repository root in Bash run

```bash
scene=$(mktemp --suffix=.blend)
git show e3c2d6f4f071fd9d3b0124fa937fcdc9b6194492:lights/lights.blend > "$scene"
blender -b -Y "$scene" --python-exit-code 1 -P ford-focus-mk2/headlight/python/replay.py
```

With this revision checked out, Windows users can run the same Blender command using `lights/lights.blend` in place of `"$scene"`. To inspect interactively, omit `-b`, hide the original cover and housing and inspect Replay Cover and Replay Housing. Use Save As to keep the manual scene intact.

Steps 01–03 run again from the trace. Steps 04–06 rebuild the assembly and use the manual objects as test references. The replay compares local coordinates with a one-to-one nearest vertex map, then checks edge connectivity and face winding. The tolerance is 0.00002 BU. The script does not save files.

| Blender 4.3.2 viewport result | Vertices | Edges | Faces | Maximum error (BU) |
|---|---:|---:|---:|---:|
| Oriented control mesh | 60 | 103 | 44 | 5.03e-7 |
| Evaluated cover | 1530 | 3056 | 1528 | 1.07e-6 |
| Open housing | 360 | 600 | 240 | 1.07e-6 |

The comparisons establish agreement with the saved model. Physical dimensions, fit against the car, render geometry and materials remain unverified. Run in a fresh process for each test.

## 7. A reflector with a central opening

[Derive the focus, prove the reflection law and build the reflector](docs/07-reflector.md). The [standalone script](python/reflector.py) needs no manual scene. From the repository root run

```bash
blender -b --factory-startup --python-exit-code 1 -P ford-focus-mk2/headlight/python/reflector.py
```

Omit `-b` to inspect the geometry. Hide the factory cube and frame Python Reflector. The small Empty marks the focus.

### Verify the two saved reflectors

The [reflector checkpoint](https://github.com/rafal-mi/blender-automotive-assets/blob/a228a7536351719ac4beb145103106650976a608/lights/lights.blend) contains both Low Beam Reflector and Python Reflector. From the repository root in Bash run

```bash
scene=$(mktemp --suffix=.blend)
git show a228a7536351719ac4beb145103106650976a608:lights/lights.blend > "$scene" &&
    blender -b -Y "$scene" --python-exit-code 1 -P ford-focus-mk2/headlight/python/verify_reflector.py
```

[verify_reflector.py](python/verify_reflector.py) builds a third reflector in memory. It matches vertices by local position because the manual profile has a different vertex order. It requires a bijection within 0.000001 BU, identical edge connectivity and identical cyclic face order including winding. The saved Python object's X translation of −1 BU is intentionally excluded. The script leaves the file on disk unchanged.

| Compared with the fresh build | Vertices / edges / faces | Maximum local error in Blender 4.3.2 |
|---|---|---:|
| Manual profile | 9 / 8 / 0 | 3.353e-7 BU |
| Manual Screw result | 576 / 1088 / 512 | 3.353e-7 BU |
| Saved Python profile | 9 / 8 / 0 | 0 BU |
| Saved Python Screw result | 576 / 1088 / 512 | 0 BU |

At X = 0.25 the manual profile stores approximately 0.104167 for Y. The formula gives 0.104166666… . Rotation about Y retains this difference. The angular deviations printed by the generator measure a separate issue, the approximation of a smooth surface by flat faces.

## 8. Angular error and mesh resolution

[Compare two 1024-quad reflectors](docs/08-convergence.md), derive the limiting error at each face corner and [repeat the eight Blender measurements](python/convergence.py). No saved scene is required.

### Verify the manual 16-interval mesh

With the original two profiles and Low Beam Reflector 16 saved in Object Mode, run from the repository root

~~~bash
blender -b -Y lights/lights.blend --python-exit-code 1 -P ford-focus-mk2/headlight/python/verify_refined.py
~~~

The script checks the original objects, then compares the refined profile and its evaluated Screw mesh against 17 direct samples of the parabola. It reports the remaining Y corrections relative to the original chords and the optical samples before testing the 0.000001 BU coordinate tolerance, connectivity and winding.

Append `-- --preview` to test the mean remaining Y correction on a temporary duplicate. A preview pass describes only the duplicate. Neither command saves the scene.

At commit `3f88aa3` the saved refinement failed with a maximum coordinate error of 0.00053180 BU. Its sampled angular maximum was 6.56574°. In Blender 4.3.2 an additional −0.00053146 BU along Y on just the eight new vertices yielded 4.27007° and passed both geometry checks. This adjustment applies only to that checkpoint. Recheck the remaining moves before editing a later file.
