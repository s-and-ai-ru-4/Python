# Ear-Clipping Polygon Triangulation — Explainer (`R23-T036`)

## 1. Core Idea

Given a simple polygon (non-self-intersecting) with $n \ge 3$ vertices $V_0, V_1, \dots, V_{n-1}$ ordered consistently (either clockwise or counter-clockwise), **ear clipping** decomposes the polygon into $n - 2$ triangles one triangle at a time:

1. **Determine polygon orientation (`direction`)**:
   Find the lowest vertex (smallest $y$, breaking ties by smallest $x$). Because it lies on the convex hull, the turn at this vertex from its predecessor to its successor reveals whether the vertex list is `clockwise` or `counter-clockwise`.
2. **Classify vertices (`is_convex`)**:
   A vertex $V_i$ is **convex** if the interior angle between edges $V_{i-1}V_i$ and $V_iV_{i+1}$ is $\le 180^\circ$ (checked via the sign of the 2D cross product, adjusted for polygon orientation). Otherwise it is **reflex**.
3. **Identify an ear (`is_ear`)**:
   Three consecutive vertices $(V_{i-1}, V_i, V_{i+1})$ form an **ear** if:
   - $V_i$ is convex, **and**
   - No other remaining polygon vertex lies inside or on the boundary of triangle $(V_{i-1}, V_i, V_{i+1})$ (`is_point_inside_triangle`, checked by comparing triangle area against the sum of sub-triangle areas).
4. **Clip and repeat (`triangulate_polygon`)**:
   Emit triangle $[V_{i-1}, V_i, V_{i+1}]$, remove $V_i$ from the polygon, and repeat until 3 vertices remain (the final triangle).

By **Meisters' Two-Ears Theorem**, every simple polygon with $n \ge 4$ vertices has at least two non-overlapping ears, so the loop always finds an ear and produces $n - 2$ triangles in $O(n^2)$ worst-case time and $O(n)$ space.

---

## 2. Diagram of the Algorithm

```mermaid
flowchart TD
    A["Input simple polygon (n vertices)"] --> B["Determine orientation via lowest vertex"]
    B --> C{"len(polygon) >= 3?"}
    C -- No --> D["Return triangles (n - 2 total)"]
    C -- Yes --> E["Scan vertices i = 0 .. len-1"]
    E --> F{"is_convex(prev, curr, next)?"}
    F -- No --> E
    F -- Yes --> G{"Any other vertex inside triangle?"}
    G -- Yes --> E
    G -- No --> H["Clip ear: append [prev, curr, next], pop(i)"]
    H --> C
```

---

## 3. Worked Example by Hand

Consider the 5-vertex concave polygon (an inverted chevron / notch at $V_3 = (2, 1)$):

$$V_0=(0,0),\quad V_1=(4,0),\quad V_2=(4,2),\quad V_3=(2,1),\quad V_4=(0,2)$$

1. **Orientation**:
   The lowest-leftmost vertex is $V_0=(0,0)$, with `prev` $= V_4=(0,2)$ and `next` $= V_1=(4,0)$.
   `cross_product((0,0), (4,0), (0,2))` $= (4-0)(2-0) - (0-0)(0-0) = +8 > 0 \implies$ `clockwise` (under the repo's `direction()` convention).
2. **Iteration 1** (polygon $[V_0, V_1, V_2, V_3, V_4]$):
   - $i=0$ ($V_0=(0,0)$): convex, but $V_3=(2,1)$ lies inside $\triangle(V_4, V_0, V_1) = \triangle((0,2),(0,0),(4,0))$? Check areas: main area $= 4$, sub-areas with $(2,1)$: $\triangle((2,1),(0,0),(4,0))=2$, $\triangle((0,2),(2,1),(4,0))=1$, $\triangle((0,2),(0,0),(2,1))=1$, sum $= 4 \implies$ **inside**! So $V_0$ is **not** an ear.
   - $i=1$ ($V_1=(4,0)$): convex, and $V_3=(2,1)$ is also on/inside $\triangle(V_0, V_1, V_2) = \triangle((0,0),(4,0),(4,2))$ (area $=4$, sub-areas $= 2+1+1=4$). Not an ear.
   - $i=2$ ($V_2=(4,2)$): convex, and neither $V_0=(0,0)$ nor $V_4=(0,2)$ lies inside $\triangle(V_1, V_2, V_3) = \triangle((4,0),(4,2),(2,1))$. **Ear found!**
   - **Clip $V_2$**: emit `[(4, 0), (4, 2), (2, 1)]`. Remaining: $[V_0, V_1, V_3, V_4]$.
3. **Iteration 2** (polygon $[(0,0), (4,0), (2,1), (0,2)]$):
   - $i=0$ ($V_0$): $V_3=(2,1)$ is still inside $\triangle((0,2),(0,0),(4,0))$? Wait: $V_3$ is a vertex of that triangle? No, $i=0$ has neighbors $V_4=(0,2)$ and $V_1=(4,0)$, so $V_3$ is an *other* vertex inside $\triangle(V_4, V_0, V_1)$. Not an ear.
   - $i=1$ ($V_1=(4,0)$): neighbors $V_0=(0,0)$ and $V_3=(2,1)$. Other vertex $V_4=(0,2)$ is outside $\triangle((0,0),(4,0),(2,1))$. **Ear found!**
   - **Clip $V_1$**: emit `[(0, 0), (4, 0), (2, 1)]`. Remaining: $[(0,0), (2,1), (0,2)]$.
4. **Iteration 3** (3 vertices left):
   - $i=0$ ($V_0=(0,0)$): convex, no other vertices exist. **Ear found!**
   - **Clip $V_0$**: emit `[(0, 2), (0, 0), (2, 1)]`. Remaining: 2 vertices $\implies$ stop.

Result: $5 - 2 = 3$ triangles:
`[[(4, 0), (4, 2), (2, 1)], [(0, 0), (4, 0), (2, 1)], [(0, 2), (0, 0), (2, 1)]]`.

---

## 4. Experiment: Convex, Concave, and Star-Shaped Polygons

We ran `triangulate_polygon` on three polygons and plotted the resulting triangulations with `matplotlib`:

| Polygon Type | Vertices ($n$) | Triangles Produced | Expected ($n - 2$) |
| --- | ---: | ---: | ---: |
| Convex pentagon | 5 | 3 | 3 |
| Concave chevron | 5 | 3 | 3 |
| Star-shaped 5-pointed star | 10 | 8 | 8 |

![Triangulation Experiment](triangulation_experiment.png)

---

## 5. Doctest Re-Derivation Walkthrough (Classmate Check)

Target doctest from `triangulate_polygon`:
`triangulate_polygon([(0, 3), (2, 2), (3, 0), (3, 3)])`
Expected: `[[(3, 3), (0, 3), (2, 2)], [(3, 3), (2, 2), (3, 0)]]`

- Lowest vertex is `(3, 0)` (index 2), `prev=(2, 2)`, `next=(3, 3)`.
- `cross_product((3, 0), (3, 3), (2, 2)) = (0)(-1) - (3)(-1) = +3 > 0` $\implies$ `clockwise`.
- Index `0` (`(0, 3)`): neighbors `(3, 3)` and `(2, 2)`. Convex and `(3, 0)` is outside $\triangle((3, 3), (0, 3), (2, 2))$. Clip `[(3, 3), (0, 3), (2, 2)]`.
- Remaining 3 vertices `[(2, 2), (3, 0), (3, 3)]`: index `0` (`(2, 2)`) is convex with no interior points, clipping `[(3, 3), (2, 2), (3, 0)]`.
- Matches the doctest output exactly ($4 - 2 = 2$ triangles).
