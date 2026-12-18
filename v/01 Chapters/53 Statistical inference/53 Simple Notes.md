---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 53
page: "simple"
tags: ["oc/ch53", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 53"]]})
```

> [!tabs]
> [[53 Source Notes|Source]] **Simple** [[53 Derivations|Proofs]] [[53 Flashcards|Flashcards]] [[53 Practice Questions|Questions]] [[53 Exam Paper|Paper]] [[53 Definitions|Defs]] [[53 Equations|Eqns]] [[52 Simple Notes|◀ 52]] [[54 Simple Notes|54 ▶]]

# 53 · Statistical inference (simple)

> [!lede]
> Short notes for chapter 53: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 53, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 53})
```

> [!oneline] In one sentence
> Judge estimators by bias and variance, use $z$ when $\sigma$ is known and $t$ when it isn't, and remember that tests and confidence intervals are two views of the same thing.

## Estimation (53.1–53.3)
- [[53 Definitions#Unbiased estimator|Unbiased]]; MSE = variance + bias².
- [[53 Definitions#Confidence interval|CI]] $\bar x \pm t\frac{s}{\sqrt n}$.

## Testing (53.4–53.5)
- [[53 Definitions#Type I error|Type I]] = false alarm, [[53 Definitions#Type II error|Type II]] = miss; [[53 Definitions#Power|power]] $1 - \beta$.
- $\chi^2$ df: categories minus 1 minus estimated parameters.

## Common mistakes
- "95% probability $\mu$ is in this interval" (after observing data, it either is or isn't).
- Using $z$ with small samples and unknown $\sigma$.

## Links to related chapters
- [[59 Simple Notes|59 · Likelihood theory]]: maximum likelihood estimation.
- [[60 Simple Notes|60 · Bayesian statistics]]: a different view of inference.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 53})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 53, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
