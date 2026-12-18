---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 62
page: "derivations"
tags: ["oc/ch62", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 62"]]})
```

> [!tabs]
> [[62 Source Notes|Source]] [[62 Simple Notes|Simple]] **Proofs** [[62 Flashcards|Flashcards]] [[62 Practice Questions|Questions]] [[62 Exam Paper|Paper]] [[62 Definitions|Defs]] [[62 Equations|Eqns]] [[61 Derivations|◀ 61]]

# 62 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 62, step by step. Practise putting the steps in order in [[Build the Proof]].

## Stationary distribution of a two-state chain

> [!given] Start
> $P = \begin{pmatrix}1 - a & a\\b & 1 - b\end{pmatrix}$ and $\boldsymbol\pi = (\pi_1, \pi_2)$.

1. The first column of $\boldsymbol\pi P = \boldsymbol\pi$ gives $\pi_1(1 - a) + \pi_2b = \pi_1$, so $a\pi_1 = b\pi_2$.
2. With $\pi_1 + \pi_2 = 1$: $\pi_1 = \frac{b}{a + b}$.
3. Then $\pi_2 = 1 - \pi_1$.

> [!result] Result
> $\boldsymbol\pi = \left(\frac{b}{a + b}, \frac{a}{a + b}\right)$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
