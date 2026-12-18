---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 36
page: "derivations"
tags: ["oc/ch36", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 36"]]})
```

> [!tabs]
> [[36 Source Notes|Source]] [[36 Simple Notes|Simple]] **Proofs** [[36 Flashcards|Flashcards]] [[36 Practice Questions|Questions]] [[36 Exam Paper|Paper]] [[36 Definitions|Defs]] [[36 Equations|Eqns]] [[35 Derivations|◀ 35]] [[37 Derivations|37 ▶]]

# 36 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 36, step by step. Practise putting the steps in order in [[Build the Proof]].

## Solving $\frac{dy}{dx} + y = e^x$

> [!given] Start
> $P = 1$ so the integrating factor is $e^x$.

1. $e^xy' + e^xy = e^{2x}$, so $(e^xy)' = e^{2x}$.
2. Integrate: $e^xy = \frac12e^{2x} + c$.
3. Divide by $e^x$.

> [!result] Result
> $y = \frac12e^x + ce^{-x}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
