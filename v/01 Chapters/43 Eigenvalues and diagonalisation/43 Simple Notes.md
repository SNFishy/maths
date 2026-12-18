---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 43
page: "simple"
tags: ["oc/ch43", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 43"]]})
```

> [!tabs]
> [[43 Source Notes|Source]] **Simple** [[43 Derivations|Proofs]] [[43 Flashcards|Flashcards]] [[43 Practice Questions|Questions]] [[43 Exam Paper|Paper]] [[43 Definitions|Defs]] [[43 Equations|Eqns]] [[42 Simple Notes|◀ 42]] [[44 Simple Notes|44 ▶]]

# 43 · Eigenvalues and diagonalisation (simple)

> [!lede]
> Chapter 43 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 43, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 43})
```

> [!oneline] In one sentence
> Solve $\det(A - \lambda I) = 0$ for eigenvalues, solve $(A - \lambda I)\mathbf v = \mathbf 0$ for eigenvectors, then $A = PDP^{-1}$ makes powers easy.

## What this chapter is about
An eigenvector of a matrix is a direction that the matrix only stretches, without turning. Finding these special directions simplifies matrix powers, differential equations, Markov chains and much more.

## The ideas in plain words
### 43.1 Eigenvalues and eigenvectors
$A\mathbf v = \lambda\mathbf v$ with $\mathbf v \ne \mathbf 0$. Find $\lambda$ from the **characteristic equation** $\det(A - \lambda I) = 0$, then for each $\lambda$ solve $(A - \lambda I)\mathbf v = \mathbf 0$.

### 43.2 Useful facts
The sum of the eigenvalues is the **trace**; their product is the **determinant**. Eigenvectors for different eigenvalues are independent. A triangular matrix has its eigenvalues on the diagonal.

### 43.3 Diagonalisation
If $A$ has $n$ independent eigenvectors, put them as the columns of $P$: then $P^{-1}AP = D$, diagonal with the eigenvalues. So $A^k = PD^kP^{-1}$, which is easy because $D^k$ just raises each diagonal entry to the power $k$.

### 43.4 Symmetric matrices
A real symmetric matrix always has real eigenvalues and **orthogonal** eigenvectors, so it can be diagonalised by an orthogonal matrix: $A = QDQ^T$. This is used for quadratic forms and principal axes.

### 43.5 Cayley–Hamilton and applications
Every matrix satisfies its own characteristic equation. For example, if $\lambda^2 - 5\lambda + 6 = 0$ then $A^2 - 5A + 6I = 0$, which gives $A^{-1}$ and high powers of $A$ cheaply.

## Worked example
> [!example] Eigenvalues and eigenvectors of $A = \begin{pmatrix}4 & 1\\ 2 & 3\end{pmatrix}$
> $\det(A - \lambda I) = (4 - \lambda)(3 - \lambda) - 2 = \lambda^2 - 7\lambda + 10 = 0$, so $\lambda = 2, 5$.
> $\lambda = 5$: $-x + y = 0$, $\mathbf v = (1, 1)$. $\lambda = 2$: $2x + y = 0$, $\mathbf v = (1, -2)$. Check: trace $7 = 2 + 5$, det $10 = 2 \times 5$. ✓

## How exams test it
- Find eigenvalues and eigenvectors, then diagonalise and compute $A^n$.
- Show a matrix cannot be diagonalised (a repeated eigenvalue with only one eigenvector).
- Orthogonal diagonalisation of a symmetric matrix.

## Quick summary

### Finding them (43.1–43.2)
- [[43 Definitions#Characteristic equation|Characteristic equation]]; trace = sum, det = product.

### Diagonalising (43.3–43.4)
- [[43 Definitions#Diagonalisable|Diagonalisable]] iff $n$ independent eigenvectors.
- Symmetric ⇒ orthogonal diagonalisation.

### Uses (43.5)
- [[43 Definitions#Cayley–Hamilton theorem|Cayley–Hamilton]]; $A^k = PD^kP^{-1}$.

### Common mistakes
- Allowing $\mathbf v = \mathbf 0$ as an eigenvector.
- Putting eigenvectors in $P$ in a different order from eigenvalues in $D$.

### Links to related chapters
- [[29 Simple Notes|29 · Matrices]]: determinants and inverses.
- [[62 Simple Notes|62 · Markov chains and stochastic processes]]: stationary distributions as eigenvectors.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 43})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 43, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
