---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 28
page: "simple"
tags: ["oc/ch28", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 28"]]})
```

> [!tabs]
> [[28 Source Notes|Source]] **Simple** [[28 Derivations|Proofs]] [[28 Flashcards|Flashcards]] [[28 Practice Questions|Questions]] [[28 Exam Paper|Paper]] [[28 Definitions|Defs]] [[28 Equations|Eqns]] [[27 Simple Notes|◀ 27]] [[29 Simple Notes|29 ▶]]

# 28 · Complex numbers (simple)

> [!lede]
> Chapter 28 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 28, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 28})
```

> [!oneline] In one sentence
> Use Cartesian form to add, modulus–argument form to multiply and take powers or roots, and think of every complex number as a point in the plane.

## What this chapter is about
Complex numbers add $i = \sqrt{-1}$ to the number system, so every quadratic has roots. They turn out to describe rotations and waves, and they make some trig and polynomial problems much easier.

## The ideas in plain words
### 28.1 Arithmetic
A complex number is $z = a + bi$. Add and multiply as with algebra, replacing $i^2$ by $-1$. The **conjugate** is $z^* = a - bi$, and $zz^* = a^2 + b^2$ is real, so to divide, multiply top and bottom by the conjugate of the bottom.

### 28.2 Argand diagrams
Plot $a + bi$ as the point $(a, b)$. Adding complex numbers is like adding vectors. Loci like $|z - (2 + i)| = 3$ (a circle) and $\arg(z - 1) = \frac\pi4$ (a half-line) describe regions in the plane.

### 28.3 Modulus–argument and exponential forms
$|z| = \sqrt{a^2 + b^2}$ is the distance from $0$; $\arg z$ is the angle from the positive real axis (in $(-\pi, \pi]$). Then $z = r(\cos\theta + i\sin\theta) = re^{i\theta}$. When multiplying, multiply the moduli and **add** the arguments.

### 28.4 De Moivre's theorem
$(\cos\theta + i\sin\theta)^n = \cos n\theta + i\sin n\theta$. Use it for powers, and to express $\cos3\theta$ or $\sin^4\theta$ in other forms.

### 28.5 Roots
The $n$th roots of a complex number are equally spaced around a circle. Write $w = Re^{i\phi}$, then $z = R^{1/n}e^{i(\phi + 2k\pi)/n}$ for $k = 0, 1, \dots, n - 1$. For polynomials with real coefficients, non-real roots come in conjugate pairs.

## Worked example
> [!example] Simplify $\dfrac{3 + 4i}{1 - 2i}$
> Multiply by $\frac{1 + 2i}{1 + 2i}$: $\frac{(3 + 4i)(1 + 2i)}{5} = \frac{3 + 6i + 4i - 8}{5} = -1 + 2i$.

> [!example] Find the cube roots of $8i$
> $8i = 8e^{i\pi/2}$. Roots: $2e^{i(\pi/6 + 2k\pi/3)}$, i.e. $2e^{i\pi/6}$, $2e^{i5\pi/6}$, $2e^{-i\pi/2}$, which are $\sqrt3 + i$, $-\sqrt3 + i$ and $-2i$.

## How exams test it
- Given one complex root of a cubic or quartic, find the others.
- Sketch and shade loci on an Argand diagram.
- Use de Moivre to derive a multiple-angle identity.

## Quick summary

### Arithmetic (28.1)
- Divide by the [[28 Definitions#Complex conjugate|conjugate]]; real polynomials have conjugate pair roots.

### Geometry (28.2–28.3)
- [[28 Definitions#Modulus of a complex number|Modulus]] = distance; [[28 Definitions#Argument|argument]] = angle.
- Multiply: multiply moduli, add arguments.

### Powers and roots (28.4–28.5)
- [[28 Definitions#De Moivre's theorem|De Moivre]] for powers.
- $n$ roots on a circle, spaced $\frac{2\pi}{n}$.

### Common mistakes
- $\arg(-1 - i) = \frac\pi4$ (it is $-\frac{3\pi}4$).
- Giving one root of $z^n = w$ instead of $n$.

### Links to related chapters
- [[34 Simple Notes|34 · Hyperbolic functions]]: links via $e^{ix}$.
- [[49 Simple Notes|49 · Complex analysis]]: calculus of complex functions.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 28})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 28, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
