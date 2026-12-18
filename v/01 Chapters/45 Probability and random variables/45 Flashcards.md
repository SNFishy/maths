---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 45
page: "flashcards"
tags: ["oc/ch45", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 45"]]})
```

> [!tabs]
> [[45 Source Notes|Source]] [[45 Simple Notes|Simple]] [[45 Derivations|Proofs]] **Flashcards** [[45 Practice Questions|Questions]] [[45 Exam Paper|Paper]] [[45 Definitions|Defs]] [[45 Equations|Eqns]] [[44 Flashcards|◀ 44]] [[46 Flashcards|46 ▶]]

# 45 · Flashcards

> [!lede]
> 51 flashcards for chapter 45. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch45/definitions
Define: Probability measure::A function $P$ on events with $P \ge 0$, $P(\Omega) = 1$ and countable additivity.
Define: Random variable::A function from the sample space to the real numbers.
Define: Cumulative distribution function::$F(x) = P(X \le x)$.
Define: Probability density function::A function $f \ge 0$ with $P(a \le X \le b) = \int_a^bf$.
Define: Expectation::The mean $E[X] = \sum xp(x)$ or $\int xf(x)\,dx$.
Define: Poisson distribution::$P(X = k) = \frac{e^{-\lambda}\lambda^k}{k!}$, counts of rare events at rate $\lambda$.
Define: Exponential distribution::The continuous distribution with density $\lambda e^{-\lambda x}$, $x \ge 0$.
Define: Moment generating function::$M_X(t) = E[e^{tX}]$.
Define: Memoryless property::$P(X > s + t \mid X > s) = P(X > t)$.

## Name the term
#flashcards/oc/ch45/terms
Which term means: A function $P$ on events with $P \ge 0$, $P(\Omega) = 1$ and countable additivity.::Probability measure
Which term means: A function from the sample space to the real numbers.::Random variable
Which term means: $F(x) = P(X \le x)$.::Cumulative distribution function
Which term means: A function $f \ge 0$ with $P(a \le X \le b) = \int_a^bf$.::Probability density function
Which term means: The mean $E[X] = \sum xp(x)$ or $\int xf(x)\,dx$.::Expectation
Which term means: $P(X = k) = \frac{e^{-\lambda}\lambda^k}{k!}$, counts of rare events at rate $\lambda$.::Poisson distribution
Which term means: The continuous distribution with density $\lambda e^{-\lambda x}$, $x \ge 0$.::Exponential distribution
Which term means: $M_X(t) = E[e^{tX}]$.::Moment generating function
Which term means: $P(X > s + t \mid X > s) = P(X > t)$.::Memoryless property

## Equations
#flashcards/oc/ch45/equations
Write the equation for: Variance::$\mathrm{Var}(X) = E[X^2] - \big(E[X]\big)^2$
In $\mathrm{Var}(X) = E[X^2] - \big(E[X]\big)^2$, what does each symbol mean?::the moments exist.
When do you use: Variance?::Use to compute variances.
Write the equation for: Poisson pmf::$P(X = k) = \frac{e^{-\lambda}\lambda^k}{k!}$
In $P(X = k) = \frac{e^{-\lambda}\lambda^k}{k!}$, what does each symbol mean?::$k = 0, 1, 2, \ldots$.
When do you use: Poisson pmf?::Use for counts of rare events.
Write the equation for: Change of variables::$f_Y(y) = f_X\big(g^{-1}(y)\big)\left|\frac{d}{dy}g^{-1}(y)\right|$
In $f_Y(y) = f_X\big(g^{-1}(y)\big)\left|\frac{d}{dy}g^{-1}(y)\right|$, what does each symbol mean?::$Y = g(X)$ with $g$ monotone.
When do you use: Change of variables?::Use to find the density of a transformed variable.
Write the equation for: Chebyshev's inequality::$P(|X - \mu| \ge k\sigma) \le \frac{1}{k^2}$
In $P(|X - \mu| \ge k\sigma) \le \frac{1}{k^2}$, what does each symbol mean?::$k > 0$.
When do you use: Chebyshev's inequality?::Use to bound tail probabilities without knowing the distribution.

## Key facts
#flashcards/oc/ch45/facts
Mean of Poisson($\lambda$)?::$\lambda$.
Variance of Uniform($0, 1$)?::$\frac1{12}$.
Mean of Exponential($\lambda$)?::$\frac1\lambda$.
MGF of $N(0, 1)$?::$e^{t^2/2}$.
Chebyshev bound for $k = 2$?::$\frac14$.
$\mathrm{Var}(3X + 1)$?::$9\mathrm{Var}(X)$.

## Explain why
#flashcards/oc/ch45/why
Why can a pdf take values above 1?::Probabilities are areas under the pdf, not its heights; a tall narrow spike can still have area at most 1.
Why is the exponential distribution memoryless?::$P(X > s + t) = e^{-\lambda(s + t)} = e^{-\lambda s}e^{-\lambda t}$, so dividing by $P(X > s)$ leaves $e^{-\lambda t} = P(X > t)$.

## True or false
#flashcards/oc/ch45/truefalse
True or false: For a continuous $X$, $P(X = 3) = 0$.::True. Single points have zero area.
True or false: $E[XY] = E[X]E[Y]$ for all $X$, $Y$.::False. Needs uncorrelated (e.g. independent) variables.
True or false: A CDF is non-decreasing.::True. Probabilities accumulate.
True or false: The geometric distribution is memoryless.::True. The discrete analogue of the exponential.

## Quick questions
#flashcards/oc/ch45/mcq
$X$ has pdf $f(x) = 2x$ on $[0, 1]$. $E[X] =$::$\frac23$ ($\int_0^12x^2dx$.)
$X \sim$ Poisson(2). $P(X = 2) =$::$2e^{-2}$ ($\frac{e^{-2}2^2}{2!}$.)

## Cause and effect
#flashcards/oc/ch45/cause
What does this lead to: Events occur independently at a constant rate?::Counts are Poisson and gaps exponential
What does this lead to: $X \ge 0$ with known mean?::Markov's inequality bounds its tail
What does this lead to: $X$, $Y$ independent?::$M_{X+Y} = M_XM_Y$
What does this lead to: Monotone transformation $Y = g(X)$?::Density includes the Jacobian factor

## Common mistakes
#flashcards/oc/ch45/mistakes
What is wrong with: "$\mathrm{Var}(X - Y) = \mathrm{Var}X - \mathrm{Var}Y$ for independent $X$, $Y$."::Variances add: $\mathrm{Var}X + \mathrm{Var}Y$.
What is wrong with: "$E[1/X] = 1/E[X]$."::Not in general (Jensen's inequality).

## Sequences
#flashcards/oc/ch45/order
Put in order: Finding the pdf of $Y = g(X)$ by the CDF method::Write $F_Y(y) = P(g(X) \le y)$ → Rearrange to an event about $X$ → Express in terms of $F_X$ → Differentiate with respect to $y$ → State the range of $y$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
