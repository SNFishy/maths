---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 41
page: "simple"
tags: ["oc/ch41", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 41"]]})
```

> [!tabs]
> [[41 Source Notes|Source]] **Simple** [[41 Derivations|Proofs]] [[41 Flashcards|Flashcards]] [[41 Practice Questions|Questions]] [[41 Exam Paper|Paper]] [[41 Definitions|Defs]] [[41 Equations|Eqns]] [[40 Simple Notes|◀ 40]] [[42 Simple Notes|42 ▶]]

# 41 · Integration techniques and applications (simple)

> [!lede]
> Chapter 41 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 41, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 41})
```

> [!oneline] In one sentence
> The integral is a limit of Riemann sums; choose a technique by the shape of the integrand, treat infinite ranges as limits, and use Simpson when exact methods fail.

## What this chapter is about
At university, integration gets a proper definition (the Riemann integral), a wider set of techniques, a careful treatment of improper integrals, numerical methods for integrals you cannot do exactly, and applications in geometry and physics.

## The ideas in plain words
### 41.1 The Riemann integral
Chop $[a, b]$ into pieces, and on each piece use the lowest and highest values of $f$ to make lower and upper sums. If these squeeze together as the pieces shrink, $f$ is **integrable** and the common limit is $\int_a^b f$. Every continuous function on a closed interval is integrable.

### 41.2 Trigonometric integrals and substitutions
For $\int\sin^m x\cos^n x\,dx$: if one power is odd, peel one factor off and use $\sin^2 + \cos^2 = 1$; if both are even, use double-angle formulas. For $\sqrt{a^2 - x^2}$ try $x = a\sin\theta$; for $\sqrt{a^2 + x^2}$ try $x = a\tan\theta$ or $a\sinh u$.

### 41.3 Improper integrals
Replace the bad endpoint by a variable and take a limit. Comparison helps: if $0 \le f \le g$ and $\int g$ converges, so does $\int f$. Key fact: $\int_1^\infty x^{-p}dx$ converges exactly when $p > 1$; $\int_0^1 x^{-p}dx$ converges exactly when $p < 1$.

### 41.4 Numerical integration
The trapezium rule has error proportional to $h^2$; **Simpson's rule** (fit parabolas through triples of points) has error proportional to $h^4$, so it is far more accurate for smooth functions.

### 41.5 Applications
Areas, volumes, arc lengths, centres of mass, work done and probabilities are all integrals: split the quantity into small pieces, write the size of one piece, and add them up with an integral.

## Worked example
> [!example] $\displaystyle\int\sin^3x\,dx$
> $\sin^3x = \sin x(1 - \cos^2x)$. With $u = \cos x$: $\int -(1 - u^2)\,du = -\cos x + \frac{\cos^3x}{3} + c$.

> [!example] Does $\displaystyle\int_1^\infty\frac{1}{x^2 + x}dx$ converge?
> $0 < \frac{1}{x^2 + x} < \frac{1}{x^2}$ and $\int_1^\infty x^{-2}dx$ converges, so yes. (Its value is $\ln2$ by partial fractions.)

## How exams test it
- Prove a bounded function is or is not Riemann integrable.
- Decide convergence of improper integrals using comparison.
- Compare trapezium and Simpson's estimates and explain the accuracy.

## Quick summary

### Theory (41.1)
- [[41 Definitions#Riemann sum|Riemann sums]]; FTC links integrals and antiderivatives.

### Techniques (41.2–41.3)
- Odd power: peel one off. [[41 Definitions#Trigonometric substitution|Trig substitution]] for square roots.
- $\int_1^\infty x^{-p}$ converges iff $p > 1$.

### Numerics and uses (41.4–41.5)
- [[41 Definitions#Simpson's rule|Simpson]] error $\propto n^{-4}$.
- Centre of mass, work, probability.

### Common mistakes
- Forgetting to convert $dx$ in trig substitutions.
- Using Simpson's rule with odd $n$.

### Links to related chapters
- [[35 Simple Notes|35 · Further calculus]]: A-level techniques.
- [[57 Simple Notes|57 · Measure and integration]]: the Lebesgue integral.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 41})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 41, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
