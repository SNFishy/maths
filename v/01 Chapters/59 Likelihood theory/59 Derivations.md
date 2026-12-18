---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 59
page: "derivations"
tags: ["oc/ch59", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 59"]]})
```

> [!tabs]
> [[59 Source Notes|Source]] [[59 Simple Notes|Simple]] **Proofs** [[59 Flashcards|Flashcards]] [[59 Practice Questions|Questions]] [[59 Exam Paper|Paper]] [[59 Definitions|Defs]] [[59 Equations|Eqns]] [[58 Derivations|◀ 58]] [[60 Derivations|60 ▶]]

# 59 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 59, step by step. Practise putting the steps in order in [[Build the Proof]].

## The score has mean zero

> [!given] Start
> $\int f(x; \theta)\,dx = 1$ for all $\theta$.

1. Differentiate: $\int\frac{\partial f}{\partial\theta}dx = 0$.
2. Write $\frac{\partial f}{\partial\theta} = f\frac{\partial\log f}{\partial\theta}$.
3. So $\int\frac{\partial\log f}{\partial\theta}f\,dx = E[U] = 0$.

> [!result] Result
> $E[U(\theta)] = 0$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
