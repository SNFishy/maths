---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 30
page: "simple"
tags: ["oc/ch30", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 30"]]})
```

> [!tabs]
> [[30 Source Notes|Source]] **Simple** [[30 Derivations|Proofs]] [[30 Flashcards|Flashcards]] [[30 Practice Questions|Questions]] [[30 Exam Paper|Paper]] [[30 Definitions|Defs]] [[30 Equations|Eqns]] [[29 Simple Notes|◀ 29]] [[31 Simple Notes|31 ▶]]

# 30 · Induction, series and roots of polynomials (simple)

> [!lede]
> Short notes for chapter 30: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 30, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 30})
```

> [!oneline] In one sentence
> Induction: base case, assume $k$, prove $k + 1$, conclude; sums: standard formulae or telescoping; roots: read sums and products off the coefficients.

## Induction (30.1)
- Four parts: basis, assumption, [[30 Definitions#Inductive step|step]], conclusion.

## Sums (30.2–30.3)
- $\sum r$, $\sum r^2$, $\sum r^3$; [[30 Definitions#Method of differences|differences]] telescope.

## Roots (30.4–30.5)
- $\sum\alpha = -\frac ba$, $\alpha\beta\gamma = -\frac da$.
- Substitute to transform roots.

## Common mistakes
- Not writing the conclusion of an induction proof.
- Sign of $\alpha\beta\gamma$ for a cubic.

## Links to related chapters
- [[01 Simple Notes|01 · Proof]]: other proof methods.
- [[39 Simple Notes|39 · Series and convergence]]: infinite sums.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 30})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 30, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
