---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 55
page: "source"
tags: ["oc/ch55", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 55"]]})
```

> [!tabs]
> **Source** [[55 Simple Notes|Simple]] [[55 Derivations|Proofs]] [[55 Flashcards|Flashcards]] [[55 Practice Questions|Questions]] [[55 Exam Paper|Paper]] [[55 Definitions|Defs]] [[55 Equations|Eqns]] [[54 Source Notes|◀ 54]] [[56 Source Notes|56 ▶]]

# 55 · Numerical analysis

> [!lede]
> The full notes for chapter 55, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 55 · Source Notes
> Written for this site from standard second-year numerical analysis courses, with worked examples and exam links.
>
> **Read alongside:** CLP-2, section 1.11 (numerical integration: midpoint, trapezoidal and Simpson's rules, with error bounds).

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 55, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 55})
```

## Contents
[[#55.1 Errors|55.1]] · [[#55.2 Root finding|55.2]] · [[#55.3 Interpolation|55.3]] · [[#55.4 Numerical integration and ODEs|55.4]] · [[#55.5 Linear systems|55.5]]

## 55.1 Errors

> [!sec]- Read 55.1
> **Absolute error** $|x - \tilde x|$, **relative error** $\frac{|x - \tilde x|}{|x|}$. Floating-point numbers have relative precision about $\varepsilon \approx 2.2\times10^{-16}$ (double). **Cancellation**: subtracting nearly equal numbers loses significant figures; rewrite e.g. $\sqrt{x + 1} - \sqrt x = \frac{1}{\sqrt{x + 1} + \sqrt x}$. A problem is **ill-conditioned** if small input changes cause large output changes.
>
> **Absolute error** $|x - \hat x|$, **relative error** $\frac{|x - \hat x|}{|x|}$. Floating-point arithmetic stores about $16$ significant digits (machine epsilon $\approx 2.2\times10^{-16}$). The big danger is **cancellation**: subtracting nearly equal numbers loses relative accuracy.
>
> > [!example] Avoiding cancellation
> > For $x = 10^8$, $\sqrt{x + 1} - \sqrt x$ computed directly loses about half the digits. Rewrite as $\frac{1}{\sqrt{x + 1} + \sqrt x} \approx 5\times10^{-5}$, which is accurate. Similarly, the smaller root of $x^2 - 10^6x + 1 = 0$ should be found as $\frac{c}{a\,x_{\text{big}}}$, not from the formula with $-b - \sqrt{\cdots}$.


## 55.2 Root finding

> [!sec]- Read 55.2
> **Bisection** halves the bracket each step (linear, guaranteed). **Fixed-point iteration** converges linearly with rate $|g'(\alpha)|$. **Newton's method** converges **quadratically** near a simple root: $e_{n+1} \approx \frac{f''(\alpha)}{2f'(\alpha)}e_n^2$. The **secant method** has order $\approx1.618$. Order $p$ means $|e_{n+1}| \approx C|e_n|^p$.
>
> **Bisection** halves the bracket each step (linear, reliable). **Fixed-point iteration** $x_{n+1} = g(x_n)$ converges linearly with ratio about $|g'(\alpha)|$. **Newton** converges quadratically near a simple root: $e_{n+1} \approx \frac{f''(\alpha)}{2f'(\alpha)}e_n^2$. **Secant** avoids derivatives and has order $\approx 1.618$.
>
> > [!example] Steps needed for bisection
> > To locate a root in $[1, 2]$ to within $10^{-6}$ needs $2^{-n} < 10^{-6}$, $n = 20$ steps. Newton typically needs $4$ or $5$ from a sensible start.


## 55.3 Interpolation

> [!sec]- Read 55.3
> Through $n + 1$ points there is a unique polynomial of degree $\le n$ (**Lagrange form** $\sum y_iL_i(x)$, or Newton's divided differences). Error: $f(x) - p(x) = \frac{f^{(n+1)}(\xi)}{(n + 1)!}\prod(x - x_i)$. Equally spaced high-degree interpolation can oscillate wildly (**Runge's phenomenon**); Chebyshev nodes or splines fix this.
>
> The **Lagrange interpolating polynomial** through $n + 1$ points is unique, with error $f(x) - p(x) = \frac{f^{(n+1)}(\xi)}{(n + 1)!}\prod(x - x_i)$. High-degree interpolation at equally spaced points can oscillate wildly near the ends (**Runge's phenomenon**); use Chebyshev points or piecewise (spline) interpolation instead.
>
> > [!example] Quadratic through $(0, 1)$, $(1, 3)$, $(2, 7)$
> > Newton form: $p(x) = 1 + 2x + x(x - 1)$ (divided differences $2$, then $\frac{4 - 2}{2} = 1$), i.e. $p(x) = x^2 + x + 1$.


## 55.4 Numerical integration and ODEs

> [!sec]- Read 55.4
> Trapezium error $O(h^2)$, Simpson $O(h^4)$; **Richardson extrapolation** combines two step sizes to cancel the leading error. For $y' = f(t, y)$: **Euler** $y_{n+1} = y_n + hf(t_n, y_n)$, global error $O(h)$; **improved Euler** (Heun) $O(h^2)$; classical **Runge–Kutta (RK4)** $O(h^4)$. Explicit methods can be **unstable** for stiff problems unless $h$ is small.
>
> > [!example] Euler for $y' = y$, $y(0) = 1$, $h = 0.1$
> > $y_1 = 1.1$, $y_2 = 1.21$; exact $e^{0.2} = 1.2214$.
>
> Composite rules with $n$ strips of width $h$: trapezium error $-\frac{(b - a)h^2}{12}f''(\xi)$, Simpson error $-\frac{(b - a)h^4}{180}f^{(4)}(\xi)$. **Gaussian quadrature** chooses the points as well as the weights: $n$ points integrate polynomials of degree $2n - 1$ exactly. For ODEs: **Euler** $y_{n+1} = y_n + hf(x_n, y_n)$ has global error $O(h)$; **RK4** has $O(h^4)$.
>
> > [!example] Euler vs the exact answer
> > $y' = y$, $y(0) = 1$, $h = 0.1$, ten steps to $x = 1$: Euler gives $1.1^{10} = 2.5937$ against $e = 2.7183$ (error $0.12$). Halving $h$ roughly halves the error, confirming first order. Two-point Gauss on $\int_{-1}^1f$ uses $x = \pm\frac{1}{\sqrt3}$ with weights $1$: exact for cubics.


## 55.5 Linear systems

> [!sec]- Read 55.5
> Gaussian elimination costs about $\frac23n^3$ operations; **LU decomposition** $A = LU$ lets you solve many right-hand sides cheaply. **Partial pivoting** improves stability. **Condition number** $\kappa(A) = \|A\|\|A^{-1}\|$: relative error in $\mathbf x$ can be up to $\kappa$ times that in $\mathbf b$. Iterative methods: **Jacobi** and **Gauss–Seidel** converge for diagonally dominant matrices.
>
> Gaussian elimination costs about $\frac23n^3$ operations; **partial pivoting** (swap so the pivot is the largest available) keeps rounding errors under control. LU factorisation $A = LU$ lets you solve for many right-hand sides cheaply. The **condition number** $\kappa(A) = \|A\|\|A^{-1}\|$ measures sensitivity: relative errors in $\mathbf b$ can be amplified by up to $\kappa$. Iterative methods (Jacobi, Gauss–Seidel) converge for diagonally dominant matrices.
>
> > [!example] An ill-conditioned system
> > $x + y = 2$, $x + 1.0001y = 2.0001$ has solution $(1, 1)$; changing the second right-hand side to $2.0002$ gives $(0, 2)$. A change of $0.005\%$ in the data moved the answer completely: $\kappa \approx 4\times10^4$.

## Key Terms

[[55 Definitions#Absolute error|absolute error]], [[55 Definitions#Relative error|relative error]], [[55 Definitions#Catastrophic cancellation|catastrophic cancellation]], [[55 Definitions#Order of convergence|order of convergence]], [[55 Definitions#Lagrange interpolation|lagrange interpolation]], [[55 Definitions#Runge's phenomenon|runge's phenomenon]], [[55 Definitions#Euler's method|euler's method]], [[55 Definitions#Condition number|condition number]], [[55 Definitions#LU decomposition|lu decomposition]]

## Summary

Understand floating-point error, analyse convergence of root-finders, interpolate with polynomials, integrate numerically and solve ODEs and linear systems on a computer.

---
Worked problems are in [[55 Practice Questions]] and the chapter paper is [[55 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 55})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 55, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
