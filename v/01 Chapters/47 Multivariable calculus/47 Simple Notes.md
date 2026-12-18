---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 47
page: "simple"
tags: ["oc/ch47", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 47"]]})
```

> [!tabs]
> [[47 Source Notes|Source]] **Simple** [[47 Derivations|Proofs]] [[47 Flashcards|Flashcards]] [[47 Practice Questions|Questions]] [[47 Exam Paper|Paper]] [[47 Definitions|Defs]] [[47 Equations|Eqns]] [[46 Simple Notes|◀ 46]] [[48 Simple Notes|48 ▶]]

# 47 · Multivariable calculus (simple)

> [!lede]
> Chapter 47 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 47, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 47})
```

> [!oneline] In one sentence
> Differentiate one variable at a time, use $\nabla f$ for direction and steepness, classify stationary points with $D$, and integrate iteratively with a Jacobian when changing coordinates.

## What this chapter is about
Multivariable calculus extends differentiation and integration to functions of several variables, like $f(x, y)$ for the height of a landscape. You find slopes in different directions, locate peaks and passes, optimise under constraints and integrate over areas and volumes.

## The ideas in plain words
### 47.1 Partial derivatives
$\frac{\partial f}{\partial x}$ differentiates with respect to $x$ while treating $y$ as a constant. The **gradient** $\nabla f = (f_x, f_y)$ points uphill, the steepest direction, and is perpendicular to level curves.

### 47.2 Chain rule and tangent planes
If $x$ and $y$ depend on $t$: $\frac{df}{dt} = f_x\frac{dx}{dt} + f_y\frac{dy}{dt}$. The tangent plane at $(a, b)$ is $z = f(a, b) + f_x(x - a) + f_y(y - b)$, the best linear approximation.

### 47.3 Critical points
Set $f_x = f_y = 0$. Classify with $D = f_{xx}f_{yy} - f_{xy}^2$: $D > 0$ and $f_{xx} > 0$ is a minimum; $D > 0$ and $f_{xx} < 0$ a maximum; $D < 0$ a saddle point.

### 47.4 Lagrange multipliers
To optimise $f$ subject to $g = k$, solve $\nabla f = \lambda\nabla g$ together with the constraint. At the best point, the level curve of $f$ just touches the constraint curve.

### 47.5 Multiple integrals
$\iint_R f\,dA$ adds up $f$ over a region. Do it as two single integrals, setting the limits from a sketch. Changing to polar coordinates adds a factor $r$: $dA = r\,dr\,d\theta$.

## Worked example
> [!example] Classify the critical points of $f = x^3 - 3x + y^2$
> $f_x = 3x^2 - 3 = 0$, $f_y = 2y = 0$: points $(1, 0)$ and $(-1, 0)$. $f_{xx} = 6x$, $f_{yy} = 2$, $f_{xy} = 0$.
> At $(1, 0)$: $D = 12 > 0$, $f_{xx} > 0$, a minimum. At $(-1, 0)$: $D = -12 < 0$, a saddle.

> [!example] $\displaystyle\iint_{x^2 + y^2 \le 4} (x^2 + y^2)\,dA$
> Polar: $\int_0^{2\pi}\int_0^2 r^2 \cdot r\,dr\,d\theta = 2\pi \cdot 4 = 8\pi$.

## How exams test it
- Find and classify all critical points.
- Lagrange multipliers with a geometric constraint.
- Swap the order of integration, or change to polar coordinates.

## Quick summary

### Derivatives (47.1–47.2)
- [[47 Definitions#Gradient|$\nabla f$]] is steepest ascent and normal to level sets.
- Tangent plane = linear approximation.

### Optimisation (47.3–47.4)
- [[47 Definitions#Hessian matrix|Hessian]] test via $D$.
- [[47 Definitions#Lagrange multiplier|Lagrange]]: $\nabla f = \lambda\nabla g$.

### Integration (47.5)
- Fubini; polar $r\,dr\,d\theta$; [[47 Definitions#Jacobian|Jacobian]].

### Common mistakes
- Forgetting the $r$ in polar integrals.
- Reading $D < 0$ as a maximum.

### Links to related chapters
- [[48 Simple Notes|48 · Vector calculus]]: line and surface integrals.
- [[52 Simple Notes|52 · Joint distributions and limit theorems]]: joint densities need double integrals.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 47})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 47, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
