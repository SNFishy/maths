---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 42
page: "simple"
tags: ["oc/ch42", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> [[42 Source Notes|Source]] **Simple** [[42 Derivations|Proofs]] [[42 Flashcards|Flashcards]] [[42 Practice Questions|Questions]] [[42 Exam Paper|Paper]] [[42 Definitions|Defs]] [[42 Equations|Eqns]] [[41 Simple Notes|◀ 41]] [[43 Simple Notes|43 ▶]]

# 42 · Linear systems and vector spaces (simple)

> [!lede]
> Chapter 42 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 42, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 42})
```

> [!oneline] In one sentence
> Row reduce to find pivots; pivots give rank, free variables give the null space, and rank + nullity = number of columns.

## What this chapter is about
Linear algebra studies systems of linear equations and the spaces their solutions live in. The ideas (vector spaces, bases, dimension, linear maps) are used across maths, physics, computing and statistics.

## The ideas in plain words
### 42.1 Gaussian elimination
Write the system as an augmented matrix and use row operations to reach row echelon form. Then read off whether there is no solution (a row $0 = 1$), one solution, or infinitely many (free variables).

### 42.2 Vector spaces
A vector space is a set where you can add elements and multiply by scalars, following the usual rules. $\mathbb R^n$, polynomials and matrices are all examples. A **subspace** is a subset that contains $\mathbf 0$ and is closed under addition and scalar multiplication.

### 42.3 Span, independence, basis
The **span** of some vectors is everything you can build from them. They are **linearly independent** if none is a combination of the others. A **basis** is an independent spanning set; every basis has the same size, the **dimension**.

### 42.4 Linear maps
$T$ is linear if $T(\mathbf u + \mathbf v) = T\mathbf u + T\mathbf v$ and $T(\lambda\mathbf u) = \lambda T\mathbf u$. Every linear map between finite-dimensional spaces is a matrix. The **kernel** is what maps to $\mathbf 0$; the **image** is everything you can reach.

### 42.5 Solution structure
**Rank–nullity**: $\dim\ker T + \dim\text{im}\,T = \dim(\text{domain})$. The solutions of $A\mathbf x = \mathbf b$ are one particular solution plus anything in the kernel.

## Worked example
> [!example] Are $(1, 2, 3)$, $(0, 1, 1)$, $(1, 3, 4)$ independent?
> $(1, 2, 3) + (0, 1, 1) = (1, 3, 4)$, so no: the third is a combination of the first two, and they span only a plane.

> [!example] A $3 \times 5$ matrix has rank $3$. What is the dimension of its kernel?
> Rank–nullity: $5 - 3 = 2$.

## How exams test it
- Solve a system and describe the solution set geometrically.
- Show a set is or is not a subspace.
- Find a basis for a kernel and image, and check rank–nullity.

## Quick summary

### Systems (42.1, 42.5)
- [[42 Definitions#Reduced row echelon form|RREF]]; inconsistent row means no solution.
- Solutions = particular + kernel.

### Spaces (42.2–42.3)
- [[42 Definitions#Subspace|Subspace]] test: contains $\mathbf 0$, closed under combinations.
- [[42 Definitions#Basis|Basis]] = independent + spanning; size = dimension.

### Maps (42.4)
- [[42 Definitions#Rank–nullity theorem|Rank–nullity]].

### Common mistakes
- Forgetting that a subspace must contain $\mathbf 0$.
- Counting rank as the number of non-zero entries rather than pivots.

### Links to related chapters
- [[43 Simple Notes|43 · Eigenvalues and diagonalisation]]: special bases.
- [[50 Simple Notes|50 · Inner product spaces]]: adding lengths and angles.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 42})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 42, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
