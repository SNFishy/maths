---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 41
page: "derivations"
tags: ["oc/ch41", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 41"]]})
```

> [!tabs]
> [[41 Source Notes|Source]] [[41 Simple Notes|Simple]] **Proofs** [[41 Flashcards|Flashcards]] [[41 Practice Questions|Questions]] [[41 Exam Paper|Paper]] [[41 Definitions|Defs]] [[41 Equations|Eqns]] [[40 Derivations|◀ 40]] [[42 Derivations|42 ▶]]

# 41 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 41, step by step. Practise putting the steps in order in [[Build the Proof]].

## $\int\sec x\,dx$

> [!given] Start
> Multiply top and bottom by $\sec x + \tan x$.

1. $\int\frac{\sec^2x + \sec x\tan x}{\sec x + \tan x}dx$.
2. The numerator is the derivative of the denominator.
3. So the integral is a log of the denominator.

> [!result] Result
> $\int\sec x\,dx = \ln|\sec x + \tan x| + c$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
