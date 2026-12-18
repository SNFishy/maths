---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 60
page: "simple"
tags: ["oc/ch60", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 60"]]})
```

> [!tabs]
> [[60 Source Notes|Source]] **Simple** [[60 Derivations|Proofs]] [[60 Flashcards|Flashcards]] [[60 Practice Questions|Questions]] [[60 Exam Paper|Paper]] [[60 Definitions|Defs]] [[60 Equations|Eqns]] [[59 Simple Notes|◀ 59]] [[61 Simple Notes|61 ▶]]

# 60 · Bayesian statistics (simple)

> [!lede]
> Chapter 60 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 60, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 60})
```

> [!oneline] In one sentence
> Posterior ∝ likelihood × prior; with conjugate priors just update the parameters, otherwise sample with MCMC.

## What this chapter is about
Bayesian statistics treats unknown parameters as random and updates beliefs about them using data. You start with a **prior**, combine it with the **likelihood**, and get a **posterior** that summarises what you now believe.

## The ideas in plain words
### 60.1 Bayes' theorem for parameters
$\pi(\theta \mid x) \propto f(x \mid \theta)\pi(\theta)$: posterior is proportional to likelihood × prior. The constant can usually be ignored and recovered at the end by recognising a known distribution.

### 60.2 Conjugate priors
A prior is **conjugate** if the posterior is in the same family. Beta prior + binomial data gives a Beta posterior; Gamma + Poisson gives Gamma; normal + normal (known variance) gives normal.

### 60.3 Summaries
Report the posterior mean, median or mode, and a **credible interval**: an interval containing the parameter with $95\%$ posterior probability. Unlike a confidence interval, this is a direct probability statement about $\theta$.

### 60.4 Priors and model comparison
Priors can be informative (from past studies) or vague. With lots of data, the likelihood dominates and the prior matters little. Models are compared with **Bayes factors**, the ratio of marginal likelihoods.

### 60.5 Computation
When the posterior has no closed form, use **Markov chain Monte Carlo** (e.g. Metropolis–Hastings or Gibbs sampling) to draw samples from it, then summarise the samples.

## Worked example
> [!example] Prior $p \sim \text{Beta}(2, 2)$; $7$ successes in $10$ trials
> Posterior $\propto p^7(1 - p)^3 \cdot p(1 - p) = p^8(1 - p)^4$, i.e. $\text{Beta}(9, 5)$.
> Posterior mean $= \frac{9}{14} \approx 0.643$, between the prior mean $0.5$ and the sample proportion $0.7$.

## How exams test it
- Derive a posterior using conjugacy, then its mean and a credible interval.
- Discuss the effect of the prior as the sample size grows.
- Compare two models with a Bayes factor.

## Quick summary

### Updating (60.1–60.2)
- [[60 Definitions#Posterior distribution|Posterior]] ∝ likelihood × [[60 Definitions#Prior distribution|prior]].
- [[60 Definitions#Conjugate prior|Conjugate]]: Beta–binomial, Gamma–Poisson, Normal–normal.

### Using it (60.3–60.5)
- [[60 Definitions#Credible interval|Credible interval]] is a probability statement about $\theta$.
- Bayes factors compare models; MCMC computes posteriors.

### Common mistakes
- Forgetting the normalising constant is unnecessary for proportionality.
- Interpreting a credible interval as a confidence interval or vice versa.

### Links to related chapters
- [[21 Simple Notes|21 · Probability]]: Bayes' theorem for events.
- [[62 Simple Notes|62 · Markov chains and stochastic processes]]: the theory behind MCMC.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 60})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 60, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
