---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 47
page: "derivations"
tags: ["oc/ch47", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 47"]]})
```

> [!tabs]
> [[47 Source Notes|Source]] [[47 Simple Notes|Simple]] **Proofs** [[47 Flashcards|Flashcards]] [[47 Practice Questions|Questions]] [[47 Exam Paper|Paper]] [[47 Definitions|Defs]] [[47 Equations|Eqns]] [[46 Derivations|◀ 46]] [[48 Derivations|48 ▶]]

# 47 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 47, step by step. Practise putting the steps in order in [[Build the Proof]].

## $\int_{-\infty}^\infty e^{-x^2}dx = \sqrt\pi$

> [!given] Start
> Let $I = \int e^{-x^2}dx$; then $I^2 = \iint e^{-(x^2 + y^2)}dx\,dy$ over $\mathbb R^2$.

1. Change to polar: $I^2 = \int_0^{2\pi}\int_0^\infty e^{-r^2}r\,dr\,d\theta$.
2. Inner integral: $[-\frac12e^{-r^2}]_0^\infty = \frac12$.
3. So $I^2 = 2\pi\cdot\frac12 = \pi$.

> [!result] Result
> $I = \sqrt\pi$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
