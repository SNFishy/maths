---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 39
page: "simple"
tags: ["oc/ch39", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 39"]]})
```

> [!tabs]
> [[39 Source Notes|Source]] **Simple** [[39 Derivations|Proofs]] [[39 Flashcards|Flashcards]] [[39 Practice Questions|Questions]] [[39 Exam Paper|Paper]] [[39 Definitions|Defs]] [[39 Equations|Eqns]] [[38 Simple Notes|◀ 38]] [[40 Simple Notes|40 ▶]]

# 39 · Series and convergence (simple)

> [!lede]
> Short notes for chapter 39: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 39, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 39})
```

> [!oneline] In one sentence
> Check $a_n \to 0$ first, then choose a test: comparison or $p$-series for powers, ratio for factorials, alternating test for sign changes.

## Basics (39.1–39.2)
- [[39 Definitions#Convergent series|Converges]] means partial sums converge.
- [[39 Definitions#p-series|$p$-series]] converges iff $p > 1$.

## Tests (39.3–39.4)
- [[39 Definitions#Ratio test|Ratio]] $< 1$ converges; $= 1$ says nothing.
- [[39 Definitions#Absolute convergence|Absolute]] ⇒ convergent.

## Power series (39.5)
- [[39 Definitions#Radius of convergence|Radius]] from the ratio test; check endpoints.

## Common mistakes
- Concluding convergence from $a_n \to 0$.
- Using the ratio test when $L = 1$.

## Links to related chapters
- [[32 Simple Notes|32 · Maclaurin series and limits]]: power series of functions.
- [[54 Simple Notes|54 · Fourier series and PDEs]]: series of sines and cosines.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 39})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 39, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
