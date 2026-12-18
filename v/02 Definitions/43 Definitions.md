---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 43
page: "defs"
tags: ["oc/ch43", "oc/definitions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 43"]]})
```

> [!tabs]
> [[43 Source Notes|Source]] [[43 Simple Notes|Simple]] [[43 Derivations|Proofs]] [[43 Flashcards|Flashcards]] [[43 Practice Questions|Questions]] [[43 Exam Paper|Paper]] **Defs** [[43 Equations|Eqns]] [[42 Definitions|◀ 42]] [[44 Definitions|44 ▶]]

# 43 · Definitions

> [!hero] Chapter 43: Eigenvalues and diagonalisation

> [!lede]
> Chapter 43: Eigenvalues and diagonalisation

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Eigenvector
A non-zero vector $\mathbf v$ with $A\mathbf v = \lambda\mathbf v$.

### Eigenvalue
A scalar $\lambda$ for which $A\mathbf v = \lambda\mathbf v$ has a non-zero solution.

### Characteristic equation
$\det(A - \lambda I) = 0$.

### Trace
The sum of the diagonal entries of a square matrix.

### Eigenspace
The subspace of all eigenvectors for $\lambda$, together with $\mathbf 0$.

### Diagonalisable
A matrix similar to a diagonal matrix, $P^{-1}AP = D$.

### Cayley–Hamilton theorem
Every square matrix satisfies its own characteristic equation.

### Orthogonal matrix
A square matrix with $Q^TQ = I$.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
