---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 42
page: "defs"
tags: ["oc/ch42", "oc/definitions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> [[42 Source Notes|Source]] [[42 Simple Notes|Simple]] [[42 Derivations|Proofs]] [[42 Flashcards|Flashcards]] [[42 Practice Questions|Questions]] [[42 Exam Paper|Paper]] **Defs** [[42 Equations|Eqns]] [[41 Definitions|◀ 41]] [[43 Definitions|43 ▶]]

# 42 · Definitions

> [!hero] Chapter 42: Linear systems and vector spaces

> [!lede]
> Chapter 42: Linear systems and vector spaces

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Row echelon form
A matrix where each leading entry is to the right of the one above and zero rows are at the bottom.

### Reduced row echelon form
Row echelon form with leading 1s and zeros above and below each pivot.

### Vector space
A set closed under addition and scalar multiplication satisfying the vector space axioms.

### Subspace
A non-empty subset of a vector space closed under addition and scalar multiplication.

### Linearly independent
Vectors where the only combination giving $\mathbf 0$ has all coefficients zero.

### Span
The set of all linear combinations of given vectors.

### Basis
A linearly independent spanning set.

### Dimension
The number of vectors in any basis.

### Rank–nullity theorem
$\dim V = \operatorname{rank}T + \dim\ker T$ for linear $T: V \to W$.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
