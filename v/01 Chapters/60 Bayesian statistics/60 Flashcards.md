---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 60
page: "flashcards"
tags: ["oc/ch60", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 60"]]})
```

> [!tabs]
> [[60 Source Notes|Source]] [[60 Simple Notes|Simple]] [[60 Derivations|Proofs]] **Flashcards** [[60 Practice Questions|Questions]] [[60 Exam Paper|Paper]] [[60 Definitions|Defs]] [[60 Equations|Eqns]] [[59 Flashcards|◀ 59]] [[61 Flashcards|61 ▶]]

# 60 · Flashcards

> [!lede]
> 61 flashcards for chapter 60. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch60/definitions
Define: Prior distribution::The distribution expressing beliefs about $\theta$ before seeing the data.
Define: Posterior distribution::The distribution of $\theta$ given the data, $\propto$ likelihood × prior.
Define: Marginal likelihood::$f(x) = \int f(x\mid\theta)\pi(\theta)\,d\theta$, the normalising constant.
Define: Conjugate prior::A prior for which the posterior is in the same family.
Define: Credible interval::An interval with a stated posterior probability of containing $\theta$.
Define: MAP estimate::The posterior mode.
Define: Posterior predictive distribution::The distribution of a new observation given the data.
Define: Bayes factor::The ratio of marginal likelihoods of two models.
Define: Jeffreys prior::The prior $\pi(\theta) \propto\sqrt{I(\theta)}$, invariant under reparametrisation.

## Name the term
#flashcards/oc/ch60/terms
Which term means: The distribution expressing beliefs about $\theta$ before seeing the data.::Prior distribution
Which term means: The distribution of $\theta$ given the data, $\propto$ likelihood × prior.::Posterior distribution
Which term means: $f(x) = \int f(x\mid\theta)\pi(\theta)\,d\theta$, the normalising constant.::Marginal likelihood
Which term means: A prior for which the posterior is in the same family.::Conjugate prior
Which term means: An interval with a stated posterior probability of containing $\theta$.::Credible interval
Which term means: The posterior mode.::MAP estimate
Which term means: The distribution of a new observation given the data.::Posterior predictive distribution
Which term means: The ratio of marginal likelihoods of two models.::Bayes factor
Which term means: The prior $\pi(\theta) \propto\sqrt{I(\theta)}$, invariant under reparametrisation.::Jeffreys prior

## Equations
#flashcards/oc/ch60/equations
Write the equation for: Bayes' theorem for parameters::$\pi(\theta\mid x) = \frac{f(x\mid\theta)\pi(\theta)}{\int f(x\mid\theta')\pi(\theta')\,d\theta'}$
In $\pi(\theta\mid x) = \frac{f(x\mid\theta)\pi(\theta)}{\int f(x\mid\theta')\pi(\theta')\,d\theta'}$, what does each symbol mean?::$\pi$ is the prior.
When do you use: Bayes' theorem for parameters?::Use to update beliefs.
Write the equation for: Beta–binomial update::$\text{Beta}(a, b) + x\text{ successes in }n \to \text{Beta}(a + x,\ b + n - x)$
In $\text{Beta}(a, b) + x\text{ successes in }n \to \text{Beta}(a + x,\ b + n - x)$, what does each symbol mean?::the data are binomial.
When do you use: Beta–binomial update?::Use for proportions.
Write the equation for: Gamma–Poisson update::$\text{Gamma}(\alpha, \beta) + x_1, \ldots, x_n \to \text{Gamma}\Big(\alpha + \sum x_i,\ \beta + n\Big)$
In $\text{Gamma}(\alpha, \beta) + x_1, \ldots, x_n \to \text{Gamma}\Big(\alpha + \sum x_i,\ \beta + n\Big)$, what does each symbol mean?::the data are Poisson (rate parametrisation).
When do you use: Gamma–Poisson update?::Use for rates.
Write the equation for: Posterior odds::$\frac{P(M_1\mid x)}{P(M_0\mid x)} = B_{10}\cdot\frac{P(M_1)}{P(M_0)}$
In $\frac{P(M_1\mid x)}{P(M_0\mid x)} = B_{10}\cdot\frac{P(M_1)}{P(M_0)}$, what does each symbol mean?::$B_{10}$ is the Bayes factor.
When do you use: Posterior odds?::Use for model comparison.

## Key facts
#flashcards/oc/ch60/facts
Posterior ∝?::Likelihood × prior.
Mean of Beta($a, b$)?::$\frac{a}{a + b}$.
Beta(1, 1) is?::Uniform on $[0, 1]$.
Conjugate prior for Poisson?::Gamma.
Loss minimised by posterior mean?::Squared error.
MCMC needs the normalising constant?::No.

## Theorems
#flashcards/oc/ch60/theorems
State the theorem: Bayes' theorem for parameters::$\pi(\theta \mid \mathbf x) = \dfrac{f(\mathbf x \mid \theta)\pi(\theta)}{\int f(\mathbf x \mid \theta)\pi(\theta)\,d\theta} \propto$ likelihood × prior.
Proof idea: Bayes' theorem for parameters::The definition of conditional density applied to the joint density $f(\mathbf x \mid \theta)\pi(\theta)$, divided by the marginal of $\mathbf x$.
State the theorem: Beta–binomial conjugacy::With prior $\theta \sim \text{Beta}(a, b)$ and $x$ successes in $n$ trials, the posterior is $\text{Beta}(a + x, b + n - x)$.
Proof idea: Beta–binomial conjugacy::Multiply $\theta^{a-1}(1-\theta)^{b-1}$ by the likelihood $\theta^x(1-\theta)^{n-x}$ and recognise the kernel of a beta density.
State the theorem: Normal–normal conjugacy::With $X_i \sim N(\theta, \sigma^2)$ ($\sigma^2$ known) and prior $\theta \sim N(\mu_0, \tau^2)$, the posterior is normal with precision $\dfrac{1}{\tau^2} + \dfrac{n}{\sigma^2}$ and mean the precision-weighted average of $\mu_0$ and $\bar x$.
Proof idea: Normal–normal conjugacy::The log posterior is a quadratic in $\theta$; complete the square to read off the mean and variance.
State the theorem: Bayes estimator under squared loss::The estimator minimising posterior expected squared error is the posterior mean.
Proof idea: Bayes estimator under squared loss::$E\big((\theta - a)^2 \mid \mathbf x\big) = \operatorname{Var}(\theta \mid \mathbf x) + \big(E(\theta \mid \mathbf x) - a\big)^2$ is smallest at $a = E(\theta \mid \mathbf x)$. (Absolute loss gives the median.)
State the theorem: Gamma–Poisson conjugacy::With prior $\lambda \sim \text{Gamma}(\alpha, \beta)$ and Poisson counts $x_1, \dots, x_n$, the posterior is $\text{Gamma}(\alpha + \sum x_i, \beta + n)$.
Proof idea: Gamma–Poisson conjugacy::Multiply $\lambda^{\alpha-1}e^{-\beta\lambda}$ by $\lambda^{\sum x_i}e^{-n\lambda}$ and recognise the gamma kernel.

## Explain why
#flashcards/oc/ch60/why
Why is the posterior mean a compromise between prior mean and MLE?::In conjugate models it is a weighted average, with weight on the data growing as $n$ grows, e.g. $\frac{a + x}{a + b + n}$ blends $\frac{a}{a + b}$ and $\frac xn$.
Why doesn't Metropolis–Hastings need the marginal likelihood?::It uses only the ratio of posterior densities, in which the normalising constant cancels.

## True or false
#flashcards/oc/ch60/truefalse
True or false: A 95% credible interval contains $\theta$ with posterior probability 0.95.::True. That is its definition.
True or false: With lots of data, the prior usually matters less.::True. The likelihood dominates.
True or false: The posterior must be in the same family as the prior.::False. Only for conjugate priors.
True or false: An improper prior always gives an improper posterior.::False. Often the posterior is proper.

## Quick questions
#flashcards/oc/ch60/mcq
Prior Beta(1, 1); 3 successes in 4 trials. The posterior is::Beta(4, 2) ($a + 3$, $b + 1$.)
Prior Gamma(2, 1) for a Poisson rate; data 3, 5, 4. Posterior mean is::$\frac{14}{4} = 3.5$ (Gamma(14, 4), mean $\frac{14}{4}$.)

## Cause and effect
#flashcards/oc/ch60/cause
What does this lead to: Conjugate prior used?::Posterior in closed form by updating parameters
What does this lead to: Large sample size?::Posterior concentrates near the MLE
What does this lead to: Bayes factor greater than 1?::Data favour $M_1$
What does this lead to: No closed-form posterior?::Use MCMC

## Common mistakes
#flashcards/oc/ch60/mistakes
What is wrong with: "Posterior = likelihood × prior exactly."::It is proportional; divide by the marginal likelihood to normalise.
What is wrong with: "A credible interval and a confidence interval mean the same thing."::Credible: probability about $\theta$ given data; confidence: coverage over repeated samples.

## Sequences
#flashcards/oc/ch60/order
Put in order: Metropolis–Hastings step::Start at the current value $\theta$ → Propose $\theta'$ from $q(\cdot\mid\theta)$ → Compute the acceptance ratio → Accept $\theta'$ with that probability, otherwise stay at $\theta$ → Repeat and discard a burn-in period

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
