---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 59
page: "paper"
paper: "CH59"
marks: 58
type: "paper"
markscheme: "59 Mark Scheme"
chapters: [59]
tags: ["oc/paper", "oc/ch59"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 59"]]})
```

> [!tabs]
> [[59 Source Notes|Source]] [[59 Simple Notes|Simple]] [[59 Derivations|Proofs]] [[59 Flashcards|Flashcards]] [[59 Practice Questions|Questions]] **Paper** [[59 Mark Scheme|Mark scheme]] [[59 Definitions|Defs]] [[59 Equations|Eqns]] [[58 Exam Paper|◀ 58]] [[60 Exam Paper|60 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/59 Likelihood theory/59 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH59 · Chapter paper
> **Chapter 59: Likelihood theory**
> Time allowed: **1 hour** · Total: **58 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[59 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/59 Likelihood theory/59 Exam Paper.md", "code": "CH59", "mins": 60, "qs": [[1, 11], [2, 10], [3, 11], [4, 11], [5, 11], [6, 4]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH59", "paper": "01 Chapters/59 Likelihood theory/59 Exam Paper.md", "marks": 58, "mins": 60, "chapter": 59})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH59", "where": "paper", "marks": 58, "ms": "01 Chapters/59 Likelihood theory/59 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/59 Likelihood theory/59 Exam Paper.md", "ms": "01 Chapters/59 Likelihood theory/59 Mark Scheme.md", "code": "CH59", "marks": 58})
```

<span class="xq">1</span> This question is about **likelihood ratio tests**.

<span class="xp">(a)</span> $n = 30$ Poisson observations have $\bar x = 3.5$. Find the likelihood ratio statistic $-2\ln\Lambda$ for $H_0: \lambda = 5$ (3 s.f.). <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Data from an exponential distribution with rate $\lambda$: 2.6, 2.3, 3.9, 3.9, 0.3. Find the MLE $\hat\lambda$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the Fisher information $I_n$ in a sample of $n = 50$ from $N(\mu, 2)$ (for $\mu$, variance known). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the Cramér–Rao lower bound for the variance of an unbiased estimator of $\lambda$ from $n = 100$ Poisson observations with $\lambda = 7$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **score functions**.

<span class="xp">(a)</span> $n = 10$ Poisson observations have $\sum x_i = 47$. Evaluate the score $U(\lambda) = \ell'(\lambda)$ at $\lambda = 2$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find the Cramér–Rao lower bound for unbiased estimators of $p$ from $n = 20$ Bernoulli trials with $p = \frac{3}{10}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> In $n = 50$ trials there are $23$ successes. Find an approximate $95\%$ Wald interval for $p$ (3 s.f.). Type lower, upper. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Bernoulli($p$) data: 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 0. Find the MLE $\hat p$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **likelihood ratio tests**.

<span class="xp">(a)</span> $n = 20$ Poisson observations have $\bar x = 2.4$. Find the likelihood ratio statistic $-2\ln\Lambda$ for $H_0: \lambda = 2$ (3 s.f.). <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the Cramér–Rao lower bound for unbiased estimators of $p$ from $n = 50$ Bernoulli trials with $p = \frac{3}{4}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> $n = 20$ Poisson observations have $\sum x_i = 45$. Evaluate the score $U(\lambda) = \ell'(\lambda)$ at $\lambda = 2$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Data from an exponential distribution with rate $\lambda$: 3.1, 1.9, 1.7, 3.4, 2.7, 2.7, 0.9, 1.8. Find the MLE $\hat\lambda$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **mle for standard models**.

<span class="xp">(a)</span> Data from an exponential distribution with rate $\lambda$: 2.6, 3.3, 2.1, 2.8, 2.9, 3.2, 2.0. Find the MLE $\hat\lambda$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the Cramér–Rao lower bound for the variance of an unbiased estimator of $\lambda$ from $n = 100$ Poisson observations with $\lambda = 9$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> $n = 30$ Poisson observations have $\bar x = 2.0$. Find the likelihood ratio statistic $-2\ln\Lambda$ for $H_0: \lambda = 3$ (3 s.f.). <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> $n = 10$ Poisson observations have $\sum x_i = 33$. Evaluate the score $U(\lambda) = \ell'(\lambda)$ at $\lambda = 4$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **likelihood ratio tests**.

<span class="xp">(a)</span> $n = 10$ Poisson observations have $\bar x = 3.4$. Find the likelihood ratio statistic $-2\ln\Lambda$ for $H_0: \lambda = 4$ (3 s.f.). <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Geometric data (number of trials to first success, parameter $p$): 5, 4, 6, 3, 4, 3, 1. Find the MLE $\hat p$ (3 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> $n = 5$ Poisson observations have $\sum x_i = 24$. Evaluate the score $U(\lambda) = \ell'(\lambda)$ at $\lambda = 5$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the Fisher information $I_n$ in a sample of $n = 20$ from Poisson($\lambda$) at $\lambda = 3$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> Explain what the Fisher information measures and how it is used to give an approximate confidence interval for a parameter. <span class="xm">[4]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
