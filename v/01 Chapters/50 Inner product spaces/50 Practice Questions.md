---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 50
page: "questions"
tags: ["oc/ch50", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 50"]]})
```

> [!tabs]
> [[50 Source Notes|Source]] [[50 Simple Notes|Simple]] [[50 Derivations|Proofs]] [[50 Flashcards|Flashcards]] **Questions** [[50 Exam Paper|Paper]] [[50 Definitions|Defs]] [[50 Equations|Eqns]] [[49 Practice Questions|◀ 49]] [[51 Practice Questions|51 ▶]]

# 50 · Practice Questions

> [!lede]
> 21 questions for chapter 50

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 50})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 50-1
> Find the least squares line $y = a + bx$ through $(0, 1)$, $(1, 2)$, $(2, 2)$. [4]
>
> > [!mine]- Mark scheme
> > - $A^TA = \begin{pmatrix}3 & 3\\3 & 5\end{pmatrix}$, $A^T\mathbf b = \begin{pmatrix}5\\6\end{pmatrix}$ ✓
> > - solve $3a + 3b = 5$, $3a + 5b = 6$ ✓
> > - $b = \frac12$ ✓
> > - $a = \frac76$ ✓
>
>
> ### Question 50-2
> Why is the orthogonal projection the closest point in $W$? [2]
>
> > [!mine]- Model answer
> > For any $\mathbf w \in W$, $\mathbf v - \mathbf w = (\mathbf v - \mathbf p) + (\mathbf p - \mathbf w)$ with the two parts orthogonal, so by Pythagoras $\|\mathbf v - \mathbf w\|^2 \ge \|\mathbf v - \mathbf p\|^2$.
>
>
> ### Question 50-3
> Why do the normal equations give least squares? [2]
>
> > [!mine]- Model answer
> > The residual $\mathbf b - A\hat{\mathbf x}$ must be orthogonal to the column space, i.e. $A^T(\mathbf b - A\hat{\mathbf x}) = \mathbf 0$.
>
>
> ### Question 50-4
> True or false? Orthogonal non-zero vectors are linearly independent. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Take inner products with each.
>
>
> ### Question 50-5
> True or false? Every finite-dimensional inner product space has an orthonormal basis. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** By Gram–Schmidt.
>
>
> ### Question 50-6
> True or false? $\|\mathbf u + \mathbf v\| = \|\mathbf u\| + \|\mathbf v\|$ always. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Only when they point the same way.
>
>
> ### Question 50-7
> True or false? Orthogonal matrices have determinant $\pm1$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $\det(Q^TQ) = 1$.
>
>
> ### Question 50-8
> Find $\langle \mathbf u, \mathbf v\rangle$ for $\mathbf u = (2, -3, -3, -4)$ and $\mathbf v = (2, -4, 1, 0)$ (standard inner product). [1]
>
> > [!mine]- Worked answer
> > $\sum u_iv_i = 13$
> > **Answer: $13$**
>
>
> ### Question 50-9
> Find the orthogonal projection of $\begin{pmatrix}-2 \\ -3 \\ -4\end{pmatrix}$ onto $\begin{pmatrix}-2 \\ 2 \\ -1\end{pmatrix}$. (Type three components.) [3]
>
> > [!mine]- Worked answer
> > $\mathrm{proj}_{\mathbf u}\mathbf v = \dfrac{\mathbf v\cdot\mathbf u}{\mathbf u\cdot\mathbf u}\mathbf u$
> > $= \begin{pmatrix}- \frac{4}{9} \\ \frac{4}{9} \\ - \frac{2}{9}\end{pmatrix}$
> > **Answer: $\begin{pmatrix}- \frac{4}{9} \\ \frac{4}{9} \\ - \frac{2}{9}\end{pmatrix}$**
>
>
> ### Question 50-10
> Apply Gram–Schmidt to $\mathbf v_1 = \begin{pmatrix}-1 \\ -2 \\ -1\end{pmatrix}$, $\mathbf v_2 = \begin{pmatrix}-1 \\ -1 \\ -2\end{pmatrix}$. Find the second orthogonal vector $\mathbf w_2$ (before normalising; any non-zero multiple is fine). [3]
>
> > [!mine]- Worked answer
> > $\mathbf w_2 = \mathbf v_2 - \dfrac{\langle\mathbf v_2, \mathbf v_1\rangle}{\langle\mathbf v_1, \mathbf v_1\rangle}\mathbf v_1$
> > $= \begin{pmatrix}- \frac{1}{6} \\ \frac{2}{3} \\ - \frac{7}{6}\end{pmatrix}$
> > **Answer: $\begin{pmatrix}- \frac{1}{6} \\ \frac{2}{3} \\ - \frac{7}{6}\end{pmatrix}$**
>
>
> ### Question 50-11
> Find the gradient of the least-squares line through the points $(0, -2)$, $(2, 4)$, $(3, 4)$, $(8, 16)$, $(9, 16)$. Give 3 s.f. [4]
>
> > [!mine]- Worked answer
> > Normal equations $\mathbf A^T\mathbf A\boldsymbol\beta = \mathbf A^T\mathbf y$
> > $b = \dfrac{n\sum xy - \sum x\sum y}{n\sum x^2 - (\sum x)^2} = 2.04$
> > **Answer: $2.04$**
>
>
> ### Question 50-12
> $W$ is a subspace of $\mathbb R^{6}$ with $\dim W = 1$. Find $\dim W^\perp$. [1]
>
> > [!mine]- Worked answer
> > $\dim W + \dim W^\perp = n$
> > $= 5$
> > **Answer: $5$**
>
>
> ### Question 50-13
> Find $\langle \mathbf u, \mathbf v\rangle$ for $\mathbf u = (-2, -3, 0, 4)$ and $\mathbf v = (-2, 3, 2, 3)$ (standard inner product). [1]
>
> > [!mine]- Worked answer
> > $\sum u_iv_i = 7$
> > **Answer: $7$**
>
>
> ### Question 50-14
> Find the orthogonal projection of $\begin{pmatrix}3 \\ -4 \\ -1\end{pmatrix}$ onto $\begin{pmatrix}-2 \\ -2 \\ -1\end{pmatrix}$. (Type three components.) [3]
>
> > [!mine]- Worked answer
> > $\mathrm{proj}_{\mathbf u}\mathbf v = \dfrac{\mathbf v\cdot\mathbf u}{\mathbf u\cdot\mathbf u}\mathbf u$
> > $= \begin{pmatrix}- \frac{2}{3} \\ - \frac{2}{3} \\ - \frac{1}{3}\end{pmatrix}$
> > **Answer: $\begin{pmatrix}- \frac{2}{3} \\ - \frac{2}{3} \\ - \frac{1}{3}\end{pmatrix}$**
>
>
> ### Question 50-15
> Apply Gram–Schmidt to $\mathbf v_1 = \begin{pmatrix}0 \\ 0 \\ 2\end{pmatrix}$, $\mathbf v_2 = \begin{pmatrix}3 \\ -3 \\ 0\end{pmatrix}$. Find the second orthogonal vector $\mathbf w_2$ (before normalising; any non-zero multiple is fine). [3]
>
> > [!mine]- Worked answer
> > $\mathbf w_2 = \mathbf v_2 - \dfrac{\langle\mathbf v_2, \mathbf v_1\rangle}{\langle\mathbf v_1, \mathbf v_1\rangle}\mathbf v_1$
> > $= \begin{pmatrix}3 \\ -3 \\ 0\end{pmatrix}$
> > **Answer: $\begin{pmatrix}3 \\ -3 \\ 0\end{pmatrix}$**
>
>
> ### Question 50-16
> Find the gradient of the least-squares line through the points $(0, 3)$, $(1, 5)$, $(5, 19)$, $(8, 28)$. Give 3 s.f. [4]
>
> > [!mine]- Worked answer
> > Normal equations $\mathbf A^T\mathbf A\boldsymbol\beta = \mathbf A^T\mathbf y$
> > $b = \dfrac{n\sum xy - \sum x\sum y}{n\sum x^2 - (\sum x)^2} = 3.21$
> > **Answer: $3.21$**
>
>
> ### Question 50-17
> $W$ is a subspace of $\mathbb R^{4}$ with $\dim W = 2$. Find $\dim W^\perp$. [1]
>
> > [!mine]- Worked answer
> > $\dim W + \dim W^\perp = n$
> > $= 2$
> > **Answer: $2$**
>
>
> ### Question 50-18
> Find $\langle \mathbf u, \mathbf v\rangle$ for $\mathbf u = (-3, 4, 3, 2)$ and $\mathbf v = (0, -2, -3, -4)$ (standard inner product). [1]
>
> > [!mine]- Worked answer
> > $\sum u_iv_i = -25$
> > **Answer: $-25$**
>
>
> ### Question 50-19
> Find the orthogonal projection of $\begin{pmatrix}1 \\ -4 \\ 3\end{pmatrix}$ onto $\begin{pmatrix}0 \\ 2 \\ -1\end{pmatrix}$. (Type three components.) [3]
>
> > [!mine]- Worked answer
> > $\mathrm{proj}_{\mathbf u}\mathbf v = \dfrac{\mathbf v\cdot\mathbf u}{\mathbf u\cdot\mathbf u}\mathbf u$
> > $= \begin{pmatrix}0 \\ - \frac{22}{5} \\ \frac{11}{5}\end{pmatrix}$
> > **Answer: $\begin{pmatrix}0 \\ - \frac{22}{5} \\ \frac{11}{5}\end{pmatrix}$**
>
>
> ### Question 50-20
> Apply Gram–Schmidt to $\mathbf v_1 = \begin{pmatrix}-2 \\ 0 \\ 2\end{pmatrix}$, $\mathbf v_2 = \begin{pmatrix}1 \\ -2 \\ 2\end{pmatrix}$. Find the second orthogonal vector $\mathbf w_2$ (before normalising; any non-zero multiple is fine). [3]
>
> > [!mine]- Worked answer
> > $\mathbf w_2 = \mathbf v_2 - \dfrac{\langle\mathbf v_2, \mathbf v_1\rangle}{\langle\mathbf v_1, \mathbf v_1\rangle}\mathbf v_1$
> > $= \begin{pmatrix}\frac{3}{2} \\ -2 \\ \frac{3}{2}\end{pmatrix}$
> > **Answer: $\begin{pmatrix}\frac{3}{2} \\ -2 \\ \frac{3}{2}\end{pmatrix}$**
>
>
> ### Question 50-21
> Find the gradient of the least-squares line through the points $(2, 8)$, $(3, 9)$, $(7, 16)$, $(8, 19)$. Give 3 s.f. [4]
>
> > [!mine]- Worked answer
> > Normal equations $\mathbf A^T\mathbf A\boldsymbol\beta = \mathbf A^T\mathbf y$
> > $b = \dfrac{n\sum xy - \sum x\sum y}{n\sum x^2 - (\sum x)^2} = 1.81$
> > **Answer: $1.81$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
