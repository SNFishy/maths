---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 23
page: "derivations"
tags: ["oc/ch23", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> [[23 Source Notes|Source]] [[23 Simple Notes|Simple]] **Proofs** [[23 Flashcards|Flashcards]] [[23 Practice Questions|Questions]] [[23 Exam Paper|Paper]] [[23 Definitions|Defs]] [[23 Equations|Eqns]] [[22 Derivations|◀ 22]] [[24 Derivations|24 ▶]]

# 23 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 23, step by step. Practise putting the steps in order in [[Build the Proof]].

## Variance of a sample mean

> [!given] Start
> $\bar X = \frac1n(X_1 + \cdots + X_n)$ with independent $X_i$ of variance $\sigma^2$.

1. $\mathrm{Var}(aY) = a^2\mathrm{Var}(Y)$.
2. Variances of independent variables add: $\mathrm{Var}(\sum X_i) = n\sigma^2$.
3. $\mathrm{Var}(\bar X) = \frac{1}{n^2}\cdot n\sigma^2$.

> [!result] Result
> $\mathrm{Var}(\bar X) = \frac{\sigma^2}{n}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
