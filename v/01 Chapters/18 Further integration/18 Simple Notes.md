---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 18
page: "simple"
tags: ["oc/ch18", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 18"]]})
```

> [!tabs]
> [[18 Source Notes|Source]] **Simple** [[18 Derivations|Proofs]] [[18 Flashcards|Flashcards]] [[18 Practice Questions|Questions]] [[18 Exam Paper|Paper]] [[18 Definitions|Defs]] [[18 Equations|Eqns]] [[17 Simple Notes|◀ 17]] [[19 Simple Notes|19 ▶]]

# 18 · Further integration (simple)

> [!lede]
> Short notes for chapter 18: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 18, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 18})
```

> [!oneline] In one sentence
> Recognise the pattern: reverse chain rule, an identity, a substitution, parts for products, or partial fractions for rational functions.

## Standard forms (18.1–18.2)
- $\int\frac{f'}{f} = \ln|f|$; use double angle identities for $\sin^2$, $\cos^2$.

## Techniques (18.3–18.5)
- [[18 Definitions#Integration by substitution|Substitution]]: change $dx$ and the limits.
- [[18 Definitions#Integration by parts|Parts]]: $uv - \int vu'$.
- Partial fractions then logs.

## Applications (18.6)
- $V = \pi\int y^2dx$; [[18 Definitions#Separable differential equation|separate variables]].

## Common mistakes
- Not changing limits in a substitution.
- Choosing $u = e^x$ in parts for $\int xe^x dx$.

## Links to related chapters
- [[12 Simple Notes|12 · Integration]]: basic integration.
- [[36 Simple Notes|36 · Differential equations]]: more types of DE.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 18})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 18, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
