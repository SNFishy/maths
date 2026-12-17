---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 54
page: "source"
tags: ["oc/ch54", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 54"]]})
```

> [!tabs]
> **Source** [[54 Simple Notes|Simple]] [[54 Derivations|Proofs]] [[54 Flashcards|Flashcards]] [[54 Practice Questions|Questions]] [[54 Exam Paper|Paper]] [[54 Definitions|Defs]] [[54 Equations|Eqns]] [[53 Source Notes|◀ 53]] [[55 Source Notes|55 ▶]]

# 54 · Fourier series and PDEs

> [!lede]
> The full notes for chapter 54, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 54 · Source Notes
> Written for this site from standard second-year methods courses and the CLP-2 text, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 54, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 54})
```

## Contents
[[#54.1 Fourier series|54.1]] · [[#54.2 Convergence|54.2]] · [[#54.3 The heat equation|54.3]] · [[#54.4 The wave equation|54.4]] · [[#54.5 Laplace's equation|54.5]]

## 54.1 Fourier series

> [!sec]- Read 54.1
> A $2L$-periodic function has $f(x) \sim \frac{a_0}{2} + \sum_{n\ge1}\left(a_n\cos\frac{n\pi x}{L} + b_n\sin\frac{n\pi x}{L}\right)$ with $a_n = \frac1L\int_{-L}^Lf\cos\frac{n\pi x}{L}dx$, $b_n = \frac1L\int_{-L}^Lf\sin\frac{n\pi x}{L}dx$. This works because sines and cosines are **orthogonal** on $[-L, L]$. Even functions have only cosines; odd functions only sines.
>
> > [!example] $f(x) = x$ on $(-\pi, \pi)$
> > Odd, so $a_n = 0$; $b_n = \frac{2(-1)^{n+1}}{n}$: $x = 2(\sin x - \frac{\sin2x}{2} + \frac{\sin3x}{3} - \cdots)$.


## 54.2 Convergence

> [!sec]- Read 54.2
> For piecewise smooth $f$ the series converges to $f(x)$ where $f$ is continuous and to the average of the left and right limits at a jump. Near a jump there is a persistent overshoot of about 9% (**Gibbs phenomenon**). **Parseval**: $\frac1L\int_{-L}^Lf^2 = \frac{a_0^2}{2} + \sum(a_n^2 + b_n^2)$. Half-range series extend a function on $[0, L]$ as even (cosine series) or odd (sine series).


## 54.3 The heat equation

> [!sec]- Read 54.3
> $u_t = ku_{xx}$ on $0 < x < L$ with $u(0, t) = u(L, t) = 0$. **Separation of variables** $u = X(x)T(t)$ gives $X'' = -\lambda X$, $T' = -k\lambda T$; boundary conditions force $\lambda = (\frac{n\pi}{L})^2$. So $u = \sum b_ne^{-k(n\pi/L)^2t}\sin\frac{n\pi x}{L}$ with $b_n$ the sine coefficients of $u(x, 0)$. High modes decay fastest.


## 54.4 The wave equation

> [!sec]- Read 54.4
> $u_{tt} = c^2u_{xx}$ with fixed ends: $u = \sum\sin\frac{n\pi x}{L}\left(A_n\cos\frac{n\pi ct}{L} + B_n\sin\frac{n\pi ct}{L}\right)$. **d'Alembert's** solution on the line: $u = \frac12[f(x - ct) + f(x + ct)] + \frac{1}{2c}\int_{x-ct}^{x+ct}g$.


## 54.5 Laplace's equation

> [!sec]- Read 54.5
> $u_{xx} + u_{yy} = 0$ (steady states). On a rectangle separate variables to get $\sin$ in one direction and $\sinh$ in the other. Solutions are harmonic and satisfy the **maximum principle**.

## Key Terms

[[54 Definitions#Fourier series|fourier series]], [[54 Definitions#Fourier coefficients|fourier coefficients]], [[54 Definitions#Gibbs phenomenon|gibbs phenomenon]], [[54 Definitions#Parseval's identity|parseval's identity]], [[54 Definitions#Separation of variables|separation of variables]], [[54 Definitions#Heat equation|heat equation]], [[54 Definitions#Wave equation|wave equation]], [[54 Definitions#Laplace's equation|laplace's equation]]

## Summary

Write periodic functions as sums of sines and cosines, then solve the heat, wave and Laplace equations by separation of variables.

---
Worked problems are in [[54 Practice Questions]] and the chapter paper is [[54 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 54})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 54, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
