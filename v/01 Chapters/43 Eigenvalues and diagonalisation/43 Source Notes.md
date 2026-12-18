---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 43
page: "source"
tags: ["oc/ch43", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 43"]]})
```

> [!tabs]
> **Source** [[43 Simple Notes|Simple]] [[43 Derivations|Proofs]] [[43 Flashcards|Flashcards]] [[43 Practice Questions|Questions]] [[43 Exam Paper|Paper]] [[43 Definitions|Defs]] [[43 Equations|Eqns]] [[42 Source Notes|◀ 42]] [[44 Source Notes|44 ▶]]

# 43 · Eigenvalues and diagonalisation

> [!lede]
> The full notes for chapter 43, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 43 · Source Notes
> Written for this site from the OCR A-level Further Mathematics specification (H245) and standard first-year linear algebra courses, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 43, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 43})
```

## Contents
[[#43.1 Eigenvalues and eigenvectors|43.1]] · [[#43.2 Useful facts|43.2]] · [[#43.3 Diagonalisation|43.3]] · [[#43.4 Symmetric matrices|43.4]] · [[#43.5 Cayley–Hamilton and applications|43.5]]

## 43.1 Eigenvalues and eigenvectors

> [!sec]- Read 43.1
> $\mathbf v \ne \mathbf 0$ is an **eigenvector** of $A$ with **eigenvalue** $\lambda$ if $A\mathbf v = \lambda\mathbf v$. Then $(A - \lambda I)\mathbf v = \mathbf 0$ has a non-zero solution, so $\det(A - \lambda I) = 0$, the **characteristic equation**. Each eigenvector is found by solving $(A - \lambda I)\mathbf v = \mathbf 0$.
>
> > [!example] $A = \begin{pmatrix}4 & 1\\2 & 3\end{pmatrix}$
> > $\lambda^2 - 7\lambda + 10 = 0$, $\lambda = 2, 5$. For $\lambda = 5$: $\mathbf v = (1, 1)$; for $\lambda = 2$: $\mathbf v = (1, -2)$.
>
> $A\mathbf v = \lambda\mathbf v$ with $\mathbf v \ne \mathbf 0$ means $A$ just stretches $\mathbf v$. Find eigenvalues from $\det(A - \lambda I) = 0$ (the **characteristic polynomial**), then eigenvectors by solving $(A - \lambda I)\mathbf v = \mathbf 0$.
>
> > [!example] $A = \begin{pmatrix}4 & 1\\2 & 3\end{pmatrix}$
> > $(4 - \lambda)(3 - \lambda) - 2 = \lambda^2 - 7\lambda + 10 = 0$, $\lambda = 2, 5$. For $5$: $\begin{pmatrix}-1 & 1\\2 & -2\end{pmatrix}\mathbf v = 0$, $\mathbf v = (1, 1)$. For $2$: $\begin{pmatrix}2 & 1\\2 & 1\end{pmatrix}\mathbf v = 0$, $\mathbf v = (1, -2)$.


## 43.2 Useful facts

> [!sec]- Read 43.2
> The sum of the eigenvalues is the **trace** and the product is the **determinant**. Triangular matrices have their diagonal entries as eigenvalues. Eigenvectors for distinct eigenvalues are linearly independent. **Algebraic multiplicity** is the multiplicity as a root; **geometric multiplicity** is the dimension of the eigenspace, and is at most the algebraic one.
>
> Sum of eigenvalues = trace, product = determinant (check your answers with these). Eigenvectors for distinct eigenvalues are independent. Triangular matrices have their eigenvalues on the diagonal. $A$ is invertible iff $0$ is not an eigenvalue, and $A^{-1}$ has eigenvalues $\frac1\lambda$; $A^k$ has $\lambda^k$.


## 43.3 Diagonalisation

> [!sec]- Read 43.3
> If $A$ ($n\times n$) has $n$ independent eigenvectors, put them as columns of $P$: then $P^{-1}AP = D = \operatorname{diag}(\lambda_1, \ldots, \lambda_n)$. Then $A^k = PD^kP^{-1}$. A matrix fails to be diagonalisable exactly when some geometric multiplicity is less than the algebraic one, e.g. $\begin{pmatrix}1 & 1\\0 & 1\end{pmatrix}$.
>
> If $A$ has $n$ independent eigenvectors, put them as the columns of $P$: then $P^{-1}AP = D$ (diagonal), so $A^k = PD^kP^{-1}$. A matrix fails to be diagonalisable when a repeated eigenvalue has too few eigenvectors, like $\begin{pmatrix}1 & 1\\0 & 1\end{pmatrix}$.
>
> > [!example] $A^n$ for the matrix in 43.1
> > $P = \begin{pmatrix}1 & 1\\1 & -2\end{pmatrix}$, $D = \operatorname{diag}(5, 2)$, $P^{-1} = \frac13\begin{pmatrix}2 & 1\\1 & -1\end{pmatrix}$. $A^n = \frac13\begin{pmatrix}2\cdot5^n + 2^n & 5^n - 2^n\\2\cdot5^n - 2^{n+1} & 5^n + 2^{n+1}\end{pmatrix}$. Check $n = 1$: $\frac13\begin{pmatrix}12 & 3\\6 & 9\end{pmatrix} = A$ ✓.


## 43.4 Symmetric matrices

> [!sec]- Read 43.4
> A real **symmetric** matrix has real eigenvalues and orthogonal eigenvectors for distinct eigenvalues, so it can be **orthogonally diagonalised**: $A = QDQ^T$ with $Q^TQ = I$. Used for quadratic forms and principal axes.
>
> A real symmetric matrix has real eigenvalues and an **orthonormal** basis of eigenvectors, so $A = QDQ^T$ with $Q$ orthogonal. This diagonalises quadratic forms: $\mathbf x^TA\mathbf x = \sum\lambda_iy_i^2$ in rotated coordinates, so the signs of the eigenvalues decide whether the form is positive definite.
>
> > [!example] Classify $5x^2 + 4xy + 2y^2 = 6$
> > Matrix $\begin{pmatrix}5 & 2\\2 & 2\end{pmatrix}$, eigenvalues $6$ and $1$. In rotated axes $6u^2 + v^2 = 6$: an ellipse with semi-axes $1$ and $\sqrt6$.


## 43.5 Cayley–Hamilton and applications

> [!sec]- Read 43.5
> **Cayley–Hamilton**: every matrix satisfies its own characteristic equation, giving $A^{-1}$ and powers. Applications: Markov chains (eigenvalue 1), systems $\dot{\mathbf x} = A\mathbf x$ with solutions $\sum c_ie^{\lambda_it}\mathbf v_i$, Fibonacci numbers via $\begin{pmatrix}1 & 1\\1 & 0\end{pmatrix}^n$.
>
> **Cayley–Hamilton**: every matrix satisfies its own characteristic equation. For $A$ in 43.1, $A^2 - 7A + 10I = 0$, so $A^2 = 7A - 10I$ and $A^{-1} = \frac{1}{10}(7I - A)$.
>
> > [!example] Fibonacci numbers
> > $\begin{pmatrix}F_{n+1}\\F_n\end{pmatrix} = \begin{pmatrix}1 & 1\\1 & 0\end{pmatrix}^n\begin{pmatrix}1\\0\end{pmatrix}$. Eigenvalues $\varphi = \frac{1 + \sqrt5}2$ and $\psi = \frac{1 - \sqrt5}{2}$; diagonalising gives Binet's formula $F_n = \frac{\varphi^n - \psi^n}{\sqrt5}$.

## Key Terms

[[43 Definitions#Eigenvector|eigenvector]], [[43 Definitions#Eigenvalue|eigenvalue]], [[43 Definitions#Characteristic equation|characteristic equation]], [[43 Definitions#Trace|trace]], [[43 Definitions#Eigenspace|eigenspace]], [[43 Definitions#Diagonalisable|diagonalisable]], [[43 Definitions#Cayley–Hamilton theorem|cayley–hamilton theorem]], [[43 Definitions#Orthogonal matrix|orthogonal matrix]]

## Summary

Eigenvectors are directions a matrix only stretches; find them from the characteristic polynomial and use them to diagonalise, take powers and solve systems.

---
Worked problems are in [[43 Practice Questions]] and the chapter paper is [[43 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 43})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 43, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
