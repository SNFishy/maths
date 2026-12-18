---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 60
page: "paper"
paper: "CH60"
marks: 61
type: "paper"
markscheme: "60 Mark Scheme"
chapters: [60]
tags: ["oc/paper", "oc/ch60"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 60"]]})
```

> [!tabs]
> [[60 Source Notes|Source]] [[60 Simple Notes|Simple]] [[60 Derivations|Proofs]] [[60 Flashcards|Flashcards]] [[60 Practice Questions|Questions]] **Paper** [[60 Mark Scheme|Mark scheme]] [[60 Definitions|Defs]] [[60 Equations|Eqns]] [[59 Exam Paper|◀ 59]] [[61 Exam Paper|61 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/60 Bayesian statistics/60 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH60 · Chapter paper
> **Chapter 60: Bayesian statistics**
> Time allowed: **1 hour** · Total: **61 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[60 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/60 Bayesian statistics/60 Exam Paper.md", "code": "CH60", "mins": 60, "qs": [[1, 11], [2, 11], [3, 12], [4, 11], [5, 12], [6, 4]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH60", "paper": "01 Chapters/60 Bayesian statistics/60 Exam Paper.md", "marks": 61, "mins": 60, "chapter": 60})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH60", "where": "paper", "marks": 61, "ms": "01 Chapters/60 Bayesian statistics/60 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/60 Bayesian statistics/60 Exam Paper.md", "ms": "01 Chapters/60 Bayesian statistics/60 Mark Scheme.md", "code": "CH60", "marks": 61})
```

<span class="xq">1</span> This question is about **beta-binomial updating**.

<span class="xp">(a)</span> Prior $p \sim \mathrm{Beta}(2, 5)$. You observe $7$ successes in $16$ trials. Find the posterior mean of $p$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Data: $7$ successes in $7$ Bernoulli trials. Find the Bayes factor $B_{10}$ for $H_1: p = \frac{3}{4}$ against $H_0: p = \frac{2}{3}$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Prior $\mu \sim N(20, 16)$; data: $n = 10$ observations from $N(\mu, 4)$ with $\bar x = 15$. Find the posterior variance of $\mu$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Prior $\lambda \sim \mathrm{Gamma}(4, 1)$ (shape, rate). Poisson data: $n = 6$, $\sum x_i = 4$. Find the posterior mean of $\lambda$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **beta-binomial updating**.

<span class="xp">(a)</span> Prior $p \sim \mathrm{Beta}(4, 2)$. You observe $23$ successes in $30$ trials. The posterior is $\mathrm{Beta}(\alpha, \beta)$. Find $(\alpha, \beta)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Prior $\mu \sim N(6, 9)$; data: $n = 1$ observations from $N(\mu, 25)$ with $\bar x = 6$. Find the posterior mean of $\mu$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Data: $2$ successes in $7$ Bernoulli trials. Find the Bayes factor $B_{10}$ for $H_1: p = \frac{3}{4}$ against $H_0: p = \frac{1}{3}$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Prior $\lambda \sim \mathrm{Gamma}(6, 1)$ (shape, rate). Poisson data: $n = 6$, $\sum x_i = 4$. Find the posterior mean of $\lambda$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **gamma-poisson updating**.

<span class="xp">(a)</span> Prior $\lambda \sim \mathrm{Gamma}(6, 3)$ (shape, rate). Poisson data: $n = 6$, $\sum x_i = 11$. Find the posterior mean of $\lambda$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Data: $7$ successes in $7$ Bernoulli trials. Find the Bayes factor $B_{10}$ for $H_1: p = \frac{1}{2}$ against $H_0: p = \frac{1}{4}$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Prior $\mu \sim N(0, 9)$; data: $n = 1$ observations from $N(\mu, 4)$ with $\bar x = -6$. Find the posterior mean of $\mu$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Data: $6$ successes in $12$ Bernoulli trials. Find the Bayes factor $B_{10}$ for $H_1: p = \frac{1}{4}$ against $H_0: p = \frac{1}{2}$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **discrete bayes' theorem**.

<span class="xp">(a)</span> A condition has prevalence $\frac{1}{100}$. A test has sensitivity $\frac{19}{20}$ and specificity $\frac{99}{100}$. Find $P(\text{condition} \mid +)$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Prior $p \sim \mathrm{Beta}(3, 1)$, data $11$ successes in $16$ trials. Find the posterior mode (MAP estimate) of $p$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Data: $1$ successes in $8$ Bernoulli trials. Find the Bayes factor $B_{10}$ for $H_1: p = \frac{1}{3}$ against $H_0: p = \frac{1}{4}$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Prior $\mu \sim N(6, 16)$; data: $n = 1$ observations from $N(\mu, 4)$ with $\bar x = 8$. Find the posterior variance of $\mu$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **discrete bayes' theorem**.

<span class="xp">(a)</span> A condition has prevalence $\frac{1}{20}$. A test has sensitivity $\frac{99}{100}$ and specificity $\frac{19}{20}$. Find $P(\text{condition} \mid +)$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Data: $7$ successes in $10$ Bernoulli trials. Find the Bayes factor $B_{10}$ for $H_1: p = \frac{3}{4}$ against $H_0: p = \frac{1}{2}$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Prior $\mu \sim N(8, 9)$; data: $n = 4$ observations from $N(\mu, 16)$ with $\bar x = 2$. Find the posterior mean of $\mu$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Data: $8$ successes in $9$ Bernoulli trials. Find the Bayes factor $B_{10}$ for $H_1: p = \frac{2}{3}$ against $H_0: p = \frac{1}{4}$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> Explain how the posterior mean $\frac{9}{14}$ compromises between the prior mean and the data, and what happens as the number of trials grows. <span class="xm">[4]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
