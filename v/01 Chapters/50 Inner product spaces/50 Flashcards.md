---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 50
page: "flashcards"
tags: ["oc/ch50", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 50"]]})
```

> [!tabs]
> [[50 Source Notes|Source]] [[50 Simple Notes|Simple]] [[50 Derivations|Proofs]] **Flashcards** [[50 Practice Questions|Questions]] [[50 Exam Paper|Paper]] [[50 Definitions|Defs]] [[50 Equations|Eqns]] [[49 Flashcards|◀ 49]] [[51 Flashcards|51 ▶]]

# 50 · Flashcards

> [!lede]
> 60 flashcards for chapter 50. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch50/definitions
Define: Inner product::A symmetric, bilinear, positive definite map $V\times V \to \mathbb R$.
Define: Norm::$\|\mathbf v\| = \sqrt{\langle\mathbf v, \mathbf v\rangle}$.
Define: Orthogonal::Vectors with $\langle\mathbf u, \mathbf v\rangle = 0$.
Define: Orthonormal basis::A basis of mutually orthogonal unit vectors.
Define: Cauchy–Schwarz inequality::$|\langle\mathbf u, \mathbf v\rangle| \le \|\mathbf u\|\|\mathbf v\|$.
Define: Gram–Schmidt process::An algorithm converting a basis into an orthonormal basis.
Define: Orthogonal projection::The closest point to $\mathbf v$ in a subspace $W$.
Define: Self-adjoint operator::An operator with $T^* = T$, e.g. a symmetric matrix.
Define: Spectral theorem::A self-adjoint operator has an orthonormal basis of eigenvectors with real eigenvalues.

## Name the term
#flashcards/oc/ch50/terms
Which term means: A symmetric, bilinear, positive definite map $V\times V \to \mathbb R$.::Inner product
Which term means: $\|\mathbf v\| = \sqrt{\langle\mathbf v, \mathbf v\rangle}$.::Norm
Which term means: Vectors with $\langle\mathbf u, \mathbf v\rangle = 0$.::Orthogonal
Which term means: A basis of mutually orthogonal unit vectors.::Orthonormal basis
Which term means: $|\langle\mathbf u, \mathbf v\rangle| \le \|\mathbf u\|\|\mathbf v\|$.::Cauchy–Schwarz inequality
Which term means: An algorithm converting a basis into an orthonormal basis.::Gram–Schmidt process
Which term means: The closest point to $\mathbf v$ in a subspace $W$.::Orthogonal projection
Which term means: An operator with $T^* = T$, e.g. a symmetric matrix.::Self-adjoint operator
Which term means: A self-adjoint operator has an orthonormal basis of eigenvectors with real eigenvalues.::Spectral theorem

## Equations
#flashcards/oc/ch50/equations
Write the equation for: Cauchy–Schwarz::$|\langle\mathbf u, \mathbf v\rangle| \le \|\mathbf u\|\,\|\mathbf v\|$
In $|\langle\mathbf u, \mathbf v\rangle| \le \|\mathbf u\|\,\|\mathbf v\|$, what does each symbol mean?::equality holds iff $\mathbf u$, $\mathbf v$ are parallel.
When do you use: Cauchy–Schwarz?::Use to bound inner products.
Write the equation for: Gram–Schmidt step::$\mathbf w_k = \mathbf v_k - \sum_{i<k}\langle\mathbf v_k, \mathbf e_i\rangle\mathbf e_i, \qquad \mathbf e_k = \frac{\mathbf w_k}{\|\mathbf w_k\|}$
In $\mathbf w_k = \mathbf v_k - \sum_{i<k}\langle\mathbf v_k, \mathbf e_i\rangle\mathbf e_i, \qquad \mathbf e_k = \frac{\mathbf w_k}{\|\mathbf w_k\|}$, what does each symbol mean?::$\mathbf e_1, \ldots, \mathbf e_{k-1}$ are already orthonormal.
When do you use: Gram–Schmidt step?::Use to orthonormalise.
Write the equation for: Normal equations::$A^TA\hat{\mathbf x} = A^T\mathbf b$
In $A^TA\hat{\mathbf x} = A^T\mathbf b$, what does each symbol mean?::$\hat{\mathbf x}$ minimises $\|A\mathbf x - \mathbf b\|$.
When do you use: Normal equations?::Use for least squares fitting.

## Key facts
#flashcards/oc/ch50/facts
$\langle(1, 2), (3, -1)\rangle$ (dot)?::1.
Are $\sin x$ and $\cos x$ orthogonal on $[0, 2\pi]$?::Yes.
Inverse of an orthogonal matrix?::Its transpose.
Least squares equations?::$A^TA\mathbf x = A^T\mathbf b$.
Eigenvalues of a symmetric matrix are?::Real.
Coordinates in orthonormal basis?::$\langle\mathbf v, \mathbf e_i\rangle$.

## Theorems
#flashcards/oc/ch50/theorems
State the theorem: Cauchy–Schwarz inequality::$\lvert\langle\mathbf u, \mathbf v\rangle\rvert \le \lVert\mathbf u\rVert\,\lVert\mathbf v\rVert$, with equality if and only if $\mathbf u, \mathbf v$ are linearly dependent.
Proof idea: Cauchy–Schwarz inequality::For real $t$, $0 \le \lVert\mathbf u + t\mathbf v\rVert^2 = \lVert\mathbf u\rVert^2 + 2t\langle\mathbf u, \mathbf v\rangle + t^2\lVert\mathbf v\rVert^2$; a quadratic in $t$ that is never negative has discriminant $\le 0$.
State the theorem: Triangle inequality::$\lVert\mathbf u + \mathbf v\rVert \le \lVert\mathbf u\rVert + \lVert\mathbf v\rVert$.
Proof idea: Triangle inequality::Expand $\lVert\mathbf u + \mathbf v\rVert^2$ and bound the cross term with Cauchy–Schwarz: you get $(\lVert\mathbf u\rVert + \lVert\mathbf v\rVert)^2$.
State the theorem: Gram–Schmidt::Any linearly independent list $\mathbf v_1, \dots, \mathbf v_n$ can be replaced by an orthonormal list $\mathbf e_1, \dots, \mathbf e_n$ with the same span at every stage.
Proof idea: Gram–Schmidt::Induction: subtract from $\mathbf v_k$ its projections onto $\mathbf e_1, \dots, \mathbf e_{k-1}$; the result is orthogonal to them and non-zero by independence, so normalise it.
State the theorem: Best approximation::If $W$ is a finite-dimensional subspace, the orthogonal projection $\mathbf p$ of $\mathbf v$ onto $W$ is the unique closest point of $W$ to $\mathbf v$.
Proof idea: Best approximation::For $\mathbf w \in W$, $\mathbf v - \mathbf w = (\mathbf v - \mathbf p) + (\mathbf p - \mathbf w)$ with orthogonal parts, so Pythagoras gives $\lVert\mathbf v - \mathbf w\rVert^2 = \lVert\mathbf v - \mathbf p\rVert^2 + \lVert\mathbf p - \mathbf w\rVert^2$.
State the theorem: Spectral theorem (real symmetric)::A real symmetric matrix has real eigenvalues and an orthonormal basis of eigenvectors, so $A = QDQ^T$ with $Q$ orthogonal.
Proof idea: Spectral theorem (real symmetric)::Eigenvalues are real since $\bar{\mathbf x}^TA\mathbf x$ is real; take one unit eigenvector, note that its orthogonal complement is invariant under $A$, and use induction on the dimension.
State the theorem: Eigenvectors of a self-adjoint map are orthogonal::If $T = T^*$ and $T\mathbf u = \lambda\mathbf u$, $T\mathbf v = \mu\mathbf v$ with $\lambda \ne \mu$, then $\langle\mathbf u, \mathbf v\rangle = 0$.
Proof idea: Eigenvectors of a self-adjoint map are orthogonal::$\lambda\langle\mathbf u, \mathbf v\rangle = \langle T\mathbf u, \mathbf v\rangle = \langle\mathbf u, T\mathbf v\rangle = \mu\langle\mathbf u, \mathbf v\rangle$, and $\lambda \ne \mu$.

## Explain why
#flashcards/oc/ch50/why
Why is the orthogonal projection the closest point in $W$?::For any $\mathbf w \in W$, $\mathbf v - \mathbf w = (\mathbf v - \mathbf p) + (\mathbf p - \mathbf w)$ with the two parts orthogonal, so by Pythagoras $\|\mathbf v - \mathbf w\|^2 \ge \|\mathbf v - \mathbf p\|^2$.
Why do the normal equations give least squares?::The residual $\mathbf b - A\hat{\mathbf x}$ must be orthogonal to the column space, i.e. $A^T(\mathbf b - A\hat{\mathbf x}) = \mathbf 0$.

## True or false
#flashcards/oc/ch50/truefalse
True or false: Orthogonal non-zero vectors are linearly independent.::True. Take inner products with each.
True or false: Every finite-dimensional inner product space has an orthonormal basis.::True. By Gram–Schmidt.
True or false: $\|\mathbf u + \mathbf v\| = \|\mathbf u\| + \|\mathbf v\|$ always.::False. Only when they point the same way.
True or false: Orthogonal matrices have determinant $\pm1$.::True. $\det(Q^TQ) = 1$.

## Quick questions
#flashcards/oc/ch50/mcq
The projection of $(3, 4)$ onto the line spanned by $(1, 0)$ is::$(3, 0)$ ($\langle(3, 4), (1, 0)\rangle(1, 0)$.)
Which is an inner product on $\mathbb R^2$?::$\langle\mathbf u, \mathbf v\rangle = 2u_1v_1 + 3u_2v_2$ (Positive weights keep it positive definite.)

## Cause and effect
#flashcards/oc/ch50/cause
What does this lead to: Basis is orthonormal?::Coordinates are inner products
What does this lead to: Matrix is symmetric?::It is orthogonally diagonalisable
What does this lead to: $Q^TQ = I$?::$Q$ preserves lengths and angles
What does this lead to: $A\mathbf x = \mathbf b$ inconsistent?::Use the normal equations for a best fit

## Common mistakes
#flashcards/oc/ch50/mistakes
What is wrong with: "Projection onto span$\{\mathbf a, \mathbf b\}$ is $\langle\mathbf v, \mathbf a\rangle\mathbf a + \langle\mathbf v, \mathbf b\rangle\mathbf b$ for any $\mathbf a$, $\mathbf b$."::Only if $\mathbf a$, $\mathbf b$ are orthonormal.
What is wrong with: "$\langle\mathbf u, \mathbf v\rangle = 0$ means one of them is $\mathbf 0$."::It means they are orthogonal.

## Sequences
#flashcards/oc/ch50/order
Put in order: Gram–Schmidt on three vectors::Normalise $\mathbf v_1$ to get $\mathbf e_1$ → Subtract the projection of $\mathbf v_2$ onto $\mathbf e_1$ → Normalise to get $\mathbf e_2$ → Subtract projections of $\mathbf v_3$ onto $\mathbf e_1$ and $\mathbf e_2$ → Normalise to get $\mathbf e_3$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
