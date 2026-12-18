---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 31
page: "derivations"
tags: ["oc/ch31", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 31"]]})
```

> [!tabs]
> [[31 Source Notes|Source]] [[31 Simple Notes|Simple]] **Proofs** [[31 Flashcards|Flashcards]] [[31 Practice Questions|Questions]] [[31 Exam Paper|Paper]] [[31 Definitions|Defs]] [[31 Equations|Eqns]] [[30 Derivations|◀ 30]] [[32 Derivations|32 ▶]]

# 31 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 31, step by step. Practise putting the steps in order in [[Build the Proof]].

## Point to plane distance

> [!given] Start
> Let $P$ be a point and $A$ a point on the plane with unit normal $\hat{\mathbf n}$.

1. The distance is the length of the projection of $\overrightarrow{AP}$ onto the normal.
2. That is $|(\mathbf p - \mathbf a)\cdot\hat{\mathbf n}|$.
3. With $\mathbf a\cdot\mathbf n = d$, this is $\frac{|\mathbf p\cdot\mathbf n - d|}{|\mathbf n|}$.

> [!result] Result
> $D = \frac{|\mathbf p\cdot\mathbf n - d|}{|\mathbf n|}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
