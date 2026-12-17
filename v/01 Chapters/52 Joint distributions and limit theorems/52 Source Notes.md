---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 52
page: "source"
tags: ["oc/ch52", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 52"]]})
```

> [!tabs]
> **Source** [[52 Simple Notes|Simple]] [[52 Derivations|Proofs]] [[52 Flashcards|Flashcards]] [[52 Practice Questions|Questions]] [[52 Exam Paper|Paper]] [[52 Definitions|Defs]] [[52 Equations|Eqns]] [[51 Source Notes|◀ 51]] [[53 Source Notes|53 ▶]]

# 52 · Joint distributions and limit theorems

> [!lede]
> The full notes for chapter 52, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 52 · Source Notes
> Written for this site from Wasserman's All of Statistics, Hogg's Probability and Statistical Inference and Core Statistics, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 52, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 52})
```

## Contents
[[#52.1 Joint distributions|52.1]] · [[#52.2 Covariance and correlation|52.2]] · [[#52.3 Conditional expectation|52.3]] · [[#52.4 Sums and transformations|52.4]] · [[#52.5 Limit theorems|52.5]]

## 52.1 Joint distributions

> [!sec]- Read 52.1
> For discrete $X, Y$, the joint pmf $p(x, y)$; for continuous, a joint pdf $f(x, y)$ with $P((X, Y) \in A) = \iint_Af$. **Marginals**: $f_X(x) = \int f(x, y)\,dy$. **Conditional**: $f_{Y\mid X}(y\mid x) = \frac{f(x, y)}{f_X(x)}$. $X$, $Y$ are **independent** iff $f(x, y) = f_X(x)f_Y(y)$.


## 52.2 Covariance and correlation

> [!sec]- Read 52.2
> $\mathrm{Cov}(X, Y) = E[XY] - E[X]E[Y]$; $\rho = \frac{\mathrm{Cov}}{\sigma_X\sigma_Y} \in [-1, 1]$. $\mathrm{Var}(X + Y) = \mathrm{Var}X + \mathrm{Var}Y + 2\mathrm{Cov}(X, Y)$. Independent ⇒ uncorrelated, but not conversely.


## 52.3 Conditional expectation

> [!sec]- Read 52.3
> $E[Y \mid X]$ is a function of $X$. **Tower property**: $E[E[Y\mid X]] = E[Y]$. **Law of total variance**: $\mathrm{Var}(Y) = E[\mathrm{Var}(Y\mid X)] + \mathrm{Var}(E[Y\mid X])$.


## 52.4 Sums and transformations

> [!sec]- Read 52.4
> For independent $X, Y$ the density of $X + Y$ is the **convolution** $f_{X+Y}(z) = \int f_X(x)f_Y(z - x)\,dx$, or use MGFs: sums of independent normals are normal; sums of Poissons are Poisson. For a transformation $(U, V) = g(X, Y)$, multiply by $|J|$ of the inverse map. The **bivariate normal** has elliptical contours; for it, uncorrelated ⇔ independent.


## 52.5 Limit theorems

> [!sec]- Read 52.5
> **Weak law of large numbers**: $\bar X_n \to \mu$ in probability (proof by Chebyshev). **Central limit theorem**: for i.i.d. $X_i$ with mean $\mu$, variance $\sigma^2$, $\frac{\bar X_n - \mu}{\sigma/\sqrt n} \to N(0, 1)$ in distribution. So $\bar X_n \approx N(\mu, \frac{\sigma^2}{n})$ for large $n$ whatever the population shape.
>
> > [!example] 100 dice
> > Sum $S$: mean 350, variance $100\cdot\frac{35}{12} = 291.7$. $P(S > 370) \approx P(Z > \frac{370.5 - 350}{17.08}) = P(Z > 1.20) \approx 0.115$.

## Key Terms

[[52 Definitions#Joint distribution|joint distribution]], [[52 Definitions#Marginal distribution|marginal distribution]], [[52 Definitions#Conditional distribution|conditional distribution]], [[52 Definitions#Covariance|covariance]], [[52 Definitions#Correlation coefficient|correlation coefficient]], [[52 Definitions#Convolution|convolution]], [[52 Definitions#Law of large numbers|law of large numbers]], [[52 Definitions#Central limit theorem|central limit theorem]]

## Summary

Handle several random variables with joint, marginal and conditional distributions, covariance and correlation; then the law of large numbers and central limit theorem.

---
Worked problems are in [[52 Practice Questions]] and the chapter paper is [[52 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 52})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 52, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
