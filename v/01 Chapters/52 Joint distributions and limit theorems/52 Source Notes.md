---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 52
page: "source"
tags: ["oc/ch52", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 52"]]})
```

> [!tabs]
> **Source** [[52 Simple Notes|Simple]] [[52 Derivations|Proofs]] [[52 Flashcards|Flashcards]] [[52 Practice Questions|Questions]] [[52 Exam Paper|Paper]] [[52 Definitions|Defs]] [[52 Equations|Eqns]] [[51 Source Notes|◀ 51]] [[53 Source Notes|53 ▶]]

# 52 · Joint distributions and limit theorems

> [!lede]
> The full notes for chapter 52, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 52 · Source Notes
> Written for this site from Wasserman's All of Statistics, Hogg's Probability and Statistical Inference and Core Statistics, with worked examples and exam links.
>
> **Read alongside:** Hogg, McKean and Craig, chapter 2 (multivariate distributions) and chapter 5 (consistency and limiting distributions); Wasserman, *All of Statistics*, chapters 2.5–2.10 and 5; Wood, *Core Statistics*, sections 1.4–1.6.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 52, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 52})
```

## Contents
[[#52.1 Joint distributions|52.1]] · [[#52.2 Covariance and correlation|52.2]] · [[#52.3 Conditional expectation|52.3]] · [[#52.4 Sums and transformations|52.4]] · [[#52.5 Limit theorems|52.5]]

## 52.1 Joint distributions

> [!sec]- Read 52.1
> For discrete $X, Y$, the joint pmf $p(x, y)$; for continuous, a joint pdf $f(x, y)$ with $P((X, Y) \in A) = \iint_Af$. **Marginals**: $f_X(x) = \int f(x, y)\,dy$. **Conditional**: $f_{Y\mid X}(y\mid x) = \frac{f(x, y)}{f_X(x)}$. $X$, $Y$ are **independent** iff $f(x, y) = f_X(x)f_Y(y)$.
>
> Joint pdf $f(x, y)$; marginals by integrating out the other variable; independence iff $f(x, y) = f_X(x)f_Y(y)$ **and** the support is a product set (a triangular support means dependent, whatever the formula looks like).
>
> > [!example] $f(x, y) = 2$ on $0 < x < y < 1$
> > $f_X(x) = \int_x^12\,dy = 2(1 - x)$, $f_Y(y) = 2y$. Their product is not $2$, and the support is a triangle: dependent. $P(X + Y < 1) = \int_0^{1/2}\int_x^{1-x}2\,dy\,dx = \frac12$.


## 52.2 Covariance and correlation

> [!sec]- Read 52.2
> $\mathrm{Cov}(X, Y) = E[XY] - E[X]E[Y]$; $\rho = \frac{\mathrm{Cov}}{\sigma_X\sigma_Y} \in [-1, 1]$. $\mathrm{Var}(X + Y) = \mathrm{Var}X + \mathrm{Var}Y + 2\mathrm{Cov}(X, Y)$. Independent ⇒ uncorrelated, but not conversely.
>
> $\operatorname{Cov}(X, Y) = E(XY) - E(X)E(Y)$; $\rho = \frac{\operatorname{Cov}}{\sigma_X\sigma_Y} \in [-1, 1]$ (by Cauchy–Schwarz). Independent ⇒ uncorrelated, but not conversely: $X \sim N(0, 1)$ and $Y = X^2$ have $\operatorname{Cov} = E(X^3) = 0$ yet are completely dependent.
>
> > [!example] Continue 52.1
> > $E(X) = \frac13$, $E(Y) = \frac23$, $E(XY) = \int_0^1\int_0^y2xy\,dx\,dy = \frac14$. $\operatorname{Cov} = \frac14 - \frac29 = \frac1{36}$; $\operatorname{Var}X = \operatorname{Var}Y = \frac1{18}$, so $\rho = \frac12$.


## 52.3 Conditional expectation

> [!sec]- Read 52.3
> $E[Y \mid X]$ is a function of $X$. **Tower property**: $E[E[Y\mid X]] = E[Y]$. **Law of total variance**: $\mathrm{Var}(Y) = E[\mathrm{Var}(Y\mid X)] + \mathrm{Var}(E[Y\mid X])$.
>
> $E(Y \mid X)$ is a random variable (a function of $X$). **Tower law**: $E[E(Y \mid X)] = E(Y)$. **Law of total variance**: $\operatorname{Var}Y = E[\operatorname{Var}(Y \mid X)] + \operatorname{Var}[E(Y \mid X)]$.
>
> > [!example] Random sums
> > $N \sim \text{Po}(\lambda)$ customers each spend $X_i$ (iid, mean $\mu$, variance $\sigma^2$). Total $S = \sum_{i=1}^NX_i$: $E(S) = E[N\mu] = \lambda\mu$, $\operatorname{Var}(S) = E[N\sigma^2] + \operatorname{Var}(N\mu) = \lambda(\sigma^2 + \mu^2)$.


## 52.4 Sums and transformations

> [!sec]- Read 52.4
> For independent $X, Y$ the density of $X + Y$ is the **convolution** $f_{X+Y}(z) = \int f_X(x)f_Y(z - x)\,dx$, or use MGFs: sums of independent normals are normal; sums of Poissons are Poisson. For a transformation $(U, V) = g(X, Y)$, multiply by $|J|$ of the inverse map. The **bivariate normal** has elliptical contours; for it, uncorrelated ⇔ independent.
>
> For independent $X$, $Y$ the density of $X + Y$ is the **convolution** $f_{X+Y}(z) = \int f_X(x)f_Y(z - x)\,dx$; mgfs multiply. For a two-variable change $(U, V) = g(X, Y)$, $f_{U,V} = f_{X,Y}\,|J|$ with $J$ the Jacobian of the inverse map.
>
> > [!example] Sum of two independent $\text{Exp}(\lambda)$
> > $\int_0^z\lambda e^{-\lambda x}\lambda e^{-\lambda(z - x)}dx = \lambda^2ze^{-\lambda z}$: a Gamma$(2, \lambda)$ distribution.


## 52.5 Limit theorems

> [!sec]- Read 52.5
> **Weak law of large numbers**: $\bar X_n \to \mu$ in probability (proof by Chebyshev). **Central limit theorem**: for i.i.d. $X_i$ with mean $\mu$, variance $\sigma^2$, $\frac{\bar X_n - \mu}{\sigma/\sqrt n} \to N(0, 1)$ in distribution. So $\bar X_n \approx N(\mu, \frac{\sigma^2}{n})$ for large $n$ whatever the population shape.
>
> > [!example] 100 dice
> > Sum $S$: mean 350, variance $100\cdot\frac{35}{12} = 291.7$. $P(S > 370) \approx P(Z > \frac{370.5 - 350}{17.08}) = P(Z > 1.20) \approx 0.115$.
>
> **Weak law of large numbers**: $\bar X_n \to \mu$ in probability (Chebyshev gives a one-line proof when the variance is finite). **Central limit theorem**: $\frac{\bar X_n - \mu}{\sigma/\sqrt n} \to N(0, 1)$ in distribution, whatever the shape of the original distribution (finite variance needed).
>
> > [!example] Rounding errors
> > $100$ numbers are each rounded to the nearest integer; the errors are iid uniform on $(-\frac12, \frac12)$ with variance $\frac1{12}$. The total error is approximately $N(0, \frac{100}{12})$, so $P(|\text{total}| > 5) \approx 2(1 - \Phi(1.732)) = 0.083$.

## Key Terms

[[52 Definitions#Joint distribution|joint distribution]], [[52 Definitions#Marginal distribution|marginal distribution]], [[52 Definitions#Conditional distribution|conditional distribution]], [[52 Definitions#Covariance|covariance]], [[52 Definitions#Correlation coefficient|correlation coefficient]], [[52 Definitions#Convolution|convolution]], [[52 Definitions#Law of large numbers|law of large numbers]], [[52 Definitions#Central limit theorem|central limit theorem]]

## Summary

Handle several random variables with joint, marginal and conditional distributions, covariance and correlation; then the law of large numbers and central limit theorem.

---
Worked problems are in [[52 Practice Questions]] and the chapter paper is [[52 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 52})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 52, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
