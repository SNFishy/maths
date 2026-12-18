---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 52
page: "paper"
paper: "CH52"
marks: 56
type: "paper"
markscheme: "52 Mark Scheme"
chapters: [52]
tags: ["oc/paper", "oc/ch52"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 52"]]})
```

> [!tabs]
> [[52 Source Notes|Source]] [[52 Simple Notes|Simple]] [[52 Derivations|Proofs]] [[52 Flashcards|Flashcards]] [[52 Practice Questions|Questions]] **Paper** [[52 Mark Scheme|Mark scheme]] [[52 Definitions|Defs]] [[52 Equations|Eqns]] [[51 Exam Paper|◀ 51]] [[53 Exam Paper|53 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/52 Joint distributions and limit theorems/52 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH52 · Chapter paper
> **Chapter 52: Joint distributions and limit theorems**
> Time allowed: **1 hour** · Total: **56 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[52 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/52 Joint distributions and limit theorems/52 Exam Paper.md", "code": "CH52", "mins": 60, "qs": [[1, 10], [2, 10], [3, 11], [4, 10], [5, 11], [6, 4]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH52", "paper": "01 Chapters/52 Joint distributions and limit theorems/52 Exam Paper.md", "marks": 56, "mins": 60, "chapter": 52})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH52", "where": "paper", "marks": 56, "ms": "01 Chapters/52 Joint distributions and limit theorems/52 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/52 Joint distributions and limit theorems/52 Exam Paper.md", "ms": "01 Chapters/52 Joint distributions and limit theorems/52 Mark Scheme.md", "code": "CH52", "marks": 56})
```

<span class="xq">1</span> This question is about **covariance and correlation**.

<span class="xp">(a)</span> $\mathrm{Var}(X) = 4$, $\mathrm{Var}(Y) = 9$, $\mathrm{Cov}(X, Y) = -3.6$. Find $\mathrm{Var}(- 3 X + 2 Y)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> $X_1, \ldots, X_{36}$ are iid with mean $44$ and SD $5$. Use the CLT to estimate $P(\bar X < 43.583)$, to 3 s.f. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> $X$ has MGF $M(t) = \left(\frac{e^{t}}{3} + \frac{2}{3}\right)^{9}$. Find $E(X)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> The joint pmf of $X \in \{0, 1\}$ and $Y \in \{0, 1, 2\}$ is $P(X = i, Y = j) = w_{ij}/19$ with weights row $X=0$: [3, 2, 1], row $X=1$: [4, 3, 6]. Find $P(Y = 0)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Chebyshev's inequality gives an upper bound for $P(|X - \mu| \ge 3\sigma)$. Find it. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **sums of independent normals**.

<span class="xp">(a)</span> $X \sim N(20, 36)$ and $Y \sim N(19, 16)$ are independent. Find $P(X + Y < 45)$ to 4 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> $\mathrm{Var}(X) = 1$, $\mathrm{Var}(Y) = 36$, $\mathrm{Cov}(X, Y) = 1.2$. Find $\mathrm{Var}(- 2 X + Y)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The joint pmf of $X \in \{0, 1\}$ and $Y \in \{0, 1, 2\}$ is $P(X = i, Y = j) = w_{ij}/21$ with weights row $X=0$: [1, 2, 3], row $X=1$: [6, 6, 3]. Find $P(Y = 1)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> $X_1, \ldots, X_{36}$ are iid with mean $37$ and SD $14$. Use the CLT to estimate $P(\bar X < 34.667)$, to 3 s.f. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **sums of independent normals**.

<span class="xp">(a)</span> $X \sim N(13, 49)$ and $Y \sim N(31, 64)$ are independent. Find $P(X + Y < 47)$ to 4 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Chebyshev's inequality gives an upper bound for $P(|X - \mu| \ge 1.5\sigma)$. Find it. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> $\mathrm{Var}(X) = 9$, $\mathrm{Var}(Y) = 1$, $\mathrm{Cov}(X, Y) = -0.9$. Find $\mathrm{Var}(- 3 X - 2 Y)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> The joint pmf of $X \in \{0, 1\}$ and $Y \in \{0, 1, 2\}$ is $P(X = i, Y = j) = w_{ij}/19$ with weights row $X=0$: [6, 3, 6], row $X=1$: [2, 1, 1]. Find $P(Y = 2)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> $X_1, \ldots, X_{25}$ are iid with mean $33$ and SD $10$. Use the CLT to estimate $P(\bar X < 30)$, to 3 s.f. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **marginal and conditional distributions**.

<span class="xp">(a)</span> The joint pmf of $X \in \{0, 1\}$ and $Y \in \{0, 1, 2\}$ is $P(X = i, Y = j) = w_{ij}/21$ with weights row $X=0$: [6, 4, 2], row $X=1$: [2, 4, 3]. Find $P(Y = 2)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> $X_1, \ldots, X_{100}$ are iid with mean $53$ and SD $7$. Use the CLT to estimate $P(\bar X < 54.4)$, to 3 s.f. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> $X$ has MGF $M(t) = e^{5 e^{t} - 5}$. Find $E(X^2)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Chebyshev's inequality gives an upper bound for $P(|X - \mu| \ge 2\sigma)$. Find it. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> $\mathrm{SD}(X) = 4$, $\mathrm{SD}(Y) = 5$ and $\rho(X, Y) = -0.6$. Find $\mathrm{Cov}(X, Y)$. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **covariance and correlation**.

<span class="xp">(a)</span> $\mathrm{Var}(X) = 4$, $\mathrm{Var}(Y) = 36$, $\mathrm{Cov}(X, Y) = 2.4$. Find $\mathrm{Var}(- 3 X + 2 Y)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The joint pmf of $X \in \{0, 1\}$ and $Y \in \{0, 1, 2\}$ is $P(X = i, Y = j) = w_{ij}/23$ with weights row $X=0$: [1, 5, 6], row $X=1$: [1, 5, 5]. Find $P(Y = 0)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Chebyshev's inequality gives an upper bound for $P(|X - \mu| \ge 5\sigma)$. Find it. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> $X_1, \ldots, X_{100}$ are iid with mean $39$ and SD $2$. Use the CLT to estimate $P(\bar X < 39.1)$, to 3 s.f. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> $X \sim N(14, 36)$ and $Y \sim N(45, 4)$ are independent. Find $P(X + Y < 53)$ to 4 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> Explain why the central limit theorem lets you use a normal approximation for the total of 100 parcels even if individual masses are not normal, and state one assumption that might fail in practice. <span class="xm">[4]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
