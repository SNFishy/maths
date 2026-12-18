---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 7
page: "simple"
tags: ["oc/ch07", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 7"]]})
```

> [!tabs]
> [[07 Source Notes|Source]] **Simple** [[07 Derivations|Proofs]] [[07 Flashcards|Flashcards]] [[07 Practice Questions|Questions]] [[07 Exam Paper|Paper]] [[07 Definitions|Defs]] [[07 Equations|Eqns]] [[06 Simple Notes|◀ 6]] [[08 Simple Notes|8 ▶]]

# 7 · Straight lines and circles (simple)

> [!lede]
> Chapter 7 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 7, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 7})
```

> [!oneline] In one sentence
> Perpendicular gradients multiply to $-1$; complete the square to find a circle's centre and radius; a tangent is perpendicular to the radius.

## What this chapter is about
Coordinate geometry turns shapes into equations. A straight line is $y = mx + c$; a circle is $(x - a)^2 + (y - b)^2 = r^2$. Once shapes are equations, you can find intersections, tangents and distances with algebra.

## The ideas in plain words
### 7.1 Straight lines
The gradient is $m = \dfrac{y_2 - y_1}{x_2 - x_1}$. With a gradient and a point, use $y - y_1 = m(x - x_1)$. Parallel lines have equal gradients; perpendicular lines have gradients that multiply to $-1$ (so $m_2 = -\frac{1}{m_1}$). The midpoint is the average of the coordinates and the distance comes from Pythagoras.

### 7.2 Circles
The circle with centre $(a, b)$ and radius $r$ is $(x - a)^2 + (y - b)^2 = r^2$. If you are given the expanded form, e.g. $x^2 + y^2 - 4x + 6y - 3 = 0$, **complete the square** in $x$ and in $y$ to find the centre and radius.

### 7.3 Circle properties
Three facts from GCSE geometry do most of the work. A tangent is perpendicular to the radius at the point of contact. The perpendicular from the centre to a chord bisects the chord. The angle in a semicircle is a right angle.

## Worked example
> [!example] Find the centre and radius of $x^2 + y^2 - 4x + 6y - 3 = 0$
> $(x - 2)^2 - 4 + (y + 3)^2 - 9 - 3 = 0$, so $(x - 2)^2 + (y + 3)^2 = 16$. Centre $(2, -3)$, radius $4$.

> [!example] Tangent to $x^2 + y^2 = 25$ at $(3, 4)$
> The radius has gradient $\frac43$, so the tangent has gradient $-\frac34$.
> $y - 4 = -\frac34(x - 3)$, which simplifies to $3x + 4y = 25$.

## How exams test it
- Find the equation of a perpendicular bisector, then use it to find a circle's centre.
- Show that a line is a tangent: substitute and show the discriminant is zero.
- Find where a line meets a circle, often with a surd answer.

## Quick summary

### Lines (7.1)
- $y - y_1 = m(x - x_1)$; [[07 Definitions#Perpendicular|perpendicular]]: $m_1m_2 = -1$.

### Circles (7.2–7.3)
- $(x - a)^2 + (y - b)^2 = r^2$.
- [[07 Definitions#Tangent to a circle|Tangent]] ⟂ radius; [[07 Definitions#Perpendicular bisector|perpendicular bisector]] of a chord through the centre.

### Common mistakes
- Radius from $(x - 3)^2 + (y + 1)^2 = 16$ is 4, not 16.
- Sign of centre: $(x + 2)^2$ means $a = -2$.

### Links to related chapters
- [[13 Simple Notes|13 · Vectors]]: lines in vector form.
- [[33 Simple Notes|33 · Polar coordinates]]: circles as $r = 2a\cos\theta$.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 7})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 7, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
