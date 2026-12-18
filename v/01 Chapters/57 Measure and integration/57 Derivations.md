---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 57
page: "derivations"
tags: ["oc/ch57", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 57"]]})
```

> [!tabs]
> [[57 Source Notes|Source]] [[57 Simple Notes|Simple]] **Proofs** [[57 Flashcards|Flashcards]] [[57 Practice Questions|Questions]] [[57 Exam Paper|Paper]] [[57 Definitions|Defs]] [[57 Equations|Eqns]] [[56 Derivations|◀ 56]] [[58 Derivations|58 ▶]]

# 57 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 57, step by step. Practise putting the steps in order in [[Build the Proof]].

## The Cantor set has measure zero

> [!given] Start
> At stage $n$ we remove $2^{n-1}$ open intervals each of length $3^{-n}$.

1. Total removed length: $\sum_{n=1}^\infty\frac{2^{n-1}}{3^n} = \frac13\sum_{k\ge0}\left(\frac23\right)^k$.
2. This geometric series equals $\frac13\cdot3 = 1$.
3. The Cantor set is $[0, 1]$ minus the removed set.

> [!result] Result
> $\lambda(\text{Cantor set}) = 1 - 1 = 0$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
