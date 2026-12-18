---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 5
page: "derivations"
tags: ["oc/ch05", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 5"]]})
```

> [!tabs]
> [[05 Source Notes|Source]] [[05 Simple Notes|Simple]] **Proofs** [[05 Flashcards|Flashcards]] [[05 Practice Questions|Questions]] [[05 Exam Paper|Paper]] [[05 Definitions|Defs]] [[05 Equations|Eqns]] [[04 Derivations|◀ 4]] [[06 Derivations|6 ▶]]

# 5 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 5, step by step. Practise putting the steps in order in [[Build the Proof]].

## The factor theorem

> [!given] Start
> $f(x)$ is a polynomial and $a$ a number.

1. Divide by $(x - a)$: $f(x) = (x - a)q(x) + r$ with $r$ a constant.
2. Substitute $x = a$: $f(a) = r$.
3. $(x - a)$ is a factor exactly when $r = 0$.

> [!result] Result
> $(x - a)$ is a factor of $f(x)$ if and only if $f(a) = 0$.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
