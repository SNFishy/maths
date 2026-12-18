---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 14
page: "simple"
tags: ["oc/ch14", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> [[14 Source Notes|Source]] **Simple** [[14 Derivations|Proofs]] [[14 Flashcards|Flashcards]] [[14 Practice Questions|Questions]] [[14 Exam Paper|Paper]] [[14 Definitions|Defs]] [[14 Equations|Eqns]] [[13 Simple Notes|◀ 13]] [[15 Simple Notes|15 ▶]]

# 14 · Functions and modulus (simple)

> [!lede]
> Short notes for chapter 14: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 14, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 14})
```

> [!oneline] In one sentence
> $fg$ means do $g$ first; invert by swapping $x$ and $y$; modulus equations split into two cases that must be checked.

## Basics (14.1)
- [[14 Definitions#Domain|Domain]] = allowed inputs; [[14 Definitions#Range|range]] = outputs.

## Composite and inverse (14.2–14.3)
- $fg(x) = f(g(x))$.
- [[14 Definitions#Inverse function|Inverse]] exists only if one-to-one; reflect in $y = x$; domain and range swap.

## Modulus (14.4)
- $|f(x)|$: flip negative parts up. $f(|x|)$: mirror the right half.
- Two cases, then check.

## Common mistakes
- Doing $fg$ in the wrong order.
- Not checking modulus solutions.

## Links to related chapters
- [[06 Simple Notes|06 · Graphs and transformations]]: transforming graphs.
- [[16 Simple Notes|16 · Radians and trigonometric identities]]: inverse trig functions.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 14})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 14, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
