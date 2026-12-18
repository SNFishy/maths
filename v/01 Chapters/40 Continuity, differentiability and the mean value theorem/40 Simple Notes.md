---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 40
page: "simple"
tags: ["oc/ch40", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> [[40 Source Notes|Source]] **Simple** [[40 Derivations|Proofs]] [[40 Flashcards|Flashcards]] [[40 Practice Questions|Questions]] [[40 Exam Paper|Paper]] [[40 Definitions|Defs]] [[40 Equations|Eqns]] [[39 Simple Notes|◀ 39]] [[41 Simple Notes|41 ▶]]

# 40 · Continuity, differentiability and the mean value theorem (simple)

> [!lede]
> Chapter 40 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 40, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 40})
```

> [!oneline] In one sentence
> Continuity gives IVT and extreme values; differentiability gives Rolle and the MVT, which turn derivative facts into facts about functions.

## What this chapter is about
This chapter puts continuity and differentiability on a rigorous footing, then proves the big theorems that calculus relies on: the Intermediate Value Theorem, the Extreme Value Theorem, Rolle's theorem and the Mean Value Theorem.

## The ideas in plain words
### 40.1 Limits of functions and continuity
$\lim_{x\to a}f(x) = L$ means $f(x)$ can be made as close to $L$ as you like by taking $x$ close enough to $a$ (the $\varepsilon$–$\delta$ definition). $f$ is **continuous** at $a$ if $\lim_{x\to a}f(x) = f(a)$: no jumps, holes or blow-ups.

### 40.2 Big theorems on continuity
**IVT**: a continuous function on $[a, b]$ takes every value between $f(a)$ and $f(b)$, which is why sign changes find roots. **EVT**: a continuous function on a closed, bounded interval attains a maximum and a minimum.

### 40.3 Differentiability
$f'(a) = \lim_{h\to0}\frac{f(a + h) - f(a)}{h}$ if it exists. Differentiable implies continuous, but not the other way: $|x|$ is continuous at $0$ but has a corner there.

### 40.4 Rolle and the mean value theorem
**Rolle**: if $f(a) = f(b)$, there is a point between with $f'(c) = 0$. **MVT**: there is a $c$ with $f'(c) = \frac{f(b) - f(a)}{b - a}$, i.e. the tangent is parallel to the chord. Consequences: $f' = 0 \Rightarrow f$ constant; $f' > 0 \Rightarrow f$ increasing.

### 40.5 L'Hôpital and Taylor
For "$\frac00$" limits, $\lim\frac fg = \lim\frac{f'}{g'}$ if the right side exists. **Taylor's theorem** gives a polynomial approximation with an explicit error term.

## Worked example
> [!example] Show $x^3 + x - 1 = 0$ has exactly one real root
> $f(0) = -1 < 0$, $f(1) = 1 > 0$ and $f$ is continuous, so by the IVT there is a root in $(0, 1)$. $f'(x) = 3x^2 + 1 > 0$, so $f$ is strictly increasing and there is only one.

> [!example] $\displaystyle\lim_{x\to0}\frac{e^x - 1 - x}{x^2}$
> L'Hôpital twice: $\frac{e^x - 1}{2x} \to \frac{e^x}{2} \to \frac12$.

## How exams test it
- $\varepsilon$–$\delta$ proofs of continuity for simple functions.
- Use IVT and MVT to prove existence or uniqueness results and inequalities like $|\sin a - \sin b| \le |a - b|$.
- Find where a piecewise function is continuous or differentiable.

## Quick summary

### Continuity (40.1–40.2)
- [[40 Definitions#Continuous function|Continuous]]: limit equals value.
- [[40 Definitions#Intermediate value theorem|IVT]] finds roots; extreme value theorem on closed intervals.

### Derivatives (40.3–40.5)
- Differentiable ⇒ continuous, not conversely.
- [[40 Definitions#Mean value theorem|MVT]]: some tangent is parallel to the chord.
- L'Hôpital for $\frac00$; Taylor with remainder.

### Common mistakes
- Using L'Hôpital when the form isn't $\frac00$ or $\frac\infty\infty$.
- Applying IVT to discontinuous functions.

### Links to related chapters
- [[19 Simple Notes|19 · Parametric equations and numerical methods]]: the sign-change method is IVT.
- [[56 Simple Notes|56 · Metric spaces and topology]]: continuity in general.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 40})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 40, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
