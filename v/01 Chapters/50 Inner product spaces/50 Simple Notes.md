---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 50
page: "simple"
tags: ["oc/ch50", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 50"]]})
```

> [!tabs]
> [[50 Source Notes|Source]] **Simple** [[50 Derivations|Proofs]] [[50 Flashcards|Flashcards]] [[50 Practice Questions|Questions]] [[50 Exam Paper|Paper]] [[50 Definitions|Defs]] [[50 Equations|Eqns]] [[49 Simple Notes|◀ 49]] [[51 Simple Notes|51 ▶]]

# 50 · Inner product spaces (simple)

> [!lede]
> Short notes for chapter 50: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 50, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 50})
```

> [!oneline] In one sentence
> An inner product gives lengths and angles; orthonormal bases make coordinates dot products, Gram–Schmidt builds them, and projections give best approximations.

## Basics (50.1–50.2)
- [[50 Definitions#Inner product|Inner product]] axioms; [[50 Definitions#Cauchy–Schwarz inequality|Cauchy–Schwarz]].

## Orthogonality (50.3–50.4)
- [[50 Definitions#Gram–Schmidt process|Gram–Schmidt]]; projection = closest point.
- Least squares: $A^TA\mathbf x = A^T\mathbf b$.

## Operators (50.5)
- Self-adjoint ⇒ real eigenvalues, orthonormal eigenbasis.

## Common mistakes
- Forgetting to normalise in Gram–Schmidt.
- Projecting onto a non-orthogonal basis with the simple formula.

## Links to related chapters
- [[61 Simple Notes|61 · Linear models]]: least squares in statistics.
- [[54 Simple Notes|54 · Fourier series and PDEs]]: orthogonal functions.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 50})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 50, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
