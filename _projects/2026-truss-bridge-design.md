---
layout: project
title: Lightweight Pedestrian Truss Bridge
description: Designing a 12 m aluminum Pratt truss footbridge for a 30 kN pedestrian load at minimum weight
technologies:
  - Truss analysis
  - Python
  - Unit-load method
featured: true
image: /assets/images/hero.png
imagealt: Elevation of a six-panel Pratt truss on pin and roller supports, with tension members in blue and compression members in red
---

*ENGRD 2020: Mechanics of Solids · Fall 2026 · Design project*

## Executive summary

The Ithaca community needs a lightweight pedestrian bridge to cross a 12 m gorge. I designed the two main trusses as planar, pin-jointed **Pratt trusses that are 2.0 m deep with six 2 m panels**, built from **6061-T6 aluminum round tube** in three sizes. The design carries the full 30 kN pedestrian load plus its own weight with a **minimum factor of safety of 2.29** (buckling of the compression verticals L2–U2 and L4–U4). Midspan deflection is **14.4 mm**, against a 25 mm limit. The two trusses together weigh **68.6 kg**, down from 400 kg for my first concept.

| Requirement | Specification | This design | Status |
|---|---|---|:--:|
| Span | 12 m | 12.0 m | True |
| Truss height | 2.0–3.0 m | 2.0 m | True |
| Bridge width | 2.0 m | 2.0 m (truss spacing) | True |
| Total vertical load | 30 kN, uniform | 15 kN per truss + self-weight | True |
| Minimum factor of safety | 2.0 | 2.29 (governing member) | True |
| Maximum vertical deflection | 25 mm | 14.4 mm | True |
| Supports | Pin and roller | Pin at L0, roller at L6 | True |
| Configuration | Planar, pin-jointed, rigid, symmetric | m = 21, j = 12, m = 2j − 3 | True |
| **Structural mass (both trusses)** | Minimize | **68.6 kg** | — |

## Design objectives and assumptions

**Objective:** minimize the total mass of the two trusses while meeting every requirement above.

Assumptions:

- **Load path.** The deck rests on transverse floor beams at each bottom-chord panel point. The 30 kN pedestrian load is split equally between the two trusses (15 kN each), and each truss receives it as point loads at its bottom joints: 15 kN / 6 = **2.50 kN** at each interior joint and **1.25 kN** at each end joint. This is the same as a uniform load of 1.25 kN/m along each truss.
- **Self-weight.** Each member's weight (ρ·g·A·L) is split in half and applied to its two end joints. Because the member sizes depend on the forces and the forces depend on the member weights, I repeated the sizing until it converged.
- **Members** are straight and two-force, joined by frictionless pins, and loaded only at the joints. Self-weight bending of individual members is neglected.
- **Factor of safety (FS = 2.0)** is applied to both failure modes:
  - yielding: FS = σ<sub>y</sub>·A / &#124;F&#124;
  - Euler buckling of compression members (pinned ends, K = 1): FS = P<sub>cr</sub> / &#124;F&#124;, with P<sub>cr</sub> = π²EI / L²
- **Practical limits** beyond the course requirements: L/r ≤ 200 for compression and L/r ≤ 300 for tension members (common steel-design guidance, so that tension members are not floppy), and D/t ≤ 30 so that thin tube walls do not wrinkle locally before the tube buckles as a whole.
- **Out-of-plane behavior** (lateral bracing, wind) is outside the planar analysis. It is addressed in the recommendations.

## Initial sketches and proposed geometry

I compared the three classic flat-chord bridge trusses. All three are statically determinate (m = 2j − 3) and symmetric about midspan.

![Line sketches of Pratt, Howe and Warren trusses, each with six panels on pin and roller supports]({{ "/assets/images/concepts.png" | relative_url }})

Before calculating anything, I expected the **Pratt** to win. Under gravity load it puts its long diagonals in **tension** and its short verticals in **compression**. The Howe does the opposite. Buckling capacity drops with 1/L², so a design that puts the long members in compression pays a large weight penalty. The Warren has no verticals, but each of its compression diagonals is long.

Rather than pick by intuition alone, I wrote a Python script ([truss.py]({{ "/assets/truss.py" | relative_url }})) that solves any planar pin-jointed truss with the direct stiffness method. It then gives every member the lightest tube from a catalog of standard 6061-T6 and A500 round tubes that meets all the checks above. I ran **36 candidate designs**: 3 truss types × 3 heights (2.0, 2.5, 3.0 m) × 2 panel counts (4, 6) × 2 materials. Each candidate used one tube size per member type (top chord, bottom chord, end posts, verticals, diagonals) so it could realistically be built.

![Two line charts of total truss mass against height for Pratt, Howe and Warren trusses with 4 and 6 panels, in aluminum and in steel. Six-panel Pratt at 2.0 m is lightest in both materials.]({{ "/assets/images/study.png" | relative_url }})

What the study showed:

- **Pratt was the lightest truss type at every height, in both materials**, which confirmed the tension-diagonal reasoning.
- **Shorter was lighter**, which surprised me. A taller truss has smaller chord forces (F<sub>chord</sub> ≈ M/H), but its verticals, diagonals and end posts get longer. For this light load, most members are sized by minimum practical tube size and by buckling, not by stress. The extra length therefore costs more than the lower chord force saves.
- **Six panels usually beat four** (the exception was the 3.0 m steel truss). Shorter panels mean shorter compression members in the top chord, and buckling capacity rises with 1/L².

## Dimensioned engineering drawing

![Dimensioned elevation of the final six-panel Pratt truss: 12 000 mm span, 2000 mm panels, 2000 mm height. Joints are labeled L0–L6 on the bottom and U1–U5 on the top, with a member section table and a 2000 mm wide cross-section.]({{ "/assets/images/drawing.png" | relative_url }})

Joints along the bottom chord are labeled L0–L6 and joints along the top chord U1–U5. The bridge uses two identical trusses spaced 2.0 m apart, connected by floor beams at every bottom panel point.

## Free-body diagrams

![Free-body diagram of one truss showing the joint loads at L0 through L6 and support reactions Ax = 0, Ay = 7.67 kN, Gy = 7.67 kN]({{ "/assets/images/fbd.png" | relative_url }})

**Support reactions** for one truss, including self-weight:

- Total load = 15.00 kN (deck) + 0.337 kN (self-weight) = 15.337 kN
- ΣF<sub>x</sub> = 0 → **A<sub>x</sub> = 0**
- ΣM<sub>A</sub> = 0, and by symmetry → **A<sub>y</sub> = G<sub>y</sub> = 7.67 kN**

**Sample hand calculation, joint L0.** Joint L0 carries a downward load of 1.27 kN, the reaction A<sub>y</sub> = 7.67 kN, the end post L0–U1 at 45°, and the bottom chord L0–L1:

<p style="text-align:center;">
ΣF<sub>y</sub> = 0: F<sub>L0–U1</sub>·sin45° + 7.67 − 1.27 = 0 → <strong>F<sub>L0–U1</sub> = −9.04 kN (C)</strong><br>
ΣF<sub>x</sub> = 0: F<sub>L0–L1</sub> + F<sub>L0–U1</sub>·cos45° = 0 → <strong>F<sub>L0–L1</sub> = +6.39 kN (T)</strong>
</p>

These match the computer solution in the table below, which I used as a check on the code. I also cut a section through the middle panel to check the top-chord force: the bending moment at L3 divided by the 2 m depth gives about 11.5 kN of compression in U2–U3, which matches as well.

## Complete member-force analysis

![Truss with every member colored by force type, blue for tension and red for compression, with line thickness scaled by force and each member labeled with its force in kN. The top chord carries up to 11.51 kN compression and the bottom chord up to 10.23 kN tension.]({{ "/assets/images/member-forces.png" | relative_url }})

Results for the final design, including self-weight. All 21 members are listed (T = tension, C = compression); the forces are symmetric about U3–L3. **Bold** values are the smallest factors of safety.

| Member | Type | Tag | L (m) | Force (kN) | σ (MPa) | FS yield | P<sub>cr</sub> (kN) | FS buckling | L/r |
|---|---|:-:|--:|--:|--:|--:|--:|--:|--:|
| L0–L1 | Bottom chord | B | 2.000 | 6.39 T | +51.9 | 5.3 | — | — | 238 |
| L1–L2 | Bottom chord | B | 2.000 | 6.39 T | +51.9 | 5.3 | — | — | 238 |
| L2–L3 | Bottom chord | B | 2.000 | 10.23 T | +83.0 | 3.3 | — | — | 238 |
| L3–L4 | Bottom chord | B | 2.000 | 10.23 T | +83.0 | 3.3 | — | — | 238 |
| L4–L5 | Bottom chord | B | 2.000 | 6.39 T | +51.9 | 5.3 | — | — | 238 |
| L5–L6 | Bottom chord | B | 2.000 | 6.39 T | +51.9 | 5.3 | — | — | 238 |
| U1–U2 | Top chord | A | 2.000 | 10.23 C | -17.7 | 15.6 | 45.1 | 4.4 | 93 |
| U2–U3 | Top chord | A | 2.000 | 11.51 C | -19.9 | 13.9 | 45.1 | 3.9 | 93 |
| U3–U4 | Top chord | A | 2.000 | 11.51 C | -19.9 | 13.9 | 45.1 | 3.9 | 93 |
| U4–U5 | Top chord | A | 2.000 | 10.23 C | -17.7 | 15.6 | 45.1 | 4.4 | 93 |
| L0–U1 | End post | A | 2.828 | 9.04 C | -15.6 | 17.7 | 22.5 | **2.49** | 132 |
| U5–L6 | End post | A | 2.828 | 9.04 C | -15.6 | 17.7 | 22.5 | **2.49** | 132 |
| L1–U1 | Vertical | C | 2.000 | 2.51 T | +16.1 | 17.2 | — | — | 188 |
| L2–U2 | Vertical | C | 2.000 | 1.32 C | -8.5 | 32.7 | 3.0 | **2.29** | 188 |
| L3–U3 | Vertical | C | 2.000 | ≈ 0 | -0.2 | — | — | — | 188 |
| L4–U4 | Vertical | C | 2.000 | 1.32 C | -8.5 | 32.7 | 3.0 | **2.29** | 188 |
| L5–U5 | Vertical | C | 2.000 | 2.51 T | +16.1 | 17.2 | — | — | 188 |
| L3–U4 | Diagonal | C | 2.828 | 1.81 T | +11.6 | 23.8 | — | — | 265 |
| L4–U5 | Diagonal | C | 2.828 | 5.42 T | +34.7 | 7.9 | — | — | 265 |
| U1–L2 | Diagonal | C | 2.828 | 5.42 T | +34.7 | 7.9 | — | — | 265 |
| U2–L3 | Diagonal | C | 2.828 | 1.81 T | +11.6 | 23.8 | — | — | 265 |

Observations:

- The **chords carry the bending**: the top chord is in compression and the bottom chord in tension, both largest at midspan where the bending moment is greatest.
- The **diagonals carry the shear**, so they are most heavily loaded near the supports (5.42 kN) and lightly loaded near midspan (1.81 kN).
- The **center vertical U3–L3 carries almost no force** (the small value comes from self-weight only). Under this symmetric load it does almost nothing, but I kept it because it supports the floor beam at L3 and braces the top chord at U3.
- Verticals L1–U1 and L5–U5 are in **tension**, because they hang the floor-beam load at L1 and L5 up to the top chord.

## Material and cross-section selection

**Cross-section: round tube.** For a given area, a hollow round section has a much larger radius of gyration than a solid rod, so it resists buckling far better. It is equally stiff in every direction, so it has no weak buckling axis, and it is widely available in standard sizes.

**Material: 6061-T6 aluminum vs. A500 Grade B steel.**

| Property | 6061-T6 aluminum | A500 Gr. B steel |
|---|--:|--:|
| Yield strength σ<sub>y</sub> (MPa) | 276 | 290 |
| Elastic modulus E (GPa) | 68.9 | 200 |
| Density ρ (kg/m³) | 2 700 | 7 850 |
| Strength / density, σ<sub>y</sub>/ρ (kN·m/kg) | **102** | 37 |
| Stiffness / density, E/ρ (MN·m/kg) | 25.5 | 25.5 |
| **Final Pratt truss mass, both trusses** | **68.6 kg** | 132.0 kg |

The two metals have almost exactly the same stiffness-to-weight ratio, but aluminum has nearly three times the strength-to-weight ratio. Most members here are limited by yield or minimum size rather than stiffness, so **aluminum cuts the mass roughly in half**. Steel's main advantage would be deflection (it deflects only 6.9 mm), but aluminum already meets the 25 mm limit comfortably, so that advantage is not worth the extra weight. Aluminum also does not rust, which matters for a bridge over a wet gorge.

**Final sections.** Each member type uses one tube size, chosen as the lightest catalog tube that passes every check:

| Tag | Members | Section (6061-T6 round tube) | A (mm²) | I (mm⁴) | Total length per truss (m) | Mass per truss (kg) |
|:-:|---|---|--:|--:|--:|--:|
| A | Top chord U1–U5 + end posts | 2.50" OD × 0.120" wall (63.5 × 3.05 mm) | 579 | 265,100 | 13.66 | 21.34 |
| B | Bottom chord L0–L6 | 1.00" OD × 0.065" wall (25.4 × 1.65 mm) | 123 | 8,726 | 12.00 | 3.99 |
| C | Verticals + interior diagonals | 1.25" OD × 0.065" wall (31.8 × 1.65 mm) | 156 | 17,732 | 21.31 | 8.98 |
| | **One truss** | | | | 46.97 | **34.3** |
| | **Both trusses** | | | | 93.94 | **68.6** |

- **A, the compression chord and end posts (2.50″ × 0.120″)**, are sized by buckling. The end posts govern this group: they are the longest compression members (2.83 m), carry 9.04 kN, and have FS = 2.5 against buckling. A smaller 2.00″ × 0.120″ tube fell just short (FS < 2 on the top chord). The thinner 2.50″ × 0.083″ was ruled out by the D/t ≤ 30 local-buckling limit.
- **B, the bottom chord (1.00″ × 0.065″)**, is sized by yield: 10.23 kN over 123 mm² gives 83 MPa, for FS = 3.3. It is also kept near the tension slenderness limit (L/r = 238).
- **C, the verticals and diagonals (1.25″ × 0.065″)**, are sized by slenderness and buckling limits. Their forces are small, but a 2.83 m diagonal needs enough radius of gyration (L/r = 265 ≤ 300), and the compression verticals L2–U2 and L4–U4 (1.32 kN) are the governing members of the whole truss, with buckling FS = 2.29.

## Vertical deflection: unit-load (virtual work) method

To find the vertical deflection at joint L3 (midspan, where it is largest), I applied a **1 kN virtual load downward at L3** and found the resulting internal member forces *f*. By virtual work:

<p style="text-align:center; font-size:1.25rem;"><strong>1 · Δ = Σ (F · f · L) / (A · E)</strong></p>

where *F* is the real member force (with self-weight), *f* is the member force caused by the unit load, and A and E are each member's area and modulus.

| Member | L (m) | A (mm²) | F (kN) | f (kN/kN) | F·f·L / (A·E) (mm) |
|---|--:|--:|--:|--:|--:|
| L0–L1 | 2.000 | 123.2 | +6.39 | +0.500 | 0.753 |
| L1–L2 | 2.000 | 123.2 | +6.39 | +0.500 | 0.753 |
| L2–L3 | 2.000 | 123.2 | +10.23 | +1.000 | 2.410 |
| L3–L4 | 2.000 | 123.2 | +10.23 | +1.000 | 2.410 |
| L4–L5 | 2.000 | 123.2 | +6.39 | +0.500 | 0.753 |
| L5–L6 | 2.000 | 123.2 | +6.39 | +0.500 | 0.753 |
| U1–U2 | 2.000 | 578.9 | -10.23 | -1.000 | 0.513 |
| U2–U3 | 2.000 | 578.9 | -11.51 | -1.500 | 0.866 |
| U3–U4 | 2.000 | 578.9 | -11.51 | -1.500 | 0.866 |
| U4–U5 | 2.000 | 578.9 | -10.23 | -1.000 | 0.513 |
| L0–U1 | 2.828 | 578.9 | -9.04 | -0.707 | 0.453 |
| U5–L6 | 2.828 | 578.9 | -9.04 | -0.707 | 0.453 |
| L1–U1 | 2.000 | 156.1 | +2.51 | +0.000 | 0.000 |
| L2–U2 | 2.000 | 156.1 | -1.32 | -0.500 | 0.123 |
| L3–U3 | 2.000 | 156.1 | -0.03 | +0.000 | 0.000 |
| L4–U4 | 2.000 | 156.1 | -1.32 | -0.500 | 0.123 |
| L5–U5 | 2.000 | 156.1 | +2.51 | +0.000 | 0.000 |
| L3–U4 | 2.828 | 156.1 | +1.81 | +0.707 | 0.336 |
| L4–U5 | 2.828 | 156.1 | +5.42 | +0.707 | 1.009 |
| U1–L2 | 2.828 | 156.1 | +5.42 | +0.707 | 1.009 |
| U2–L3 | 2.828 | 156.1 | +1.81 | +0.707 | 0.336 |
| **Sum** | | | | | **14.43** |

**Δ<sub>L3</sub> = 14.43 mm < 25 mm **

The direct stiffness solution gives the same result (14.44 mm), which serves as an independent check. Two patterns stand out:

- **The bottom chord contributes about 54% of the deflection.** It has the smallest area and carries large forces in both the real and virtual load cases, so it is the place to add material if the bridge ever needs to be stiffer.
- **L1–U1, L5–U5 and U3–L3 contribute nothing.** Their virtual force *f* is zero (or their real force is), so they do not affect the deflection at L3.

![The undeformed truss in gray and the deformed shape in blue, magnified 40 times. The maximum deflection is 14.4 mm at L3.]({{ "/assets/images/deflection.png" | relative_url }})

## Total structural mass

m = Σ ρ·A<sub>i</sub>·L<sub>i</sub> over all 21 members (full breakdown in the table above):

- **One truss: 34.3 kg** (self-weight 337 N, only 2.2% of the 15 kN it carries)
- **Both trusses: 68.6 kg**

These figures do not include the deck, floor beams, gusset plates, or bolts (see recommendations).

## Comparison of design iterations

| # | Change | Mass, both trusses (kg) | Max deflection (mm) | Change in mass |
|:-:|---|--:|--:|--:|
| 1 | Howe, H = 3.0 m, 4 panels, steel, one section for every member | 400 | 1.7 | — |
| 2 | Same geometry, one section per member type | 236 | 4.0 | -41% |
| 3 | Switch to Pratt | 198 | 2.7 | -16% |
| 4 | Lower to H = 2.0 m, 6 panels | 132 | 6.9 | -33% |
| 5 | Change material to 6061-T6 aluminum **(final)** | 69 | 14.4 | -48% |

![Horizontal bar chart of total mass for the five design iterations, falling from 400 kg to 69 kg]({{ "/assets/images/iterations.png" | relative_url }})

1. **One section everywhere** is the simplest to build, but every member is as large as the worst-case member needs, which wastes material.
2. **Grouping sections by member type** cut the mass by 41%, the largest gain that did not involve changing the geometry or material.
3. **Pratt instead of Howe** puts the long diagonals in tension. This saved another 16% with no other change.
4. **Lower height and more panels** shortened the compression members, which matters most because buckling capacity drops with 1/L².
5. **Aluminum** has about three times the strength-to-weight ratio of steel, which halved the mass again.

**Iterations I considered and rejected:**

- *Sizing every member individually* would give 65.3 kg, saving only 3.3 kg (5%). That is not worth needing more tube sizes and connection details.
- *H = 2.5 m* weighs 73.6 kg (+4.9 kg) but deflects only 10.4 mm. This becomes relevant in the recommendations below.

## Final design and engineering recommendations

![Final six-panel aluminum Pratt truss, colored blue for tension and red for compression]({{ "/assets/images/hero.png" | relative_url }})

**Final design:** two identical six-panel Pratt trusses, 12 m long and 2.0 m deep, spaced 2.0 m apart, built from 6061-T6 aluminum round tube in three sizes (2.50" × 0.120", 1.00" × 0.065", and 1.25" × 0.065").
**Total mass 68.6 kg · minimum FS 2.29 · midspan deflection 14.4 mm.**

Recommendations before the design goes to construction:

1. **Brace the top chord laterally.** The planar analysis checks buckling only in the plane of the truss. Out of plane, the compression chord is braced only where the structure holds it in place. A 2.0 m deep truss is too short for overhead cross-bracing that pedestrians could walk under, so it would have to work as a "pony truss" with stiff U-shaped frames (floor beam plus verticals) holding the top chord in place. Alternatively, raising the depth to **2.5 m** (+4.9 kg) would leave room for overhead bracing. I would recommend the 2.5 m version if overhead bracing is preferred.
2. **Bolt the connections; do not weld them.** Welding 6061-T6 weakens the metal next to the weld to roughly half its yield strength. Bolted gusset plates at each joint keep the full T6 strength and match the pin-joint assumption better.
3. **Check the deck system and connections separately.** This design covers the main trusses only. The deck, floor beams, gusset plates and bolts still need to be designed, and their weight added to the self-weight load. With FS ≥ 2.29 on every member and 10.6 mm of spare deflection, the trusses have some reserve, but these loads should be checked explicitly.
4. **Check vibration.** Light aluminum footbridges can feel bouncy. Pedestrian bridge guidelines typically recommend a lowest vertical natural frequency above about 3 Hz, so a modal check of the final structure is advised.
5. **Check other load cases.** Uneven crowd loading (people on only one half of the bridge), snow, and wind on the trusses can produce different member forces. In particular, the near-zero center vertical and the light interior diagonals may see force reversals under half-span loading.

## Analysis code

All the numbers on this page were produced by a single script: [truss.py]({{ "/assets/truss.py" | relative_url }}). The core of the unit-load calculation is:

```python
def unit_load(d, node):
    """Virtual-work deflection at a bottom-chord node: delta = sum(F f L / AE)."""
    Fu = np.zeros(2 * len(d["nodes"])); Fu[2 * node + 1] = -1.0      # unit virtual load
    _, fu, _ = solve(d["nodes"], d["mem"], d["A"], d["M"]["E"], Fu, d["n"])
    terms = d["f"] * fu * d["Lm"] / (d["A"] * d["M"]["E"])
    return fu, terms, terms.sum()
```
