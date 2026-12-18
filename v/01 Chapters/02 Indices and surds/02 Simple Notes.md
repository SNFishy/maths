---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 2
page: "simple"
tags: ["oc/ch02", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> [[02 Source Notes|Source]] **Simple** [[02 Derivations|Proofs]] [[02 Flashcards|Flashcards]] [[02 Practice Questions|Questions]] [[02 Exam Paper|Paper]] [[02 Definitions|Defs]] [[02 Equations|Eqns]] [[01 Simple Notes|◀ 1]] [[03 Simple Notes|3 ▶]]

# 2 · Indices and surds (simple)

> [!lede]
> Short notes for chapter 2: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 2, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 2})
```

> [!oneline] In one sentence
> Same base: add powers to multiply, subtract to divide, multiply for a power of a power; negative means reciprocal, fraction means root; simplify surds by square factors and rationalise with the conjugate.

## Laws of indices (2.1–2.2)
- $a^ma^n = a^{m+n}$, $a^m/a^n = a^{m-n}$, $(a^m)^n = a^{mn}$.
- $a^0 = 1$, $a^{-n} = 1/a^n$, $a^{m/n} = (\sqrt[n]a)^m$ ([[02 Definitions#Fractional index|fractional index]]).

## Surds (2.3–2.4)
- $\sqrt{ab} = \sqrt a\sqrt b$; simplify by the largest square factor ([[02 Definitions#Surd|surd]]).
- [[02 Definitions#Rationalising the denominator|Rationalise]]: multiply by $\sqrt b$ or by the [[02 Definitions#Conjugate|conjugate]].

## Common mistakes
- $\sqrt{a+b} = \sqrt a + \sqrt b$ (false).
- $2^3 \times 3^2 = 6^5$ (bases differ).
- $a^{-2} = -a^2$ (it is $1/a^2$).

## Links to related chapters
- [[10 Simple Notes|10 · Exponentials and logarithms]]: solving $a^x = b$ when the bases can't match.
- [[03 Simple Notes|03 · Quadratics]]: exact surd answers from the quadratic formula.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 2})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 2, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
