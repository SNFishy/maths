---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 19
page: "source"
tags: ["oc/ch19", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> **Source** [[19 Simple Notes|Simple]] [[19 Derivations|Proofs]] [[19 Flashcards|Flashcards]] [[19 Practice Questions|Questions]] [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] [[19 Equations|Eqns]] [[18 Source Notes|◀ 18]] [[20 Source Notes|20 ▶]]

# 19 · Parametric equations and numerical methods

> [!lede]
> The full notes for chapter 19, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 19 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240) and the Pure Mathematics texts, with worked examples and exam links.
>
> **Read alongside:** CLP-2, section 1.11 (numerical integration); Cambridge Pure Mathematics 1, chapter 2 (coordinate geometry of curves); Siklos, the STEP problems on parametric curves.; *Active Calculus*, section 5.6 (numerical integration); OpenStax *Calculus Volume 1*, section 4.9 (Newton's method), and *Volume 2*, section 3.6

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 19, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 19})
```

## Contents
[[#19.1 Parametric equations|19.1]] · [[#19.2 Parametric calculus|19.2]] · [[#19.3 Locating roots|19.3]] · [[#19.4 Iteration|19.4]] · [[#19.5 Newton–Raphson|19.5]] · [[#19.6 The trapezium rule|19.6]] · [[#19.7 How good is the approximation? (after *Active Calculus* 5.6)|19.7]]

## 19.1 Parametric equations

> [!sec]- Read 19.1
> A curve can be given as $x = f(t)$, $y = g(t)$. To get the Cartesian equation, eliminate $t$ (make $t$ the subject, or use an identity like $\cos^2t + \sin^2t = 1$). E.g. $x = 3\cos t$, $y = 3\sin t$ is the circle $x^2 + y^2 = 9$.
>
> > [!example] Find the Cartesian equation of $x = 1 + 2\cos t$, $y = 3\sin t - 2$
> > $\cos t = \frac{x - 1}{2}$, $\sin t = \frac{y + 2}{3}$, so $\frac{(x - 1)^2}{4} + \frac{(y + 2)^2}{9} = 1$: an ellipse centred at $(1, -2)$.
>
> > [!example] $x = \frac{t}{1 + t}$, $y = \frac{t^2}{1 + t}$
> > $x(1 + t) = t \Rightarrow t = \frac{x}{1 - x}$. Then $y = tx = \frac{x^2}{1 - x}$, for $x \ne 1$.
>
> Parametric form is natural in mechanics: a projectile is $x = ut\cos\alpha$, $y = ut\sin\alpha - \frac12gt^2$, and eliminating $t$ gives its parabolic path.


## 19.2 Parametric calculus

> [!sec]- Read 19.2
> $\frac{dy}{dx} = \frac{dy/dt}{dx/dt}$. Area under a parametric curve: $\int y\,dx = \int y\frac{dx}{dt}dt$ with $t$-limits.
>
> > [!example] Tangent and normal to $x = t^2$, $y = t^3 - 3t$ at $t = 2$
> > $\frac{dy}{dx} = \frac{3t^2 - 3}{2t} = \frac94$ at $t = 2$; the point is $(4, 2)$. Tangent $y - 2 = \frac94(x - 4)$. Stationary points where $\frac{dy}{dt} = 0$: $t = \pm1$, at $(1, \mp2)$. Vertical tangents where $\frac{dx}{dt} = 0$: $t = 0$, at $(0, 0)$.
>
> > [!example] Area under $x = t^2$, $y = 2t$ for $0 \le t \le 2$
> > $\int y\frac{dx}{dt}dt = \int_0^2 2t\cdot2t\,dt = \frac{4t^3}{3}\Big|_0^2 = \frac{32}{3}$.


## 19.3 Locating roots

> [!sec]- Read 19.3
> If $f$ is continuous on $[a, b]$ and $f(a)$, $f(b)$ have opposite signs, there is a root in $(a, b)$ (the **change of sign** method). It fails for discontinuities (e.g. $\frac1x$) and can miss repeated roots or pairs of roots close together.
>
> > [!example] Show $x^3 - 3x - 5 = 0$ has a root between $2$ and $3$, then narrow it
> > $f(2) = -3 < 0$, $f(3) = 13 > 0$, and $f$ is continuous, so there is a root in $(2, 3)$. $f(2.2) = -0.952$, $f(2.3) = 0.267$: root in $(2.2, 2.3)$. To show the root is $2.28$ to 2 d.p., check the sign change between $2.275$ and $2.285$: $f(2.275) = -0.0505$, $f(2.285) = 0.0756$. ✓


## 19.4 Iteration

> [!sec]- Read 19.4
> Rearrange $f(x) = 0$ as $x = g(x)$ and iterate $x_{n+1} = g(x_n)$. It converges near a root $\alpha$ if $|g'(\alpha)| < 1$. Draw **staircase** (if $0 < g' < 1$) or **cobweb** (if $-1 < g' < 0$) diagrams.
>
> > [!example] Different rearrangements behave differently
> > $x^3 - 3x - 5 = 0$ can be written $x = \sqrt[3]{3x + 5}$ or $x = \frac{x^3 - 5}{3}$. Near the root $\alpha \approx 2.279$: for the first $g'(\alpha) = \frac{1}{(3\alpha + 5)^{2/3}} \approx 0.19$, so it converges (staircase). For the second $g'(\alpha) = \alpha^2 \approx 5.2$, so it diverges, however close you start.


## 19.5 Newton–Raphson

> [!sec]- Read 19.5
> $x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$: follow the tangent to the axis. It converges very fast near a root but fails if $f'(x_n) \approx 0$ (tangent nearly horizontal) or the start is far away.
>
> > [!example] $\sqrt2$ by Newton–Raphson
> > $f(x) = x^2 - 2$, $x_0 = 1$: $x_1 = 1.5$, $x_2 = 1.41\dot6$, $x_3 = 1.414216$.
>
> **Derivation**: the tangent at $x_n$ is $y - f(x_n) = f'(x_n)(x - x_n)$; set $y = 0$ to find where it hits the axis. Near a simple root the error roughly squares each step (**quadratic convergence**), which is why the number of correct digits roughly doubles.
>
> > [!example] Newton–Raphson for $x^3 - 3x - 5 = 0$ from $x_0 = 2$
> > $f'(x) = 3x^2 - 3$. $x_1 = 2 - \frac{-3}{9} = 2.3333$; $x_2 = 2.3333 - \frac{0.7037}{13.333} = 2.2806$; $x_3 = 2.2790$. Root $2.279$ (3 d.p.).


## 19.6 The trapezium rule

> [!sec]- Read 19.6
> $\int_a^bydx \approx \frac h2[y_0 + 2(y_1 + \cdots + y_{n-1}) + y_n]$ with $h = \frac{b - a}{n}$. It overestimates for convex curves and underestimates for concave ones. More strips give better accuracy.
>
> **Why it works and how wrong it is.** Each strip is replaced by a trapezium whose top is the chord. If the curve bends upwards (convex) the chords lie above it, so the estimate is too big. The error shrinks like $h^2$: halving $h$ roughly quarters the error, which is the idea behind Richardson extrapolation and Simpson's rule (see chapter 55).
>
> > [!example] $\int_0^1 e^{x^2}dx$ with $4$ strips
> > $h = 0.25$; $y = 1, 1.0645, 1.2840, 1.7551, 2.7183$. Estimate $\frac{0.25}2[1 + 2.7183 + 2(4.1036)] = 1.4907$. True value $1.4627$; the curve is convex so the rule overestimates.


## 19.7 How good is the approximation? (after *Active Calculus* 5.6)

> [!sec]- Read 19.7
> *Active Calculus* compares the left, right, midpoint and trapezium rules on the same integral and notices a pattern: the trapezium rule over-estimates when the curve is **concave up** (chords lie above the curve) and under-estimates when it is **concave down**. The midpoint rule does the opposite, and its error is roughly half the size. Doubling the number of strips cuts the trapezium error by about a factor of four.
>
> OpenStax's Newton's method section adds the matching warning for root-finding: the method converges very fast near a simple root, but can fail if the starting point is near a stationary point (the tangent is almost flat and sends you far away).
>
> > [!example] Trapezium versus midpoint
> > $\int_1^2 \frac1x\,dx = \ln 2 \approx 0.693147$. With $2$ strips ($h = 0.5$):
> > Trapezium: $\frac{0.5}{2}\left(1 + 2 \times \tfrac23 + 0.5\right) = 0.708333$ (too big: $\frac1x$ is concave up).
> > Midpoint: $0.5\left(\tfrac{1}{1.25} + \tfrac{1}{1.75}\right) = 0.685714$ (too small).
> > Errors: $+0.0152$ and $-0.0074$, about $2 : 1$, as the book predicts.

## Key Terms

[[19 Definitions#Parametric equations|parametric equations]], [[19 Definitions#Change of sign|change of sign]], [[19 Definitions#Fixed-point iteration|fixed-point iteration]], [[19 Definitions#Newton–Raphson method|newton–raphson method]], [[19 Definitions#Trapezium rule|trapezium rule]], [[19 Definitions#Cobweb diagram|cobweb diagram]]

## Summary

Describe curves with a parameter, differentiate and integrate parametrically, and find roots and areas numerically.

---
Worked problems are in [[19 Practice Questions]] and the chapter paper is [[19 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 19})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 19, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
