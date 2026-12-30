# 05. From surface to shell

On Headlight Cover keep the modifiers editable in this order.

| Modifier | Editor settings | [Python step 05](../python/replay.py) |
|---|---|---|
| Subdivision Surface | Catmull–Clark, 2 viewport and render | sub.levels and sub.render_levels |
| Shrinkwrap | Project along negative Y | wrap.use_negative_direction |
| Solidify | Simple, thickness 0.003 BU, offset −1, Even Thickness, Fill | solid.thickness, solid.offset, solid.use_even_offset, solid.use_rim |

Check Face Orientation on the projected surface before adding thickness. Negative offset sends the thickness opposite the normal. On the outside of the cover, normals should point away from the sphere centre.

The projected grid has 44 × 16 = 704 quads. Each of the 30 original boundary edges becomes four edges after two subdivision levels. The shell therefore has 2 × 704 + 120 = 1528 faces including the rim.

The script takes a mesh snapshot just before adding Solidify. This supplies the single perimeter used for the housing. In the editor, duplicate the cover with Shift+D, Esc and remove Solidify from the duplicate to reach the same stage.

The sphere uses different viewport and render levels in the manual file. A render can therefore evaluate a slightly different target from the one used to bake the housing. Check the seam at render resolution before finalising the asset.
