---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 61
page: "derivations"
tags: ["oc/ch61", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 61"]]})
```

> [!tabs]
> [[61 Source Notes|Source]] [[61 Simple Notes|Simple]] **Proofs** [[61 Flashcards|Flashcards]] [[61 Practice Questions|Questions]] [[61 Exam Paper|Paper]] [[61 Definitions|Defs]] [[61 Equations|Eqns]] [[60 Derivations|◀ 60]] [[62 Derivations|62 ▶]]

# 61 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 61, step by step. Practise putting the steps in order in [[Build the Proof]].

## The least squares estimator

> [!given] Start
> Minimise $S(\boldsymbol\beta) = (\mathbf y - X\boldsymbol\beta)^T(\mathbf y - X\boldsymbol\beta)$.

1. Expand: $\mathbf y^T\mathbf y - 2\boldsymbol\beta^TX^T\mathbf y + \boldsymbol\beta^TX^TX\boldsymbol\beta$.
2. Differentiate with respect to $\boldsymbol\beta$ and set to zero: $-2X^T\mathbf y + 2X^TX\boldsymbol\beta = \mathbf 0$.
3. $X^TX$ is invertible when $X$ has full rank.

> [!result] Result
> $\hat{\boldsymbol\beta} = (X^TX)^{-1}X^T\mathbf y$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
