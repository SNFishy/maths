---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 55
page: "paper"
paper: "CH55"
marks: 59
type: "paper"
markscheme: "55 Mark Scheme"
chapters: [55]
tags: ["oc/paper", "oc/ch55"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 55"]]})
```

> [!tabs]
> [[55 Source Notes|Source]] [[55 Simple Notes|Simple]] [[55 Derivations|Proofs]] [[55 Flashcards|Flashcards]] [[55 Practice Questions|Questions]] **Paper** [[55 Mark Scheme|Mark scheme]] [[55 Definitions|Defs]] [[55 Equations|Eqns]] [[54 Exam Paper|◀ 54]] [[56 Exam Paper|56 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/55 Numerical analysis/55 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH55 · Chapter paper
> **Chapter 55: Numerical analysis**
> Time allowed: **1 hour** · Total: **59 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[55 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/55 Numerical analysis/55 Exam Paper.md", "code": "CH55", "mins": 60, "qs": [[1, 11], [2, 11], [3, 11], [4, 11], [5, 11], [6, 4]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH55", "paper": "01 Chapters/55 Numerical analysis/55 Exam Paper.md", "marks": 59, "mins": 60, "chapter": 55})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH55", "where": "paper", "marks": 59, "ms": "01 Chapters/55 Numerical analysis/55 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/55 Numerical analysis/55 Exam Paper.md", "ms": "01 Chapters/55 Numerical analysis/55 Mark Scheme.md", "code": "CH55", "marks": 59})
```

<span class="xq">1</span> This question is about **order of convergence and error**.

<span class="xp">(a)</span> For the composite trapezium rule (error $O(h^2)$), by what factor does the error shrink when $h$ is divided by $10$? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> One Jacobi iteration from $(0, 0)$ for $6x  + 2y = -6$, $-2x + 6y = -7$. Find $(x_1, y_1)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the value at $x = 1$ of the quadratic interpolating $(-2, 5)$, $(2, 0)$, $(4, -3)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many bisection steps guarantee an interval of width at most $1e-05$ starting from $[0, 2]$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Use one step of Heun's method (RK2) with $h = 0.2$ on $y' = x + y$, $y(0) = 1$. Give $y_1$ to 5 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **bisection**.

<span class="xp">(a)</span> How many bisection steps guarantee an interval of width at most $0.0001$ starting from $[0, 1]$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Use one step of Heun's method (RK2) with $h = 0.1$ on $y' = - x^{2} + y$, $y(0) = 2$. Give $y_1$ to 5 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the value at $x = 4$ of the quadratic interpolating $(0, -3)$, $(1, -1)$, $(2, 0)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> For composite Simpson's rule (error $O(h^4)$), by what factor does the error shrink when $h$ is divided by $10$? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> One Jacobi iteration from $(0, 0)$ for $5x  + 2y = 6$, $-1x + 7y = -6$. Find $(x_1, y_1)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **lagrange interpolation**.

<span class="xp">(a)</span> Find the value at $x = 3$ of the quadratic interpolating $(-2, 3)$, $(-1, -1)$, $(2, -6)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> For Euler's method (global error $O(h)$), by what factor does the error shrink when $h$ is divided by $10$? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Use one step of Heun's method (RK2) with $h = 0.1$ on $y' = x y$, $y(0) = 2$. Give $y_1$ to 5 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many bisection steps guarantee an interval of width at most $0.001$ starting from $[0, 1]$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> One Jacobi iteration from $(0, 0)$ for $5x  - 2y = 9$, $1x + 4y = 4$. Find $(x_1, y_1)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **lagrange interpolation**.

<span class="xp">(a)</span> Find the value at $x = 1$ of the quadratic interpolating $(-2, -3)$, $(-1, -5)$, $(2, 2)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Use one step of Heun's method (RK2) with $h = 0.2$ on $y' = - x^{2} + y$, $y(0) = 2$. Give $y_1$ to 5 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> How many bisection steps guarantee an interval of width at most $0.0001$ starting from $[0, 1]$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> For Euler's method (global error $O(h)$), by what factor does the error shrink when $h$ is divided by $4$? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> One Jacobi iteration from $(0, 0)$ for $6x  + y = -3$, $2x + 8y = -8$. Find $(x_1, y_1)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **bisection**.

<span class="xp">(a)</span> How many bisection steps guarantee an interval of width at most $0.001$ starting from $[0, 4]$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> One Jacobi iteration from $(0, 0)$ for $5x  - 2y = 2$, $-1x + 6y = -8$. Find $(x_1, y_1)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the value at $x = -2$ of the quadratic interpolating $(-1, 1)$, $(2, 2)$, $(3, 8)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> For the composite trapezium rule (error $O(h^2)$), by what factor does the error shrink when $h$ is divided by $4$? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Use one step of Heun's method (RK2) with $h = 0.2$ on $y' = y$, $y(0) = 2$. Give $y_1$ to 5 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> Explain the difference between truncation error and rounding error in a numerical method, and why making $h$ extremely small can make results worse. <span class="xm">[4]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
