---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 40
page: "paper"
paper: "CH40"
marks: 59
type: "paper"
markscheme: "40 Mark Scheme"
chapters: [40]
tags: ["oc/paper", "oc/ch40"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> [[40 Source Notes|Source]] [[40 Simple Notes|Simple]] [[40 Derivations|Proofs]] [[40 Flashcards|Flashcards]] [[40 Practice Questions|Questions]] **Paper** [[40 Mark Scheme|Mark scheme]] [[40 Definitions|Defs]] [[40 Equations|Eqns]] [[39 Exam Paper|◀ 39]] [[41 Exam Paper|41 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/40 Continuity, differentiability and the mean value theorem/40 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH40 · Chapter paper
> **Chapter 40: Continuity, differentiability and the mean value theorem**
> Time allowed: **1 hour** · Total: **59 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[40 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/40 Continuity, differentiability and the mean value theorem/40 Exam Paper.md", "code": "CH40", "mins": 60, "qs": [[1, 11], [2, 11], [3, 11], [4, 11], [5, 11], [6, 4]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH40", "paper": "01 Chapters/40 Continuity, differentiability and the mean value theorem/40 Exam Paper.md", "marks": 59, "mins": 60, "chapter": 40})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH40", "where": "paper", "marks": 59, "ms": "01 Chapters/40 Continuity, differentiability and the mean value theorem/40 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/40 Continuity, differentiability and the mean value theorem/40 Exam Paper.md", "ms": "01 Chapters/40 Continuity, differentiability and the mean value theorem/40 Mark Scheme.md", "code": "CH40", "marks": 59})
```

<span class="xq">1</span> This question is about **l'hôpital's rule**.

<span class="xp">(a)</span> Find $\displaystyle\lim_{x\to 0} \frac{\ln{\left(3 x + 1 \right)}}{\sin{\left(3 x \right)}}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Use $f'(a) = \displaystyle\lim_{h\to0}\frac{f(a + h) - f(a)}{h}$ to find $f'(2)$ for $f(x) = \sqrt{x}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the degree-2 Taylor polynomial of $f(x) = \ln{\left(x \right)}$ about $x = \frac{\pi}{2}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> $f(x) = x^{2} + 5$ for $x < -1$ and $f(x) = - x + k$ for $x \ge -1$. Find $k$ so that $f$ is continuous. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **continuity of piecewise functions**.

<span class="xp">(a)</span> $f(x) = x^{2} - 3$ for $x < 2$ and $f(x) = - 3 x + k$ for $x \ge 2$. Find $k$ so that $f$ is continuous. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find $\displaystyle\lim_{x\to 0} \frac{- 5 x + e^{5 x} - 1}{x^{2}}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Use $f'(a) = \displaystyle\lim_{h\to0}\frac{f(a + h) - f(a)}{h}$ to find $f'(3)$ for $f(x) = x^{3}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find the degree-2 Taylor polynomial of $f(x) = \sin{\left(x \right)}$ about $x = 0$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **continuity of piecewise functions**.

<span class="xp">(a)</span> $f(x) = x^{2} - 5$ for $x < 1$ and $f(x) = 4 x + k$ for $x \ge 1$. Find $k$ so that $f$ is continuous. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find the value $c \in (0, 3)$ given by the mean value theorem for $f(x) = x^{2} + 3 x$ on $[0, 3]$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Use $f'(a) = \displaystyle\lim_{h\to0}\frac{f(a + h) - f(a)}{h}$ to find $f'(2)$ for $f(x) = x^{3}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find $\displaystyle\lim_{x\to 1} \frac{x^{5} - 1}{x - 1}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **the mean value theorem**.

<span class="xp">(a)</span> Find the value $c \in (0, 3)$ given by the mean value theorem for $f(x) = x^{3}$ on $[0, 3]$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find $\displaystyle\lim_{x\to 1} \frac{x^{5} - 1}{x - 1}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> $f(x) = x^{2} - 3$ for $x < 3$ and $f(x) = 4 x + k$ for $x \ge 3$. Find $k$ so that $f$ is continuous. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the degree-2 Taylor polynomial of $f(x) = \sin{\left(x \right)}$ about $x = 1$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **taylor polynomials**.

<span class="xp">(a)</span> Find the degree-2 Taylor polynomial of $f(x) = \ln{\left(x \right)}$ about $x = 4$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> $f(x) = x^{2}$ for $x < -2$ and $f(x) = - 3 x + k$ for $x \ge -2$. Find $k$ so that $f$ is continuous. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Use $f'(a) = \displaystyle\lim_{h\to0}\frac{f(a + h) - f(a)}{h}$ to find $f'(4)$ for $f(x) = \frac{1}{x}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find the value $c \in (0, 1)$ given by the mean value theorem for $f(x) = x^{3}$ on $[0, 1]$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> Explain why $f(x) = \lvert x\rvert$ is continuous but not differentiable at $0$, referring to the limit definition of the derivative. <span class="xm">[4]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
