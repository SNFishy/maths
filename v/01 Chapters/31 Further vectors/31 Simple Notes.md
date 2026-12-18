---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 31
page: "simple"
tags: ["oc/ch31", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 31"]]})
```

> [!tabs]
> [[31 Source Notes|Source]] **Simple** [[31 Derivations|Proofs]] [[31 Flashcards|Flashcards]] [[31 Practice Questions|Questions]] [[31 Exam Paper|Paper]] [[31 Definitions|Defs]] [[31 Equations|Eqns]] [[30 Simple Notes|◀ 30]] [[32 Simple Notes|32 ▶]]

# 31 · Further vectors (simple)

> [!lede]
> Chapter 31 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 31, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 31})
```

> [!oneline] In one sentence
> Dot products give angles and perpendicularity, cross products give normals and areas, and lines and planes are points plus directions or normals.

## What this chapter is about
This chapter takes vectors into 3D geometry: angles using the scalar product, equations of lines and planes, the vector product, and shortest distances.

## The ideas in plain words
### 31.1 The scalar product
$\mathbf a \cdot \mathbf b = a_1b_1 + a_2b_2 + a_3b_3 = |\mathbf a||\mathbf b|\cos\theta$. Use it to find angles, and remember that perpendicular vectors have scalar product $0$.

### 31.2 Lines in 3D
$\mathbf r = \mathbf a + \lambda\mathbf d$: start at point $\mathbf a$ and move any multiple of the direction $\mathbf d$. Two lines in 3D can be parallel, intersecting, or **skew** (neither). To check, set them equal and see if the three equations are consistent.

### 31.3 Planes
A plane is fixed by a point and a **normal** vector $\mathbf n$ perpendicular to it: $\mathbf r \cdot \mathbf n = \mathbf a \cdot \mathbf n$, or $ax + by + cz = d$ with $\mathbf n = (a, b, c)$. The angle between two planes is the angle between their normals.

### 31.4 The vector product
$\mathbf a \times \mathbf b$ is a vector perpendicular to both, with length $|\mathbf a||\mathbf b|\sin\theta$ (the area of the parallelogram). It is the quickest way to find a normal to a plane through three points.

### 31.5 Distances
Distance from a point to a plane: $\frac{|ax_0 + by_0 + cz_0 - d|}{\sqrt{a^2 + b^2 + c^2}}$. Shortest distance between skew lines: project the vector between them onto the common perpendicular $\mathbf d_1 \times \mathbf d_2$.

## Worked example
> [!example] Angle between $\mathbf a = (1, 2, 2)$ and $\mathbf b = (2, -1, 2)$
> $\mathbf a \cdot \mathbf b = 2 - 2 + 4 = 4$; $|\mathbf a| = |\mathbf b| = 3$. $\cos\theta = \frac49$, $\theta = 63.6°$.

> [!example] Distance from $(1, 2, 3)$ to the plane $2x - y + 2z = 5$
> $\frac{|2 - 2 + 6 - 5|}{\sqrt{4 + 1 + 4}} = \frac13$.

## How exams test it
- Show two lines are skew, or find their point of intersection.
- Find where a line meets a plane, and the angle between them (use $\sin$, since $\mathbf n$ is perpendicular to the plane).
- Equation of a plane through three points using the vector product.

## Quick summary

### Products (31.1, 31.4)
- [[31 Definitions#Scalar product|Dot]] $= |\mathbf a||\mathbf b|\cos\theta$; [[31 Definitions#Vector product|cross]] is perpendicular, size $|\mathbf a||\mathbf b|\sin\theta$.

### Lines and planes (31.2–31.3)
- $\mathbf r = \mathbf a + \lambda\mathbf d$; $\mathbf r\cdot\mathbf n = d$.
- [[31 Definitions#Skew lines|Skew]]: not parallel, don't meet.

### Distances (31.5)
- Point–plane: $\frac{|\mathbf n\cdot\mathbf p - d|}{|\mathbf n|}$.

### Common mistakes
- Using the line–normal angle as the line–plane angle.
- Order in the cross product (sign).

### Links to related chapters
- [[13 Simple Notes|13 · Vectors]]: basics.
- [[48 Simple Notes|48 · Vector calculus]]: vectors with calculus.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 31})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 31, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
