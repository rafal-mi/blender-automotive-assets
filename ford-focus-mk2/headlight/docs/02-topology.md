# 02. Why the grid fits

Duplicate Headlight Contour with Shift+D, Esc. Name the copy Headlight Cover and hide the original. Select the whole loop in Edit Mode and search for Grid Fill. Use Span 11, Offset 2 and leave Simple Blending off. In [step 02](../python/checkpoint.py) the corresponding operator is fill_grid.

Offset 0 crowded the edges near the grille tip. Offset 2 placed three interior rows along the length of the cover. Offset depends on the starting point and ordering of the boundary. On a freshly traced loop, judge the result by following the rows across the surface.

A rectangular grid with 11 columns and 4 rows has 30 perimeter edges, matching the refined contour. Its counts provide a quick independent check.

| Quantity | Calculation | Result |
|---|---|---|
| Vertices | 12 × 5 | 60 |
| Edges | 11 × 5 + 12 × 4 | 103 |
| Quadrilaterals | 11 × 4 | 44 |
| Interior vertices | 10 × 3 | 30 |

Euler's relation gives 60 − 103 + 44 = 1 for this disk. The replay also compares the individual edge and face vertex sets because other layouts can share these counts.
