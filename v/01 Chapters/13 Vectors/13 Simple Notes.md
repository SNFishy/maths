---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 13
page: "simple"
tags: ["oc/ch13", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 13"]]})
```

> [!tabs]
> [[13 Source Notes|Source]] **Simple** [[13 Derivations|Proofs]] [[13 Flashcards|Flashcards]] [[13 Practice Questions|Questions]] [[13 Exam Paper|Paper]] [[13 Definitions|Defs]] [[13 Equations|Eqns]] [[12 Simple Notes|◀ 12]] [[14 Simple Notes|14 ▶]]

# 13 · Vectors (simple)

> [!lede]
> Short notes for chapter 13: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 13, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 13})
```

> [!oneline] In one sentence
> Work in components: add and scale component by component, $|\mathbf a|$ by Pythagoras, and $\overrightarrow{AB} = \mathbf b - \mathbf a$.

## Basics (13.1–13.2)
- [[13 Definitions#Magnitude|Magnitude]] by Pythagoras; [[13 Definitions#Unit vector|unit vector]] $\mathbf a/|\mathbf a|$.
- Parallel means scalar multiple.

## Position vectors (13.3–13.4)
- $\overrightarrow{AB} = \mathbf b - \mathbf a$; midpoint $\frac12(\mathbf a + \mathbf b)$.
- Collinear: one of $\overrightarrow{AB}, \overrightarrow{AC}$ is a multiple of the other.
- Compare coefficients of non-parallel vectors.

## Common mistakes
- Writing $\overrightarrow{AB} = \mathbf a - \mathbf b$.
- Using $\tan^{-1}$ without checking the quadrant.

## Links to related chapters
- [[31 Simple Notes|31 · Further vectors]]: lines, planes, scalar and vector products.
- [[25 Simple Notes|25 · Forces and Newton's laws]]: forces as vectors.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 13})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 13, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
