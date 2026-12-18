---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 55
page: "simple"
tags: ["oc/ch55", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 55"]]})
```

> [!tabs]
> [[55 Source Notes|Source]] **Simple** [[55 Derivations|Proofs]] [[55 Flashcards|Flashcards]] [[55 Practice Questions|Questions]] [[55 Exam Paper|Paper]] [[55 Definitions|Defs]] [[55 Equations|Eqns]] [[54 Simple Notes|◀ 54]] [[56 Simple Notes|56 ▶]]

# 55 · Numerical analysis (simple)

> [!lede]
> Chapter 55 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 55, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 55})
```

> [!oneline] In one sentence
> Every numerical answer carries error: know where it comes from (rounding, truncation), how fast methods converge (order), and when problems are ill-conditioned.

## What this chapter is about
Numerical analysis designs and analyses algorithms that compute answers approximately: roots, interpolating polynomials, integrals, ODE solutions and linear systems. The focus is on how **accurate**, how **fast** and how **stable** each method is.

## The ideas in plain words
### 55.1 Errors
**Absolute** error is $|x - \hat x|$; **relative** error divides by $|x|$. Computers round, so subtracting nearly equal numbers can destroy accuracy (cancellation). A problem is **ill-conditioned** if small input changes cause large output changes.

### 55.2 Root finding
**Bisection** is slow but always works (halves the interval each step). **Newton's method** converges quadratically near a simple root (the number of correct digits roughly doubles each step). **Secant** avoids derivatives and has order about $1.618$.

### 55.3 Interpolation
There is exactly one polynomial of degree $\le n$ through $n + 1$ points (Lagrange or Newton form). Using many equally spaced points can make it wiggle badly at the ends (Runge's phenomenon); Chebyshev points or splines avoid this.

### 55.4 Numerical integration and ODEs
Trapezium error is $O(h^2)$ and Simpson's is $O(h^4)$. For ODEs, **Euler** has global error $O(h)$; **Runge–Kutta 4** has $O(h^4)$. Stiff equations need implicit methods to stay stable.

### 55.5 Linear systems
Gaussian elimination with **partial pivoting** (swap in the largest available pivot) is the standard direct method, written as $PA = LU$. Iterative methods (Jacobi, Gauss–Seidel) suit large sparse systems and converge if the matrix is diagonally dominant.

## Worked example
> [!example] Newton for $\sqrt2$, i.e. $f(x) = x^2 - 2$, from $x_0 = 1$
> $x_{n+1} = \frac{x_n}{2} + \frac{1}{x_n}$: $x_1 = 1.5$, $x_2 = 1.41667$, $x_3 = 1.414216$. Correct digits: $1, 3, 6$, roughly doubling each step.

> [!example] How many bisection steps to get a root in $[1, 2]$ to within $10^{-6}$?
> Need $2^{-n} < 10^{-6}$, so $n > 6\log_2 10 = 19.9$: $20$ steps.

## How exams test it
- Prove the order of convergence of a method.
- Construct an interpolating polynomial and bound its error.
- Compare methods' accuracy as $h$ is halved.

## Quick summary

### Errors (55.1)
- Avoid [[55 Definitions#Catastrophic cancellation|cancellation]]; ill-conditioning amplifies error.

### Methods (55.2–55.4)
- Bisection linear; Newton [[55 Definitions#Order of convergence|quadratic]].
- Interpolation error; [[55 Definitions#Runge's phenomenon|Runge]].
- Euler $O(h)$, RK4 $O(h^4)$.

### Linear algebra (55.5)
- LU with pivoting; [[55 Definitions#Condition number|condition number]].

### Common mistakes
- Assuming more interpolation points always helps.
- Confusing local and global truncation error.

### Links to related chapters
- [[19 Simple Notes|19 · Parametric equations and numerical methods]]: A-level methods.
- [[44 Simple Notes|44 · Ordinary differential equations]]: what the ODE solvers approximate.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 55})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 55, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
