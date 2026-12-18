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
> Short notes for chapter 60: the key ideas in plain words, then the common mistakes.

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

## Updating (60.1–60.2)
- [[60 Definitions#Posterior distribution|Posterior]] ∝ likelihood × [[60 Definitions#Prior distribution|prior]].
- [[60 Definitions#Conjugate prior|Conjugate]]: Beta–binomial, Gamma–Poisson, Normal–normal.

## Using it (60.3–60.5)
- [[60 Definitions#Credible interval|Credible interval]] is a probability statement about $\theta$.
- Bayes factors compare models; MCMC computes posteriors.

## Common mistakes
- Forgetting the normalising constant is unnecessary for proportionality.
- Interpreting a credible interval as a confidence interval or vice versa.

## Links to related chapters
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
