---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 60
page: "derivations"
tags: ["oc/ch60", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 60"]]})
```

> [!tabs]
> [[60 Source Notes|Source]] [[60 Simple Notes|Simple]] **Proofs** [[60 Flashcards|Flashcards]] [[60 Practice Questions|Questions]] [[60 Exam Paper|Paper]] [[60 Definitions|Defs]] [[60 Equations|Eqns]] [[59 Derivations|◀ 59]] [[61 Derivations|61 ▶]]

# 60 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 60, step by step. Practise putting the steps in order in [[Build the Proof]].

## Beta prior with binomial data

> [!given] Start
> Prior $\pi(p) \propto p^{a-1}(1 - p)^{b-1}$; likelihood $\propto p^x(1 - p)^{n-x}$.

1. Multiply: $\pi(p\mid x) \propto p^{a+x-1}(1 - p)^{b+n-x-1}$.
2. This is the kernel of a Beta density.
3. Read off its parameters.

> [!result] Result
> $p\mid x \sim \text{Beta}(a + x, b + n - x)$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
