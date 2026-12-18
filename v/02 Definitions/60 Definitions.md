---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 60
page: "defs"
tags: ["oc/ch60", "oc/definitions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 60"]]})
```

> [!tabs]
> [[60 Source Notes|Source]] [[60 Simple Notes|Simple]] [[60 Derivations|Proofs]] [[60 Flashcards|Flashcards]] [[60 Practice Questions|Questions]] [[60 Exam Paper|Paper]] **Defs** [[60 Equations|Eqns]] [[59 Definitions|◀ 59]] [[61 Definitions|61 ▶]]

# 60 · Definitions

> [!hero] Chapter 60: Bayesian statistics

> [!lede]
> Chapter 60: Bayesian statistics

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Prior distribution
The distribution expressing beliefs about $\theta$ before seeing the data.

### Posterior distribution
The distribution of $\theta$ given the data, $\propto$ likelihood × prior.

### Marginal likelihood
$f(x) = \int f(x\mid\theta)\pi(\theta)\,d\theta$, the normalising constant.

### Conjugate prior
A prior for which the posterior is in the same family.

### Credible interval
An interval with a stated posterior probability of containing $\theta$.

### MAP estimate
The posterior mode.

### Posterior predictive distribution
The distribution of a new observation given the data.

### Bayes factor
The ratio of marginal likelihoods of two models.

### Jeffreys prior
The prior $\pi(\theta) \propto\sqrt{I(\theta)}$, invariant under reparametrisation.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
