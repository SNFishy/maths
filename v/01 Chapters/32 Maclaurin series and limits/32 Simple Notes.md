---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 32
page: "simple"
tags: ["oc/ch32", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 32"]]})
```

> [!tabs]
> [[32 Source Notes|Source]] **Simple** [[32 Derivations|Proofs]] [[32 Flashcards|Flashcards]] [[32 Practice Questions|Questions]] [[32 Exam Paper|Paper]] [[32 Definitions|Defs]] [[32 Equations|Eqns]] [[31 Simple Notes|◀ 31]] [[33 Simple Notes|33 ▶]]

# 32 · Maclaurin series and limits (simple)

> [!lede]
> Chapter 32 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 32, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 32})
```

> [!oneline] In one sentence
> Build $f(x) \approx \sum\frac{f^{(r)}(0)}{r!}x^r$, reuse the standard series by substitution and multiplication, and expand to evaluate limits.

## What this chapter is about
A Maclaurin series writes a function as an "infinite polynomial", like $e^x = 1 + x + \frac{x^2}{2!} + \dots$. Polynomials are easy to compute, differentiate and integrate, so series give good approximations and make tricky limits simple.

## The ideas in plain words
### 32.1 Maclaurin series
$f(x) = f(0) + f'(0)x + \frac{f''(0)}{2!}x^2 + \frac{f'''(0)}{3!}x^3 + \dots$ Each term makes the polynomial match one more derivative of the function at $x = 0$.

### 32.2 Standard series
Learn: $e^x = \sum\frac{x^r}{r!}$; $\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \dots$; $\cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \dots$; $\ln(1 + x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \dots$ (valid for $-1 < x \le 1$); and the binomial series $(1 + x)^n$.

### 32.3 Combining series
Replace $x$ by $2x$ or $x^2$, multiply two series, or differentiate and integrate term by term. Only keep the terms you need.

### 32.4 Limits
For limits like $\lim_{x\to0}\frac{\sin x - x}{x^3}$, replace the functions by their series and cancel: here $\frac{-x^3/6 + \dots}{x^3} \to -\frac16$. L'Hôpital's rule is an alternative.

### 32.5 Improper integrals
An integral with an infinite limit, or an integrand that blows up, is evaluated as a limit. It converges if the limit is finite; for example $\int_1^\infty\frac{1}{x^2}dx = 1$ but $\int_1^\infty\frac1x dx$ diverges.

## Worked example
> [!example] Series for $e^{2x}\sin x$ up to $x^3$
> $e^{2x} = 1 + 2x + 2x^2 + \dots$ and $\sin x = x - \frac{x^3}{6} + \dots$. Multiplying: $x + 2x^2 + 2x^3 - \frac{x^3}{6} = x + 2x^2 + \frac{11}{6}x^3$.

> [!example] $\displaystyle\lim_{x\to0}\frac{1 - \cos x}{x^2}$
> $1 - \cos x = \frac{x^2}{2} - \frac{x^4}{24} + \dots$, so the limit is $\frac12$.

## How exams test it
- Find a Maclaurin series by differentiating repeatedly, then state its range of validity.
- Use series to evaluate a limit or approximate an integral.
- Evaluate an improper integral and show it converges.

## Quick summary

### Series (32.1–32.3)
- [[32 Definitions#Maclaurin series|Maclaurin]] coefficient $\frac{f^{(r)}(0)}{r!}$.
- Learn $e^x$, $\sin$, $\cos$, $\ln(1 + x)$, $(1 + x)^n$ and their validity.

### Limits (32.4–32.5)
- Expand and cancel; exponentials beat powers beat logs.
- [[32 Definitions#Improper integral|Improper integrals]] as limits.

### Common mistakes
- Forgetting the factorial.
- Ignoring the range of validity after substitution.

### Links to related chapters
- [[39 Simple Notes|39 · Series and convergence]]: why series converge.
- [[34 Simple Notes|34 · Hyperbolic functions]]: $\sinh$ and $\cosh$ series.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 32})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 32, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
