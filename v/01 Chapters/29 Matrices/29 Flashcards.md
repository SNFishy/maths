---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 29
page: "flashcards"
tags: ["oc/ch29", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 29"]]})
```

> [!tabs]
> [[29 Source Notes|Source]] [[29 Simple Notes|Simple]] [[29 Derivations|Proofs]] **Flashcards** [[29 Practice Questions|Questions]] [[29 Exam Paper|Paper]] [[29 Definitions|Defs]] [[29 Equations|Eqns]] [[28 Flashcards|◀ 28]] [[30 Flashcards|30 ▶]]

# 29 · Flashcards

> [!lede]
> 44 flashcards for chapter 29. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch29/definitions
Define: Matrix::A rectangular array of numbers.
Define: Identity matrix::The square matrix $I$ with 1s on the diagonal and 0s elsewhere.
Define: Determinant::A number $\det A$ measuring the scale factor of the transformation $A$; for $2\times2$, $ad - bc$.
Define: Inverse matrix::$A^{-1}$ with $AA^{-1} = A^{-1}A = I$.
Define: Singular matrix::A square matrix with determinant 0, which has no inverse.
Define: Invariant point::A point mapped to itself by a transformation.
Define: Invariant line::A line mapped onto itself by a transformation.

## Name the term
#flashcards/oc/ch29/terms
Which term means: A rectangular array of numbers.::Matrix
Which term means: The square matrix $I$ with 1s on the diagonal and 0s elsewhere.::Identity matrix
Which term means: A number $\det A$ measuring the scale factor of the transformation $A$; for $2\times2$, $ad - bc$.::Determinant
Which term means: $A^{-1}$ with $AA^{-1} = A^{-1}A = I$.::Inverse matrix
Which term means: A square matrix with determinant 0, which has no inverse.::Singular matrix
Which term means: A point mapped to itself by a transformation.::Invariant point
Which term means: A line mapped onto itself by a transformation.::Invariant line

## Equations
#flashcards/oc/ch29/equations
Write the equation for: $2\times2$ inverse::$\begin{pmatrix}a & b\\c & d\end{pmatrix}^{-1} = \frac{1}{ad - bc}\begin{pmatrix}d & -b\\-c & a\end{pmatrix}$
In $\begin{pmatrix}a & b\\c & d\end{pmatrix}^{-1} = \frac{1}{ad - bc}\begin{pmatrix}d & -b\\-c & a\end{pmatrix}$, what does each symbol mean?::$ad - bc \ne 0$.
When do you use: $2\times2$ inverse?::Use to invert $2\times2$ matrices.
Write the equation for: Inverse of a product::$(AB)^{-1} = B^{-1}A^{-1}$
In $(AB)^{-1} = B^{-1}A^{-1}$, what does each symbol mean?::$A$, $B$ are non-singular.
When do you use: Inverse of a product?::Use to undo composite transformations.
Write the equation for: Rotation matrix::$R_\theta = \begin{pmatrix}\cos\theta & -\sin\theta\\\sin\theta & \cos\theta\end{pmatrix}$
In $R_\theta = \begin{pmatrix}\cos\theta & -\sin\theta\\\sin\theta & \cos\theta\end{pmatrix}$, what does each symbol mean?::$\theta$ is anticlockwise about the origin.
When do you use: Rotation matrix?::Use for rotations.

## Key facts
#flashcards/oc/ch29/facts
$\det\begin{pmatrix}3 & 2\\1 & 4\end{pmatrix}$?::10.
Size of $AB$ if $A$ is $2\times3$ and $B$ is $3\times4$?::$2\times4$.
Area factor of a matrix?::$|\det|$.
Matrix for reflection in the $x$-axis?::$\begin{pmatrix}1 & 0\\0 & -1\end{pmatrix}$.
$\det(AB)$?::$\det A\det B$.
$BA$ applied to $\mathbf x$: which first?::$A$.

## Explain why
#flashcards/oc/ch29/why
Why does $(AB)^{-1} = B^{-1}A^{-1}$?::To undo "$B$ then $A$" you must undo $A$ first, then $B$: like taking off shoes before socks. Check: $ABB^{-1}A^{-1} = I$.
Why does $\det = 0$ mean no inverse?::The transformation squashes the plane onto a line or point, losing information, so it cannot be reversed.

## True or false
#flashcards/oc/ch29/truefalse
True or false: $AB = BA$ for all square matrices.::False. Matrix multiplication isn't commutative.
True or false: A rotation matrix has determinant 1.::True. $\cos^2\theta + \sin^2\theta$.
True or false: A reflection has determinant $-1$.::True. It reverses orientation, preserving area.
True or false: If $\det A = 0$ then $A\mathbf x = \mathbf b$ has no solutions.::False. It has none or infinitely many.

## Quick questions
#flashcards/oc/ch29/mcq
$\begin{pmatrix}1 & 2\\3 & 4\end{pmatrix}\begin{pmatrix}0 & 1\\1 & 0\end{pmatrix} =$::$\begin{pmatrix}2 & 1\\4 & 3\end{pmatrix}$ (Right-multiplying by this swaps columns.)
For which $k$ is $\begin{pmatrix}k & 2\\3 & 6\end{pmatrix}$ singular?::$1$ ($6k - 6 = 0$.)

## Cause and effect
#flashcards/oc/ch29/cause
What does this lead to: $\det M < 0$?::The transformation reverses orientation
What does this lead to: $\det M = 0$?::$M$ has no inverse
What does this lead to: Applying $A$ then $B$?::The single matrix is $BA$
What does this lead to: $|\det M| = 3$?::Areas are tripled

## Common mistakes
#flashcards/oc/ch29/mistakes
What is wrong with: "$\det(2A) = 2\det A$ for a $2\times2$ matrix."::Each row scales: $\det(2A) = 4\det A$.
What is wrong with: "$A^{-1} = \frac{1}{\det A}\begin{pmatrix}a & b\\c & d\end{pmatrix}$."::Swap $a$, $d$ and negate $b$, $c$.

## Sequences
#flashcards/oc/ch29/order
Put in order: Inverting a $3\times3$ matrix::Find the determinant and check it is non-zero → Find the matrix of minors → Apply the sign pattern to get cofactors → Transpose to get the adjugate → Divide by the determinant

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
