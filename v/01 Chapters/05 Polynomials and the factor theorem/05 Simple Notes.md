---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 5
page: "simple"
tags: ["oc/ch05", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 5"]]})
```

> [!tabs]
> [[05 Source Notes|Source]] **Simple** [[05 Derivations|Proofs]] [[05 Flashcards|Flashcards]] [[05 Practice Questions|Questions]] [[05 Exam Paper|Paper]] [[05 Definitions|Defs]] [[05 Equations|Eqns]] [[04 Simple Notes|◀ 4]] [[06 Simple Notes|6 ▶]]

# 5 · Polynomials and the factor theorem (simple)

> [!lede]
> Short notes for chapter 5: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 5, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 5})
```

> [!oneline] In one sentence
> $f(a) = 0$ means $(x - a)$ is a factor; divide it out to leave a quadratic, then factorise that.

## Division and theorems (5.2–5.3)
- $f(x) = (x - a)q(x) + r$ and $r = f(a)$ ([[05 Definitions#Remainder theorem|remainder theorem]]).
- [[05 Definitions#Factor theorem|Factor theorem]]: $f(a) = 0 \Leftrightarrow (x - a)$ is a factor.

## Sketches (5.4)
- Single root: crosses. [[05 Definitions#Repeated root|Repeated]]: touches.

## Common mistakes
- Testing $f(-a)$ for the factor $(x - a)$.
- Missing out zero terms (e.g. $x^3 + 0x^2$) in long division.

## Links to related chapters
- [[06 Simple Notes|06 · Graphs and transformations]]: sketching cubics and quartics.
- [[30 Simple Notes|30 · Induction, series and roots of polynomials]]: sums and products of roots.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 5})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 5, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
