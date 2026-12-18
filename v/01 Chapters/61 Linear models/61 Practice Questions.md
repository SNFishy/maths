---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 61
page: "questions"
tags: ["oc/ch61", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 61"]]})
```

> [!tabs]
> [[61 Source Notes|Source]] [[61 Simple Notes|Simple]] [[61 Derivations|Proofs]] [[61 Flashcards|Flashcards]] **Questions** [[61 Exam Paper|Paper]] [[61 Definitions|Defs]] [[61 Equations|Eqns]] [[60 Practice Questions|◀ 60]] [[62 Practice Questions|62 ▶]]

# 61 · Practice Questions

> [!lede]
> 21 questions for chapter 61

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 61})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 61-1
> A model with 4 parameters on 30 observations has RSS 52; removing 2 predictors gives RSS 70. Carry out the $F$ test. [3]
>
> > [!mine]- Mark scheme
> > - $F = \frac{(70 - 52)/2}{52/26}$ ✓
> > - $F = 4.5$ ✓
> > - compare with $F_{2,26}$ at 5% (3.37): reject the smaller model ✓
>
>
> ### Question 61-2
> Why are residuals orthogonal to the columns of $X$? [2]
>
> > [!mine]- Model answer
> > The normal equations say $X^T(\mathbf y - X\hat{\boldsymbol\beta}) = \mathbf 0$: least squares projects $\mathbf y$ onto the column space, leaving a perpendicular remainder.
>
>
> ### Question 61-3
> Why divide RSS by $n - p$ rather than $n$? [2]
>
> > [!mine]- Model answer
> > Fitting $p$ parameters uses up $p$ degrees of freedom; $E[\text{RSS}] = (n - p)\sigma^2$.
>
>
> ### Question 61-4
> True or false? Adding a predictor never decreases $R^2$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** RSS cannot increase; use adjusted $R^2$.
>
>
> ### Question 61-5
> True or false? OLS requires normal errors to be unbiased. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Unbiasedness needs only zero-mean errors; normality is for exact tests.
>
>
> ### Question 61-6
> True or false? The hat matrix is idempotent. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $H^2 = H$, a projection.
>
>
> ### Question 61-7
> True or false? Logistic regression predicts values outside $[0, 1]$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The inverse logit keeps predictions in $(0, 1)$.
>
>
> ### Question 61-8
> Fit $y = \beta_0 + \beta_1 x$ by least squares to (0, -3), (1, -2), (2, -1), (4, -8), (7, -11), (12, -10), (13, -17). Find $\hat\beta_1$ (3 s.f.). [4]
>
> > [!mine]- Worked answer
> > $S_{xx} = 165.7$, $S_{xy} = -164.3$
> > $\hat\beta_1 = S_{xy}/S_{xx} = -0.991$
> > $\hat\beta_0 = \bar y - \hat\beta_1\bar x = -1.91$
> > $\hat\beta_1 = -0.991$
> > **Answer: $-0.991$**
>
>
> ### Question 61-9
> A regression has total sum of squares $175$ and residual sum of squares $7$. Find $R^2$ (3 s.f.). [2]
>
> > [!mine]- Worked answer
> > $R^2 = 1 - \mathrm{SSE}/\mathrm{SST}$
> > $= 1 - 7/175 = 0.96$
> > **Answer: $0.96$**
>
>
> ### Question 61-10
> The fitted line is $\hat y = -3 + 0.5x$. Find the residual for the point $(0, -5.0)$. [2]
>
> > [!mine]- Worked answer
> > $\hat y = -3$
> > Residual $= y - \hat y$
> > $= -2$
> > **Answer: $-2$**
>
>
> ### Question 61-11
> For a full-rank design matrix $X$ ($n = 45$, $5$ columns), find $\mathrm{tr}(H)$ where $H = X(X^TX)^{-1}X^T$. [2]
>
> > [!mine]- Worked answer
> > $\mathrm{tr}(H) = \mathrm{tr}((X^TX)^{-1}X^TX) = \mathrm{tr}(I_p)$
> > $= 5$
> > **Answer: $5$**
>
>
> ### Question 61-12
> In simple linear regression, $\hat\beta_1 = -1.85$, $s = 0.55$ and $S_{xx} = 99$. Find the $t$-statistic for $H_0: \beta_1 = 0$ (3 s.f.). [2]
>
> > [!mine]- Worked answer
> > $\mathrm{SE}(\hat\beta_1) = s/\sqrt{S_{xx}} = 0.0553$
> > $t = \hat\beta_1/\mathrm{SE}$
> > $= -33.5$
> > **Answer: $-33.5$**
>
>
> ### Question 61-13
> Solve the normal equations $X^TX\boldsymbol\beta = X^T\mathbf y$ for $X = \left(\begin{matrix}1 & -3\\1 & 0\\1 & 5\end{matrix}\right)$, $\mathbf y = \left(\begin{matrix}-3\\-1\\3\end{matrix}\right)$. Type $(\beta_0, \beta_1)$. [4]
>
> > [!mine]- Worked answer
> > $X^TX = \left(\begin{matrix}3 & 2\\2 & 34\end{matrix}\right)$, $X^T\mathbf y = \left(\begin{matrix}-1\\24\end{matrix}\right)$
> > $\hat{\boldsymbol\beta} = (- \frac{41}{49}, \frac{37}{49})$
> > **Answer: $(- \frac{41}{49}, \frac{37}{49})$**
>
>
> ### Question 61-14
> Fit $y = \beta_0 + \beta_1 x$ by least squares to (1, -1), (2, 1), (3, -4), (8, -15), (10, -14), (11, -21). Find $\hat\beta_0$ (3 s.f.). [4]
>
> > [!mine]- Worked answer
> > $S_{xx} = 94.83$, $S_{xy} = -187$
> > $\hat\beta_1 = S_{xy}/S_{xx} = -1.97$
> > $\hat\beta_0 = \bar y - \hat\beta_1\bar x = 2.50$
> > $\hat\beta_0 = 2.50$
> > **Answer: $2.50$**
>
>
> ### Question 61-15
> A regression has total sum of squares $479$ and residual sum of squares $354$. Find $R^2$ (3 s.f.). [2]
>
> > [!mine]- Worked answer
> > $R^2 = 1 - \mathrm{SSE}/\mathrm{SST}$
> > $= 1 - 354/479 = 0.261$
> > **Answer: $0.261$**
>
>
> ### Question 61-16
> The fitted line is $\hat y = 1 + 1.5x$. Find the fitted value at $x = 12$. [2]
>
> > [!mine]- Worked answer
> > $\hat y = 19$
> > Substitute
> > $= 19$
> > **Answer: $19$**
>
>
> ### Question 61-17
> A model with $4$ parameters fitted to $n = 57$ points has RSS $= 95$. Find the unbiased estimate $s^2$ of $\sigma^2$ (3 s.f.). [2]
>
> > [!mine]- Worked answer
> > $s^2 = \mathrm{RSS}/(n - p)$
> > $= 95/53 = 1.79$
> > **Answer: $1.79$**
>
>
> ### Question 61-18
> In simple linear regression, $\hat\beta_1 = 0.93$, $s = 3.2$ and $S_{xx} = 328$. Find the standard error of $\hat\beta_1$ (3 s.f.). [2]
>
> > [!mine]- Worked answer
> > $\mathrm{SE}(\hat\beta_1) = s/\sqrt{S_{xx}} = 0.177$
> > Done
> > $= 0.177$
> > **Answer: $0.177$**
>
>
> ### Question 61-19
> Solve the normal equations $X^TX\boldsymbol\beta = X^T\mathbf y$ for $X = \left(\begin{matrix}1 & -1\\1 & 2\\1 & 5\end{matrix}\right)$, $\mathbf y = \left(\begin{matrix}-1\\2\\3\end{matrix}\right)$. Type $(\beta_0, \beta_1)$. [4]
>
> > [!mine]- Worked answer
> > $X^TX = \left(\begin{matrix}3 & 6\\6 & 30\end{matrix}\right)$, $X^T\mathbf y = \left(\begin{matrix}4\\20\end{matrix}\right)$
> > $\hat{\boldsymbol\beta} = (0, \frac{2}{3})$
> > **Answer: $(0, \frac{2}{3})$**
>
>
> ### Question 61-20
> Fit $y = \beta_0 + \beta_1 x$ by least squares to (0, 2), (2, 9), (5, 18), (6, 21), (13, 44). Find $\hat\beta_0$ (3 s.f.). [4]
>
> > [!mine]- Worked answer
> > $S_{xx} = 98.8$, $S_{xy} = 317.2$
> > $\hat\beta_1 = S_{xy}/S_{xx} = 3.21$
> > $\hat\beta_0 = \bar y - \hat\beta_1\bar x = 2.11$
> > $\hat\beta_0 = 2.11$
> > **Answer: $2.11$**
>
>
> ### Question 61-21
> A regression has total sum of squares $435$ and residual sum of squares $182$. Find $R^2$ (3 s.f.). [2]
>
> > [!mine]- Worked answer
> > $R^2 = 1 - \mathrm{SSE}/\mathrm{SST}$
> > $= 1 - 182/435 = 0.582$
> > **Answer: $0.582$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
