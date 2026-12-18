---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 22
page: "derivations"
tags: ["oc/ch22", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] [[22 Simple Notes|Simple]] **Proofs** [[22 Flashcards|Flashcards]] [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Derivations|◀ 21]] [[23 Derivations|23 ▶]]

# 22 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 22, step by step. Practise putting the steps in order in [[Build the Proof]].

## Mean of $B(n, p)$

> [!given] Start
> Write $X = Y_1 + \cdots + Y_n$ where $Y_i = 1$ if trial $i$ succeeds, else 0.

1. $E(Y_i) = 1\cdot p + 0\cdot(1 - p) = p$.
2. Expectation is linear: $E(X) = \sum E(Y_i)$.
3. There are $n$ terms each equal to $p$.

> [!result] Result
> $E(X) = np$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
