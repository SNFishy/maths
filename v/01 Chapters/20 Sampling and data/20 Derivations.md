---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 20
page: "derivations"
tags: ["oc/ch20", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> [[20 Source Notes|Source]] [[20 Simple Notes|Simple]] **Proofs** [[20 Flashcards|Flashcards]] [[20 Practice Questions|Questions]] [[20 Exam Paper|Paper]] [[20 Definitions|Defs]] [[20 Equations|Eqns]] [[19 Derivations|◀ 19]] [[21 Derivations|21 ▶]]

# 20 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 20, step by step. Practise putting the steps in order in [[Build the Proof]].

## Shortcut formula for variance

> [!given] Start
> Variance $= \frac1n\sum(x - \bar x)^2$.

1. Expand: $\frac1n\sum(x^2 - 2x\bar x + \bar x^2)$.
2. $= \frac1n\sum x^2 - 2\bar x\cdot\frac{\sum x}{n} + \bar x^2$.
3. $= \frac{\sum x^2}{n} - 2\bar x^2 + \bar x^2$.

> [!result] Result
> Variance $= \frac{\sum x^2}{n} - \bar x^2$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
