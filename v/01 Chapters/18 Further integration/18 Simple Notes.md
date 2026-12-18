---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 18
page: "simple"
tags: ["oc/ch18", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 18"]]})
```

> [!tabs]
> [[18 Source Notes|Source]] **Simple** [[18 Derivations|Proofs]] [[18 Flashcards|Flashcards]] [[18 Practice Questions|Questions]] [[18 Exam Paper|Paper]] [[18 Definitions|Defs]] [[18 Equations|Eqns]] [[17 Simple Notes|◀ 17]] [[19 Simple Notes|19 ▶]]

# 18 · Further integration (simple)

> [!lede]
> Chapter 18 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 18, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 18})
```

> [!oneline] In one sentence
> Recognise the pattern: reverse chain rule, an identity, a substitution, parts for products, or partial fractions for rational functions.

## What this chapter is about
This chapter extends integration beyond powers of $x$: standard results, trig identities, substitution, by parts and partial fractions. It finishes with volumes of revolution and solving differential equations, where integration is the main tool.

## The ideas in plain words
### 18.1 Standard integrals
Reverse the standard derivatives: $\int e^{kx}dx = \frac1k e^{kx}$, $\int\frac1x dx = \ln|x|$, $\int\cos kx\,dx = \frac1k\sin kx$, $\int\sin kx\,dx = -\frac1k\cos kx$. A useful pattern: $\int\frac{f'(x)}{f(x)}dx = \ln|f(x)|$.

### 18.2 Using identities
You cannot integrate $\sin^2 x$ directly, but $\sin^2 x = \frac12(1 - \cos2x)$ can be. Similarly use $\cos^2 x = \frac12(1 + \cos2x)$ and $\tan^2 x = \sec^2 x - 1$.

### 18.3 Integration by substitution
Choose $u$ to simplify the integral, find $\frac{du}{dx}$, replace **every** $x$ (including $dx$), integrate in $u$, then substitute back. For definite integrals, change the limits to $u$-values instead.

### 18.4 Integration by parts
$\int u\frac{dv}{dx}dx = uv - \int v\frac{du}{dx}dx$. Choose $u$ to be the part that gets simpler when differentiated (usually the power of $x$, but choose $\ln x$ as $u$ when it appears).

### 18.5 Partial fractions
Split a fraction like $\frac{5x + 1}{(x - 1)(x + 2)}$ into $\frac{A}{x - 1} + \frac{B}{x + 2}$; each piece integrates to a log.

### 18.6 Volumes and differential equations
Rotating $y = f(x)$ about the $x$-axis gives volume $\pi\int y^2\,dx$. For a differential equation $\frac{dy}{dx} = f(x)g(y)$, **separate the variables**: $\int\frac{1}{g(y)}dy = \int f(x)\,dx$, then use the initial condition.

## Worked example
> [!example] $\displaystyle\int_0^1 xe^{2x}dx$
> By parts with $u = x$, $\frac{dv}{dx} = e^{2x}$: $\left[\frac x2e^{2x}\right]_0^1 - \int_0^1\frac12e^{2x}dx = \frac{e^2}{2} - \left[\frac14e^{2x}\right]_0^1 = \frac{e^2}{2} - \frac{e^2}{4} + \frac14 = \frac{e^2 + 1}{4}$.

> [!example] Solve $\frac{dy}{dx} = xy$ with $y = 2$ when $x = 0$
> $\int\frac1y dy = \int x\,dx$, so $\ln|y| = \frac{x^2}{2} + c$, giving $y = Ae^{x^2/2}$. $y(0) = 2$ gives $A = 2$: $y = 2e^{x^2/2}$.

## How exams test it
- "Use the substitution $u = \dots$ to find…" with limits to change.
- By parts twice, e.g. $\int x^2e^x\,dx$.
- Partial fractions, then a definite integral giving an answer like $\ln\frac{a}{b}$.
- Forming and solving a differential equation from a context ("rate proportional to…").

## Quick summary

### Standard forms (18.1–18.2)
- $\int\frac{f'}{f} = \ln|f|$; use double angle identities for $\sin^2$, $\cos^2$.

### Techniques (18.3–18.5)
- [[18 Definitions#Integration by substitution|Substitution]]: change $dx$ and the limits.
- [[18 Definitions#Integration by parts|Parts]]: $uv - \int vu'$.
- Partial fractions then logs.

### Applications (18.6)
- $V = \pi\int y^2dx$; [[18 Definitions#Separable differential equation|separate variables]].

### Common mistakes
- Not changing limits in a substitution.
- Choosing $u = e^x$ in parts for $\int xe^x dx$.

### Links to related chapters
- [[12 Simple Notes|12 · Integration]]: basic integration.
- [[36 Simple Notes|36 · Differential equations]]: more types of DE.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 18})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 18, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
