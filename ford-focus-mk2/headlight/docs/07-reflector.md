# 07. Why does the reflector have a focus?

We use a point source and an ideal mirror to study the geometry of the low-beam reflector. The dimensions are illustrative Blender units. This model does not predict the beam pattern of a production lamp.

## How do we calculate the focal point?

In the XY plane fix $f>0$, a point $F=(0,f)$ and a line $L$ given by $y=-f$. The parabola consists of the points $P=(x,y)$ equidistant from $F$ and $L$. The nearest point on $L$ is $(x,-f)$, so

$$
\sqrt{x^2+(y-f)^2}=|y+f|.
$$

Both sides are nonnegative. Squaring preserves equivalence and gives

$$
x^2+y^2-2fy+f^2=y^2+2fy+f^2
\quad\Longleftrightarrow\quad x^2=4fy.
$$

We chose $f=0.15$, giving $y=x^2/0.6$. Conversely, if the rim radius is $R$ and its axial distance from the theoretical vertex is $D$, substituting $(R,D)$ gives

$$
f=\frac{R^2}{4D}=\frac{0.45^2}{4(0.3375)}=0.15.
$$

The opening removes the vertex. If we measure only the axial separation $h$ between the inner and outer rims, subtract their heights to obtain $h=(R^2-r^2)/(4f)$. Thus $f=(R^2-r^2)/(4h)$. This distinction matters when measuring a bowl with a hole.

## What does the Screw modifier construct?

Rotating the profile point $(u,u^2/(4f),0)$ about Y gives

$$
P(u,\theta)=\left(u\cos\theta,\frac{u^2}{4f},-u\sin\theta\right),
\qquad r\le u\le R,\quad 0\le\theta<2\pi.
$$

Since $\cos^2\theta+\sin^2\theta=1$, the rotated points satisfy $x^2+z^2=4fy$. The focus lies on the rotation axis at $F=(0,f,0)$ in object coordinates.

## Why do the rays leave parallel to the axis?

**Theorem.** For any point $P$ of this smooth surface, specular reflection sends the ray from $F$ to $P$ along positive Y.

**Proof.** Write $P=(x,y,z)$. Its distance from the focus satisfies

$$
\|P-F\|^2=x^2+z^2+(y-f)^2=4fy+(y-f)^2=(y+f)^2.
$$

Since $y\ge0$, the incident unit vector is $\mathbf i=(x,y-f,z)/(y+f)$.

Let $G(x,y,z)=x^2+z^2-4fy$. For every smooth curve $\gamma$ on this surface with $\gamma(0)=P$, the function $G\circ\gamma$ vanishes identically. The chain rule gives

$$
0=(G\circ\gamma)'(0)=\nabla G(P)\cdot\gamma'(0).
$$

Thus $\mathbf n=\nabla G(P)/2=(x,-2f,z)$ is perpendicular to every tangent vector. Its second component is nonzero. The tangent plane consists of the points $Q$ satisfying $\mathbf n\cdot(Q-P)=0$.

Write $\mathbf i=\mathbf t+a\mathbf n$ with $\mathbf t\cdot\mathbf n=0$. Taking the dot product with $\mathbf n$ gives $a=(\mathbf i\cdot\mathbf n)/(\mathbf n\cdot\mathbf n)$. The law of reflection preserves the tangential component and reverses the normal component, so the outgoing direction is

$$
\mathbf d=\mathbf t-a\mathbf n=\mathbf i-2a\mathbf n.
$$

Using the surface equation twice gives

$$
\mathbf i\cdot\mathbf n
=\frac{4fy-2f(y-f)}{y+f}=2f,
\qquad
\mathbf n\cdot\mathbf n=4fy+4f^2=4f(y+f).
$$

Consequently

$$
\mathbf d
=\frac{(x,y-f,z)-(x,-2f,z)}{y+f}
=(0,1,0).
$$

This holds independently of $u$ and $\theta$, so removing the central disk leaves the conclusion intact for every ray that strikes the remaining mirror. $\square$

**A check by hand.** At $P=(0.30,0.15,0)$ the incident ray is horizontal in Top view, with direction $(1,0,0)$. The normal $(0.30,-0.30,0)$ turns it through exactly 90 degrees towards positive Y.

## Construct the same object by hand and in Python

Use a fresh scene for the [standalone script](../python/reflector.py). It adds a profile, an editable Screw modifier and a small Empty marking the focus. It leaves existing objects intact. Hide the default cube if it surrounds the reflector.

1. In Object Mode place the cursor at the origin. Add a plane, enter Edit Mode, select all and merge at centre. Use Top view. Keep the object origin on the Y axis.
2. Enter each point in the Item panel with Z zero. After the first point use E followed by right-click to retain the new vertex and cancel movement. Enter absolute coordinates. The expressions below avoid rounding the repeating decimals.

| X | Y input |
|---:|---:|
| 0.05 | 1/240 |
| 0.10 | 4/240 |
| 0.15 | 9/240 |
| 0.20 | 16/240 |
| 0.25 | 25/240 |
| 0.30 | 36/240 |
| 0.35 | 49/240 |
| 0.40 | 64/240 |
| 0.45 | 81/240 |

3. In Object Mode add Screw around Y, angle 360°, screw distance zero, one iteration, 64 viewport and render steps, smooth shading on, merge off. Keep the modifier editable.
4. Add a sphere-shaped Empty at local $(0,0.15,0)$ relative to the reflector. If working at the origin with identity transforms, these are also world coordinates. Parent it to the reflector while keeping its transform. Inspect the profile from above.

Why did the first script show nothing? A standalone BMesh holds the vertices and edges in memory. The script writes them into a Mesh with **bm.to_mesh**, creates an Object with **bpy.data.objects.new**, then links it to the scene collection. Translating that object changes its world placement while preserving the local coordinates.

Nine rings of 64 vertices give 576 vertices. Each ring contributes 64 circular edges and each adjacent pair contributes 64 connecting edges. There are 1088 edges and 512 quads. The surface has two boundary circles and is homeomorphic to an annulus, consistent with $576-1088+512=0$.

## How closely do the flat faces approximate the theorem?

The script checks the analytic normal at every evaluated vertex. Then it uses each quad's geometric normal at four points, each 90% of the way from its centre to a corner. These samples avoid the ambiguous normal on a shared edge. The deviation is the angle between the reflected direction and positive Y. Smooth shading does not change the geometric face normals used here.

| Profile intervals | Screw steps | Quads | Largest sampled deviation |
|---:|---:|---:|---:|
| 8 | 64 | 512 | 8.29° |
| 8 | 128 | 1024 | 8.22° |
| 16 | 64 | 1024 | 4.27° |
| 32 | 64 | 2048 | 2.82° |

These are Blender 4.3.2 sample maxima, not bounds on the whole surface. The analytic check stayed below 0.00003° in all four runs. To repeat the experiment, change the intervals and steps in the script and run each case in a fresh scene.

At the same 1024-face budget, refining the profile helped more. To understand why, take a segment from radius $a$ to $b$. Its slope is $(b^2-a^2)/(4f(b-a))=(a+b)/(4f)$. This equals the parabola's derivative at the midpoint. The true slope varies along the segment while the chord slope stays fixed. Subdividing a straight chord alone leaves its slope unchanged. Recalculate each new point on the parabola.
