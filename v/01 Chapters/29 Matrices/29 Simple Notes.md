---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 29
page: "simple"
tags: ["oc/ch29", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 29"]]})
```

> [!tabs]
> [[29 Source Notes|Source]] **Simple** [[29 Derivations|Proofs]] [[29 Flashcards|Flashcards]] [[29 Practice Questions|Questions]] [[29 Exam Paper|Paper]] [[29 Definitions|Defs]] [[29 Equations|Eqns]] [[28 Simple Notes|◀ 28]] [[30 Simple Notes|30 ▶]]

# 29 · Matrices (simple)

> [!lede]
> Short notes for chapter 29: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 29, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 29})
```

> [!oneline] In one sentence
> Multiply rows into columns, the determinant tells you the area scale and whether an inverse exists, and $A^{-1}\mathbf b$ solves linear systems.

## Arithmetic (29.1)
- Row × column; $AB \ne BA$ in general.

## Inverses (29.2)
- [[29 Definitions#Determinant|$\det$]] $= ad - bc$; [[29 Definitions#Singular matrix|singular]] if zero.
- $(AB)^{-1} = B^{-1}A^{-1}$.

## Transformations and systems (29.3–29.4)
- Columns are images of $\mathbf i$, $\mathbf j$; $|\det|$ = area factor.
- $BA$: $A$ first.
- $\det = 0$ ⇒ no unique solution.

## Common mistakes
- $(AB)^{-1} = A^{-1}B^{-1}$.
- Applying $AB$ as "$A$ then $B$".

## Links to related chapters
- [[42 Simple Notes|42 · Linear systems and vector spaces]]: the general theory.
- [[43 Simple Notes|43 · Eigenvalues and diagonalisation]]: invariant directions.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 29})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 29, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
