---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 58
page: "derivations"
tags: ["oc/ch58", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 58"]]})
```

> [!tabs]
> [[58 Source Notes|Source]] [[58 Simple Notes|Simple]] **Proofs** [[58 Flashcards|Flashcards]] [[58 Practice Questions|Questions]] [[58 Exam Paper|Paper]] [[58 Definitions|Defs]] [[58 Equations|Eqns]] [[57 Derivations|◀ 57]] [[59 Derivations|59 ▶]]

# 58 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 58, step by step. Practise putting the steps in order in [[Build the Proof]].

## Tower law

> [!given] Start
> Let $\{a_i\}$ be a basis of $L$ over $K$ and $\{b_j\}$ a basis of $M$ over $L$.

1. Every $m \in M$ is $\sum_j\ell_jb_j$ with $\ell_j \in L$, and each $\ell_j = \sum_ik_{ij}a_i$.
2. So $\{a_ib_j\}$ spans $M$ over $K$.
3. If $\sum k_{ij}a_ib_j = 0$, independence of the $b_j$ then of the $a_i$ forces all $k_{ij} = 0$.

> [!result] Result
> $\{a_ib_j\}$ is a basis, so $[M : K] = [M : L][L : K]$.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
