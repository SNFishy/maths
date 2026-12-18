---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 12
page: "simple"
tags: ["oc/ch12", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 12"]]})
```

> [!tabs]
> [[12 Source Notes|Source]] **Simple** [[12 Derivations|Proofs]] [[12 Flashcards|Flashcards]] [[12 Practice Questions|Questions]] [[12 Exam Paper|Paper]] [[12 Definitions|Defs]] [[12 Equations|Eqns]] [[11 Simple Notes|◀ 11]] [[13 Simple Notes|13 ▶]]

# 12 · Integration (simple)

> [!lede]
> Chapter 12 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 12, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 12})
```

> [!oneline] In one sentence
> Raise the power, divide by the new power, add $+c$; for a definite integral subtract top limit minus bottom limit.

## What this chapter is about
Integration is the reverse of differentiation. It has two uses: finding a function from its gradient, and finding the **area** under a curve. The Fundamental Theorem of Calculus says these are the same thing.

## The ideas in plain words
### 12.1 Integration as anti-differentiation
To integrate $x^n$, raise the power by one and divide by the new power: $\int x^n\,dx = \frac{x^{n+1}}{n+1} + c$ (for $n \ne -1$). The $+c$ is there because constants vanish when you differentiate, so you cannot know what it was.

### 12.2 Finding the constant
If you are told a point on the curve, substitute it after integrating to find $c$. This gives the exact curve rather than a whole family of parallel curves.

### 12.3 Definite integrals
$\int_a^b f(x)\,dx = F(b) - F(a)$, where $F$ is any antiderivative. The $c$ cancels, so leave it out. Write the bracket $[F(x)]_a^b$ clearly, then substitute the top limit minus the bottom limit.

### 12.4 Areas
A definite integral gives the area between a curve and the $x$-axis, but area **below** the axis comes out negative. If a curve crosses the axis, split the integral at the root and add the sizes. For the area between two curves, integrate (top minus bottom).

## Worked example
> [!example] The curve has $\frac{dy}{dx} = 6x^2 - 4x$ and passes through $(1, 5)$. Find its equation.
> $y = 2x^3 - 2x^2 + c$. At $(1, 5)$: $5 = 2 - 2 + c$, so $c = 5$ and $y = 2x^3 - 2x^2 + 5$.

> [!example] Area between $y = 4x - x^2$ and the $x$-axis
> Roots at $x = 0$ and $x = 4$. $\int_0^4 (4x - x^2)\,dx = \left[2x^2 - \frac{x^3}{3}\right]_0^4 = 32 - \frac{64}{3} = \frac{32}{3}$.

## How exams test it
- Rewrite before integrating: $\frac{x^2 + 1}{\sqrt x} = x^{3/2} + x^{-1/2}$.
- Areas involving a line and a curve: find intersections, then combine a triangle or trapezium with an integral.
- Watch for curves below the axis, where the integral gives a negative value.

## Quick summary

### Indefinite (12.1–12.2)
- $x^n \to \frac{x^{n+1}}{n+1}$, $n \ne -1$; always $+c$.
- Use a known point to find [[12 Definitions#Constant of integration|$c$]].

### Definite and area (12.3–12.4)
- $[F]_a^b = F(b) - F(a)$.
- Area under the axis is negative; split at roots.
- Between curves: top minus bottom.

### Common mistakes
- Forgetting $+c$.
- Adding signed areas so they cancel.

### Links to related chapters
- [[11 Simple Notes|11 · Differentiation]]: the reverse process.
- [[18 Simple Notes|18 · Further integration]]: substitution, parts, partial fractions.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 12})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 12, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
