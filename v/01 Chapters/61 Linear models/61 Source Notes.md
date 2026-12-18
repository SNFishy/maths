---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 61
page: "source"
tags: ["oc/ch61", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 61"]]})
```

> [!tabs]
> **Source** [[61 Simple Notes|Simple]] [[61 Derivations|Proofs]] [[61 Flashcards|Flashcards]] [[61 Practice Questions|Questions]] [[61 Exam Paper|Paper]] [[61 Definitions|Defs]] [[61 Equations|Eqns]] [[60 Source Notes|◀ 60]] [[62 Source Notes|62 ▶]]

# 61 · Linear models

> [!lede]
> The full notes for chapter 61, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 61 · Source Notes
> Written for this site from Core Statistics, Wasserman's All of Statistics and Hogg's Probability and Statistical Inference, with worked examples and exam links.
>
> **Read alongside:** Wood, *Core Statistics*, chapter 7 (linear models); Hogg, McKean and Craig, chapter 9 (inferences about normal linear models); Wasserman, *All of Statistics*, chapter 13 (linear and logistic regression).

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 61, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 61})
```

## Contents
[[#61.1 The model|61.1]] · [[#61.2 Least squares|61.2]] · [[#61.3 Inference|61.3]] · [[#61.4 Diagnostics|61.4]] · [[#61.5 Extensions|61.5]]

## 61.1 The model

> [!sec]- Read 61.1
> $\mathbf y = X\boldsymbol\beta + \boldsymbol\varepsilon$ with $X$ an $n\times p$ **design matrix** of full rank and $\boldsymbol\varepsilon \sim N(\mathbf 0, \sigma^2I)$. Simple linear regression is $y_i = \beta_0 + \beta_1x_i + \varepsilon_i$, with $\hat\beta_1 = \frac{S_{xy}}{S_{xx}}$ and $\hat\beta_0 = \bar y - \hat\beta_1\bar x$.
>
> $\mathbf y = X\boldsymbol\beta + \boldsymbol\varepsilon$, $\boldsymbol\varepsilon \sim N(\mathbf 0, \sigma^2I)$. "Linear" means linear in the parameters: $y = \beta_0 + \beta_1x + \beta_2x^2$ is a linear model; so is a model with a factor (group indicators as columns of $X$).


## 61.2 Least squares

> [!sec]- Read 61.2
> Minimising $\|\mathbf y - X\boldsymbol\beta\|^2$ gives the **normal equations** $X^TX\hat{\boldsymbol\beta} = X^T\mathbf y$, so $\hat{\boldsymbol\beta} = (X^TX)^{-1}X^T\mathbf y$. Fitted values $\hat{\mathbf y} = H\mathbf y$ with **hat matrix** $H = X(X^TX)^{-1}X^T$ (an orthogonal projection). **Residuals** $\mathbf e = (I - H)\mathbf y$ are orthogonal to the columns of $X$. Under normal errors this is also the MLE. **Gauss–Markov**: OLS is the best linear unbiased estimator.
>
> Least squares minimises $\|\mathbf y - X\boldsymbol\beta\|^2$; the normal equations give $\hat{\boldsymbol\beta} = (X^TX)^{-1}X^T\mathbf y$. Geometrically $\hat{\mathbf y} = H\mathbf y$ is the orthogonal projection of $\mathbf y$ onto the column space of $X$, with **hat matrix** $H = X(X^TX)^{-1}X^T$; the residuals are orthogonal to every column of $X$, so they sum to zero when there is an intercept.
>
> > [!example] Simple regression from summaries
> > $n = 10$, $\sum x = 50$, $\sum y = 120$, $S_{xx} = 82.5$, $S_{xy} = 165$. $\hat\beta_1 = \frac{165}{82.5} = 2$, $\hat\beta_0 = 12 - 2(5) = 2$. Fitted line $y = 2 + 2x$.


## 61.3 Inference

> [!sec]- Read 61.3
> $\hat{\boldsymbol\beta} \sim N(\boldsymbol\beta, \sigma^2(X^TX)^{-1})$; $s^2 = \frac{\text{RSS}}{n - p}$ is unbiased for $\sigma^2$. Each coefficient has $t = \frac{\hat\beta_j}{\text{se}(\hat\beta_j)} \sim t_{n-p}$ under $\beta_j = 0$. Nested models are compared by $F = \frac{(\text{RSS}_0 - \text{RSS}_1)/q}{\text{RSS}_1/(n - p)}$. $R^2 = 1 - \frac{\text{RSS}}{\text{TSS}}$ (adjusted $R^2$ penalises extra terms).
>
> > [!example] Simple regression output
> > $\hat\beta_1 = 2.4$, se $= 0.8$, $n = 22$: $t = 3.0$ on 20 df, $p \approx 0.007$. Strong evidence of a linear relationship.
>
> $\hat{\boldsymbol\beta} \sim N(\boldsymbol\beta, \sigma^2(X^TX)^{-1})$; estimate $\sigma^2$ by $s^2 = \frac{\text{RSS}}{n - p}$. Each coefficient has a $t$-test with $n - p$ degrees of freedom; nested models are compared with the $F$-test $F = \frac{(\text{RSS}_0 - \text{RSS}_1)/q}{\text{RSS}_1/(n - p)}$. $R^2 = 1 - \frac{\text{RSS}}{\text{TSS}}$ never falls when you add variables, so use adjusted $R^2$ or AIC to compare models.
>
> > [!example] Is the slope significant?
> > In the example above with $\text{RSS} = 40$: $s^2 = \frac{40}{8} = 5$, $\text{se}(\hat\beta_1) = \sqrt{\frac{5}{82.5}} = 0.246$, $t = 8.1$ on $8$ df: overwhelming evidence that $\beta_1 \ne 0$.


## 61.4 Diagnostics

> [!sec]- Read 61.4
> Plot residuals against fitted values (look for curvature or funnels: **heteroscedasticity**), normal Q–Q plots, and **leverage** $h_{ii}$ (diagonal of $H$; average $\frac pn$). **Cook's distance** measures each point's influence. **Multicollinearity** inflates standard errors. Remedies: transformations, extra terms, weighted least squares.
>
> Plot residuals against fitted values (look for curvature or a funnel, meaning non-constant variance), a normal Q–Q plot of residuals, and check **leverage** $h_{ii}$ (unusual $x$) and **Cook's distance** (influence on the fit). Remedies: transform $y$ (log, square root), add terms, or use robust or weighted regression. Correlated predictors (**multicollinearity**) inflate standard errors without biasing estimates.


## 61.5 Extensions

> [!sec]- Read 61.5
> Categorical predictors enter via **dummy variables** (ANOVA is a linear model). **Interactions** let slopes differ between groups. **Generalised linear models**: $g(E[Y]) = X\boldsymbol\beta$ with **link** $g$ — logistic regression (logit link, binomial response), Poisson regression (log link, counts); fit by maximum likelihood (iteratively reweighted least squares) and compare with **deviance**.
>
> **Generalised linear models** keep a linear predictor $\eta = X\boldsymbol\beta$ but allow other response distributions and a **link** $g(\mu) = \eta$: logistic regression ($\log\frac{p}{1 - p} = \eta$, binary data) and Poisson regression ($\log\mu = \eta$, counts). They are fitted by maximum likelihood (iteratively reweighted least squares) and compared using the **deviance**, a likelihood-ratio statistic.
>
> > [!example] Interpreting a logistic coefficient
> > If $\hat\beta_1 = 0.7$ for hours of revision, each extra hour multiplies the odds of passing by $e^{0.7} \approx 2.0$.

## Key Terms

[[61 Definitions#Design matrix|design matrix]], [[61 Definitions#Normal equations|normal equations]], [[61 Definitions#Hat matrix|hat matrix]], [[61 Definitions#Residual|residual]], [[61 Definitions#Residual sum of squares|residual sum of squares]], [[61 Definitions#Coefficient of determination|coefficient of determination]], [[61 Definitions#Leverage|leverage]], [[61 Definitions#Gauss–Markov theorem|gauss–markov theorem]], [[61 Definitions#Generalised linear model|generalised linear model]]

## Summary

Fit $\mathbf y = X\boldsymbol\beta + \boldsymbol\varepsilon$ by least squares; know the distribution of the estimates, test and compare models, check assumptions and extend to GLMs.

---
Worked problems are in [[61 Practice Questions]] and the chapter paper is [[61 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 61})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 61, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
