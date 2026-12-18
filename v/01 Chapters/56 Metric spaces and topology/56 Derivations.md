---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 56
page: "derivations"
tags: ["oc/ch56", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 56"]]})
```

> [!tabs]
> [[56 Source Notes|Source]] [[56 Simple Notes|Simple]] **Proofs** [[56 Flashcards|Flashcards]] [[56 Practice Questions|Questions]] [[56 Exam Paper|Paper]] [[56 Definitions|Defs]] [[56 Equations|Eqns]] [[55 Derivations|◀ 55]] [[57 Derivations|57 ▶]]

# 56 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 56, step by step. Practise putting the steps in order in [[Build the Proof]].

## A convergent sequence in a metric space has a unique limit

> [!given] Start
> Suppose $x_n \to x$ and $x_n \to y$.

1. By the triangle inequality, $d(x, y) \le d(x, x_n) + d(x_n, y)$.
2. Both terms tend to 0.
3. So $d(x, y) = 0$.

> [!result] Result
> $x = y$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
