---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 53
page: "flashcards"
tags: ["oc/ch53", "oc/flashcards"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 53"]]})
```

> [!tabs]
> [[53 Source Notes|Source]] [[53 Simple Notes|Simple]] [[53 Derivations|Proofs]] **Flashcards** [[53 Practice Questions|Questions]] [[53 Exam Paper|Paper]] [[53 Definitions|Defs]] [[53 Equations|Eqns]] [[52 Flashcards|◀ 52]] [[54 Flashcards|54 ▶]]

# 53 · Flashcards

> [!lede]
> 48 flashcards for chapter 53. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch53/definitions
Define: Estimator::A statistic used to estimate a population parameter.
Define: Unbiased estimator::An estimator with $E[\hat\theta] = \theta$.
Define: Mean squared error::$E[(\hat\theta - \theta)^2] = \mathrm{Var}(\hat\theta) + \mathrm{bias}^2$.
Define: Consistent estimator::An estimator converging in probability to the parameter as $n \to \infty$.
Define: Confidence interval::A random interval that contains the parameter with a stated probability over repeated samples.
Define: Type I error::Rejecting $H_0$ when it is true.
Define: Type II error::Failing to reject $H_0$ when it is false.
Define: Power::The probability of rejecting $H_0$ when it is false, $1 - \beta$.
Define: t-distribution::The distribution of $\frac{\bar X - \mu}{S/\sqrt n}$ for normal samples, with $n - 1$ degrees of freedom.

## Name the term
#flashcards/oc/ch53/terms
Which term means: A statistic used to estimate a population parameter.::Estimator
Which term means: An estimator with $E[\hat\theta] = \theta$.::Unbiased estimator
Which term means: $E[(\hat\theta - \theta)^2] = \mathrm{Var}(\hat\theta) + \mathrm{bias}^2$.::Mean squared error
Which term means: An estimator converging in probability to the parameter as $n \to \infty$.::Consistent estimator
Which term means: A random interval that contains the parameter with a stated probability over repeated samples.::Confidence interval
Which term means: Rejecting $H_0$ when it is true.::Type I error
Which term means: Failing to reject $H_0$ when it is false.::Type II error
Which term means: The probability of rejecting $H_0$ when it is false, $1 - \beta$.::Power
Which term means: The distribution of $\frac{\bar X - \mu}{S/\sqrt n}$ for normal samples, with $n - 1$ degrees of freedom.::t-distribution

## Equations
#flashcards/oc/ch53/equations
Write the equation for: Unbiased sample variance::$S^2 = \frac{1}{n - 1}\sum_{i=1}^n(X_i - \bar X)^2$
In $S^2 = \frac{1}{n - 1}\sum_{i=1}^n(X_i - \bar X)^2$, what does each symbol mean?::$n$ is the sample size.
When do you use: Unbiased sample variance?::Use to estimate $\sigma^2$.
Write the equation for: $t$ confidence interval::$\bar x \pm t_{n-1,\,\alpha/2}\frac{s}{\sqrt n}$
In $\bar x \pm t_{n-1,\,\alpha/2}\frac{s}{\sqrt n}$, what does each symbol mean?::the data are approximately normal.
When do you use: $t$ confidence interval?::Use for a mean with unknown variance.
Write the equation for: Chi-squared statistic::$X^2 = \sum\frac{(O - E)^2}{E}$
In $X^2 = \sum\frac{(O - E)^2}{E}$, what does each symbol mean?::$O$ and $E$ are observed and expected counts.
When do you use: Chi-squared statistic?::Use for goodness of fit and contingency tables.

## Key facts
#flashcards/oc/ch53/facts
Why divide by $n - 1$ in $S^2$?::To make it unbiased.
Type I error probability?::$\alpha$.
Power?::$1 - \beta$.
df for a $3\times4$ contingency table?::6.
95% $z$ value?::1.96.
MSE decomposition?::Variance + bias².

## Explain why
#flashcards/oc/ch53/why
Why does $S^2$ divide by $n - 1$?::Deviations are measured from $\bar X$, which is fitted to the data, so they are slightly too small; $E[\sum(X_i - \bar X)^2] = (n - 1)\sigma^2$.
Why use the $t$ distribution instead of $z$ when $\sigma$ is unknown?::Estimating $\sigma$ by $s$ adds extra variability, giving heavier tails than the normal, especially for small $n$.

## True or false
#flashcards/oc/ch53/truefalse
True or false: Decreasing $\alpha$ always increases power.::False. It usually decreases power.
True or false: A 95% CI computed from data contains $\mu$ with probability 0.95.::False. The procedure has 95% coverage; a given interval either contains $\mu$ or not.
True or false: $\bar X$ is an unbiased estimator of $\mu$.::True. $E[\bar X] = \mu$.
True or false: A biased estimator can have smaller MSE than an unbiased one.::True. If its variance is much smaller.

## Quick questions
#flashcards/oc/ch53/mcq
Increasing the sample size (other things fixed) makes a 95% CI::narrower (Width $\propto\frac{1}{\sqrt n}$.)
A goodness of fit test with 6 categories and one estimated parameter has degrees of freedom::$4$ ($6 - 1 - 1$.)

## Cause and effect
#flashcards/oc/ch53/cause
What does this lead to: Larger sample size?::Narrower confidence intervals and higher power
What does this lead to: Smaller significance level?::Fewer Type I errors but more Type II errors
What does this lead to: $\sigma$ unknown and $n$ small?::Use the $t$ distribution
What does this lead to: Many simultaneous tests?::Inflated chance of a false positive

## Common mistakes
#flashcards/oc/ch53/mistakes
What is wrong with: "Not rejecting $H_0$ proves $H_0$."::It means insufficient evidence; $H_0$ may still be false.
What is wrong with: "$\chi^2$ test with expected counts of 2."::Combine categories so each expected count is at least 5.

## Sequences
#flashcards/oc/ch53/order
Put in order: Chi-squared test of independence::State $H_0$: the variables are independent → Compute expected counts $\frac{\text{row total}\times\text{column total}}{\text{grand total}}$ → Combine cells if any expected count is below 5 → Compute $\sum\frac{(O - E)^2}{E}$ → Compare with $\chi^2$ on $(r - 1)(c - 1)$ df and conclude

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
