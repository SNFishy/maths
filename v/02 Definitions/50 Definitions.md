---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 50
page: "defs"
tags: ["oc/ch50", "oc/definitions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 50"]]})
```

> [!tabs]
> [[50 Source Notes|Source]] [[50 Simple Notes|Simple]] [[50 Derivations|Proofs]] [[50 Flashcards|Flashcards]] [[50 Practice Questions|Questions]] [[50 Exam Paper|Paper]] **Defs** [[50 Equations|Eqns]] [[49 Definitions|◀ 49]] [[51 Definitions|51 ▶]]

# 50 · Definitions

> [!hero] Chapter 50: Inner product spaces

> [!lede]
> Chapter 50: Inner product spaces

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Inner product
A symmetric, bilinear, positive definite map $V\times V \to \mathbb R$.

### Norm
$\|\mathbf v\| = \sqrt{\langle\mathbf v, \mathbf v\rangle}$.

### Orthogonal
Vectors with $\langle\mathbf u, \mathbf v\rangle = 0$.

### Orthonormal basis
A basis of mutually orthogonal unit vectors.

### Cauchy–Schwarz inequality
$|\langle\mathbf u, \mathbf v\rangle| \le \|\mathbf u\|\|\mathbf v\|$.

### Gram–Schmidt process
An algorithm converting a basis into an orthonormal basis.

### Orthogonal projection
The closest point to $\mathbf v$ in a subspace $W$.

### Self-adjoint operator
An operator with $T^* = T$, e.g. a symmetric matrix.

### Spectral theorem
A self-adjoint operator has an orthonormal basis of eigenvectors with real eigenvalues.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
