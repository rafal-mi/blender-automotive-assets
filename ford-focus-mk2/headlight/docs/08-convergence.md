# 08. How fast does the reflector converge?

[Chapter 7](07-reflector.md) proved that an ideal paraboloid sends rays from its focus along positive Y. Its vertices satisfy that equation to floating-point precision. Why did the mesh still produce an 8.29° deviation?

The incident direction varies across a face, while a planar face has a single geometric normal. This experiment uses those geometric normals. It makes no prediction about a renderer's interpolated shading normals or a physical low-beam pattern.

## Try it in Blender first

Keep the original reflector. Duplicate it with Shift+D, Esc and hide the original. Set both Screw step counts to 128. This first experiment still has nine profile points.

For the second experiment return both step counts to 64. In Edit Mode select the whole generating curve, subdivide once with one cut and zero smoothness, then set the Y coordinate of each new point in the Item panel. Keep its X coordinate and Z = 0. If your original coordinates were rounded, use the expressions from Chapter 7 on the original points too for the closest match.

| New X | Y expression | New X | Y expression |
|---:|---:|---:|---:|
| 0.075 | 9/960 | 0.275 | 121/960 |
| 0.125 | 25/960 | 0.325 | 169/960 |
| 0.175 | 49/960 | 0.375 | 225/960 |
| 0.225 | 81/960 | 0.425 | 289/960 |

Why edit Y? Let $q(u)=u^2/(4f)$ and $h=b-a$. The midpoint of a straight chord sits above the parabola by

$$
\frac{q(a)+q(b)}2-q\left(\frac{a+b}2\right)
=\frac{2a^2+2b^2-(a+b)^2}{16f}
=\frac{h^2}{16f}.
$$

With $h=0.05$ and $f=0.15$ this is $1/960$ BU. For exact input and equal intervals one can instead select only the eight inserted points and move them together by $-1/960$ BU along local Y. The original points must stay fixed.

## Predict a single face

Write $n$ for the number of profile intervals and $m$ for the Screw steps. Set $h=(R-r)/n$, $a=r+jh$, $b=a+h$ for $0\le j<n$. Rotate the coordinate frame about Y so the middle of one sector points along X. Each half-sector has angle $\delta=\pi/m$. Write $c=\cos\delta$ and $s=\sin\delta$.

The four corners are

$$
P_u^\pm=(uc,q(u),\pm us),\qquad u\in\{a,b\}.
$$

At each radius the edge runs parallel to Z. In XY the rise from the inner edge to the outer edge is $q(b)-q(a)$ and the run is $(b-a)c$. All four corners therefore lie in one plane with slope

$$
k=\frac{q(b)-q(a)}{(b-a)c}=\frac{a+b}{4fc}.
$$

A normal is $N=(-k,1,0)$. For a point $P=(x,y,z)$ on the face let $v=P-F=(x,y-f,z)$. Reflection preserves lengths, so we may use the unnormalised vector when measuring the angle. By Chapter 7,

$$
t=\frac{2v\cdot N}{N\cdot N}=\frac{2(y-f-kx)}{1+k^2},
\qquad w=v-tN=(x+kt,y-f-t,z).
$$

The transverse length and axial component determine the deviation in radians,

$$
\alpha(P)=\operatorname{atan2}\left(\sqrt{(x+kt)^2+z^2},y-f-t\right).
$$

The last component of $w$ is still $z$. This explains why adding profile intervals eventually helps very little when the angular step stays fixed.

## What did we measure?

Run [convergence.py](../python/convergence.py) from the repository root in a fresh Blender process. It uses the Chapter 7 generator, replaces the generated profile for each trial, evaluates the Screw modifier and exits without saving. The first three output lines come from the original generator.

~~~bash
blender -b --factory-startup --python-exit-code 1 -P ford-focus-mk2/headlight/python/convergence.py
~~~

For each face with arithmetic centre $C$, Blender samples $C+0.9(P-C)$ for each corner $P$. The independent calculation uses the formula above. Rotation symmetry removes the need to repeat the calculation for every sector and symmetry in Z leaves two distinct samples per interval. The script checks agreement to within 0.01°.

| Intervals | Steps | Quads | Blender samples | Predicted samples | Corner limit |
|---:|---:|---:|---:|---:|---:|
| 8 | 64 | 512 | 8.28996° | 8.28995° | 9.24622° |
| 8 | 128 | 1024 | 8.21887° | 8.21885° | 9.17251° |
| 16 | 64 | 1024 | 4.27010° | 4.27009° | 4.74887° |
| 32 | 64 | 2048 | 2.82266° | 2.82265° | 3.13850° |
| 64 | 64 | 4096 | 2.60396° | 2.60388° | 2.89387° |
| 16 | 128 | 2048 | 4.17405° | 4.17404° | 4.64651° |
| 32 | 256 | 8192 | 2.09393° | 2.09392° | 2.32874° |
| 64 | 512 | 32768 | 1.04866° | 1.04864° | 1.16569° |

Results from Blender 4.3.2. At 1024 quads the 16 × 64 mesh wins. When both counts double together from 8 × 64, the sampled maximum approximately halves at each refinement. Quad count quadruples.

## Why do the corners suffice?

A shared corner can have several incident faces. Take the limit from inside one face using its own normal. Let $A$ be the largest of the four limiting angles. In each trial $A<\pi/2$. For every corner vector $w_i$ this gives

$$
\|(w_i)_\perp\|\le (w_i)_y\tan A,
$$

where the subscript perpendicular denotes projection onto XZ. Any point of the convex trapezoid is a convex combination of its corners. Reflection in a fixed plane of directions is linear, so its unnormalised reflected vector is the same convex combination $w=\sum_i\lambda_i w_i$. The triangle inequality gives

$$
\|w_\perp\|\le\sum_i\lambda_i\|(w_i)_\perp\|
\le\tan A\sum_i\lambda_i(w_i)_y=w_y\tan A.
$$

Thus every interior angle is at most $A$. By continuity we can approach $A$ arbitrarily closely. The last column gives the resulting supremum for the mathematical flat mesh, with no choice of averaged normal at an edge.

## Why refine both directions?

At a corner of radius $u$, the ideal normal with Y component one is $(-uc/(2f),1,\mp us/(2f))$. The flat normal has zero Z component. In fact at $u=2f=0.30$ the incident length is $2f$ and $|w_z|=2f\sin\delta$. Hence $\sin\alpha\ge\sin\delta$ and the corner limit is at least $\delta$ whenever this radius is sampled. For 64 steps the lower bound is 2.8125°. Our sampled points lie inside the faces, so their angles can fall below this bound on the supremum.

For a convergence estimate let $p=(a+b)/2$. The X components differ by at most

$$
\frac{|p-uc^2|}{2fc}\le\frac{h/2+R\sin^2\delta}{2fc}.
$$

The Z components differ by at most $R\sin\delta/(2f)$. Both normals have length at least one, so normalising them changes this difference by at most a factor of two by the triangle inequality. For unit incident direction $i$ and unit normals $U,V$, subtract the reflection formulas and insert $(i\cdot U)V$ to bound the outgoing vector difference by $4\|U-V\|$. The distance between unit directions is $2\sin(\alpha/2)$. Thus the corner angles, and by the preceding argument the entire mesh error, are $O(1/n+1/m)$ as both counts grow. The table illustrates this upper bound without assuming that each refinement must halve the error.

## Why does every midpoint move by the same amount?

For the manual experiment, duplicate the original as **Low Beam Reflector 16** and keep the original for comparison. After one straight subdivision, use Checker Deselect in vertex mode. Offset 0 selected the eight inserted vertices in our session. Check visually that both endpoints and all other original points are unselected. Disable proportional editing. The following derivation explains the sign and size of the move.

### A quadratic with arbitrary coefficients

Let $q(x)=Ax^2+Bx+C$ and $h>0$. Blender bisects the chord joining $(x,q(x))$ and $(x+h,q(x+h))$. The new point and the desired point have the same horizontal coordinate $s=x+h/2$. Their heights are

$$
\begin{aligned}
y_{\mathrm{chord}} &= \frac{q(x)+q(x+h)}{2}
= q(x)+(2Ax+B)\frac h2+\frac{Ah^2}{2},\\
y_{\mathrm{curve}} &= q(s)
= q(x)+(2Ax+B)\frac h2+\frac{Ah^2}{4}.
\end{aligned}
$$

Subtract in the order **target minus current**. The common terms cancel, including every term that depends on the starting position.

$$
\Delta y=y_{\mathrm{curve}}-y_{\mathrm{chord}}
=-\frac{Ah^2}{4}=-\frac{h^2}{8}q''(x).
$$

The result is constant across the eight edges because $A$ and the horizontal spacing $h$ are constant. The chord lengths themselves vary. For example, their squared lengths are $h^2+[q(x+h)-q(x)]^2$.

For our reflector $A=1/(4f)$, $f=0.15$ and $h=0.05$. Hence the complete move **from freshly bisected chords** is

$$
\Delta y=-\frac{0.05^2}{16(0.15)}=-\frac{1}{960}\ \mathrm{BU}.
$$

In Top view the parabola opens towards positive Y. Its chords lie above the graph, so move the selected midpoints towards negative Y. At the first midpoint the exact chord height is $10/960$ and the desired height is $9/960$. This gives a quick check before editing the other seven. The formula assumes the original endpoints are exact. If their Y errors are $e_0,e_1$, the corrected midpoint retains $(e_0+e_1)/2$.

### Is the curvature constant too?

For the graph parametrised by $\gamma(x)=(x,q(x))$, the speed is $\sqrt{1+q'(x)^2}$. Its tangent angle is $\phi=\arctan q'(x)$. Curvature measures how quickly that angle changes with arc length $\ell$. Thus

$$
\kappa=\left|\frac{d\phi}{d\ell}\right|
=\frac{|d\phi/dx|}{d\ell/dx}
=\frac{|q''(x)|}{(1+q'(x)^2)^{3/2}}.
$$

Here $q''=1/(2f)$ is constant while $q'=x/(2f)$ increases across our positive-radius profile. The curvature decreases. Our correction is a displacement parallel to Y, and the distance measured along a surface normal is a different quantity.

### Does this work for other smooth profiles?

Let $g$ be twice continuously differentiable on $[x,x+h]$ and let $L$ be the line interpolating its endpoint values. Put $s=x+h/2$. Choose $K$ so that

$$
H(t)=g(t)-L(t)-K(t-x)(t-x-h)
$$

vanishes at $s$. This is possible because $(s-x)(s-x-h)=-h^2/4$. The function already vanishes at both endpoints. Applying Rolle's theorem on each half gives two distinct zeros of $H'$. Applying it again between them gives a point $\xi$ where $H''(\xi)=0$. Since $L''=0$, we have $K=g''(\xi)/2$. Substitution at $s$ gives

$$
g(s)-L(s)=-\frac{h^2}{8}g''(\xi),\qquad x<\xi<x+h.
$$

For a quadratic the choice of $\xi$ is immaterial. For a general profile this is an error formula, and $\xi$ is usually unknown.

## What did we actually save?

The [manual checkpoint](https://github.com/rafal-mi/blender-automotive-assets/commit/3f88aa3aaa931c157c1b0655ec9c975a476c404a) preserves the original nine points. The eight inserted points still require about −0.00053146 BU each. The file records the coordinates but does not establish why the earlier move was incomplete.

| Case | Largest sampled deviation | Comparison with direct 16-interval formula |
|---|---:|---|
| Original manual 8 × 64 | 8.28992° | Baseline |
| Saved manual 16 × 64 | 6.56574° | Failed, maximum profile error 0.00053180 BU |
| Temporary copy with additional −0.00053146 BU | 4.27007° | Passed, maximum error 0.000000343 BU |
| Directly generated 16 × 64 | 4.27010° | Reference |

The [verification instructions](../README.md#verify-the-manual-16-interval-mesh) distinguish the saved mesh from the temporary preview. The tolerance is 0.000001 BU. The passing copy has 17 profile vertices and 16 edges. Its evaluated mesh has 1088 vertices, 2112 edges and 1024 quads with matching connectivity and winding. The manual checkpoint remains useful for visual assembly. Further optical refinement is deferred.

## Questions for self-check

1. Why does dividing a chord into two segments leave its geometric slope unchanged? What changes after moving the midpoint?
2. If the next subdivision starts on the exact parabola, what correction is needed when going from 16 to 32 intervals?
3. Would equal arc-length spacing guarantee the same vertical correction? Which quantity must be equal?
4. For $g(x)=x^3$, express the signed midpoint correction in terms of $s$ and $h$.
5. Why can a mesh with twice as many faces still have nearly the same maximum angular error?
6. Can a successful preview establish that the saved mesh passes? Which two error measures appear in the table?
7. Where should we place the centre of an ideal point source if the reflector is translated and rotated as a rigid body?

### Answers

1. Before correction the two halves are collinear. After correction the two slopes differ and approximate the changing tangent at two distinct radii.
2. Halving $h$ quarters the correction. Move by $-1/3840$ BU from each fresh midpoint.
3. No. The horizontal increments must have equal magnitude for a fixed nonzero quadratic coefficient. Arc length also depends on the varying slope.
4. The average of $(s-h/2)^3$ and $(s+h/2)^3$ is $s^3+3sh^2/4$. Subtracting gives $-3sh^2/4$.
5. Increasing only the Screw steps leaves the radial chords unchanged. Compare 8 × 128 with 16 × 64 in the measurement table above.
6. No. Preview measures a temporary duplicate. Position error is a length in BU. Reflected-ray deviation is an angle in degrees.
7. For rotation matrix $Q$ and translation $t$, the world focus is $Q(0,f,0)^\mathsf{T}+t$. Parenting a marker to the reflector and setting its local position to $(0,f,0)$ implements this for an identity parent inverse.
