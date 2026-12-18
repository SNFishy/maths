---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 32
page: "paper"
paper: "CH32"
marks: 67
type: "paper"
markscheme: "32 Mark Scheme"
chapters: [32]
tags: ["oc/paper", "oc/ch32"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 32"]]})
```

> [!tabs]
> [[32 Source Notes|Source]] [[32 Simple Notes|Simple]] [[32 Derivations|Proofs]] [[32 Flashcards|Flashcards]] [[32 Practice Questions|Questions]] **Paper** [[32 Mark Scheme|Mark scheme]] [[32 Definitions|Defs]] [[32 Equations|Eqns]] [[31 Exam Paper|◀ 31]] [[33 Exam Paper|33 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/32 Maclaurin series and limits/32 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH32 · Chapter paper
> **Chapter 32: Maclaurin series and limits**
> Time allowed: **1 hour** · Total: **67 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[32 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/32 Maclaurin series and limits/32 Exam Paper.md", "code": "CH32", "mins": 60, "qs": [[1, 12], [2, 11], [3, 13], [4, 13], [5, 13], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH32", "paper": "01 Chapters/32 Maclaurin series and limits/32 Exam Paper.md", "marks": 67, "mins": 60, "chapter": 32})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH32", "where": "paper", "marks": 67, "ms": "01 Chapters/32 Maclaurin series and limits/32 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/32 Maclaurin series and limits/32 Exam Paper.md", "ms": "01 Chapters/32 Maclaurin series and limits/32 Mark Scheme.md", "code": "CH32", "marks": 67})
```

<span class="xq">1</span> This question is about **maclaurin series**.

<span class="xp">(a)</span> Find the Maclaurin series of $\cos{\left(2 x \right)}$ up to and including the $x^3$ term. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> For which values of $x$ is the Maclaurin series of $\ln(1 + \frac{1}{2}x)$ valid? Type the inequality. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Use Maclaurin series to find $\displaystyle\lim_{x \to 0} \frac{\ln{\left(x + 1 \right)}}{4 x}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Use Maclaurin series to find $\displaystyle\lim_{x \to 0} \frac{- 2 x + \sin{\left(2 x \right)}}{x^{3}}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **limits using series**.

<span class="xp">(a)</span> Use Maclaurin series to find $\displaystyle\lim_{x \to 0} \frac{1 - \cos{\left(x \right)}}{x^{2}}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> For which values of $x$ is the Maclaurin series of $\dfrac{1}{1 - 5x}$ valid? Type the inequality. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the Maclaurin series of $e^{x} \sin{\left(x \right)}$ up to and including the $x^3$ term. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> For which values of $x$ is the Maclaurin series of $\ln(1 + 3x)$ valid? Type the inequality. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **limits using series**.

<span class="xp">(a)</span> Use Maclaurin series to find $\displaystyle\lim_{x \to 0} \frac{- 3 x + \sin{\left(3 x \right)}}{x^{3}}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the Maclaurin series of $\ln{\left(1 - x \right)}$ up to and including the $x^3$ term. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> For which values of $x$ is the Maclaurin series of $\dfrac{1}{1 - 5x}$ valid? Type the inequality. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the Maclaurin series of $\ln{\left(1 - x \right)}$ up to and including the $x^3$ term. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **limits using series**.

<span class="xp">(a)</span> Use Maclaurin series to find $\displaystyle\lim_{x \to 0} \frac{- 3 x + \sin{\left(3 x \right)}}{x^{3}}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the Maclaurin series of $\arctan{\left(x \right)}$ up to and including the $x^3$ term. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> For which values of $x$ is the Maclaurin series of $\dfrac{1}{1 - 3x}$ valid? Type the inequality. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the Maclaurin series of $\sqrt{x + 1}$ up to and including the $x^3$ term. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **validity of a series**.

<span class="xp">(a)</span> For which values of $x$ is the Maclaurin series of $\ln(1 + 3x)$ valid? Type the inequality. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find the Maclaurin series of $\ln{\left(1 - x \right)}$ up to and including the $x^3$ term. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Use Maclaurin series to find $\displaystyle\lim_{x \to 0} \frac{e^{x} - 1}{\sin{\left(x \right)}}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find the Maclaurin series of $\arctan{\left(x \right)}$ up to and including the $x^3$ term. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> The Maclaurin series of $\ln(1 + x)$ is used to estimate $\ln 3$ by putting $x = 2$. Explain why this fails and suggest how to estimate $\ln 3$ correctly with series. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
