---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 59
page: "defs"
tags: ["oc/ch59", "oc/definitions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 59"]]})
```

> [!tabs]
> [[59 Source Notes|Source]] [[59 Simple Notes|Simple]] [[59 Derivations|Proofs]] [[59 Flashcards|Flashcards]] [[59 Practice Questions|Questions]] [[59 Exam Paper|Paper]] **Defs** [[59 Equations|Eqns]] [[58 Definitions|◀ 58]] [[60 Definitions|60 ▶]]

# 59 · Definitions

> [!hero] Chapter 59: Likelihood theory

> [!lede]
> Chapter 59: Likelihood theory

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Likelihood
$L(\theta) = \prod f(x_i; \theta)$, the probability of the data as a function of the parameter.

### Log-likelihood
$\ell(\theta) = \log L(\theta)$.

### Maximum likelihood estimator
The parameter value maximising the likelihood.

### Score function
$U(\theta) = \frac{\partial\ell}{\partial\theta}$.

### Fisher information
$I(\theta) = \mathrm{Var}(U) = -E[\ell''(\theta)]$.

### Cramér–Rao lower bound
$\mathrm{Var}(\tilde\theta) \ge 1/I_n(\theta)$ for unbiased $\tilde\theta$.

### Sufficient statistic
A statistic containing all the information in the data about $\theta$.

### Likelihood ratio test
A test based on $2[\ell(\hat\theta) - \ell(\hat\theta_0)]$.

### Wilks' theorem
The likelihood ratio statistic is approximately $\chi^2_r$ under $H_0$.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
