---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 55
page: "source"
tags: ["oc/ch55", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 55"]]})
```

> [!tabs]
> **Source** [[55 Simple Notes|Simple]] [[55 Derivations|Proofs]] [[55 Flashcards|Flashcards]] [[55 Practice Questions|Questions]] [[55 Exam Paper|Paper]] [[55 Definitions|Defs]] [[55 Equations|Eqns]] [[54 Source Notes|◀ 54]] [[56 Source Notes|56 ▶]]

# 55 · Numerical analysis

> [!lede]
> The full notes for chapter 55, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 55 · Source Notes
> Written for this site from standard second-year numerical analysis courses, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 55, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 55})
```

## Contents
[[#55.1 Errors|55.1]] · [[#55.2 Root finding|55.2]] · [[#55.3 Interpolation|55.3]] · [[#55.4 Numerical integration and ODEs|55.4]] · [[#55.5 Linear systems|55.5]]

## 55.1 Errors

> [!sec]- Read 55.1
> **Absolute error** $|x - \tilde x|$, **relative error** $\frac{|x - \tilde x|}{|x|}$. Floating-point numbers have relative precision about $\varepsilon \approx 2.2\times10^{-16}$ (double). **Cancellation**: subtracting nearly equal numbers loses significant figures; rewrite e.g. $\sqrt{x + 1} - \sqrt x = \frac{1}{\sqrt{x + 1} + \sqrt x}$. A problem is **ill-conditioned** if small input changes cause large output changes.


## 55.2 Root finding

> [!sec]- Read 55.2
> **Bisection** halves the bracket each step (linear, guaranteed). **Fixed-point iteration** converges linearly with rate $|g'(\alpha)|$. **Newton's method** converges **quadratically** near a simple root: $e_{n+1} \approx \frac{f''(\alpha)}{2f'(\alpha)}e_n^2$. The **secant method** has order $\approx1.618$. Order $p$ means $|e_{n+1}| \approx C|e_n|^p$.


## 55.3 Interpolation

> [!sec]- Read 55.3
> Through $n + 1$ points there is a unique polynomial of degree $\le n$ (**Lagrange form** $\sum y_iL_i(x)$, or Newton's divided differences). Error: $f(x) - p(x) = \frac{f^{(n+1)}(\xi)}{(n + 1)!}\prod(x - x_i)$. Equally spaced high-degree interpolation can oscillate wildly (**Runge's phenomenon**); Chebyshev nodes or splines fix this.


## 55.4 Numerical integration and ODEs

> [!sec]- Read 55.4
> Trapezium error $O(h^2)$, Simpson $O(h^4)$; **Richardson extrapolation** combines two step sizes to cancel the leading error. For $y' = f(t, y)$: **Euler** $y_{n+1} = y_n + hf(t_n, y_n)$, global error $O(h)$; **improved Euler** (Heun) $O(h^2)$; classical **Runge–Kutta (RK4)** $O(h^4)$. Explicit methods can be **unstable** for stiff problems unless $h$ is small.
>
> > [!example] Euler for $y' = y$, $y(0) = 1$, $h = 0.1$
> > $y_1 = 1.1$, $y_2 = 1.21$; exact $e^{0.2} = 1.2214$.


## 55.5 Linear systems

> [!sec]- Read 55.5
> Gaussian elimination costs about $\frac23n^3$ operations; **LU decomposition** $A = LU$ lets you solve many right-hand sides cheaply. **Partial pivoting** improves stability. **Condition number** $\kappa(A) = \|A\|\|A^{-1}\|$: relative error in $\mathbf x$ can be up to $\kappa$ times that in $\mathbf b$. Iterative methods: **Jacobi** and **Gauss–Seidel** converge for diagonally dominant matrices.

## Key Terms

[[55 Definitions#Absolute error|absolute error]], [[55 Definitions#Relative error|relative error]], [[55 Definitions#Catastrophic cancellation|catastrophic cancellation]], [[55 Definitions#Order of convergence|order of convergence]], [[55 Definitions#Lagrange interpolation|lagrange interpolation]], [[55 Definitions#Runge's phenomenon|runge's phenomenon]], [[55 Definitions#Euler's method|euler's method]], [[55 Definitions#Condition number|condition number]], [[55 Definitions#LU decomposition|lu decomposition]]

## Summary

Understand floating-point error, analyse convergence of root-finders, interpolate with polynomials, integrate numerically and solve ODEs and linear systems on a computer.

---
Worked problems are in [[55 Practice Questions]] and the chapter paper is [[55 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 55})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 55, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
