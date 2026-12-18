---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 29
page: "simple"
tags: ["oc/ch29", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 29"]]})
```

> [!tabs]
> [[29 Source Notes|Source]] **Simple** [[29 Derivations|Proofs]] [[29 Flashcards|Flashcards]] [[29 Practice Questions|Questions]] [[29 Exam Paper|Paper]] [[29 Definitions|Defs]] [[29 Equations|Eqns]] [[28 Simple Notes|◀ 28]] [[30 Simple Notes|30 ▶]]

# 29 · Matrices (simple)

> [!lede]
> Chapter 29 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 29, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 29})
```

> [!oneline] In one sentence
> Multiply rows into columns, the determinant tells you the area scale and whether an inverse exists, and $A^{-1}\mathbf b$ solves linear systems.

## What this chapter is about
A matrix is a rectangular grid of numbers. Matrices give a compact way to handle simultaneous equations and to describe geometric transformations such as rotations, reflections and enlargements.

## The ideas in plain words
### 29.1 Matrix arithmetic
Add matrices of the same size entry by entry. To multiply, take each **row** of the first with each **column** of the second. Order matters: in general $AB \ne BA$. The identity $I$ behaves like the number $1$.

### 29.2 Determinants and inverses
For $\begin{pmatrix}a & b\\ c & d\end{pmatrix}$, $\det = ad - bc$, and the inverse is $\frac{1}{ad - bc}\begin{pmatrix}d & -b\\ -c & a\end{pmatrix}$. If the determinant is $0$ the matrix is **singular** and has no inverse. $(AB)^{-1} = B^{-1}A^{-1}$ (order reverses).

### 29.3 Transformations
The columns of a $2 \times 2$ matrix are where the unit vectors $\binom10$ and $\binom01$ end up. The determinant is the **area scale factor** (negative means orientation is reversed). $BA$ means "do $A$ first, then $B$". Invariant points satisfy $M\mathbf x = \mathbf x$.

### 29.4 Simultaneous equations
Write the system as $M\mathbf x = \mathbf b$; if $M$ is non-singular then $\mathbf x = M^{-1}\mathbf b$, a unique solution. In 3D a singular matrix means the three planes do not meet at a single point: they may form a sheaf, a prism, or have no common point.

## Worked example
> [!example] Solve $2x + y = 5$, $x + 3y = 5$ using matrices
> $M = \begin{pmatrix}2 & 1\\ 1 & 3\end{pmatrix}$, $\det = 5$, $M^{-1} = \frac15\begin{pmatrix}3 & -1\\ -1 & 2\end{pmatrix}$. $\mathbf x = \frac15\begin{pmatrix}15 - 5\\ -5 + 10\end{pmatrix} = \begin{pmatrix}2\\1\end{pmatrix}$.

> [!example] What does $\begin{pmatrix}0 & -1\\ 1 & 0\end{pmatrix}$ do?
> $\binom10 \to \binom01$ and $\binom01 \to \binom{-1}{0}$: a rotation of $90°$ anticlockwise about the origin. Determinant $1$, so areas are unchanged.

## How exams test it
- Find the matrix of a combined transformation and describe it.
- Find $k$ for which a matrix is singular, then interpret the planes geometrically.
- Lines of invariant points and invariant lines.

## Quick summary

### Arithmetic (29.1)
- Row × column; $AB \ne BA$ in general.

### Inverses (29.2)
- [[29 Definitions#Determinant|$\det$]] $= ad - bc$; [[29 Definitions#Singular matrix|singular]] if zero.
- $(AB)^{-1} = B^{-1}A^{-1}$.

### Transformations and systems (29.3–29.4)
- Columns are images of $\mathbf i$, $\mathbf j$; $|\det|$ = area factor.
- $BA$: $A$ first.
- $\det = 0$ ⇒ no unique solution.

### Common mistakes
- $(AB)^{-1} = A^{-1}B^{-1}$.
- Applying $AB$ as "$A$ then $B$".

### Links to related chapters
- [[42 Simple Notes|42 · Linear systems and vector spaces]]: the general theory.
- [[43 Simple Notes|43 · Eigenvalues and diagonalisation]]: invariant directions.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 29})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 29, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
