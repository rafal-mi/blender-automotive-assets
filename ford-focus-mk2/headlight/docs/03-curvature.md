# 03. A shallow convex cover

Keep Proportional Editing off. With every face selected, run Select Boundary Loop, switch to vertex selection and invert with Ctrl+I. Check that the entire perimeter is unselected. Select Less left everything selected in our experiment.

| Manual selection | Global Z translation in BU | Indices in [step 03](../python/checkpoint.py) |
|---|---:|---|
| All interior vertices | +0.02 | 30–59 |
| Middle longitudinal row except its two ends | +0.01 | 34, 37, 40, 43, 46, 49, 52, 55 |
| First and last interior vertex of each of the three rows | −0.01 | 30–32 and 57–59 |

Use G, Z for each translation. The two end columns finish at 0.01. The other eight columns have heights 0.02, 0.03 and 0.02. The perimeter stays at zero. These indices belong to this particular saved mesh.

The replay measures the largest distance between corresponding local vertex positions,

$$\varepsilon=\max_i\lVert p_i^{\rm replay}-p_i^{\rm manual}\rVert_2.$$

This test ends before the 90° rotation about X. The side photograph revealed a limitation of this experiment. A planar perimeter cannot follow the wing, even if the interior bulges. The subsequent spherical projection changes the perimeter too.
