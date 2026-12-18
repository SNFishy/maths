---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 61
page: "paper"
paper: "CH61"
marks: 55
type: "paper"
markscheme: "61 Mark Scheme"
chapters: [61]
tags: ["oc/paper", "oc/ch61"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 61"]]})
```

> [!tabs]
> [[61 Source Notes|Source]] [[61 Simple Notes|Simple]] [[61 Derivations|Proofs]] [[61 Flashcards|Flashcards]] [[61 Practice Questions|Questions]] **Paper** [[61 Mark Scheme|Mark scheme]] [[61 Definitions|Defs]] [[61 Equations|Eqns]] [[60 Exam Paper|◀ 60]] [[62 Exam Paper|62 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/61 Linear models/61 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH61 · Chapter paper
> **Chapter 61: Linear models**
> Time allowed: **1 hour** · Total: **55 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[61 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/61 Linear models/61 Exam Paper.md", "code": "CH61", "mins": 60, "qs": [[1, 10], [2, 10], [3, 10], [4, 10], [5, 10], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH61", "paper": "01 Chapters/61 Linear models/61 Exam Paper.md", "marks": 55, "mins": 60, "chapter": 61})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH61", "where": "paper", "marks": 55, "ms": "01 Chapters/61 Linear models/61 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/61 Linear models/61 Exam Paper.md", "ms": "01 Chapters/61 Linear models/61 Mark Scheme.md", "code": "CH61", "marks": 55})
```

<span class="xq">1</span> This question is about **coefficient of determination**.

<span class="xp">(a)</span> A regression has total sum of squares $162$ and residual sum of squares $152$. Find $R^2$ (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Fit $y = \beta_0 + \beta_1 x$ by least squares to (0, -4), (1, -4), (3, 0), (4, 2), (11, 10), (14, 14). Find $\hat\beta_1$ (3 s.f.). <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In simple linear regression, $\hat\beta_1 = 2.5$, $s = 1.13$ and $S_{xx} = 354$. Find the standard error of $\hat\beta_1$ (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> The fitted line is $\hat y = 3 - 2x$. Find the residual for the point $(9, -15)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **coefficient of determination**.

<span class="xp">(a)</span> A regression has total sum of squares $258$ and residual sum of squares $206$. Find $R^2$ (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Solve the normal equations $X^TX\boldsymbol\beta = X^T\mathbf y$ for $X = \left(\begin{matrix}1 & -3\\1 & -1\\1 & 4\end{matrix}\right)$, $\mathbf y = \left(\begin{matrix}0\\4\\0\end{matrix}\right)$. Type $(\beta_0, \beta_1)$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Fit $y = \beta_0 + \beta_1 x$ by least squares to (0, 8), (1, 6), (2, 6), (5, 6), (12, -3). Find $\hat\beta_0$ (3 s.f.). <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **residuals and fitted values**.

<span class="xp">(a)</span> The fitted line is $\hat y = 4 + 1.5x$. Find the residual for the point $(0, 7.0)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A model with $4$ parameters fitted to $n = 19$ points has RSS $= 161$. Find the unbiased estimate $s^2$ of $\sigma^2$ (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> In simple linear regression, $\hat\beta_1 = 1.03$, $s = 3.62$ and $S_{xx} = 294$. Find the standard error of $\hat\beta_1$ (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Fit $y = \beta_0 + \beta_1 x$ by least squares to (2, 3), (5, -2), (10, -9), (11, -10), (12, -12). Find $\hat\beta_1$ (3 s.f.). <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **degrees of freedom and the hat matrix**.

<span class="xp">(a)</span> A model with $2$ parameters fitted to $n = 33$ points has RSS $= 136$. Find the unbiased estimate $s^2$ of $\sigma^2$ (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Fit $y = \beta_0 + \beta_1 x$ by least squares to (3, 14), (6, 15), (8, 19), (9, 22), (10, 26), (12, 24), (13, 26). Find $\hat\beta_1$ (3 s.f.). <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The fitted line is $\hat y = 5 - x$. Find the residual for the point $(2, 5)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> In simple linear regression, $\hat\beta_1 = 2.55$, $s = 3.28$ and $S_{xx} = 140$. Find the standard error of $\hat\beta_1$ (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **degrees of freedom and the hat matrix**.

<span class="xp">(a)</span> A model with $4$ parameters fitted to $n = 54$ points has RSS $= 369$. Find the unbiased estimate $s^2$ of $\sigma^2$ (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The fitted line is $\hat y = 7 + 1.5x$. Find the fitted value at $x = 6$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> In simple linear regression, $\hat\beta_1 = 2.92$, $s = 0.87$ and $S_{xx} = 358$. Find the standard error of $\hat\beta_1$ (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Solve the normal equations $X^TX\boldsymbol\beta = X^T\mathbf y$ for $X = \left(\begin{matrix}1 & -1\\1 & 0\\1 & 4\end{matrix}\right)$, $\mathbf y = \left(\begin{matrix}4\\-4\\-2\end{matrix}\right)$. Type $(\beta_0, \beta_1)$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> A regression of exam score on hours of revision gives slope $3.2$ and $R^2 = 0.45$. Interpret both numbers and explain why this does not prove that revising causes higher scores. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
