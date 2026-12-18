---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 44
page: "simple"
tags: ["oc/ch44", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> [[44 Source Notes|Source]] **Simple** [[44 Derivations|Proofs]] [[44 Flashcards|Flashcards]] [[44 Practice Questions|Questions]] [[44 Exam Paper|Paper]] [[44 Definitions|Defs]] [[44 Equations|Eqns]] [[43 Simple Notes|◀ 43]] [[45 Simple Notes|45 ▶]]

# 44 · Ordinary differential equations (simple)

> [!lede]
> Short notes for chapter 44: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 44, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 44})
```

> [!oneline] In one sentence
> Match the equation to a method (separable, linear, exact, Bernoulli, constant-coefficient), and for systems read solutions and stability off the eigenvalues.

## First order (44.1–44.2)
- [[44 Definitions#Exact equation|Exact]] if $M_y = N_x$; [[44 Definitions#Bernoulli equation|Bernoulli]] via $v = y^{1-n}$.

## Second order (44.3)
- [[44 Definitions#Wronskian|Wronskian]] tests independence; variation of parameters for any RHS.

## Systems (44.4–44.5)
- $\mathbf x = \sum c_ie^{\lambda_it}\mathbf v_i$.
- Eigenvalue signs give node, saddle, spiral, centre.

## Common mistakes
- Forgetting to check exactness.
- Misreading a saddle as stable.

## Links to related chapters
- [[36 Simple Notes|36 · Differential equations]]: A-level methods.
- [[54 Simple Notes|54 · Fourier series and PDEs]]: partial differential equations.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 44})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 44, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
