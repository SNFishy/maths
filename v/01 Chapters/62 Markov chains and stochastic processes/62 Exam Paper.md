---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 62
page: "paper"
paper: "CH62"
marks: 58
type: "paper"
markscheme: "62 Mark Scheme"
chapters: [62]
tags: ["oc/paper", "oc/ch62"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 62"]]})
```

> [!tabs]
> [[62 Source Notes|Source]] [[62 Simple Notes|Simple]] [[62 Derivations|Proofs]] [[62 Flashcards|Flashcards]] [[62 Practice Questions|Questions]] **Paper** [[62 Mark Scheme|Mark scheme]] [[62 Definitions|Defs]] [[62 Equations|Eqns]] [[61 Exam Paper|◀ 61]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/62 Markov chains and stochastic processes/62 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH62 · Chapter paper
> **Chapter 62: Markov chains and stochastic processes**
> Time allowed: **1 hour** · Total: **58 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[62 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/62 Markov chains and stochastic processes/62 Exam Paper.md", "code": "CH62", "mins": 60, "qs": [[1, 10], [2, 11], [3, 10], [4, 11], [5, 11], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH62", "paper": "01 Chapters/62 Markov chains and stochastic processes/62 Exam Paper.md", "marks": 58, "mins": 60, "chapter": 62})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH62", "where": "paper", "marks": 58, "ms": "01 Chapters/62 Markov chains and stochastic processes/62 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/62 Markov chains and stochastic processes/62 Exam Paper.md", "ms": "01 Chapters/62 Markov chains and stochastic processes/62 Mark Scheme.md", "code": "CH62", "marks": 58})
```

<span class="xq">1</span> This question is about **poisson processes**.

<span class="xp">(a)</span> Events occur as a Poisson process of rate $1$ per hour. Find $P(N(0.5) = 2)$ (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> From state 1 a chain moves to absorbing state 0 with probability $\frac{1}{10}$, to absorbing state 2 with probability $\frac{3}{10}$, and stays at 1 otherwise. Find the expected time to absorption. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A gambler starts with £$2$ and bets £1 at a time, winning each bet with probability $\frac{3}{5}$. Find the probability of reaching £$8$ before £0 (3 s.f. if not exact). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> For the irreducible chain with $P = \left(\begin{matrix}\frac{4}{5} & \frac{1}{5}\\\frac{1}{2} & \frac{1}{2}\end{matrix}\right)$, find the mean return time to state $2$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **stationary distributions**.

<span class="xp">(a)</span> Find the stationary distribution $(\pi_1, \pi_2)$ of the Markov chain with transition matrix $P = \left(\begin{matrix}\frac{3}{5} & \frac{2}{5}\\\frac{2}{5} & \frac{3}{5}\end{matrix}\right)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> For the irreducible chain with $P = \left(\begin{matrix}\frac{7}{10} & \frac{3}{10}\\\frac{3}{5} & \frac{2}{5}\end{matrix}\right)$, find the mean return time to state $2$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A gambler starts with £$3$ and bets £1 at a time, winning each bet with probability $\frac{3}{5}$. Find the probability of reaching £$7$ before £0 (3 s.f. if not exact). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> From state 1 a chain moves to absorbing state 0 with probability $\frac{3}{10}$, to absorbing state 2 with probability $\frac{1}{10}$, and stays at 1 otherwise. Find the probability it is absorbed at 0. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **n-step transition probabilities**.

<span class="xp">(a)</span> For $P = \left(\begin{matrix}\frac{7}{10} & \frac{3}{10}\\\frac{3}{5} & \frac{2}{5}\end{matrix}\right)$, find $P(X_{3} = 2 \mid X_0 = 2)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> From state 1 a chain moves to absorbing state 0 with probability $\frac{1}{2}$, to absorbing state 2 with probability $\frac{1}{2}$, and stays at 1 otherwise. Find the probability it is absorbed at 0. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> For the irreducible chain with $P = \left(\begin{matrix}\frac{1}{10} & \frac{9}{10}\\\frac{1}{10} & \frac{9}{10}\end{matrix}\right)$, find the mean return time to state $1$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Events occur as a Poisson process of rate $4$ per hour. Find the expected time until the 3rd event (hours). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **mean return times**.

<span class="xp">(a)</span> For the irreducible chain with $P = \left(\begin{matrix}\frac{3}{10} & \frac{7}{10}\\\frac{4}{5} & \frac{1}{5}\end{matrix}\right)$, find the mean return time to state $1$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the stationary distribution $(\pi_1, \pi_2)$ of the Markov chain with transition matrix $P = \left(\begin{matrix}\frac{3}{5} & \frac{2}{5}\\\frac{4}{5} & \frac{1}{5}\end{matrix}\right)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Events occur as a Poisson process of rate $1$ per hour. Find the probability that the first event happens after time $2$ hours (3 s.f.). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A gambler starts with £$3$ and bets £1 at a time, winning each bet with probability $\frac{1}{2}$. Find the probability of reaching £$4$ before £0 (3 s.f. if not exact). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **poisson processes**.

<span class="xp">(a)</span> Events occur as a Poisson process of rate $0.5$ per hour. Find the expected time until the 5th event (hours). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> For $P = \left(\begin{matrix}\frac{1}{10} & \frac{9}{10}\\\frac{3}{5} & \frac{2}{5}\end{matrix}\right)$, find $P(X_{2} = 1 \mid X_0 = 1)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the stationary distribution $(\pi_1, \pi_2)$ of the Markov chain with transition matrix $P = \left(\begin{matrix}\frac{3}{10} & \frac{7}{10}\\\frac{2}{5} & \frac{3}{5}\end{matrix}\right)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A gambler starts with £$6$ and bets £1 at a time, winning each bet with probability $\frac{1}{5}$. Find the probability of reaching £$10$ before £0 (3 s.f. if not exact). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> A website's visitors move between pages as a Markov chain with stationary distribution $\boldsymbol\pi$. Interpret $\pi_i$ in two ways, and explain why irreducibility and aperiodicity matter. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
