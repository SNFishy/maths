---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 15
page: "derivations"
tags: ["oc/ch15", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> [[15 Source Notes|Source]] [[15 Simple Notes|Simple]] **Proofs** [[15 Flashcards|Flashcards]] [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] [[15 Equations|Eqns]] [[14 Derivations|◀ 14]] [[16 Derivations|16 ▶]]

# 15 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 15, step by step. Practise putting the steps in order in [[Build the Proof]].

## Sum of a geometric series

> [!given] Start
> $S_n = a + ar + \cdots + ar^{n-1}$.

1. $rS_n = ar + ar^2 + \cdots + ar^n$.
2. Subtract: $S_n - rS_n = a - ar^n$.
3. So $S_n(1 - r) = a(1 - r^n)$.

> [!result] Result
> $S_n = \frac{a(1 - r^n)}{1 - r}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
