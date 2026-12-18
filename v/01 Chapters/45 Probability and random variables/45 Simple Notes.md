---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 45
page: "simple"
tags: ["oc/ch45", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 45"]]})
```

> [!tabs]
> [[45 Source Notes|Source]] **Simple** [[45 Derivations|Proofs]] [[45 Flashcards|Flashcards]] [[45 Practice Questions|Questions]] [[45 Exam Paper|Paper]] [[45 Definitions|Defs]] [[45 Equations|Eqns]] [[44 Simple Notes|◀ 44]] [[46 Simple Notes|46 ▶]]

# 45 · Probability and random variables (simple)

> [!lede]
> Chapter 45 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 45, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 45})
```

> [!oneline] In one sentence
> Random variables are functions with distributions; compute $E$ and Var by sums or integrals, know the standard families, and use MGFs for sums.

## What this chapter is about
University probability starts from three axioms and builds everything else. Random variables, expectation and variance, the standard distributions and generating functions give a toolkit for modelling uncertainty.

## The ideas in plain words
### 45.1 Axioms
Probability is a function $P$ on events with $P(A) \ge 0$, $P(\Omega) = 1$, and $P$ of a disjoint union equal to the sum. Everything else (complements, inclusion–exclusion, conditional probability, Bayes) follows.

### 45.2 Random variables
A random variable assigns a number to each outcome. **Discrete**: described by a probability mass function. **Continuous**: by a density $f$ with $P(a < X < b) = \int_a^b f$. Both have a cumulative distribution function $F(x) = P(X \le x)$.

### 45.3 Expectation and variance
$E[X] = \sum xP(X = x)$ or $\int xf(x)\,dx$. $\text{Var}(X) = E[X^2] - (E[X])^2$. Expectation is linear; $\text{Var}(aX + b) = a^2\text{Var}(X)$.

### 45.4 Standard distributions
Bernoulli, binomial, geometric, Poisson (counts of rare events, mean = variance = $\lambda$), uniform, exponential (waiting times, memoryless) and normal. Know each one's mean, variance and the situation it models.

### 45.5 Moment generating functions and transformations
$M_X(t) = E[e^{tX}]$: differentiating at $t = 0$ gives the moments, and the MGF of a sum of independent variables is the product of MGFs. For $Y = g(X)$, find the CDF of $Y$ first, then differentiate.

### 45.6 Inequalities
**Markov**: $P(X \ge a) \le \frac{E[X]}{a}$ for $X \ge 0$. **Chebyshev**: $P(|X - \mu| \ge k\sigma) \le \frac{1}{k^2}$. They give guaranteed bounds with very little information.

## Worked example
> [!example] $X$ has density $f(x) = 2x$ on $[0, 1]$. Find $E[X]$ and $\text{Var}(X)$.
> $E[X] = \int_0^1 2x^2\,dx = \frac23$; $E[X^2] = \int_0^1 2x^3\,dx = \frac12$; $\text{Var}(X) = \frac12 - \frac49 = \frac1{18}$.

> [!example] Calls arrive as a Poisson process at $3$ per hour. Probability of no calls in an hour?
> $P(X = 0) = e^{-3} = 0.0498$.

## How exams test it
- Find a constant so a function is a valid density, then the CDF, mean and median.
- Derive a mean and variance from an MGF.
- Distribution of a transformed variable.

## Quick summary

### Foundations (45.1–45.2)
- Three axioms; [[45 Definitions#Cumulative distribution function|CDF]], pmf, [[45 Definitions#Probability density function|pdf]].

### Moments (45.3, 45.5)
- $\mathrm{Var} = E[X^2] - E[X]^2$; [[45 Definitions#Moment generating function|MGF]] derivatives give moments.

### Families (45.4, 45.6)
- [[45 Definitions#Poisson distribution|Poisson]] mean = variance; exponential is memoryless.
- Markov and Chebyshev bounds.

### Common mistakes
- Treating $f(x)$ as a probability (it can exceed 1).
- $\mathrm{Var}(aX) = a\mathrm{Var}(X)$.

### Links to related chapters
- [[52 Simple Notes|52 · Joint distributions and limit theorems]]: several variables.
- [[22 Simple Notes|22 · The binomial distribution and hypothesis testing]]: A-level discrete models.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 45})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 45, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
