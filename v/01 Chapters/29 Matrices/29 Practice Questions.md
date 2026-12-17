---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 29
page: "questions"
tags: ["oc/ch29", "oc/questions"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 29"]]})
```

> [!tabs]
> [[29 Source Notes|Source]] [[29 Simple Notes|Simple]] [[29 Derivations|Proofs]] [[29 Flashcards|Flashcards]] **Questions** [[29 Exam Paper|Paper]] [[29 Definitions|Defs]] [[29 Equations|Eqns]] [[28 Practice Questions|◀ 28]] [[30 Practice Questions|30 ▶]]

# 29 · Practice Questions

> [!lede]
> 14 questions for chapter 29

> [!about]- How this page works
> 0 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 29})
```

> [!list]- Show all 14 questions as one long list (for searching or printing)
> ### Question 29-1
> Find $\mathbf{AB}$ where $\mathbf{A} = \left(\begin{matrix}0 & -5\\-1 & -5\end{matrix}\right)$ and $\mathbf{B} = \left(\begin{matrix}-2 & -5\\-2 & -3\end{matrix}\right)$. (Type rows like 1 2; 3 4.) [2]
>
> > [!mine]- Worked answer
> > Row of $\mathbf A$ times column of $\mathbf B$.
> > $= \left(\begin{matrix}10 & 15\\12 & 20\end{matrix}\right)$
> > **Answer: $\left(\begin{matrix}10 & 15\\12 & 20\end{matrix}\right)$**
>
>
> ### Question 29-2
> Find the determinant of $\left(\begin{matrix}2 & -1 & 4\\0 & 3 & 3\\-3 & 3 & -3\end{matrix}\right)$. [3]
>
> > [!mine]- Worked answer
> > Expand along the first row.
> > $= 9$
> > **Answer: $9$**
>
>
> ### Question 29-3
> Find the inverse of $\left(\begin{matrix}3 & 3\\-2 & 2\end{matrix}\right)$. (Type rows like 1 2; 3 4; fractions are fine.) [3]
>
> > [!mine]- Worked answer
> > $\det = 12$
> > Swap the leading diagonal, negate the other, divide by the determinant.
> > $= \left(\begin{matrix}\frac{1}{6} & - \frac{1}{4}\\\frac{1}{6} & \frac{1}{4}\end{matrix}\right)$
> > **Answer: $\left(\begin{matrix}\frac{1}{6} & - \frac{1}{4}\\\frac{1}{6} & \frac{1}{4}\end{matrix}\right)$**
>
>
> ### Question 29-4
> Find $k$ such that $\begin{pmatrix} -4 & -6 \\ 4 & k \end{pmatrix}$ is singular. [2]
>
> > [!mine]- Worked answer
> > $\det = -4k - (-6)(4) = 0$
> > $k = 6$
> > **Answer: $6$**
>
>
> ### Question 29-5
> Write down the matrix for an enlargement, scale factor $3$, centre the origin. [2]
>
> > [!mine]- Worked answer
> > Find the images of $(1, 0)$ and $(0, 1)$; they are the columns.
> > $= \left(\begin{matrix}3 & 0\\0 & 3\end{matrix}\right)$
> > **Answer: $\left(\begin{matrix}3 & 0\\0 & 3\end{matrix}\right)$**
>
>
> ### Question 29-6
> Solve $\;x - 3 y - 2 z = -2,\ - 2 y + z = -4,\ y - 2 z = 5$. Give $(x, y, z)$. [4]
>
> > [!mine]- Worked answer
> > Write as $\mathbf{A}\mathbf{x} = \mathbf{b}$ with $\det\mathbf{A} = 3 \ne 0$
> > $\mathbf{x} = \mathbf{A}^{-1}\mathbf{b}$
> > $(-3, 1, -2)$
> > **Answer: $(-3, 1, -2)$**
>
>
> ### Question 29-7
> Find $\mathbf{AB}$ where $\mathbf{A} = \left(\begin{matrix}-5 & 3\\-4 & -3\end{matrix}\right)$ and $\mathbf{B} = \left(\begin{matrix}-3 & 4\\-5 & 0\end{matrix}\right)$. (Type rows like 1 2; 3 4.) [2]
>
> > [!mine]- Worked answer
> > Row of $\mathbf A$ times column of $\mathbf B$.
> > $= \left(\begin{matrix}0 & -20\\27 & -16\end{matrix}\right)$
> > **Answer: $\left(\begin{matrix}0 & -20\\27 & -16\end{matrix}\right)$**
>
>
> ### Question 29-8
> Find the determinant of $\left(\begin{matrix}4 & 4 & -1\\-4 & -4 & -2\\2 & 2 & -3\end{matrix}\right)$. [3]
>
> > [!mine]- Worked answer
> > Expand along the first row.
> > $= 0$
> > **Answer: $0$**
>
>
> ### Question 29-9
> Find the inverse of $\left(\begin{matrix}-3 & -4\\-2 & -4\end{matrix}\right)$. (Type rows like 1 2; 3 4; fractions are fine.) [3]
>
> > [!mine]- Worked answer
> > $\det = 4$
> > Swap the leading diagonal, negate the other, divide by the determinant.
> > $= \left(\begin{matrix}-1 & 1\\\frac{1}{2} & - \frac{3}{4}\end{matrix}\right)$
> > **Answer: $\left(\begin{matrix}-1 & 1\\\frac{1}{2} & - \frac{3}{4}\end{matrix}\right)$**
>
>
> ### Question 29-10
> Find $k$ such that $\begin{pmatrix} -6 & -5 \\ -6 & k \end{pmatrix}$ is singular. [2]
>
> > [!mine]- Worked answer
> > $\det = -6k - (-5)(-6) = 0$
> > $k = -5$
> > **Answer: $-5$**
>
>
> ### Question 29-11
> Write down the matrix for an enlargement, scale factor $3$, centre the origin. [2]
>
> > [!mine]- Worked answer
> > Find the images of $(1, 0)$ and $(0, 1)$; they are the columns.
> > $= \left(\begin{matrix}3 & 0\\0 & 3\end{matrix}\right)$
> > **Answer: $\left(\begin{matrix}3 & 0\\0 & 3\end{matrix}\right)$**
>
>
> ### Question 29-12
> Solve $\;2 x + y = 3,\ x + y + 3 z = 8,\ 2 x + y + 2 z = 7$. Give $(x, y, z)$. [4]
>
> > [!mine]- Worked answer
> > Write as $\mathbf{A}\mathbf{x} = \mathbf{b}$ with $\det\mathbf{A} = 2 \ne 0$
> > $\mathbf{x} = \mathbf{A}^{-1}\mathbf{b}$
> > $(1, 1, 2)$
> > **Answer: $(1, 1, 2)$**
>
>
> ### Question 29-13
> Find $\mathbf{AB}$ where $\mathbf{A} = \left(\begin{matrix}4 & -2\\0 & 1\end{matrix}\right)$ and $\mathbf{B} = \left(\begin{matrix}2 & -3\\4 & 5\end{matrix}\right)$. (Type rows like 1 2; 3 4.) [2]
>
> > [!mine]- Worked answer
> > Row of $\mathbf A$ times column of $\mathbf B$.
> > $= \left(\begin{matrix}0 & -22\\4 & 5\end{matrix}\right)$
> > **Answer: $\left(\begin{matrix}0 & -22\\4 & 5\end{matrix}\right)$**
>
>
> ### Question 29-14
> Find the determinant of $\left(\begin{matrix}4 & 2 & -3\\-3 & -3 & 0\\2 & 4 & 3\end{matrix}\right)$. [3]
>
> > [!mine]- Worked answer
> > Expand along the first row.
> > $= 0$
> > **Answer: $0$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
