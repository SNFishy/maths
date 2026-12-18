---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 37
page: "derivations"
tags: ["oc/ch37", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 37"]]})
```

> [!tabs]
> [[37 Source Notes|Source]] [[37 Simple Notes|Simple]] **Proofs** [[37 Flashcards|Flashcards]] [[37 Practice Questions|Questions]] [[37 Exam Paper|Paper]] [[37 Definitions|Defs]] [[37 Equations|Eqns]] [[36 Derivations|◀ 36]] [[38 Derivations|38 ▶]]

# 37 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 37, step by step. Practise putting the steps in order in [[Build the Proof]].

## Equivalence classes partition the set

> [!given] Start
> Let $\sim$ be an equivalence relation and $[a] = \{x : x \sim a\}$.

1. By reflexivity $a \in [a]$, so every element is in some class.
2. If $c \in [a] \cap [b]$ then $c \sim a$ and $c \sim b$, so by symmetry and transitivity $a \sim b$.
3. Then by transitivity every $x \sim a$ satisfies $x \sim b$, so $[a] = [b]$.

> [!result] Result
> The classes cover the set and any two are equal or disjoint.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
