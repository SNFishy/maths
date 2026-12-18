---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 3
page: "derivations"
tags: ["oc/ch03", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> [[03 Source Notes|Source]] [[03 Simple Notes|Simple]] **Proofs** [[03 Flashcards|Flashcards]] [[03 Practice Questions|Questions]] [[03 Exam Paper|Paper]] [[03 Definitions|Defs]] [[03 Equations|Eqns]] [[02 Derivations|◀ 2]] [[04 Derivations|4 ▶]]

# 3 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 3, step by step. Practise putting the steps in order in [[Build the Proof]].

## The quadratic formula

> [!given] Start
> $ax^2 + bx + c = 0$ with $a \ne 0$.

1. Divide by $a$: $x^2 + \frac ba x + \frac ca = 0$.
2. Complete the square: $\left(x + \frac{b}{2a}\right)^2 - \frac{b^2}{4a^2} + \frac ca = 0$.
3. Rearrange: $\left(x + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a^2}$.
4. Square root both sides: $x + \frac b{2a} = \pm\frac{\sqrt{b^2 - 4ac}}{2a}$.

> [!result] Result
> $x = \dfrac{-b \pm \sqrt{b^2 - 4ac}}{2a}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
