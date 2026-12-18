---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 34
page: "derivations"
tags: ["oc/ch34", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 34"]]})
```

> [!tabs]
> [[34 Source Notes|Source]] [[34 Simple Notes|Simple]] **Proofs** [[34 Flashcards|Flashcards]] [[34 Practice Questions|Questions]] [[34 Exam Paper|Paper]] [[34 Definitions|Defs]] [[34 Equations|Eqns]] [[33 Derivations|◀ 33]] [[35 Derivations|35 ▶]]

# 34 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 34, step by step. Practise putting the steps in order in [[Build the Proof]].

## $\operatorname{arsinh}x$ as a logarithm

> [!given] Start
> Let $y = \operatorname{arsinh}x$, so $x = \sinh y = \frac{e^y - e^{-y}}{2}$.

1. Multiply by $2e^y$: $e^{2y} - 2xe^y - 1 = 0$.
2. Quadratic in $e^y$: $e^y = x \pm\sqrt{x^2 + 1}$.
3. $e^y > 0$ so take the positive root.

> [!result] Result
> $\operatorname{arsinh}x = \ln\big(x + \sqrt{x^2 + 1}\big)$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
