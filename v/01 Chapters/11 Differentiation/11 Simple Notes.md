---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 11
page: "simple"
tags: ["oc/ch11", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> [[11 Source Notes|Source]] **Simple** [[11 Derivations|Proofs]] [[11 Flashcards|Flashcards]] [[11 Practice Questions|Questions]] [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] [[11 Equations|Eqns]] [[10 Simple Notes|◀ 10]] [[12 Simple Notes|12 ▶]]

# 11 · Differentiation (simple)

> [!lede]
> Chapter 11 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 11, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 11})
```

> [!oneline] In one sentence
> Bring the power down and drop it by one, then set the derivative to zero for turning points and use it as a gradient for tangents.

## What this chapter is about
Differentiation finds the **gradient** of a curve at any point, which is the rate at which $y$ changes with $x$. With it you can find tangents, maximum and minimum points, and solve "best value" problems.

## The ideas in plain words
### 11.1 The gradient of a curve
A curve's gradient changes from point to point. Take a chord between $x$ and $x + h$, find its gradient, then let $h$ shrink to $0$. The result, $\frac{dy}{dx}$ or $f'(x)$, is the gradient of the tangent. Doing this from scratch is called "differentiation from first principles".

### 11.2 Differentiating powers
The rule: $\frac{d}{dx}x^n = nx^{n-1}$. Multiply by the power, then lower the power by one. Constants disappear. Before differentiating, rewrite roots and fractions as powers: $\sqrt x = x^{1/2}$, $\frac{3}{x^2} = 3x^{-2}$.

### 11.3 Tangents and normals
At a point on the curve, the tangent's gradient is $f'(x)$ there. The normal is perpendicular to the tangent, so its gradient is $-\frac{1}{f'(x)}$. Then use $y - y_1 = m(x - x_1)$.

### 11.4 Increasing, decreasing and stationary points
Where $f'(x) > 0$ the curve goes up; where $f'(x) < 0$ it goes down. **Stationary points** are where $f'(x) = 0$. To tell a maximum from a minimum, use the second derivative: $f'' < 0$ is a maximum, $f'' > 0$ a minimum.

### 11.5 Optimisation
To make something as large or small as possible, write it as a function of **one** variable (use the given constraint to remove the other), differentiate, set it equal to $0$, solve and check it is a max or a min.

## Worked example
> [!example] Stationary points of $y = x^3 - 3x^2 - 9x + 5$
> $\frac{dy}{dx} = 3x^2 - 6x - 9 = 3(x - 3)(x + 1) = 0$, so $x = 3$ or $x = -1$.
> $\frac{d^2y}{dx^2} = 6x - 6$: at $x = -1$ it is $-12$ (maximum, $y = 10$); at $x = 3$ it is $12$ (minimum, $y = -22$).

> [!example] An open box from a $12 \times 12$ sheet, cutting squares of side $x$ from each corner
> $V = x(12 - 2x)^2$. $\frac{dV}{dx} = (12 - 2x)^2 - 4x(12 - 2x) = (12 - 2x)(12 - 6x) = 0$, so $x = 2$ (the other root $x = 6$ gives no box). The maximum volume is $2 \times 8^2 = 128$.

## How exams test it
- Differentiation from first principles for $x^2$ or $x^3$: show the limit clearly.
- Tangent and normal equations, often then finding where the normal meets the curve again.
- Optimisation with a constraint, finished by "justify that this is a maximum".

## Quick summary

### The idea (11.1)
- [[11 Definitions#Derivative|Derivative]] = gradient of the tangent = limit of chord gradients.

### Rules (11.2)
- $x^n \to nx^{n-1}$; constants vanish; write roots and fractions as powers first.

### Using it (11.3–11.5)
- Tangent gradient $f'(a)$; [[11 Definitions#Normal|normal]] gradient $-1/f'(a)$.
- [[11 Definitions#Stationary point|Stationary]] where $f' = 0$; $f'' > 0$ min, $f'' < 0$ max.
- Optimisation: one variable, differentiate, set to zero, justify.

### Common mistakes
- Differentiating $\frac{1}{x}$ as $\ln x$ (that's integrating).
- Forgetting to justify max/min.

### Links to related chapters
- [[12 Simple Notes|12 · Integration]]: the reverse process.
- [[17 Simple Notes|17 · Further differentiation]]: chain, product and quotient rules.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 11})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 11, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
