---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 47
page: "source"
tags: ["oc/ch47", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 47"]]})
```

> [!tabs]
> **Source** [[47 Simple Notes|Simple]] [[47 Derivations|Proofs]] [[47 Flashcards|Flashcards]] [[47 Practice Questions|Questions]] [[47 Exam Paper|Paper]] [[47 Definitions|Defs]] [[47 Equations|Eqns]] [[46 Source Notes|◀ 46]] [[48 Source Notes|48 ▶]]

# 47 · Multivariable calculus

> [!lede]
> The full notes for chapter 47, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 47 · Source Notes
> Written for this site from standard second-year calculus courses and the CLP-2 text, with worked examples and exam links.
>
> **Read alongside:** OpenStax *Calculus Volume 3*, section 4.8 (Lagrange multipliers)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 47, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 47})
```

## Contents
[[#47.1 Partial derivatives|47.1]] · [[#47.2 Chain rule and tangent planes|47.2]] · [[#47.3 Critical points|47.3]] · [[#47.4 Lagrange multipliers|47.4]] · [[#47.5 Multiple integrals|47.5]] · [[#47.6 Lagrange multipliers (after OpenStax 4.8)|47.6]]

## 47.1 Partial derivatives

> [!sec]- Read 47.1
> For $f(x, y)$, $f_x = \frac{\partial f}{\partial x}$ differentiates with $y$ held constant. Mixed partials are equal when continuous (**Clairaut**): $f_{xy} = f_{yx}$. The **gradient** $\nabla f = (f_x, f_y, f_z)$ points in the direction of steepest increase and is normal to level sets. The **directional derivative** in unit direction $\mathbf u$ is $\nabla f\cdot\mathbf u$.
>
> Partial derivatives treat the other variables as constants. If the second partials are continuous, the mixed ones agree: $f_{xy} = f_{yx}$ (Clairaut). Partial derivatives existing does **not** imply differentiability (or even continuity) for functions of several variables.
>
> > [!example] $f(x, y) = x^2y^3 + e^{xy}$
> > $f_x = 2xy^3 + ye^{xy}$, $f_y = 3x^2y^2 + xe^{xy}$, $f_{xy} = 6xy^2 + e^{xy} + xye^{xy} = f_{yx}$ ✓.


## 47.2 Chain rule and tangent planes

> [!sec]- Read 47.2
> If $x = x(t)$, $y = y(t)$ then $\frac{df}{dt} = f_x\dot x + f_y\dot y$. The tangent plane to $z = f(x, y)$ at $(a, b)$ is $z = f(a, b) + f_x(a, b)(x - a) + f_y(a, b)(y - b)$; this is the linear approximation.
>
> **Chain rule**: if $z = f(x, y)$ with $x = x(t)$, $y = y(t)$, then $\frac{dz}{dt} = f_x\dot x + f_y\dot y$. The **gradient** $\nabla f$ points in the direction of fastest increase, its length is that rate, and it is perpendicular to level curves. The directional derivative in unit direction $\mathbf u$ is $\nabla f\cdot\mathbf u$.
>
> > [!example] Tangent plane to $z = x^2 + 3y^2$ at $(1, 1, 4)$
> > $f_x = 2$, $f_y = 6$: $z - 4 = 2(x - 1) + 6(y - 1)$, i.e. $z = 2x + 6y - 4$. Linear approximation: $f(1.02, 0.97) \approx 4 + 2(0.02) + 6(-0.03) = 3.86$ (true $3.8631$).


## 47.3 Critical points

> [!sec]- Read 47.3
> At a critical point $\nabla f = \mathbf 0$. With the **Hessian** $H = \begin{pmatrix}f_{xx} & f_{xy}\\f_{xy} & f_{yy}\end{pmatrix}$ and $D = f_{xx}f_{yy} - f_{xy}^2$: $D > 0$, $f_{xx} > 0$ minimum; $D > 0$, $f_{xx} < 0$ maximum; $D < 0$ saddle; $D = 0$ inconclusive.
>
> > [!example] $f = x^2 + xy + y^2 - 3x$
> > $f_x = 2x + y - 3 = 0$, $f_y = x + 2y = 0$: $(2, -1)$. $D = 4 - 1 = 3 > 0$, $f_{xx} = 2$: minimum.
>
> At a critical point ($\nabla f = 0$) use the Hessian: $D = f_{xx}f_{yy} - f_{xy}^2$. $D > 0$, $f_{xx} > 0$: minimum; $D > 0$, $f_{xx} < 0$: maximum; $D < 0$: saddle; $D = 0$: no conclusion.
>
> > [!example] $f = x^3 - 3xy + y^3$
> > $f_x = 3x^2 - 3y = 0$, $f_y = 3y^2 - 3x = 0$, so $y = x^2$ and $x^4 = x$: $(0, 0)$ and $(1, 1)$. $f_{xx} = 6x$, $f_{yy} = 6y$, $f_{xy} = -3$. At $(0,0)$: $D = -9$, saddle. At $(1, 1)$: $D = 36 - 9 = 27 > 0$, $f_{xx} = 6 > 0$, local minimum $f = -1$.


## 47.4 Lagrange multipliers

> [!sec]- Read 47.4
> To optimise $f$ subject to $g = c$, solve $\nabla f = \lambda\nabla g$ with $g = c$. At the optimum the level curve of $f$ is tangent to the constraint.
>
> At a constrained extremum of $f$ on $g = c$, the level curve of $f$ is tangent to the constraint, so $\nabla f = \lambda\nabla g$. Solve this with $g = c$.
>
> > [!example] Largest box in a sphere
> > Maximise $V = 8xyz$ with $x^2 + y^2 + z^2 = 1$. $8yz = 2\lambda x$, $8xz = 2\lambda y$, $8xy = 2\lambda z$. Multiplying by $x$, $y$, $z$ respectively shows $x^2 = y^2 = z^2 = \frac13$: a cube, $V = \frac{8}{3\sqrt3}$.


## 47.5 Multiple integrals

> [!sec]- Read 47.5
> $\iint_Rf\,dA$ is computed as an iterated integral (**Fubini**); choose the order to make limits simple. Change of variables: $dA = |J|\,du\,dv$ with Jacobian $J = \frac{\partial(x, y)}{\partial(u, v)}$; in polar coordinates $dA = r\,dr\,d\theta$; in spherical $dV = r^2\sin\phi\,dr\,d\phi\,d\theta$.
>
> Fubini: on a rectangle (or for continuous integrands on nice regions) the order of integration can be swapped, but the limits must be rewritten to describe the same region. Change of variables needs the **Jacobian**: $dx\,dy = |J|\,du\,dv$; in polar coordinates $dx\,dy = r\,dr\,d\theta$.
>
> > [!example] Swap the order: $\displaystyle\int_0^1\int_y^1 e^{x^2}\,dx\,dy$
> > The inner integral is impossible as it stands. The region is $0 \le y \le x \le 1$, so it equals $\int_0^1\int_0^x e^{x^2}dy\,dx = \int_0^1xe^{x^2}dx = \frac{e - 1}{2}$.


## 47.6 Lagrange multipliers (after OpenStax 4.8)

> [!sec]- Read 47.6
> To find the largest or smallest value of $f(x, y)$ on a curve $g(x, y) = k$, OpenStax uses the picture of level curves: at the best point the level curve of $f$ just touches the constraint, so the two gradients are parallel:
> $$\nabla f = \lambda \nabla g, \qquad g(x, y) = k.$$
> That is three equations in $x$, $y$ and $\lambda$. Solve them, then compare $f$ at every point you find.
>
> > [!example] Biggest rectangle with a fixed fence
> > Maximise $f = xy$ subject to $x + 2y = 10$ (a field against a wall, so one long side needs no fence).
> > $\nabla f = (y, x)$ and $\nabla g = (1, 2)$, so $y = \lambda$ and $x = 2\lambda$, giving $x = 2y$.
> > Then $4y = 10$, so $y = 2.5$, $x = 5$ and the largest area is $12.5$.

## Key Terms

[[47 Definitions#Partial derivative|partial derivative]], [[47 Definitions#Gradient|gradient]], [[47 Definitions#Directional derivative|directional derivative]], [[47 Definitions#Hessian matrix|hessian matrix]], [[47 Definitions#Saddle point|saddle point]], [[47 Definitions#Lagrange multiplier|lagrange multiplier]], [[47 Definitions#Jacobian|jacobian]], [[47 Definitions#Fubini's theorem|fubini's theorem]]

## Summary

Partial derivatives, gradients and the multivariable chain rule; classify critical points with the Hessian, optimise with Lagrange multipliers, and evaluate double and triple integrals.

---
Worked problems are in [[47 Practice Questions]] and the chapter paper is [[47 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 47})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 47, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
