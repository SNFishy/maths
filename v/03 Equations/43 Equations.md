---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 43
page: "eqns"
tags: ["oc/ch43", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 43"]]})
```

> [!tabs]
> [[43 Source Notes|Source]] [[43 Simple Notes|Simple]] [[43 Derivations|Proofs]] [[43 Flashcards|Flashcards]] [[43 Practice Questions|Questions]] [[43 Exam Paper|Paper]] [[43 Definitions|Defs]] **Eqns** [[42 Equations|◀ 42]] [[44 Equations|44 ▶]]

# 43 · Equations

> [!hero] Chapter 43: Eigenvalues and diagonalisation

> [!lede]
> Chapter 43: Eigenvalues and diagonalisation

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Eigen equation
$$ A\mathbf v = \lambda\mathbf v, \qquad \det(A - \lambda I) = 0 $$
where $\mathbf v \ne \mathbf 0$.
Use to find eigenvalues and eigenvectors.

### $2\times2$ characteristic polynomial
$$ \lambda^2 - (\operatorname{tr}A)\lambda + \det A = 0 $$
where $A$ is $2\times2$.
Use as a quick check.

### Diagonalisation
$$ A = PDP^{-1}, \qquad A^k = PD^kP^{-1} $$
where $P$ has eigenvectors as columns.
Use for powers of matrices.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
