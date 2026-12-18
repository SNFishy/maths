---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 42
page: "derivations"
tags: ["oc/ch42", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> [[42 Source Notes|Source]] [[42 Simple Notes|Simple]] **Proofs** [[42 Flashcards|Flashcards]] [[42 Practice Questions|Questions]] [[42 Exam Paper|Paper]] [[42 Definitions|Defs]] [[42 Equations|Eqns]] [[41 Derivations|◀ 41]] [[43 Derivations|43 ▶]]

# 42 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 42, step by step. Practise putting the steps in order in [[Build the Proof]].

## The kernel of a linear map is a subspace

> [!given] Start
> Let $T: V \to W$ be linear.

1. $T(\mathbf 0) = \mathbf 0$, so $\mathbf 0 \in \ker T$.
2. If $\mathbf u, \mathbf v \in \ker T$ then $T(\mathbf u + \mathbf v) = T\mathbf u + T\mathbf v = \mathbf 0$.
3. And $T(\lambda\mathbf u) = \lambda T\mathbf u = \mathbf 0$.

> [!result] Result
> $\ker T$ is a subspace of $V$.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
