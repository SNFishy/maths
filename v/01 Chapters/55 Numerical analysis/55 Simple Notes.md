---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 55
page: "simple"
tags: ["oc/ch55", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 55"]]})
```

> [!tabs]
> [[55 Source Notes|Source]] **Simple** [[55 Derivations|Proofs]] [[55 Flashcards|Flashcards]] [[55 Practice Questions|Questions]] [[55 Exam Paper|Paper]] [[55 Definitions|Defs]] [[55 Equations|Eqns]] [[54 Simple Notes|◀ 54]] [[56 Simple Notes|56 ▶]]

# 55 · Numerical analysis (simple)

> [!lede]
> Short notes for chapter 55: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 55, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 55})
```

> [!oneline] In one sentence
> Every numerical answer carries error: know where it comes from (rounding, truncation), how fast methods converge (order), and when problems are ill-conditioned.

## Errors (55.1)
- Avoid [[55 Definitions#Catastrophic cancellation|cancellation]]; ill-conditioning amplifies error.

## Methods (55.2–55.4)
- Bisection linear; Newton [[55 Definitions#Order of convergence|quadratic]].
- Interpolation error; [[55 Definitions#Runge's phenomenon|Runge]].
- Euler $O(h)$, RK4 $O(h^4)$.

## Linear algebra (55.5)
- LU with pivoting; [[55 Definitions#Condition number|condition number]].

## Common mistakes
- Assuming more interpolation points always helps.
- Confusing local and global truncation error.

## Links to related chapters
- [[19 Simple Notes|19 · Parametric equations and numerical methods]]: A-level methods.
- [[44 Simple Notes|44 · Ordinary differential equations]]: what the ODE solvers approximate.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 55})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 55, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
