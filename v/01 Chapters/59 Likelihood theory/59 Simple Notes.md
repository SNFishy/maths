---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 59
page: "simple"
tags: ["oc/ch59", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 59"]]})
```

> [!tabs]
> [[59 Source Notes|Source]] **Simple** [[59 Derivations|Proofs]] [[59 Flashcards|Flashcards]] [[59 Practice Questions|Questions]] [[59 Exam Paper|Paper]] [[59 Definitions|Defs]] [[59 Equations|Eqns]] [[58 Simple Notes|◀ 58]] [[60 Simple Notes|60 ▶]]

# 59 · Likelihood theory (simple)

> [!lede]
> Chapter 59 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 59, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 59})
```

> [!oneline] In one sentence
> Maximise the log-likelihood; its curvature (Fisher information) gives the standard error, the Cramér–Rao bound, and with Wilks' theorem the likelihood ratio test.

## What this chapter is about
The likelihood turns a statistical model and some data into a function of the unknown parameters. Maximising it gives estimators, its curvature measures how much information the data hold, and ratios of likelihoods give tests.

## The ideas in plain words
### 59.1 The likelihood
$L(\theta) = \prod f(x_i; \theta)$: how probable the observed data are for each value of $\theta$. Work with the **log-likelihood** $\ell(\theta) = \sum\log f(x_i; \theta)$, then solve $\ell'(\theta) = 0$ for the **maximum likelihood estimate** $\hat\theta$.

### 59.2 Fisher information
$I(\theta) = -E[\ell''(\theta)]$ measures how sharply peaked the likelihood is. More data or a more informative model gives larger information and more precise estimates.

### 59.3 Cramér–Rao and sufficiency
**Cramér–Rao**: any unbiased estimator has variance at least $\frac{1}{I(\theta)}$. A statistic is **sufficient** if it contains all the information about $\theta$; the factorisation theorem identifies them.

### 59.4 Asymptotics
For large samples, $\hat\theta$ is approximately $N\left(\theta, \frac{1}{I(\theta)}\right)$. This gives approximate confidence intervals $\hat\theta \pm 1.96/\sqrt{I(\hat\theta)}$.

### 59.5 Likelihood ratio tests
Compare the best likelihood under $H_0$ with the best overall: $\Lambda = 2[\ell(\hat\theta) - \ell(\theta_0)]$ is approximately $\chi^2$ with degrees of freedom equal to the number of restrictions.

## Worked example
> [!example] MLE for a Poisson mean from data $x_1, \dots, x_n$
> $\ell(\lambda) = \sum x_i\log\lambda - n\lambda + \text{const}$. $\ell'(\lambda) = \frac{\sum x_i}{\lambda} - n = 0$ gives $\hat\lambda = \bar x$.
> $I(\lambda) = \frac{n}{\lambda}$, so $\text{Var}(\hat\lambda) \approx \frac{\lambda}{n}$, which equals the Cramér–Rao bound: $\bar x$ is efficient.

## How exams test it
- Find an MLE, check it is a maximum, and find its asymptotic variance.
- Use factorisation to find a sufficient statistic.
- Carry out a likelihood ratio test.

## Quick summary

### Estimation (59.1–59.3)
- [[59 Definitions#Score function|Score]] $= 0$ gives the [[59 Definitions#Maximum likelihood estimator|MLE]].
- [[59 Definitions#Fisher information|Fisher information]] $= -E[\ell'']$; CRLB $\frac1{I_n}$.

### Asymptotics and tests (59.4–59.5)
- MLE $\approx N(\theta, I_n^{-1})$; Wald intervals.
- [[59 Definitions#Likelihood ratio test|LRT]]: $2\Delta\ell \approx \chi^2_r$.

### Common mistakes
- Maximising $L$ by differentiating the product (use logs).
- Using the wrong degrees of freedom in Wilks' theorem.

### Links to related chapters
- [[53 Simple Notes|53 · Statistical inference]]: estimators and tests.
- [[60 Simple Notes|60 · Bayesian statistics]]: the likelihood meets a prior.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 59})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 59, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
