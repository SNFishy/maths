---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 29
page: "eqns"
tags: ["oc/ch29", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 29"]]})
```

> [!tabs]
> [[29 Source Notes|Source]] [[29 Simple Notes|Simple]] [[29 Derivations|Proofs]] [[29 Flashcards|Flashcards]] [[29 Practice Questions|Questions]] [[29 Exam Paper|Paper]] [[29 Definitions|Defs]] **Eqns** [[28 Equations|◀ 28]] [[30 Equations|30 ▶]]

# 29 · Equations

> [!hero] Chapter 29: Matrices

> [!lede]
> Chapter 29: Matrices

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### $2\times2$ inverse
$$ \begin{pmatrix}a & b\\c & d\end{pmatrix}^{-1} = \frac{1}{ad - bc}\begin{pmatrix}d & -b\\-c & a\end{pmatrix} $$
where $ad - bc \ne 0$.
Use to invert $2\times2$ matrices.

### Inverse of a product
$$ (AB)^{-1} = B^{-1}A^{-1} $$
where $A$, $B$ are non-singular.
Use to undo composite transformations.

### Rotation matrix
$$ R_\theta = \begin{pmatrix}\cos\theta & -\sin\theta\\\sin\theta & \cos\theta\end{pmatrix} $$
where $\theta$ is anticlockwise about the origin.
Use for rotations.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
