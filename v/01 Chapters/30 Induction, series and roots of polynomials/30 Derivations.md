---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 30
page: "derivations"
tags: ["oc/ch30", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 30"]]})
```

> [!tabs]
> [[30 Source Notes|Source]] [[30 Simple Notes|Simple]] **Proofs** [[30 Flashcards|Flashcards]] [[30 Practice Questions|Questions]] [[30 Exam Paper|Paper]] [[30 Definitions|Defs]] [[30 Equations|Eqns]] [[29 Derivations|◀ 29]] [[31 Derivations|31 ▶]]

# 30 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 30, step by step. Practise putting the steps in order in [[Build the Proof]].

## $\sum_{r=1}^n \frac{1}{r(r + 1)}$

> [!given] Start
> $\frac{1}{r(r + 1)} = \frac1r - \frac{1}{r + 1}$.

1. Write out: $(1 - \frac12) + (\frac12 - \frac13) + \cdots + (\frac1n - \frac1{n + 1})$.
2. All inner terms cancel.
3. Only the first and last terms remain.

> [!result] Result
> $\sum_{r=1}^n\frac{1}{r(r + 1)} = \frac{n}{n + 1}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
