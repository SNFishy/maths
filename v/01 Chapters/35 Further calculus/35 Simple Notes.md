---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 35
page: "simple"
tags: ["oc/ch35", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 35"]]})
```

> [!tabs]
> [[35 Source Notes|Source]] **Simple** [[35 Derivations|Proofs]] [[35 Flashcards|Flashcards]] [[35 Practice Questions|Questions]] [[35 Exam Paper|Paper]] [[35 Definitions|Defs]] [[35 Equations|Eqns]] [[34 Simple Notes|◀ 34]] [[36 Simple Notes|36 ▶]]

# 35 · Further calculus (simple)

> [!lede]
> Chapter 35 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 35, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 35})
```

> [!oneline] In one sentence
> Spot $\frac{1}{a^2 + x^2}$ and $\frac{1}{\sqrt{a^2 - x^2}}$ forms, complete the square, and use the right formula for volume, mean value, arc length or surface area.

## What this chapter is about
Further calculus gives you more integrals and more uses for them: integrals that produce inverse trig functions, harder partial fractions, volumes about either axis, mean values, arc lengths, surface areas and reduction formulae.

## The ideas in plain words
### 35.1 Inverse trig integrals
$\int\frac{1}{\sqrt{a^2 - x^2}}dx = \arcsin\frac xa + c$ and $\int\frac{1}{a^2 + x^2}dx = \frac1a\arctan\frac xa + c$. Complete the square to put an integrand into one of these forms.

### 35.2 Partial fractions with quadratic factors
A factor like $(x^2 + 4)$ that does not factorise gets a numerator $Bx + C$. The pieces then integrate to a log and an arctan.

### 35.3 Volumes and mean value
Rotating about the $y$-axis: $V = \pi\int x^2\,dy$. The **mean value** of $f$ on $[a, b]$ is $\frac{1}{b - a}\int_a^b f(x)\,dx$: the height of the rectangle with the same area.

### 35.4 Arc length and surface area
Arc length $s = \int\sqrt{1 + \left(\frac{dy}{dx}\right)^2}dx$ (or $\int\sqrt{\dot x^2 + \dot y^2}\,dt$ for parametric curves). Surface area of revolution about the $x$-axis: $2\pi\int y\,ds$.

### 35.5 Reduction formulae
For integrals like $I_n = \int_0^{\pi/2}\sin^n x\,dx$, integrate by parts once to relate $I_n$ to $I_{n-2}$. Then apply the formula repeatedly down to $I_0$ or $I_1$.

## Worked example
> [!example] $\displaystyle\int_0^2\frac{1}{x^2 + 4}dx$
> $= \left[\frac12\arctan\frac x2\right]_0^2 = \frac12 \cdot \frac\pi4 = \frac\pi8$.

> [!example] Mean value of $\sin x$ on $[0, \pi]$
> $\frac1\pi\int_0^\pi\sin x\,dx = \frac1\pi[-\cos x]_0^\pi = \frac2\pi$.

## How exams test it
- Complete the square, then use arcsin or arctan.
- Prove a reduction formula, then use it for a specific $n$.
- Volume of a solid made by rotating about the $y$-axis, often with a context like a vase.

## Quick summary

### Inverse trig (35.1–35.2)
- $\arctan$ and $\arcsin$ integrals; complete the square.
- $\frac{Bx + C}{x^2 + b^2}$ for quadratic factors.

### Applications (35.3–35.5)
- [[35 Definitions#Mean value of a function|Mean value]] $\frac{1}{b - a}\int f$.
- [[35 Definitions#Arc length|Arc length]] $\int\sqrt{1 + y'^2}dx$.
- [[35 Definitions#Reduction formula|Reduction formulae]] by parts.

### Common mistakes
- Forgetting the $\frac1a$ in the arctan integral.
- Using $\pi\int y^2dx$ for rotation about the $y$-axis.

### Links to related chapters
- [[34 Simple Notes|34 · Hyperbolic functions]]: the $\operatorname{arsinh}$ and $\operatorname{arcosh}$ integrals.
- [[41 Simple Notes|41 · Integration techniques and applications]]: university-level techniques.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 35})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 35, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
