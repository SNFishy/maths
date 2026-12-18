---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 42
page: "simple"
tags: ["oc/ch42", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> [[42 Source Notes|Source]] **Simple** [[42 Derivations|Proofs]] [[42 Flashcards|Flashcards]] [[42 Practice Questions|Questions]] [[42 Exam Paper|Paper]] [[42 Definitions|Defs]] [[42 Equations|Eqns]] [[41 Simple Notes|◀ 41]] [[43 Simple Notes|43 ▶]]

# 42 · Linear systems and vector spaces (simple)

> [!lede]
> Short notes for chapter 42: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 42, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 42})
```

> [!oneline] In one sentence
> Row reduce to find pivots; pivots give rank, free variables give the null space, and rank + nullity = number of columns.

## Systems (42.1, 42.5)
- [[42 Definitions#Reduced row echelon form|RREF]]; inconsistent row means no solution.
- Solutions = particular + kernel.

## Spaces (42.2–42.3)
- [[42 Definitions#Subspace|Subspace]] test: contains $\mathbf 0$, closed under combinations.
- [[42 Definitions#Basis|Basis]] = independent + spanning; size = dimension.

## Maps (42.4)
- [[42 Definitions#Rank–nullity theorem|Rank–nullity]].

## Common mistakes
- Forgetting that a subspace must contain $\mathbf 0$.
- Counting rank as the number of non-zero entries rather than pivots.

## Links to related chapters
- [[43 Simple Notes|43 · Eigenvalues and diagonalisation]]: special bases.
- [[50 Simple Notes|50 · Inner product spaces]]: adding lengths and angles.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 42})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 42, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
