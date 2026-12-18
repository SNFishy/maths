---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 55
page: "defs"
tags: ["oc/ch55", "oc/definitions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 55"]]})
```

> [!tabs]
> [[55 Source Notes|Source]] [[55 Simple Notes|Simple]] [[55 Derivations|Proofs]] [[55 Flashcards|Flashcards]] [[55 Practice Questions|Questions]] [[55 Exam Paper|Paper]] **Defs** [[55 Equations|Eqns]] [[54 Definitions|◀ 54]] [[56 Definitions|56 ▶]]

# 55 · Definitions

> [!hero] Chapter 55: Numerical analysis

> [!lede]
> Chapter 55: Numerical analysis

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Absolute error
$|x - \tilde x|$, the size of the difference from the true value.

### Relative error
$\frac{|x - \tilde x|}{|x|}$.

### Catastrophic cancellation
Loss of significant figures when subtracting nearly equal quantities.

### Order of convergence
The $p$ with $|e_{n+1}| \approx C|e_n|^p$.

### Lagrange interpolation
The unique polynomial of degree $\le n$ through $n + 1$ given points, written with basis polynomials $L_i$.

### Runge's phenomenon
Large oscillations of high-degree equally spaced interpolants near the ends.

### Euler's method
$y_{n+1} = y_n + hf(t_n, y_n)$.

### Condition number
$\kappa(A) = \|A\|\|A^{-1}\|$, measuring sensitivity of $A\mathbf x = \mathbf b$.

### LU decomposition
Writing $A = LU$ with $L$ lower and $U$ upper triangular.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
