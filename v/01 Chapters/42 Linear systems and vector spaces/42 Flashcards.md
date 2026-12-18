---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 42
page: "flashcards"
tags: ["oc/ch42", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> [[42 Source Notes|Source]] [[42 Simple Notes|Simple]] [[42 Derivations|Proofs]] **Flashcards** [[42 Practice Questions|Questions]] [[42 Exam Paper|Paper]] [[42 Definitions|Defs]] [[42 Equations|Eqns]] [[41 Flashcards|◀ 41]] [[43 Flashcards|43 ▶]]

# 42 · Flashcards

> [!lede]
> 48 flashcards for chapter 42. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch42/definitions
Define: Row echelon form::A matrix where each leading entry is to the right of the one above and zero rows are at the bottom.
Define: Reduced row echelon form::Row echelon form with leading 1s and zeros above and below each pivot.
Define: Vector space::A set closed under addition and scalar multiplication satisfying the vector space axioms.
Define: Subspace::A non-empty subset of a vector space closed under addition and scalar multiplication.
Define: Linearly independent::Vectors where the only combination giving $\mathbf 0$ has all coefficients zero.
Define: Span::The set of all linear combinations of given vectors.
Define: Basis::A linearly independent spanning set.
Define: Dimension::The number of vectors in any basis.
Define: Rank–nullity theorem::$\dim V = \operatorname{rank}T + \dim\ker T$ for linear $T: V \to W$.

## Name the term
#flashcards/oc/ch42/terms
Which term means: A matrix where each leading entry is to the right of the one above and zero rows are at the bottom.::Row echelon form
Which term means: Row echelon form with leading 1s and zeros above and below each pivot.::Reduced row echelon form
Which term means: A set closed under addition and scalar multiplication satisfying the vector space axioms.::Vector space
Which term means: A non-empty subset of a vector space closed under addition and scalar multiplication.::Subspace
Which term means: Vectors where the only combination giving $\mathbf 0$ has all coefficients zero.::Linearly independent
Which term means: The set of all linear combinations of given vectors.::Span
Which term means: A linearly independent spanning set.::Basis
Which term means: The number of vectors in any basis.::Dimension
Which term means: $\dim V = \operatorname{rank}T + \dim\ker T$ for linear $T: V \to W$.::Rank–nullity theorem

## Equations
#flashcards/oc/ch42/equations
Write the equation for: Rank–nullity theorem::$\dim V = \operatorname{rank}(T) + \operatorname{nullity}(T)$
In $\dim V = \operatorname{rank}(T) + \operatorname{nullity}(T)$, what does each symbol mean?::$T: V \to W$ is linear and $V$ finite-dimensional.
When do you use: Rank–nullity theorem?::Use to find dimensions of kernels and images.
Write the equation for: Linear map conditions::$T(\lambda\mathbf u + \mu\mathbf v) = \lambda T(\mathbf u) + \mu T(\mathbf v)$
In $T(\lambda\mathbf u + \mu\mathbf v) = \lambda T(\mathbf u) + \mu T(\mathbf v)$, what does each symbol mean?::$\lambda, \mu$ are scalars.
When do you use: Linear map conditions?::Use to check linearity.
Write the equation for: General solution::$\mathbf x = \mathbf x_p + \mathbf n, \quad \mathbf n \in \ker A$
In $\mathbf x = \mathbf x_p + \mathbf n, \quad \mathbf n \in \ker A$, what does each symbol mean?::$A\mathbf x_p = \mathbf b$.
When do you use: General solution?::Use to describe all solutions of a linear system.

## Key facts
#flashcards/oc/ch42/facts
Dimension of $\mathbb R^3$?::3.
Dimension of polynomials of degree $\le 4$?::5.
Rank of a $3\times5$ matrix with 2 pivots?::2.
Its nullity?::3.
Is $\{(x, y): y = x + 1\}$ a subspace?::No, it misses $\mathbf 0$.
$n$ vectors in $\mathbb R^n$ are a basis iff?::$\det \ne 0$.

## Explain why
#flashcards/oc/ch42/why
Why must a subspace contain the zero vector?::It is closed under scalar multiplication, so $0\cdot\mathbf v = \mathbf 0$ must be in it.
Why is the solution set of $A\mathbf x = \mathbf b$ equal to $\mathbf x_p + \ker A$?::If $A\mathbf x = \mathbf b$ then $A(\mathbf x - \mathbf x_p) = \mathbf 0$, so $\mathbf x - \mathbf x_p \in \ker A$; conversely adding a kernel vector keeps $A\mathbf x = \mathbf b$.

## True or false
#flashcards/oc/ch42/truefalse
True or false: Any 4 vectors in $\mathbb R^3$ are linearly dependent.::True. The dimension is 3.
True or false: The set of $2\times2$ matrices with determinant 0 is a subspace.::False. Not closed under addition.
True or false: Row operations change the solution set of a system.::False. They preserve it.
True or false: A linear map always sends $\mathbf 0$ to $\mathbf 0$.::True. $T(\mathbf 0) = T(0\mathbf 0) = 0T(\mathbf 0)$.

## Quick questions
#flashcards/oc/ch42/mcq
The vectors $(1, 2, 3)$, $(2, 4, 6)$, $(0, 1, 1)$ are::linearly dependent (The second is twice the first.)
A linear map $T: \mathbb R^5 \to \mathbb R^3$ has rank 3. Its nullity is::$2$ ($5 - 3$.)

## Cause and effect
#flashcards/oc/ch42/cause
What does this lead to: A row $[0\ 0\ 0 \mid 5]$ in the reduced matrix?::The system has no solution
What does this lead to: Free variables present in a consistent system?::Infinitely many solutions
What does this lead to: $\ker T = \{\mathbf 0\}$?::$T$ is injective
What does this lead to: Rank of square $A$ equals $n$?::$A$ is invertible

## Common mistakes
#flashcards/oc/ch42/mistakes
What is wrong with: "Vectors are independent because none is a multiple of another."::For three or more vectors, one could be a combination of two others.
What is wrong with: "Scaling a row by 0 is a row operation."::The scale factor must be non-zero.

## Sequences
#flashcards/oc/ch42/order
Put in order: Solving a linear system by Gaussian elimination::Write the augmented matrix → Use row operations to reach row echelon form → Check for an inconsistent row → Continue to reduced row echelon form → Set free variables as parameters and read off the solution

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
