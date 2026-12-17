---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 45
page: "source"
tags: ["oc/ch45", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 45"]]})
```

> [!tabs]
> **Source** [[45 Simple Notes|Simple]] [[45 Derivations|Proofs]] [[45 Flashcards|Flashcards]] [[45 Practice Questions|Questions]] [[45 Exam Paper|Paper]] [[45 Definitions|Defs]] [[45 Equations|Eqns]] [[44 Source Notes|◀ 44]] [[46 Source Notes|46 ▶]]

# 45 · Probability and random variables

> [!lede]
> The full notes for chapter 45, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 45 · Source Notes
> Written for this site from Wasserman's All of Statistics, Hogg's Probability and Statistical Inference and Core Statistics, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 45, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 45})
```

## Contents
[[#45.1 Axioms|45.1]] · [[#45.2 Random variables|45.2]] · [[#45.3 Expectation and variance|45.3]] · [[#45.4 Standard distributions|45.4]] · [[#45.5 Moment generating functions and transformations|45.5]] · [[#45.6 Inequalities|45.6]]

## 45.1 Axioms

> [!sec]- Read 45.1
> A probability $P$ on a sample space $\Omega$ satisfies $P(A) \ge 0$, $P(\Omega) = 1$, and **countable additivity**: for disjoint $A_1, A_2, \ldots$, $P(\bigcup A_i) = \sum P(A_i)$. Consequences: $P(\emptyset) = 0$, inclusion–exclusion, and the **law of total probability** $P(B) = \sum P(B \mid A_i)P(A_i)$ for a partition.


## 45.2 Random variables

> [!sec]- Read 45.2
> A **random variable** is a function $X: \Omega \to \mathbb R$. Its **CDF** $F(x) = P(X \le x)$ is non-decreasing, right-continuous, from 0 to 1. Discrete: **pmf** $p(x) = P(X = x)$. Continuous: **pdf** $f$ with $F(x) = \int_{-\infty}^xf$ and $f = F'$.


## 45.3 Expectation and variance

> [!sec]- Read 45.3
> $E[X] = \sum xp(x)$ or $\int xf(x)\,dx$; $E[g(X)] = \sum g(x)p(x)$ (**LOTUS**). $\mathrm{Var}(X) = E[X^2] - (E[X])^2$. $E[aX + b] = aE[X] + b$, $\mathrm{Var}(aX + b) = a^2\mathrm{Var}(X)$.


## 45.4 Standard distributions

> [!sec]- Read 45.4
> Discrete: Bernoulli($p$), Binomial($n, p$), Geometric($p$) with mean $\frac1p$, Poisson($\lambda$) with $P(X = k) = \frac{e^{-\lambda}\lambda^k}{k!}$ and mean = variance = $\lambda$. Continuous: Uniform($a, b$) mean $\frac{a + b}{2}$, variance $\frac{(b - a)^2}{12}$; Exponential($\lambda$) with $f = \lambda e^{-\lambda x}$, mean $\frac1\lambda$ and the **memoryless** property; Normal($\mu, \sigma^2$); Gamma and Beta.
>
> > [!example] Poisson
> > Calls arrive at 3 per hour: $P(X = 0) = e^{-3} \approx 0.0498$.


## 45.5 Moment generating functions and transformations

> [!sec]- Read 45.5
> $M_X(t) = E[e^{tX}]$; $M^{(k)}(0) = E[X^k]$; MGFs determine distributions and $M_{X+Y} = M_XM_Y$ for independent $X, Y$. For $Y = g(X)$ with $g$ monotone: $f_Y(y) = f_X(g^{-1}(y))\left|\frac{d}{dy}g^{-1}(y)\right|$.


## 45.6 Inequalities

> [!sec]- Read 45.6
> **Markov**: $P(X \ge a) \le \frac{E[X]}{a}$ for $X \ge 0$. **Chebyshev**: $P(|X - \mu| \ge k\sigma) \le \frac1{k^2}$.

## Key Terms

[[45 Definitions#Probability measure|probability measure]], [[45 Definitions#Random variable|random variable]], [[45 Definitions#Cumulative distribution function|cumulative distribution function]], [[45 Definitions#Probability density function|probability density function]], [[45 Definitions#Expectation|expectation]], [[45 Definitions#Poisson distribution|poisson distribution]], [[45 Definitions#Exponential distribution|exponential distribution]], [[45 Definitions#Moment generating function|moment generating function]], [[45 Definitions#Memoryless property|memoryless property]]

## Summary

Build probability from axioms, then work with discrete and continuous random variables, their expectation, variance and standard distributions.

---
Worked problems are in [[45 Practice Questions]] and the chapter paper is [[45 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 45})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 45, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
