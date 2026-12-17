---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 16
page: "source"
tags: ["oc/ch16", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> **Source** [[16 Simple Notes|Simple]] [[16 Derivations|Proofs]] [[16 Flashcards|Flashcards]] [[16 Practice Questions|Questions]] [[16 Exam Paper|Paper]] [[16 Definitions|Defs]] [[16 Equations|Eqns]] [[15 Source Notes|◀ 15]] [[17 Source Notes|17 ▶]]

# 16 · Radians and trigonometric identities

> [!lede]
> The full notes for chapter 16, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 16 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240) and the Pure Mathematics texts, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 16, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 16})
```

## Contents
[[#16.1 Radians|16.1]] · [[#16.2 Reciprocal and inverse functions|16.2]] · [[#16.3 Compound angles|16.3]] · [[#16.4 Double angles|16.4]] · [[#16.5 Harmonic form|16.5]] · [[#16.6 Proving identities|16.6]]

## 16.1 Radians

> [!sec]- Read 16.1
> $\pi$ radians $= 180°$. One radian is the angle subtended by an arc equal in length to the radius. Arc length $s = r\theta$ and sector area $A = \frac12r^2\theta$ ($\theta$ in radians). For small $\theta$: $\sin\theta \approx \theta$, $\tan\theta \approx \theta$, $\cos\theta \approx 1 - \frac{\theta^2}{2}$.


## 16.2 Reciprocal and inverse functions

> [!sec]- Read 16.2
> $\sec x = \frac1{\cos x}$, $\csc x = \frac1{\sin x}$, $\cot x = \frac1{\tan x}$. From $\sin^2 + \cos^2 = 1$: $1 + \tan^2x = \sec^2x$ and $1 + \cot^2x = \csc^2x$. The inverse functions $\arcsin$, $\arccos$, $\arctan$ have restricted ranges $[-\frac\pi2, \frac\pi2]$, $[0, \pi]$, $(-\frac\pi2, \frac\pi2)$.


## 16.3 Compound angles

> [!sec]- Read 16.3
> $\sin(A \pm B) = \sin A\cos B \pm \cos A\sin B$, $\cos(A \pm B) = \cos A\cos B \mp \sin A\sin B$, $\tan(A \pm B) = \frac{\tan A \pm \tan B}{1 \mp \tan A\tan B}$.


## 16.4 Double angles

> [!sec]- Read 16.4
> $\sin 2A = 2\sin A\cos A$; $\cos 2A = \cos^2A - \sin^2A = 2\cos^2A - 1 = 1 - 2\sin^2A$; $\tan 2A = \frac{2\tan A}{1 - \tan^2 A}$. Choose the form of $\cos 2A$ that leaves one trig function.
>
> > [!example] Solve $\cos 2x = \sin x$, $0 \le x < 2\pi$
> > $1 - 2\sin^2x = \sin x \Rightarrow (2\sin x - 1)(\sin x + 1) = 0$. $\sin x = \frac12$: $x = \frac\pi6, \frac{5\pi}6$; $\sin x = -1$: $x = \frac{3\pi}2$.


## 16.5 Harmonic form

> [!sec]- Read 16.5
> $a\sin x + b\cos x = R\sin(x + \alpha)$ with $R = \sqrt{a^2 + b^2}$ and $\tan\alpha = \frac ba$. This gives max/min values ($\pm R$) and solves equations like $3\sin x + 4\cos x = 2$.


## 16.6 Proving identities

> [!sec]- Read 16.6
> Start from one side (usually the more complicated) and transform it into the other. Don't treat the identity as an equation and work on both sides at once.

## Key Terms

[[16 Definitions#Radian|radian]], [[16 Definitions#Secant|secant]], [[16 Definitions#Cosecant|cosecant]], [[16 Definitions#Cotangent|cotangent]], [[16 Definitions#Compound angle formula|compound angle formula]], [[16 Definitions#Double angle formula|double angle formula]], [[16 Definitions#Harmonic form|harmonic form]], [[16 Definitions#Small angle approximation|small angle approximation]]

## Summary

Measure angles in radians, then use reciprocal, compound and double angle identities and $R\cos(x - \alpha)$ to simplify and solve.

---
Worked problems are in [[16 Practice Questions]] and the chapter paper is [[16 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 16})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 16, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
