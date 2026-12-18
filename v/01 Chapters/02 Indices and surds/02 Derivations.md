---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 2
page: "derivations"
tags: ["oc/ch02", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> [[02 Source Notes|Source]] [[02 Simple Notes|Simple]] **Proofs** [[02 Flashcards|Flashcards]] [[02 Practice Questions|Questions]] [[02 Exam Paper|Paper]] [[02 Definitions|Defs]] [[02 Equations|Eqns]] [[01 Derivations|◀ 1]] [[03 Derivations|3 ▶]]

# 2 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 2, step by step. Practise putting the steps in order in [[Build the Proof]].

## Why $a^{-n} = 1/a^n$

> [!given] Start
> Assume the law $a^m \div a^n = a^{m-n}$ holds for all integers.

1. Take $m = 0$: $a^0 \div a^n = a^{-n}$.
2. We know $a^0 = 1$.
3. So $a^{-n} = 1 \div a^n$.

> [!result] Result
> $a^{-n} = \dfrac{1}{a^n}$

## Rationalising $\frac{1}{\sqrt a + \sqrt b}$

> [!given] Start
> A fraction with $\sqrt a + \sqrt b$ in the denominator, $a \ne b$.

1. Multiply top and bottom by the conjugate $\sqrt a - \sqrt b$.
2. Denominator: $(\sqrt a + \sqrt b)(\sqrt a - \sqrt b) = a - b$.
3. Numerator: $\sqrt a - \sqrt b$.

> [!result] Result
> $\dfrac{1}{\sqrt a + \sqrt b} = \dfrac{\sqrt a - \sqrt b}{a - b}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
