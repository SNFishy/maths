---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 44
page: "derivations"
tags: ["oc/ch44", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> [[44 Source Notes|Source]] [[44 Simple Notes|Simple]] **Proofs** [[44 Flashcards|Flashcards]] [[44 Practice Questions|Questions]] [[44 Exam Paper|Paper]] [[44 Definitions|Defs]] [[44 Equations|Eqns]] [[43 Derivations|◀ 43]] [[45 Derivations|45 ▶]]

# 44 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 44, step by step. Practise putting the steps in order in [[Build the Proof]].

## Solution of $\dot{\mathbf x} = A\mathbf x$ from an eigenpair

> [!given] Start
> Try $\mathbf x = e^{\lambda t}\mathbf v$ with constant $\mathbf v$.

1. $\dot{\mathbf x} = \lambda e^{\lambda t}\mathbf v$.
2. $A\mathbf x = e^{\lambda t}A\mathbf v$.
3. These are equal for all $t$ iff $A\mathbf v = \lambda\mathbf v$.

> [!result] Result
> Each eigenpair gives a solution $e^{\lambda t}\mathbf v$.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
