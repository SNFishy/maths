---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 36
page: "simple"
tags: ["oc/ch36", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 36"]]})
```

> [!tabs]
> [[36 Source Notes|Source]] **Simple** [[36 Derivations|Proofs]] [[36 Flashcards|Flashcards]] [[36 Practice Questions|Questions]] [[36 Exam Paper|Paper]] [[36 Definitions|Defs]] [[36 Equations|Eqns]] [[35 Simple Notes|◀ 35]] [[37 Simple Notes|37 ▶]]

# 36 · Differential equations (simple)

> [!lede]
> Chapter 36 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 36, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 36})
```

> [!oneline] In one sentence
> First-order linear: integrating factor; second-order constant coefficients: auxiliary equation for the CF, then guess a PI of the same form.

## What this chapter is about
A differential equation links a function to its derivatives. This chapter solves the standard types: first-order linear equations (with an integrating factor) and second-order equations with constant coefficients. These model cooling, circuits, springs and populations.

## The ideas in plain words
### 36.1 First-order linear equations
Write the equation as $\frac{dy}{dx} + P(x)y = Q(x)$. Multiply through by the integrating factor $e^{\int P\,dx}$. The left side becomes the derivative of $y \times$ (integrating factor), so integrate both sides.

### 36.2 Second-order homogeneous
For $ay'' + by' + cy = 0$, solve the **auxiliary equation** $am^2 + bm + c = 0$. Two real roots: $y = Ae^{m_1x} + Be^{m_2x}$. Repeated root: $y = (A + Bx)e^{mx}$. Complex roots $p \pm qi$: $y = e^{px}(A\cos qx + B\sin qx)$.

### 36.3 Non-homogeneous
For $ay'' + by' + cy = f(x)$, the general solution is the **complementary function** (from 36.2) plus a **particular integral**: try a function of the same type as $f(x)$, e.g. $\lambda e^{2x}$ for $e^{2x}$. If the trial is already in the complementary function, multiply it by $x$.

### 36.4 Oscillations
$\ddot x + \omega^2x = 0$ is simple harmonic motion. Adding a damping term $k\dot x$ gives heavy, critical or light damping depending on whether the auxiliary roots are real distinct, repeated or complex.

### 36.5 Coupled systems
Two linked equations, like predator–prey models, can be turned into one second-order equation by differentiating one and substituting the other.

## Worked example
> [!example] Solve $\frac{dy}{dx} + \frac{2y}{x} = x$
> Integrating factor $e^{\int 2/x\,dx} = x^2$. Then $\frac{d}{dx}(x^2y) = x^3$, so $x^2y = \frac{x^4}{4} + c$ and $y = \frac{x^2}{4} + \frac{c}{x^2}$.

> [!example] Solve $y'' - 5y' + 6y = 12$
> Auxiliary: $m^2 - 5m + 6 = 0$, $m = 2, 3$. Particular integral: try $y = \lambda$, so $6\lambda = 12$, $\lambda = 2$. General solution $y = Ae^{2x} + Be^{3x} + 2$.

## How exams test it
- Integrating factor, then a particular solution from an initial condition.
- Second-order equations with a given particular-integral form.
- Model criticism: what happens as $t \to \infty$, and is that realistic?

## Quick summary

### First order (36.1)
- [[36 Definitions#Integrating factor|IF]] $e^{\int P}$; left side is a product derivative.

### Second order (36.2–36.3)
- Three cases of the [[36 Definitions#Auxiliary equation|auxiliary equation]].
- GS = [[36 Definitions#Complementary function|CF]] + [[36 Definitions#Particular integral|PI]]; multiply by $t$ on overlap.

### Models (36.4–36.5)
- SHM, damping types, coupled systems by elimination.

### Common mistakes
- Using initial conditions on the CF before adding the PI.
- Forgetting to multiply by $t$ when the PI overlaps.

### Links to related chapters
- [[18 Simple Notes|18 · Further integration]]: separable equations.
- [[44 Simple Notes|44 · Ordinary differential equations]]: theory and systems at university.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 36})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 36, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
