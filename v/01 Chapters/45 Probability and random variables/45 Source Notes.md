---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 45
page: "source"
tags: ["oc/ch45", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 45"]]})
```

> [!tabs]
> **Source** [[45 Simple Notes|Simple]] [[45 Derivations|Proofs]] [[45 Flashcards|Flashcards]] [[45 Practice Questions|Questions]] [[45 Exam Paper|Paper]] [[45 Definitions|Defs]] [[45 Equations|Eqns]] [[44 Source Notes|◀ 44]] [[46 Source Notes|46 ▶]]

# 45 · Probability and random variables

> [!lede]
> The full notes for chapter 45, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 45 · Source Notes
> Written for this site from Wasserman's All of Statistics, Hogg's Probability and Statistical Inference and Core Statistics, with worked examples and exam links.
>
> **Read alongside:** Hogg, McKean and Craig, chapters 1 and 2 (probability, random variables, expectation, mgfs, transformations); Wasserman, *All of Statistics*, chapters 1–4; Wood, *Core Statistics*, chapter 1.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 45, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 45})
```

## Contents
[[#45.1 Axioms|45.1]] · [[#45.2 Random variables|45.2]] · [[#45.3 Expectation and variance|45.3]] · [[#45.4 Standard distributions|45.4]] · [[#45.5 Moment generating functions and transformations|45.5]] · [[#45.6 Inequalities|45.6]]

## 45.1 Axioms

> [!sec]- Read 45.1
> A probability $P$ on a sample space $\Omega$ satisfies $P(A) \ge 0$, $P(\Omega) = 1$, and **countable additivity**: for disjoint $A_1, A_2, \ldots$, $P(\bigcup A_i) = \sum P(A_i)$. Consequences: $P(\emptyset) = 0$, inclusion–exclusion, and the **law of total probability** $P(B) = \sum P(B \mid A_i)P(A_i)$ for a partition.
>
> From Kolmogorov's three axioms ($P(A) \ge 0$, $P(\Omega) = 1$, countable additivity) everything else follows: $P(\emptyset) = 0$, $P(A^c) = 1 - P(A)$, monotonicity, inclusion–exclusion, and **continuity**: if $A_n \uparrow A$ then $P(A_n) \to P(A)$.
>
> > [!example] Inclusion–exclusion: the derangement problem
> > $n$ letters go into $n$ envelopes at random. With $A_i$ = "letter $i$ correct", $P(\bigcup A_i) = \sum_{k=1}^n(-1)^{k+1}\binom nk\frac{(n - k)!}{n!} = \sum_{k=1}^n\frac{(-1)^{k+1}}{k!}$. So $P(\text{no letter correct}) \to e^{-1} \approx 0.368$, almost independent of $n$.


## 45.2 Random variables

> [!sec]- Read 45.2
> A **random variable** is a function $X: \Omega \to \mathbb R$. Its **CDF** $F(x) = P(X \le x)$ is non-decreasing, right-continuous, from 0 to 1. Discrete: **pmf** $p(x) = P(X = x)$. Continuous: **pdf** $f$ with $F(x) = \int_{-\infty}^xf$ and $f = F'$.
>
> A random variable is a function $X: \Omega \to \mathbb R$; its **cdf** $F(x) = P(X \le x)$ is non-decreasing, right-continuous, with limits $0$ and $1$. For a continuous variable $f = F'$ and $P(a < X \le b) = F(b) - F(a)$.
>
> > [!example] Median and quantiles
> > $f(x) = 2e^{-2x}$, $x > 0$. $F(x) = 1 - e^{-2x}$. Median: $F(m) = \frac12$, $m = \frac{\ln2}2$. Upper quartile: $1 - e^{-2q} = \frac34$, $q = \ln 2$.


## 45.3 Expectation and variance

> [!sec]- Read 45.3
> $E[X] = \sum xp(x)$ or $\int xf(x)\,dx$; $E[g(X)] = \sum g(x)p(x)$ (**LOTUS**). $\mathrm{Var}(X) = E[X^2] - (E[X])^2$. $E[aX + b] = aE[X] + b$, $\mathrm{Var}(aX + b) = a^2\mathrm{Var}(X)$.
>
> $E$ is linear (always): $E(aX + bY) = aE(X) + bE(Y)$, even when $X$ and $Y$ are dependent. Variance is not: $\operatorname{Var}(aX + b) = a^2\operatorname{Var}(X)$ and $\operatorname{Var}(X + Y) = \operatorname{Var}X + \operatorname{Var}Y + 2\operatorname{Cov}(X, Y)$.
>
> > [!example] Expected number of fixed points of a random permutation
> > Write $X = \sum I_i$ with $I_i = 1$ if $i$ is fixed. $E(I_i) = \frac1n$, so $E(X) = 1$ for every $n$. Indicator variables plus linearity crack many counting problems.
>
> > [!example] Tail-sum formula
> > For $X \ge 0$ integer-valued, $E(X) = \sum_{k\ge1}P(X \ge k)$. For a geometric number of trials with success probability $p$, $P(X \ge k) = (1 - p)^{k-1}$, giving $E(X) = \frac1p$.


## 45.4 Standard distributions

> [!sec]- Read 45.4
> Discrete: Bernoulli($p$), Binomial($n, p$), Geometric($p$) with mean $\frac1p$, Poisson($\lambda$) with $P(X = k) = \frac{e^{-\lambda}\lambda^k}{k!}$ and mean = variance = $\lambda$. Continuous: Uniform($a, b$) mean $\frac{a + b}{2}$, variance $\frac{(b - a)^2}{12}$; Exponential($\lambda$) with $f = \lambda e^{-\lambda x}$, mean $\frac1\lambda$ and the **memoryless** property; Normal($\mu, \sigma^2$); Gamma and Beta.
>
> > [!example] Poisson
> > Calls arrive at 3 per hour: $P(X = 0) = e^{-3} \approx 0.0498$.
>
> Where each distribution comes from: **Bernoulli** (one trial), **binomial** (count of successes in $n$), **geometric** (trials until the first success), **Poisson** (counts of rare events; the limit of $B(n, \frac\lambda n)$), **exponential** (waiting time between Poisson events; memoryless: $P(X > s + t \mid X > s) = P(X > t)$), **gamma** (sum of exponentials), **normal** (sums of many small effects, by the CLT).
>
> > [!example] Poisson approximation
> > A page has $1000$ characters, each mistyped with probability $0.002$. Number of typos $\approx\text{Po}(2)$: $P(\text{none}) = e^{-2} = 0.135$, $P(\ge 3) = 1 - e^{-2}(1 + 2 + 2) = 0.323$.


## 45.5 Moment generating functions and transformations

> [!sec]- Read 45.5
> $M_X(t) = E[e^{tX}]$; $M^{(k)}(0) = E[X^k]$; MGFs determine distributions and $M_{X+Y} = M_XM_Y$ for independent $X, Y$. For $Y = g(X)$ with $g$ monotone: $f_Y(y) = f_X(g^{-1}(y))\left|\frac{d}{dy}g^{-1}(y)\right|$.
>
> The mgf $M_X(t) = E(e^{tX})$ generates moments ($M^{(k)}(0) = E(X^k)$), determines the distribution, and turns sums of independent variables into products: $M_{X+Y} = M_XM_Y$.
>
> > [!example] Sum of independent Poissons
> > $M_{\text{Po}(\lambda)}(t) = e^{\lambda(e^t - 1)}$. So $\text{Po}(\lambda) + \text{Po}(\mu)$ has mgf $e^{(\lambda + \mu)(e^t - 1)}$: it is $\text{Po}(\lambda + \mu)$.
>
> **Transformations**: if $Y = g(X)$ with $g$ monotone, $f_Y(y) = f_X(g^{-1}(y))\left|\frac{d}{dy}g^{-1}(y)\right|$. Safer in general: find the cdf of $Y$ first, then differentiate.
>
> > [!example] $X \sim N(0, 1)$, $Y = X^2$
> > $F_Y(y) = P(-\sqrt y \le X \le \sqrt y) = 2\Phi(\sqrt y) - 1$, so $f_Y(y) = \frac{1}{\sqrt{2\pi y}}e^{-y/2}$, $y > 0$: the $\chi^2_1$ distribution.


## 45.6 Inequalities

> [!sec]- Read 45.6
> **Markov**: $P(X \ge a) \le \frac{E[X]}{a}$ for $X \ge 0$. **Chebyshev**: $P(|X - \mu| \ge k\sigma) \le \frac1{k^2}$.
>
> **Markov**: $P(X \ge a) \le \frac{E X}{a}$ for $X \ge 0$. **Chebyshev**: $P(|X - \mu| \ge k\sigma) \le \frac1{k^2}$. **Jensen**: $E\,g(X) \ge g(E X)$ for convex $g$ (so $E(X^2) \ge (EX)^2$). These need almost no assumptions, so the bounds are often loose: Chebyshev says at most 25% of any distribution lies 2 SD from the mean, while for a normal it is 4.6%.

## Key Terms

[[45 Definitions#Probability measure|probability measure]], [[45 Definitions#Random variable|random variable]], [[45 Definitions#Cumulative distribution function|cumulative distribution function]], [[45 Definitions#Probability density function|probability density function]], [[45 Definitions#Expectation|expectation]], [[45 Definitions#Poisson distribution|poisson distribution]], [[45 Definitions#Exponential distribution|exponential distribution]], [[45 Definitions#Moment generating function|moment generating function]], [[45 Definitions#Memoryless property|memoryless property]]

## Summary

Build probability from axioms, then work with discrete and continuous random variables, their expectation, variance and standard distributions.

---
Worked problems are in [[45 Practice Questions]] and the chapter paper is [[45 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 45})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 45, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
