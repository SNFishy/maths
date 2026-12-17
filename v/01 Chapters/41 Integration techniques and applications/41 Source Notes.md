---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 41
page: "source"
tags: ["oc/ch41", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 41"]]})
```

> [!tabs]
> **Source** [[41 Simple Notes|Simple]] [[41 Derivations|Proofs]] [[41 Flashcards|Flashcards]] [[41 Practice Questions|Questions]] [[41 Exam Paper|Paper]] [[41 Definitions|Defs]] [[41 Equations|Eqns]] [[40 Source Notes|◀ 40]] [[42 Source Notes|42 ▶]]

# 41 · Integration techniques and applications

> [!lede]
> The full notes for chapter 41, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 41 · Source Notes
> Written for this site from the CLP-2 integral calculus text and the Open University M103 text, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 41, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 41})
```

## Contents
[[#41.1 The Riemann integral|41.1]] · [[#41.2 Trigonometric integrals and substitutions|41.2]] · [[#41.3 Improper integrals|41.3]] · [[#41.4 Numerical integration|41.4]] · [[#41.5 Applications|41.5]]

## 41.1 The Riemann integral

> [!sec]- Read 41.1
> Partition $[a, b]$, form **Riemann sums** $\sum f(x_i^*)\Delta x_i$; $f$ is integrable if they converge as the mesh shrinks. Continuous functions on $[a, b]$ are integrable. **Fundamental theorem of calculus**: if $F(x) = \int_a^xf(t)\,dt$ with $f$ continuous then $F'(x) = f(x)$; and $\int_a^bf = G(b) - G(a)$ for any antiderivative $G$.


## 41.2 Trigonometric integrals and substitutions

> [!sec]- Read 41.2
> For $\int\sin^mx\cos^nx\,dx$: if one power is odd, save one factor and convert the rest with $\sin^2 + \cos^2 = 1$; if both are even, use double-angle formulas. **Trig substitution**: $\sqrt{a^2 - x^2}$ → $x = a\sin\theta$; $\sqrt{a^2 + x^2}$ → $x = a\tan\theta$; $\sqrt{x^2 - a^2}$ → $x = a\sec\theta$.
>
> > [!example] $\int_0^1\sqrt{1 - x^2}\,dx$
> > $x = \sin\theta$: $\int_0^{\pi/2}\cos^2\theta\,d\theta = \frac\pi4$ (a quarter of the unit disc).


## 41.3 Improper integrals

> [!sec]- Read 41.3
> $\int_a^\infty f = \lim_{t\to\infty}\int_a^tf$. $\int_1^\infty\frac{dx}{x^p}$ converges iff $p > 1$; $\int_0^1\frac{dx}{x^p}$ converges iff $p < 1$. **Comparison**: if $0 \le f \le g$ and $\int g$ converges, so does $\int f$.


## 41.4 Numerical integration

> [!sec]- Read 41.4
> Midpoint rule error $\le \frac{K(b - a)^3}{24n^2}$; trapezium error $\le \frac{K(b - a)^3}{12n^2}$ with $K = \max|f''|$; **Simpson's rule** $\frac h3[y_0 + 4y_1 + 2y_2 + \cdots + 4y_{n-1} + y_n]$ ($n$ even) has error $\le \frac{L(b - a)^5}{180n^4}$, $L = \max|f^{(4)}|$.


## 41.5 Applications

> [!sec]- Read 41.5
> Centre of mass of a lamina: $\bar x = \frac{\int x\,y\,dx}{\int y\,dx}$, $\bar y = \frac{\int\frac12y^2dx}{\int y\,dx}$. Work $W = \int F\,dx$. Probability densities: $\int f = 1$, $E(X) = \int xf(x)\,dx$.

## Key Terms

[[41 Definitions#Riemann sum|riemann sum]], [[41 Definitions#Integrable|integrable]], [[41 Definitions#Fundamental theorem of calculus|fundamental theorem of calculus]], [[41 Definitions#Trigonometric substitution|trigonometric substitution]], [[41 Definitions#Improper integral|improper integral]], [[41 Definitions#Simpson's rule|simpson's rule]]

## Summary

Riemann sums define the integral; trig substitutions, partial fractions and numerical rules handle hard integrals; improper integrals and applications follow.

---
Worked problems are in [[41 Practice Questions]] and the chapter paper is [[41 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 41})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 41, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
