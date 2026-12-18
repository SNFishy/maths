---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 50
page: "eqns"
tags: ["oc/ch50", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 50"]]})
```

> [!tabs]
> [[50 Source Notes|Source]] [[50 Simple Notes|Simple]] [[50 Derivations|Proofs]] [[50 Flashcards|Flashcards]] [[50 Practice Questions|Questions]] [[50 Exam Paper|Paper]] [[50 Definitions|Defs]] **Eqns** [[49 Equations|◀ 49]] [[51 Equations|51 ▶]]

# 50 · Equations

> [!hero] Chapter 50: Inner product spaces

> [!lede]
> Chapter 50: Inner product spaces

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Cauchy–Schwarz
$$ |\langle\mathbf u, \mathbf v\rangle| \le \|\mathbf u\|\,\|\mathbf v\| $$
where equality holds iff $\mathbf u$, $\mathbf v$ are parallel.
Use to bound inner products.

### Gram–Schmidt step
$$ \mathbf w_k = \mathbf v_k - \sum_{i<k}\langle\mathbf v_k, \mathbf e_i\rangle\mathbf e_i, \qquad \mathbf e_k = \frac{\mathbf w_k}{\|\mathbf w_k\|} $$
where $\mathbf e_1, \ldots, \mathbf e_{k-1}$ are already orthonormal.
Use to orthonormalise.

### Normal equations
$$ A^TA\hat{\mathbf x} = A^T\mathbf b $$
where $\hat{\mathbf x}$ minimises $\|A\mathbf x - \mathbf b\|$.
Use for least squares fitting.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
