---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 42
page: "paper"
paper: "CH42"
marks: 60
type: "paper"
markscheme: "42 Mark Scheme"
chapters: [42]
tags: ["oc/paper", "oc/ch42"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> [[42 Source Notes|Source]] [[42 Simple Notes|Simple]] [[42 Derivations|Proofs]] [[42 Flashcards|Flashcards]] [[42 Practice Questions|Questions]] **Paper** [[42 Mark Scheme|Mark scheme]] [[42 Definitions|Defs]] [[42 Equations|Eqns]] [[41 Exam Paper|◀ 41]] [[43 Exam Paper|43 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/42 Linear systems and vector spaces/42 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH42 · Chapter paper
> **Chapter 42: Linear systems and vector spaces**
> Time allowed: **1 hour** · Total: **60 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[42 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/42 Linear systems and vector spaces/42 Exam Paper.md", "code": "CH42", "mins": 60, "qs": [[1, 11], [2, 11], [3, 11], [4, 11], [5, 11], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH42", "paper": "01 Chapters/42 Linear systems and vector spaces/42 Exam Paper.md", "marks": 60, "mins": 60, "chapter": 42})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH42", "where": "paper", "marks": 60, "ms": "01 Chapters/42 Linear systems and vector spaces/42 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/42 Linear systems and vector spaces/42 Exam Paper.md", "ms": "01 Chapters/42 Linear systems and vector spaces/42 Mark Scheme.md", "code": "CH42", "marks": 60})
```

<span class="xq">1</span> This question is about **determinant of a 3×3 matrix**.

<span class="xp">(a)</span> Find $\det \left(\begin{matrix}-2 & -4 & -1\\-3 & -3 & -3\\-1 & 1 & 1\end{matrix}\right)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Are $\begin{pmatrix}2 \\ 0 \\ -2\end{pmatrix}$, $\begin{pmatrix}-2 \\ 0 \\ 1\end{pmatrix}$, $\begin{pmatrix}1 \\ -2 \\ 2\end{pmatrix}$ linearly independent or dependent? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the dimension of the null space of $\left(\begin{matrix}-2 & -2 & 3 & 8\\2 & 4 & 5 & 0\\-7 & 5 & 1 & 6\end{matrix}\right)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the coordinates of $\begin{pmatrix}3 \\ -6\end{pmatrix}$ with respect to the basis $\left\{\begin{pmatrix}-1 \\ 2\end{pmatrix}, \begin{pmatrix}-3 \\ -1\end{pmatrix}\right\}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Find the rank of $\left(\begin{matrix}3 & 3 & 2\\-5 & 3 & 2\\-2 & 6 & 4\end{matrix}\right)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **linear independence**.

<span class="xp">(a)</span> Are $\begin{pmatrix}-1 \\ 2 \\ 3\end{pmatrix}$, $\begin{pmatrix}3 \\ 3 \\ -3\end{pmatrix}$, $\begin{pmatrix}0 \\ 0 \\ 0\end{pmatrix}$ linearly independent or dependent? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find the rank of $\left(\begin{matrix}3 & 3 & 2\\-9 & -9 & -6\\-6 & -6 & -4\end{matrix}\right)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the coordinates of $\begin{pmatrix}4 \\ 0\end{pmatrix}$ with respect to the basis $\left\{\begin{pmatrix}-2 \\ 0\end{pmatrix}, \begin{pmatrix}2 \\ 2\end{pmatrix}\right\}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find $\det \left(\begin{matrix}4 & -1 & -4\\3 & -4 & -1\\-1 & -2 & 0\end{matrix}\right)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Find the dimension of the null space of $\left(\begin{matrix}4 & 0 & -5\\-4 & -8 & -7\\-6 & -3 & 3\end{matrix}\right)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **determinant of a 3×3 matrix**.

<span class="xp">(a)</span> Find $\det \left(\begin{matrix}0 & 2 & -3\\-4 & -2 & -2\\3 & 2 & 3\end{matrix}\right)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the coordinates of $\begin{pmatrix}-5 \\ -5\end{pmatrix}$ with respect to the basis $\left\{\begin{pmatrix}-3 \\ 1\end{pmatrix}, \begin{pmatrix}-1 \\ -3\end{pmatrix}\right\}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the dimension of the null space of $\left(\begin{matrix}-3 & -3 & 6\\0 & 0 & 0\\3 & 3 & -6\end{matrix}\right)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the rank of $\left(\begin{matrix}3 & -3 & 3\\-3 & 4 & 1\\-15 & 13 & -13\end{matrix}\right)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Are $\begin{pmatrix}0 \\ 2 \\ -3\end{pmatrix}$, $\begin{pmatrix}-2 \\ 2 \\ 2\end{pmatrix}$, $\begin{pmatrix}-4 \\ 4 \\ 4\end{pmatrix}$ linearly independent or dependent? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **determinant of a 3×3 matrix**.

<span class="xp">(a)</span> Find $\det \left(\begin{matrix}1 & -4 & 3\\4 & -3 & 3\\-3 & -3 & -3\end{matrix}\right)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the dimension of the null space of $\left(\begin{matrix}6 & -6 & -6 & -9\\-2 & 2 & 2 & 3\\0 & 0 & 0 & 0\end{matrix}\right)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the coordinates of $\begin{pmatrix}6 \\ 4\end{pmatrix}$ with respect to the basis $\left\{\begin{pmatrix}-3 \\ -2\end{pmatrix}, \begin{pmatrix}-1 \\ -1\end{pmatrix}\right\}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the rank of $\left(\begin{matrix}2 & 1 & 0 & 0\\-6 & -3 & 0 & 0\\2 & 1 & 0 & 0\end{matrix}\right)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Are $\begin{pmatrix}-1 \\ 2 \\ 3\end{pmatrix}$, $\begin{pmatrix}-3 \\ 3 \\ -1\end{pmatrix}$, $\begin{pmatrix}-1 \\ 1 \\ 3\end{pmatrix}$ linearly independent or dependent? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **determinant of a 3×3 matrix**.

<span class="xp">(a)</span> Find $\det \left(\begin{matrix}0 & 0 & -3\\-4 & -2 & 4\\2 & -2 & 3\end{matrix}\right)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the dimension of the null space of $\left(\begin{matrix}-7 & -1 & 7 & 1\\4 & 4 & -4 & 2\\5 & 3 & -5 & 1\end{matrix}\right)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Are $\begin{pmatrix}-3 \\ 1 \\ 1\end{pmatrix}$, $\begin{pmatrix}1 \\ -3 \\ -1\end{pmatrix}$, $\begin{pmatrix}1 \\ -3 \\ -1\end{pmatrix}$ linearly independent or dependent? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the rank of $\left(\begin{matrix}3 & -3 & 1\\-9 & 9 & -3\\9 & -9 & 3\end{matrix}\right)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Find the coordinates of $\begin{pmatrix}3 \\ -4\end{pmatrix}$ with respect to the basis $\left\{\begin{pmatrix}1 \\ 0\end{pmatrix}, \begin{pmatrix}3 \\ -2\end{pmatrix}\right\}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> A system $A\mathbf x = \mathbf b$ has $A$ of size $3 \times 5$ with rank $3$. Explain what the rank–nullity theorem tells you about the solutions. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
