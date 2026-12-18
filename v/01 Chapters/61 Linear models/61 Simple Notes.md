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
> Chapter 61 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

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

## What this chapter is about
Linear models explain a response variable using one or more predictors, $\mathbf y = X\boldsymbol\beta + \boldsymbol\varepsilon$. They are the workhorse of applied statistics, and the matrix form makes the theory clean.

## The ideas in plain words
### 61.1 The model
Each observation is a linear combination of predictors plus random error: $y_i = \beta_0 + \beta_1x_{i1} + \dots + \varepsilon_i$. The standard assumptions are that errors are independent, have mean $0$, constant variance $\sigma^2$, and (for inference) are normal.

### 61.2 Least squares
Choose $\hat{\boldsymbol\beta}$ to minimise the sum of squared residuals. The solution is $\hat{\boldsymbol\beta} = (X^TX)^{-1}X^T\mathbf y$. Geometrically, the fitted values are the projection of $\mathbf y$ onto the column space of $X$.

### 61.3 Inference
$\hat{\boldsymbol\beta} \sim N(\boldsymbol\beta, \sigma^2(X^TX)^{-1})$. Estimate $\sigma^2$ by $\frac{RSS}{n - p}$. Use $t$-tests for single coefficients and $F$-tests for groups of coefficients or nested models. $R^2$ is the proportion of variation explained.

### 61.4 Diagnostics
Plot residuals against fitted values (look for curves or funnels), and use a normal Q–Q plot. **Leverage** and **Cook's distance** flag points with a large influence on the fit.

### 61.5 Extensions
Categorical predictors use dummy variables. Interactions let one predictor's effect depend on another. Generalised linear models (logistic, Poisson regression) handle non-normal responses.

## Worked example
> [!example] Simple regression through $(1, 2), (2, 4), (3, 5)$
> $\bar x = 2$, $\bar y = \frac{11}{3}$, $S_{xy} = (-1)(-\frac53) + 0 + (1)(\frac43) = 3$, $S_{xx} = 2$. Slope $\hat\beta_1 = \frac32$, intercept $\hat\beta_0 = \frac{11}{3} - 3 = \frac23$. Fitted line $y = \frac23 + \frac32x$.

## How exams test it
- Derive the least-squares estimates in matrix form.
- Interpret coefficients, $t$-tests and $R^2$ in context.
- Read diagnostic plots and say which assumption fails.

## Quick summary

### Fitting (61.1–61.2)
- [[61 Definitions#Normal equations|Normal equations]]; [[61 Definitions#Hat matrix|hat matrix]] projects onto the column space.

### Inference (61.3)
- $s^2 = \frac{\text{RSS}}{n - p}$; $t$ tests; $F$ tests for nested models; [[61 Definitions#Coefficient of determination|$R^2$]].

### Checking and extending (61.4–61.5)
- Residual plots, [[61 Definitions#Leverage|leverage]], Cook's distance.
- Dummy variables, interactions, [[61 Definitions#Generalised linear model|GLMs]].

### Common mistakes
- Judging a model by $R^2$ alone.
- Interpreting a coefficient without holding the others fixed.

### Links to related chapters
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
