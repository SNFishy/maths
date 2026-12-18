---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 51
page: "simple"
tags: ["oc/ch51", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 51"]]})
```

> [!tabs]
> [[51 Source Notes|Source]] **Simple** [[51 Derivations|Proofs]] [[51 Flashcards|Flashcards]] [[51 Practice Questions|Questions]] [[51 Exam Paper|Paper]] [[51 Definitions|Defs]] [[51 Equations|Eqns]] [[50 Simple Notes|◀ 50]] [[52 Simple Notes|52 ▶]]

# 51 · Rings and fields (simple)

> [!lede]
> Short notes for chapter 51: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 51, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 51})
```

> [!oneline] In one sentence
> Rings add and multiply; fields also divide; quotient by a maximal ideal to build a field, like $\mathbb R[x]/(x^2 + 1) = \mathbb C$.

## Types of ring (51.1–51.2)
- [[51 Definitions#Integral domain|Integral domain]]: no zero divisors. [[51 Definitions#Field|Field]]: everything non-zero invertible.
- $\mathbb Z_n$ field iff $n$ prime.

## Ideals (51.3)
- [[51 Definitions#Ideal|Ideal]] absorbs multiplication; maximal ⇔ quotient is a field.

## Factorisation (51.4–51.5)
- Euclidean ⇒ PID ⇒ UFD; Bézout.
- Irreducible $p$ ⇒ $F[x]/(p)$ is a field.

## Common mistakes
- Thinking every subring is an ideal.
- Testing irreducibility of quartics by roots alone.

## Links to related chapters
- [[46 Simple Notes|46 · Groups]]: the additive structure.
- [[58 Simple Notes|58 · Galois theory]]: field extensions.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 51})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 51, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
