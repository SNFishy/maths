---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 50
page: "simple"
tags: ["oc/ch50", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 50"]]})
```

> [!tabs]
> [[50 Source Notes|Source]] **Simple** [[50 Derivations|Proofs]] [[50 Flashcards|Flashcards]] [[50 Practice Questions|Questions]] [[50 Exam Paper|Paper]] [[50 Definitions|Defs]] [[50 Equations|Eqns]] [[49 Simple Notes|◀ 49]] [[51 Simple Notes|51 ▶]]

# 50 · Inner product spaces (simple)

> [!lede]
> Chapter 50 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 50, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 50})
```

> [!oneline] In one sentence
> An inner product gives lengths and angles; orthonormal bases make coordinates dot products, Gram–Schmidt builds them, and projections give best approximations.

## What this chapter is about
An inner product generalises the dot product, giving lengths and angles in any vector space, even spaces of functions. Orthogonality then gives clean coordinates, best approximations and the spectral theorem.

## The ideas in plain words
### 50.1 Inner products
An inner product $\langle u, v\rangle$ is linear in each slot (conjugate-linear in one over $\mathbb C$), symmetric (or conjugate-symmetric) and positive: $\langle v, v\rangle > 0$ for $v \ne 0$. Example: $\langle f, g\rangle = \int_0^1 f(x)g(x)\,dx$ on functions. Length is $\|v\| = \sqrt{\langle v, v\rangle}$.

### 50.2 Key inequalities
**Cauchy–Schwarz**: $|\langle u, v\rangle| \le \|u\|\|v\|$, which lets you define angles. **Triangle inequality**: $\|u + v\| \le \|u\| + \|v\|$.

### 50.3 Orthonormal bases and Gram–Schmidt
In an orthonormal basis $e_1, \dots, e_n$, coordinates are just inner products: $v = \sum\langle v, e_i\rangle e_i$. **Gram–Schmidt** turns any basis into an orthonormal one by subtracting projections onto earlier vectors and normalising.

### 50.4 Projections and least squares
The closest point to $v$ in a subspace $W$ is its orthogonal projection. This is the idea behind **least squares**: when $A\mathbf x = \mathbf b$ has no solution, solve $A^TA\mathbf x = A^T\mathbf b$ instead.

### 50.5 Adjoints and the spectral theorem
The adjoint $T^*$ satisfies $\langle Tu, v\rangle = \langle u, T^*v\rangle$. If $T = T^*$ (self-adjoint), its eigenvalues are real and it has an orthonormal basis of eigenvectors: the **spectral theorem**.

## Worked example
> [!example] Gram–Schmidt on $v_1 = (1, 1, 0)$, $v_2 = (1, 0, 1)$
> $e_1 = \frac{1}{\sqrt2}(1, 1, 0)$. $v_2 - \langle v_2, e_1\rangle e_1 = (1, 0, 1) - \frac12(1, 1, 0) = \left(\frac12, -\frac12, 1\right)$, with length $\sqrt{\frac32}$, so $e_2 = \frac{1}{\sqrt6}(1, -1, 2)$.

> [!example] Least-squares line through $(0, 1), (1, 2), (2, 2)$
> Solving $A^TA\mathbf x = A^T\mathbf b$ for $y = a + bx$: $\begin{pmatrix}3 & 3\\ 3 & 5\end{pmatrix}\binom ab = \binom56$, giving $b = \frac12$, $a = \frac76$.

## How exams test it
- Verify an inner product's axioms.
- Gram–Schmidt on vectors or polynomials, then a projection.
- Prove properties of self-adjoint operators.

## Quick summary

### Basics (50.1–50.2)
- [[50 Definitions#Inner product|Inner product]] axioms; [[50 Definitions#Cauchy–Schwarz inequality|Cauchy–Schwarz]].

### Orthogonality (50.3–50.4)
- [[50 Definitions#Gram–Schmidt process|Gram–Schmidt]]; projection = closest point.
- Least squares: $A^TA\mathbf x = A^T\mathbf b$.

### Operators (50.5)
- Self-adjoint ⇒ real eigenvalues, orthonormal eigenbasis.

### Common mistakes
- Forgetting to normalise in Gram–Schmidt.
- Projecting onto a non-orthogonal basis with the simple formula.

### Links to related chapters
- [[61 Simple Notes|61 · Linear models]]: least squares in statistics.
- [[54 Simple Notes|54 · Fourier series and PDEs]]: orthogonal functions.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 50})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 50, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
