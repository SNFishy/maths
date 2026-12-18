---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 19
page: "paper"
paper: "CH19"
marks: 56
type: "paper"
markscheme: "19 Mark Scheme"
chapters: [19]
tags: ["oc/paper", "oc/ch19"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> [[19 Source Notes|Source]] [[19 Simple Notes|Simple]] [[19 Derivations|Proofs]] [[19 Flashcards|Flashcards]] [[19 Practice Questions|Questions]] **Paper** [[19 Mark Scheme|Mark scheme]] [[19 Definitions|Defs]] [[19 Equations|Eqns]] [[18 Exam Paper|◀ 18]] [[20 Exam Paper|20 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/19 Parametric equations and numerical methods/19 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH19 · Chapter paper
> **Chapter 19: Parametric equations and numerical methods**
> Time allowed: **1 hour** · Total: **56 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[19 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/19 Parametric equations and numerical methods/19 Exam Paper.md", "code": "CH19", "mins": 60, "qs": [[1, 10], [2, 10], [3, 10], [4, 10], [5, 12], [6, 4]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH19", "paper": "01 Chapters/19 Parametric equations and numerical methods/19 Exam Paper.md", "marks": 56, "mins": 60, "chapter": 19})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH19", "where": "paper", "marks": 56, "ms": "01 Chapters/19 Parametric equations and numerical methods/19 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/19 Parametric equations and numerical methods/19 Exam Paper.md", "ms": "01 Chapters/19 Parametric equations and numerical methods/19 Mark Scheme.md", "code": "CH19", "marks": 56})
```

<span class="xq">1</span> This question is about **points on a parametric curve**.

<span class="xp">(a)</span> A curve has parametric equations $x = 2 t - 3$, $y = 2 t + 1$. Find the coordinates of the point where $t = 0$. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Use one iteration of the Newton–Raphson method with $x_0 = -1$ to find an approximation to a root of $x^{3} - x^{2} + 4 x = 0$. Give $x_1$ to 4 decimal places. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Use the iteration $x_{n+1} = \sqrt[3]{7x_n + 4}$ with $x_0 = 1$ to find $x_3$, to 4 decimal places. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> $f(x) = x^{3} + 5 x + 2$. Calculate $f(-0.4) \times f(-0.3)$ to 3 s.f., and so say whether there is a root between them. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **the trapezium rule**.

<span class="xp">(a)</span> Use the trapezium rule with $4$ strips to estimate $\displaystyle\int_{0}^{1} \sqrt{x^{2} + 1}\,dx$. Give 3 s.f. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Use one iteration of the Newton–Raphson method with $x_0 = 0.5$ to find an approximation to a root of $x^{3} - x^{2} + 4 x - 5 = 0$. Give $x_1$ to 4 decimal places. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A curve has parametric equations $x = t^{2} + 1$, $y = 4 - t$. Find the coordinates of the point where $t = -3$. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the Cartesian equation of the curve $x = t - 2$, $y = 3 t^{2}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **newton-raphson**.

<span class="xp">(a)</span> Use one iteration of the Newton–Raphson method with $x_0 = 2$ to find an approximation to a root of $x^{3} + 2 x^{2} + 6 x - 6 = 0$. Give $x_1$ to 4 decimal places. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> $f(x) = x^{3} - 2 x + 2$. Calculate $f(-1.8) \times f(-1.7)$ to 3 s.f., and so say whether there is a root between them. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Use the iteration $x_{n+1} = \sqrt[3]{9x_n + 1}$ with $x_0 = 2$ to find $x_3$, to 4 decimal places. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A curve has parametric equations $x = t^{3}$, $y = t^{3} - t$. Find the coordinates of the point where $t = -3$. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **newton-raphson**.

<span class="xp">(a)</span> Use one iteration of the Newton–Raphson method with $x_0 = -1.5$ to find an approximation to a root of $x^{3} - 3 x^{2} + 5 x - 4 = 0$. Give $x_1$ to 4 decimal places. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Use the trapezium rule with $4$ strips to estimate $\displaystyle\int_{0}^{2} e^{\frac{x^{2}}{4}}\,dx$. Give 3 s.f. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the Cartesian equation of the curve $x = t - 3$, $y = 2 t^{2}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A curve has parametric equations $x = t^{3}$, $y = t^{2} - 4$. Find the coordinates of the point where $t = -2$. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **points on a parametric curve**.

<span class="xp">(a)</span> A curve has parametric equations $x = 3 t^{2} - t$, $y = t^{2} - 4$. Find the coordinates of the point where $t = 2$. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Use the iteration $x_{n+1} = \sqrt[3]{7x_n + 5}$ with $x_0 = 3$ to find $x_3$, to 4 decimal places. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the Cartesian equation of the curve $x = t - 4$, $y = 5 t^{2}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> $f(x) = x^{3} + 4 x - 5$. Calculate $f(1.0) \times f(1.1)$ to 3 s.f., and so say whether there is a root between them. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> $f(x) = x^{3} - 3 x + 3$. Calculate $f(-2.2) \times f(-2.1)$ to 3 s.f., and so say whether there is a root between them. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> Explain why Newton–Raphson with $x_0 = 0.8$ fails for $f(x) = x^3 - 2x - 2$, and what this shows about choosing a starting value. <span class="xm">[4]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
