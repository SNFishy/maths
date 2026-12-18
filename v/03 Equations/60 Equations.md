---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 60
page: "eqns"
tags: ["oc/ch60", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 60"]]})
```

> [!tabs]
> [[60 Source Notes|Source]] [[60 Simple Notes|Simple]] [[60 Derivations|Proofs]] [[60 Flashcards|Flashcards]] [[60 Practice Questions|Questions]] [[60 Exam Paper|Paper]] [[60 Definitions|Defs]] **Eqns** [[59 Equations|◀ 59]] [[61 Equations|61 ▶]]

# 60 · Equations

> [!hero] Chapter 60: Bayesian statistics

> [!lede]
> Chapter 60: Bayesian statistics

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Bayes' theorem for parameters
$$ \pi(\theta\mid x) = \frac{f(x\mid\theta)\pi(\theta)}{\int f(x\mid\theta')\pi(\theta')\,d\theta'} $$
where $\pi$ is the prior.
Use to update beliefs.

### Beta–binomial update
$$ \text{Beta}(a, b) + x\text{ successes in }n \to \text{Beta}(a + x,\ b + n - x) $$
where the data are binomial.
Use for proportions.

### Gamma–Poisson update
$$ \text{Gamma}(\alpha, \beta) + x_1, \ldots, x_n \to \text{Gamma}\Big(\alpha + \sum x_i,\ \beta + n\Big) $$
where the data are Poisson (rate parametrisation).
Use for rates.

### Posterior odds
$$ \frac{P(M_1\mid x)}{P(M_0\mid x)} = B_{10}\cdot\frac{P(M_1)}{P(M_0)} $$
where $B_{10}$ is the Bayes factor.
Use for model comparison.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
