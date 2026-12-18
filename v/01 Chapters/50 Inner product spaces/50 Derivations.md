---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 50
page: "derivations"
tags: ["oc/ch50", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 50"]]})
```

> [!tabs]
> [[50 Source Notes|Source]] [[50 Simple Notes|Simple]] **Proofs** [[50 Flashcards|Flashcards]] [[50 Practice Questions|Questions]] [[50 Exam Paper|Paper]] [[50 Definitions|Defs]] [[50 Equations|Eqns]] [[49 Derivations|◀ 49]] [[51 Derivations|51 ▶]]

# 50 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 50, step by step. Practise putting the steps in order in [[Build the Proof]].

## Cauchy–Schwarz inequality

> [!given] Start
> For any real $t$, $0 \le \|\mathbf u + t\mathbf v\|^2 = \|\mathbf u\|^2 + 2t\langle\mathbf u, \mathbf v\rangle + t^2\|\mathbf v\|^2$.

1. This quadratic in $t$ is never negative.
2. So its discriminant is at most 0: $4\langle\mathbf u, \mathbf v\rangle^2 - 4\|\mathbf u\|^2\|\mathbf v\|^2 \le 0$.
3. Rearrange and take square roots.

> [!result] Result
> $|\langle\mathbf u, \mathbf v\rangle| \le \|\mathbf u\|\|\mathbf v\|$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
