---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 52
page: "derivations"
tags: ["oc/ch52", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 52"]]})
```

> [!tabs]
> [[52 Source Notes|Source]] [[52 Simple Notes|Simple]] **Proofs** [[52 Flashcards|Flashcards]] [[52 Practice Questions|Questions]] [[52 Exam Paper|Paper]] [[52 Definitions|Defs]] [[52 Equations|Eqns]] [[51 Derivations|◀ 51]] [[53 Derivations|53 ▶]]

# 52 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 52, step by step. Practise putting the steps in order in [[Build the Proof]].

## Variance of a sum

> [!given] Start
> $\mathrm{Var}(X + Y) = E[(X + Y - \mu_X - \mu_Y)^2]$.

1. Expand: $E[(X - \mu_X)^2] + E[(Y - \mu_Y)^2] + 2E[(X - \mu_X)(Y - \mu_Y)]$.
2. Recognise each term.
3. The cross term is twice the covariance.

> [!result] Result
> $\mathrm{Var}(X + Y) = \mathrm{Var}X + \mathrm{Var}Y + 2\mathrm{Cov}(X, Y)$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
