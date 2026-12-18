---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 57
page: "simple"
tags: ["oc/ch57", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 57"]]})
```

> [!tabs]
> [[57 Source Notes|Source]] **Simple** [[57 Derivations|Proofs]] [[57 Flashcards|Flashcards]] [[57 Practice Questions|Questions]] [[57 Exam Paper|Paper]] [[57 Definitions|Defs]] [[57 Equations|Eqns]] [[56 Simple Notes|◀ 56]] [[58 Simple Notes|58 ▶]]

# 57 · Measure and integration (simple)

> [!lede]
> Chapter 57 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 57, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 57})
```

> [!oneline] In one sentence
> Measure size first, then integrate by slicing the range not the domain; the payoff is that limits and integrals swap under monotone or dominated convergence.

## What this chapter is about
Measure theory gives a rigorous way to say how "big" a set is, and builds the **Lebesgue integral** on top. This integral handles limits much better than the Riemann integral, and it is the foundation of modern probability.

## The ideas in plain words
### 57.1 σ-algebras and measures
A σ-algebra is a collection of sets you are allowed to measure: it contains the whole space and is closed under complements and countable unions. A **measure** gives each such set a size $\ge 0$, adding up over countable disjoint unions. Lebesgue measure gives an interval its length.

### 57.2 Null sets
A set of measure zero is **null**. Every countable set, such as $\mathbb Q$, is null. A property holds **almost everywhere** if it fails only on a null set; the Lebesgue integral ignores what happens there.

### 57.3 Measurable functions and the integral
A function is measurable if the preimage of every interval is measurable. Integrate simple (step-like) functions first, then non-negative functions as the supremum of simple ones below them, then general functions as $f^+ - f^-$.

### 57.4 Convergence theorems
**Monotone convergence**: if $0 \le f_n \uparrow f$ then $\int f_n \to \int f$. **Dominated convergence**: if $f_n \to f$ and $|f_n| \le g$ with $\int g < \infty$, then $\int f_n \to \int f$. These say when you may swap a limit and an integral.

### 57.5 $L^p$ spaces and product measures
$L^p$ is the space of functions with $\int|f|^p < \infty$; it is complete. **Fubini–Tonelli** says when a double integral can be done in either order.

## Worked example
> [!example] Integrate the indicator of $\mathbb Q$ on $[0, 1]$
> $\mathbb Q \cap [0, 1]$ is countable, so null, and the Lebesgue integral is $0$. The Riemann integral does not exist (every upper sum is $1$, every lower sum $0$).

> [!example] $\displaystyle\lim_{n\to\infty}\int_0^1\frac{n x}{1 + n^2x^2}dx$
> $f_n \to 0$ pointwise, but there is no integrable dominating function. Direct calculation: $\int_0^1 f_n = \frac{\ln(1 + n^2)}{2n} \to 0$ anyway. Always check whether a theorem applies before swapping.

## How exams test it
- Show a collection is a σ-algebra, or compute a measure.
- Apply monotone or dominated convergence, naming and checking the conditions.
- Construct counter-examples where limits and integrals cannot be swapped.

## Quick summary

### Measure (57.1–57.2)
- [[57 Definitions#Sigma-algebra|σ-algebra]] and countable additivity.
- [[57 Definitions#Null set|Null sets]]: countable sets, the Cantor set.

### Integral (57.3–57.4)
- Simple functions, then sup.
- [[57 Definitions#Monotone convergence theorem|MCT]] and [[57 Definitions#Dominated convergence theorem|DCT]] swap limit and integral.

### Spaces (57.5)
- $L^p$ norms, Hölder, Minkowski, completeness, Fubini–Tonelli.

### Common mistakes
- Swapping limit and integral without a dominating function.
- Thinking uncountable means positive measure.

### Links to related chapters
- [[41 Simple Notes|41 · Integration techniques and applications]]: the Riemann integral.
- [[45 Simple Notes|45 · Probability and random variables]]: probability as a measure.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 57})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 57, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
