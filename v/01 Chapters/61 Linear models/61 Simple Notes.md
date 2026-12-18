---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 61
page: "simple"
tags: ["oc/ch61", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 61"]]})
```

> [!tabs]
> [[61 Source Notes|Source]] **Simple** [[61 Derivations|Proofs]] [[61 Flashcards|Flashcards]] [[61 Practice Questions|Questions]] [[61 Exam Paper|Paper]] [[61 Definitions|Defs]] [[61 Equations|Eqns]] [[60 Simple Notes|◀ 60]] [[62 Simple Notes|62 ▶]]

# 61 · Linear models (simple)

> [!lede]
> Short notes for chapter 61: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 61, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 61})
```

> [!oneline] In one sentence
> $\hat{\boldsymbol\beta} = (X^TX)^{-1}X^T\mathbf y$; use $t$ for single coefficients, $F$ for groups of terms, and residual plots to check the assumptions.

## Fitting (61.1–61.2)
- [[61 Definitions#Normal equations|Normal equations]]; [[61 Definitions#Hat matrix|hat matrix]] projects onto the column space.

## Inference (61.3)
- $s^2 = \frac{\text{RSS}}{n - p}$; $t$ tests; $F$ tests for nested models; [[61 Definitions#Coefficient of determination|$R^2$]].

## Checking and extending (61.4–61.5)
- Residual plots, [[61 Definitions#Leverage|leverage]], Cook's distance.
- Dummy variables, interactions, [[61 Definitions#Generalised linear model|GLMs]].

## Common mistakes
- Judging a model by $R^2$ alone.
- Interpreting a coefficient without holding the others fixed.

## Links to related chapters
- [[50 Simple Notes|50 · Inner product spaces]]: least squares as projection.
- [[59 Simple Notes|59 · Likelihood theory]]: GLMs are fitted by maximum likelihood.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 61})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 61, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
