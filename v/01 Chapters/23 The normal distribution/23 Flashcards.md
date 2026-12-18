---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 23
page: "flashcards"
tags: ["oc/ch23", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> [[23 Source Notes|Source]] [[23 Simple Notes|Simple]] [[23 Derivations|Proofs]] **Flashcards** [[23 Practice Questions|Questions]] [[23 Exam Paper|Paper]] [[23 Definitions|Defs]] [[23 Equations|Eqns]] [[22 Flashcards|◀ 22]] [[24 Flashcards|24 ▶]]

# 23 · Flashcards

> [!lede]
> 42 flashcards for chapter 23. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch23/definitions
Define: Normal distribution::The continuous symmetric bell-shaped distribution $N(\mu, \sigma^2)$.
Define: Standard normal distribution::$Z \sim N(0, 1)$, with cumulative distribution function $\Phi$.
Define: Standardising::Converting $X$ to $Z = \frac{X - \mu}{\sigma}$.
Define: Continuity correction::Adjusting by $\frac12$ when approximating a discrete distribution by a continuous one.
Define: Sampling distribution of the mean::The distribution of $\bar X$, which is $N(\mu, \frac{\sigma^2}{n})$ for normal data.
Define: Point of inflection of the normal curve::The points $x = \mu \pm \sigma$ where the curve changes concavity.

## Name the term
#flashcards/oc/ch23/terms
Which term means: The continuous symmetric bell-shaped distribution $N(\mu, \sigma^2)$.::Normal distribution
Which term means: $Z \sim N(0, 1)$, with cumulative distribution function $\Phi$.::Standard normal distribution
Which term means: Converting $X$ to $Z = \frac{X - \mu}{\sigma}$.::Standardising
Which term means: Adjusting by $\frac12$ when approximating a discrete distribution by a continuous one.::Continuity correction
Which term means: The distribution of $\bar X$, which is $N(\mu, \frac{\sigma^2}{n})$ for normal data.::Sampling distribution of the mean
Which term means: The points $x = \mu \pm \sigma$ where the curve changes concavity.::Point of inflection of the normal curve

## Equations
#flashcards/oc/ch23/equations
Write the equation for: Standardising::$Z = \frac{X - \mu}{\sigma}$
In $Z = \frac{X - \mu}{\sigma}$, what does each symbol mean?::$X \sim N(\mu, \sigma^2)$.
When do you use: Standardising?::Use to convert to the standard normal.
Write the equation for: Normal approximation to the binomial::$B(n, p) \approx N\big(np, np(1 - p)\big)$
In $B(n, p) \approx N\big(np, np(1 - p)\big)$, what does each symbol mean?::$n$ is large and $p$ is not extreme.
When do you use: Normal approximation to the binomial?::Use with a continuity correction.
Write the equation for: Test statistic for a mean::$z = \frac{\bar x - \mu_0}{\sigma/\sqrt n}$
In $z = \frac{\bar x - \mu_0}{\sigma/\sqrt n}$, what does each symbol mean?::$\sigma$ is known.
When do you use: Test statistic for a mean?::Use to test a population mean.

## Key facts
#flashcards/oc/ch23/facts
$P(Z < 0)$?::0.5.
$\Phi(-1.2)$ in terms of $\Phi(1.2)$?::$1 - \Phi(1.2)$.
Two-tailed 5% critical $z$?::$\pm1.96$.
$\bar X$ variance for $n = 25$, $\sigma = 10$?::4.
$P(X \le 7)$ binomial, corrected?::$P(Y < 7.5)$.
Normal points of inflection?::$\mu \pm \sigma$.

## Explain why
#flashcards/oc/ch23/why
Why do we use a continuity correction?::A discrete value like 7 corresponds to the interval $6.5$ to $7.5$ on the continuous scale, so the boundaries must move by $\frac12$.
Why does the sample mean have a smaller variance than one observation?::Averaging cancels out some random variation; the variance is divided by $n$.

## True or false
#flashcards/oc/ch23/truefalse
True or false: $P(X = 3) = 0$ for a normal variable.::True. Continuous: single points have zero probability.
True or false: The normal distribution is symmetric about its mean.::True. So mean = median = mode.
True or false: The standard normal has variance $\sigma^2$.::False. It has variance 1.
True or false: Heights of adults might be modelled as normal.::True. Symmetric and clustered.

## Quick questions
#flashcards/oc/ch23/mcq
$X \sim N(20, 9)$. $P(X < 23) =$::$0.8413$ ($z = \frac{3}{3} = 1$.)
For $X \sim B(100, 0.4)$, the approximating normal is::$N(40, 24)$ ($np = 40$, $npq = 24$.)

## Cause and effect
#flashcards/oc/ch23/cause
What does this lead to: Approximating a binomial by a normal?::A continuity correction is needed
What does this lead to: Larger sample size?::Smaller standard error of the mean
What does this lead to: $z$ beyond $\pm1.96$ in a two-tailed 5% test?::Reject $H_0$
What does this lead to: Data strongly skewed?::A normal model is unsuitable

## Common mistakes
#flashcards/oc/ch23/mistakes
What is wrong with: "$X \sim N(10, 4)$: $Z = \frac{X - 10}{4}$."::Divide by $\sigma = 2$, not the variance.
What is wrong with: "$\bar X \sim N(\mu, \frac{\sigma}{n})$."::The variance is $\frac{\sigma^2}{n}$.

## Sequences
#flashcards/oc/ch23/order
Put in order: Testing a normal mean::State $H_0: \mu = \mu_0$ and $H_1$ → Write $\bar X \sim N(\mu_0, \frac{\sigma^2}{n})$ → Calculate $z = \frac{\bar x - \mu_0}{\sigma/\sqrt n}$ → Compare with the critical value → Conclude in context

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
