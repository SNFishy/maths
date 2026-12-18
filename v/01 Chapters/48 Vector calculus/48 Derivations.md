---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 48
page: "derivations"
tags: ["oc/ch48", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 48"]]})
```

> [!tabs]
> [[48 Source Notes|Source]] [[48 Simple Notes|Simple]] **Proofs** [[48 Flashcards|Flashcards]] [[48 Practice Questions|Questions]] [[48 Exam Paper|Paper]] [[48 Definitions|Defs]] [[48 Equations|Eqns]] [[47 Derivations|◀ 47]] [[49 Derivations|49 ▶]]

# 48 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 48, step by step. Practise putting the steps in order in [[Build the Proof]].

## curl grad $f = \mathbf 0$

> [!given] Start
> $\nabla f = (f_x, f_y, f_z)$.

1. The $x$-component of $\nabla\times\nabla f$ is $\partial_y f_z - \partial_z f_y = f_{zy} - f_{yz}$.
2. By Clairaut, mixed partials are equal, so this is 0.
3. The other components vanish in the same way.

> [!result] Result
> $\nabla\times(\nabla f) = \mathbf 0$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
