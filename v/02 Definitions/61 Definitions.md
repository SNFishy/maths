---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 61
page: "defs"
tags: ["oc/ch61", "oc/definitions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 61"]]})
```

> [!tabs]
> [[61 Source Notes|Source]] [[61 Simple Notes|Simple]] [[61 Derivations|Proofs]] [[61 Flashcards|Flashcards]] [[61 Practice Questions|Questions]] [[61 Exam Paper|Paper]] **Defs** [[61 Equations|Eqns]] [[60 Definitions|◀ 60]] [[62 Definitions|62 ▶]]

# 61 · Definitions

> [!hero] Chapter 61: Linear models

> [!lede]
> Chapter 61: Linear models

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Design matrix
The $n\times p$ matrix $X$ of predictor values, with a column of 1s for the intercept.

### Normal equations
$X^TX\hat{\boldsymbol\beta} = X^T\mathbf y$.

### Hat matrix
$H = X(X^TX)^{-1}X^T$, mapping $\mathbf y$ to fitted values.

### Residual
The difference $y_i - \hat y_i$.

### Residual sum of squares
$\text{RSS} = \sum(y_i - \hat y_i)^2$.

### Coefficient of determination
$R^2 = 1 - \frac{\text{RSS}}{\text{TSS}}$, the proportion of variation explained.

### Leverage
The diagonal entry $h_{ii}$ of the hat matrix, measuring how unusual $x_i$ is.

### Gauss–Markov theorem
OLS gives the minimum-variance linear unbiased estimator.

### Generalised linear model
A model $g(E[Y]) = X\boldsymbol\beta$ with a link function and an exponential-family response.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
