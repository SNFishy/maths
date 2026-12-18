---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 35
page: "derivations"
tags: ["oc/ch35", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 35"]]})
```

> [!tabs]
> [[35 Source Notes|Source]] [[35 Simple Notes|Simple]] **Proofs** [[35 Flashcards|Flashcards]] [[35 Practice Questions|Questions]] [[35 Exam Paper|Paper]] [[35 Definitions|Defs]] [[35 Equations|Eqns]] [[34 Derivations|◀ 34]] [[36 Derivations|36 ▶]]

# 35 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 35, step by step. Practise putting the steps in order in [[Build the Proof]].

## Reduction formula for $\int_0^{\pi/2}\sin^nx\,dx$

> [!given] Start
> $I_n = \int_0^{\pi/2}\sin^{n-1}x\sin x\,dx$.

1. By parts: $I_n = [-\sin^{n-1}x\cos x]_0^{\pi/2} + (n - 1)\int_0^{\pi/2}\sin^{n-2}x\cos^2x\,dx$.
2. The bracket is 0; use $\cos^2 = 1 - \sin^2$: $I_n = (n - 1)(I_{n-2} - I_n)$.
3. Rearrange: $nI_n = (n - 1)I_{n-2}$.

> [!result] Result
> $I_n = \frac{n - 1}{n}I_{n-2}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
