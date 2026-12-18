---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 45
page: "defs"
tags: ["oc/ch45", "oc/definitions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 45"]]})
```

> [!tabs]
> [[45 Source Notes|Source]] [[45 Simple Notes|Simple]] [[45 Derivations|Proofs]] [[45 Flashcards|Flashcards]] [[45 Practice Questions|Questions]] [[45 Exam Paper|Paper]] **Defs** [[45 Equations|Eqns]] [[44 Definitions|◀ 44]] [[46 Definitions|46 ▶]]

# 45 · Definitions

> [!hero] Chapter 45: Probability and random variables

> [!lede]
> Chapter 45: Probability and random variables

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Probability measure
A function $P$ on events with $P \ge 0$, $P(\Omega) = 1$ and countable additivity.

### Random variable
A function from the sample space to the real numbers.

### Cumulative distribution function
$F(x) = P(X \le x)$.

### Probability density function
A function $f \ge 0$ with $P(a \le X \le b) = \int_a^bf$.

### Expectation
The mean $E[X] = \sum xp(x)$ or $\int xf(x)\,dx$.

### Poisson distribution
$P(X = k) = \frac{e^{-\lambda}\lambda^k}{k!}$, counts of rare events at rate $\lambda$.

### Exponential distribution
The continuous distribution with density $\lambda e^{-\lambda x}$, $x \ge 0$.

### Moment generating function
$M_X(t) = E[e^{tX}]$.

### Memoryless property
$P(X > s + t \mid X > s) = P(X > t)$.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
