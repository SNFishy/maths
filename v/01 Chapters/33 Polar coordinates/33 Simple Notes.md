---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 33
page: "simple"
tags: ["oc/ch33", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 33"]]})
```

> [!tabs]
> [[33 Source Notes|Source]] **Simple** [[33 Derivations|Proofs]] [[33 Flashcards|Flashcards]] [[33 Practice Questions|Questions]] [[33 Exam Paper|Paper]] [[33 Definitions|Defs]] [[33 Equations|Eqns]] [[32 Simple Notes|◀ 32]] [[34 Simple Notes|34 ▶]]

# 33 · Polar coordinates (simple)

> [!lede]
> Chapter 33 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 33, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 33})
```

> [!oneline] In one sentence
> $x = r\cos\theta$, $y = r\sin\theta$; sketch by tabulating; area is $\frac12\int r^2d\theta$.

## What this chapter is about
Polar coordinates describe a point by its distance $r$ from the origin and its angle $\theta$, instead of $x$ and $y$. Curves that spiral or loop around the origin, like cardioids and roses, have simple polar equations.

## The ideas in plain words
### 33.1 Polar coordinates
$(r, \theta)$ converts to Cartesian by $x = r\cos\theta$, $y = r\sin\theta$, and back by $r^2 = x^2 + y^2$, $\tan\theta = \frac yx$ (check the quadrant). Usually $r \ge 0$.

### 33.2 Polar curves
To sketch $r = f(\theta)$, make a table of $\theta$ and $r$, and note where $r$ is largest, smallest and zero. $r = a$ is a circle, $\theta = \alpha$ is a half-line, $r = a(1 + \cos\theta)$ is a cardioid, $r = a\sin n\theta$ is a rose with petals.

### 33.3 Area
Area $= \frac12\int_\alpha^\beta r^2\,d\theta$, built from thin sectors rather than rectangles. Sketch first to get the right limits, and use $\cos2\theta$ identities to integrate $\sin^2$ and $\cos^2$.

### 33.4 Tangents
Tangents parallel to the initial line (horizontal) are where $\frac{dy}{d\theta} = 0$ with $y = r\sin\theta$. Tangents perpendicular to it (vertical) are where $\frac{dx}{d\theta} = 0$ with $x = r\cos\theta$.

## Worked example
> [!example] Convert $r = 4\cos\theta$ to Cartesian form
> Multiply by $r$: $r^2 = 4r\cos\theta$, so $x^2 + y^2 = 4x$, i.e. $(x - 2)^2 + y^2 = 4$, a circle with centre $(2, 0)$ and radius $2$.

> [!example] Area enclosed by $r = 2\theta$ for $0 \le \theta \le \pi$
> $\frac12\int_0^\pi 4\theta^2\,d\theta = \left[\frac{2\theta^3}{3}\right]_0^\pi = \frac{2\pi^3}{3}$.

## How exams test it
- Sketch a polar curve and find the area of a region (often minus a triangle or sector).
- Find the points where two polar curves meet.
- Find points where the tangent is parallel or perpendicular to the initial line.

## Quick summary

### Coordinates (33.1–33.2)
- [[33 Definitions#Pole|Pole]] and [[33 Definitions#Initial line|initial line]]; convert with $r\cos\theta$, $r\sin\theta$.
- Know circle, spiral, cardioid, rose.

### Area and tangents (33.3–33.4)
- Area $\frac12\int r^2d\theta$.
- Parallel tangent: $\frac{d}{d\theta}(r\sin\theta) = 0$.

### Common mistakes
- Forgetting the $\frac12$ or the square.
- Wrong limits for one loop.

### Links to related chapters
- [[28 Simple Notes|28 · Complex numbers]]: modulus–argument form is polar form.
- [[47 Simple Notes|47 · Multivariable calculus]]: polar double integrals.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 33})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 33, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
