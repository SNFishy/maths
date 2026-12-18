---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 33
page: "source"
tags: ["oc/ch33", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 33"]]})
```

> [!tabs]
> **Source** [[33 Simple Notes|Simple]] [[33 Derivations|Proofs]] [[33 Flashcards|Flashcards]] [[33 Practice Questions|Questions]] [[33 Exam Paper|Paper]] [[33 Definitions|Defs]] [[33 Equations|Eqns]] [[32 Source Notes|◀ 32]] [[34 Source Notes|34 ▶]]

# 33 · Polar coordinates

> [!lede]
> The full notes for chapter 33, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 33 · Source Notes
> Written for this site from the OCR A-level Further Mathematics specification (H245), with worked examples and exam links.
>
> **Read alongside:** OpenStax *Calculus Volume 2*, section 7.4 (area and arc length in polar coordinates)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 33, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 33})
```

## Contents
[[#33.1 Polar coordinates|33.1]] · [[#33.2 Polar curves|33.2]] · [[#33.3 Area|33.3]] · [[#33.4 Tangents|33.4]] · [[#33.5 Area in polar coordinates, step by step (after OpenStax 7.4)|33.5]]

## 33.1 Polar coordinates

> [!sec]- Read 33.1
> A point has polar coordinates $(r, \theta)$: distance $r$ from the **pole** $O$ and angle $\theta$ anticlockwise from the **initial line**. Convert with $x = r\cos\theta$, $y = r\sin\theta$, $r^2 = x^2 + y^2$, $\tan\theta = \frac yx$. At A-level usually $r \ge 0$.
>
> $x = r\cos\theta$, $y = r\sin\theta$, $r^2 = x^2 + y^2$. Converting a curve: replace and simplify. In Further Maths $r \ge 0$ is the usual convention, so parts of a curve where the formula gives $r < 0$ are simply not drawn.
>
> > [!example] Convert $r = 4\cos\theta$ to Cartesian
> > Multiply by $r$: $r^2 = 4r\cos\theta$, so $x^2 + y^2 = 4x$, i.e. $(x - 2)^2 + y^2 = 4$, a circle centre $(2, 0)$, radius $2$.


## 33.2 Polar curves

> [!sec]- Read 33.2
> $r = a$ is a circle; $\theta = \alpha$ is a half-line; $r = a\theta$ is a spiral; $r = a(1 + \cos\theta)$ is a cardioid; $r = a\cos\theta$ is a circle through the pole; $r = a\sin n\theta$ is a rose with petals. Sketch by tabulating $r$ for key $\theta$ and noting where $r = 0$ (the curve meets the pole, tangent along that $\theta$).
>
> To sketch, tabulate $r$ for key angles ($0, \frac\pi6, \frac\pi4, \frac\pi2, \dots$), note where $r = 0$ (the curve passes through the pole and the tangent there is the line $\theta =$ that angle), and where $r$ is greatest. $r = a(1 + k\cos\theta)$ is a cardioid for $k = 1$, has a dimple for $\frac12 < k < 1$, and is convex for $k \le \frac12$.


## 33.3 Area

> [!sec]- Read 33.3
> The area bounded by $r = f(\theta)$ between $\theta = \alpha$ and $\theta = \beta$ is $\frac12\int_\alpha^\beta r^2\,d\theta$. Use double-angle identities to integrate $\cos^2$ and $\sin^2$.
>
> > [!example] Area of the cardioid $r = a(1 + \cos\theta)$
> > $\frac12\int_0^{2\pi}a^2(1 + 2\cos\theta + \cos^2\theta)\,d\theta = \frac{a^2}{2}(2\pi + 0 + \pi) = \frac{3\pi a^2}{2}$.
>
> **Why $\frac12\int r^2d\theta$**: a thin sector of angle $\delta\theta$ has area about $\frac12r^2\delta\theta$.
>
> > [!example] Area of the cardioid $r = a(1 + \cos\theta)$
> > $\frac12\int_0^{2\pi}a^2(1 + 2\cos\theta + \cos^2\theta)\,d\theta = \frac{a^2}2\left[2\pi + 0 + \pi\right] = \frac{3\pi a^2}{2}$.
>
> > [!example] Area inside $r = 3\cos\theta$ and outside $r = 1 + \cos\theta$
> > They meet where $3\cos\theta = 1 + \cos\theta$, $\cos\theta = \frac12$, $\theta = \pm\frac\pi3$. Area $= \frac12\int_{-\pi/3}^{\pi/3}(9\cos^2\theta - (1 + \cos\theta)^2)d\theta = \int_0^{\pi/3}(8\cos^2\theta - 2\cos\theta - 1)\,d\theta = \left[3\theta + 2\sin2\theta - 2\sin\theta\right]_0^{\pi/3} = \pi$.


## 33.4 Tangents

> [!sec]- Read 33.4
> Tangents parallel to the initial line: $\frac{dy}{d\theta} = 0$ where $y = r\sin\theta$. Perpendicular: $\frac{dx}{d\theta} = 0$ where $x = r\cos\theta$.
>
> > [!example] Tangents of the cardioid parallel to the initial line
> > $y = a(1 + \cos\theta)\sin\theta$, $\frac{dy}{d\theta} = a(\cos\theta + \cos2\theta) = a(2\cos^2\theta + \cos\theta - 1) = a(2\cos\theta - 1)(\cos\theta + 1) = 0$. So $\cos\theta = \frac12$ ($\theta = \pm\frac\pi3$, $r = \frac{3a}2$) or $\cos\theta = -1$ (the pole, a cusp).


## 33.5 Area in polar coordinates, step by step (after OpenStax 7.4)

> [!sec]- Read 33.5
> OpenStax builds the polar area formula from thin **sectors** instead of rectangles. A sector of radius $r$ and angle $\Delta\theta$ has area $\frac12 r^2 \Delta\theta$, so adding them up and taking the limit gives
> $$A = \frac12 \int_\alpha^\beta r^2 \, d\theta.$$
> The hard part is almost never the integral. It is choosing $\alpha$ and $\beta$, so always **sketch the curve first** and find where $r = 0$ (where the curve passes through the pole).
>
> > [!example] The cardioid $r = 1 + \cos\theta$
> > The curve is traced once for $0 \le \theta \le 2\pi$.
> > $A = \frac12 \int_0^{2\pi} (1 + \cos\theta)^2 \, d\theta = \frac12 \int_0^{2\pi} \left(1 + 2\cos\theta + \tfrac12 + \tfrac12\cos 2\theta\right) d\theta = \frac12 \cdot 3\pi = \dfrac{3\pi}{2}$.
>
> > [!example] One petal of $r = \sin 2\theta$
> > $r = 0$ at $\theta = 0$ and $\theta = \frac{\pi}{2}$, so one petal is $0 \le \theta \le \frac{\pi}{2}$.
> > $A = \frac12 \int_0^{\pi/2} \sin^2 2\theta \, d\theta = \frac14 \int_0^{\pi/2} (1 - \cos 4\theta) \, d\theta = \dfrac{\pi}{8}$.

## Key Terms

[[33 Definitions#Polar coordinates|polar coordinates]], [[33 Definitions#Pole|pole]], [[33 Definitions#Initial line|initial line]], [[33 Definitions#Cardioid|cardioid]], [[33 Definitions#Polar curve|polar curve]]

## Summary

Describe points by distance $r$ and angle $\theta$; sketch polar curves and find areas with $\frac12\int r^2d\theta$.

---
Worked problems are in [[33 Practice Questions]] and the chapter paper is [[33 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 33})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 33, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
