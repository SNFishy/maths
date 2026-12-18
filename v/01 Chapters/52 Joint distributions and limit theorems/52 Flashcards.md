---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 52
page: "flashcards"
tags: ["oc/ch52", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 52"]]})
```

> [!tabs]
> [[52 Source Notes|Source]] [[52 Simple Notes|Simple]] [[52 Derivations|Proofs]] **Flashcards** [[52 Practice Questions|Questions]] [[52 Exam Paper|Paper]] [[52 Definitions|Defs]] [[52 Equations|Eqns]] [[51 Flashcards|◀ 51]] [[53 Flashcards|53 ▶]]

# 52 · Flashcards

> [!lede]
> 58 flashcards for chapter 52. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch52/definitions
Define: Joint distribution::The distribution of a pair $(X, Y)$, given by a joint pmf or pdf.
Define: Marginal distribution::The distribution of one variable, found by summing or integrating out the others.
Define: Conditional distribution::The distribution of $Y$ given $X = x$, $f(x, y)/f_X(x)$.
Define: Covariance::$\mathrm{Cov}(X, Y) = E[(X - \mu_X)(Y - \mu_Y)]$.
Define: Correlation coefficient::$\rho = \frac{\mathrm{Cov}(X, Y)}{\sigma_X\sigma_Y}$.
Define: Convolution::The density of a sum of independent variables, $\int f_X(x)f_Y(z - x)\,dx$.
Define: Law of large numbers::The sample mean converges to the population mean.
Define: Central limit theorem::Standardised sample means converge in distribution to $N(0, 1)$.

## Name the term
#flashcards/oc/ch52/terms
Which term means: The distribution of a pair $(X, Y)$, given by a joint pmf or pdf.::Joint distribution
Which term means: The distribution of one variable, found by summing or integrating out the others.::Marginal distribution
Which term means: The distribution of $Y$ given $X = x$, $f(x, y)/f_X(x)$.::Conditional distribution
Which term means: $\mathrm{Cov}(X, Y) = E[(X - \mu_X)(Y - \mu_Y)]$.::Covariance
Which term means: $\rho = \frac{\mathrm{Cov}(X, Y)}{\sigma_X\sigma_Y}$.::Correlation coefficient
Which term means: The density of a sum of independent variables, $\int f_X(x)f_Y(z - x)\,dx$.::Convolution
Which term means: The sample mean converges to the population mean.::Law of large numbers
Which term means: Standardised sample means converge in distribution to $N(0, 1)$.::Central limit theorem

## Equations
#flashcards/oc/ch52/equations
Write the equation for: Covariance::$\mathrm{Cov}(X, Y) = E[XY] - E[X]E[Y]$
In $\mathrm{Cov}(X, Y) = E[XY] - E[X]E[Y]$, what does each symbol mean?::the moments exist.
When do you use: Covariance?::Use to measure linear dependence.
Write the equation for: Variance of a sum::$\mathrm{Var}(aX + bY) = a^2\mathrm{Var}X + b^2\mathrm{Var}Y + 2ab\,\mathrm{Cov}(X, Y)$
In $\mathrm{Var}(aX + bY) = a^2\mathrm{Var}X + b^2\mathrm{Var}Y + 2ab\,\mathrm{Cov}(X, Y)$, what does each symbol mean?::$a, b$ are constants.
When do you use: Variance of a sum?::Use for portfolios and combinations.
Write the equation for: Central limit theorem::$\frac{\bar X_n - \mu}{\sigma/\sqrt n} \xrightarrow{d} N(0, 1)$
In $\frac{\bar X_n - \mu}{\sigma/\sqrt n} \xrightarrow{d} N(0, 1)$, what does each symbol mean?::$X_i$ are i.i.d. with finite variance.
When do you use: Central limit theorem?::Use to approximate distributions of means and sums.

## Key facts
#flashcards/oc/ch52/facts
Independent ⇒ Cov?::0.
Range of $\rho$?::$[-1, 1]$.
$E[E[Y\mid X]]$?::$E[Y]$.
Sum of independent Poisson(2) and Poisson(3)?::Poisson(5).
CLT approximation for $\bar X$?::$N(\mu, \frac{\sigma^2}{n})$.
Variance of $X - Y$ independent?::$\mathrm{Var}X + \mathrm{Var}Y$.

## Theorems
#flashcards/oc/ch52/theorems
State the theorem: Weak law of large numbers::If $X_1, X_2, \dots$ are i.i.d. with mean $\mu$ and finite variance, then $\bar X_n \to \mu$ in probability.
Proof idea: Weak law of large numbers::$\operatorname{Var}(\bar X_n) = \sigma^2/n$, so Chebyshev gives $P(\lvert\bar X_n - \mu\rvert > \varepsilon) \le \sigma^2/(n\varepsilon^2) \to 0$.
State the theorem: Central limit theorem::If $X_i$ are i.i.d. with mean $\mu$ and variance $\sigma^2 \in (0, \infty)$, then $\dfrac{\sqrt n(\bar X_n - \mu)}{\sigma} \to N(0, 1)$ in distribution.
Proof idea: Central limit theorem::The mgf of the standardised sum is $\left(M(t/\sqrt n)\right)^n$ with $M(s) = 1 + s^2/2 + o(s^2)$ for the standardised $X$; this tends to $e^{t^2/2}$, the $N(0, 1)$ mgf.
State the theorem: Chebyshev's inequality::$P(\lvert X - \mu\rvert \ge k) \le \dfrac{\sigma^2}{k^2}$ for any $k > 0$.
Proof idea: Chebyshev's inequality::Apply Markov's inequality, $P(Y \ge a) \le E(Y)/a$ for $Y \ge 0$, to $Y = (X - \mu)^2$ and $a = k^2$.
State the theorem: Independence implies zero covariance::If $X, Y$ are independent then $\operatorname{Cov}(X, Y) = 0$ (the converse is false).
Proof idea: Independence implies zero covariance::Independence gives $E(XY) = E(X)E(Y)$ by factorising the joint density; a counterexample to the converse is $X \sim N(0, 1)$, $Y = X^2$.
State the theorem: Law of total expectation::$E(X) = E\big(E(X \mid Y)\big)$.
Proof idea: Law of total expectation::For discrete $Y$, $\sum_y E(X \mid Y = y)P(Y = y) = \sum_y\sum_x xP(X = x, Y = y) = E(X)$; the continuous case replaces sums by integrals.
State the theorem: Law of total variance::$\operatorname{Var}(X) = E\big(\operatorname{Var}(X \mid Y)\big) + \operatorname{Var}\big(E(X \mid Y)\big)$.
Proof idea: Law of total variance::Write $E(X^2) = E(E(X^2 \mid Y))$ and $E(X^2 \mid Y) = \operatorname{Var}(X \mid Y) + E(X \mid Y)^2$, then subtract $E(X)^2 = E(E(X \mid Y))^2$.

## Explain why
#flashcards/oc/ch52/why
Why can uncorrelated variables still be dependent?::Correlation only measures linear association. If $X \sim N(0, 1)$ and $Y = X^2$, $\mathrm{Cov}(X, Y) = E[X^3] = 0$, yet $Y$ is determined by $X$.
Why does the law of large numbers follow from Chebyshev?::$\mathrm{Var}(\bar X_n) = \frac{\sigma^2}{n}$, so $P(|\bar X_n - \mu| \ge \varepsilon) \le \frac{\sigma^2}{n\varepsilon^2} \to 0$.

## True or false
#flashcards/oc/ch52/truefalse
True or false: If $\rho = 0$ then $X$ and $Y$ are independent.::False. Only for jointly normal variables.
True or false: The CLT requires the population to be normal.::False. It holds for any finite-variance distribution.
True or false: $E[X + Y] = E[X] + E[Y]$ even if dependent.::True. Linearity always holds.
True or false: A sum of independent normals is normal.::True. By MGFs.

## Quick questions
#flashcards/oc/ch52/mcq
$f(x, y) = 4xy$ on $[0, 1]^2$. The marginal $f_X(x)$ is::$2x$ ($\int_0^14xy\,dy = 2x$.)
$\mathrm{Var}(X) = 4$, $\mathrm{Var}(Y) = 9$, $\rho = 0.5$. $\mathrm{Var}(X + Y) =$::$19$ ($4 + 9 + 2(0.5)(2)(3)$.)

## Cause and effect
#flashcards/oc/ch52/cause
What does this lead to: Joint density factorises?::$X$ and $Y$ are independent
What does this lead to: Large sample size?::The sample mean is approximately normal
What does this lead to: Positive covariance?::$\mathrm{Var}(X + Y) > \mathrm{Var}X + \mathrm{Var}Y$
What does this lead to: Bivariate normal with $\rho = 0$?::The variables are independent

## Common mistakes
#flashcards/oc/ch52/mistakes
What is wrong with: "$\mathrm{Var}(X - Y) = \mathrm{Var}X - \mathrm{Var}Y$."::For independent variables it is $\mathrm{Var}X + \mathrm{Var}Y$.
What is wrong with: "CLT: $\bar X_n \approx N(\mu, \sigma^2)$."::The variance is $\frac{\sigma^2}{n}$.

## Sequences
#flashcards/oc/ch52/order
Put in order: Finding a probability from a joint density::Sketch the region $A$ in the $(x, y)$ plane → Choose the order of integration → Set the limits from the sketch → Integrate the joint density over $A$ → Check the answer lies in $[0, 1]$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
