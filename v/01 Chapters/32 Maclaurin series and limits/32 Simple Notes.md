---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 32
page: "simple"
tags: ["oc/ch32", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 32"]]})
```

> [!tabs]
> [[32 Source Notes|Source]] **Simple** [[32 Derivations|Proofs]] [[32 Flashcards|Flashcards]] [[32 Practice Questions|Questions]] [[32 Exam Paper|Paper]] [[32 Definitions|Defs]] [[32 Equations|Eqns]] [[31 Simple Notes|◀ 31]] [[33 Simple Notes|33 ▶]]

# 32 · Maclaurin series and limits (simple)

> [!lede]
> Short notes for chapter 32: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 32, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 32})
```

> [!oneline] In one sentence
> Build $f(x) \approx \sum\frac{f^{(r)}(0)}{r!}x^r$, reuse the standard series by substitution and multiplication, and expand to evaluate limits.

## Series (32.1–32.3)
- [[32 Definitions#Maclaurin series|Maclaurin]] coefficient $\frac{f^{(r)}(0)}{r!}$.
- Learn $e^x$, $\sin$, $\cos$, $\ln(1 + x)$, $(1 + x)^n$ and their validity.

## Limits (32.4–32.5)
- Expand and cancel; exponentials beat powers beat logs.
- [[32 Definitions#Improper integral|Improper integrals]] as limits.

## Common mistakes
- Forgetting the factorial.
- Ignoring the range of validity after substitution.

## Links to related chapters
- [[39 Simple Notes|39 · Series and convergence]]: why series converge.
- [[34 Simple Notes|34 · Hyperbolic functions]]: $\sinh$ and $\cosh$ series.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 32})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 32, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
