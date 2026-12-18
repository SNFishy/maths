---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 61
page: "eqns"
tags: ["oc/ch61", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 61"]]})
```

> [!tabs]
> [[61 Source Notes|Source]] [[61 Simple Notes|Simple]] [[61 Derivations|Proofs]] [[61 Flashcards|Flashcards]] [[61 Practice Questions|Questions]] [[61 Exam Paper|Paper]] [[61 Definitions|Defs]] **Eqns** [[60 Equations|◀ 60]] [[62 Equations|62 ▶]]

# 61 · Equations

> [!hero] Chapter 61: Linear models

> [!lede]
> Chapter 61: Linear models

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Least squares estimator
$$ \hat{\boldsymbol\beta} = (X^TX)^{-1}X^T\mathbf y $$
where $X$ has full column rank.
Use to fit linear models.

### Distribution of the estimator
$$ \hat{\boldsymbol\beta} \sim N\big(\boldsymbol\beta,\ \sigma^2(X^TX)^{-1}\big) $$
where errors are i.i.d. $N(0, \sigma^2)$.
Use for standard errors and tests.

### $F$ test for nested models
$$ F = \frac{(\text{RSS}_0 - \text{RSS}_1)/q}{\text{RSS}_1/(n - p)} \sim F_{q,\,n-p} $$
where $q$ is the number of extra parameters.
Use to compare a smaller model with a larger one.

### Simple regression slope
$$ \hat\beta_1 = \frac{S_{xy}}{S_{xx}}, \qquad \hat\beta_0 = \bar y - \hat\beta_1\bar x $$
where $S_{xy} = \sum(x_i - \bar x)(y_i - \bar y)$.
Use for a line of best fit.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
