# 06. An open rear housing

Name the duplicate Headlight Housing and convert it to Mesh. Hide the cover. Select all faces in Edit Mode, run Select Boundary Loop, switch to vertex mode, invert and delete vertices. Confirm a single 120-edge closed loop remains. This captures the cover at the time of conversion. Later edits to the sphere will require a new perimeter.

## Extrude from the boundary

Disable proportional editing. Use Global orientation and Median Point. Keep the new loop selected after each operation.

| Editor action | [Python step 06](../python/replay.py) | Result |
|---|---|---|
| A, E Y −0.15 | First extrusion and translation | Curved collar |
| E Y −0.10 | Second extrusion and translation | Rear loop |
| S Shift+Y 0.85 | Scale X and Z about the vertex mean | Tapered side walls |

The saved collar extends **0.15 BU**. The earlier proposed distance was 0.015 BU. The mean Y values of the three loops in the file are −0.941975, −1.091975 and −1.191975 BU. Their differences recover both extrusion distances because the taper leaves Y unchanged.

An earlier trial used S Y 0 before tapering. In top view the resulting plane passed through the depth range of the collar. Some connecting edges then ran forward. Undoing that flattening kept the wraparound geometry. A crossing in a single view alone does not establish a mesh intersection.

For rear point $p$ and loop mean $m$, the taper is

$$p'=m+\operatorname{diag}(0.85,1,0.85)(p-m).$$

Two extrusions add 240 faces. The replay reverses the BMesh winding to match the saved editor result. Check that the front seam still follows the cover and both boundaries remain open. The reflector and socket locations will inform the eventual rear wall.
