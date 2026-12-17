---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 33
page: "source"
tags: ["oc/ch33", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 33"]]})
```

> [!tabs]
> **Source** [[33 Simple Notes|Simple]] [[33 Derivations|Proofs]] [[33 Flashcards|Flashcards]] [[33 Practice Questions|Questions]] [[33 Exam Paper|Paper]] [[33 Definitions|Defs]] [[33 Equations|Eqns]] [[32 Source Notes|◀ 32]] [[34 Source Notes|34 ▶]]

# 33 · Polar coordinates

> [!lede]
> The full notes for chapter 33, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 33 · Source Notes
> Written for this site from the OCR A-level Further Mathematics specification (H245), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 33, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 33})
```

## Contents
[[#33.1 Polar coordinates|33.1]] · [[#33.2 Polar curves|33.2]] · [[#33.3 Area|33.3]] · [[#33.4 Tangents|33.4]]

## 33.1 Polar coordinates

> [!sec]- Read 33.1
> A point has polar coordinates $(r, \theta)$: distance $r$ from the **pole** $O$ and angle $\theta$ anticlockwise from the **initial line**. Convert with $x = r\cos\theta$, $y = r\sin\theta$, $r^2 = x^2 + y^2$, $\tan\theta = \frac yx$. At A-level usually $r \ge 0$.


## 33.2 Polar curves

> [!sec]- Read 33.2
> $r = a$ is a circle; $\theta = \alpha$ is a half-line; $r = a\theta$ is a spiral; $r = a(1 + \cos\theta)$ is a cardioid; $r = a\cos\theta$ is a circle through the pole; $r = a\sin n\theta$ is a rose with petals. Sketch by tabulating $r$ for key $\theta$ and noting where $r = 0$ (the curve meets the pole, tangent along that $\theta$).


## 33.3 Area

> [!sec]- Read 33.3
> The area bounded by $r = f(\theta)$ between $\theta = \alpha$ and $\theta = \beta$ is $\frac12\int_\alpha^\beta r^2\,d\theta$. Use double-angle identities to integrate $\cos^2$ and $\sin^2$.
>
> > [!example] Area of the cardioid $r = a(1 + \cos\theta)$
> > $\frac12\int_0^{2\pi}a^2(1 + 2\cos\theta + \cos^2\theta)\,d\theta = \frac{a^2}{2}(2\pi + 0 + \pi) = \frac{3\pi a^2}{2}$.


## 33.4 Tangents

> [!sec]- Read 33.4
> Tangents parallel to the initial line: $\frac{dy}{d\theta} = 0$ where $y = r\sin\theta$. Perpendicular: $\frac{dx}{d\theta} = 0$ where $x = r\cos\theta$.

## Key Terms

[[33 Definitions#Polar coordinates|polar coordinates]], [[33 Definitions#Pole|pole]], [[33 Definitions#Initial line|initial line]], [[33 Definitions#Cardioid|cardioid]], [[33 Definitions#Polar curve|polar curve]]

## Summary

Describe points by distance $r$ and angle $\theta$; sketch polar curves and find areas with $\frac12\int r^2d\theta$.

---
Worked problems are in [[33 Practice Questions]] and the chapter paper is [[33 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 33})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 33, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
