---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 19
page: "simple"
tags: ["oc/ch19", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> [[19 Source Notes|Source]] **Simple** [[19 Derivations|Proofs]] [[19 Flashcards|Flashcards]] [[19 Practice Questions|Questions]] [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] [[19 Equations|Eqns]] [[18 Simple Notes|◀ 18]] [[20 Simple Notes|20 ▶]]

# 19 · Parametric equations and numerical methods (simple)

> [!lede]
> Chapter 19 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 19, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 19})
```

> [!oneline] In one sentence
> Divide $\frac{dy}{dt}$ by $\frac{dx}{dt}$; trap roots by sign change and close in with iteration or Newton–Raphson; estimate areas with trapezia.

## What this chapter is about
Two separate ideas. **Parametric equations** describe a curve by giving $x$ and $y$ both in terms of a third variable $t$. **Numerical methods** find approximate answers when exact algebra is impossible: roots by iteration or Newton–Raphson, areas by the trapezium rule.

## The ideas in plain words
### 19.1 Parametric equations
Each value of $t$ gives a point $(x(t), y(t))$. To get a Cartesian equation, eliminate $t$: make $t$ the subject of one equation and substitute, or use an identity like $\sin^2 t + \cos^2 t = 1$.

### 19.2 Parametric calculus
$\frac{dy}{dx} = \frac{dy/dt}{dx/dt}$. For areas, $\int y\,dx = \int y\frac{dx}{dt}dt$, with the limits changed to $t$-values.

### 19.3 Locating roots
If $f(x)$ is continuous and changes sign between $a$ and $b$, there is a root between them. Be careful: a sign change can fail if there is an asymptote, and two roots close together give no sign change.

### 19.4 Iteration
Rearrange $f(x) = 0$ into $x = g(x)$ and use $x_{n+1} = g(x_n)$. It converges if $|g'(x)| < 1$ near the root. A staircase or cobweb diagram shows what happens.

### 19.5 Newton–Raphson
$x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$ follows the tangent down to the axis. It is very fast, but fails if $f'(x_n)$ is near $0$ (the tangent is nearly flat).

### 19.6 The trapezium rule
Split the area into $n$ strips of width $h$: area $\approx \frac h2[y_0 + 2(y_1 + \dots + y_{n-1}) + y_n]$. It overestimates for curves that bend upwards and underestimates for those that bend downwards. More strips give a better answer.

## Worked example
> [!example] Newton–Raphson for $x^3 - 2x - 5 = 0$ starting at $x_0 = 2$
> $f'(x) = 3x^2 - 2$. $x_1 = 2 - \frac{-1}{10} = 2.1$; $x_2 = 2.1 - \frac{0.061}{11.23} = 2.0946$ (4 d.p.).

> [!example] Cartesian equation of $x = 3\cos t$, $y = 3\sin t$
> $x^2 + y^2 = 9(\cos^2 t + \sin^2 t) = 9$: a circle of radius $3$.

## How exams test it
- "Show that the root lies between 1 and 2" with a sign-change conclusion sentence.
- Show an equation can be rearranged into a given iterative formula, then iterate.
- Explain why Newton–Raphson fails for a given starting value.
- Trapezium rule, then "state whether this is an over- or under-estimate".

## Quick summary

### Parametrics (19.1–19.2)
- Eliminate $t$ for the Cartesian equation.
- [[19 Definitions#Parametric equations|Parametric]] gradient $\frac{\dot y}{\dot x}$.

### Numerical methods (19.3–19.6)
- [[19 Definitions#Change of sign|Sign change]] needs continuity.
- Iteration converges if $|g'(\alpha)| < 1$.
- [[19 Definitions#Newton–Raphson method|Newton–Raphson]] fails if $f' \approx 0$.
- Trapezium rule: convex ⇒ overestimate.

### Common mistakes
- Using degrees in iterations with trig.
- Forgetting to change limits to $t$.

### Links to related chapters
- [[55 Simple Notes|55 · Numerical analysis]]: error analysis and more methods.
- [[33 Simple Notes|33 · Polar coordinates]]: another way to describe curves.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 19})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 19, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
