---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 51
page: "derivations"
tags: ["oc/ch51", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 51"]]})
```

> [!tabs]
> [[51 Source Notes|Source]] [[51 Simple Notes|Simple]] **Proofs** [[51 Flashcards|Flashcards]] [[51 Practice Questions|Questions]] [[51 Exam Paper|Paper]] [[51 Definitions|Defs]] [[51 Equations|Eqns]] [[50 Derivations|◀ 50]] [[52 Derivations|52 ▶]]

# 51 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 51, step by step. Practise putting the steps in order in [[Build the Proof]].

## A finite integral domain is a field

> [!given] Start
> Let $D$ be a finite integral domain and $a \ne 0$.

1. Define $f: D \to D$ by $f(x) = ax$.
2. If $ax = ay$ then $a(x - y) = 0$ so $x = y$: $f$ is injective.
3. An injective map of a finite set to itself is surjective, so $ax = 1$ for some $x$.

> [!result] Result
> Every non-zero $a$ has an inverse, so $D$ is a field.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
