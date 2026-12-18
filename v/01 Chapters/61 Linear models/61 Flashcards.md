---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 61
page: "flashcards"
tags: ["oc/ch61", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 61"]]})
```

> [!tabs]
> [[61 Source Notes|Source]] [[61 Simple Notes|Simple]] [[61 Derivations|Proofs]] **Flashcards** [[61 Practice Questions|Questions]] [[61 Exam Paper|Paper]] [[61 Definitions|Defs]] [[61 Equations|Eqns]] [[60 Flashcards|◀ 60]] [[62 Flashcards|62 ▶]]

# 61 · Flashcards

> [!lede]
> 61 flashcards for chapter 61. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch61/definitions
Define: Design matrix::The $n\times p$ matrix $X$ of predictor values, with a column of 1s for the intercept.
Define: Normal equations::$X^TX\hat{\boldsymbol\beta} = X^T\mathbf y$.
Define: Hat matrix::$H = X(X^TX)^{-1}X^T$, mapping $\mathbf y$ to fitted values.
Define: Residual::The difference $y_i - \hat y_i$.
Define: Residual sum of squares::$\text{RSS} = \sum(y_i - \hat y_i)^2$.
Define: Coefficient of determination::$R^2 = 1 - \frac{\text{RSS}}{\text{TSS}}$, the proportion of variation explained.
Define: Leverage::The diagonal entry $h_{ii}$ of the hat matrix, measuring how unusual $x_i$ is.
Define: Gauss–Markov theorem::OLS gives the minimum-variance linear unbiased estimator.
Define: Generalised linear model::A model $g(E[Y]) = X\boldsymbol\beta$ with a link function and an exponential-family response.

## Name the term
#flashcards/oc/ch61/terms
Which term means: The $n\times p$ matrix $X$ of predictor values, with a column of 1s for the intercept.::Design matrix
Which term means: $X^TX\hat{\boldsymbol\beta} = X^T\mathbf y$.::Normal equations
Which term means: $H = X(X^TX)^{-1}X^T$, mapping $\mathbf y$ to fitted values.::Hat matrix
Which term means: The difference $y_i - \hat y_i$.::Residual
Which term means: $\text{RSS} = \sum(y_i - \hat y_i)^2$.::Residual sum of squares
Which term means: $R^2 = 1 - \frac{\text{RSS}}{\text{TSS}}$, the proportion of variation explained.::Coefficient of determination
Which term means: The diagonal entry $h_{ii}$ of the hat matrix, measuring how unusual $x_i$ is.::Leverage
Which term means: OLS gives the minimum-variance linear unbiased estimator.::Gauss–Markov theorem
Which term means: A model $g(E[Y]) = X\boldsymbol\beta$ with a link function and an exponential-family response.::Generalised linear model

## Equations
#flashcards/oc/ch61/equations
Write the equation for: Least squares estimator::$\hat{\boldsymbol\beta} = (X^TX)^{-1}X^T\mathbf y$
In $\hat{\boldsymbol\beta} = (X^TX)^{-1}X^T\mathbf y$, what does each symbol mean?::$X$ has full column rank.
When do you use: Least squares estimator?::Use to fit linear models.
Write the equation for: Distribution of the estimator::$\hat{\boldsymbol\beta} \sim N\big(\boldsymbol\beta,\ \sigma^2(X^TX)^{-1}\big)$
In $\hat{\boldsymbol\beta} \sim N\big(\boldsymbol\beta,\ \sigma^2(X^TX)^{-1}\big)$, what does each symbol mean?::errors are i.i.d. $N(0, \sigma^2)$.
When do you use: Distribution of the estimator?::Use for standard errors and tests.
Write the equation for: $F$ test for nested models::$F = \frac{(\text{RSS}_0 - \text{RSS}_1)/q}{\text{RSS}_1/(n - p)} \sim F_{q,\,n-p}$
In $F = \frac{(\text{RSS}_0 - \text{RSS}_1)/q}{\text{RSS}_1/(n - p)} \sim F_{q,\,n-p}$, what does each symbol mean?::$q$ is the number of extra parameters.
When do you use: $F$ test for nested models?::Use to compare a smaller model with a larger one.
Write the equation for: Simple regression slope::$\hat\beta_1 = \frac{S_{xy}}{S_{xx}}, \qquad \hat\beta_0 = \bar y - \hat\beta_1\bar x$
In $\hat\beta_1 = \frac{S_{xy}}{S_{xx}}, \qquad \hat\beta_0 = \bar y - \hat\beta_1\bar x$, what does each symbol mean?::$S_{xy} = \sum(x_i - \bar x)(y_i - \bar y)$.
When do you use: Simple regression slope?::Use for a line of best fit.

## Key facts
#flashcards/oc/ch61/facts
$\hat{\boldsymbol\beta}$ formula?::$(X^TX)^{-1}X^T\mathbf y$.
Unbiased $\sigma^2$ estimate?::$\frac{\text{RSS}}{n - p}$.
Trace of the hat matrix?::$p$.
Link for logistic regression?::Logit.
Residuals are orthogonal to?::The columns of $X$.
$R^2 = 0.8$ means?::80% of variation in $y$ explained.

## Theorems
#flashcards/oc/ch61/theorems
State the theorem: Least squares estimator::In $\mathbf Y = X\boldsymbol\beta + \boldsymbol\varepsilon$ with $X$ of full column rank, the least squares estimate is $\hat{\boldsymbol\beta} = (X^TX)^{-1}X^T\mathbf Y$.
Proof idea: Least squares estimator::Minimise $\lVert\mathbf Y - X\boldsymbol\beta\rVert^2$: the residual must be orthogonal to the column space of $X$, giving the normal equations $X^TX\hat{\boldsymbol\beta} = X^T\mathbf Y$.
State the theorem: Gauss–Markov theorem::If the errors have mean $0$, equal variance and are uncorrelated, the least squares estimator is the best linear unbiased estimator (BLUE).
Proof idea: Gauss–Markov theorem::Write another linear unbiased estimator as $(A + D)\mathbf Y$ with $DX = 0$; its variance is $\sigma^2\big((X^TX)^{-1} + DD^T\big)$, and $DD^T$ is positive semidefinite.
State the theorem: Distribution of $\hat{\boldsymbol\beta}$::With normal errors $\boldsymbol\varepsilon \sim N(\mathbf 0, \sigma^2I)$: $\hat{\boldsymbol\beta} \sim N\big(\boldsymbol\beta, \sigma^2(X^TX)^{-1}\big)$.
Proof idea: Distribution of $\hat{\boldsymbol\beta}$::$\hat{\boldsymbol\beta}$ is a linear map of the normal vector $\mathbf Y$; its mean is $\boldsymbol\beta$ and its covariance is $A(\sigma^2I)A^T$ with $A = (X^TX)^{-1}X^T$.
State the theorem: Unbiased error variance::$\hat\sigma^2 = \dfrac{\text{RSS}}{n - p}$ is unbiased for $\sigma^2$.
Proof idea: Unbiased error variance::$\text{RSS} = \boldsymbol\varepsilon^T(I - H)\boldsymbol\varepsilon$ with $H$ the hat matrix; $E(\text{RSS}) = \sigma^2\operatorname{tr}(I - H) = \sigma^2(n - p)$.
State the theorem: Hat matrix is a projection::$H = X(X^TX)^{-1}X^T$ is symmetric and idempotent, and $\operatorname{tr}H = p$.
Proof idea: Hat matrix is a projection::$H^2 = H$ by direct multiplication; the trace is $\operatorname{tr}\big((X^TX)^{-1}X^TX\big) = \operatorname{tr}I_p = p$ by cycling.

## Explain why
#flashcards/oc/ch61/why
Why are residuals orthogonal to the columns of $X$?::The normal equations say $X^T(\mathbf y - X\hat{\boldsymbol\beta}) = \mathbf 0$: least squares projects $\mathbf y$ onto the column space, leaving a perpendicular remainder.
Why divide RSS by $n - p$ rather than $n$?::Fitting $p$ parameters uses up $p$ degrees of freedom; $E[\text{RSS}] = (n - p)\sigma^2$.

## True or false
#flashcards/oc/ch61/truefalse
True or false: Adding a predictor never decreases $R^2$.::True. RSS cannot increase; use adjusted $R^2$.
True or false: OLS requires normal errors to be unbiased.::False. Unbiasedness needs only zero-mean errors; normality is for exact tests.
True or false: The hat matrix is idempotent.::True. $H^2 = H$, a projection.
True or false: Logistic regression predicts values outside $[0, 1]$.::False. The inverse logit keeps predictions in $(0, 1)$.

## Quick questions
#flashcards/oc/ch61/mcq
Data: $S_{xx} = 40$, $S_{xy} = 100$, $\bar x = 5$, $\bar y = 20$. The fitted line is::$y = 7.5 + 2.5x$ ($\hat\beta_1 = 2.5$, $\hat\beta_0 = 20 - 12.5$.)
A funnel shape in residuals vs fitted values suggests::non-constant variance (Spread grows with fitted values.)

## Cause and effect
#flashcards/oc/ch61/cause
What does this lead to: High leverage and large residual?::Large Cook's distance (influential point)
What does this lead to: Predictors highly correlated?::Inflated standard errors
What does this lead to: Curved pattern in residuals vs fitted?::Missing non-linear term
What does this lead to: Errors normal with constant variance?::Exact $t$ and $F$ tests are valid

## Common mistakes
#flashcards/oc/ch61/mistakes
What is wrong with: "A high $R^2$ means the model is correct."::It may still violate assumptions or overfit; check residuals.
What is wrong with: "Non-significant $t$ test means the predictor has no effect."::Only insufficient evidence, given the other terms in the model.

## Sequences
#flashcards/oc/ch61/order
Put in order: Fitting and checking a linear model::Plot the data and choose predictors → Fit by least squares → Check residual plots and Q–Q plot → Look at leverage and influence → Test terms and report coefficients with standard errors

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
