---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 29
page: "paper"
paper: "CH29"
marks: 59
type: "paper"
markscheme: "29 Mark Scheme"
chapters: [29]
tags: ["oc/paper", "oc/ch29"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 29"]]})
```

> [!tabs]
> [[29 Source Notes|Source]] [[29 Simple Notes|Simple]] [[29 Derivations|Proofs]] [[29 Flashcards|Flashcards]] [[29 Practice Questions|Questions]] **Paper** [[29 Mark Scheme|Mark scheme]] [[29 Definitions|Defs]] [[29 Equations|Eqns]] [[28 Exam Paper|◀ 28]] [[30 Exam Paper|30 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/29 Matrices/29 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH29 · Chapter paper
> **Chapter 29: Matrices**
> Time allowed: **1 hour** · Total: **59 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[29 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/29 Matrices/29 Exam Paper.md", "code": "CH29", "mins": 60, "qs": [[1, 11], [2, 10], [3, 11], [4, 11], [5, 11], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH29", "paper": "01 Chapters/29 Matrices/29 Exam Paper.md", "marks": 59, "mins": 60, "chapter": 29})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH29", "where": "paper", "marks": 59, "ms": "01 Chapters/29 Matrices/29 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/29 Matrices/29 Exam Paper.md", "ms": "01 Chapters/29 Matrices/29 Mark Scheme.md", "code": "CH29", "marks": 59})
```

<span class="xq">1</span> This question is about **inverse matrices**.

<span class="xp">(a)</span> Find the inverse of $\left(\begin{matrix}5 & -2\\-3 & -3\end{matrix}\right)$. (Type rows like 1 2; 3 4; fractions are fine.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Write down the matrix for an enlargement, scale factor $2$, centre the origin. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find $k$ such that $\begin{pmatrix} -3 & -5 \\ 1 & k \end{pmatrix}$ is singular. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find $\mathbf{AB}$ where $\mathbf{A} = \left(\begin{matrix}0 & -5\\4 & 2\end{matrix}\right)$ and $\mathbf{B} = \left(\begin{matrix}-3 & 1\\-4 & -5\end{matrix}\right)$. (Type rows like 1 2; 3 4.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Find $k$ such that $\begin{pmatrix} -5 & -2 \\ -1 & k \end{pmatrix}$ is singular. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **solving 3×3 systems**.

<span class="xp">(a)</span> Solve $\;- 2 x - y + 2 z = 7,\ - y + 2 z = 1,\ 2 x + 2 y + 2 z = -14$. Give $(x, y, z)$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the determinant of $\left(\begin{matrix}-2 & 4 & -1\\4 & -1 & -2\\4 & 0 & -2\end{matrix}\right)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the inverse of $\left(\begin{matrix}5 & 4\\-2 & -3\end{matrix}\right)$. (Type rows like 1 2; 3 4; fractions are fine.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **solving 3×3 systems**.

<span class="xp">(a)</span> Solve $\;- 2 y + 2 z = -6,\ - x - 2 z = 4,\ - y - 3 z = 13$. Give $(x, y, z)$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the determinant of $\left(\begin{matrix}-1 & -2\\-4 & 3\end{matrix}\right)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Write down the matrix for a reflection in y = -x. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the inverse of $\left(\begin{matrix}1 & -3\\0 & 1\end{matrix}\right)$. (Type rows like 1 2; 3 4; fractions are fine.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **singular matrices**.

<span class="xp">(a)</span> Find $k$ such that $\begin{pmatrix} -3 & 2 \\ -6 & k \end{pmatrix}$ is singular. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Solve $\;- y - 2 z = 6,\ - 3 x = 0,\ - 2 x - 2 y - 2 z = 6$. Give $(x, y, z)$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the inverse of $\left(\begin{matrix}3 & -1\\-2 & 2\end{matrix}\right)$. (Type rows like 1 2; 3 4; fractions are fine.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find the determinant of $\left(\begin{matrix}3 & -1\\2 & -1\end{matrix}\right)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **solving 3×3 systems**.

<span class="xp">(a)</span> Solve $\;- x + 3 y - z = -13,\ 2 x - 3 z = -7,\ x - y + 3 z = 13$. Give $(x, y, z)$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the inverse of $\left(\begin{matrix}-5 & 2\\-3 & -3\end{matrix}\right)$. (Type rows like 1 2; 3 4; fractions are fine.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find $k$ such that $\begin{pmatrix} -5 & 4 \\ 3 & k \end{pmatrix}$ is singular. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Write down the matrix for a reflection in y = x. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> The matrix $\mathbf M$ has determinant $-3$. Interpret this as a transformation of the plane, and explain what a determinant of $0$ would mean for the corresponding simultaneous equations. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
