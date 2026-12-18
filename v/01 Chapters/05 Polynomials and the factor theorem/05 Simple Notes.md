---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 5
page: "simple"
tags: ["oc/ch05", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 5"]]})
```

> [!tabs]
> [[05 Source Notes|Source]] **Simple** [[05 Derivations|Proofs]] [[05 Flashcards|Flashcards]] [[05 Practice Questions|Questions]] [[05 Exam Paper|Paper]] [[05 Definitions|Defs]] [[05 Equations|Eqns]] [[04 Simple Notes|◀ 4]] [[06 Simple Notes|6 ▶]]

# 5 · Polynomials and the factor theorem (simple)

> [!lede]
> Chapter 5 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 5, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 5})
```

> [!oneline] In one sentence
> $f(a) = 0$ means $(x - a)$ is a factor; divide it out to leave a quadratic, then factorise that.

## What this chapter is about
Polynomials are expressions built from whole-number powers of $x$, like $2x^3 - 3x^2 + 4$. The main skill is **factorising** cubics and quartics, because factors give roots, and roots let you solve equations and sketch graphs.

## The ideas in plain words
### 5.1 Polynomials
The **degree** is the highest power. A degree-$n$ polynomial has at most $n$ real roots and at most $n - 1$ turning points. Adding and multiplying polynomials is just careful expanding and collecting like terms.

### 5.2 Algebraic division
Dividing a polynomial by $(x - a)$ works like long division with numbers. You can also compare coefficients: write $x^3 + \dots = (x - a)(x^2 + px + q)$ and match the powers to find $p$ and $q$.

### 5.3 The factor and remainder theorems
**Factor theorem**: if $f(a) = 0$ then $(x - a)$ is a factor. This turns factorising into "try small numbers": test $f(1)$, $f(-1)$, $f(2)$, … until one gives $0$. **Remainder theorem**: dividing $f(x)$ by $(x - a)$ leaves remainder $f(a)$.

### 5.4 Sketching polynomials
For a sketch you need the roots, the $y$-intercept and the overall shape. A positive cubic goes from bottom-left to top-right. A **repeated** root means the curve touches the axis and turns back instead of crossing it.

## Worked example
> [!example] Fully factorise $f(x) = x^3 - 2x^2 - 5x + 6$
> $f(1) = 1 - 2 - 5 + 6 = 0$, so $(x - 1)$ is a factor.
> Dividing gives $f(x) = (x - 1)(x^2 - x - 6) = (x - 1)(x - 3)(x + 2)$.
> Roots: $x = 1, 3, -2$; $y$-intercept $6$.

> [!example] Remainder when $2x^3 + x - 7$ is divided by $(x - 2)$
> $f(2) = 16 + 2 - 7 = 11$, so the remainder is $11$.

## How exams test it
- "Use the factor theorem to show that $(x + 2)$ is a factor": write $f(-2) = \dots = 0$, **so** $(x + 2)$ is a factor.
- Find unknown coefficients from two remainder conditions, giving simultaneous equations.
- Factorise fully, then sketch with all intercepts labelled.

## Quick summary

### Division and theorems (5.2–5.3)
- $f(x) = (x - a)q(x) + r$ and $r = f(a)$ ([[05 Definitions#Remainder theorem|remainder theorem]]).
- [[05 Definitions#Factor theorem|Factor theorem]]: $f(a) = 0 \Leftrightarrow (x - a)$ is a factor.

### Sketches (5.4)
- Single root: crosses. [[05 Definitions#Repeated root|Repeated]]: touches.

### Common mistakes
- Testing $f(-a)$ for the factor $(x - a)$.
- Missing out zero terms (e.g. $x^3 + 0x^2$) in long division.

### Links to related chapters
- [[06 Simple Notes|06 · Graphs and transformations]]: sketching cubics and quartics.
- [[30 Simple Notes|30 · Induction, series and roots of polynomials]]: sums and products of roots.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 5})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 5, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
