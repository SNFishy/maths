---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 45
page: "derivations"
tags: ["oc/ch45", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 45"]]})
```

> [!tabs]
> [[45 Source Notes|Source]] [[45 Simple Notes|Simple]] **Proofs** [[45 Flashcards|Flashcards]] [[45 Practice Questions|Questions]] [[45 Exam Paper|Paper]] [[45 Definitions|Defs]] [[45 Equations|Eqns]] [[44 Derivations|◀ 44]] [[46 Derivations|46 ▶]]

# 45 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 45, step by step. Practise putting the steps in order in [[Build the Proof]].

## Mean of the Poisson distribution

> [!given] Start
> $E[X] = \sum_{k=0}^\infty k\frac{e^{-\lambda}\lambda^k}{k!}$.

1. The $k = 0$ term is 0; cancel $k$: $\sum_{k=1}^\infty\frac{e^{-\lambda}\lambda^k}{(k - 1)!}$.
2. Factor out $\lambda$: $\lambda e^{-\lambda}\sum_{j=0}^\infty\frac{\lambda^j}{j!}$.
3. The sum is $e^\lambda$.

> [!result] Result
> $E[X] = \lambda$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
