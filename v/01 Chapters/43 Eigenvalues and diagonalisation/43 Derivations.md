---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 43
page: "derivations"
tags: ["oc/ch43", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 43"]]})
```

> [!tabs]
> [[43 Source Notes|Source]] [[43 Simple Notes|Simple]] **Proofs** [[43 Flashcards|Flashcards]] [[43 Practice Questions|Questions]] [[43 Exam Paper|Paper]] [[43 Definitions|Defs]] [[43 Equations|Eqns]] [[42 Derivations|◀ 42]] [[44 Derivations|44 ▶]]

# 43 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 43, step by step. Practise putting the steps in order in [[Build the Proof]].

## Eigenvalues of a real symmetric matrix are real

> [!given] Start
> Let $A\mathbf v = \lambda\mathbf v$ with $\mathbf v \ne \mathbf 0$, possibly complex, and $A = A^T$ real.

1. $\bar{\mathbf v}^TA\mathbf v = \lambda\bar{\mathbf v}^T\mathbf v = \lambda|\mathbf v|^2$.
2. Taking conjugate transpose: $\bar{\mathbf v}^TA\mathbf v = \overline{(\bar{\mathbf v}^TA\mathbf v)}$ since $A$ is real symmetric, so it is real.
3. Also it equals $\bar\lambda|\mathbf v|^2$, so $\lambda = \bar\lambda$.

> [!result] Result
> $\lambda$ is real.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
