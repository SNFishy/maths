---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 19
page: "derivations"
tags: ["oc/ch19", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> [[19 Source Notes|Source]] [[19 Simple Notes|Simple]] **Proofs** [[19 Flashcards|Flashcards]] [[19 Practice Questions|Questions]] [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] [[19 Equations|Eqns]] [[18 Derivations|◀ 18]] [[20 Derivations|20 ▶]]

# 19 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 19, step by step. Practise putting the steps in order in [[Build the Proof]].

## Newton–Raphson formula

> [!given] Start
> The tangent at $(x_n, f(x_n))$ is $y - f(x_n) = f'(x_n)(x - x_n)$.

1. It meets the axis where $y = 0$.
2. So $-f(x_n) = f'(x_n)(x - x_n)$.
3. Solve for $x$ and call it $x_{n+1}$.

> [!result] Result
> $x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
