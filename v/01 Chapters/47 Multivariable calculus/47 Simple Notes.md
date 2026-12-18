---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 47
page: "simple"
tags: ["oc/ch47", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 47"]]})
```

> [!tabs]
> [[47 Source Notes|Source]] **Simple** [[47 Derivations|Proofs]] [[47 Flashcards|Flashcards]] [[47 Practice Questions|Questions]] [[47 Exam Paper|Paper]] [[47 Definitions|Defs]] [[47 Equations|Eqns]] [[46 Simple Notes|◀ 46]] [[48 Simple Notes|48 ▶]]

# 47 · Multivariable calculus (simple)

> [!lede]
> Short notes for chapter 47: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 47, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 47})
```

> [!oneline] In one sentence
> Differentiate one variable at a time, use $\nabla f$ for direction and steepness, classify stationary points with $D$, and integrate iteratively with a Jacobian when changing coordinates.

## Derivatives (47.1–47.2)
- [[47 Definitions#Gradient|$\nabla f$]] is steepest ascent and normal to level sets.
- Tangent plane = linear approximation.

## Optimisation (47.3–47.4)
- [[47 Definitions#Hessian matrix|Hessian]] test via $D$.
- [[47 Definitions#Lagrange multiplier|Lagrange]]: $\nabla f = \lambda\nabla g$.

## Integration (47.5)
- Fubini; polar $r\,dr\,d\theta$; [[47 Definitions#Jacobian|Jacobian]].

## Common mistakes
- Forgetting the $r$ in polar integrals.
- Reading $D < 0$ as a maximum.

## Links to related chapters
- [[48 Simple Notes|48 · Vector calculus]]: line and surface integrals.
- [[52 Simple Notes|52 · Joint distributions and limit theorems]]: joint densities need double integrals.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 47})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 47, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
