---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 49
page: "simple"
tags: ["oc/ch49", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 49"]]})
```

> [!tabs]
> [[49 Source Notes|Source]] **Simple** [[49 Derivations|Proofs]] [[49 Flashcards|Flashcards]] [[49 Practice Questions|Questions]] [[49 Exam Paper|Paper]] [[49 Definitions|Defs]] [[49 Equations|Eqns]] [[48 Simple Notes|◀ 48]] [[50 Simple Notes|50 ▶]]

# 49 · Complex analysis (simple)

> [!lede]
> Short notes for chapter 49: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 49, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 49})
```

> [!oneline] In one sentence
> Complex differentiability is very strong: it gives Cauchy–Riemann, Cauchy's theorem and residues, which turn contour integrals into sums of residues.

## Differentiability (49.1–49.2)
- [[49 Definitions#Cauchy–Riemann equations|Cauchy–Riemann]]: $u_x = v_y$, $u_y = -v_x$.
- $\log$ needs a [[49 Definitions#Branch cut|branch]].

## Integration (49.3, 49.5)
- $\oint\frac{dz}{z} = 2\pi i$; Cauchy: holomorphic ⇒ zero.
- [[49 Definitions#Residue theorem|Residue theorem]] for real integrals.

## Singularities (49.4, 49.6)
- [[49 Definitions#Laurent series|Laurent series]]; removable, pole, essential.
- Liouville ⇒ fundamental theorem of algebra.

## Common mistakes
- Including poles outside the contour.
- Wrong residue formula for higher-order poles.

## Links to related chapters
- [[28 Simple Notes|28 · Complex numbers]]: arithmetic and geometry.
- [[48 Simple Notes|48 · Vector calculus]]: Green's theorem behind Cauchy's.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 49})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 49, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
