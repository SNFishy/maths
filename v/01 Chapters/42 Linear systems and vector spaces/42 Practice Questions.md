---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 42
page: "questions"
tags: ["oc/ch42", "oc/questions"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> [[42 Source Notes|Source]] [[42 Simple Notes|Simple]] [[42 Derivations|Proofs]] [[42 Flashcards|Flashcards]] **Questions** [[42 Exam Paper|Paper]] [[42 Definitions|Defs]] [[42 Equations|Eqns]] [[41 Practice Questions|◀ 41]] [[43 Practice Questions|43 ▶]]

# 42 · Practice Questions

> [!lede]
> 14 questions for chapter 42

> [!about]- How this page works
> 0 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 42})
```

> [!list]- Show all 14 questions as one long list (for searching or printing)
> ### Question 42-1
> Find the rank of $\left(\begin{matrix}3 & 5 & -6\\7 & 1 & 2\\6 & 3 & -7\end{matrix}\right)$. [2]
>
> > [!mine]- Worked answer
> > Row reduce and count the non-zero rows.
> > rank $= 3$
> > **Answer: $3$**
>
>
> ### Question 42-2
> Find the dimension of the null space of $\left(\begin{matrix}9 & 9 & -3 & 3\\6 & 6 & -2 & 2\\6 & 6 & -2 & 2\end{matrix}\right)$. [2]
>
> > [!mine]- Worked answer
> > rank $= 1$
> > Rank–nullity: nullity $= 4 - 1 = 3$
> > **Answer: $3$**
>
>
> ### Question 42-3
> Are $\begin{pmatrix}-1 \\ -1 \\ -1\end{pmatrix}$, $\begin{pmatrix}2 \\ 3 \\ 0\end{pmatrix}$, $\begin{pmatrix}0 \\ -2 \\ 3\end{pmatrix}$ linearly independent or dependent? [2]
>
> > [!mine]- Worked answer
> > $\det = 1$
> > Non-zero, so linearly independent.
> > **Answer: $\text{independent}$**
>
>
> ### Question 42-4
> Find the coordinates of $\begin{pmatrix}0 \\ -4\end{pmatrix}$ with respect to the basis $\left\{\begin{pmatrix}-2 \\ -3\end{pmatrix}, \begin{pmatrix}-2 \\ -1\end{pmatrix}\right\}$. [2]
>
> > [!mine]- Worked answer
> > Solve $a\mathbf b_1 + b\mathbf b_2 = \mathbf v$.
> > $(2, -2)$
> > **Answer: $(2, -2)$**
>
>
> ### Question 42-5
> Find $\det \left(\begin{matrix}-4 & 1 & -1\\3 & 1 & 3\\-1 & -1 & 2\end{matrix}\right)$. [3]
>
> > [!mine]- Worked answer
> > Cofactor expansion along a row with zeros if possible.
> > $= -27$
> > **Answer: $-27$**
>
>
> ### Question 42-6
> Find the rank of $\left(\begin{matrix}8 & 2 & -2 & 9\\7 & -11 & -4 & 9\\1 & 10 & 2 & 0\end{matrix}\right)$. [2]
>
> > [!mine]- Worked answer
> > Row reduce and count the non-zero rows.
> > rank $= 3$
> > **Answer: $3$**
>
>
> ### Question 42-7
> Find the dimension of the null space of $\left(\begin{matrix}0 & 0 & 0 & 0\\2 & -1 & 0 & -3\\-2 & 1 & 0 & 3\end{matrix}\right)$. [2]
>
> > [!mine]- Worked answer
> > rank $= 1$
> > Rank–nullity: nullity $= 4 - 1 = 3$
> > **Answer: $3$**
>
>
> ### Question 42-8
> Are $\begin{pmatrix}-1 \\ -2 \\ 1\end{pmatrix}$, $\begin{pmatrix}2 \\ -3 \\ 3\end{pmatrix}$, $\begin{pmatrix}-6 \\ 2 \\ -4\end{pmatrix}$ linearly independent or dependent? [2]
>
> > [!mine]- Worked answer
> > $\det = 0$
> > Zero, so linearly dependent.
> > **Answer: $\text{dependent}$**
>
>
> ### Question 42-9
> Find the coordinates of $\begin{pmatrix}-1 \\ -1\end{pmatrix}$ with respect to the basis $\left\{\begin{pmatrix}3 \\ -3\end{pmatrix}, \begin{pmatrix}-2 \\ 1\end{pmatrix}\right\}$. [2]
>
> > [!mine]- Worked answer
> > Solve $a\mathbf b_1 + b\mathbf b_2 = \mathbf v$.
> > $(1, 2)$
> > **Answer: $(1, 2)$**
>
>
> ### Question 42-10
> Find $\det \left(\begin{matrix}2 & -4 & -2\\-4 & -3 & 4\\-3 & 4 & 3\end{matrix}\right)$. [3]
>
> > [!mine]- Worked answer
> > Cofactor expansion along a row with zeros if possible.
> > $= 0$
> > **Answer: $0$**
>
>
> ### Question 42-11
> Find the rank of $\left(\begin{matrix}3 & -5 & -6 & 3\\11 & -1 & -9 & -2\\4 & -4 & -6 & 2\end{matrix}\right)$. [2]
>
> > [!mine]- Worked answer
> > Row reduce and count the non-zero rows.
> > rank $= 2$
> > **Answer: $2$**
>
>
> ### Question 42-12
> Find the dimension of the null space of $\left(\begin{matrix}-2 & 10 & -6\\3 & -5 & -1\\-3 & 5 & 1\end{matrix}\right)$. [2]
>
> > [!mine]- Worked answer
> > rank $= 2$
> > Rank–nullity: nullity $= 3 - 2 = 1$
> > **Answer: $1$**
>
>
> ### Question 42-13
> Are $\begin{pmatrix}0 \\ 1 \\ 3\end{pmatrix}$, $\begin{pmatrix}0 \\ 2 \\ -3\end{pmatrix}$, $\begin{pmatrix}0 \\ 6 \\ 0\end{pmatrix}$ linearly independent or dependent? [2]
>
> > [!mine]- Worked answer
> > $\det = 0$
> > Zero, so linearly dependent.
> > **Answer: $\text{dependent}$**
>
>
> ### Question 42-14
> Find the coordinates of $\begin{pmatrix}-3 \\ -6\end{pmatrix}$ with respect to the basis $\left\{\begin{pmatrix}0 \\ 1\end{pmatrix}, \begin{pmatrix}-1 \\ -2\end{pmatrix}\right\}$. [2]
>
> > [!mine]- Worked answer
> > Solve $a\mathbf b_1 + b\mathbf b_2 = \mathbf v$.
> > $(0, 3)$
> > **Answer: $(0, 3)$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
