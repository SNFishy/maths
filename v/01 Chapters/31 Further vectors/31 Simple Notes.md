---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 31
page: "simple"
tags: ["oc/ch31", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 31"]]})
```

> [!tabs]
> [[31 Source Notes|Source]] **Simple** [[31 Derivations|Proofs]] [[31 Flashcards|Flashcards]] [[31 Practice Questions|Questions]] [[31 Exam Paper|Paper]] [[31 Definitions|Defs]] [[31 Equations|Eqns]] [[30 Simple Notes|◀ 30]] [[32 Simple Notes|32 ▶]]

# 31 · Further vectors (simple)

> [!lede]
> Short notes for chapter 31: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 31, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 31})
```

> [!oneline] In one sentence
> Dot products give angles and perpendicularity, cross products give normals and areas, and lines and planes are points plus directions or normals.

## Products (31.1, 31.4)
- [[31 Definitions#Scalar product|Dot]] $= |\mathbf a||\mathbf b|\cos\theta$; [[31 Definitions#Vector product|cross]] is perpendicular, size $|\mathbf a||\mathbf b|\sin\theta$.

## Lines and planes (31.2–31.3)
- $\mathbf r = \mathbf a + \lambda\mathbf d$; $\mathbf r\cdot\mathbf n = d$.
- [[31 Definitions#Skew lines|Skew]]: not parallel, don't meet.

## Distances (31.5)
- Point–plane: $\frac{|\mathbf n\cdot\mathbf p - d|}{|\mathbf n|}$.

## Common mistakes
- Using the line–normal angle as the line–plane angle.
- Order in the cross product (sign).

## Links to related chapters
- [[13 Simple Notes|13 · Vectors]]: basics.
- [[48 Simple Notes|48 · Vector calculus]]: vectors with calculus.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 31})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 31, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
