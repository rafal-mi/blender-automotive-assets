# 04. Making the perimeter curve around the wing

The frontal trace fixes the silhouette. The side photograph adds a constraint that the earlier convexity experiment missed. The upper indicator corner recedes along with the cover. Moving one corner with Smooth proportional editing either left most of the patch untouched or introduced an unwanted hollow. Translating whole columns would control depth across the width, with little independent control over the vertical profile.

## Place the cover

The two saved control meshes give the coordinate mapping

$$(x,y,z)\longmapsto(-x,z,y).$$

One equivalent editor sequence about the world origin is R X 90, then R Z 180 in Global orientation, then Ctrl+A → Rotation. The second rotation explains the apparent horizontal reversal. This sequence is inferred from coordinates. The file stores the result, so the exact keystrokes are unknown. [Step 04](../python/replay.py) applies the map directly.

## Set up the reference

Add a UV sphere with 32 segments, 16 rings and unit radius. Set uniform object scale to 4, with centre (−1.83577549, −4.04773426, 0). Add Catmull–Clark subdivision at viewport level 3 and render level 2. Keep the sphere as a hidden helper. The replay explicitly excludes its helper from rendering.

On the cover add Catmull–Clark subdivision at level 2 before Shrinkwrap. Use Project, On Surface, Y only, Negative only, no face culling, zero offset and target Ref Sphere. Shade the cover smooth.

For an ideal sphere with centre $(a,b,c)$, a ray starting above the near surface and travelling along negative Y first reaches

$$y=b+\sqrt{R^2-(x-a)^2-(z-c)^2}.$$

This requires a nonnegative radicand. The projected point keeps X and Z. The previous depth affects the ray origin and is replaced on a successful hit. Blender intersects the subdivided polygonal sphere, so the ideal equation only explains the shape. Inspect the top view for wraparound and the front view for changes to the boundary caused by subdivision.
