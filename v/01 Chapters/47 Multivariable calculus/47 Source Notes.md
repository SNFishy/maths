---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 47
page: "source"
tags: ["oc/ch47", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 47"]]})
```

> [!tabs]
> **Source** [[47 Simple Notes|Simple]] [[47 Derivations|Proofs]] [[47 Flashcards|Flashcards]] [[47 Practice Questions|Questions]] [[47 Exam Paper|Paper]] [[47 Definitions|Defs]] [[47 Equations|Eqns]] [[46 Source Notes|◀ 46]] [[48 Source Notes|48 ▶]]

# 47 · Multivariable calculus

> [!lede]
> The full notes for chapter 47, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 47 · Source Notes
> Written for this site from standard second-year calculus courses and the CLP-2 text, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 47, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 47})
```

## Contents
[[#47.1 Partial derivatives|47.1]] · [[#47.2 Chain rule and tangent planes|47.2]] · [[#47.3 Critical points|47.3]] · [[#47.4 Lagrange multipliers|47.4]] · [[#47.5 Multiple integrals|47.5]]

## 47.1 Partial derivatives

> [!sec]- Read 47.1
> For $f(x, y)$, $f_x = \frac{\partial f}{\partial x}$ differentiates with $y$ held constant. Mixed partials are equal when continuous (**Clairaut**): $f_{xy} = f_{yx}$. The **gradient** $\nabla f = (f_x, f_y, f_z)$ points in the direction of steepest increase and is normal to level sets. The **directional derivative** in unit direction $\mathbf u$ is $\nabla f\cdot\mathbf u$.


## 47.2 Chain rule and tangent planes

> [!sec]- Read 47.2
> If $x = x(t)$, $y = y(t)$ then $\frac{df}{dt} = f_x\dot x + f_y\dot y$. The tangent plane to $z = f(x, y)$ at $(a, b)$ is $z = f(a, b) + f_x(a, b)(x - a) + f_y(a, b)(y - b)$; this is the linear approximation.


## 47.3 Critical points

> [!sec]- Read 47.3
> At a critical point $\nabla f = \mathbf 0$. With the **Hessian** $H = \begin{pmatrix}f_{xx} & f_{xy}\\f_{xy} & f_{yy}\end{pmatrix}$ and $D = f_{xx}f_{yy} - f_{xy}^2$: $D > 0$, $f_{xx} > 0$ minimum; $D > 0$, $f_{xx} < 0$ maximum; $D < 0$ saddle; $D = 0$ inconclusive.
>
> > [!example] $f = x^2 + xy + y^2 - 3x$
> > $f_x = 2x + y - 3 = 0$, $f_y = x + 2y = 0$: $(2, -1)$. $D = 4 - 1 = 3 > 0$, $f_{xx} = 2$: minimum.


## 47.4 Lagrange multipliers

> [!sec]- Read 47.4
> To optimise $f$ subject to $g = c$, solve $\nabla f = \lambda\nabla g$ with $g = c$. At the optimum the level curve of $f$ is tangent to the constraint.


## 47.5 Multiple integrals

> [!sec]- Read 47.5
> $\iint_Rf\,dA$ is computed as an iterated integral (**Fubini**); choose the order to make limits simple. Change of variables: $dA = |J|\,du\,dv$ with Jacobian $J = \frac{\partial(x, y)}{\partial(u, v)}$; in polar coordinates $dA = r\,dr\,d\theta$; in spherical $dV = r^2\sin\phi\,dr\,d\phi\,d\theta$.

## Key Terms

[[47 Definitions#Partial derivative|partial derivative]], [[47 Definitions#Gradient|gradient]], [[47 Definitions#Directional derivative|directional derivative]], [[47 Definitions#Hessian matrix|hessian matrix]], [[47 Definitions#Saddle point|saddle point]], [[47 Definitions#Lagrange multiplier|lagrange multiplier]], [[47 Definitions#Jacobian|jacobian]], [[47 Definitions#Fubini's theorem|fubini's theorem]]

## Summary

Partial derivatives, gradients and the multivariable chain rule; classify critical points with the Hessian, optimise with Lagrange multipliers, and evaluate double and triple integrals.

---
Worked problems are in [[47 Practice Questions]] and the chapter paper is [[47 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 47})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 47, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
