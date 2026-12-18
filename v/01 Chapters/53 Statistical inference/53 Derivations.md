---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 53
page: "derivations"
tags: ["oc/ch53", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 53"]]})
```

> [!tabs]
> [[53 Source Notes|Source]] [[53 Simple Notes|Simple]] **Proofs** [[53 Flashcards|Flashcards]] [[53 Practice Questions|Questions]] [[53 Exam Paper|Paper]] [[53 Definitions|Defs]] [[53 Equations|Eqns]] [[52 Derivations|◀ 52]] [[54 Derivations|54 ▶]]

# 53 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 53, step by step. Practise putting the steps in order in [[Build the Proof]].

## MSE = variance + bias²

> [!given] Start
> $\mathrm{MSE} = E[(\hat\theta - \theta)^2]$; let $m = E[\hat\theta]$.

1. Write $\hat\theta - \theta = (\hat\theta - m) + (m - \theta)$.
2. Square and take expectations; the cross term is $2(m - \theta)E[\hat\theta - m] = 0$.
3. What remains is $E[(\hat\theta - m)^2] + (m - \theta)^2$.

> [!result] Result
> $\mathrm{MSE} = \mathrm{Var}(\hat\theta) + \mathrm{bias}^2$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
