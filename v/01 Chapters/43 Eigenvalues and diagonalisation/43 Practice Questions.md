---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 43
page: "questions"
tags: ["oc/ch43", "oc/questions"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 43"]]})
```

> [!tabs]
> [[43 Source Notes|Source]] [[43 Simple Notes|Simple]] [[43 Derivations|Proofs]] [[43 Flashcards|Flashcards]] **Questions** [[43 Exam Paper|Paper]] [[43 Definitions|Defs]] [[43 Equations|Eqns]] [[42 Practice Questions|◀ 42]] [[44 Practice Questions|44 ▶]]

# 43 · Practice Questions

> [!lede]
> 14 questions for chapter 43

> [!about]- How this page works
> 0 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 43})
```

> [!list]- Show all 14 questions as one long list (for searching or printing)
> ### Question 43-1
> Find the eigenvalues of $\left(\begin{matrix}4 & 6\\0 & 1\end{matrix}\right)$. [3]
>
> > [!mine]- Worked answer
> > $\det(\mathbf A - \lambda\mathbf I) = \left(\lambda - 4\right) \left(\lambda - 1\right) = 0$
> > $\lambda = 1, 4$
> > **Answer: $1, 4$**
>
>
> ### Question 43-2
> Find an eigenvector of $\left(\begin{matrix}11 & -14\\7 & -10\end{matrix}\right)$ for the eigenvalue $\lambda = 4$. (Any non-zero multiple is fine.) [3]
>
> > [!mine]- Worked answer
> > Solve $(\mathbf A - 4\mathbf I)\mathbf v = \mathbf 0$
> > $\mathbf v = \begin{pmatrix}2 \\ 1\end{pmatrix}$
> > **Answer: $\begin{pmatrix}2 \\ 1\end{pmatrix}$**
>
>
> ### Question 43-3
> Find the characteristic polynomial $\det(\mathbf A - \lambda\mathbf I)$ of $\mathbf A = \left(\begin{matrix}1 & 0\\0 & 2\end{matrix}\right)$, in terms of $\lambda$. [2]
>
> > [!mine]- Worked answer
> > $\lambda^2 - (\text{tr}\,\mathbf A)\lambda + \det\mathbf A$, with tr $= 3$ and det $= 2$
> > $= \lambda^{2} - 3 \lambda + 2$
> > **Answer: $\lambda^{2} - 3 \lambda + 2$**
>
>
> ### Question 43-4
> $\mathbf A = \left(\begin{matrix}-2 & 0\\7 & 5\end{matrix}\right)$. Use diagonalisation to find the $(1, 2)$ entry of $\mathbf A^{4}$. [4]
>
> > [!mine]- Worked answer
> > $\mathbf A = \mathbf P\mathbf D\mathbf P^{-1}$ with $\mathbf D = \mathrm{diag}(-2, 5)$
> > $\mathbf A^{4} = \mathbf P\mathbf D^{4}\mathbf P^{-1} = \left(\begin{matrix}16 & 0\\609 & 625\end{matrix}\right)$
> > Entry $= 0$
> > **Answer: $0$**
>
>
> ### Question 43-5
> A $3\times3$ matrix has eigenvalues $6, 6, 6$. Find its determinant. [1]
>
> > [!mine]- Worked answer
> > Determinant = product of the eigenvalues
> > $= 216$
> > **Answer: $216$**
>
>
> ### Question 43-6
> Find the eigenvalues of $\left(\begin{matrix}3 & -1\\0 & 2\end{matrix}\right)$. [3]
>
> > [!mine]- Worked answer
> > $\det(\mathbf A - \lambda\mathbf I) = \left(\lambda - 3\right) \left(\lambda - 2\right) = 0$
> > $\lambda = 2, 3$
> > **Answer: $2, 3$**
>
>
> ### Question 43-7
> Find an eigenvector of $\left(\begin{matrix}3 & 4\\-2 & -3\end{matrix}\right)$ for the eigenvalue $\lambda = -1$. (Any non-zero multiple is fine.) [3]
>
> > [!mine]- Worked answer
> > Solve $(\mathbf A - -1\mathbf I)\mathbf v = \mathbf 0$
> > $\mathbf v = \begin{pmatrix}1 \\ -1\end{pmatrix}$
> > **Answer: $\begin{pmatrix}1 \\ -1\end{pmatrix}$**
>
>
> ### Question 43-8
> Find the characteristic polynomial $\det(\mathbf A - \lambda\mathbf I)$ of $\mathbf A = \left(\begin{matrix}1 & 4\\-5 & -5\end{matrix}\right)$, in terms of $\lambda$. [2]
>
> > [!mine]- Worked answer
> > $\lambda^2 - (\text{tr}\,\mathbf A)\lambda + \det\mathbf A$, with tr $= -4$ and det $= 15$
> > $= \lambda^{2} + 4 \lambda + 15$
> > **Answer: $\lambda^{2} + 4 \lambda + 15$**
>
>
> ### Question 43-9
> $\mathbf A = \left(\begin{matrix}-10 & 12\\-6 & 8\end{matrix}\right)$. Use diagonalisation to find the $(2, 2)$ entry of $\mathbf A^{8}$. [4]
>
> > [!mine]- Worked answer
> > $\mathbf A = \mathbf P\mathbf D\mathbf P^{-1}$ with $\mathbf D = \mathrm{diag}(-4, 2)$
> > $\mathbf A^{8} = \mathbf P\mathbf D^{8}\mathbf P^{-1} = \left(\begin{matrix}130816 & -130560\\65280 & -65024\end{matrix}\right)$
> > Entry $= -65024$
> > **Answer: $-65024$**
>
>
> ### Question 43-10
> A $3\times3$ matrix has eigenvalues $-5, 5, 4$. Find its determinant. [1]
>
> > [!mine]- Worked answer
> > Determinant = product of the eigenvalues
> > $= -100$
> > **Answer: $-100$**
>
>
> ### Question 43-11
> Find the eigenvalues of $\left(\begin{matrix}4 & -8 & 0\\0 & -4 & 0\\-1 & -17 & 5\end{matrix}\right)$. [3]
>
> > [!mine]- Worked answer
> > $\det(\mathbf A - \lambda\mathbf I) = - \left(\lambda - 5\right) \left(\lambda - 4\right) \left(\lambda + 4\right) = 0$
> > $\lambda = -4, 4, 5$
> > **Answer: $-4, 4, 5$**
>
>
> ### Question 43-12
> Find an eigenvector of $\left(\begin{matrix}4 & -12\\0 & -2\end{matrix}\right)$ for the eigenvalue $\lambda = 4$. (Any non-zero multiple is fine.) [3]
>
> > [!mine]- Worked answer
> > Solve $(\mathbf A - 4\mathbf I)\mathbf v = \mathbf 0$
> > $\mathbf v = \begin{pmatrix}-1 \\ 0\end{pmatrix}$
> > **Answer: $\begin{pmatrix}-1 \\ 0\end{pmatrix}$**
>
>
> ### Question 43-13
> Find the characteristic polynomial $\det(\mathbf A - \lambda\mathbf I)$ of $\mathbf A = \left(\begin{matrix}-4 & 4\\-4 & -4\end{matrix}\right)$, in terms of $\lambda$. [2]
>
> > [!mine]- Worked answer
> > $\lambda^2 - (\text{tr}\,\mathbf A)\lambda + \det\mathbf A$, with tr $= -8$ and det $= 32$
> > $= \lambda^{2} + 8 \lambda + 32$
> > **Answer: $\lambda^{2} + 8 \lambda + 32$**
>
>
> ### Question 43-14
> $\mathbf A = \left(\begin{matrix}-2 & 8\\0 & 2\end{matrix}\right)$. Use diagonalisation to find the $(2, 1)$ entry of $\mathbf A^{3}$. [4]
>
> > [!mine]- Worked answer
> > $\mathbf A = \mathbf P\mathbf D\mathbf P^{-1}$ with $\mathbf D = \mathrm{diag}(-2, 2)$
> > $\mathbf A^{3} = \mathbf P\mathbf D^{3}\mathbf P^{-1} = \left(\begin{matrix}-8 & 32\\0 & 8\end{matrix}\right)$
> > Entry $= 0$
> > **Answer: $0$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
