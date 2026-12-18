---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 52
page: "simple"
tags: ["oc/ch52", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 52"]]})
```

> [!tabs]
> [[52 Source Notes|Source]] **Simple** [[52 Derivations|Proofs]] [[52 Flashcards|Flashcards]] [[52 Practice Questions|Questions]] [[52 Exam Paper|Paper]] [[52 Definitions|Defs]] [[52 Equations|Eqns]] [[51 Simple Notes|◀ 51]] [[53 Simple Notes|53 ▶]]

# 52 · Joint distributions and limit theorems (simple)

> [!lede]
> Short notes for chapter 52: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 52, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 52})
```

> [!oneline] In one sentence
> Integrate the joint density for marginals and probabilities, measure dependence with covariance, and use the CLT to treat averages as normal.

## Joint (52.1–52.3)
- [[52 Definitions#Marginal distribution|Marginal]]: integrate out. Independent: density factorises.
- [[52 Definitions#Covariance|Covariance]]; tower property.

## Sums (52.4)
- Convolution or MGFs; Jacobian for transformations.

## Limits (52.5)
- [[52 Definitions#Law of large numbers|LLN]]: averages settle. [[52 Definitions#Central limit theorem|CLT]]: averages are normal.

## Common mistakes
- Assuming zero correlation means independence.
- Forgetting the $\sqrt n$ in the CLT.

## Links to related chapters
- [[45 Simple Notes|45 · Probability and random variables]]: single variables.
- [[53 Simple Notes|53 · Statistical inference]]: using the CLT for confidence intervals.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 52})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 52, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
