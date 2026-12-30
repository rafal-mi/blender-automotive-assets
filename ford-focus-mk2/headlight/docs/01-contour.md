# 01. From a photograph to a closed perimeter

In Top Orthographic view add the [front photograph](../../../lights/20261228_111510.jpg) as an image reference. In the saved scene its display size is 5 BU and its Z position is −1. Trace in XY at Z = 0.

Add a plane, enter Edit Mode and merge the four vertices at the centre. Move the remaining vertex to the corner above the amber indicator. Extrude around the upper arc, grille tip, lower edge and indicator. Select the two endpoints and press F to close the gap. Merging them would remove one of the corner samples.

The long lower edge looked straight with just its endpoints. Grid Fill then stretched several faces across most of the opening. Select that single edge, use Subdivide and choose eight cuts. The silhouette stays fixed while nine shorter segments provide attachment points for the grid.

In [step 01](../python/checkpoint.py), the surviving endpoints have indices 10 and 11. The script restores their original edge and regenerates vertices 22–29. For endpoints A and B the new positions are

$$P_i=A+\frac{i}{9}(B-A),\qquad i=1,\ldots,8.$$

The file records the final trace. It cannot tell us every intermediate mouse movement.
