---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 43
page: "flashcards"
tags: ["oc/ch43", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 43"]]})
```

> [!tabs]
> [[43 Source Notes|Source]] [[43 Simple Notes|Simple]] [[43 Derivations|Proofs]] **Flashcards** [[43 Practice Questions|Questions]] [[43 Exam Paper|Paper]] [[43 Definitions|Defs]] [[43 Equations|Eqns]] [[42 Flashcards|◀ 42]] [[44 Flashcards|44 ▶]]

# 43 · Flashcards

> [!lede]
> 46 flashcards for chapter 43. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch43/definitions
Define: Eigenvector::A non-zero vector $\mathbf v$ with $A\mathbf v = \lambda\mathbf v$.
Define: Eigenvalue::A scalar $\lambda$ for which $A\mathbf v = \lambda\mathbf v$ has a non-zero solution.
Define: Characteristic equation::$\det(A - \lambda I) = 0$.
Define: Trace::The sum of the diagonal entries of a square matrix.
Define: Eigenspace::The subspace of all eigenvectors for $\lambda$, together with $\mathbf 0$.
Define: Diagonalisable::A matrix similar to a diagonal matrix, $P^{-1}AP = D$.
Define: Cayley–Hamilton theorem::Every square matrix satisfies its own characteristic equation.
Define: Orthogonal matrix::A square matrix with $Q^TQ = I$.

## Name the term
#flashcards/oc/ch43/terms
Which term means: A non-zero vector $\mathbf v$ with $A\mathbf v = \lambda\mathbf v$.::Eigenvector
Which term means: A scalar $\lambda$ for which $A\mathbf v = \lambda\mathbf v$ has a non-zero solution.::Eigenvalue
Which term means: $\det(A - \lambda I) = 0$.::Characteristic equation
Which term means: The sum of the diagonal entries of a square matrix.::Trace
Which term means: The subspace of all eigenvectors for $\lambda$, together with $\mathbf 0$.::Eigenspace
Which term means: A matrix similar to a diagonal matrix, $P^{-1}AP = D$.::Diagonalisable
Which term means: Every square matrix satisfies its own characteristic equation.::Cayley–Hamilton theorem
Which term means: A square matrix with $Q^TQ = I$.::Orthogonal matrix

## Equations
#flashcards/oc/ch43/equations
Write the equation for: Eigen equation::$A\mathbf v = \lambda\mathbf v, \qquad \det(A - \lambda I) = 0$
In $A\mathbf v = \lambda\mathbf v, \qquad \det(A - \lambda I) = 0$, what does each symbol mean?::$\mathbf v \ne \mathbf 0$.
When do you use: Eigen equation?::Use to find eigenvalues and eigenvectors.
Write the equation for: $2\times2$ characteristic polynomial::$\lambda^2 - (\operatorname{tr}A)\lambda + \det A = 0$
In $\lambda^2 - (\operatorname{tr}A)\lambda + \det A = 0$, what does each symbol mean?::$A$ is $2\times2$.
When do you use: $2\times2$ characteristic polynomial?::Use as a quick check.
Write the equation for: Diagonalisation::$A = PDP^{-1}, \qquad A^k = PD^kP^{-1}$
In $A = PDP^{-1}, \qquad A^k = PD^kP^{-1}$, what does each symbol mean?::$P$ has eigenvectors as columns.
When do you use: Diagonalisation?::Use for powers of matrices.

## Key facts
#flashcards/oc/ch43/facts
Eigenvalues of $\begin{pmatrix}2 & 0\\0 & 7\end{pmatrix}$?::2 and 7.
Sum of eigenvalues equals?::The trace.
Product of eigenvalues equals?::The determinant.
Is $\begin{pmatrix}1 & 1\\0 & 1\end{pmatrix}$ diagonalisable?::No.
Eigenvalues of a real symmetric matrix?::Real.
$\lambda = 0$ is an eigenvalue iff?::$A$ is singular.

## Explain why
#flashcards/oc/ch43/why
Why does $\det(A - \lambda I) = 0$ give the eigenvalues?::$A\mathbf v = \lambda\mathbf v$ means $(A - \lambda I)\mathbf v = \mathbf 0$ with $\mathbf v \ne \mathbf 0$, which needs $A - \lambda I$ to be singular.
Why does diagonalisation make $A^k$ easy?::$A^k = PDP^{-1}PDP^{-1}\cdots = PD^kP^{-1}$, and $D^k$ just raises each diagonal entry to the $k$th power.

## True or false
#flashcards/oc/ch43/truefalse
True or false: Every matrix has a real eigenvalue.::False. Rotation by $90°$ has eigenvalues $\pm i$.
True or false: Eigenvectors for different eigenvalues are independent.::True. A standard result.
True or false: A matrix with a repeated eigenvalue can't be diagonalised.::False. $I$ has a repeated eigenvalue and is diagonal.
True or false: If $\lambda$ is an eigenvalue of $A$ then $\lambda^2$ is one of $A^2$.::True. $A^2\mathbf v = \lambda^2\mathbf v$.

## Quick questions
#flashcards/oc/ch43/mcq
The eigenvalues of $\begin{pmatrix}3 & 1\\0 & -2\end{pmatrix}$ are::$3$ and $-2$ (Triangular: diagonal entries.)
$A$ is $3\times3$ with eigenvalues $1, 2, 3$. $\det A =$::$6$ (Product of eigenvalues.)

## Cause and effect
#flashcards/oc/ch43/cause
What does this lead to: $\lambda = 0$ is an eigenvalue?::$A$ is singular
What does this lead to: $n$ distinct eigenvalues?::$A$ is diagonalisable
What does this lead to: $A$ is real symmetric?::Orthogonal eigenvectors and real eigenvalues
What does this lead to: Applying Cayley–Hamilton to a $2\times2$ matrix?::$A^2 = (\operatorname{tr}A)A - (\det A)I$

## Common mistakes
#flashcards/oc/ch43/mistakes
What is wrong with: "$P^{-1}AP = D$ with eigenvectors as rows of $P$."::Eigenvectors are the columns of $P$.
What is wrong with: "$\det(A - \lambda) = 0$."::Subtract $\lambda I$, not the scalar $\lambda$.

## Sequences
#flashcards/oc/ch43/order
Put in order: Diagonalising a matrix::Find the characteristic polynomial → Solve for the eigenvalues → Find an eigenvector for each eigenvalue → Check there are $n$ independent eigenvectors → Form $P$ from eigenvectors and $D$ from eigenvalues in the same order

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
