---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 39
page: "derivations"
tags: ["oc/ch39", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 39"]]})
```

> [!tabs]
> [[39 Source Notes|Source]] [[39 Simple Notes|Simple]] **Proofs** [[39 Flashcards|Flashcards]] [[39 Practice Questions|Questions]] [[39 Exam Paper|Paper]] [[39 Definitions|Defs]] [[39 Equations|Eqns]] [[38 Derivations|◀ 38]] [[40 Derivations|40 ▶]]

# 39 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 39, step by step. Practise putting the steps in order in [[Build the Proof]].

## The $p$-series with $p = 2$ converges

> [!given] Start
> For $n \ge 2$, $\frac{1}{n^2} \le \frac{1}{n(n - 1)} = \frac{1}{n - 1} - \frac1n$.

1. $\sum_{n=2}^N\left(\frac{1}{n - 1} - \frac1n\right) = 1 - \frac1N < 1$ by telescoping.
2. So the partial sums of $\sum\frac1{n^2}$ are increasing and bounded by 2.
3. By monotone convergence they converge.

> [!result] Result
> $\sum\frac1{n^2}$ converges.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
