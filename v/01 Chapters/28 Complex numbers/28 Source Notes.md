---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 28
page: "source"
tags: ["oc/ch28", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 28"]]})
```

> [!tabs]
> **Source** [[28 Simple Notes|Simple]] [[28 Derivations|Proofs]] [[28 Flashcards|Flashcards]] [[28 Practice Questions|Questions]] [[28 Exam Paper|Paper]] [[28 Definitions|Defs]] [[28 Equations|Eqns]] [[27 Source Notes|◀ 27]] [[29 Source Notes|29 ▶]]

# 28 · Complex numbers

> [!lede]
> The full notes for chapter 28, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 28 · Source Notes
> Written for this site from the OCR A-level Further Mathematics specification (H245) and the Siklos advanced problems collection, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 28, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 28})
```

## Contents
[[#28.1 Arithmetic|28.1]] · [[#28.2 Argand diagrams|28.2]] · [[#28.3 Modulus–argument and exponential forms|28.3]] · [[#28.4 De Moivre's theorem|28.4]] · [[#28.5 Roots|28.5]]

## 28.1 Arithmetic

> [!sec]- Read 28.1
> A **complex number** is $z = x + iy$ with $i^2 = -1$; $x = \mathrm{Re}(z)$, $y = \mathrm{Im}(z)$. Add and multiply as with algebra, replacing $i^2$ by $-1$. The **complex conjugate** is $z^* = x - iy$, and $zz^* = x^2 + y^2$. Divide by multiplying top and bottom by the conjugate of the denominator. Real polynomials have non-real roots in conjugate pairs.


## 28.2 Argand diagrams

> [!sec]- Read 28.2
> Plot $z$ as the point $(x, y)$. The **modulus** $|z| = \sqrt{x^2 + y^2}$ is the distance from the origin; the **argument** $\arg z = \theta$ is the angle from the positive real axis, with $-\pi < \theta \le \pi$ (check the quadrant). Loci: $|z - a| = r$ is a circle; $|z - a| = |z - b|$ is the perpendicular bisector; $\arg(z - a) = \theta$ is a half-line.


## 28.3 Modulus–argument and exponential forms

> [!sec]- Read 28.3
> $z = r(\cos\theta + i\sin\theta) = re^{i\theta}$ (Euler). Multiplying multiplies moduli and adds arguments; dividing divides moduli and subtracts arguments.


## 28.4 De Moivre's theorem

> [!sec]- Read 28.4
> $(\cos\theta + i\sin\theta)^n = \cos n\theta + i\sin n\theta$. Use it to raise to powers and, with the binomial theorem, to express $\cos n\theta$ in powers of $\cos\theta$. With $z = e^{i\theta}$: $z^n + z^{-n} = 2\cos n\theta$ and $z^n - z^{-n} = 2i\sin n\theta$, used to write $\cos^n\theta$ in multiple angles.


## 28.5 Roots

> [!sec]- Read 28.5
> The equation $z^n = w$ has $n$ roots, equally spaced on a circle of radius $|w|^{1/n}$. The $n$th **roots of unity** are $e^{2\pi ik/n}$, $k = 0, \ldots, n - 1$; they sum to 0 and form a regular $n$-gon.
>
> > [!example] Cube roots of $8i$
> > $8i = 8e^{i\pi/2}$, so $z = 2e^{i(\pi/6 + 2\pi k/3)}$: $\sqrt3 + i$, $-\sqrt3 + i$, $-2i$.

## Key Terms

[[28 Definitions#Complex number|complex number]], [[28 Definitions#Complex conjugate|complex conjugate]], [[28 Definitions#Modulus of a complex number|modulus of a complex number]], [[28 Definitions#Argument|argument]], [[28 Definitions#Argand diagram|argand diagram]], [[28 Definitions#De Moivre's theorem|de moivre's theorem]], [[28 Definitions#Root of unity|root of unity]], [[28 Definitions#Euler's formula|euler's formula]]

## Summary

$i^2 = -1$ extends the reals; work in Cartesian, modulus–argument and exponential form, use Argand diagrams, de Moivre and roots of unity.

---
Worked problems are in [[28 Practice Questions]] and the chapter paper is [[28 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 28})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 28, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
