---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 36
page: "simple"
tags: ["oc/ch36", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 36"]]})
```

> [!tabs]
> [[36 Source Notes|Source]] **Simple** [[36 Derivations|Proofs]] [[36 Flashcards|Flashcards]] [[36 Practice Questions|Questions]] [[36 Exam Paper|Paper]] [[36 Definitions|Defs]] [[36 Equations|Eqns]] [[35 Simple Notes|◀ 35]] [[37 Simple Notes|37 ▶]]

# 36 · Differential equations (simple)

> [!lede]
> Short notes for chapter 36: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 36, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 36})
```

> [!oneline] In one sentence
> First-order linear: integrating factor; second-order constant coefficients: auxiliary equation for the CF, then guess a PI of the same form.

## First order (36.1)
- [[36 Definitions#Integrating factor|IF]] $e^{\int P}$; left side is a product derivative.

## Second order (36.2–36.3)
- Three cases of the [[36 Definitions#Auxiliary equation|auxiliary equation]].
- GS = [[36 Definitions#Complementary function|CF]] + [[36 Definitions#Particular integral|PI]]; multiply by $t$ on overlap.

## Models (36.4–36.5)
- SHM, damping types, coupled systems by elimination.

## Common mistakes
- Using initial conditions on the CF before adding the PI.
- Forgetting to multiply by $t$ when the PI overlaps.

## Links to related chapters
- [[18 Simple Notes|18 · Further integration]]: separable equations.
- [[44 Simple Notes|44 · Ordinary differential equations]]: theory and systems at university.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 36})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 36, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
