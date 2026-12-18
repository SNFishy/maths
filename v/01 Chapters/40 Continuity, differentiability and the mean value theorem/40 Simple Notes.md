---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 40
page: "simple"
tags: ["oc/ch40", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> [[40 Source Notes|Source]] **Simple** [[40 Derivations|Proofs]] [[40 Flashcards|Flashcards]] [[40 Practice Questions|Questions]] [[40 Exam Paper|Paper]] [[40 Definitions|Defs]] [[40 Equations|Eqns]] [[39 Simple Notes|◀ 39]] [[41 Simple Notes|41 ▶]]

# 40 · Continuity, differentiability and the mean value theorem (simple)

> [!lede]
> Short notes for chapter 40: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 40, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 40})
```

> [!oneline] In one sentence
> Continuity gives IVT and extreme values; differentiability gives Rolle and the MVT, which turn derivative facts into facts about functions.

## Continuity (40.1–40.2)
- [[40 Definitions#Continuous function|Continuous]]: limit equals value.
- [[40 Definitions#Intermediate value theorem|IVT]] finds roots; extreme value theorem on closed intervals.

## Derivatives (40.3–40.5)
- Differentiable ⇒ continuous, not conversely.
- [[40 Definitions#Mean value theorem|MVT]]: some tangent is parallel to the chord.
- L'Hôpital for $\frac00$; Taylor with remainder.

## Common mistakes
- Using L'Hôpital when the form isn't $\frac00$ or $\frac\infty\infty$.
- Applying IVT to discontinuous functions.

## Links to related chapters
- [[19 Simple Notes|19 · Parametric equations and numerical methods]]: the sign-change method is IVT.
- [[56 Simple Notes|56 · Metric spaces and topology]]: continuity in general.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 40})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 40, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
