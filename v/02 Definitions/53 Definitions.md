---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 53
page: "defs"
tags: ["oc/ch53", "oc/definitions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 53"]]})
```

> [!tabs]
> [[53 Source Notes|Source]] [[53 Simple Notes|Simple]] [[53 Derivations|Proofs]] [[53 Flashcards|Flashcards]] [[53 Practice Questions|Questions]] [[53 Exam Paper|Paper]] **Defs** [[53 Equations|Eqns]] [[52 Definitions|◀ 52]] [[54 Definitions|54 ▶]]

# 53 · Definitions

> [!hero] Chapter 53: Statistical inference

> [!lede]
> Chapter 53: Statistical inference

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Estimator
A statistic used to estimate a population parameter.

### Unbiased estimator
An estimator with $E[\hat\theta] = \theta$.

### Mean squared error
$E[(\hat\theta - \theta)^2] = \mathrm{Var}(\hat\theta) + \mathrm{bias}^2$.

### Consistent estimator
An estimator converging in probability to the parameter as $n \to \infty$.

### Confidence interval
A random interval that contains the parameter with a stated probability over repeated samples.

### Type I error
Rejecting $H_0$ when it is true.

### Type II error
Failing to reject $H_0$ when it is false.

### Power
The probability of rejecting $H_0$ when it is false, $1 - \beta$.

### t-distribution
The distribution of $\frac{\bar X - \mu}{S/\sqrt n}$ for normal samples, with $n - 1$ degrees of freedom.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
