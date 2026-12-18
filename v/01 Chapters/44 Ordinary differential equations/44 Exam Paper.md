---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 44
page: "paper"
paper: "CH44"
marks: 60
type: "paper"
markscheme: "44 Mark Scheme"
chapters: [44]
tags: ["oc/paper", "oc/ch44"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> [[44 Source Notes|Source]] [[44 Simple Notes|Simple]] [[44 Derivations|Proofs]] [[44 Flashcards|Flashcards]] [[44 Practice Questions|Questions]] **Paper** [[44 Mark Scheme|Mark scheme]] [[44 Definitions|Defs]] [[44 Equations|Eqns]] [[43 Exam Paper|◀ 43]] [[45 Exam Paper|45 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/44 Ordinary differential equations/44 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH44 · Chapter paper
> **Chapter 44: Ordinary differential equations**
> Time allowed: **1 hour** · Total: **60 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[44 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/44 Ordinary differential equations/44 Exam Paper.md", "code": "CH44", "mins": 60, "qs": [[1, 11], [2, 11], [3, 10], [4, 12], [5, 10], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH44", "paper": "01 Chapters/44 Ordinary differential equations/44 Exam Paper.md", "marks": 60, "mins": 60, "chapter": 44})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH44", "where": "paper", "marks": 60, "ms": "01 Chapters/44 Ordinary differential equations/44 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/44 Ordinary differential equations/44 Exam Paper.md", "ms": "01 Chapters/44 Ordinary differential equations/44 Mark Scheme.md", "code": "CH44", "marks": 60})
```

<span class="xq">1</span> This question is about **first-order linear odes**.

<span class="xp">(a)</span> Solve $y' + \dfrac{y}{x} = 1x$ for $x > 0$ with $y(1) = 3$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> By Newton's law of cooling, $\dfrac{dT}{dt} = -k(T - 25)$. A drink cools from $79$°C to $72$°C in $7$ minutes. How long from the start until it reaches $50$°C? (3 s.f.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Use Euler's method with step $h = 0.2$ to estimate $y(0.6)$ for $y' = - x + y$, $y(0) = 1$. Give 4 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **first-order linear odes**.

<span class="xp">(a)</span> Solve $y'  - y = 5x$ with $y(0) = 3$. <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(b)</span> By Newton's law of cooling, $\dfrac{dT}{dt} = -k(T - 22)$. A drink cools from $93$°C to $37$°C in $9$ minutes. How long from the start until it reaches $34$°C? (3 s.f.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the particular solution of $y''  - 4y'  + 3y = 7$ that is constant. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **euler's method**.

<span class="xp">(a)</span> Use Euler's method with step $h = 0.1$ to estimate $y(0.2)$ for $y' = x + 2 y$, $y(0) = 1$. Give 4 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the particular solution of $y''  + y'  - 6y = 3$ that is constant. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Solve $y'  - y = 2x$ with $y(0) = 0$. <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xq">4</span> This question is about **second-order linear odes**.

<span class="xp">(a)</span> Find the particular solution of $y''  + 3y'  + 2y = 7$ that is constant. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Use Euler's method with step $h = 0.5$ to estimate $y(1)$ for $y' = x y$, $y(0) = 3$. Give 4 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> By Newton's law of cooling, $\dfrac{dT}{dt} = -k(T - 19)$. A drink cools from $73$°C to $66$°C in $7$ minutes. How long from the start until it reaches $59$°C? (3 s.f.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Use Euler's method with step $h = 0.1$ to estimate $y(0.3)$ for $y' = x + y$, $y(0) = 3$. Give 4 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **first-order linear odes**.

<span class="xp">(a)</span> Solve $y'  + y = 4x$ with $y(0) = 2$. <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(b)</span> Use Euler's method with step $h = 0.5$ to estimate $y(1.5)$ for $y' = x + y$, $y(0) = 1$. Give 4 d.p. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the particular solution of $y''  - y'  - 2y = 4$ that is constant. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> For the logistic equation $\dfrac{dP}{dt} = rP\left(1 - \dfrac PK\right)$, interpret $r$ and $K$, find the equilibria and their stability, and describe the long-term behaviour. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
