---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 16
page: "simple"
tags: ["oc/ch16", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> [[16 Source Notes|Source]] **Simple** [[16 Derivations|Proofs]] [[16 Flashcards|Flashcards]] [[16 Practice Questions|Questions]] [[16 Exam Paper|Paper]] [[16 Definitions|Defs]] [[16 Equations|Eqns]] [[15 Simple Notes|◀ 15]] [[17 Simple Notes|17 ▶]]

# 16 · Radians and trigonometric identities (simple)

> [!lede]
> Chapter 16 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 16, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 16})
```

> [!oneline] In one sentence
> Work in radians, swap between equivalent forms using the identities, and combine $a\sin x + b\cos x$ into $R\sin(x + \alpha)$.

## What this chapter is about
Radians are the natural way to measure angles in calculus, and this chapter adds a toolkit of identities: reciprocal functions, compound angles, double angles and the harmonic form $R\sin(x + \alpha)$.

## The ideas in plain words
### 16.1 Radians
One radian is the angle at the centre of a circle where the arc equals the radius. A full turn is $2\pi$ radians, so $180° = \pi$. Arc length is $s = r\theta$ and sector area is $\frac12 r^2\theta$ (with $\theta$ in radians). For small $\theta$: $\sin\theta \approx \theta$, $\cos\theta \approx 1 - \frac{\theta^2}{2}$, $\tan\theta \approx \theta$.

### 16.2 Reciprocal and inverse functions
$\sec x = \frac{1}{\cos x}$, $\csc x = \frac{1}{\sin x}$, $\cot x = \frac{1}{\tan x}$. Dividing $\sin^2 + \cos^2 = 1$ by $\cos^2$ gives $1 + \tan^2 x = \sec^2 x$; by $\sin^2$ gives $1 + \cot^2 x = \csc^2 x$. $\arcsin$, $\arccos$, $\arctan$ are the inverses on restricted domains.

### 16.3 Compound angles
$\sin(A \pm B) = \sin A\cos B \pm \cos A\sin B$ and $\cos(A \pm B) = \cos A\cos B \mp \sin A\sin B$. These give exact values like $\sin 75° = \sin(45° + 30°)$.

### 16.4 Double angles
Set $B = A$: $\sin 2A = 2\sin A\cos A$ and $\cos 2A = \cos^2 A - \sin^2 A = 2\cos^2 A - 1 = 1 - 2\sin^2 A$. Pick the version of $\cos 2A$ that matches the rest of the equation.

### 16.5 Harmonic form
$a\sin x + b\cos x$ can be written as $R\sin(x + \alpha)$ with $R = \sqrt{a^2 + b^2}$ and $\tan\alpha = \frac ba$. This makes the maximum ($R$) and solving easy.

### 16.6 Proving identities
Start from the more complicated side and work towards the other. Convert everything into $\sin$ and $\cos$ if stuck, and never treat the identity as an equation by doing the same thing to both sides.

## Worked example
> [!example] Write $3\sin x + 4\cos x$ as $R\sin(x + \alpha)$ and state its maximum
> $R = \sqrt{9 + 16} = 5$; $\tan\alpha = \frac43$, $\alpha = 0.927$ rad. So $3\sin x + 4\cos x = 5\sin(x + 0.927)$, maximum $5$ at $x + 0.927 = \frac\pi2$, i.e. $x = 0.644$.

> [!example] Find the exact value of $\cos 15°$
> $\cos(45° - 30°) = \frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2} + \frac{\sqrt2}{2}\cdot\frac12 = \frac{\sqrt6 + \sqrt2}{4}$.

## How exams test it
- Sector and segment problems in radians.
- "Prove that…" identities, then "hence solve".
- Harmonic form, then find the max or min of an expression like $\frac{1}{10 + 3\sin x + 4\cos x}$.

## Quick summary

### Radians (16.1)
- $s = r\theta$, $A = \frac12r^2\theta$; [[16 Definitions#Small angle approximation|small angles]].

### Identities (16.2–16.4)
- $1 + \tan^2 = \sec^2$; compound and [[16 Definitions#Double angle formula|double angle]] formulae.
- Pick the $\cos2A$ form that gives a single trig function.

### Harmonic form (16.5)
- $R = \sqrt{a^2 + b^2}$; max $R$, min $-R$.

### Common mistakes
- Using degrees in $s = r\theta$.
- $\sin(A + B) = \sin A + \sin B$.

### Links to related chapters
- [[09 Simple Notes|09 · Trigonometry]]: the basics.
- [[17 Simple Notes|17 · Further differentiation]]: derivatives of trig functions need radians.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 16})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 16, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
