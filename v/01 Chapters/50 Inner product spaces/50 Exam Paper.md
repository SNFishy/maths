---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 50
page: "paper"
paper: "CH50"
marks: 58
type: "paper"
markscheme: "50 Mark Scheme"
chapters: [50]
tags: ["oc/paper", "oc/ch50"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 50"]]})
```

> [!tabs]
> [[50 Source Notes|Source]] [[50 Simple Notes|Simple]] [[50 Derivations|Proofs]] [[50 Flashcards|Flashcards]] [[50 Practice Questions|Questions]] **Paper** [[50 Mark Scheme|Mark scheme]] [[50 Definitions|Defs]] [[50 Equations|Eqns]] [[49 Exam Paper|◀ 49]] [[51 Exam Paper|51 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/50 Inner product spaces/50 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH50 · Chapter paper
> **Chapter 50: Inner product spaces**
> Time allowed: **1 hour** · Total: **58 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[50 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/50 Inner product spaces/50 Exam Paper.md", "code": "CH50", "mins": 60, "qs": [[1, 10], [2, 11], [3, 10], [4, 10], [5, 13], [6, 4]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH50", "paper": "01 Chapters/50 Inner product spaces/50 Exam Paper.md", "marks": 58, "mins": 60, "chapter": 50})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH50", "where": "paper", "marks": 58, "ms": "01 Chapters/50 Inner product spaces/50 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/50 Inner product spaces/50 Exam Paper.md", "ms": "01 Chapters/50 Inner product spaces/50 Mark Scheme.md", "code": "CH50", "marks": 58})
```

<span class="xq">1</span> This question is about **orthogonal complements**.

<span class="xp">(a)</span> $W$ is a subspace of $\mathbb R^{6}$ with $\dim W = 2$. Find $\dim W^\perp$. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Apply Gram–Schmidt to $\mathbf v_1 = \begin{pmatrix}0 \\ 0 \\ 2\end{pmatrix}$, $\mathbf v_2 = \begin{pmatrix}-1 \\ -3 \\ -2\end{pmatrix}$. Find the second orthogonal vector $\mathbf w_2$ (before normalising; any non-zero multiple is fine). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the gradient of the least-squares line through the points $(3, -0.5)$, $(6, -1)$, $(7, 1.5)$, $(8, 1)$, $(9, 1.5)$. Give 3 s.f. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> With $\langle f, g\rangle = \displaystyle\int_0^1 f(x)g(x)\,dx$, find $\langle x^{2}, x^{2}\rangle$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **orthogonal complements**.

<span class="xp">(a)</span> $W$ is a subspace of $\mathbb R^{3}$ with $\dim W = 2$. Find $\dim W^\perp$. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find the gradient of the least-squares line through the points $(1, -0.5)$, $(2, -1)$, $(4, 1)$, $(5, 0.5)$, $(8, 1)$, $(9, 3.5)$. Give 3 s.f. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Apply Gram–Schmidt to $\mathbf v_1 = \begin{pmatrix}2 \\ -1 \\ -1\end{pmatrix}$, $\mathbf v_2 = \begin{pmatrix}-1 \\ -1 \\ 3\end{pmatrix}$. Find the second orthogonal vector $\mathbf w_2$ (before normalising; any non-zero multiple is fine). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find the orthogonal projection of $\begin{pmatrix}-3 \\ 2 \\ -2\end{pmatrix}$ onto $\begin{pmatrix}3 \\ 2 \\ -1\end{pmatrix}$. (Type three components.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **orthogonal projection**.

<span class="xp">(a)</span> Find the orthogonal projection of $\begin{pmatrix}0 \\ -2 \\ -1\end{pmatrix}$ onto $\begin{pmatrix}-3 \\ -3 \\ -1\end{pmatrix}$. (Type three components.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> With $\langle f, g\rangle = \displaystyle\int_0^1 f(x)g(x)\,dx$, find $\langle x^{2}, x^{2}\rangle$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the gradient of the least-squares line through the points $(0, 1)$, $(1, 1)$, $(2, 3)$, $(7, 8)$, $(8, 7)$, $(9, 10)$. Give 3 s.f. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> $W$ is a subspace of $\mathbb R^{5}$ with $\dim W = 3$. Find $\dim W^\perp$. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **gram-schmidt**.

<span class="xp">(a)</span> Apply Gram–Schmidt to $\mathbf v_1 = \begin{pmatrix}-2 \\ 2 \\ -2\end{pmatrix}$, $\mathbf v_2 = \begin{pmatrix}0 \\ 2 \\ -2\end{pmatrix}$. Find the second orthogonal vector $\mathbf w_2$ (before normalising; any non-zero multiple is fine). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> $W$ is a subspace of $\mathbb R^{6}$ with $\dim W = 2$. Find $\dim W^\perp$. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> With $\langle f, g\rangle = \displaystyle\int_0^1 f(x)g(x)\,dx$, find $\langle x + 1, x\rangle$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the gradient of the least-squares line through the points $(1, 4.5)$, $(3, 3.5)$, $(4, 5)$, $(5, 5.5)$, $(6, 6)$, $(8, 7)$. Give 3 s.f. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **orthogonal projection**.

<span class="xp">(a)</span> Find the orthogonal projection of $\begin{pmatrix}-3 \\ 3 \\ 3\end{pmatrix}$ onto $\begin{pmatrix}0 \\ -2 \\ 0\end{pmatrix}$. (Type three components.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Apply Gram–Schmidt to $\mathbf v_1 = \begin{pmatrix}0 \\ 1 \\ 1\end{pmatrix}$, $\mathbf v_2 = \begin{pmatrix}-1 \\ -1 \\ -1\end{pmatrix}$. Find the second orthogonal vector $\mathbf w_2$ (before normalising; any non-zero multiple is fine). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> With $\langle f, g\rangle = \displaystyle\int_0^1 f(x)g(x)\,dx$, find $\langle x + 1, x\rangle$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> $W$ is a subspace of $\mathbb R^{6}$ with $\dim W = 2$. Find $\dim W^\perp$. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Find the gradient of the least-squares line through the points $(0, 4)$, $(1, 3)$, $(2, 1)$, $(4, -2)$, $(5, -3)$, $(9, -6)$. Give 3 s.f. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> Explain why the least squares solution of an inconsistent system $A\mathbf x = \mathbf b$ satisfies $A^TA\hat{\mathbf x} = A^T\mathbf b$, in terms of projection. <span class="xm">[4]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
