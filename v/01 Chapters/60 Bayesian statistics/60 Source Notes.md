---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 60
page: "source"
tags: ["oc/ch60", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 60"]]})
```

> [!tabs]
> **Source** [[60 Simple Notes|Simple]] [[60 Derivations|Proofs]] [[60 Flashcards|Flashcards]] [[60 Practice Questions|Questions]] [[60 Exam Paper|Paper]] [[60 Definitions|Defs]] [[60 Equations|Eqns]] [[59 Source Notes|◀ 59]] [[61 Source Notes|61 ▶]]

# 60 · Bayesian statistics

> [!lede]
> The full notes for chapter 60, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 60 · Source Notes
> Written for this site from Wasserman's All of Statistics, Core Statistics and Hogg's Probability and Statistical Inference, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 60, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 60})
```

## Contents
[[#60.1 Bayes' theorem for parameters|60.1]] · [[#60.2 Conjugate priors|60.2]] · [[#60.3 Summaries|60.3]] · [[#60.4 Priors and model comparison|60.4]] · [[#60.5 Computation|60.5]]

## 60.1 Bayes' theorem for parameters

> [!sec]- Read 60.1
> **Posterior ∝ likelihood × prior**: $\pi(\theta \mid x) = \frac{f(x \mid \theta)\pi(\theta)}{f(x)} \propto f(x \mid \theta)\pi(\theta)$, where $f(x) = \int f(x\mid\theta)\pi(\theta)\,d\theta$ is the **marginal likelihood**. The prior expresses belief before the data; the posterior after.


## 60.2 Conjugate priors

> [!sec]- Read 60.2
> A prior is **conjugate** if the posterior is in the same family.
> - Beta($a, b$) prior + Binomial data ($x$ successes in $n$) → Beta($a + x$, $b + n - x$).
> - Gamma($\alpha, \beta$) prior + Poisson data → Gamma($\alpha + \sum x_i$, $\beta + n$).
> - Normal($\mu_0, \tau_0^2$) prior + Normal data with known $\sigma^2$ → Normal with precision $\frac1{\tau_0^2} + \frac{n}{\sigma^2}$ and mean a precision-weighted average of $\mu_0$ and $\bar x$.
>
> > [!example] Beta–binomial
> > Prior Beta(2, 2); 7 heads in 10 tosses → Beta(9, 5). Posterior mean $\frac{9}{14} \approx 0.643$, between the prior mean 0.5 and the MLE 0.7.


## 60.3 Summaries

> [!sec]- Read 60.3
> Posterior mean (minimises squared loss), median (absolute loss), mode (**MAP**). A $95\%$ **credible interval** contains $\theta$ with posterior probability 0.95 — a direct probability statement about $\theta$, unlike a confidence interval. **Posterior predictive**: $f(\tilde x \mid x) = \int f(\tilde x\mid\theta)\pi(\theta\mid x)\,d\theta$.


## 60.4 Priors and model comparison

> [!sec]- Read 60.4
> **Non-informative** priors (flat, **Jeffreys** $\pi \propto\sqrt{I(\theta)}$); improper priors are allowed if the posterior is proper. As $n \to \infty$ the posterior concentrates near the MLE (Bernstein–von Mises). **Bayes factor** $B_{10} = \frac{f(x\mid M_1)}{f(x\mid M_0)}$: posterior odds = Bayes factor × prior odds.


## 60.5 Computation

> [!sec]- Read 60.5
> When there is no closed form, use **Markov chain Monte Carlo**: the **Metropolis–Hastings** algorithm proposes $\theta'$ and accepts with probability $\min\left(1, \frac{\pi(\theta'\mid x)q(\theta\mid\theta')}{\pi(\theta\mid x)q(\theta'\mid\theta)}\right)$; **Gibbs sampling** draws each parameter from its full conditional. Only the unnormalised posterior is needed.

## Key Terms

[[60 Definitions#Prior distribution|prior distribution]], [[60 Definitions#Posterior distribution|posterior distribution]], [[60 Definitions#Marginal likelihood|marginal likelihood]], [[60 Definitions#Conjugate prior|conjugate prior]], [[60 Definitions#Credible interval|credible interval]], [[60 Definitions#MAP estimate|map estimate]], [[60 Definitions#Posterior predictive distribution|posterior predictive distribution]], [[60 Definitions#Bayes factor|bayes factor]], [[60 Definitions#Jeffreys prior|jeffreys prior]]

## Summary

Treat parameters as random: combine a prior with the likelihood to get a posterior, use conjugate families, credible intervals, predictive distributions, Bayes factors and MCMC.

---
Worked problems are in [[60 Practice Questions]] and the chapter paper is [[60 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 60})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 60, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
