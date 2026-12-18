---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 16
page: "source"
tags: ["oc/ch16", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> **Source** [[16 Simple Notes|Simple]] [[16 Derivations|Proofs]] [[16 Flashcards|Flashcards]] [[16 Practice Questions|Questions]] [[16 Exam Paper|Paper]] [[16 Definitions|Defs]] [[16 Equations|Eqns]] [[15 Source Notes|◀ 15]] [[17 Source Notes|17 ▶]]

# 16 · Radians and trigonometric identities

> [!lede]
> The full notes for chapter 16, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 16 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240) and the Pure Mathematics texts, with worked examples and exam links.
>
> **Read alongside:** Cambridge Pure Mathematics 1, chapter 7 (radians, arcs and sectors); Edexcel Pure Year 1, chapter 10; Siklos, the STEP trigonometry problems.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 16, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 16})
```

## Contents
[[#16.1 Radians|16.1]] · [[#16.2 Reciprocal and inverse functions|16.2]] · [[#16.3 Compound angles|16.3]] · [[#16.4 Double angles|16.4]] · [[#16.5 Harmonic form|16.5]] · [[#16.6 Proving identities|16.6]]

## 16.1 Radians

> [!sec]- Read 16.1
> $\pi$ radians $= 180°$. One radian is the angle subtended by an arc equal in length to the radius. Arc length $s = r\theta$ and sector area $A = \frac12r^2\theta$ ($\theta$ in radians). For small $\theta$: $\sin\theta \approx \theta$, $\tan\theta \approx \theta$, $\cos\theta \approx 1 - \frac{\theta^2}{2}$.
>
> Radians make calculus clean: with $\theta$ in radians, $\frac{d}{d\theta}\sin\theta = \cos\theta$ exactly, because $\frac{\sin h}{h} \to 1$ as $h \to 0$. In degrees an extra factor $\frac{\pi}{180}$ would appear everywhere.
>
> > [!example] Segment area
> > A chord subtends angle $\theta = 1.2$ rad at the centre of a circle of radius $5$ cm. Segment area = sector − triangle $= \frac12r^2(\theta - \sin\theta) = 12.5(1.2 - 0.932) = 3.35$ cm².
>
> > [!example] Small-angle approximation
> > For small $\theta$, $\dfrac{1 - \cos 4\theta}{\theta\sin\theta} \approx \dfrac{1 - (1 - 8\theta^2)}{\theta^2} = 8$, using $\cos x \approx 1 - \frac{x^2}2$ and $\sin x \approx x$.


## 16.2 Reciprocal and inverse functions

> [!sec]- Read 16.2
> $\sec x = \frac1{\cos x}$, $\csc x = \frac1{\sin x}$, $\cot x = \frac1{\tan x}$. From $\sin^2 + \cos^2 = 1$: $1 + \tan^2x = \sec^2x$ and $1 + \cot^2x = \csc^2x$. The inverse functions $\arcsin$, $\arccos$, $\arctan$ have restricted ranges $[-\frac\pi2, \frac\pi2]$, $[0, \pi]$, $(-\frac\pi2, \frac\pi2)$.
>
> > [!example] Solve $\tan^2x + \sec x - 1 = 0$, $0 \le x < 2\pi$
> > $\sec^2 x - 1 + \sec x - 1 = 0 \Rightarrow \sec^2x + \sec x - 2 = 0 \Rightarrow (\sec x + 2)(\sec x - 1) = 0$. $\sec x = 1$: $\cos x = 1$, $x = 0$. $\sec x = -2$: $\cos x = -\frac12$, $x = \frac{2\pi}3, \frac{4\pi}3$.
>
> The restricted ranges of the inverse functions are chosen so that each is one-to-one: $\arcsin$ and $\arctan$ give angles in $[-\frac\pi2, \frac\pi2]$, $\arccos$ in $[0, \pi]$.


## 16.3 Compound angles

> [!sec]- Read 16.3
> $\sin(A \pm B) = \sin A\cos B \pm \cos A\sin B$, $\cos(A \pm B) = \cos A\cos B \mp \sin A\sin B$, $\tan(A \pm B) = \frac{\tan A \pm \tan B}{1 \mp \tan A\tan B}$.
>
> **Where they come from.** Put two angles at the centre of the unit circle: the points $(\cos A, \sin A)$ and $(\cos B, \sin B)$. The squared distance between them, by the cosine rule, is $2 - 2\cos(A - B)$, and by coordinates it is $2 - 2(\cos A\cos B + \sin A\sin B)$. So $\cos(A - B) = \cos A\cos B + \sin A\sin B$, and the others follow by replacing $B$ with $-B$ or $90° - B$.
>
> > [!example] Find $\sin 75°$ exactly
> > $\sin(45° + 30°) = \frac{\sqrt2}2\cdot\frac{\sqrt3}2 + \frac{\sqrt2}2\cdot\frac12 = \frac{\sqrt6 + \sqrt2}{4}$.


## 16.4 Double angles

> [!sec]- Read 16.4
> $\sin 2A = 2\sin A\cos A$; $\cos 2A = \cos^2A - \sin^2A = 2\cos^2A - 1 = 1 - 2\sin^2A$; $\tan 2A = \frac{2\tan A}{1 - \tan^2 A}$. Choose the form of $\cos 2A$ that leaves one trig function.
>
> > [!example] Solve $\cos 2x = \sin x$, $0 \le x < 2\pi$
> > $1 - 2\sin^2x = \sin x \Rightarrow (2\sin x - 1)(\sin x + 1) = 0$. $\sin x = \frac12$: $x = \frac\pi6, \frac{5\pi}6$; $\sin x = -1$: $x = \frac{3\pi}2$.
>
> The double angle formulae are the compound formulae with $B = A$. The forms $\cos^2A = \frac12(1 + \cos 2A)$ and $\sin^2A = \frac12(1 - \cos2A)$ are essential for integration later.
>
> > [!example] Express $\cos 3\theta$ in terms of $\cos\theta$
> > $\cos(2\theta + \theta) = \cos2\theta\cos\theta - \sin2\theta\sin\theta = (2c^2 - 1)c - 2s^2c = 2c^3 - c - 2c(1 - c^2) = 4c^3 - 3c$, where $c = \cos\theta$, $s = \sin\theta$.


## 16.5 Harmonic form

> [!sec]- Read 16.5
> $a\sin x + b\cos x = R\sin(x + \alpha)$ with $R = \sqrt{a^2 + b^2}$ and $\tan\alpha = \frac ba$. This gives max/min values ($\pm R$) and solves equations like $3\sin x + 4\cos x = 2$.
>
> Expand $R\sin(x + \alpha) = R\sin x\cos\alpha + R\cos x\sin\alpha$ and compare with $a\sin x + b\cos x$: $R\cos\alpha = a$, $R\sin\alpha = b$. Squaring and adding gives $R$; dividing gives $\tan\alpha$. For $a\sin x - b\cos x$ use $R\sin(x - \alpha)$, and for cosines use $R\cos(x \pm \alpha)$.
>
> > [!example] Find the maximum of $\dfrac{10}{3 + 2\sin x + \cos x}$
> > $2\sin x + \cos x = \sqrt5\sin(x + 0.4636)$ ranges over $[-\sqrt5, \sqrt5]$. The denominator ranges from $3 - \sqrt5$ to $3 + \sqrt5$ (always positive), so the fraction's maximum is $\frac{10}{3 - \sqrt5} = 13.1$, when $\sin(x + 0.4636) = -1$.


## 16.6 Proving identities

> [!sec]- Read 16.6
> Start from one side (usually the more complicated) and transform it into the other. Don't treat the identity as an equation and work on both sides at once.
>
> Useful moves: write everything in sin and cos; combine fractions; use $\sin^2 + \cos^2 = 1$ to switch between them; factorise; look for double angles.
>
> > [!example] Prove $\dfrac{\sin 2A}{1 + \cos 2A} \equiv \tan A$
> > LHS $= \dfrac{2\sin A\cos A}{1 + 2\cos^2A - 1} = \dfrac{2\sin A\cos A}{2\cos^2A} = \tan A$. ∎
>
> > [!example] Prove $\csc 2x + \cot 2x \equiv \cot x$
> > LHS $= \dfrac{1 + \cos 2x}{\sin 2x} = \dfrac{2\cos^2x}{2\sin x\cos x} = \dfrac{\cos x}{\sin x}$. ∎

## Key Terms

[[16 Definitions#Radian|radian]], [[16 Definitions#Secant|secant]], [[16 Definitions#Cosecant|cosecant]], [[16 Definitions#Cotangent|cotangent]], [[16 Definitions#Compound angle formula|compound angle formula]], [[16 Definitions#Double angle formula|double angle formula]], [[16 Definitions#Harmonic form|harmonic form]], [[16 Definitions#Small angle approximation|small angle approximation]]

## Summary

Measure angles in radians, then use reciprocal, compound and double angle identities and $R\cos(x - \alpha)$ to simplify and solve.

---
Worked problems are in [[16 Practice Questions]] and the chapter paper is [[16 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 16})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 16, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
