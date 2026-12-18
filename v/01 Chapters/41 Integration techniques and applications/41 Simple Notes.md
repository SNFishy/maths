---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 41
page: "simple"
tags: ["oc/ch41", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 41"]]})
```

> [!tabs]
> [[41 Source Notes|Source]] **Simple** [[41 Derivations|Proofs]] [[41 Flashcards|Flashcards]] [[41 Practice Questions|Questions]] [[41 Exam Paper|Paper]] [[41 Definitions|Defs]] [[41 Equations|Eqns]] [[40 Simple Notes|◀ 40]] [[42 Simple Notes|42 ▶]]

# 41 · Integration techniques and applications (simple)

> [!lede]
> Short notes for chapter 41: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 41, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 41})
```

> [!oneline] In one sentence
> The integral is a limit of Riemann sums; choose a technique by the shape of the integrand, treat infinite ranges as limits, and use Simpson when exact methods fail.

## Theory (41.1)
- [[41 Definitions#Riemann sum|Riemann sums]]; FTC links integrals and antiderivatives.

## Techniques (41.2–41.3)
- Odd power: peel one off. [[41 Definitions#Trigonometric substitution|Trig substitution]] for square roots.
- $\int_1^\infty x^{-p}$ converges iff $p > 1$.

## Numerics and uses (41.4–41.5)
- [[41 Definitions#Simpson's rule|Simpson]] error $\propto n^{-4}$.
- Centre of mass, work, probability.

## Common mistakes
- Forgetting to convert $dx$ in trig substitutions.
- Using Simpson's rule with odd $n$.

## Links to related chapters
- [[35 Simple Notes|35 · Further calculus]]: A-level techniques.
- [[57 Simple Notes|57 · Measure and integration]]: the Lebesgue integral.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 41})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 41, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
