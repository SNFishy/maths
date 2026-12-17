---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 19
page: "source"
tags: ["oc/ch19", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> **Source** [[19 Simple Notes|Simple]] [[19 Derivations|Proofs]] [[19 Flashcards|Flashcards]] [[19 Practice Questions|Questions]] [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] [[19 Equations|Eqns]] [[18 Source Notes|◀ 18]] [[20 Source Notes|20 ▶]]

# 19 · Parametric equations and numerical methods

> [!lede]
> The full notes for chapter 19, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 19 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240) and the Pure Mathematics texts, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 19, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 19})
```

## Contents
[[#19.1 Parametric equations|19.1]] · [[#19.2 Parametric calculus|19.2]] · [[#19.3 Locating roots|19.3]] · [[#19.4 Iteration|19.4]] · [[#19.5 Newton–Raphson|19.5]] · [[#19.6 The trapezium rule|19.6]]

## 19.1 Parametric equations

> [!sec]- Read 19.1
> A curve can be given as $x = f(t)$, $y = g(t)$. To get the Cartesian equation, eliminate $t$ (make $t$ the subject, or use an identity like $\cos^2t + \sin^2t = 1$). E.g. $x = 3\cos t$, $y = 3\sin t$ is the circle $x^2 + y^2 = 9$.


## 19.2 Parametric calculus

> [!sec]- Read 19.2
> $\frac{dy}{dx} = \frac{dy/dt}{dx/dt}$. Area under a parametric curve: $\int y\,dx = \int y\frac{dx}{dt}dt$ with $t$-limits.


## 19.3 Locating roots

> [!sec]- Read 19.3
> If $f$ is continuous on $[a, b]$ and $f(a)$, $f(b)$ have opposite signs, there is a root in $(a, b)$ (the **change of sign** method). It fails for discontinuities (e.g. $\frac1x$) and can miss repeated roots or pairs of roots close together.


## 19.4 Iteration

> [!sec]- Read 19.4
> Rearrange $f(x) = 0$ as $x = g(x)$ and iterate $x_{n+1} = g(x_n)$. It converges near a root $\alpha$ if $|g'(\alpha)| < 1$. Draw **staircase** (if $0 < g' < 1$) or **cobweb** (if $-1 < g' < 0$) diagrams.


## 19.5 Newton–Raphson

> [!sec]- Read 19.5
> $x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$: follow the tangent to the axis. It converges very fast near a root but fails if $f'(x_n) \approx 0$ (tangent nearly horizontal) or the start is far away.
>
> > [!example] $\sqrt2$ by Newton–Raphson
> > $f(x) = x^2 - 2$, $x_0 = 1$: $x_1 = 1.5$, $x_2 = 1.41\dot6$, $x_3 = 1.414216$.


## 19.6 The trapezium rule

> [!sec]- Read 19.6
> $\int_a^bydx \approx \frac h2[y_0 + 2(y_1 + \cdots + y_{n-1}) + y_n]$ with $h = \frac{b - a}{n}$. It overestimates for convex curves and underestimates for concave ones. More strips give better accuracy.

## Key Terms

[[19 Definitions#Parametric equations|parametric equations]], [[19 Definitions#Change of sign|change of sign]], [[19 Definitions#Fixed-point iteration|fixed-point iteration]], [[19 Definitions#Newton–Raphson method|newton–raphson method]], [[19 Definitions#Trapezium rule|trapezium rule]], [[19 Definitions#Cobweb diagram|cobweb diagram]]

## Summary

Describe curves with a parameter, differentiate and integrate parametrically, and find roots and areas numerically.

---
Worked problems are in [[19 Practice Questions]] and the chapter paper is [[19 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 19})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 19, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
