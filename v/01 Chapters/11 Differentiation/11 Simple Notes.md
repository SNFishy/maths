---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 11
page: "simple"
tags: ["oc/ch11", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> [[11 Source Notes|Source]] **Simple** [[11 Derivations|Proofs]] [[11 Flashcards|Flashcards]] [[11 Practice Questions|Questions]] [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] [[11 Equations|Eqns]] [[10 Simple Notes|◀ 10]] [[12 Simple Notes|12 ▶]]

# 11 · Differentiation (simple)

> [!lede]
> Short notes for chapter 11: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 11, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 11})
```

> [!oneline] In one sentence
> Bring the power down and drop it by one, then set the derivative to zero for turning points and use it as a gradient for tangents.

## The idea (11.1)
- [[11 Definitions#Derivative|Derivative]] = gradient of the tangent = limit of chord gradients.

## Rules (11.2)
- $x^n \to nx^{n-1}$; constants vanish; write roots and fractions as powers first.

## Using it (11.3–11.5)
- Tangent gradient $f'(a)$; [[11 Definitions#Normal|normal]] gradient $-1/f'(a)$.
- [[11 Definitions#Stationary point|Stationary]] where $f' = 0$; $f'' > 0$ min, $f'' < 0$ max.
- Optimisation: one variable, differentiate, set to zero, justify.

## Common mistakes
- Differentiating $\frac{1}{x}$ as $\ln x$ (that's integrating).
- Forgetting to justify max/min.

## Links to related chapters
- [[12 Simple Notes|12 · Integration]]: the reverse process.
- [[17 Simple Notes|17 · Further differentiation]]: chain, product and quotient rules.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 11})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 11, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
