---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 41
page: "source"
tags: ["oc/ch41", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 41"]]})
```

> [!tabs]
> **Source** [[41 Simple Notes|Simple]] [[41 Derivations|Proofs]] [[41 Flashcards|Flashcards]] [[41 Practice Questions|Questions]] [[41 Exam Paper|Paper]] [[41 Definitions|Defs]] [[41 Equations|Eqns]] [[40 Source Notes|◀ 40]] [[42 Source Notes|42 ▶]]

# 41 · Integration techniques and applications

> [!lede]
> The full notes for chapter 41, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 41 · Source Notes
> Written for this site from the CLP-2 integral calculus text and the Open University M103 text, with worked examples and exam links.
>
> **Read alongside:** CLP-2, sections 1.1 (definition of the integral), 1.8–1.9 (trigonometric integrals and substitution), 1.11 (numerical integration), 1.12 (improper integrals); M103 notes (Edelstein-Keshet), the chapters on Riemann sums and applications.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 41, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 41})
```

## Contents
[[#41.1 The Riemann integral|41.1]] · [[#41.2 Trigonometric integrals and substitutions|41.2]] · [[#41.3 Improper integrals|41.3]] · [[#41.4 Numerical integration|41.4]] · [[#41.5 Applications|41.5]]

## 41.1 The Riemann integral

> [!sec]- Read 41.1
> Partition $[a, b]$, form **Riemann sums** $\sum f(x_i^*)\Delta x_i$; $f$ is integrable if they converge as the mesh shrinks. Continuous functions on $[a, b]$ are integrable. **Fundamental theorem of calculus**: if $F(x) = \int_a^xf(t)\,dt$ with $f$ continuous then $F'(x) = f(x)$; and $\int_a^bf = G(b) - G(a)$ for any antiderivative $G$.
>
> A bounded $f$ is **Riemann integrable** on $[a, b]$ when the upper and lower sums over partitions can be squeezed together. Every continuous function and every monotone function is integrable. The **fundamental theorem**: if $f$ is continuous then $F(x) = \int_a^xf$ is differentiable with $F' = f$.
>
> > [!example] $\displaystyle\int_0^1x\,dx$ from the definition
> > With $n$ equal strips and right endpoints, the sum is $\sum_{k=1}^n\frac kn\cdot\frac1n = \frac{n(n + 1)}{2n^2} \to \frac12$.
>
> > [!example] Differentiating an integral with variable limits
> > $\frac{d}{dx}\int_0^{x^2}e^{-t^2}dt = 2xe^{-x^4}$ (fundamental theorem plus the chain rule).


## 41.2 Trigonometric integrals and substitutions

> [!sec]- Read 41.2
> For $\int\sin^mx\cos^nx\,dx$: if one power is odd, save one factor and convert the rest with $\sin^2 + \cos^2 = 1$; if both are even, use double-angle formulas. **Trig substitution**: $\sqrt{a^2 - x^2}$ → $x = a\sin\theta$; $\sqrt{a^2 + x^2}$ → $x = a\tan\theta$; $\sqrt{x^2 - a^2}$ → $x = a\sec\theta$.
>
> > [!example] $\int_0^1\sqrt{1 - x^2}\,dx$
> > $x = \sin\theta$: $\int_0^{\pi/2}\cos^2\theta\,d\theta = \frac\pi4$ (a quarter of the unit disc).
>
> > [!example] $\displaystyle\int\sec^3x\,dx$
> > Parts with $u = \sec x$, $dv = \sec^2x\,dx$: $I = \sec x\tan x - \int\sec x\tan^2x\,dx = \sec x\tan x - I + \int\sec x\,dx$. So $I = \frac12(\sec x\tan x + \ln|\sec x + \tan x|) + c$.
>
> > [!example] $\displaystyle\int\frac{dx}{(x^2 + 4)^{3/2}}$
> > $x = 2\tan\theta$, $dx = 2\sec^2\theta\,d\theta$: $\int\frac{2\sec^2\theta}{8\sec^3\theta}d\theta = \frac14\sin\theta + c = \frac{x}{4\sqrt{x^2 + 4}} + c$.
>
> The **Weierstrass substitution** $t = \tan\frac x2$ ($\sin x = \frac{2t}{1 + t^2}$, $\cos x = \frac{1 - t^2}{1 + t^2}$, $dx = \frac{2\,dt}{1 + t^2}$) turns any rational function of $\sin$ and $\cos$ into a rational function of $t$.


## 41.3 Improper integrals

> [!sec]- Read 41.3
> $\int_a^\infty f = \lim_{t\to\infty}\int_a^tf$. $\int_1^\infty\frac{dx}{x^p}$ converges iff $p > 1$; $\int_0^1\frac{dx}{x^p}$ converges iff $p < 1$. **Comparison**: if $0 \le f \le g$ and $\int g$ converges, so does $\int f$.
>
> Comparison works for improper integrals too: if $0 \le f \le g$ and $\int g$ converges, so does $\int f$.
>
> > [!example] $\int_1^\infty\dfrac{\sin^2x}{x^2}dx$ converges; $\int_0^\infty e^{-x^2}dx = \frac{\sqrt\pi}{2}$
> > $0 \le \frac{\sin^2x}{x^2} \le \frac1{x^2}$. For the Gaussian, square it and switch to polar coordinates: $I^2 = \int_0^{\pi/2}\int_0^\infty e^{-r^2}r\,dr\,d\theta = \frac\pi4$.


## 41.4 Numerical integration

> [!sec]- Read 41.4
> Midpoint rule error $\le \frac{K(b - a)^3}{24n^2}$; trapezium error $\le \frac{K(b - a)^3}{12n^2}$ with $K = \max|f''|$; **Simpson's rule** $\frac h3[y_0 + 4y_1 + 2y_2 + \cdots + 4y_{n-1} + y_n]$ ($n$ even) has error $\le \frac{L(b - a)^5}{180n^4}$, $L = \max|f^{(4)}|$.
>
> Errors with step $h$: trapezium $O(h^2)$, midpoint $O(h^2)$ (about half the trapezium error, opposite sign), Simpson $O(h^4)$. Simpson's rule is exactly $\frac{2M + T}{3}$, which is why it is so much better.
>
> > [!example] $\int_0^1\frac{4}{1 + x^2}dx = \pi$ with Simpson, $n = 4$
> > $h = 0.25$; $f = 4, 3.7647, 3.2, 2.56, 2$. $S = \frac{0.25}{3}[4 + 2 + 4(3.7647 + 2.56) + 2(3.2)] = 3.14157$, error about $2.5\times10^{-6}$.


## 41.5 Applications

> [!sec]- Read 41.5
> Centre of mass of a lamina: $\bar x = \frac{\int x\,y\,dx}{\int y\,dx}$, $\bar y = \frac{\int\frac12y^2dx}{\int y\,dx}$. Work $W = \int F\,dx$. Probability densities: $\int f = 1$, $E(X) = \int xf(x)\,dx$.
>
> Integrals as "sums of small pieces" give many quantities: **work** $W = \int F\,dx$; **mass** $\int\rho\,dV$; **centre of mass** $\bar x = \frac{\int x\,dm}{\int dm}$; **probability** $\int f(x)\,dx$.
>
> > [!example] Pumping water out of a tank
> > A cylindrical tank of radius $1$ m and height $3$ m is full of water ($\rho = 1000$ kg m⁻³). Pumping it all out over the top: a slice at depth $y$ below the top has weight $1000g\pi\,dy$ and is lifted $y$, so $W = \int_0^31000g\pi y\,dy = 4500\pi g \approx 1.39\times10^5$ J.

## Key Terms

[[41 Definitions#Riemann sum|riemann sum]], [[41 Definitions#Integrable|integrable]], [[41 Definitions#Fundamental theorem of calculus|fundamental theorem of calculus]], [[41 Definitions#Trigonometric substitution|trigonometric substitution]], [[41 Definitions#Improper integral|improper integral]], [[41 Definitions#Simpson's rule|simpson's rule]]

## Summary

Riemann sums define the integral; trig substitutions, partial fractions and numerical rules handle hard integrals; improper integrals and applications follow.

---
Worked problems are in [[41 Practice Questions]] and the chapter paper is [[41 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 41})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 41, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
