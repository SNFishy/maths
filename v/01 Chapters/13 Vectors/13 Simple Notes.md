---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 13
page: "simple"
tags: ["oc/ch13", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 13"]]})
```

> [!tabs]
> [[13 Source Notes|Source]] **Simple** [[13 Derivations|Proofs]] [[13 Flashcards|Flashcards]] [[13 Practice Questions|Questions]] [[13 Exam Paper|Paper]] [[13 Definitions|Defs]] [[13 Equations|Eqns]] [[12 Simple Notes|◀ 12]] [[14 Simple Notes|14 ▶]]

# 13 · Vectors (simple)

> [!lede]
> Chapter 13 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 13, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 13})
```

> [!oneline] In one sentence
> Work in components: add and scale component by component, $|\mathbf a|$ by Pythagoras, and $\overrightarrow{AB} = \mathbf b - \mathbf a$.

## What this chapter is about
A vector has both **size** and **direction**, like a displacement of 5 m north-east. Vectors let you describe positions and movements in 2D and 3D and prove geometric facts (parallel lines, midpoints, collinear points) with algebra.

## The ideas in plain words
### 13.1 Vectors and scalars
A scalar is just a size (mass, speed, distance). A vector has a size and a direction (force, velocity, displacement). In column form $\binom{3}{4}$ or as $3\mathbf i + 4\mathbf j$. Its **magnitude** is found by Pythagoras: $\sqrt{3^2 + 4^2} = 5$.

### 13.2 Adding and scaling
Add vectors nose-to-tail, or add the components. Multiplying by a number scales the length; a negative number reverses the direction. Two vectors are **parallel** if one is a multiple of the other.

### 13.3 Position vectors
The position vector of $A$ is $\overrightarrow{OA} = \mathbf a$. The vector from $A$ to $B$ is $\overrightarrow{AB} = \mathbf b - \mathbf a$ ("end minus start"). The midpoint of $AB$ has position vector $\frac12(\mathbf a + \mathbf b)$.

### 13.4 Direction and geometry
A unit vector has length $1$: divide a vector by its magnitude. The angle a vector makes with $\mathbf i$ comes from $\tan\theta = \frac{y}{x}$. To show three points are collinear, show $\overrightarrow{AB}$ is a multiple of $\overrightarrow{AC}$.

### 13.5 Vectors in mechanics
Forces, velocities and accelerations are all vectors. The resultant of several forces is their sum, and an object is in equilibrium when that sum is $\mathbf 0$.

## Worked example
> [!example] $A(1, 2)$, $B(4, 6)$. Find $|\overrightarrow{AB}|$ and the unit vector in its direction.
> $\overrightarrow{AB} = \binom{3}{4}$, $|\overrightarrow{AB}| = 5$, unit vector $\frac15\binom34 = \binom{0.6}{0.8}$.

> [!example] Show $A(1, 1)$, $B(3, 4)$, $C(7, 10)$ are collinear
> $\overrightarrow{AB} = \binom23$, $\overrightarrow{AC} = \binom69 = 3\overrightarrow{AB}$. They are parallel and share the point $A$, so the points lie on one line.

## How exams test it
- Geometry proofs: express a route as a sum of known vectors and show a ratio or parallel result.
- Magnitude and direction of a resultant force or velocity.
- 3D position vectors and distance between two points.

## Quick summary

### Basics (13.1–13.2)
- [[13 Definitions#Magnitude|Magnitude]] by Pythagoras; [[13 Definitions#Unit vector|unit vector]] $\mathbf a/|\mathbf a|$.
- Parallel means scalar multiple.

### Position vectors (13.3–13.4)
- $\overrightarrow{AB} = \mathbf b - \mathbf a$; midpoint $\frac12(\mathbf a + \mathbf b)$.
- Collinear: one of $\overrightarrow{AB}, \overrightarrow{AC}$ is a multiple of the other.
- Compare coefficients of non-parallel vectors.

### Common mistakes
- Writing $\overrightarrow{AB} = \mathbf a - \mathbf b$.
- Using $\tan^{-1}$ without checking the quadrant.

### Links to related chapters
- [[31 Simple Notes|31 · Further vectors]]: lines, planes, scalar and vector products.
- [[25 Simple Notes|25 · Forces and Newton's laws]]: forces as vectors.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 13})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 13, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
