---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 59
page: "flashcards"
tags: ["oc/ch59", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 59"]]})
```

> [!tabs]
> [[59 Source Notes|Source]] [[59 Simple Notes|Simple]] [[59 Derivations|Proofs]] **Flashcards** [[59 Practice Questions|Questions]] [[59 Exam Paper|Paper]] [[59 Definitions|Defs]] [[59 Equations|Eqns]] [[58 Flashcards|◀ 58]] [[60 Flashcards|60 ▶]]

# 59 · Flashcards

> [!lede]
> 63 flashcards for chapter 59. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch59/definitions
Define: Likelihood::$L(\theta) = \prod f(x_i; \theta)$, the probability of the data as a function of the parameter.
Define: Log-likelihood::$\ell(\theta) = \log L(\theta)$.
Define: Maximum likelihood estimator::The parameter value maximising the likelihood.
Define: Score function::$U(\theta) = \frac{\partial\ell}{\partial\theta}$.
Define: Fisher information::$I(\theta) = \mathrm{Var}(U) = -E[\ell''(\theta)]$.
Define: Cramér–Rao lower bound::$\mathrm{Var}(\tilde\theta) \ge 1/I_n(\theta)$ for unbiased $\tilde\theta$.
Define: Sufficient statistic::A statistic containing all the information in the data about $\theta$.
Define: Likelihood ratio test::A test based on $2[\ell(\hat\theta) - \ell(\hat\theta_0)]$.
Define: Wilks' theorem::The likelihood ratio statistic is approximately $\chi^2_r$ under $H_0$.

## Name the term
#flashcards/oc/ch59/terms
Which term means: $L(\theta) = \prod f(x_i; \theta)$, the probability of the data as a function of the parameter.::Likelihood
Which term means: $\ell(\theta) = \log L(\theta)$.::Log-likelihood
Which term means: The parameter value maximising the likelihood.::Maximum likelihood estimator
Which term means: $U(\theta) = \frac{\partial\ell}{\partial\theta}$.::Score function
Which term means: $I(\theta) = \mathrm{Var}(U) = -E[\ell''(\theta)]$.::Fisher information
Which term means: $\mathrm{Var}(\tilde\theta) \ge 1/I_n(\theta)$ for unbiased $\tilde\theta$.::Cramér–Rao lower bound
Which term means: A statistic containing all the information in the data about $\theta$.::Sufficient statistic
Which term means: A test based on $2[\ell(\hat\theta) - \ell(\hat\theta_0)]$.::Likelihood ratio test
Which term means: The likelihood ratio statistic is approximately $\chi^2_r$ under $H_0$.::Wilks' theorem

## Equations
#flashcards/oc/ch59/equations
Write the equation for: Score and information::$U(\theta) = \ell'(\theta), \qquad I(\theta) = -E\big[\ell''(\theta)\big]$
In $U(\theta) = \ell'(\theta), \qquad I(\theta) = -E\big[\ell''(\theta)\big]$, what does each symbol mean?::$\ell$ is the log-likelihood.
When do you use: Score and information?::Use to find MLEs and their variances.
Write the equation for: Cramér–Rao bound::$\mathrm{Var}(\tilde\theta) \ge \frac{1}{nI_1(\theta)}$
In $\mathrm{Var}(\tilde\theta) \ge \frac{1}{nI_1(\theta)}$, what does each symbol mean?::$\tilde\theta$ is unbiased.
When do you use: Cramér–Rao bound?::Use to judge efficiency.
Write the equation for: Asymptotic normality of the MLE::$\hat\theta \approx N\left(\theta, \frac{1}{I_n(\theta)}\right)$
In $\hat\theta \approx N\left(\theta, \frac{1}{I_n(\theta)}\right)$, what does each symbol mean?::$n$ is large and regularity holds.
When do you use: Asymptotic normality of the MLE?::Use for Wald intervals and tests.
Write the equation for: Wilks' theorem::$2\big[\ell(\hat\theta) - \ell(\hat\theta_0)\big] \xrightarrow{d} \chi^2_r$
In $2\big[\ell(\hat\theta) - \ell(\hat\theta_0)\big] \xrightarrow{d} \chi^2_r$, what does each symbol mean?::$r$ is the number of constraints under $H_0$.
When do you use: Wilks' theorem?::Use for likelihood ratio tests.

## Key facts
#flashcards/oc/ch59/facts
MLE of $p$ for Bernoulli?::$\bar x$.
MLE of $\lambda$ for Poisson?::$\bar x$.
Fisher information for Poisson($\lambda$), one obs?::$\frac1\lambda$.
$E[U(\theta)]$?::0.
MLE of $\sigma^2$ for normal?::$\frac1n\sum(x_i - \bar x)^2$.
LRT df?::Number of restrictions.

## Theorems
#flashcards/oc/ch59/theorems
State the theorem: Invariance of the MLE::If $\hat\theta$ is the MLE of $\theta$, then $g(\hat\theta)$ is the MLE of $g(\theta)$.
Proof idea: Invariance of the MLE::For one-to-one $g$, reparametrising the likelihood does not move its maximum; in general define the induced likelihood of $\eta = g(\theta)$ as the maximum over $\{\theta : g(\theta) = \eta\}$.
State the theorem: Asymptotic normality of the MLE::Under regularity conditions, $\sqrt n(\hat\theta - \theta) \to N\big(0, I(\theta)^{-1}\big)$, where $I$ is the Fisher information of one observation.
Proof idea: Asymptotic normality of the MLE::Taylor expand the score about $\theta$: $0 = U(\hat\theta) \approx U(\theta) + (\hat\theta - \theta)U'(\theta)$. The CLT makes $U(\theta)/\sqrt n$ normal with variance $I$, and $-U'/n \to I$ by the law of large numbers.
State the theorem: Cramér–Rao lower bound::For an unbiased estimator $T$ of $\theta$ under regularity conditions, $\operatorname{Var}(T) \ge \dfrac{1}{nI(\theta)}$.
Proof idea: Cramér–Rao lower bound::Differentiate $E(T) = \theta$ to get $\operatorname{Cov}(T, U) = 1$, then use the Cauchy–Schwarz inequality with $\operatorname{Var}(U) = nI(\theta)$.
State the theorem: Score has mean zero::$E\left(\dfrac{\partial}{\partial\theta}\log f(X; \theta)\right) = 0$ and its variance is $I(\theta)$.
Proof idea: Score has mean zero::$E(U) = \int \dfrac{\partial_\theta f}{f}f\,dx = \partial_\theta\int f\,dx = \partial_\theta 1 = 0$; differentiating again gives $\operatorname{Var}(U) = -E(\partial_\theta^2\log f)$.
State the theorem: Wilks' theorem::Under $H_0$ with $r$ restricted parameters, $2\log\Lambda = 2\big(\ell(\hat\theta) - \ell(\hat\theta_0)\big) \to \chi^2_r$.
Proof idea: Wilks' theorem::A second-order Taylor expansion of the log-likelihood about the MLE makes $2\log\Lambda$ a quadratic form in asymptotically normal estimators, which is $\chi^2$ with $r$ degrees of freedom.
State the theorem: Factorisation theorem::$T(\mathbf X)$ is sufficient for $\theta$ if and only if $f(\mathbf x; \theta) = g(T(\mathbf x), \theta)\,h(\mathbf x)$.
Proof idea: Factorisation theorem::(⇐) The conditional distribution of $\mathbf X$ given $T = t$ is $h(\mathbf x)/\sum_{T(\mathbf y)=t}h(\mathbf y)$, free of $\theta$. (⇒) Take $g = P(T = t)$ and $h = P(\mathbf X = \mathbf x \mid T = t)$.

## Explain why
#flashcards/oc/ch59/why
Why do we maximise the log-likelihood instead of the likelihood?::Log is increasing, so the maximiser is the same, and it turns a product of densities into a sum that is easy to differentiate.
Why does Fisher information give the standard error?::High information means the log-likelihood is sharply curved, so the data pin down $\theta$ tightly; asymptotically $\mathrm{Var}(\hat\theta) = 1/I_n$.

## True or false
#flashcards/oc/ch59/truefalse
True or false: The MLE is always unbiased.::False. E.g. the normal variance MLE divides by $n$.
True or false: The MLE of $g(\theta)$ is $g(\hat\theta)$.::True. Invariance.
True or false: An estimator attaining the Cramér–Rao bound is efficient.::True. It has the smallest possible variance among unbiased estimators.
True or false: The score has mean $I(\theta)$.::False. Its mean is 0 and variance $I(\theta)$.

## Quick questions
#flashcards/oc/ch59/mcq
For $X_i \sim$ Poisson($\lambda$), $n = 20$, $\bar x = 4$, the Wald standard error of $\hat\lambda$ is::$\sqrt{0.2} \approx 0.447$ ($I_n = \frac{n}{\lambda}$, so SE $= \sqrt{\lambda/n} = \sqrt{4/20}$.)
The likelihood ratio statistic for testing one parameter equal to a value is compared with::$\chi^2_1$ (One restriction.)

## Cause and effect
#flashcards/oc/ch59/cause
What does this lead to: More data?::Fisher information grows like $n$
What does this lead to: Sharply curved log-likelihood?::Small standard error
What does this lead to: $L$ factorises as $g(T, \theta)h(x)$?::$T$ is sufficient
What does this lead to: Nested models compared by twice the log-likelihood gain?::$\chi^2$ test by Wilks' theorem

## Common mistakes
#flashcards/oc/ch59/mistakes
What is wrong with: "For Uniform$(0, \theta)$, solve $\ell'(\theta) = 0$."::$L = \theta^{-n}$ for $\theta \ge \max x_i$ is decreasing; the MLE is $\max x_i$.
What is wrong with: "Fisher information is $E[\ell'']$."::It is $-E[\ell'']$.

## Sequences
#flashcards/oc/ch59/order
Put in order: Finding an MLE and its standard error::Write the likelihood as a product → Take logs to get $\ell(\theta)$ → Differentiate and solve $U(\theta) = 0$ → Check it is a maximum ($\ell'' < 0$) → Use $1/\sqrt{-\ell''(\hat\theta)}$ as the standard error

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
