---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 21
page: "derivations"
tags: ["oc/ch21", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 21"]]})
```

> [!tabs]
> [[21 Source Notes|Source]] [[21 Simple Notes|Simple]] **Proofs** [[21 Flashcards|Flashcards]] [[21 Practice Questions|Questions]] [[21 Exam Paper|Paper]] [[21 Definitions|Defs]] [[21 Equations|Eqns]] [[20 Derivations|◀ 20]] [[22 Derivations|22 ▶]]

# 21 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 21, step by step. Practise putting the steps in order in [[Build the Proof]].

## Bayes' theorem

> [!given] Start
> $P(A\cap B) = P(A\mid B)P(B)$ and $P(A\cap B) = P(B\mid A)P(A)$.

1. Equate: $P(A\mid B)P(B) = P(B\mid A)P(A)$.
2. Divide by $P(B)$.
3. Expand $P(B)$ by total probability over $A$, $A'$.

> [!result] Result
> $P(A\mid B) = \frac{P(B\mid A)P(A)}{P(B\mid A)P(A) + P(B\mid A')P(A')}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
