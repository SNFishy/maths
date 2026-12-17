---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 11
page: "source"
tags: ["oc/ch11", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> **Source** [[11 Simple Notes|Simple]] [[11 Derivations|Proofs]] [[11 Flashcards|Flashcards]] [[11 Practice Questions|Questions]] [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] [[11 Equations|Eqns]] [[10 Source Notes|◀ 10]] [[12 Source Notes|12 ▶]]

# 11 · Differentiation

> [!lede]
> The full notes for chapter 11, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 11 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), the Cambridge Pure Mathematics 1 text and the Pearson Edexcel AS Pure Year 1 text, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 11, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 11})
```

## Contents
[[#11.1 The gradient of a curve|11.1]] · [[#11.2 Differentiating powers|11.2]] · [[#11.3 Tangents and normals|11.3]] · [[#11.4 Increasing, decreasing and stationary points|11.4]] · [[#11.5 Optimisation|11.5]]

## 11.1 The gradient of a curve

> [!sec]- Read 11.1
> The gradient of a curve at a point is the gradient of the **tangent** there. Take a chord from $(x, f(x))$ to $(x + h, f(x + h))$; its gradient is $\frac{f(x + h) - f(x)}{h}$. As $h \to 0$ the chord becomes the tangent. This limit is the **derivative**, written $f'(x)$ or $\frac{dy}{dx}$. Finding it from the limit is called **differentiation from first principles**.
>
> > [!example] First principles for $f(x) = x^2$
> > $\frac{(x + h)^2 - x^2}{h} = \frac{2xh + h^2}{h} = 2x + h \to 2x$ as $h \to 0$.


## 11.2 Differentiating powers

> [!sec]- Read 11.2
> For any real $n$, $\frac{d}{dx}x^n = nx^{n-1}$: multiply by the power, then reduce the power by one. Constants differentiate to 0, and sums are differentiated term by term: $\frac{d}{dx}(af + bg) = af' + bg'$. Rewrite roots and fractions as powers first: $\sqrt x = x^{1/2}$, $\frac{3}{x^2} = 3x^{-2}$.


## 11.3 Tangents and normals

> [!sec]- Read 11.3
> At $x = a$ the tangent has gradient $m = f'(a)$ and the **normal** (perpendicular to the tangent) has gradient $-\frac1m$. Use $y - y_1 = m(x - x_1)$.


## 11.4 Increasing, decreasing and stationary points

> [!sec]- Read 11.4
> $f$ is **increasing** where $f'(x) > 0$ and **decreasing** where $f'(x) < 0$. A **stationary point** has $f'(x) = 0$. The **second derivative** $f''(x)$ tells its nature: $f'' > 0$ minimum, $f'' < 0$ maximum, $f'' = 0$ test further (check the sign of $f'$ either side). Where $f''$ changes sign the curve has a **point of inflection**.
>
> > [!example] Stationary points of $y = x^3 - 3x$
> > $y' = 3x^2 - 3 = 0 \Rightarrow x = \pm 1$. $y'' = 6x$: at $x = 1$, $y'' = 6 > 0$, minimum $(1, -2)$; at $x = -1$, maximum $(-1, 2)$.


## 11.5 Optimisation

> [!sec]- Read 11.5
> Write the quantity to maximise as a function of one variable, differentiate, set to zero, solve, and justify it is a max or min. Typical: maximise the volume of an open box cut from a square sheet.

## Key Terms

[[11 Definitions#Derivative|derivative]], [[11 Definitions#Tangent|tangent]], [[11 Definitions#Normal|normal]], [[11 Definitions#Stationary point|stationary point]], [[11 Definitions#Point of inflection|point of inflection]], [[11 Definitions#Increasing function|increasing function]], [[11 Definitions#Second derivative|second derivative]]

## Summary

The derivative $\frac{dy}{dx}$ is the gradient of a curve; differentiate powers term by term to find tangents, normals and stationary points.

---
Worked problems are in [[11 Practice Questions]] and the chapter paper is [[11 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 11})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 11, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
