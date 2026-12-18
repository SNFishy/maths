---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 42
page: "questions"
tags: ["oc/ch42", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> [[42 Source Notes|Source]] [[42 Simple Notes|Simple]] [[42 Derivations|Proofs]] [[42 Flashcards|Flashcards]] **Questions** [[42 Exam Paper|Paper]] [[42 Definitions|Defs]] [[42 Equations|Eqns]] [[41 Practice Questions|◀ 41]] [[43 Practice Questions|43 ▶]]

# 42 · Practice Questions

> [!lede]
> 21 questions for chapter 42

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 42})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 42-1
> Find a basis for the null space of $\begin{pmatrix}1 & 1 & 2\\0 & 1 & 1\end{pmatrix}$. [3]
>
> > [!mine]- Mark scheme
> > - $z$ free; $y = -z$ ✓
> > - $x = -y - 2z = -z$ ✓
> > - basis $\{(-1, -1, 1)\}$ ✓
>
>
> ### Question 42-2
> Why must a subspace contain the zero vector? [2]
>
> > [!mine]- Model answer
> > It is closed under scalar multiplication, so $0\cdot\mathbf v = \mathbf 0$ must be in it.
>
>
> ### Question 42-3
> Why is the solution set of $A\mathbf x = \mathbf b$ equal to $\mathbf x_p + \ker A$? [2]
>
> > [!mine]- Model answer
> > If $A\mathbf x = \mathbf b$ then $A(\mathbf x - \mathbf x_p) = \mathbf 0$, so $\mathbf x - \mathbf x_p \in \ker A$; conversely adding a kernel vector keeps $A\mathbf x = \mathbf b$.
>
>
> ### Question 42-4
> True or false? Any 4 vectors in $\mathbb R^3$ are linearly dependent. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The dimension is 3.
>
>
> ### Question 42-5
> True or false? The set of $2\times2$ matrices with determinant 0 is a subspace. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Not closed under addition.
>
>
> ### Question 42-6
> True or false? Row operations change the solution set of a system. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** They preserve it.
>
>
> ### Question 42-7
> True or false? A linear map always sends $\mathbf 0$ to $\mathbf 0$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $T(\mathbf 0) = T(0\mathbf 0) = 0T(\mathbf 0)$.
>
>
> ### Question 42-8
> Find the rank of $\left(\begin{matrix}3 & 5 & -6\\7 & 1 & 2\\6 & 3 & -7\end{matrix}\right)$. [2]
>
> > [!mine]- Worked answer
> > Row reduce and count the non-zero rows.
> > rank $= 3$
> > **Answer: $3$**
>
>
> ### Question 42-9
> Find the dimension of the null space of $\left(\begin{matrix}9 & 9 & -3 & 3\\6 & 6 & -2 & 2\\6 & 6 & -2 & 2\end{matrix}\right)$. [2]
>
> > [!mine]- Worked answer
> > rank $= 1$
> > Rank–nullity: nullity $= 4 - 1 = 3$
> > **Answer: $3$**
>
>
> ### Question 42-10
> Are $\begin{pmatrix}-1 \\ -1 \\ -1\end{pmatrix}$, $\begin{pmatrix}2 \\ 3 \\ 0\end{pmatrix}$, $\begin{pmatrix}0 \\ -2 \\ 3\end{pmatrix}$ linearly independent or dependent? [2]
>
> > [!mine]- Worked answer
> > $\det = 1$
> > Non-zero, so linearly independent.
> > **Answer: $\text{independent}$**
>
>
> ### Question 42-11
> Find the coordinates of $\begin{pmatrix}0 \\ -4\end{pmatrix}$ with respect to the basis $\left\{\begin{pmatrix}-2 \\ -3\end{pmatrix}, \begin{pmatrix}-2 \\ -1\end{pmatrix}\right\}$. [2]
>
> > [!mine]- Worked answer
> > Solve $a\mathbf b_1 + b\mathbf b_2 = \mathbf v$.
> > $(2, -2)$
> > **Answer: $(2, -2)$**
>
>
> ### Question 42-12
> Find $\det \left(\begin{matrix}-4 & 1 & -1\\3 & 1 & 3\\-1 & -1 & 2\end{matrix}\right)$. [3]
>
> > [!mine]- Worked answer
> > Cofactor expansion along a row with zeros if possible.
> > $= -27$
> > **Answer: $-27$**
>
>
> ### Question 42-13
> Find the rank of $\left(\begin{matrix}8 & 2 & -2 & 9\\7 & -11 & -4 & 9\\1 & 10 & 2 & 0\end{matrix}\right)$. [2]
>
> > [!mine]- Worked answer
> > Row reduce and count the non-zero rows.
> > rank $= 3$
> > **Answer: $3$**
>
>
> ### Question 42-14
> Find the dimension of the null space of $\left(\begin{matrix}0 & 0 & 0 & 0\\2 & -1 & 0 & -3\\-2 & 1 & 0 & 3\end{matrix}\right)$. [2]
>
> > [!mine]- Worked answer
> > rank $= 1$
> > Rank–nullity: nullity $= 4 - 1 = 3$
> > **Answer: $3$**
>
>
> ### Question 42-15
> Are $\begin{pmatrix}-1 \\ -2 \\ 1\end{pmatrix}$, $\begin{pmatrix}2 \\ -3 \\ 3\end{pmatrix}$, $\begin{pmatrix}-6 \\ 2 \\ -4\end{pmatrix}$ linearly independent or dependent? [2]
>
> > [!mine]- Worked answer
> > $\det = 0$
> > Zero, so linearly dependent.
> > **Answer: $\text{dependent}$**
>
>
> ### Question 42-16
> Find the coordinates of $\begin{pmatrix}-1 \\ -1\end{pmatrix}$ with respect to the basis $\left\{\begin{pmatrix}3 \\ -3\end{pmatrix}, \begin{pmatrix}-2 \\ 1\end{pmatrix}\right\}$. [2]
>
> > [!mine]- Worked answer
> > Solve $a\mathbf b_1 + b\mathbf b_2 = \mathbf v$.
> > $(1, 2)$
> > **Answer: $(1, 2)$**
>
>
> ### Question 42-17
> Find $\det \left(\begin{matrix}2 & -4 & -2\\-4 & -3 & 4\\-3 & 4 & 3\end{matrix}\right)$. [3]
>
> > [!mine]- Worked answer
> > Cofactor expansion along a row with zeros if possible.
> > $= 0$
> > **Answer: $0$**
>
>
> ### Question 42-18
> Find the rank of $\left(\begin{matrix}3 & -5 & -6 & 3\\11 & -1 & -9 & -2\\4 & -4 & -6 & 2\end{matrix}\right)$. [2]
>
> > [!mine]- Worked answer
> > Row reduce and count the non-zero rows.
> > rank $= 2$
> > **Answer: $2$**
>
>
> ### Question 42-19
> Find the dimension of the null space of $\left(\begin{matrix}-2 & 10 & -6\\3 & -5 & -1\\-3 & 5 & 1\end{matrix}\right)$. [2]
>
> > [!mine]- Worked answer
> > rank $= 2$
> > Rank–nullity: nullity $= 3 - 2 = 1$
> > **Answer: $1$**
>
>
> ### Question 42-20
> Are $\begin{pmatrix}0 \\ 1 \\ 3\end{pmatrix}$, $\begin{pmatrix}0 \\ 2 \\ -3\end{pmatrix}$, $\begin{pmatrix}0 \\ 6 \\ 0\end{pmatrix}$ linearly independent or dependent? [2]
>
> > [!mine]- Worked answer
> > $\det = 0$
> > Zero, so linearly dependent.
> > **Answer: $\text{dependent}$**
>
>
> ### Question 42-21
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
